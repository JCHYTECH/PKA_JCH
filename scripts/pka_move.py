#!/usr/bin/env python3
"""pka-move — déplacer un dossier/fichier ET réécrire les références internes.

Objectif : remplacer le couple « git mv + grep + sed + réécriture d'INDEX »
par une seule commande, sûr par défaut (dry-run).

Usage :
  python3 scripts/pka_move.py <src> <dst> [--apply] [--scope <dir>]

- <src>/<dst> : chemins relatifs à la racine PKA
  (ex. JCH_Inbox/03_PROJECTS/08_VETALYX/strategy)
- --dry-run (défaut) : montre le git mv + les fichiers dont les références changeraient.
- --apply          : exécute le déplacement puis réécrit les références.
- --scope          : dossier de recherche (défaut : projet parent auto-détecté).

Réécrit deux formes de référence :
  1. le chemin complet relatif-racine  (JCH_Inbox/.../strategy → .../strategie)
  2. le nom de base utilisé comme préfixe de chemin  (strategy/ → strategie/),
     uniquement suivi de /, ), ` ou " (jamais en plein mot).
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TEXT_EXTS = ("*.md", "*.yaml", "*.yml", "*.py", "*.json", "*.txt", "*.toml")
SKIP_PARTS = {".git", "node_modules", "_local", "__pycache__", "graphify-out", "wiki"}


def detect_project_scope(src: Path) -> Path:
    """Remonte au dossier projet (JCH_Inbox/03_PROJECTS/<PROJET> ou racine sinon)."""
    parts = src.parts
    try:
        idx = parts.index("03_PROJECTS")
        return Path(*parts[: idx + 2])
    except ValueError:
        return src.parent


def find_referencing_files(src: str, scope: Path) -> list[Path]:
    """Fichiers texte contenant le chemin complet ou le nom de base comme préfixe de chemin."""
    base = src.rstrip("/").rsplit("/", 1)[-1]
    hits: list[Path] = []
    for ext in TEXT_EXTS:
        for f in scope.rglob(ext):
            if any(p in SKIP_PARTS for p in f.parts):
                continue
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if src in text or re.search(rf"(?<![A-Za-z0-9_]){re.escape(base)}(?=/)", text):
                hits.append(f)
    return sorted(set(hits))


def rewrite(f: Path, src: str, dst: str) -> bool:
    """Réécrit les références ; retourne True si modifié."""
    text = f.read_text(encoding="utf-8", errors="ignore")
    new = text.replace(src, dst)

    base_src = src.rstrip("/").rsplit("/", 1)[-1]
    base_dst = dst.rstrip("/").rsplit("/", 1)[-1]
    if base_src != base_dst:
        # nom de base comme préfixe de chemin (suivi de / ) ` " ), jamais en plein mot
        new = re.sub(
            rf"(?<![A-Za-z0-9_]){re.escape(base_src)}(?=/|\)|`|\"|>)",
            base_dst,
            new,
        )

    if new != text:
        f.write_text(new, encoding="utf-8")
        return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser(description="pka-move : git mv + réécriture des références")
    ap.add_argument("src", help="chemin source (relatif racine PKA)")
    ap.add_argument("dst", help="chemin destination (relatif racine PKA)")
    ap.add_argument("--apply", action="store_true", help="exécute (défaut : dry-run)")
    ap.add_argument("--scope", default="", help="dossier de recherche (défaut : projet parent)")
    args = ap.parse_args()

    src = args.src.rstrip("/")
    dst = args.dst.rstrip("/")
    src_path = ROOT / src
    dst_path = ROOT / dst

    if not src_path.exists():
        print(f"✗ source introuvable : {src}")
        sys.exit(1)

    scope = (ROOT / args.scope).resolve() if args.scope else detect_project_scope(src_path)
    if not scope.exists():
        scope = ROOT

    print(f"[pka-move] {src}  →  {dst}")
    print(f"[pka-move] scope de recherche : {scope.relative_to(ROOT)}")

    if args.apply:
        try:
            subprocess.run(["git", "-C", str(ROOT), "mv", src, dst], check=True)
            print("  ✓ git mv effectué")
        except subprocess.CalledProcessError:
            subprocess.run(["mv", str(src_path), str(dst_path)], check=True)
            print("  ✓ mv effectué (fichier non tracké)")
    else:
        print(f"  (dry-run) git mv {src} {dst}")

    refs = find_referencing_files(src, scope)
    print(f"  {len(refs)} fichier(s) référencent ce chemin :")
    changed = 0
    for f in refs:
        rel = str(f.relative_to(ROOT))
        if args.apply:
            if rewrite(f, src, dst):
                changed += 1
                print(f"    ✓ {rel}")
            else:
                print(f"    · {rel} (inchangé)")
        else:
            print(f"    → {rel}")

    if args.apply:
        print(f"[pka-move] terminé — {changed} fichier(s) réécrit(s).")
    else:
        print("[pka-move] dry-run — relancez avec --apply pour exécuter.")


if __name__ == "__main__":
    main()
