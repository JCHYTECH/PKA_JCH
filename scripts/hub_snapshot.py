#!/usr/bin/env python3
"""Filet de non-régression du serveur dashboard PKA — Phase 0 du harnais Dobby.

Capture le contrat des routes du serveur (status HTTP + enveloppe JSON + types)
dans une baseline, puis `--diff` compare l'état courant à la baseline.

Usage :
  python3 scripts/hub_snapshot.py --capture      # écrit tmp/contracts/base-<date>.json
  python3 scripts/hub_snapshot.py --diff         # compare → exit 0 (conforme) / 1 (régression)

La normalisation ignore les champs volatiles (dates, timestamps, elapsed…).
Une route qui exige une authentification est capturée sous sa forme non authentifiée
(401) : c'est un contrat stable tant que le refactor ne casse pas le gating d'auth.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_DIR = ROOT / "tmp" / "contracts"
BASE_URL = "http://127.0.0.1:8787"
TIMEOUT = 8

# (chemin, query). On exclut les routes qui exigent des paramètres de domaine
# (/api/place, /api/circuit…) et les routes externes lentes (/api/sleep → park4night).
ROUTES = [
    ("/api/health", ""),
    ("/api/models", ""),
    ("/api/kanban/summary", ""),
    ("/api/kanban/cards", ""),
    ("/api/kanban/filters", ""),
    ("/api/cost", ""),
    ("/api/provider-balances", ""),
    ("/api/projects", ""),
    ("/api/inbox", ""),
    ("/api/latest", ""),
    ("/api/file-index/search", "?q=harnais"),
    ("/api/file-index/filters", ""),
    ("/api/m1-status", ""),
    ("/api/automation", ""),
    ("/api/decouvertes", ""),
    ("/api/spots", ""),
    ("/api/live/config", ""),
    ("/api/auth", ""),
]

VOLATILE_FIELDS = {
    "generated_at", "timestamp", "modified", "elapsed",
    "last_updated", "date", "updated_at",
}


def _type_of(value):
    if isinstance(value, dict):
        return "object"
    if isinstance(value, list):
        return "array"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if value is None:
        return "null"
    return "string"


def _signature(payload):
    """Signature stable d'une réponse JSON (enveloppe + types des clés)."""
    if not isinstance(payload, dict):
        return {"ok": None, "keys": {"<root>": _type_of(payload)}}
    keys = {k: _type_of(v) for k, v in payload.items() if k not in VOLATILE_FIELDS}
    ok = payload.get("ok")
    sig = {"ok": _type_of(ok) if ok is not None else None, "keys": keys}
    data = payload.get("data")
    if isinstance(data, dict):
        sig["data_keys"] = {k: _type_of(v) for k, v in data.items()
                            if k not in VOLATILE_FIELDS}
    return sig


def _fetch(path_with_query: str):
    url = BASE_URL + path_with_query
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            status = resp.status
            ctype = resp.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        status = e.code
        ctype = e.headers.get("Content-Type", "")
    except Exception as e:
        return {"path": path_with_query, "status": None, "error": str(e)}

    entry = {"path": path_with_query, "status": status, "content_type": ctype}
    if "json" in ctype:
        try:
            entry["signature"] = _signature(json.loads(body))
        except json.JSONDecodeError:
            entry["signature"] = None
            entry["raw_preview"] = body[:120]
    else:
        entry["html"] = True
    return entry


def capture():
    return {
        "captured_at": datetime.now(timezone.utc).isoformat(),
        "base_url": BASE_URL,
        "routes": {r + q: _fetch(r + q) for r, q in ROUTES},
    }


def _default_base():
    CONTRACTS_DIR.mkdir(parents=True, exist_ok=True)
    bases = sorted(CONTRACTS_DIR.glob("base-*.json"))
    return bases[-1] if bases else None


def main() -> int:
    ap = argparse.ArgumentParser(description="Filet de non-régression dashboard PKA")
    ap.add_argument("--capture", action="store_true")
    ap.add_argument("--diff", action="store_true")
    ap.add_argument("--base", default=None)
    args = ap.parse_args()

    if args.capture:
        CONTRACTS_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d")
        out = CONTRACTS_DIR / f"base-{stamp}.json"
        out.write_text(json.dumps(capture(), ensure_ascii=False, indent=2),
                       encoding="utf-8")
        print(f"Baseline écrite : {out}")
        print(f"{len(ROUTES)} routes capturées")
        return 0

    if args.diff:
        base_path = Path(args.base) if args.base else _default_base()
        if base_path is None or not base_path.exists():
            print("Aucune baseline trouvée. Lancer d'abord --capture.", file=sys.stderr)
            return 2
        base = json.loads(base_path.read_text(encoding="utf-8"))
        current = capture()
        diffs = []
        for path, b in base["routes"].items():
            c = current["routes"].get(path)
            if c is None:
                diffs.append(f"DISPARUE  {path}")
                continue
            if b.get("status") != c.get("status"):
                diffs.append(f"STATUT    {path}: {b.get('status')} → {c.get('status')}")
            if b.get("signature") != c.get("signature"):
                diffs.append(f"CONTRAT   {path}:\n    base={json.dumps(b.get('signature'), ensure_ascii=False)}\n    now ={json.dumps(c.get('signature'), ensure_ascii=False)}")
        for path in current["routes"]:
            if path not in base["routes"]:
                diffs.append(f"NOUVELLE  {path}")
        if diffs:
            print("REGRESSION DÉTECTÉE :")
            for d in diffs:
                print("  " + d)
            return 1
        print(f"OK — {len(base['routes'])} routes conformes à {base_path}")
        return 0

    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
