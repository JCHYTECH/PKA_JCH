"""Cache TTL minimal pour le harnais Dobby (Phase 2).

Corrige la pathologie « N appels réseau synchrones par hit » (soldes providers,
ping M1) : la valeur est servie depuis le cache tant qu'elle est fraîche.
"""
from __future__ import annotations

import threading
import time


class TTLCache:
    """Cache en mémoire avec TTL par clé."""

    def __init__(self, ttl_seconds: float):
        self.ttl = ttl_seconds
        self._store: dict[str, tuple[object, float]] = {}
        self._lock = threading.Lock()

    def get(self, key: str):
        with self._lock:
            entry = self._store.get(key)
            if entry and time.monotonic() - entry[1] < self.ttl:
                return entry[0]
            return None

    def set(self, key: str, value) -> None:
        with self._lock:
            self._store[key] = (value, time.monotonic())

    def invalidate(self, key: str | None = None) -> None:
        with self._lock:
            if key is None:
                self._store.clear()
            else:
                self._store.pop(key, None)
