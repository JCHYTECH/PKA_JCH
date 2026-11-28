#!/usr/bin/env python3
"""Serveur local PKA dashboards.

Expose les dashboards HTML sur 127.0.0.1 et lance Dobby via Terminal
uniquement pour les modeles autorises.
"""

from __future__ import annotations

import argparse
import secrets
import datetime as dt
import json
import mimetypes
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import time
import uuid
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlencode, urlparse

SCRIPT_DIR = Path(__file__).resolve().parent
PKA_DIR = SCRIPT_DIR.parents[0]
if str(PKA_DIR) not in sys.path:
    sys.path.insert(0, str(PKA_DIR))

from scripts import pka_kanban_schema
from scripts import pka_kanban_service
from scripts import pka_kanban_source
from scripts import rebuild_file_index
from scripts.hub import actions as hub_actions
from scripts.hub import auth as hub_auth
from scripts.hub import jobs as hub_jobs
from scripts.hub import routing as hub_routing
from scripts.hub.cache import TTLCache

# park4night (module d'enrichissement "où dormir en van")
DECOUVERTES_COLLECTOR_DIR = SCRIPT_DIR / "decouvertes-collector"
if str(DECOUVERTES_COLLECTOR_DIR) not in sys.path:
    sys.path.insert(0, str(DECOUVERTES_COLLECTOR_DIR))
try:
    import park4night  # noqa: E402
    _PARK4NIGHT_AVAILABLE = True
except Exception:  # le dashboard reste fonctionnel même sans park4night
    _PARK4NIGHT_AVAILABLE = False

JCH_INBOX_DIR = PKA_DIR / "JCH_Inbox"
DASHBOARD_DIR = PKA_DIR / "JCH_Inbox" / "01_DASHBOARDS"
TEAM_DB = PKA_DIR / "TEAM" / "team.db"
TEAM_INBOX_DIR = PKA_DIR / "TEAM_Inbox"
WIKI_DIR = PKA_DIR / "wiki"
DASHBOARD_TOKEN_FILE = Path(os.environ.get(
    "PKA_DASHBOARD_TOKEN_FILE",
    str(Path.home() / ".codex" / "memories" / "pka-jch" / "dashboard_token.txt"),
))

REALTIME_MODEL = os.environ.get("PKA_REALTIME_MODEL", "gpt-realtime-2")
REALTIME_VOICES = {
    "alloy",
    "ash",
    "ballad",
    "coral",
    "echo",
    "sage",
    "shimmer",
    "verse",
    "marin",
    "cedar",
}
REALTIME_DEFAULT_VOICE = os.environ.get("PKA_REALTIME_VOICE", "marin")
KANBAN_CACHE_TTL_SECONDS = 60
_KANBAN_CARDS_CACHE: dict[str, object] = {"timestamp": 0.0, "cards": None}

RUNTIMES = {
    "deepseek": {
        "label": "DeepSeek V4",
        "command": ["./bin/dobby.sh", "--model", "deepseek"],
        "bg": "#30100b",
        "fg": "#f8f5f0",
        "cursor": "#c0392b",
    },
    "openai": {
        "label": "GPT-6.1 Sol",
        "command": ["./bin/dobby.sh", "--model", "openai"],
        "bg": "#0b1e30",
        "fg": "#f8f5f0",
        "cursor": "#10a37f",
    },
    "anthropic": {
        "label": "Claude Opus 5.5",
        "command": ["./bin/dobby.sh", "--model", "anthropic"],
        "bg": "#2b1a0b",
        "fg": "#f8f5f0",
        "cursor": "#d97757",
    },
    "kimi": {
        "label": "Kimi K3.1 Pro",
        "command": ["./bin/dobby.sh", "--model", "kimi"],
        "bg": "#1a0b30",
        "fg": "#f8f5f0",
        "cursor": "#a78bfa",
    },
    "codex": {
        "label": "Codex (OpenRouter)",
        "command": ["./bin/dobby.sh", "--model", "codex"],
        "bg": "#1a1a2e",
        "fg": "#f8f5f0",
        "cursor": "#7c3aed",
    },
    "kimi-code": {
        "label": "Kimi Code (OpenRouter)",
        "command": ["./bin/dobby.sh", "--model", "kimi-code"],
        "bg": "#1a0b30",
        "fg": "#f8f5f0",
        "cursor": "#a78bfa",
    },
    "gemini": {
        "label": "Gemini",
        "command": ["./bin/dobby.sh", "--model", "gemini"],
        "bg": "#0b2b30",
        "fg": "#f8f5f0",
        "cursor": "#4285f4",
    },
    "local": {
        "label": "Local M1",
        "command": ["./bin/dobby.sh", "--model", "local"],
        "bg": "#102b0b",
        "fg": "#f8f5f0",
        "cursor": "#34d399",
    },
}

MODELS = RUNTIMES  # alias rétro-compatible (décision A4)

_PROVIDER_CACHE = TTLCache(300)   # soldes providers : 5 min
_M1_CACHE = TTLCache(30)          # ping M1 : 30 s


def provider_balance_status_cached() -> dict:
    cached = _PROVIDER_CACHE.get("balances")
    if cached is not None:
        return dict(cached)
    result = provider_balance_status()
    _PROVIDER_CACHE.set("balances", result)
    return dict(result)


def m1_status_cached() -> dict:
    cached = _M1_CACHE.get("m1")
    if cached is not None:
        return dict(cached)
    result = m1_status()
    _M1_CACHE.set("m1", result)
    return dict(result)


ALLOWED_FILE_INDEX_ROOTS = (
    "JCH_Inbox",
    "TEAM_Inbox",
    "TEAM",
    "wiki",
)


def terminal_command(model: str) -> str:
    data = MODELS[model]
    command = " ".join(MODELS[model]["command"])
    title = f"Dobby - {data['label']}"
    palette = (
        f"printf '\\033]0;{title}\\007'; "
        f"printf '\\033]10;{data['fg']}\\007'; "
        f"printf '\\033]11;{data['bg']}\\007'; "
        f"printf '\\033]12;{data['cursor']}\\007'; "
    )
    return f"{palette}cd {quote_for_shell(PKA_DIR)} && {command}"


def quote_for_shell(path: Path) -> str:
    return "'" + str(path).replace("'", "'\\''") + "'"


def pka_relative_path(path: Path) -> str:
    return path.relative_to(PKA_DIR).as_posix()


def resolve_file_index_path(raw_path: str) -> Path | None:
    relative = raw_path.strip().lstrip("/")
    if not relative:
        return None
    candidate = (PKA_DIR / relative).resolve()
    try:
        relative_path = pka_relative_path(candidate)
    except ValueError:
        return None
    if not any(relative_path == root or relative_path.startswith(f"{root}/") for root in ALLOWED_FILE_INDEX_ROOTS):
        return None
    return candidate


DECOUVERTES_BASE = PKA_DIR / "JCH_Inbox" / "03_PROJECTS" / "07_TRAVELS" / "pka-decouvertes"


def _read_frontmatter(path: Path) -> dict:
    """Lit le frontmatter YAML (--- ... ---) d'une fiche lieu."""
    text = path.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    out: dict = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


# ── Normalisation des régions administratives ────────────────────────────────
# Les fiches portent des variantes (fr/it, singulier/pluriel, double nom).
# On les ramène à un nom officiel français cohérent pour le classement pays→région.
_REGION_CANON = {
    "ombrie": "Ombrie", "umbria": "Ombrie",
    "ombrie (umbria)": "Ombrie",
    "latium": "Latium", "lazio": "Latium", "latium (lazio)": "Latium",
    "frioul-vénétie julienne": "Frioul-Vénétie Julienne",
    "friuli venezia giulia": "Frioul-Vénétie Julienne",
    "marche": "Marches",
    "pouille": "Pouilles", "pouilles": "Pouilles",
    "toscane": "Toscane", "toscana": "Toscane",
    "sicile": "Sicile", "sicilia": "Sicile",
    "sardaigne": "Sardaigne", "sardegna": "Sardaigne",
    "campanie": "Campanie", "campania": "Campanie",
    "ligurie": "Ligurie", "liguria": "Ligurie",
    "abruzzes": "Abruzzes", "abruzzo": "Abruzzes",
    "vénétie": "Vénétie", "venetie": "Vénétie", "veneto": "Vénétie",
    "basilicate": "Basilicate", "basilicata": "Basilicate",
    "piémont": "Piémont", "piemont": "Piémont", "piemonte": "Piémont",
    "lombardie": "Lombardie", "lombardia": "Lombardie",
    "trentin-haut-adige": "Trentin-Haut-Adige", "trentino-alto adige": "Trentin-Haut-Adige",
    "val d'aoste": "Vallée d'Aoste", "vallée d'aoste": "Vallée d'Aoste", "valle d'aosta": "Vallée d'Aoste",
    "molise": "Molise",
    "calabre": "Calabre", "calabria": "Calabre",
    "émilie-romagne": "Émilie-Romagne", "emilie-romagne": "Émilie-Romagne", "emilia-romagna": "Émilie-Romagne",
    "sintra": "Lisbonne (Sintra)",
    "hollande du nord": "Hollande-Septentrionale",
    "castille-et-león": "Castille-et-León",
    "carinthie": "Carinthie",
}


