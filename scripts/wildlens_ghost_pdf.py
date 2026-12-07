#!/usr/bin/env python3
"""
wildlens_ghost_pdf — Génère les PDF "rendu Ghost" des éditions WildLens.

Source de vérité : les fichiers `editions/fr/wildlens-edition-*.md` (frontmatter
`feature_image`, `feature_image_caption`, `date`, `tags` + corps markdown).

Rendu : thème `theme/wildlens-arteon` (Ivoire #F8F5F0 · Noir #0D0B09 · Vert #3D5A3E,
Space Grotesk / Lora / IBM Plex Mono) via Chrome headless (print-to-pdf A4).

Usage :
  python3 scripts/wildlens_ghost_pdf.py              # génère les 4 PDF dans editions/pdf-ghost/
  python3 scripts/wildlens_ghost_pdf.py --only 4     # une seule édition
  python3 scripts/wildlens_ghost_pdf.py --open       # ouvre les PDF dans Aperçu
"""
from __future__ import annotations

import argparse
import html as H
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WL = ROOT / "JCH_Inbox" / "03_PROJECTS" / "02_PHOTO/edition" / "wildlens"
FR_DIR = WL / "editions" / "fr"
THEME = WL / "theme" / "wildlens-arteon"
CSS = (THEME / "assets" / "css" / "style.css").read_text(encoding="utf-8")
OUT = WL / "editions" / "pdf-ghost"
HTML_DIR = OUT / "_html"

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin",
          "juillet", "août", "septembre", "octobre", "novembre", "décembre"]

FONT_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700'
    '&family=Lora:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500'
    '&display=swap" rel="stylesheet">'
)

# Corrige le bug de couleur du thème (--ivoire #DAD6CC -> #F8F5F0 canonique) + rendu print A4.
OVERRIDE = """
:root{
  --sans:"Space Grotesk","Inter",system-ui,-apple-system,sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,monospace;
  --gh-font-heading:"Space Grotesk",var(--sans);
  --gh-font-body:"Lora",Georgia,serif;
  --ivoire:#F8F5F0;
  --sable:#E8E2DA;
}
@page{ size:A4; margin:16mm 14mm; }
*{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }
@media print{
  .site-main{ max-width:none; padding:32px 0 40px; }
  .header-inner,.footer-inner{ max-width:none; padding-left:0; padding-right:0; }
}
.post-feature img{ width:100%; height:auto; object-fit:contain; }
.post-content blockquote p + p{ margin-top:0.35em; }
"""


def parse_frontmatter(text: str) -> tuple[dict, str]:
    meta: dict = {"tags": []}
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return meta, text
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return meta, text
    fm = lines[1:end]
    in_tags = False
    for ln in fm:
        s = ln.strip()
        if s.startswith("date:"):
            meta["date"] = s.split(":", 1)[1].strip()
        elif s.startswith("feature_image:"):
            meta["feature_image"] = s.split(":", 1)[1].strip()
        elif s.startswith("feature_image_caption:"):
            # valeur YAML double-quotée
            v = s.split(":", 1)[1].strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1]
            meta["feature_image_caption"] = v
        elif s.startswith("tags:"):
            in_tags = True
        elif in_tags and s.startswith("- "):
            meta["tags"].append(s[2:].strip())
        elif in_tags and s and not s.startswith(" "):
            in_tags = False
    return meta, "\n".join(lines[end + 1:])


def extract_title_and_body(body: str) -> tuple[str | None, str]:
    lines = body.splitlines()
    title, idx = None, 0
    for i, ln in enumerate(lines):
        if ln.startswith("# "):
            title = ln[2:].strip()
            idx = i + 1
            break
    rest = "\n".join(lines[idx:])
    cut = rest.find("## Notes de publication")
    if cut != -1:
        rest = rest[:cut]
    rest = rest.rstrip()
    if rest.endswith("---"):
        rest = rest[:-3].rstrip()
    return title, rest


def frdate(iso: str) -> str:
    try:
        d = datetime.strptime(iso, "%Y-%m-%d")
        return f"{d.day} {MONTHS[d.month - 1]} {d.year}"
    except Exception:
        return iso


