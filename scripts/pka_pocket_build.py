#!/usr/bin/env python3
"""pka_pocket_build.py — Régénère les prompts condensés Dobby (pocket + mobile).

La section délimitée par <!-- SNAPSHOT_BEGIN --> / <!-- SNAPSHOT_END --> de chaque
prompt est remplacée par le contenu à jour de `etat-projets.md` (one-pager canonique).
Le reste (identité, règles, persona, profil JC) reste le texte maintenu à la main.

Règle « un champ = un seul écrivain » : l'état des projets a UN seul écrivain
(`etat-projets.md`) ; les prompts condensés ne le dupliquent plus à la main, ils le dérivent.

Usage :
    python3 scripts/pka_pocket_build.py             # régénère les deux prompts
    python3 scripts/pka_pocket_build.py --check     # exit 1 si un snapshot manque/illisible
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ETAT_PROJETS = ROOT / "JCH_Inbox" / "04_PILOTAGE_STRATEGIQUE" / "etat-projets.md"
PROMPT_FILES = [
    ROOT / "JCH_Inbox" / "99_SYSTEM" / "dobby-pocket-prompt.md",
    ROOT / "JCH_Inbox" / "99_SYSTEM" / "dobby-mobile-prompt.md",
]
BEGIN = "<!-- SNAPSHOT_BEGIN -->"
END = "<!-- SNAPSHOT_END -->"
RE_BLOCK = re.compile(rf"{re.escape(BEGIN)}.*?{re.escape(END)}", re.DOTALL)


def snapshot_block() -> str:
    rel = ETAT_PROJETS.relative_to(ROOT)
    if not ETAT_PROJETS.exists():
        body = f"[missing: {rel}]"
    else:
        body = ETAT_PROJETS.read_text(encoding="utf-8").strip()
    stamp = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
    return f"{BEGIN}\n> Snapshot auto-généré le {stamp} depuis `{rel}`.\n\n{body}\n{END}"


def regenerate(path: Path) -> tuple[bool, str]:
    if not path.exists():
        return False, "fichier absent"
    text = path.read_text(encoding="utf-8")
    block = snapshot_block()
    new_text, n = RE_BLOCK.subn(lambda _m: block, text)
    if n == 0:
        return False, "marqueurs SNAPSHOT introuvables"
    if new_text == text:
        return True, "à jour"
    path.write_text(new_text, encoding="utf-8")
    return True, f"régénéré ({len(new_text)} chars)"


def main() -> int:
    if "--check" in sys.argv[1:]:
        problems = []
        for p in PROMPT_FILES:
            if not p.exists():
                problems.append(f"{p.name}: absent")
                continue
            if not RE_BLOCK.search(p.read_text(encoding="utf-8")):
                problems.append(f"{p.name}: marqueurs absents")
        if problems:
            print("\n".join(problems))
            return 1
        print("snapshots OK")
        return 0

    for p in PROMPT_FILES:
        ok, msg = regenerate(p)
        print(f"{'✓' if ok else '✗'} {p.name}: {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