# ── France : départements / provinces → région officielle ─────────────────────
_FR_REGIONS = {
    "nouvelle-aquitaine": "Nouvelle-Aquitaine",
    "occitanie": "Occitanie",
    "auvergne-rhône-alpes": "Auvergne-Rhône-Alpes",
    "bourgogne-franche-comté": "Bourgogne-Franche-Comté",
    "bourgogne-franche-comte": "Bourgogne-Franche-Comté",
    "grand est": "Grand Est",
    "bretagne": "Bretagne",
    "normandie": "Normandie",
    "hauts-de-france": "Hauts-de-France",
    "île-de-france": "Île-de-France",
    "ile-de-france": "Île-de-France",
    "pays de la loire": "Pays de la Loire",
    "centre-val de loire": "Centre-Val de Loire",
    "provence-alpes-côte d'azur": "Provence-Alpes-Côte d'Azur",
    "provence-alpes-cote d'azur": "Provence-Alpes-Côte d'Azur",
    "corse": "Corse",
}
_FR_DEPT_TO_REGION = {
    "pyrénées-atlantiques": "Nouvelle-Aquitaine",
    "dordogne": "Nouvelle-Aquitaine",
    "charente-maritime": "Nouvelle-Aquitaine",
    "lot": "Occitanie",
    "béarn": "Nouvelle-Aquitaine",
}


def normalize_region(pays: str, region: str) -> str:
    """Ramène une région à un nom administratif cohérent (variantes → nom officiel FR)."""
    r = (region or "").strip()
    if not r:
        return ""
    key = r.lower()
    if key in _REGION_CANON:
        return _REGION_CANON[key]
    # France : le champ peut mélanger "Région, Département (code)" ou "Dépt (province)".
    # On extrait la région officielle par containment, puis on retombe sur le département.
    if pays and pays.lower().startswith("france"):
        for k, v in _FR_REGIONS.items():
            if k in key:
                return v
        for k, v in _FR_DEPT_TO_REGION.items():
            if k in key:
                return v
    # Multi-régions "A, B, C" → normaliser chaque composant, dédup en gardant l'ordre
    if "," in r:
        parts = []
        for part in r.split(","):
            n = normalize_region(pays, part)
            if n and n not in parts:
                parts.append(n)
        return ", ".join(parts)
    return r  # déjà un nom officiel ou région non cartographiée → tel quel