def clean_tags(tags: list[str]) -> list[str]:
    return [t for t in tags if not (t.startswith("type/") or t.startswith("status/"))]


def md_to_html(mdtext: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight"],
                       input=mdtext, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("pandoc failed: " + r.stderr[-300:])
    return r.stdout.strip()


def build_html(title, date_fr, tags, content_html, feat_uri, caption) -> str:
    cap = f'<figcaption>{H.escape(caption)}</figcaption>' if caption else ''
    feature_block = (f'<figure class="post-feature"><img src="{feat_uri}" alt="{title}"/>{cap}</figure>'
                     if feat_uri else '')
    tagspans = "".join(f'<span class="tag">#{t}</span>' for t in tags)
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"/><title>{title}</title>
{FONT_LINK}<style>{CSS}</style><style>{OVERRIDE}</style></head><body>
<header class="site-header"><div class="header-inner"><span class="site-title">WildLens</span>
<nav class="site-nav"><span>Journal</span><span>Manifeste</span><span>S'abonner</span></nav></div></header>
<main class="site-main"><article class="post">
<header class="post-header"><h1 class="post-title">{title}</h1><time class="post-date">{date_fr}</time></header>
{feature_block}
<div class="post-content">
{content_html}
</div>
<footer class="post-footer"><div class="post-tags">{tagspans}</div></footer>
</article></main>
<footer class="site-footer"><div class="footer-inner"><div class="footer-brand"><span class="footer-name">WildLens</span><span class="footer-tagline">Le journal naturaliste d'ARTEON</span></div><div class="footer-meta"><span>© 2026 ARTEON — WildLens</span></div></div></footer>
</body></html>"""


def edition_files():
    files = sorted(FR_DIR.glob("wildlens-edition-*.md"),
                   key=lambda p: int(re.search(r'edition-(\d+)', p.name).group(1)))
    return files


def generate(fn: Path) -> Path:
    raw = fn.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)
    title, rest = extract_title_and_body(body)
    content_html = md_to_html(rest)
    date_fr = frdate(meta.get("date", ""))
    tags = clean_tags(meta.get("tags", []))

    feat_uri = None
    if meta.get("feature_image"):
        p = WL / meta["feature_image"]
        if p.exists():
            feat_uri = p.resolve().as_uri()
        else:
            print(f"  ⚠️ feature_image introuvable : {meta['feature_image']}")
    caption = meta.get("feature_image_caption", "")

    html = build_html(title, date_fr, tags, content_html, feat_uri, caption)
    num = re.search(r'edition-(\d+)', fn.name).group(1)
    hp = HTML_DIR / f"wildlens-edition-{num}.html"
    hp.write_text(html, encoding="utf-8")
    pdf = OUT / f"wildlens-edition-{num}.pdf"
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                        "--no-pdf-header-footer", "--virtual-time-budget=6000",
                        f"--print-to-pdf={pdf}", hp.resolve().as_uri()],
                       capture_output=True, text=True)
    ok = pdf.exists() and pdf.stat().st_size > 0
    print(f"  #{num}: {title} — img={'OUI' if feat_uri else 'non'} caption={'OUI' if caption else 'non'} "
          f"pdf={'OK' if ok else 'FAIL'}")
    if not ok:
        print("   ", (r.stderr or r.stdout)[-300:])
    return pdf


def main() -> int:
    ap = argparse.ArgumentParser(description="Génère les PDF 'rendu Ghost' des éditions WildLens")
    ap.add_argument("--only", type=int, help="Générer une seule édition (1..N)")
    ap.add_argument("--open", action="store_true", help="Ouvrir les PDF dans Aperçu")
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    HTML_DIR.mkdir(parents=True, exist_ok=True)

    files = edition_files()
    if args.only is not None:
        files = [f for f in files if f.name.startswith(f"wildlens-edition-{args.only}-")]
        if not files:
            print(f"Aucune édition #{args.only} trouvée.")
            return 1

    pdfs = []
    for fn in files:
        pdfs.append(generate(fn))

    if args.open:
        subprocess.run(["open"] + [str(p) for p in pdfs])
    print(f"Terminé — {len(pdfs)} PDF dans {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
