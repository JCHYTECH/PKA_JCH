"""gmail_common.py — Utilitaires partagés de parsing email Gmail.

Extraits de `gmail_imap_fetch.py` (archivé 2026-12-02) pour que le gateway
(`gmail_inbox_gateway.py`) n'ait plus à dépendre du script de fetch redondant.
"""
from __future__ import annotations

import email
import re
from datetime import datetime
from email.header import decode_header, make_header
from email.utils import parsedate_to_datetime


def decode_header_value(value: str) -> str:
    try:
        return str(make_header(decode_header(value)))
    except Exception:
        return value or ""


def slugify(text: str, max_len: int = 60) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return slug[:max_len] or "sans-objet"


def iter_parts(msg):
    """Itère sur toutes les parts, en incluant les sous-messages (forwards)."""
    yield msg
    if msg.is_multipart():
        for part in msg.walk():
            yield part
            # les forwards Outlook contiennent un message imbriqué avec leurs PJ
            if part.is_multipart() or part.get_content_maintype() == "message":
                for sub in part.walk():
                    yield sub


def parse_message(raw: bytes) -> dict:
    """Extrait sujet, expéditeur, date, corps et pièces jointes (nom + bytes)."""
    msg = email.message_from_bytes(raw)
    subject = decode_header_value(msg.get("Subject", "(sans objet)"))
    sender = decode_header_value(msg.get("From", ""))
    date_raw = msg.get("Date", "")
    try:
        dt = parsedate_to_datetime(date_raw)
    except Exception:
        dt = datetime.now()

    body_plain = ""
    body_html = ""
    attachments = []  # list[(filename, bytes)]

    seen_attachment_names = set()
    for part in iter_parts(msg):
        ctype = part.get_content_type()
        cdispo = str(part.get("Content-Disposition", "")).lower()
        fname = part.get_filename()

        # pièce jointe (Content-Disposition: attachment) ou PDF/image avec un nom
        is_attachment = "attachment" in cdispo or (fname and ctype not in ("text/plain", "text/html"))
        if fname and is_attachment:
            fname = decode_header_value(fname)
            payload = part.get_payload(decode=True)
            if payload and fname not in seen_attachment_names:
                attachments.append((fname, payload))
                seen_attachment_names.add(fname)
            continue

        if ctype == "text/plain" and not body_plain and not fname:
            try:
                body_plain = part.get_payload(decode=True).decode(
                    part.get_content_charset() or "utf-8", errors="replace"
                )
            except Exception:
                body_plain = ""
        elif ctype == "text/html" and not body_html and not fname:
            try:
                body_html = part.get_payload(decode=True).decode(
                    part.get_content_charset() or "utf-8", errors="replace"
                )
            except Exception:
                body_html = ""

    body = body_plain.strip() or body_html.strip() or "(corps vide)"
    return {
        "subject": subject,
        "sender": sender,
        "date": dt,
        "body": body,
        "attachments": attachments,
    }
