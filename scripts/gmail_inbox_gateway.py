#!/usr/bin/env python3
"""gmail_inbox_gateway.py — Capture déterministe des mails adressés à Dobby.

Remplace `gmail_imap_processor.py` (routage par mots-clés, lecture seule) par :

- **Routage DÉTERMINISTE** via le suffixe de l'alias Gmail
  `jc.havaux+dobby+<projet>@gmail.com` — on lit le champ `To`, zéro devinette.
  Sans suffixe → « Autres ».
- **Clôture (write)** : marque lu + archive les mails traités. Le write ne
  s'applique QU'AUX mails adressés à `+dobby*` (canal explicite de JC).
  Le reste de la boîte (mails normaux) n'est **jamais touché** : observé
  uniquement par le digest quotidien.

Compte : `jc.havaux@gmail.com` (IMAP + mot de passe d'application).

Usage :
  python3 scripts/gmail_inbox_gateway.py --dry-run   # capture sans écrire ni archiver
  python3 scripts/gmail_inbox_gateway.py             # run complet (écrit + archive + notifie)
"""

from __future__ import annotations

import argparse
import email
import imaplib
import json
import os
import re
import ssl
import sys
import urllib.request
from datetime import datetime
from email.header import decode_header, make_header
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gmail_common import parse_message, slugify  # noqa: E402

PKA_DIR = Path(__file__).resolve().parent.parent
APP_PASSWORD_FILE = Path("~/.config/pka-jch/gmail_app_password.txt").expanduser()
OUTPUT_ROOT = PKA_DIR / "JCH_Inbox" / "00_INBOX" / "email_triage"
STATE_PATH = PKA_DIR / "_local" / "gmail_inbox_gateway_state.json"

IMAP_HOST = "imap.gmail.com"
ACCOUNT = "jc.havaux@gmail.com"
SEARCH = "is:unread in:inbox"
MAX_SCAN = 60
NTFY_TOPIC = "jch-mail-digest-cnfbzcvqi9lg"
NOTIFY_START_HOUR = 8
NOTIFY_END_HOUR = 22

# Routage déterministe : suffixe de l'alias `+dobby+<suffixe>` -> projet PKA.
PROJECT_BY_SUFFIX = {
    "vetalyx": "VETALYX",
    "arteon": "ARTEON",
    "admin": "ADMIN",
    "iot": "IOT",
    "invest": "FUTURE_INVEST",
    "futureinvest": "FUTURE_INVEST",
    "travels": "TRAVELS",
    "wildnexus": "WILDNEXUS",
    "photo": "PHOTO_NATURE",
    "unsubscribe": "_UNSUBSCRIBE",
}
DEFAULT_PROJECT = "Autres"


def get_app_password() -> str:
    env = os.environ.get("GMAIL_APP_PASSWORD", "").strip()
    if env:
        return env
    if APP_PASSWORD_FILE.exists():
        return APP_PASSWORD_FILE.read_text(encoding="utf-8").strip()
    raise RuntimeError(
        "Mot de passe d'application introuvable : ~/.config/pka-jch/gmail_app_password.txt"
    )


def decode_header_value(value: str) -> str:
    try:
        return str(make_header(decode_header(value)))
    except Exception:
        return value or ""


def route_by_to(to_raw: str) -> str | None:
    """Retourne le projet si le mail est adressé à +dobby*, sinon None.

    Exemples :
      jc.havaux+dobby@gmail.com            -> "Autres"
      jc.havaux+dobby+vetalyx@gmail.com    -> "VETALYX"
      jc.havaux@gmail.com                  -> None (pas du courrier Dobby)
    """
    to_lower = decode_header_value(to_raw or "").lower()
    m = re.search(r"\+dobby(?:\+([a-z0-9_-]+))?@", to_lower)
    if not m:
        return None
    suffix = m.group(1)
    return PROJECT_BY_SUFFIX.get(suffix, DEFAULT_PROJECT)


def load_state() -> set[str]:
    if STATE_PATH.exists():
        try:
            return set(json.loads(STATE_PATH.read_text(encoding="utf-8")).get("seen_uids", []))
        except Exception:
            pass
    return set()


