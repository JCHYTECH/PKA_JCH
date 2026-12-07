#!/usr/bin/env python3
"""Générateur de TTD.md — le « dérivé » enfin implémenté (P0 data, décision A5).

TTD.md est DÉRIVÉ : produit des blocs `## TTD — Pending` des thread files
(JCH_Inbox/03_PROJECTS/*/thread-*.md). Jamais édité à la main.

Usage :
  python3 scripts/pka_ttd_build.py --check     # exit 0 si TTD.md à jour, 1 si drift
  python3 scripts/pka_ttd_build.py --dry-run   # affiche le TTD généré + drift vs actuel
  python3 scripts/pka_ttd_build.py --write     # écrit TTD.md (explicite)
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = ROOT / "JCH_Inbox" / "03_PROJECTS"
TTD_PATH = PROJECTS_DIR / "TTD.md"

PROJECT_ORDER = [
    "01_AI_IT_TOOLS", "02_PHOTO", "03_WILDNEXUS",
    "07_TRAVELS", "08_VETALYX", "10_FUTURE_INVEST",
    "11_IOT", "12_VENTE_OCCASION",
]

HEADER_TMPL = """# TTD — Vue consolidée (tous projets)
> **Fichier dérivé** — généré par `scripts/pka_ttd_build.py` depuis les seuls blocs `TTD — Pending` des thread files. Ne pas éditer à la main.
> `last_updated: {stamp}` — régénéré automatiquement"""


def find_thread_files(project_dir: Path) -> list[Path]:
    if not project_dir.exists():
        return []
    return sorted(project_dir.glob("thread-*.md"))


def extract_pending(thread_file: Path) -> list[str]:
    """Lignes `- [ ]` du bloc `## TTD — Pending` (jusqu'au prochain `## `)."""
    lines = thread_file.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    in_block = False
    for line in lines:
        if line.startswith("## TTD — Pending"):
            in_block = True
            continue
        if in_block:
            if line.startswith("## "):
                break
            s = line.strip()
            if s.startswith("- ["):
                out.append(s)
    return out


def build() -> dict[str, list[str]]:
    """{projet: [lignes pending]}"""
    out: dict[str, list[str]] = {}
    for proj in PROJECT_ORDER:
        tfs = find_thread_files(PROJECTS_DIR / proj)
        if not tfs:
            continue
        items: list[str] = []
        for tf in tfs:
            items.extend(extract_pending(tf))
        out[proj] = items
    return out


def render(projects: dict[str, list[str]]) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    parts = [HEADER_TMPL.format(stamp=stamp).rstrip()]
    for proj in PROJECT_ORDER:
        if proj not in projects:
            continue
        tfs = find_thread_files(PROJECTS_DIR / proj)
        parts.append(f"\n## {proj}\n")
        for tf in tfs:
            parts.append(f"Source : `{proj}/{tf.name}`\n")
        parts.extend(projects[proj])
    return "\n".join(parts).rstrip() + "\n"


def parse_current() -> dict[str, list[str]]:
    """Lit le TTD.md actuel → {projet: [lignes `- [ …`]}"""
    out: dict[str, list[str]] = {}
    current_proj: str | None = None
    for line in TTD_PATH.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            current_proj = line[3:].strip()
            out[current_proj] = []
        elif line.strip().startswith("- [") and current_proj:
            out[current_proj].append(line.strip())
    return out


def drift(generated: dict, current: dict) -> list[str]:
    d: list[str] = []
    for p in sorted(set(generated) | set(current)):
        g = set(generated.get(p, []))
        c = set(current.get(p, []))
        for x in sorted(g - c):
            d.append(f"+ {p}: {x}")
        for x in sorted(c - g):
            d.append(f"- {p}: {x}")
    return d


def main() -> int:
    ap = argparse.ArgumentParser(description="Générateur TTD.md")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    gen = build()
    current = parse_current()

    if args.check:
        d = drift(gen, current)
        if d:
            print(f"DRIFT TTD.md — {len(d)} écarts :")
            for x in d:
                print("  " + x)
            return 1
        print("TTD.md à jour (aucun drift).")
        return 0

    if args.write:
        TTD_PATH.write_text(render(gen), encoding="utf-8")
        print(f"TTD.md réécrit : {TTD_PATH}")
        return 0

    # dry-run (défaut)
    rendered = render(gen)
    d = drift(gen, current)
    n_tasks = sum(len(v) for v in gen.values())
    print(rendered)
    print(f"\n—— DRIFT vs TTD.md actuel — {len(d)} écarts ——")
    for x in d:
        print("  " + x)
    print(f"{n_tasks} tâches générées depuis {len(gen)} thread files.")
    return 0 if not d else 1


if __name__ == "__main__":
    raise SystemExit(main())