def _name_key(name: str) -> str:
    """Clé de déduplication : nom normalisé (minuscules, sans accents, espaces réduits)."""
    import unicodedata
    s = unicodedata.normalize("NFKD", name or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(s.lower().split())


def slugify(name: str) -> str:
    """Slug sûr pour URL/nom de fichier : [A-Za-z0-9._-], sans accents, tronqué à 40.

    Doit correspondre à la regex de /api/place : `[A-Za-z0-9._-]+`.
    """
    import unicodedata
    s = unicodedata.normalize("NFKD", name or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9._-]+", "-", s).strip("-")
    return s[:40] or "lieu"


def _dedup_places(places: list[dict]) -> list[dict]:
    """Déduplique les fiches de même nom (ex: brouillon + validé du même lieu).

    On garde validé > brouillon > confiance > nom. Les lieux aux noms différents
    (ex: « Village de Piediluco » vs « Lago di Piediluco ») sont tous conservés.
    """
    best: dict[str, dict] = {}
    for p in sorted(
        places,
        key=lambda p: (
            p.get("status") != "validated",      # validé d'abord
            -(float(p.get("confidence") or 0)),  # puis confiance décroissante
            p.get("name", ""),
        ),
    ):
        best.setdefault(_name_key(p.get("name")), p)
    kept = list(best.values())
    kept.sort(key=lambda p: (p.get("status") != "validated", p.get("pays", ""), p.get("name", "")))
    return kept


def decouvertes_places() -> list[dict]:
    """Liste les lieux DÉCOUVERTES (drafts + validated_places) avec nom + GPS."""
    places: list[dict] = []
    for status, d in (("validated", DECOUVERTES_BASE / "validated_places"),
                      ("draft", DECOUVERTES_BASE / "drafts")):
        if not d.is_dir():
            continue
        for md in sorted(d.glob("*.md")):
            fm = _read_frontmatter(md)
            gps_raw = str(fm.get("gps", "")).strip().strip('"')
            parts = gps_raw.split(",")
            if len(parts) != 2:
                continue
            try:
                lat, lng = float(parts[0]), float(parts[1])
            except ValueError:
                continue
            name = fm.get("nom_lieu") or md.stem
            places.append({
                "name": name,
                "slug": slugify(name),
                "lat": lat,
                "lng": lng,
                "pays": fm.get("pays", ""),
                "region": fm.get("region", ""),
                "admin_region": normalize_region(fm.get("pays", ""), fm.get("region", "")),
                "ville": fm.get("ville", ""),
                "photo": fm.get("interet_photo"),
                "nature": fm.get("interet_nature"),
                "patrimoine": fm.get("interet_patrimoine"),
                "categorie": fm.get("categorie", ""),
                "confidence": fm.get("confidence"),
                "status": status,
                "path": pka_relative_path(md),
            })
    places.sort(key=lambda p: (p["status"] != "validated", p.get("pays", ""), p["name"]))
    return _dedup_places(places)


def spots_van() -> list[dict]:
    """Liste les spots « se garer » (spots_van/*.md) : parkings + aires CC par ville."""
    d = DECOUVERTES_BASE / "spots_van"
    spots: list[dict] = []
    if not d.is_dir():
        return spots
    for md in sorted(d.glob("*.md")):
        fm = _read_frontmatter(md)
        gps_raw = str(fm.get("gps", "")).strip().strip('"')
        parts = gps_raw.split(",")
        if len(parts) != 2:
            continue
        try:
            lat, lng = float(parts[0]), float(parts[1])
        except ValueError:
            continue
        spots.append({
            "name": fm.get("nom_spot") or md.stem,
            "ville": fm.get("ville", ""),
            "pays": fm.get("pays", ""),
            "type_aire": fm.get("type_aire", ""),
            "note": fm.get("note"),
            "avis": fm.get("avis"),
            "distance": fm.get("distance_centre_km"),
            "ztl": fm.get("ztl", ""),
            "van_friendly": fm.get("van_friendly", ""),
            "url_p4n": fm.get("url_p4n", ""),
            "lat": lat,
            "lng": lng,
        })
    spots.sort(key=lambda s: (s["ville"], float(s.get("distance") or 999)))
    return spots


def _fiche_body(text: str) -> str:
    parts = text.split("---", 2)
    return parts[2] if len(parts) >= 3 else text


def _fiche_section(body: str, name: str) -> str:
    m = re.search(rf"^## {re.escape(name)}\s*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    return m.group(1).strip() if m else ""


def _place_payload_from_md(md: Path, slug: str) -> dict:
    """Reconstruit le payload « place » (même schéma que data/<slug>.json) depuis une fiche .md."""
    fm = _read_frontmatter(md)
    body = _fiche_body(md.read_text(encoding="utf-8", errors="replace"))
    gps_raw = str(fm.get("gps", "")).strip().strip('"')
    lat = lon = None
    if "," in gps_raw:
        try:
            lat, lon = [float(x.strip()) for x in gps_raw.split(",", 1)]
        except ValueError:
            lat = lon = None

    def _int(k):
        try:
            return int(fm.get(k) or 0)
        except (ValueError, TypeError):
            return 0

    def _float(k):
        try:
            return float(fm.get(k) or 0)
        except (ValueError, TypeError):
            return 0.0

    nom = fm.get("nom_lieu") or fm.get("nom_spot") or md.stem.split("_", 1)[-1]
    return {
        "slug": slug,
        "nom_lieu": nom,
        "pays": fm.get("pays", ""),
        "region": fm.get("region", ""),
        "ville": fm.get("ville", ""),
        "gps": {"lat": lat, "lon": lon} if lat is not None else None,
        "scores": {
            "photo": _int("interet_photo"),
            "nature": _int("interet_nature"),
            "patrimoine": _int("interet_patrimoine"),
            "van": _int("interet_van"),
        },
        "type_lieu": fm.get("type_lieu", fm.get("type", "autre")),
        "confidence": _float("confidence"),
        "action": fm.get("status", "needs_review"),
        "description": _fiche_section(body, "Résumé"),
        "van_info": _fiche_section(body, "Accès minivan"),
        "reserves": [],
        "restaurants": [],
        "attractions": [],
        "media_files": [],
        "source": {"author": fm.get("auteur", ""), "datetime": fm.get("date_capture", ""), "text": ""},
        "date_analyse": fm.get("date_analyse", ""),
    }


def _find_fiche_md(slug: str) -> Path | None:
    """Retrouve la fiche .md dont le slug (nom_lieu/nom_spot) correspond au nom demandé."""
    for d in (DECOUVERTES_BASE / "validated_places", DECOUVERTES_BASE / "drafts",
              DECOUVERTES_BASE / "spots_van"):
        if not d.is_dir():
            continue
        for md in d.glob("*.md"):
            fm = _read_frontmatter(md)
            nom = fm.get("nom_lieu") or fm.get("nom_spot") or md.stem
            if slugify(nom) == slug:
                return md
    return None


def _haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    import math
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def circuit(region: str, start_slug: str = "", end_slug: str = "") -> dict:
    """Ordonne les lieux d'une région en itinéraire (plus proche voisin).

    start_slug / end_slug : point d'entrée / de sortie optionnels (par slug ou nom).
    Défaut : départ au point le plus au nord, fin libre.
    """
    places = [
        p for p in decouvertes_places()
        if (p.get("admin_region") or p.get("region") or "").lower() == (region or "").lower()
    ]
    if not places:
        return {"region": region, "route": [], "total_km": 0.0}

    def find(slug: str):
        if not slug:
            return None
        key = slug.strip().lower()
        for p in places:
            if p["slug"].lower() == key or p["name"].lower() == key:
                return p
        return None

    start = find(start_slug) or max(places, key=lambda p: p["lat"])
    end = find(end_slug)
    if end is start:
        end = None

    ordered = [start]
    remaining = [p for p in places if p is not start and p is not end]
    total = 0.0
    while remaining:
        last = ordered[-1]
        nxt = min(remaining, key=lambda p: _haversine_km(last["lat"], last["lng"], p["lat"], p["lng"]))
        total += _haversine_km(last["lat"], last["lng"], nxt["lat"], nxt["lng"])
        remaining.remove(nxt)
        ordered.append(nxt)
    if end is not None:
        total += _haversine_km(ordered[-1]["lat"], ordered[-1]["lng"], end["lat"], end["lng"])
        ordered.append(end)

    route, cum = [], 0.0
    for i, p in enumerate(ordered):
        leg = 0.0 if i == 0 else _haversine_km(ordered[i - 1]["lat"], ordered[i - 1]["lng"], p["lat"], p["lng"])
        cum += leg
        route.append({
            "name": p["name"], "slug": p["slug"], "lat": p["lat"], "lng": p["lng"],
            "ville": p.get("ville", ""), "categorie": p.get("categorie", ""),
            "leg_km": round(leg, 1), "cum_km": round(cum, 1),
        })
    return {"region": region, "route": route, "total_km": round(total, 1)}


def _xml_escape(s: str) -> str:
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def circuit_gpx(region: str, start_slug: str = "", end_slug: str = "") -> str:
    """Génère un GPX (route ordonnée) importable dans OsmAnd / Google My Maps."""
    c = circuit(region, start_slug, end_slug)
    pts = [
        f'      <rtept lat="{p["lat"]}" lon="{p["lng"]}"><name>{i}. {_xml_escape(p["name"])}</name><desc>{_xml_escape(p.get("ville", ""))}</desc></rtept>'
        for i, p in enumerate(c["route"], 1)
    ]
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<gpx version="1.1" creator="PKA_DECOUVERTES" xmlns="http://www.topografix.com/GPX/1/1">\n'
        f'  <rte>\n    <name>{_xml_escape(region)} — circuit PKA</name>\n'
        + "\n".join(pts)
        + "\n  </rte>\n</gpx>\n"
    )


def circuit_kml(region: str, start_slug: str = "", end_slug: str = "") -> str:
    """Génère un KML (points numérotés + tracé) importable dans Google My Maps."""
    c = circuit(region, start_slug, end_slug)
    marks, coords = [], []
    for i, p in enumerate(c["route"], 1):
        marks.append(
            f'    <Placemark><name>{i}. {_xml_escape(p["name"])}</name>'
            f'<Point><coordinates>{p["lng"]},{p["lat"]},0</coordinates></Point></Placemark>'
        )
        coords.append(f"{p['lng']},{p['lat']},0")
    line = (
        f'    <Placemark><name>Route — {_xml_escape(region)}</name>'
        f'<LineString><tessellate>1</tessellate><coordinates>{" ".join(coords)}</coordinates></LineString></Placemark>'
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<kml xmlns="http://www.opengis.net/kml/2.2">\n'
        '  <Document>\n'
        f'    <name>{_xml_escape(region)} — circuit PKA</name>\n'
        + "\n".join(marks) + "\n" + line + "\n"
        + "  </Document>\n</kml>\n"
    )


def file_index_search_payload(query: str, project_key: str | None, component: str | None, limit: int = 20) -> dict:
    cleaned_query = query.strip()
    if len(cleaned_query) < 2:
        return {"ok": True, "results": []}
    try:
        results = rebuild_file_index.search_index(
            TEAM_DB,
            cleaned_query,
            project_key=project_key or None,
            component=component or None,
            limit=max(1, min(int(limit), 50)),
        )
    except (OSError, sqlite3.DatabaseError) as exc:
        return {"ok": False, "error": f"Index indisponible: {exc}"}
    return {"ok": True, "results": results}


def file_index_filters_payload() -> dict:
    try:
        filters = rebuild_file_index.available_filters(TEAM_DB)
    except (OSError, sqlite3.DatabaseError) as exc:
        return {"ok": False, "error": f"Index indisponible: {exc}", "projects": [], "components": {}}
    return {"ok": True, **filters}


def launch_terminal(model: str) -> None:
    script = f"""
tell application "Terminal"
  activate
  do script {json.dumps(terminal_command(model))}
end tell
"""
    subprocess.run(["osascript", "-e", script], check=True)


def launch_save_prompt() -> None:
    command = f"cd {quote_for_shell(PKA_DIR)} && ./scripts/pka_save.py --interactive"
    script = f"""
tell application "Terminal"
  activate
  do script {json.dumps(command)}
end tell
"""
    subprocess.run(["osascript", "-e", script], check=True)


def active_team_count() -> int:
    with sqlite3.connect(TEAM_DB) as conn:
        row = conn.execute("select count(*) from members where status='active'").fetchone()
    return int(row[0])


def directory_items(path: Path, limit: int | None = None) -> list[dict]:
    if not path.exists():
        return []
    items = sorted(path.iterdir(), key=lambda item: item.stat().st_mtime, reverse=True)
    if limit is not None:
        items = items[:limit]
    return [
        {
            "name": item.name,
            "path": str(item.relative_to(JCH_INBOX_DIR)) if item.is_relative_to(JCH_INBOX_DIR) else str(item),
            "type": "directory" if item.is_dir() else "file",
            "modified": item.stat().st_mtime,
        }
        for item in items
        if item.name != ".DS_Store"
    ]


def latest_daily_note() -> str | None:
    daily = PKA_DIR / "wiki" / "Daily"
    notes = [item for item in daily.rglob("*.md") if item.is_file()]
    if not notes:
        return None
    return max(notes, key=lambda item: item.stat().st_mtime).name


def clear_kanban_cache() -> None:
    _KANBAN_CARDS_CACHE["timestamp"] = 0.0
    _KANBAN_CARDS_CACHE["cards"] = None


def _all_kanban_cards() -> list[dict]:
    cached_cards = _KANBAN_CARDS_CACHE.get("cards")
    cached_at = float(_KANBAN_CARDS_CACHE.get("timestamp") or 0.0)
    if isinstance(cached_cards, list) and time.monotonic() - cached_at < KANBAN_CACHE_TTL_SECONDS:
        return list(cached_cards)

    cards = pka_kanban_source.load_cards()
    _KANBAN_CARDS_CACHE["timestamp"] = time.monotonic()
    _KANBAN_CARDS_CACHE["cards"] = list(cards)
    return cards


def kanban_snapshot() -> dict:
    schema = pka_kanban_schema.load_schema()
    empty_summary = {
        "totals": {status: 0 for status in schema["statuses"]},
        "blocked": 0,
        "awaiting_jch": 0,
        "by_project": {},
    }

    try:
        return pka_kanban_service.build_summary(_all_kanban_cards())
    except Exception as exc:
        empty_summary["error"] = str(exc)
        return empty_summary


def kanban_cards_payload(
    project: str | None,
    status: str | None,
    owner: str | None,
    awaiting_jch_only: bool,
) -> dict:
    try:
        cards = _all_kanban_cards()
        return {
            "ok": True,
            "cards": pka_kanban_service.build_card_list(
                cards,
                project=project or None,
                status=status or None,
                owner=owner or None,
                awaiting_jch_only=awaiting_jch_only,
            ),
        }
    except Exception as exc:
        return {"ok": False, "error": str(exc), "cards": []}


def kanban_filters_payload() -> dict:
    try:
        cards = _all_kanban_cards()
        return {"ok": True, **pka_kanban_service.available_card_filters(cards)}
    except Exception as exc:
        return {"ok": False, "error": str(exc), "projects": [], "statuses": [], "owners": []}


def _truthy_query_flag(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


def inbox_db_counts() -> dict:
    try:
        with sqlite3.connect(TEAM_DB) as conn:
            rows = conn.execute(
                "SELECT status, COUNT(*) FROM inbox GROUP BY status"
            ).fetchall()
        counts = {row[0]: row[1] for row in rows}
        return {
            "inProgress": counts.get("in_progress", 0),
            "delivered": counts.get("delivered", 0),
            "rejected": counts.get("rejected", 0),
        }
    except (OSError, sqlite3.DatabaseError):
        return {"inProgress": 0, "delivered": 0, "rejected": 0}


def cost_snapshot() -> dict:
    """Coût + tokens des appels LLM (table llm_calls), fenêtres 24h / 7j / 30j."""
    try:
        with sqlite3.connect(TEAM_DB) as conn:
            conn.row_factory = sqlite3.Row

            def _one(sql):
                return conn.execute(sql).fetchone()

            agg = _one(
                "SELECT COUNT(*) AS calls, COALESCE(SUM(tokens_in),0) AS tin, "
                "COALESCE(SUM(tokens_out),0) AS tout, COALESCE(SUM(cost_usd),0) AS c30 "
                "FROM llm_calls WHERE ts >= datetime('now','-30 days')"
            )
            c7 = _one("SELECT COALESCE(SUM(cost_usd),0) AS c FROM llm_calls WHERE ts >= datetime('now','-7 days')")
            c1 = _one("SELECT COALESCE(SUM(cost_usd),0) AS c FROM llm_calls WHERE ts >= datetime('now','-1 day')")
            byp = conn.execute(
                "SELECT COALESCE(project,'autre') AS p, COALESCE(SUM(cost_usd),0) AS c "
                "FROM llm_calls WHERE ts >= datetime('now','-30 days') GROUP BY p ORDER BY c DESC"
            ).fetchall()
    except (OSError, sqlite3.DatabaseError):
        return {"ok": False, "error": "llm_calls indisponible"}

    return {
        "ok": True,
        "calls": int(agg["calls"] or 0),
        "tokens_in": int(agg["tin"] or 0),
        "tokens_out": int(agg["tout"] or 0),
        "cost_30d": round(agg["c30"] or 0, 4),
        "cost_7d": round(c7["c"] or 0, 4),
        "cost_24h": round(c1["c"] or 0, 4),
        "by_project": [{"project": r["p"], "cost": round(r["c"] or 0, 4)} for r in byp],
    }


def automation_log(limit: int = 20) -> dict:
    try:
        with sqlite3.connect(TEAM_DB) as conn:
            rows = conn.execute(
                """SELECT memory_name, event_type, body, project_key, created_at
                   FROM memory_log
                   WHERE event_type IN ('cron_ok','cron_error','save','action','decision','deliverable')
                   ORDER BY id DESC LIMIT ?""",
                (limit,),
            ).fetchall()
        return {
            "ok": True,
            "runs": [
                {
                    "name": r[0],
                    "event": r[1],
                    "body": r[2],
                    "project": r[3],
                    "date": r[4],
                }
                for r in rows
            ],
        }
    except (OSError, sqlite3.DatabaseError) as exc:
        return {"ok": False, "error": str(exc), "runs": []}


def dashboard_health() -> dict:
    inbox = [item for item in (JCH_INBOX_DIR / "00_INBOX").iterdir() if item.name != ".DS_Store"] if (JCH_INBOX_DIR / "00_INBOX").exists() else []
    projects = [item for item in (JCH_INBOX_DIR / "03_PROJECTS").iterdir() if item.is_dir()] if (JCH_INBOX_DIR / "03_PROJECTS").exists() else []
    latest = directory_items(PKA_DIR / "TEAM_Inbox", limit=1)
    kanban = kanban_snapshot()
    db_inbox = inbox_db_counts()
    return {
        "ok": True,
        "teamActive": active_team_count(),
        "inboxPending": len(inbox),
        "projectsActive": len(projects),
        "latestDaily": latest_daily_note(),
        "latestDeliverable": latest[0]["name"] if latest else None,
        "inboxInProgress": db_inbox["inProgress"],
        "inboxDelivered": db_inbox["delivered"],
        "inboxRejected": db_inbox["rejected"],
        "kanban": {
            "blocked": kanban["blocked"],
            "awaitingJch": kanban["awaiting_jch"],
            "totals": kanban["totals"],
        },
    }


def m1_status() -> dict:
    """Ping M1 headless via Tailscale."""
    import subprocess
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "2", "100.73.212.110"],
            capture_output=True, text=True, timeout=5
        )
        online = result.returncode == 0
        return {"ok": True, "online": online}
    except Exception:
        return {"ok": True, "online": False}