def save_state(seen: set[str]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(
        json.dumps({"seen_uids": sorted(seen)}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def connect() -> imaplib.IMAP4_SSL:
    mbox = imaplib.IMAP4_SSL(IMAP_HOST)
    mbox.login(ACCOUNT, get_app_password())
    return mbox


def fetch_unread(mbox: imaplib.IMAP4_SSL) -> list[dict]:
    """Liste les non-lus avec From/To/Subject/Date (lecture seule, PEEK)."""
    mbox.select("INBOX", readonly=True)
    typ, data = mbox.uid("search", None, "X-GM-RAW", f'"{SEARCH}"')
    if typ != "OK":
        raise RuntimeError(f"Recherche échouée : {SEARCH}")
    uids = [u.decode() for u in data[0].split()] if data and data[0] else []
    uids = uids[-MAX_SCAN:]

    emails: list[dict] = []
    for uid in uids:
        typ, d = mbox.uid("fetch", uid, "(BODY.PEEK[HEADER.FIELDS (FROM TO SUBJECT DATE)])")
        if typ != "OK":
            continue
        raw = b""
        for item in d:
            if isinstance(item, tuple) and isinstance(item[1], (bytes, bytearray)):
                raw = bytes(item[1])
                break
        if not raw:
            continue
        msg = email.message_from_bytes(raw)
        emails.append({
            "uid": uid,
            "subject": decode_header_value(msg.get("Subject", "(sans objet)")),
            "to": decode_header_value(msg.get("To", "")),
            "date": msg.get("Date", ""),
        })
    return emails


def fetch_raw(mbox: imaplib.IMAP4_SSL, uid: str) -> bytes | None:
    typ, d = mbox.uid("fetch", uid, "(BODY.PEEK[])")
    if typ != "OK":
        return None
    for item in d:
        if isinstance(item, tuple) and isinstance(item[1], (bytes, bytearray)):
            return bytes(item[1])
    return None


def save_message(project: str, raw: bytes, uid: str) -> list[str]:
    meta = parse_message(raw)
    d = OUTPUT_ROOT / project
    d.mkdir(parents=True, exist_ok=True)
    dt = meta["date"]
    stem = f"{dt:%Y-%m-%d_%H%M%S}_{slugify(meta['subject'])}"
    written = []

    md = f"# {meta['subject']}\n\n"
    md += f"- **De :** {meta['sender']}\n"
    md += f"- **Date :** {dt.isoformat(timespec='seconds')}\n"
    md += f"- **UID :** {uid}\n"
    md += f"- **Projet :** {project}\n"
    if meta["attachments"]:
        md += f"- **Pièces jointes :** {', '.join(fn for fn, _ in meta['attachments'])}\n"
    md += "\n---\n\n" + meta["body"] + "\n"
    (d / f"{stem}.md").write_text(md, encoding="utf-8")
    written.append(f"{project}/{stem}.md")

    (d / f"{stem}.eml").write_bytes(raw)
    written.append(f"{project}/{stem}.eml")

    for fname, payload in meta["attachments"]:
        safe = re.sub(r"[^A-Za-z0-9._-]+", "_", fname)
        (d / f"{stem}_PJ_{safe}").write_bytes(payload)
        written.append(f"{project}/{stem}_PJ_{safe}")

    return written


def mark_read_archive(mbox: imaplib.IMAP4_SSL, uid: str) -> bool:
    """Marque lu + archive (retire de la boîte de réception). Gmail X-GM-LABELS."""
    try:
        # fetch_unread a sélectionné INBOX en readonly → re-sélectionner en
        # lecture-écriture, sinon STORE échoue silencieusement (réponse NO).
        mbox.select("INBOX", readonly=False)
        typ_seen, _ = mbox.uid("STORE", uid, "+FLAGS", "\\Seen")
        typ_arch, _ = mbox.uid("STORE", uid, "-X-GM-LABELS", "\\Inbox")
        return typ_seen == "OK"
    except Exception:
        return False


def push_ntfy(title: str, message: str) -> bool:
    try:
        payload = json.dumps({
            "topic": NTFY_TOPIC, "title": title, "message": message,
            "priority": 3, "tags": ["email"],
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://ntfy.sh", data=payload,
            headers={"Content-Type": "application/json"},
        )
        urllib.request.urlopen(req, timeout=10, context=ssl.create_default_context())
        return True
    except Exception:
        return False


def main() -> int:
    ap = argparse.ArgumentParser(description="Capture déterministe des mails +dobby* avec clôture.")
    ap.add_argument("--dry-run", action="store_true", help="Capture sans écrire ni archiver")
    ap.add_argument("--no-push", action="store_true", help="Écrit mais ne notifie pas")
    args = ap.parse_args()

    seen = load_state()
    mbox = connect()
    processed = []

    for m in fetch_unread(mbox):
        project = route_by_to(m["to"])
        if project is None:
            continue  # courrier normal : jamais touché
        if m["uid"] in seen:
            continue  # déjà traité
        processed.append((m, project))

    if not processed:
        mbox.logout()
        return 0

    for m, project in processed:
        raw = fetch_raw(mbox, m["uid"])
        if raw is None:
            continue
        if args.dry_run:
            print(f"[dry-run] {project:14s} | {m['subject'][:60]}")
        else:
            written = save_message(project, raw, m["uid"])
            if mark_read_archive(mbox, m["uid"]):
                seen.add(m["uid"])
                print(f"[OK] {project:14s} | lu+archivé | {m['subject'][:60]} | {', '.join(written)}")
            else:
                print(f"[⚠️ write échoué] {project} | {m['subject'][:60]}")

    if not args.dry_run:
        save_state(seen)
        if not args.no_push:
            now = datetime.now()
            if NOTIFY_START_HOUR <= now.hour < NOTIFY_END_HOUR:
                titles = [f"{m['subject'][:40]}" for m, _ in processed]
                push_ntfy("📬 Dobby mail", " + ".join(titles) if titles else "voir inbox")

    mbox.logout()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
