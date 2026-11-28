#!/usr/bin/env python3
"""
collecte_derogations.py — scraper des pages préfecture/DREAL "dérogation espèces protégées".

Objectif : produire derogations.csv (departement, region, date, espece, porteur, source_url)
pour l'analyse de la répartition régionale + classement par préfet.

Usage :
  python3 collecte_derogations.py urls.csv [--max-pages N]
  # urls.csv : departement,region,url (une ligne par page de départ)

Formats gérés (gouv.fr / SPIP / eZ Publish) : entrées listées avec "Publié le JJ/MM/AAAA",
précédées d'un titre d'arrêté ("Projet d'arrêté préfectoral dérogation …",
"Projet AP portant dérogation à la capture …", etc.).

Accès réseau (2026-11-26) : une partie des sites www.<dept>.gouv.fr renvoie une réponse
vide aux clients non-navigateurs (WAF). Le fetch passe donc par le proxy lecteur
https://r.jina.ai/<url> (rendu markdown), avec repli en direct si le proxy échoue.

Dépendances : stdlib uniquement (urllib, re, html, csv).
"""
import csv
import html
import re
import sys
import time
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (PKA collecte derogations; contact: JC)"}
PAGE = 10  # taille de page gouv.fr
PROXY = "https://r.jina.ai/"
RATE_S = float(__import__("os").environ.get("RATE_S", "2.5"))
_last = [0.0]

TAG_RE = re.compile(r"<[^>]+>")
MDLINK_RE = re.compile(r"\[([^\]]*)\]\((?:https?:)?//[^)]*\)")
PORTEUR_RE = re.compile(r"\bpar\s+([A-ZÀ-Ý0-9][^\-–—]{1,60}?)\s*$", re.I)
DEROG_RE = re.compile(r"d[ée]rogation|esp[èe]ces?\s+prot[ée]g[ée]es?", re.I)
ENTRY_RE = re.compile(
    r"(?P<titre>(?:Projet d'arr[êe]t[ée] pr[ée]fectoral|Projet d'arr[êe]t[ée]|Projet d'AP|Projet AP|"
    r"AP portant|AP d[ée]rogation|AP autorisant|AP visant|Arr[êe]t[ée] pr[ée]fectoral)"
    r"(?:(?!Publi[ée] le).){4,240}?)\s*"
    r"Publi[ée] le\s+(?P<date>\d{2}/\d{2}/\d{4})",
    re.I | re.S,
)


def throttle():
    wait = _last[0] + RATE_S - time.time()
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()


def normalize(body: str) -> str:
    """Rend un markdown exploitable : liens -> texte, entités HTML décodées."""
    body = MDLINK_RE.sub(r"\1", body)
    return html.unescape(body)


def clean(s: str) -> str:
    s = TAG_RE.sub(" ", s)
    s = MDLINK_RE.sub(r"\1", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def extract_entries(page_text: str):
    out, seen = [], set()
    for m in ENTRY_RE.finditer(page_text):
        date = m.group("date")
        titre = clean(m.group("titre"))
        if (date, titre) in seen:
            continue
        seen.add((date, titre))
        pm = PORTEUR_RE.search(titre)
        out.append((date, titre, pm.group(1).strip() if pm else ""))
    if out:
        return out
    # repli : titre = dernière ligne non vide avant "Publié le"
    lines = page_text.split("\n")
    for i, line in enumerate(lines):
        m = re.search(r"Publi[ée] le\s+(\d{2}/\d{2}/\d{4})", line)
        if not m:
            continue
        for j in range(i - 1, max(-1, i - 5), -1):
            cand = clean(lines[j]).lstrip("#* ").strip()
            if len(cand) > 12:
                pm = PORTEUR_RE.search(cand)
                if (m.group(1), cand) not in seen:
                    seen.add((m.group(1), cand))
                    out.append((m.group(1), cand, pm.group(1).strip() if pm else ""))
                break
    return out


def fetch(url: str) -> str:
    """Récupère la page via le proxy lecteur r.jina.ai, repli en direct."""
    last = None
    for i in range(3):
        throttle()
        try:
            req = urllib.request.Request(PROXY + url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read().decode("utf-8", "replace")
            if "Target URL returned error" not in body[:300]:
                return normalize(body)
        except Exception as e:  # noqa: BLE001
            last = e
        time.sleep(4 + 3 * i)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return normalize(r.read().decode("utf-8", "replace"))


def paginated(url: str, max_pages: int):
    yield url
    for i in range(1, max_pages):
        yield f"{url.rstrip('/')}/(offset)/{i * PAGE}"


def main():
    src = sys.argv[1]
    max_pages = 30
    if "--max-pages" in sys.argv:
        max_pages = int(sys.argv[sys.argv.index("--max-pages") + 1])
    keep_all = "--no-filter" in sys.argv

    rows = []
    with open(src, newline="", encoding="utf-8") as f:
        for dept, region, url in csv.reader(f):
            if dept == "departement":
                continue
            seen = set()
            for u in paginated(url, max_pages):
                try:
                    page = fetch(u)
                except Exception as e:  # noqa: BLE001
                    print(f"[ERR] {dept} {u}: {e}", file=sys.stderr)
                    break
                entries = extract_entries(page)
                if not entries:
                    break
                new = 0
                for date, titre, porteur in entries:
                    key = (date, titre)
                    if key in seen:
                        continue
                    seen.add(key)
                    if not keep_all and not DEROG_RE.search(titre):
                        continue
                    rows.append([dept, region, date, titre, porteur, url])
                    new += 1
                if new == 0:
                    break

    with open("derogations.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["departement", "region", "date", "espece_objet", "porteur", "source_url"])
        w.writerows(rows)

    print(f"OK : {len(rows)} arrêtés collectés -> derogations.csv")


if __name__ == "__main__":
    main()
