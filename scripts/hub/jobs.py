"""Modèle de jobs asynchrones du harnais Dobby (Phase 1).

Jobs en mémoire (thread daemon) + journal SQLite dans team.db (table `hub_actions`),
décision A7 : table dédiée, cycle de vie distinct de la mémoire.
"""
from __future__ import annotations

import json
import sqlite3
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEAM_DB = ROOT / "TEAM" / "team.db"

_JOBS: dict[str, dict] = {}
_LOCK = threading.Lock()


def _init_db(conn: sqlite3.Connection) -> None:
    conn.execute(
        "CREATE TABLE IF NOT EXISTS hub_actions ("
        "job_id TEXT PRIMARY KEY,"
        "action_id TEXT,"
        "state TEXT,"
        "result TEXT,"
        "created_at TEXT,"
        "finished_at TEXT)"
    )


def _log_db(job_id: str, action_id: str, state: str, result) -> None:
    try:
        with sqlite3.connect(TEAM_DB) as conn:
            _init_db(conn)
            conn.execute(
                "INSERT OR REPLACE INTO hub_actions "
                "(job_id, action_id, state, result, created_at, finished_at) "
                "VALUES (?,?,?,?,?,?)",
                (
                    job_id, action_id, state,
                    json.dumps(result, ensure_ascii=False, default=str),
                    datetime.now(timezone.utc).isoformat(),
                    datetime.now(timezone.utc).isoformat(),
                ),
            )
    except Exception:
        # Le journal est best-effort : un job ne doit pas échouer à cause de team.db.
        pass


def submit(action_id: str, fn, *args) -> str:
    """Lance `fn(*args)` dans un thread et retourne un job_id."""
    job_id = uuid.uuid4().hex[:12]
    with _LOCK:
        _JOBS[job_id] = {
            "id": job_id, "action": action_id, "state": "running",
            "created": time.time(), "result": None,
        }
    _log_db(job_id, action_id, "running", None)

    def _run() -> None:
        try:
            result = fn(*args)
            with _LOCK:
                _JOBS[job_id]["state"] = "done"
                _JOBS[job_id]["result"] = result
            _log_db(job_id, action_id, "done", result)
        except Exception as exc:  # noqa: BLE001
            with _LOCK:
                _JOBS[job_id]["state"] = "error"
                _JOBS[job_id]["result"] = {"error": str(exc)}
            _log_db(job_id, action_id, "error", {"error": str(exc)})

    threading.Thread(target=_run, daemon=True).start()
    return job_id


def get(job_id: str) -> dict | None:
    with _LOCK:
        job = _JOBS.get(job_id)
        return dict(job) if job else None


def list_jobs() -> list[dict]:
    with _LOCK:
        return [dict(j) for j in _JOBS.values()]
