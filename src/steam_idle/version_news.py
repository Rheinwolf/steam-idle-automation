"""A new version of this program, told on the phone (v4.0.2).

GitHub sends a message for every single test and every branch. This one only speaks when a version is finished: the
window finds it (``update_watch``), this part decides when the phones hear of it, and the phone app writes the
sentence from the change log in its own language.

* On some days there are ten versions. ``pace``: the first one is told at once, the next ones wait until
  ``nb_ver_hours`` have passed and come as one message.
* What waits outlives a restart, for the program often changes to the new version minutes after it was found.
* Such a restart also empties the list of the phones. A phone that looks only now and then would never hear of
  the version, so a fresh list tells the last message ``again``. Phones show no version twice.
"""
from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import __version__, safe_store, updater
from .note_bundle import DAILY, EACH, START_SECONDS, next_hour

STATE_FILE_NAME = "version_news.json"
KIND = "version"
KEEP = 20                       # versions that wait at most
STALE = 7 * 86400.0             # nobody fetched them for so long: old news
AGAIN = 12 * 3600.0


def _number(text: Any) -> str:
    """``4.0.1``, "" = not a version."""
    parts = updater.parse_version(str(text))
    return ".".join(str(n) for n in parts) if any(parts) else ""


class VersionNews:
    """Belongs to the engine like ``note_bundle.Bundle``; any thread may call it. ``options`` = those of the bundle."""

    def __init__(self, options: Callable[[], dict[str, Any]], folder: Callable[[], Path],
                 clock: Callable[[], float] = time.time, current: str = __version__) -> None:
        self._options, self._folder, self._clock = options, folder, clock
        self._lock = threading.RLock()
        self._begun = clock()
        self._known = current           # the newest version that needs no message any more
        self._held: list[str] = []      # newest first
        self._first = self._sent = 0.0
        self._last: list[str] = []      # what the last message was about
        self._load()

    def found(self, releases: Iterable[updater.ReleaseInfo]) -> None:
        """The answer of GitHub. A version whose files are still being built comes later, with the next look."""
        with self._lock:
            new = {_number(r.version) for r in releases if not r.unfinished} - {""}
            new = {v for v in new if updater.is_newer(v, self._known)}
            if not new:
                return
            if not self._held:
                self._first = self._clock()
            self._held = self._sorted({*self._held, *new})[:KEEP]
            self._known = self._held[0]
            self._store()

    def ripe(self) -> list[dict[str, Any]]:
        """The messages whose time has come."""
        now = self._clock()
        with self._lock:
            if not self._held:
                return []
            self._begun, self._first, self._sent = min(self._begun, now), min(self._first, now), min(self._sent, now)
            if now - self._first > STALE:
                self._held = []
                self._store()
                return []
            if now - self._begun < START_SECONDS or now < self._due():
                return []
            held, self._held = self._held, []
            self._sent, self._last = now, held
            self._store()
            single = self._options()["nb_ver_way"] == EACH
        return [{**self._event([v]), "single": True} for v in reversed(held)] if single else [self._event(held)]

    def again(self) -> Optional[dict[str, Any]]:
        """The last message for a list that has just begun; None = there is none, or it is too old."""
        with self._lock:
            fresh = self._last and 0 <= self._clock() - self._sent < AGAIN
            return {**self._event(self._last), "again": True} if fresh else None

    def _due(self) -> float:
        o = self._options()
        if o["nb_ver_way"] == EACH:
            return 0.0
        if o["nb_ver_way"] == DAILY:
            return next_hour(self._first, o["nb_ver_hour"])
        return self._sent + o["nb_ver_hours"] * 3600

    @staticmethod
    def _event(versions: list[str]) -> dict[str, Any]:
        return {"count": len(versions), "names": list(versions)}

    @staticmethod
    def _sorted(versions: Iterable[str]) -> list[str]:
        return sorted(versions, key=updater.parse_version, reverse=True)

    # -- what outlives the program ----------------------------------------------------------------
    def _file(self) -> str:
        return safe_store.inside(self._folder(), STATE_FILE_NAME)

    def _load(self) -> None:
        try:
            data = json.loads(Path(self._file()).read_text(encoding="utf-8"))
            held, last = (self._sorted({_number(v) for v in data[key]} - {""})[:KEEP] for key in ("held", "last"))
            first, sent, known = float(data["first"]), float(data["sent"]), _number(data["known"])
        except (OSError, RuntimeError, ValueError, TypeError, KeyError, AttributeError):
            return          # then nothing waits
        self._held, self._last, self._first, self._sent = held, last, first, sent
        if known and updater.is_newer(known, self._known):
            self._known = known

    def _store(self) -> None:
        """Caller holds the lock."""
        try:
            safe_store.atomic_write_json(Path(self._file()), {"known": self._known, "held": self._held, "first": self._first,
                                                              "last": self._last, "sent": self._sent}, keep_backup=False)
        except (OSError, RuntimeError, ValueError):
            pass            # then a restart forgets what waits
