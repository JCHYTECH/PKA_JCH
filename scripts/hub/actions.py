"""Couche Actions du harnais Dobby — catalogue déclaratif (Phase 1).

Lit `docs/system/actions-catalogue.json` (source unique, décision A3).
Module PUR : aucune dépendance à dashboard_server (pas de cycle d'import).
Le dispatch réel (handlers + subprocess) reste dans dashboard_server.py.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOGUE_PATH = ROOT / "docs" / "system" / "actions-catalogue.json"


def load_catalogue() -> list[dict]:
    data = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
    return list(data.get("actions", []))


def list_actions() -> list[dict]:
    return load_catalogue()


def get_action(action_id: str) -> dict | None:
    for action in load_catalogue():
        if action.get("id") == action_id:
            return action
    return None


def action_ids() -> list[str]:
    return [a["id"] for a in load_catalogue()]


def validate_params(action: dict, params: dict) -> tuple[bool, str]:
    """Valide `params` contre `action["params"]`. Renvoie (ok, message)."""
    schema = action.get("params") or {}
    if not isinstance(params, dict):
        return False, "Les paramètres doivent être un objet JSON"
    for name, spec in schema.items():
        if spec.get("required") and name not in params:
            return False, f"Paramètre manquant : {name}"
        if name in params and spec.get("type") == "string" and not isinstance(params[name], str):
            return False, f"Le paramètre {name} doit être une chaîne"
        if name in params and spec.get("type") == "integer":
            try:
                int(params[name])
            except (TypeError, ValueError):
                return False, f"Le paramètre {name} doit être un entier"
        if name in params and "enum" in spec and params[name] not in spec["enum"]:
            return False, f"Valeur invalide pour {name} (attendu : {spec['enum']})"
    return True, ""


def public_view(action: dict) -> dict:
    """Vue exposée par GET /api/v1/actions (sans exposer le runner interne)."""
    return {
        "id": action["id"],
        "label": action["label"],
        "nature": action.get("nature"),
        "permission": action.get("permission", "read"),
        "dry_run_default": action.get("dry_run_default", False),
        "params": action.get("params", {}),
    }