def slugify_live(value: str, fallback: str = "dobby-live") -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.lower()).strip("-")
    return slug[:80] or fallback


def dashboard_token() -> str:
    env_token = os.environ.get("PKA_DASHBOARD_TOKEN")
    if env_token:
        return env_token.strip()
    DASHBOARD_TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DASHBOARD_TOKEN_FILE.exists():
        DASHBOARD_TOKEN_FILE.write_text(secrets.token_urlsafe(24), encoding="utf-8")
        DASHBOARD_TOKEN_FILE.chmod(0o600)
    return DASHBOARD_TOKEN_FILE.read_text(encoding="utf-8").strip()


def is_loopback_address(address: str) -> bool:
    return address in {"127.0.0.1", "::1", "localhost"} or address.startswith("127.")


def token_from_cookie(cookie_header: str | None) -> str | None:
    if not cookie_header:
        return None
    for part in cookie_header.split(";"):
        name, _, value = part.strip().partition("=")
        if name == "pka_token":
            return value
    return None


def read_openai_api_key() -> str | None:
    env_key = os.environ.get("OPENAI_API_KEY")
    if env_key:
        return env_key.strip()

    for candidate in (
        Path.home() / ".config" / "pka-jch" / "openai_key.txt",
        Path(__file__).resolve().parent / "telegram-bot" / ".env",
    ):
        if not candidate.is_file():
            continue
        if candidate.name == ".env":
            for line in candidate.read_text(encoding="utf-8").splitlines():
                if line.startswith("OPENAI_API_KEY="):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
        else:
            return candidate.read_text(encoding="utf-8").strip()
    return None


def read_env_file_value(path: Path, key: str) -> str | None:
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#") or "=" not in clean:
            continue
        name, value = clean.split("=", 1)
        if name.strip() == key:
            return value.strip().strip('"').strip("'")
    return None


def read_secret_value(env_name: str, file_candidates: tuple[Path, ...] = ()) -> str | None:
    env_value = os.environ.get(env_name)
    if env_value:
        return env_value.strip()

    for candidate in file_candidates:
        if candidate.is_file():
            if candidate.name == ".env":
                value = read_env_file_value(candidate, env_name)
                if value:
                    return value
            else:
                return candidate.read_text(encoding="utf-8", errors="replace").strip()
    return None


def ensure_plane_api_token() -> str | None:
    token = read_secret_value(
        "PKA_PLANE_API_TOKEN",
        (
            Path.home() / ".config" / "pka-jch" / "plane_api_token.txt",
            Path.home() / ".config" / "pka-jch" / "plane_token.txt",
        ),
    )
    if token:
        os.environ["PKA_PLANE_API_TOKEN"] = token
    return token


