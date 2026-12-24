"""v4.7.2: every ping between phone and PC, kept in ``steam_cache.db`` so the phones can show a history.

Two directions, each measured by the clock of the side that starts it, so neither clock has to be right:

``up``    the phone asks, the PC answers: the phone's stopwatch, sent here afterwards.
``down``  the PC hands out a *mark* and starts its own stopwatch; the phone sends the mark straight back.

Endpoint ``/api/v1/pings`` (docs/REMOTE_API.md): ``GET`` reads the history, ``POST`` brings measurements
and marks. The document is ``ping_history``: ``{"version": 1, "pings": {"<ms since 1970>-<phone>-<dir>":
[ms, way, name of the phone]}}``. The key makes a measurement that arrives twice count once.
"""
from __future__ import annotations

import re
import secrets
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

from . import cache_store, config as cfg
from .debug_log import dlog_warn

DOC = "ping_history"
VERSION = 1
UP, DOWN = "up", "down"
WAYS = ("home", "tailscale", "cloudflare", "direct")
DAYS_MAX, DAYS_DEFAULT = 3650, 365
KEEP_MAX = 4000             # entries; the oldest go first
SHOTS_MAX = 20              # measurements in one call
PAGE_MAX = 1000             # entries in one answer
MARK_SECONDS = 10.0         # a mark that comes back later was held up by a sleeping phone, not by the line
MARKS_MAX = 64
FUTURE_MS = 120_000         # a phone's clock may be this far ahead

_KEY = re.compile(r"^(\d{12,14})-([a-z0-9]{1,16})-(up|down)$")
_PHONE = re.compile(r"^[a-z0-9]{4,16}$")


def options_from(source: Any) -> dict[str, Any]:
    """``ping_keep`` and ``ping_keep_days`` (0 = for good) of the settings, always usable."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    days = get("ping_keep_days", DAYS_DEFAULT)
    if isinstance(days, bool) or not isinstance(days, (int, float)) or days != days:
        days = DAYS_DEFAULT
    return {"ping_keep": get("ping_keep", True) is not False, "ping_keep_days": int(max(0, min(DAYS_MAX, days)))}


def _ms(value: Any) -> Optional[float]:
    """A time a ping can take, or ``None``."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 < value <= 60_000:
        return None
    return round(float(value), 1)


def summary(times: list[float]) -> dict[str, Any]:
    if not times:
        return {"count": 0}
    return {"count": len(times), "best": min(times), "mean": round(sum(times) / len(times), 1), "slowest": max(times)}


class PingHistory:
    """Reads and writes the document; called from the threads of the remote server."""

    def __init__(self, options: Callable[[], Any], folder: Callable[[], Path] = lambda: cfg.CACHE_DIR, *,
                 clock: Callable[[], float] = time.time, watch: Callable[[], float] = time.perf_counter) -> None:
        self._options, self._folder, self._clock, self._watch = options, folder, clock, watch
        self._lock = threading.Lock()
        self._marks: dict[str, tuple[str, float]] = {}      # mark -> phone, start of the stopwatch

    def _path(self) -> Path:
        return Path(self._folder()) / f"{DOC}.json"

    def _read(self) -> dict[str, list]:
        try:
            raw = cache_store.load(self._path(), {})
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("cache", f"{DOC} not read: {exc.__class__.__name__}")
            return {}
        pings = raw.get("pings") if isinstance(raw, dict) and raw.get("version") == VERSION else None
        if not isinstance(pings, dict):
            return {}
        return {k: v for k, v in pings.items()
                if _KEY.match(k) and isinstance(v, list) and len(v) == 3 and _ms(v[0]) is not None}

    def _add(self, new: dict[str, list]) -> None:
        days = options_from(self._options())["ping_keep_days"]
        with self._lock:
            pings = {**self._read(), **new}
            oldest = (self._clock() - days * 86400) * 1000 if days else 0
            keys = sorted((k for k in pings if int(k.partition("-")[0]) >= oldest), key=lambda k: int(k.partition("-")[0]))
            try:
                cache_store.save(self._path(), {"version": VERSION, "pings": {k: pings[k] for k in keys[-KEEP_MAX:]}})
            except (OSError, ValueError, sqlite3.Error) as exc:
                dlog_warn("cache", f"{DOC} not saved: {exc.__class__.__name__}")

    # -- the endpoint -----------------------------------------------------------------------------
    def read(self, *, phone: str = "", since: int = 0, limit: int = 200) -> dict[str, Any]:
        """Answer of ``GET /api/v1/pings``: the newest ``limit`` entries, oldest first, and what all of them say."""
        rows = []
        with self._lock:
            pings = self._read()
        for key, (ms, way, name) in pings.items():
            stamp, who, direction = key.split("-")
            if int(stamp) >= since and (not phone or who == phone):
                rows.append({"t": int(stamp), "dir": direction, "ms": ms, "way": way, "phone": who, "name": name})
        rows.sort(key=lambda r: (r["t"], r["dir"]))
        return {"ok": True, "keep": options_from(self._options())["ping_keep"], "total": len(rows),
                UP: summary([r["ms"] for r in rows if r["dir"] == UP]),
                DOWN: summary([r["ms"] for r in rows if r["dir"] == DOWN]),
                "pings": rows[-max(1, min(PAGE_MAX, limit)):]}

    def post(self, body: Mapping[str, Any]) -> dict[str, Any]:
        """Answer of ``POST /api/v1/pings``. A returned mark is timed before anything else happens."""
        now = self._watch()
        phone = str(body.get("phone") or "")
        if not _PHONE.match(phone):
            return {"ok": False, "error": "phone"}
        way = body.get("way") if body.get("way") in WAYS else ""
        name = " ".join(str(body.get("name") or "").split())[:40]
        stamp, new = int(self._clock() * 1000), {}
        out: dict[str, Any] = {"ok": True}
        with self._lock:
            who, start = self._marks.pop(str(body.get("mark") or ""), ("", 0.0))
        if who == phone and now - start <= MARK_SECONDS:
            down = _ms(max(0.1, (now - start) * 1000))
            if down is not None:
                out["ms"] = down
                new[f"{stamp}-{phone}-{DOWN}"] = [down, way, name]
        shots = body.get("shots")
        for shot in (shots if isinstance(shots, list) else [])[:SHOTS_MAX]:
            when, ms = (shot.get("t"), _ms(shot.get("ms"))) if isinstance(shot, dict) else (None, None)
            if ms is not None and isinstance(when, int) and not isinstance(when, bool) \
                    and 10 ** 12 <= when <= stamp + FUTURE_MS:
                new[f"{when}-{phone}-{UP}"] = [ms, way, name]
        if new and options_from(self._options())["ping_keep"]:
            self._add(new)
        if body.get("next") is True:
            mark = secrets.token_urlsafe(12)
            with self._lock:
                while len(self._marks) >= MARKS_MAX:
                    self._marks.pop(next(iter(self._marks)))
                self._marks[mark] = (phone, self._watch())      # last step: the answer leaves right after
            out["mark"] = mark
        return out
