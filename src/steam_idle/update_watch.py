"""When to look for a new version: every few minutes up to months, or when the bell rings (v4.2.0).

Analogy: a letter box. Some look every minute, some once a month. The moment of the last look is
kept in a file, so "every four weeks" also works for a program that is started every day.

GitHub answers only 60 questions an hour for one internet connection. A short interval therefore
first reads the door sign (:func:`updater.newest_number`: which number does "latest" point at?),
which is not counted, and only rings when the number there is new (:meth:`Watch.sign_is_enough`).

v4.2.8: instead of an interval the program can be told (:mod:`update_push`). It then looks shortly
after the message, and once a day anyway. The fixed time of day of v4.2.0 is gone: nobody could
tell that "every 5 minutes" next to it did not count. Who had chosen it gets the interval.
The Flutter edition (``flutter_preview/lib/core/update_watch.dart``) follows the same rules; both
are checked with ``tests/fixtures/shared/update_auto.json``.
"""
from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, Mapping, Optional

from . import safe_store, update_push, updater

EVERY, PUSH = PLANS = ("every", "push")
UNIT_MINUTES = {"minutes": 1, "hours": 60, "days": 1440, "weeks": 10080, "months": 43200}
UNITS = tuple(UNIT_MINUTES)
STATE_FILE = "update_watch_python.json"
RETRY_MINUTES = 15          # no internet: do not wait for next month
SIGN_BELOW_MINUTES = 15     # shorter intervals read the door sign first ...
FULL_EVERY_MINUTES = 60     # ... but ask properly once an hour
DEAF_MINUTES = 60           # push, but the line is down: look this often
RING_GAP_MINUTES = 5        # anybody can ring: never look more often than this because of it


def interval_minutes(opts: Mapping, told: bool = False) -> int:
    """``told``: the line of :mod:`update_push` is open and nothing was missed since the last look."""
    if opts["update_check_plan"] == PUSH:
        rest = opts["update_push_rest_hours"] * 60
        return rest if told else min(rest, DEAF_MINUTES)
    return opts["update_check_every"] * UNIT_MINUTES[opts["update_check_unit"]]


def next_look(opts: Mapping, last: datetime, told: bool = False) -> datetime:
    """The first moment after ``last`` (local time) at which it is time again; may be long gone."""
    return last + timedelta(minutes=interval_minutes(opts, told))


class Watch:
    """One per window. Ask :meth:`due` as often as you like, tell it about every look with :meth:`looked`."""

    def __init__(self, folder: Path, *, clock: Callable[[], datetime] = datetime.now,
                 line: Optional[update_push.Line] = None) -> None:
        self.file, self.clock = Path(folder) / STATE_FILE, clock
        self.first = True                           # no look in this run yet
        self.retry: Optional[datetime] = None       # the last look failed or a version is being built
        self.full: Optional[datetime] = None        # the last proper question in this run
        self.last: Optional[datetime] = None
        self.line = line or update_push.Line()
        self.ring: Optional[datetime] = None        # a new version was announced: look at this moment
        self.rang: Optional[datetime] = None        # the last look because of a ring
        self.doubt = False                          # it was announced, but GitHub does not show it yet
        state = safe_store.read_json(self.file, default={}, expect=dict) or {}
        try:
            self.last = datetime.fromisoformat(str(state.get("last") or ""))
            if self.last.tzinfo is not None:
                self.last = None
        except ValueError:
            pass

    def listen(self, opts: Mapping, looking: bool) -> None:
        """Once a second: keep the line open while it is wanted, and note what came in."""
        on = looking and opts["update_check_plan"] == PUSH
        self.line.want(on)
        if not on:
            self.ring = None
            return
        version = self.line.take()
        if version and self.ring is None and updater.is_newer(version):
            at = self.clock() + timedelta(seconds=random.uniform(0, opts["update_push_spread_seconds"]))
            self.ring = max(at, self.rang + timedelta(minutes=RING_GAP_MINUTES)) if self.rang is not None else at

    def told(self) -> bool:
        line = self.line
        return (line.open and not self.doubt and self.last is not None and line.covered is not None
                and self.last >= line.covered)

    def due(self, opts: Mapping) -> bool:
        now = self.clock()
        if self.first and opts["update_check_start"]:
            return True
        if self.ring is not None and now >= self.ring:
            return True
        if self.retry is not None:
            return now >= self.retry
        if self.last is None or self.last > now + timedelta(days=1):    # never, or the clock was set back
            return True
        return now >= next_look(opts, self.last, self.told())

    def sign_is_enough(self, opts: Mapping) -> bool:
        """Is it fine to read the door sign only? (not at the first look and not while a version is built)"""
        if self.full is None or self.retry is not None:
            return False
        if opts["update_check_plan"] == PUSH:       # a false alarm must not use up the questions
            return self.ring is not None
        return (interval_minutes(opts) < SIGN_BELOW_MINUTES
                and timedelta(0) <= self.clock() - self.full < timedelta(minutes=FULL_EVERY_MINUTES))

    def looked(self, opts: Mapping, *, failed: bool = False, building: bool = False, full: bool = True) -> None:
        now, self.first, self.retry = self.clock(), False, None
        if self.ring is not None and now >= self.ring:
            self.ring, self.rang = None, now
            self.doubt = not full
        if failed:
            self.retry = now + timedelta(minutes=min(RETRY_MINUTES, interval_minutes(opts)))
            return
        if building:
            self.retry = now + timedelta(minutes=opts["update_pending_minutes"])
        if full:
            self.full, self.doubt = now, False
        self.last = now
        try:
            safe_store.atomic_write_json(self.file, {"last": now.isoformat(timespec="seconds")}, keep_backup=False)
        except Exception:  # noqa: BLE001 - in this run it is remembered anyway
            pass
