#!/usr/bin/env python3
"""
photos_pull.py — Exporte les screenshots des albums Apple Photos vers l'inbox PKA.

Usage :
  python3 photos_pull.py                     # incrémental (nouveaux depuis la dernière passe)
  python3 photos_pull.py --full              # tout exporter (backlog initial)
  python3 photos_pull.py --dry-run           # lister sans exporter
  python3 photos_pull.py --albums Sites      # un seul album

Albums → destination (routage) :
  Sites          → JCH_Inbox/00_INBOX/SITES/       (→ inject_sites.py → découverte)
  Ai Know How    → JCH_Inbox/00_INBOX/AI_KNOW_HOW/ (références tech, à router plus tard)

Watermark : _local/photos-pull-state.json (dernière date tirée par album).

Nécessite « Accès complet au disque » (macOS TCC) pour lire la photothèque.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import osxphotos

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "_local" / "photos-pull-state.json"

# clés en minuscules — matching insensible à la casse dans main()
ALBUM_DEST = {
    "sites": ROOT / "JCH_Inbox" / "00_INBOX" / "SITES",
    "ai know how": ROOT / "JCH_Inbox" / "00_INBOX" / "AI_KNOW_HOW",
}


IMG_SUFFIXES = {".jpeg", ".jpg", ".png", ".dng", ".heic", ".webp"}


def scan_seen_stems() -> set[str]:
    """Stems (nom sans extension) des images déjà dans l'inbox — root + sous-dossiers.

    Sert de dédoublonnage extension-agnostique : une capture IMG_1040.PNG dans l'album
    ne sera pas re-tirée si IMG_1040.jpeg traîne déjà dans l'inbox.
    """
    inbox = ROOT / "JCH_Inbox" / "00_INBOX"
    stems: set[str] = set()
    for d in (inbox, inbox / "SITES", inbox / "NOTES", inbox / "AI_KNOW_HOW"):
        if not d.is_dir():
            continue
        for f in d.iterdir():
            if f.is_file() and f.suffix.lower() in IMG_SUFFIXES:
                stems.add(f.stem)
    return stems


def load_state() -> dict:
    if STATE.exists():
        try:
            return json.loads(STATE.read_text())
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def save_state(state: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2))


def main() -> int:
    ap = argparse.ArgumentParser(description="Pull screenshots depuis Apple Photos")
    ap.add_argument("--albums", default="Sites,Ai Know How",
                    help="albums à traiter (séparés par des virgules)")
    ap.add_argument("--full", action="store_true", help="tout exporter (ignore le watermark)")
    ap.add_argument("--dry-run", action="store_true", help="lister sans exporter")
    ap.add_argument("--since", default=None, help="date ISO minimale (ex: 2026-11-01)")
    args = ap.parse_args()

    albums = [a.strip() for a in args.albums.split(",") if a.strip()]
    state = load_state()

    # Stems déjà dans l'inbox — évite de re-tirer des captures déjà routées.
    seen_stems = scan_seen_stems()

    db = osxphotos.PhotosDB()
    # osxphotos 0.78 : db.albums retourne des STRINGS (titres bruts, ex. « SITES »,
    # « AI KNOW HOW »). Ne PAS appeler .title() dessus = str.title() qui casse la casse.
    # Indexer par clé minuscule pour un matching insensible à la casse.
    albums_by_key = {a.strip().lower(): a for a in db.albums}

    grand_total = 0
    for album in albums:
        key = album.strip().lower()
        a = albums_by_key.get(key)
        if a is None:
            dispo = ", ".join(sorted(db.albums))
            print(f"✗ album introuvable : {album} — disponibles : {dispo}")
            continue
        canonical = a
        dest = ALBUM_DEST.get(key)
        if dest is None:
            print(f"✗ pas de destination pour : {album}")
            continue
        dest.mkdir(parents=True, exist_ok=True)

        photos = db.photos(albums=[canonical])
        last = state.get(canonical, {}).get("last_pull")
        if args.since:
            last = args.since
        cutoff = None
        if last and not args.full:
            try:
                cutoff = datetime.fromisoformat(last)
            except ValueError:
                cutoff = None

        new = []
        for p in photos:
            if cutoff and p.date and p.date <= cutoff:
                continue
            # déduplication : skip si le stem est déjà présent dans l'inbox
            fname = p.original_filename or p.filename
            if Path(fname).stem in seen_stems:
                continue
            new.append(p)

        print(f"· {canonical} : {len(new)} nouveau(x) sur {len(photos)} total")
        for p in new:
            fname = p.original_filename or p.filename
            if args.dry_run:
                print(f"    [dry-run] {fname}  ({p.date})")
            else:
                try:
                    exported = p.export(dest, filename=fname)
                    print(f"    ✓ {fname}  ({p.date})")
                except Exception as e:
                    # fallback : export via l'app Photos (télécharge l'original depuis iCloud si « Optimiser le stockage »)
                    try:
                        exported = p.export(dest, filename=fname, use_photos_export=True)
                        print(f"    ✓ {fname}  ({p.date}) [via Photos]")
                    except Exception as e2:
                        print(f"    ✗ {fname} — {str(e2)[:80]}")

        grand_total += len(new)
        # met à jour le watermark (seulement en réel)
        if not args.dry_run and new:
            newest = max((p.date for p in new if p.date), default=None)
            state[canonical] = {"last_pull": newest.isoformat() if newest else datetime.now(timezone.utc).isoformat()}

    if not args.dry_run:
        save_state(state)
    print(f"\nTotal : {grand_total} nouveau(x) à exporter")
    return 0


if __name__ == "__main__":
    sys.exit(main())
