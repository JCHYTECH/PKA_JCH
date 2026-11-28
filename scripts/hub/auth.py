"""Permissions du harnais Dobby (Phase 1) — 4 niveaux.

public / read / workspace / local (décision A6 : mobile = read seul).
"""
from __future__ import annotations

PERMISSIONS = ("public", "read", "workspace", "local")
_RANK = {p: i for i, p in enumerate(PERMISSIONS)}


def permission_for(required: str, is_local: bool, is_authorized: bool) -> str:
    """Renvoie "ok" si le contexte satisfait `required`, sinon "denied:<niveau>"."""
    required = required if required in PERMISSIONS else "read"
    if required == "public":
        return "ok"
    if not is_authorized:
        return f"denied:{required}"
    if required == "read":
        # lecture autorisée depuis n'importe quel client authentifié (dont mobile)
        return "ok"
    # workspace / local : exigent un client loopback (machine locale)
    if not is_local:
        return f"denied:{required}"
    return "ok"


def satisfies(required: str, granted: str) -> bool:
    """True si `granted` couvre `required` (ordre : public < read < workspace < local)."""
    r = required if required in PERMISSIONS else "read"
    g = granted if granted in PERMISSIONS else "public"
    return _RANK[g] >= _RANK[r]