def json_request(url: str, headers: dict[str, str], timeout: int = 12) -> tuple[int, dict | None, str | None]:
    command = [
        "curl",
        "--silent",
        "--show-error",
        "--write-out",
        "\n%{http_code}",
        url,
    ]
    for name, value in headers.items():
        command.extend(["-H", f"{name}: {value}"])
    try:
        result = subprocess.run(command, check=False, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 0, None, "timeout"

    if result.returncode != 0:
        return 0, None, result.stderr.strip()[:240] or "curl failed"

    body, _, status_text = result.stdout.rpartition("\n")
    try:
        status = int(status_text)
    except ValueError:
        return 0, None, "invalid HTTP response"

    if 200 <= status < 300:
        try:
            return status, json.loads(body) if body else {}, None
        except json.JSONDecodeError as exc:
            return status, None, f"invalid JSON: {exc}"

    try:
        payload = json.loads(body)
        raw_error = payload.get("error") if isinstance(payload, dict) else None
        if isinstance(raw_error, dict):
            message = raw_error.get("message") or payload.get("message") or body
        elif isinstance(raw_error, str):
            message = raw_error
        elif isinstance(payload, dict):
            message = payload.get("message") or body
        else:
            message = body
    except json.JSONDecodeError:
        message = body
    return status, None, (message or f"HTTP {status}")[:240]


def month_window_unix() -> tuple[int, int]:
    now = dt.datetime.now(dt.timezone.utc)
    start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    return int(start.timestamp()), int(now.timestamp())


def sum_openai_costs(payload: dict) -> tuple[float, str]:
    total = 0.0
    currency = "usd"
    for bucket in payload.get("data", []):
        for item in bucket.get("results", []):
            amount = item.get("amount") or {}
            if isinstance(amount, dict):
                value = amount.get("value")
                currency = amount.get("currency", currency)
                try:
                    total += float(value or 0)
                except (TypeError, ValueError):
                    pass
    return total, currency.upper()


def sum_anthropic_costs(payload: dict) -> tuple[float | None, str]:
    total = 0.0
    found = False
    currency = "USD"

    def walk(value: object) -> None:
        nonlocal total, found, currency
        if isinstance(value, dict):
            if isinstance(value.get("currency"), str):
                currency = value["currency"].upper()
            for key in ("amount", "cost", "cost_usd", "total_cost"):
                raw = value.get(key)
                if isinstance(raw, (int, float, str)):
                    try:
                        total += float(raw)
                        found = True
                    except ValueError:
                        pass
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(payload)
    return (total if found else None), currency


def provider_balance_status() -> dict:
    env_path = Path(__file__).resolve().parent / "telegram-bot" / ".env"
    config_dir = Path.home() / ".config" / "pka-jch"
    start_time, end_time = month_window_unix()
    today = dt.datetime.now(dt.timezone.utc).date()
    month_start = today.replace(day=1).isoformat()
    tomorrow = (today + dt.timedelta(days=1)).isoformat()

    providers: list[dict] = []

    deepseek_key = read_secret_value("DEEPSEEK_API_KEY", (env_path,))
    deepseek = {
        "id": "deepseek",
        "label": "DeepSeek",
        "kind": "Solde disponible",
        "configured": bool(deepseek_key),
        "status": "missing",
        "value": "clé absente",
        "detail": "DEEPSEEK_API_KEY non configurée",
        "console_url": "https://platform.deepseek.com/usage",
        "topup_url": "https://platform.deepseek.com/top_up",
    }
    if deepseek_key:
        status, payload, message = json_request(
            "https://api.deepseek.com/user/balance",
            {"Authorization": f"Bearer {deepseek_key}", "Accept": "application/json"},
        )
        if status == 200 and payload:
            infos = payload.get("balance_infos") or []
            amounts = [
                f"{info.get('total_balance')} {info.get('currency')}"
                for info in infos
                if info.get("total_balance") is not None and info.get("currency")
            ]
            deepseek.update({
                "status": "ok" if payload.get("is_available", True) else "warning",
                "value": " · ".join(amounts) or "solde lu",
                "detail": "appel API possible" if payload.get("is_available", True) else "solde insuffisant pour appels API",
            })
        else:
            deepseek.update({"status": "error", "value": "erreur", "detail": message or f"HTTP {status}"})
    providers.append(deepseek)

    openai_key = read_openai_api_key()
    openai = {
        "id": "openai",
        "label": "OpenAI",
        "kind": "Dépense mois",
        "configured": bool(openai_key),
        "status": "missing",
        "value": "clé absente",
        "detail": "OPENAI_API_KEY non configurée",
        "console_url": "https://platform.openai.com/usage",
        "topup_url": "https://platform.openai.com/settings/organization/billing/overview",
    }
    if openai_key:
        query = urlencode({"start_time": start_time, "end_time": end_time, "limit": 31})
        status, payload, message = json_request(
            f"https://api.openai.com/v1/organization/costs?{query}",
            {"Authorization": f"Bearer {openai_key}", "Accept": "application/json"},
        )
        if status == 200 and payload:
            total, currency = sum_openai_costs(payload)
            openai.update({
                "status": "ok",
                "value": f"{total:.2f} {currency}",
                "detail": "coût API depuis le début du mois; pas un solde disponible",
            })
        elif status in {401, 403}:
            openai.update({
                "status": "manual",
                "value": "voir console",
                "detail": "Clé sans droits admin — solde réel disponible sur la console",
            })
        else:
            openai.update({
                "status": "manual",
                "value": "voir console",
                "detail": message or f"HTTP {status} — contrôle manuel requis",
            })
    providers.append(openai)

    anthropic_key = read_secret_value(
        "ANTHROPIC_ADMIN_KEY",
        (config_dir / "anthropic_admin_key.txt", env_path),
    )
    if not anthropic_key:
        anthropic_key = read_secret_value(
            "ANTHROPIC_API_KEY",
            (config_dir / "anthropic_key.txt", env_path),
        )
    anthropic = {
        "id": "anthropic",
        "label": "Anthropic",
        "kind": "Coût mois",
        "configured": bool(anthropic_key),
        "status": "missing",
        "value": "clé absente",
        "detail": "clé Anthropic non configurée",
        "console_url": "https://console.anthropic.com/settings/billing",
        "topup_url": "https://console.anthropic.com/settings/plans",
    }
    if anthropic_key:
        query = urlencode({"starting_at": month_start, "ending_at": tomorrow})
        status, payload, message = json_request(
            f"https://api.anthropic.com/v1/organizations/cost_report?{query}",
            {
                "x-api-key": anthropic_key,
                "anthropic-version": "2023-06-01",
                "Accept": "application/json",
            },
        )
        if status == 200 and payload:
            total, currency = sum_anthropic_costs(payload)
            anthropic.update({
                "status": "ok",
                "value": f"{total:.2f} {currency}" if total is not None else "coût lu",
                "detail": "API Admin Usage/Cost; solde exact → voir console",
            })
        elif status in {401, 403, 404}:
            anthropic.update({
                "status": "manual",
                "value": "voir console",
                "detail": "Pas d'API de solde individuel — contrôle manuel requis",
            })
        else:
            anthropic.update({
                "status": "manual",
                "value": "voir console",
                "detail": message or f"HTTP {status} — contrôle manuel requis",
            })
    providers.append(anthropic)

    google_key = read_secret_value("GOOGLE_API_KEY", (config_dir / "google_key.txt", env_path))
    providers.append({
        "id": "google",
        "label": "Google Gemini",
        "kind": "Facturation Cloud",
        "configured": bool(google_key),
        "status": "manual" if google_key else "missing",
        "value": "voir console" if google_key else "clé absente",
        "detail": "Pas d'API de solde — contrôle manuel via Google Cloud Billing",
        "console_url": "https://console.cloud.google.com/billing",
        "topup_url": "https://console.cloud.google.com/billing",
    })

    openrouter_key = None
    key_file = config_dir / "openrouter_key.txt"
    if key_file.is_file():
        openrouter_key = key_file.read_text(encoding="utf-8", errors="replace").strip()
    openrouter = {
        "id": "openrouter",
        "label": "OpenRouter",
        "kind": "Crédit pré-payé",
        "configured": bool(openrouter_key),
        "status": "missing",
        "value": "clé absente",
        "detail": "OPENROUTER_API_KEY non configurée",
        "console_url": "https://openrouter.ai/credits",
        "topup_url": "https://openrouter.ai/credits",
    }
    if openrouter_key:
        status, payload, message = json_request(
            "https://openrouter.ai/api/v1/auth/key",
            {"Authorization": f"Bearer {openrouter_key}", "Accept": "application/json"},
        )
        if status == 200 and payload:
            d = payload.get("data", {})
            credits = d.get("limit_remaining", d.get("credits", 0))
            usage = d.get("usage_monthly", 0)
            openrouter.update({
                "status": "ok",
                "value": f"{float(credits):.2f} USD",
                "detail": f"Dépense mois: {float(usage):.2f} USD — solde pré-payé",
            })
        else:
            openrouter.update({"status": "error", "value": "erreur", "detail": f"HTTP {status}: {message}" if message else f"HTTP {status}"})
    providers.append(openrouter)

    return {
        "ok": True,
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "providers": providers,
        "sources": {
            "deepseek": "https://api-docs.deepseek.com/api/get-user-balance/",
            "openai": "https://platform.openai.com/docs/api-reference/usage/costs",
            "anthropic": "https://docs.anthropic.com/en/api/usage-cost-api",
            "openrouter": "https://openrouter.ai/docs/api-reference/authentication/key",
        },
    }


def realtime_tools() -> list[dict]:
    return [
        {
            "type": "function",
            "name": "pka_status",
            "description": "Retourne l'etat du systeme PKA: equipe, inbox, projets, derniere note et dernier livrable.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
        {
            "type": "function",
            "name": "read_inbox",
            "description": "Liste les fichiers en attente dans JCH_Inbox/00_INBOX.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
        {
            "type": "function",
            "name": "search_wiki",
            "description": "Cherche un terme dans les fichiers Markdown du wiki PKA.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Terme a chercher."},
                    "limit": {"type": "integer", "minimum": 1, "maximum": 8, "default": 5},
                },
                "required": ["query"],
                "additionalProperties": False,
            },
        },
        {
            "type": "function",
            "name": "create_daily_note",
            "description": "Ajoute une note dans la daily note du jour. Non destructif: ajoute a la fin du fichier.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Titre court de la note."},
                    "content": {"type": "string", "description": "Contenu a sauvegarder."},
                },
                "required": ["title", "content"],
                "additionalProperties": False,
            },
        },
        {
            "type": "function",
            "name": "save_team_inbox",
            "description": "Sauve un livrable Markdown dans TEAM_Inbox.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "Titre du livrable."},
                    "content": {"type": "string", "description": "Contenu Markdown du livrable."},
                },
                "required": ["title", "content"],
                "additionalProperties": False,
            },
        },
        {
            "type": "function",
            "name": "prepare_model_brief",
            "description": "Prepare un brief Markdown pour un modele cible externe comme Claude, Gemini ou Codex. Ne lance pas le modele.",
            "parameters": {
                "type": "object",
                "properties": {
                    "target": {"type": "string", "description": "Modele ou outil cible: Claude, Gemini, Codex, OpenAI, Auto."},
                    "task": {"type": "string", "description": "Tache a confier."},
                    "context": {"type": "string", "description": "Contexte utile pour le modele cible."},
                },
                "required": ["target", "task"],
                "additionalProperties": False,
            },
        },
    ]


def realtime_instructions(model_target: str) -> str:
    return f"""Tu es Dobby, orchestrateur PKA de JCH. Reponds en francais par defaut, de facon courte et naturelle a l'oral.
Tu es l'interface vocale transversale du systeme. Modele cible demande par JCH: {model_target}.
Si une demande exige une action PKA, utilise les tools disponibles. Les tools sont limites a des actions non destructives.
Pour Claude, Gemini, Codex ou un autre moteur: explique que tu peux preparer et sauvegarder le brief; ne pretends pas avoir lance le modele sauf si un tool le confirme.
Demande confirmation avant toute action sensible. Resume les actions sauvegardees avec le chemin du fichier quand le tool le retourne."""


def build_realtime_session(voice: str, model_target: str) -> dict:
    selected_voice = voice if voice in REALTIME_VOICES else REALTIME_DEFAULT_VOICE
    if selected_voice not in REALTIME_VOICES:
        selected_voice = "marin"
    return {
        "type": "realtime",
        "model": REALTIME_MODEL,
        "instructions": realtime_instructions(model_target),
        "audio": {
            "input": {
                "turn_detection": {
                    "type": "server_vad",
                    "create_response": True,
                    "interrupt_response": True,
                }
            },
            "output": {"voice": selected_voice},
        },
        "tools": realtime_tools(),
        "tool_choice": "auto",
    }


def post_realtime_call(sdp: str, voice: str, model_target: str) -> tuple[int, str, str]:
    api_key = read_openai_api_key()
    if not api_key:
        return 500, "text/plain; charset=utf-8", "OPENAI_API_KEY introuvable cote serveur."

    session = json.dumps(build_realtime_session(voice, model_target), ensure_ascii=False)

    try:
        with tempfile.TemporaryDirectory(prefix="pka-realtime-") as tmpdir:
            sdp_path = Path(tmpdir) / "offer.sdp"
            session_path = Path(tmpdir) / "session.json"
            sdp_path.write_text(sdp, encoding="utf-8")
            session_path.write_text(session, encoding="utf-8")
            command = [
                "curl",
                "--silent",
                "--show-error",
                "--write-out",
                "\n%{http_code}\n%{content_type}",
                "https://api.openai.com/v1/realtime/calls",
                "-H",
                f"Authorization: Bearer {api_key}",
                "-F",
                f"sdp=<{sdp_path};type=application/sdp",
                "-F",
                f"session=<{session_path};type=application/json",
            ]
            result = subprocess.run(
                command,
                check=False,
                capture_output=True,
                text=True,
                timeout=45,
            )
    except subprocess.TimeoutExpired:
        return 504, "text/plain; charset=utf-8", "Timeout OpenAI Realtime."

    if result.returncode != 0:
        return 502, "text/plain; charset=utf-8", f"Connexion OpenAI impossible: {result.stderr.strip()}"

    body_and_meta = result.stdout.rsplit("\n", 2)
    if len(body_and_meta) != 3:
        return 502, "text/plain; charset=utf-8", result.stdout or "Reponse OpenAI illisible."

    response_body, status_text, content_type = body_and_meta
    try:
        status = int(status_text)
    except ValueError:
        status = 502

    return status, content_type or "application/sdp", response_body


