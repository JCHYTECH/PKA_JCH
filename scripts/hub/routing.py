"""Résolveur de routage du harnais — 3 niveaux (Phase 2, décision A4).

Lit `docs/system/models-routing.json` (source unique).
Niveau 1 (session)   : modèle de la session courante (pinned, transmis par l'appelant).
Niveau 2 (tâche)     : règle de routage par mots-clés → primary + fallback.
Niveau 3 (exécution) : modèle effectif = primary si sain, sinon fallback.

Module PUR : aucun appel API, aucune dépendance à dashboard_server.
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUTING_PATH = ROOT / "docs" / "system" / "models-routing.json"


def load() -> dict:
    return json.loads(ROUTING_PATH.read_text(encoding="utf-8"))


def normalize(s: str) -> str:
    s = s.lower()
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def find_model(data: dict, model_id: str) -> dict | None:
    for m in data.get("models", []):
        if m.get("id") == model_id:
            return m
    return None


def describe(data: dict, model_id: str) -> dict | None:
    m = find_model(data, model_id)
    if not m:
        return None
    p = data.get("providers", {}).get(m.get("provider"), {})
    return {
        "id": m.get("id"),
        "provider": m.get("provider"),
        "location": "local" if p.get("kind") == "local" else "cloud",
        "host": p.get("host", ""),
        "role": m.get("role"),
        "ctx": m.get("ctx"),
        "usage": m.get("usage"),
    }


def route_task(data: dict, text: str) -> tuple[dict | None, list[str], dict]:
    """Score chaque règle par mots-clés → (rule, matched, default)."""
    t = normalize(text)
    best: dict | None = None
    best_score = 0
    matched: list[str] = []
    for rule in data.get("routing", []):
        score = 0
        hits: list[str] = []
        for kw in rule.get("keywords", []):
            if normalize(kw) in t:
                score += 1
                hits.append(kw)
        if score > best_score:
            best_score = score
            best = rule
            matched = hits
    return best, matched, data.get("routing_default", {})


def resolve(data: dict, text: str, session_model: str | None = None) -> dict:
    """Résolution 3 niveaux → dict prêt pour l'API."""
    rule, matched, default = route_task(data, text)

    if rule:
        task = rule.get("task")
        primary = rule.get("primary")
        fallback = rule.get("fallback", [])
        note = rule.get("note")
    else:
        task = "default"
        primary = default.get("primary")
        fallback = default.get("fallback", [])
        note = "Aucune règle correspondante → défaut"

    return {
        "ok": True,
        "query": text,
        "level": {
            "1_session": session_model,
            "2_task": {"task": task, "note": note, "matched": matched,
                       "primary": primary, "fallback": fallback},
            "3_execution": {"primary": primary, "fallback": fallback},
        },
        "model": describe(data, primary) if primary else None,
        "fallbacks": [describe(data, x) for x in fallback if find_model(data, x)],
    }


def list_models(data: dict) -> list[dict]:
    return [describe(data, m["id"]) for m in data.get("models", []) if m.get("id")]


def list_rules(data: dict) -> list[dict]:
    return [{"task": r.get("task"), "primary": r.get("primary"),
             "fallback": r.get("fallback", [])} for r in data.get("routing", [])]