def search_wiki(query: str, limit: int = 5) -> dict:
    cleaned_query = query.strip().lower()
    if not cleaned_query:
        return {"ok": False, "error": "query manquant"}
    limit = max(1, min(int(limit or 5), 8))
    results = []
    for path in sorted(WIKI_DIR.rglob("*.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lowered = text.lower()
        index = lowered.find(cleaned_query)
        if index < 0:
            continue
        start = max(0, index - 140)
        end = min(len(text), index + len(cleaned_query) + 220)
        results.append({
            "path": str(path.relative_to(PKA_DIR)),
            "excerpt": " ".join(text[start:end].split()),
        })
        if len(results) >= limit:
            break
    return {"ok": True, "query": query, "results": results}


def append_daily_note(title: str, content: str) -> dict:
    today = dt.date.today()
    directory = WIKI_DIR / "Daily" / f"{today:%Y}" / f"{today:%m}"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{today:%Y-%m-%d}-dobby-live.md"
    timestamp = dt.datetime.now().strftime("%H:%M")
    if not path.exists():
        path.write_text(f"# {today:%Y-%m-%d} — Dobby Live\n\n", encoding="utf-8")
    with path.open("a", encoding="utf-8") as handle:
        handle.write(f"## {timestamp} — {title.strip() or 'Note'}\n\n{content.strip()}\n\n")
    return {"ok": True, "path": str(path.relative_to(PKA_DIR))}


def save_team_inbox(title: str, content: str) -> dict:
    TEAM_INBOX_DIR.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().strftime("%Y-%m-%d")
    path = TEAM_INBOX_DIR / f"{today}_dobby_live_{slugify_live(title)}.md"
    header = f"# {title.strip() or 'Dobby Live'}\n\n_Source : Dobby Live / Realtime 2_\n\n"
    path.write_text(header + content.strip() + "\n", encoding="utf-8")
    return {"ok": True, "path": str(path.relative_to(PKA_DIR))}


def prepare_model_brief(target: str, task: str, context: str = "") -> dict:
    title = f"Brief {target.strip() or 'Auto'} — {task.strip()[:60] or 'Tache'}"
    content = (
        f"**Modele cible :** {target.strip() or 'Auto'}\n\n"
        f"**Tache :** {task.strip()}\n\n"
        f"**Contexte :**\n\n{context.strip() or 'A completer depuis la session Dobby Live.'}\n\n"
        "**Statut :** prepare par Dobby Live, execution externe non lancee.\n"
    )
    return save_team_inbox(title, content)


def run_live_tool(name: str, arguments: dict) -> dict:
    if name == "pka_status":
        return {"ok": True, "status": dashboard_health()}
    if name == "read_inbox":
        return {"ok": True, "items": directory_items(JCH_INBOX_DIR / "00_INBOX")}
    if name == "search_wiki":
        return search_wiki(str(arguments.get("query", "")), int(arguments.get("limit", 5)))
    if name == "create_daily_note":
        return append_daily_note(str(arguments.get("title", "Note Dobby Live")), str(arguments.get("content", "")))
    if name == "save_team_inbox":
        return save_team_inbox(str(arguments.get("title", "Dobby Live")), str(arguments.get("content", "")))
    if name == "prepare_model_brief":
        return prepare_model_brief(
            str(arguments.get("target", "Auto")),
            str(arguments.get("task", "")),
            str(arguments.get("context", "")),
        )
    return {"ok": False, "error": f"Tool non autorise: {name}"}


def _run_script(script_rel: str, args: list[str], timeout: int = 600) -> dict:
    """Exécute un script bin/ en subprocess (jamais shell=True)."""
    script = PKA_DIR / script_rel
    cmd = [sys.executable, str(script)] + args
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=PKA_DIR)
    except subprocess.TimeoutExpired:
        return {"ok": False, "error": f"Timeout ({timeout}s)"}
    return {
        "ok": proc.returncode == 0,
        "returncode": proc.returncode,
        "stdout": (proc.stdout or "")[-2000:],
        "stderr": (proc.stderr or "")[-2000:],
    }


def _execute_action(action_id: str, params: dict) -> dict:
    """Exécute une action du catalogue (validation + permission déjà faites)."""
    if action_id == "inbox.route":
        mode = params.get("mode", "dry-run")
        args = []
        if mode == "dry-run":
            args.append("--dry-run")
        elif mode == "archive":
            args.append("--archive")
        return _run_script("bin/pka-route", args)
    if action_id == "transcript":
        args = [params["url"]]
        if params.get("model"):
            args += ["--model", params["model"]]
        if params.get("lang"):
            args += ["--lang", params["lang"]]
        return _run_script("bin/pka-transcript", args, timeout=1800)
    if action_id == "doc.print":
        args = [params["file"], "--dry-run"]
        if params.get("copies"):
            args += ["--copies", str(params["copies"])]
        return _run_script("bin/pka-print", args)
    if action_id == "search":
        q = params["q"]
        scope = params.get("scope", "file,wiki")
        out = {"ok": True, "query": q}
        if "file" in scope:
            out["files"] = file_index_search_payload(q, None, None, 20)
        if "wiki" in scope:
            out["wiki"] = search_wiki(q, 5)
        return out
    if action_id == "session.save":
        launch_save_prompt()
        return {"ok": True, "mode": "terminal"}
    if action_id == "model.launch":
        model = params["model"]
        if model not in MODELS:
            return {"ok": False, "error": f"Modele non autorise: {model}"}
        launch_terminal(model)
        return {"ok": True, "model": model, "label": MODELS[model]["label"]}
    if action_id == "status":
        return {"ok": True, "status": dashboard_health()}
    if action_id == "daily.note":
        return append_daily_note(str(params.get("title", "")), str(params.get("content", "")))
    return {"ok": False, "error": f"Action inconnue: {action_id}"}


def team_roster() -> dict:
    """Roster de l'équipe depuis team.db (pour /api/v1/team)."""
    try:
        with sqlite3.connect(TEAM_DB) as conn:
            rows = conn.execute(
                "select name, animal, role, status from members order by name"
            ).fetchall()
        members = [{"name": r[0], "animal": r[1], "role": r[2], "status": r[3]} for r in rows]
        active = sum(1 for m in members if m["status"] == "active")
        return {"ok": True, "count": len(members), "active": active, "members": members}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}


def state_status() -> dict:
    """Fraîcheur des State files depuis state-manifest.yaml (P0 data)."""
    import re as _re
    manifest = PKA_DIR / "_local" / "schema" / "state-manifest.yaml"
    if not manifest.exists():
        return {"ok": False, "error": "state-manifest.yaml absent"}
    text = manifest.read_text(encoding="utf-8")
    states: list[dict] = []
    for block in text.split("- path:")[1:]:
        path = block.split("\n", 1)[0].strip()
        status_m = _re.search(r"status:\s*(\w+)", block)
        thr_m = _re.search(r"threshold_days:\s*(\d+)", block)
        status = status_m.group(1) if status_m else "canonical"
        threshold = int(thr_m.group(1)) if thr_m else 7
        entry = {"path": path, "status": status, "threshold_days": threshold}
        f = PKA_DIR / path
        if f.exists() and status == "canonical":
            age = (time.time() - f.stat().st_mtime) / 86400
            entry["age_days"] = round(age, 1)
            entry["stale"] = age > threshold
        states.append(entry)
    stale = sum(1 for s in states if s.get("stale"))
    return {"ok": True, "states": states, "stale_count": stale}


class DashboardHandler(BaseHTTPRequestHandler):
    server_version = "PKADashboard/1.0"

    def log_message(self, fmt: str, *args: object) -> None:
        print(f"{self.address_string()} - {fmt % args}")

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        query_token = parse_qs(parsed.query).get("token", [""])[0]
        if query_token and secrets.compare_digest(query_token, dashboard_token()):
            clean_location = path or "/harnais.html"
            self.send_response(HTTPStatus.FOUND)
            self.send_header("Location", clean_location)
            self.send_header("Set-Cookie", f"pka_token={query_token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=2592000")
            self.end_headers()
            return

        if path == "/unlock":
            self.send_unlock_page()
            return

        if path == "/api/auth":
            self.send_json({"ok": self.is_authorized_request(), "local": self.is_local_request()})
            return

        if not self.is_authorized_request():
            self.redirect("/unlock")
            return

        if path == "/":
            self.redirect("/harnais.html")
            return

        if path == "/hub.html":
            self.redirect("/harnais.html")
            return

        if path == "/modeles":
            self.redirect("/modeles.html")
            return

        if path == "/organigramme":
            self.redirect("/organigramme.html")
            return

        if path == "/api/models":
            self.send_json({
                name: {
                    "label": data["label"],
                    "command": " ".join(data["command"]),
                    "bg": data["bg"],
                    "fg": data["fg"],
                    "cursor": data["cursor"],
                }
                for name, data in MODELS.items()
            })
            return

        if path == "/api/health":
            self.send_json(dashboard_health())
            return

        if path == "/api/automation":
            self.send_json(automation_log())
            return

        if path == "/api/m1-status":
            self.send_json(m1_status_cached())
            return

        if path == "/api/kanban/summary":
            self.send_json(kanban_snapshot())
            return

        if path == "/api/kanban/cards":
            params = parse_qs(parsed.query)
            awaiting_jch = _truthy_query_flag(params.get("awaiting_jch", ["0"])[0])
            payload = kanban_cards_payload(
                params.get("project", [""])[0].strip() or None,
                params.get("status", [""])[0].strip() or None,
                params.get("owner", [""])[0].strip() or None,
                awaiting_jch,
            )
            self.send_json(payload, HTTPStatus.OK if payload.get("ok", True) else HTTPStatus.SERVICE_UNAVAILABLE)
            return

        if path == "/api/kanban/filters":
            payload = kanban_filters_payload()
            self.send_json(payload, HTTPStatus.OK if payload.get("ok", True) else HTTPStatus.SERVICE_UNAVAILABLE)
            return

        if path == "/api/cost":
            self.send_json(cost_snapshot())
            return

        if path == "/api/provider-balances":
            self.send_json(provider_balance_status_cached())
            return

        if path == "/api/projects":
            self.send_json({"items": directory_items(JCH_INBOX_DIR / "03_PROJECTS")})
            return

        if path == "/api/inbox":
            self.send_json({"items": directory_items(JCH_INBOX_DIR / "00_INBOX")})
            return

        if path == "/api/latest":
            self.send_json({"items": directory_items(PKA_DIR / "TEAM_Inbox", limit=8)})
            return

        if path == "/api/file-index/search":
            params = parse_qs(parsed.query)
            limit_raw = params.get("limit", ["20"])[0] or "20"
            try:
                limit = int(limit_raw)
            except ValueError:
                limit = 20
            payload = file_index_search_payload(
                params.get("q", [""])[0],
                params.get("project_key", [""])[0] or None,
                params.get("component", [""])[0] or None,
                limit,
            )
            status = HTTPStatus.OK if payload.get("ok", True) else HTTPStatus.SERVICE_UNAVAILABLE
            self.send_json(payload, status)
            return

        if path == "/api/file-index/filters":
            payload = file_index_filters_payload()
            status = HTTPStatus.OK if payload.get("ok", True) else HTTPStatus.SERVICE_UNAVAILABLE
            self.send_json(payload, status)
            return

        if path == "/open":
            params = parse_qs(parsed.query)
            raw_path = params.get("path", [""])[0]
            candidate = resolve_file_index_path(raw_path)
            if candidate is None:
                self.send_error(HTTPStatus.FORBIDDEN)
                return
            if params.get("parent", ["0"])[0] == "1":
                candidate = candidate.parent
            self.serve_workspace_path(candidate)
            return

        if path == "/api/live/config":
            self.send_json({
                "ok": True,
                "model": REALTIME_MODEL,
                "voices": sorted(REALTIME_VOICES),
                "defaultVoice": REALTIME_DEFAULT_VOICE if REALTIME_DEFAULT_VOICE in REALTIME_VOICES else "marin",
                "tools": [tool["name"] for tool in realtime_tools()],
            })
            return

        if path == "/api/decouvertes":
            self.send_json({"places": decouvertes_places()})
            return

        if path == "/api/spots":
            self.send_json({"spots": spots_van()})
            return

        if path == "/api/circuit":
            params = parse_qs(parsed.query)
            region = params.get("region", [""])[0].strip()
            start = params.get("start", [""])[0].strip()
            end = params.get("end", [""])[0].strip()
            self.send_json(circuit(region, start, end))
            return

        if path == "/api/circuit.gpx":
            params = parse_qs(parsed.query)
            region = params.get("region", [""])[0].strip()
            start = params.get("start", [""])[0].strip()
            end = params.get("end", [""])[0].strip()
            fname = f"{slugify_live(region) or 'circuit'}.gpx"
            self.send_download(circuit_gpx(region, start, end).encode("utf-8"), "application/gpx+xml", fname)
            return

        if path == "/api/circuit.kml":
            params = parse_qs(parsed.query)
            region = params.get("region", [""])[0].strip()
            start = params.get("start", [""])[0].strip()
            end = params.get("end", [""])[0].strip()
            fname = f"{slugify_live(region) or 'circuit'}.kml"
            self.send_download(circuit_kml(region, start, end).encode("utf-8"), "application/vnd.google-earth.kml+xml", fname)
            return

        if path == "/api/sleep":
            params = parse_qs(parsed.query)
            try:
                lat = float(params.get("lat", ["0"])[0])
                lng = float(params.get("lng", ["0"])[0])
                radius = int(params.get("radius", ["20"])[0])
                top = int(params.get("top", ["5"])[0])
            except (ValueError, IndexError):
                self.send_json({"ok": False, "error": "lat/lng invalides"}, HTTPStatus.BAD_REQUEST)
                return
            if not _PARK4NIGHT_AVAILABLE:
                self.send_json({"ok": False, "error": "park4night indisponible"}, HTTPStatus.SERVICE_UNAVAILABLE)
                return
            try:
                spots = park4night.find_sleep_spots(lat, lng, radius=radius, top_k=top)
            except Exception as exc:  # noqa: BLE001 — on renvoie l'erreur au client
                self.send_json({"ok": False, "error": str(exc)}, HTTPStatus.SERVICE_UNAVAILABLE)
                return
            self.send_json({"ok": True, "spots": spots})
            return

        if path == "/api/place":
            params = parse_qs(parsed.query)
            name = params.get("name", [""])[0].strip()
            if not name or not re.fullmatch(r"[A-Za-z0-9._-]+", name):
                self.send_json({"ok": False, "error": "paramètre name invalide"}, HTTPStatus.BAD_REQUEST)
                return
            data_file = DECOUVERTES_BASE / "data" / f"{name}.json"
            if data_file.is_file():
                try:
                    self.send_json({"ok": True, "place": json.loads(data_file.read_text(encoding="utf-8"))})
                except Exception:
                    self.send_json({"ok": False, "error": "JSON illisible"}, HTTPStatus.SERVICE_UNAVAILABLE)
                return
            # Fallback robuste : reconstruire depuis la fiche .md si le JSON manque
            md = _find_fiche_md(name)
            if md is not None:
                self.send_json({"ok": True, "place": _place_payload_from_md(md, name)})
                return
            self.send_json({"ok": False, "error": "lieu introuvable"}, HTTPStatus.NOT_FOUND)
            return

        # ── Harnais Dobby — /api/v1 (Phase 1) ────────────────────────────────
        if path == "/api/v1/actions":
            self.send_json({"ok": True, "actions": [hub_actions.public_view(a) for a in hub_actions.list_actions()]})
            return

        if path == "/api/v1/jobs":
            self.send_json({"ok": True, "jobs": hub_jobs.list_jobs()})
            return

        if path.startswith("/api/v1/jobs/"):
            job_id = path.rsplit("/", 1)[-1]
            job = hub_jobs.get(job_id)
            if job is None:
                self.send_json({"ok": False, "error": "Job inconnu"}, HTTPStatus.NOT_FOUND)
                return
            self.send_json({"ok": True, "job": job})
            return

        if path == "/api/v1/status":
            self.send_json({"ok": True, "status": dashboard_health()})
            return

        if path == "/api/v1/search":
            params = parse_qs(parsed.query)
            q = params.get("q", [""])[0]
            scope = params.get("scope", ["file,wiki"])[0]
            result = {"ok": True, "query": q}
            if "file" in scope:
                result["files"] = file_index_search_payload(q, None, None, 20)
            if "wiki" in scope:
                result["wiki"] = search_wiki(q, 5)
            self.send_json(result)
            return

        if path == "/api/v1/router":
            params = parse_qs(parsed.query)
            text = params.get("q", [""])[0] or params.get("task", [""])[0]
            if not text:
                self.send_json({"ok": False, "error": "Paramètre q manquant"}, HTTPStatus.BAD_REQUEST)
                return
            data = hub_routing.load()
            self.send_json(hub_routing.resolve(data, text))
            return

        if path == "/api/v1/team":
            self.send_json(team_roster())
            return

        if path == "/api/v1/state":
            self.send_json(state_status())
            return

        self.serve_static(path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        parts = [part for part in parsed.path.split("/") if part]

        if parsed.path == "/unlock":
            body = self.read_request_body().decode("utf-8", errors="replace")
            params = parse_qs(body)
            token = params.get("token", [""])[0].strip()
            if secrets.compare_digest(token, dashboard_token()):
                self.send_response(HTTPStatus.FOUND)
                self.send_header("Location", "/dobby-live.html")
                self.send_header("Set-Cookie", f"pka_token={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=2592000")
                self.end_headers()
            else:
                self.send_unlock_page("Token invalide.")
            return

        if not self.is_authorized_request():
            self.send_json({"ok": False, "error": "Acces PKA verrouille"}, HTTPStatus.UNAUTHORIZED)
            return

        if not self.is_local_request():
            self.send_json({"ok": False, "error": "Lecture seule depuis un appareil distant"}, HTTPStatus.FORBIDDEN)
            return

        if parsed.path == "/api/realtime/call":
            query = parse_qs(parsed.query)
            voice = query.get("voice", [REALTIME_DEFAULT_VOICE])[0]
            model_target = query.get("target", ["Auto"])[0][:40]
            sdp = self.read_request_body().decode("utf-8", errors="replace")
            status, content_type, response_body = post_realtime_call(sdp, voice, model_target)
            self.send_bytes(response_body.encode("utf-8"), HTTPStatus(status), content_type)
            return

        if parsed.path == "/api/live/tool":
            if self.headers.get("X-PKA-Dashboard") != "1":
                self.send_json({"ok": False, "error": "Requete dashboard invalide"}, HTTPStatus.FORBIDDEN)
                return
            try:
                payload = json.loads(self.read_request_body().decode("utf-8"))
            except json.JSONDecodeError:
                self.send_json({"ok": False, "error": "JSON invalide"}, HTTPStatus.BAD_REQUEST)
                return
            result = run_live_tool(str(payload.get("name", "")), payload.get("arguments") or {})
            self.send_json(result)
            return

        if len(parts) in (2, 3) and parts[-2] == "launch":
            if self.headers.get("X-PKA-Dashboard") != "1":
                self.send_json({"ok": False, "error": "Requete dashboard invalide"}, HTTPStatus.FORBIDDEN)
                return

            model = parts[-1]
            if model not in MODELS:
                self.send_json({"ok": False, "error": "Modele non autorise"}, HTTPStatus.BAD_REQUEST)
                return

            try:
                launch_terminal(model)
            except subprocess.CalledProcessError as exc:
                self.send_json(
                    {"ok": False, "error": f"Terminal non lance: {exc}"},
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                )
                return

            self.send_json({"ok": True, "model": model, "label": MODELS[model]["label"]})
            return

        if len(parts) in (1, 2) and parts[-1] == "save":
            if self.headers.get("X-PKA-Dashboard") != "1":
                self.send_json({"ok": False, "error": "Requete dashboard invalide"}, HTTPStatus.FORBIDDEN)
                return
            try:
                launch_save_prompt()
            except subprocess.CalledProcessError as exc:
                self.send_json(
                    {"ok": False, "error": f"Sauvegarde non lancee: {exc}"},
                    HTTPStatus.INTERNAL_SERVER_ERROR,
                )
                return
            self.send_json({"ok": True})
            return

        # ── Harnais Dobby — exécution d'action (Phase 1) ─────────────────────
        if parsed.path.startswith("/api/v1/actions/"):
            action_id = parsed.path.rsplit("/", 1)[-1]
            action = hub_actions.get_action(action_id)
            if action is None:
                self.send_json({"ok": False, "error": f"Action inconnue: {action_id}"}, HTTPStatus.NOT_FOUND)
                return
            body = self.read_request_body()
            try:
                params = json.loads(body.decode("utf-8")) if body else {}
            except json.JSONDecodeError:
                self.send_json({"ok": False, "error": "JSON invalide"}, HTTPStatus.BAD_REQUEST)
                return
            ok, msg = hub_actions.validate_params(action, params)
            if not ok:
                self.send_json({"ok": False, "error": msg}, HTTPStatus.BAD_REQUEST)
                return
            perm = hub_auth.permission_for(
                action.get("permission", "read"),
                self.is_local_request(),
                self.is_authorized_request(),
            )
            if perm != "ok":
                self.send_json({"ok": False, "error": perm}, HTTPStatus.FORBIDDEN)
                return
            job_id = hub_jobs.submit(action_id, _execute_action, action_id, params)
            self.send_json({"ok": True, "job_id": job_id, "action": action_id}, HTTPStatus.ACCEPTED)
            return

        if parsed.path == "/api/v1/route":
            body = self.read_request_body()
            try:
                payload = json.loads(body.decode("utf-8")) if body else {}
            except json.JSONDecodeError:
                self.send_json({"ok": False, "error": "JSON invalide"}, HTTPStatus.BAD_REQUEST)
                return
            text = str(payload.get("q") or payload.get("task") or "")
            if not text:
                self.send_json({"ok": False, "error": "Paramètre q manquant"}, HTTPStatus.BAD_REQUEST)
                return
            data = hub_routing.load()
            self.send_json(hub_routing.resolve(data, text, payload.get("session_model")))
            return

        self.send_json({"ok": False, "error": "Route inconnue"}, HTTPStatus.NOT_FOUND)

    def is_local_request(self) -> bool:
        host = self.client_address[0] if self.client_address else ""
        return is_loopback_address(host)

    def is_authorized_request(self) -> bool:
        if self.is_local_request():
            return True
        parsed = urlparse(self.path)
        query_token = parse_qs(parsed.query).get("token", [""])[0]
        cookie_token = token_from_cookie(self.headers.get("Cookie")) or ""
        expected = dashboard_token()
        return secrets.compare_digest(query_token, expected) or secrets.compare_digest(cookie_token, expected)

    def send_unlock_page(self, error: str = "") -> None:
        error_html = f"<div class='error'>{error}</div>" if error else ""
        html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PKA · Acces</title>
<style>
:root {{ --pka-ivoire: #f8f5f0; --pka-text: #0d0b09; --pka-muted: #6b6560; --pka-line: #e7ded3; --pka-shadow: 0 8px 28px rgba(42, 36, 32, 0.06); --pka-ocre: #c17f3a; --pka-brun: #2a2420; --pka-rouge: #c0392b; }}
body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: var(--pka-ivoire); color: var(--pka-text); }}
main {{ width: min(420px, calc(100vw - 44px)); background: white; border: 1px solid var(--pka-line); box-shadow: var(--pka-shadow); padding: 24px; border-left: 4px solid var(--pka-ocre); }}
h1 {{ margin: 0 0 8px; font-size: 24px; }}
p {{ margin: 0 0 18px; color: var(--pka-muted); font-size: 13px; line-height: 1.5; }}
label {{ display: block; color: var(--pka-muted); font-size: 10px; letter-spacing: 0.1em; text-transform: uppercase; margin-bottom: 7px; }}
input {{ width: 100%; min-height: 42px; border: 1px solid var(--pka-line); padding: 0 12px; font: inherit; }}
button {{ width: 100%; min-height: 42px; margin-top: 12px; border: 0; border-radius: 6px; background: var(--pka-brun); color: white; font: inherit; font-weight: 700; }}
.error {{ border-left: 3px solid var(--pka-rouge); background: #fbfaf8; color: var(--pka-rouge); padding: 10px 12px; margin-bottom: 14px; font-size: 13px; }}
</style>
</head>
<body>
<main>
<h1>Dobby Live</h1>
<p>Acces mobile protege. Entre le token du dashboard PKA pour deverrouiller cette session.</p>
{error_html}
<form method="POST" action="/unlock">
<label for="token">Token</label>
<input id="token" name="token" type="password" autocomplete="current-password" autofocus>
<button type="submit">Deverrouiller</button>
</form>
</main>
</body>
</html>"""
        self.send_bytes(html.encode("utf-8"), HTTPStatus.OK, "text/html; charset=utf-8")

    def serve_static(self, request_path: str) -> None:
        relative = unquote(request_path.lstrip("/"))
        if not relative:
            relative = "01_DASHBOARDS/harnais.html"

        if relative.startswith("assets/"):
            relative = f"01_DASHBOARDS/{relative}"
        elif "/" not in relative and (JCH_INBOX_DIR / relative).is_file():
            relative = relative
        elif "/" not in relative:
            relative = f"01_DASHBOARDS/{relative}"

        candidate = (JCH_INBOX_DIR / relative).resolve()
        try:
            candidate.relative_to(JCH_INBOX_DIR.resolve())
        except ValueError:
            self.send_error(HTTPStatus.FORBIDDEN)
            return

        self.serve_workspace_path(candidate)

    def serve_workspace_path(self, candidate: Path) -> None:
        try:
            relative = pka_relative_path(candidate)
        except ValueError:
            self.send_error(HTTPStatus.FORBIDDEN)
            return

        if candidate.is_dir():
            self.send_directory_index(candidate)
            return

        if not candidate.is_file():
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        content_type = mimetypes.guess_type(candidate.name)[0] or "application/octet-stream"
        data = candidate.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)


    def send_download(self, data: bytes, content_type: str, filename: str) -> None:
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def send_directory_index(self, directory: Path) -> None:
        entries = [item for item in sorted(directory.iterdir(), key=lambda item: (not item.is_dir(), item.name.lower())) if item.name != ".DS_Store"]
        relative = pka_relative_path(directory)
        rows = []
        for item in entries:
            child_path = pka_relative_path(item)
            href = f"/open?{urlencode({'path': child_path})}"
            if item.is_dir():
                href += "&parent=0"
            rows.append(
                "<a class='row' href='{}'><span>{}</span><small>{}</small></a>".format(
                    href.replace("'", "%27"),
                    item.name,
                    "dossier" if item.is_dir() else "fichier",
                )
            )
        body = "\n".join(rows) or "<div class='empty'>Aucun fichier.</div>"
        html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PKA · {relative}</title>
<link rel="stylesheet" href="/01_DASHBOARDS/assets/pka-theme.css">
<style>
body {{ font-family: 'Space Grotesk', sans-serif; margin: 0; background: var(--fond-global); color: var(--texte-clair); }}
main {{ max-width: 980px; margin: 0 auto; padding: 42px 48px 80px; }}
h1 {{ font-size: 24px; margin: 0 0 8px; }}
.path {{ color: var(--texte-mute); font-size: 13px; margin-bottom: 26px; font-family: ui-monospace, monospace; }}
.row {{ display: flex; justify-content: space-between; gap: 20px; padding: 14px 16px; background: var(--carte-bg); border: 1px solid var(--bordure); border-left: 4px solid var(--bordure); color: var(--texte-clair); text-decoration: none; margin-bottom: 8px; border-radius: 6px; }}
.row:hover {{ border-left-color: var(--ocre); background: var(--carte-hover); }}
small {{ color: var(--texte-mute); text-transform: uppercase; letter-spacing: 0.08em; font-size: 10px; }}
.empty {{ background: var(--carte-bg); border: 1px dashed var(--bordure); padding: 18px; color: var(--texte-mute); border-radius: 6px; }}
.back {{ display: inline-block; margin-bottom: 24px; color: var(--ocre); text-decoration: none; font-size: 13px; font-weight: 500; }}
.back:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<main>
<a class="back" href="/hub.html">← Retour au hub</a>
<h1>Index dossier</h1>
<div class="path">{relative}</div>
{body}
</main>
</body>
</html>"""
        data = html.encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)



    def redirect(self, location: str) -> None:
        self.send_response(HTTPStatus.FOUND)
        self.send_header("Location", location)
        self.end_headers()

    def send_json(self, payload: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_bytes(data, status, "application/json; charset=utf-8")

    def read_request_body(self) -> bytes:
        length = int(self.headers.get("Content-Length", "0"))
        return self.rfile.read(length) if length else b""

    def send_bytes(self, data: bytes, status: HTTPStatus = HTTPStatus.OK, content_type: str = "application/octet-stream") -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-PKA-Dashboard")
        self.end_headers()
        self.wfile.write(data)




def main() -> None:
    parser = argparse.ArgumentParser(description="Serveur local dashboards PKA")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=int(os.environ.get("PKA_DASHBOARD_PORT", "8787")))
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), DashboardHandler)
    print(f"PKA dashboards: http://{args.host}:{args.port}")
    print("Ctrl+C pour arreter.")
    server.serve_forever()


if __name__ == "__main__":
    main()