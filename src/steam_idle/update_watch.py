"""When to look for a new version: every few minutes up to months, or at a fixed time (v4.2.0).

Analogy: a letter box. Some look every minute, some on Sunday evening. The moment of the last look
is kept in a file, so "every four weeks" also works for a program that is started every day.

GitHub answers only 60 questions an hour for one internet connection. A short interval therefore
first reads the door sign (:func:`updater.newest_number`: which number does "latest" point at?),
which is not counted, and only rings when the number there is new (:meth:`Watch.sign_is_enough`).
The Flutter edition (``flutter_preview/lib/core/update_watch.dart``) follows the same rules; both
are checked with ``tests/fixtures/shared/update_auto.json``.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable, Mapping, Optional

from . import safe_store

EVERY, CLOCK = PLANS = ("every", "clock")
UNIT_MINUTES = {"minutes": 1, "hours": 60, "days": 1440, "weeks": 10080, "months": 43200}
UNITS = tuple(UNIT_MINUTES)
DAYS = ("any", "mon", "tue", "wed", "thu", "fri", "sat", "sun")
STATE_FILE = "update_watch_python.json"
RETRY_MINUTES = 15          # no internet: do not wait for next month
SIGN_BELOW_MINUTES = 15     # shorter intervals read the door sign first ...
FULL_EVERY_MINUTES = 60     # ... but ask properly once an hour


def interval_minutes(opts: Mapping) -> int:
    return opts["update_check_every"] * UNIT_MINUTES[opts["update_check_unit"]]


def next_look(opts: Mapping, last: datetime) -> datetime:
    """The first moment after ``last`` (local time) at which it is time again; may be long gone."""
    if opts["update_check_plan"] != CLOCK:
        return last + timedelta(minutes=interval_minutes(opts))
    at = last.replace(hour=opts["update_check_hour"], minute=opts["update_check_minute"], second=0, microsecond=0)
    if at <= last:
        at += timedelta(days=1)
    day = opts["update_check_day"]
    while day != DAYS[0] and at.weekday() != DAYS.index(day) - 1:
        at += timedelta(days=1)
    return at


class Watch:
    """One per window. Ask :meth:`due` as often as you like, tell it about every look with :meth:`looked`."""

    def __init__(self, folder: Path, *, clock: Callable[[], datetime] = datetime.now) -> None:
        self.file, self.clock = Path(folder) / STATE_FILE, clock
        self.first = True                           # no look in this run yet
        self.retry: Optional[datetime] = None       # the last look failed or a version is being built
        self.full: Optional[datetime] = None        # the last proper question in this run
        self.last: Optional[datetime] = None
        state = safe_store.read_json(self.file, default={}, expect=dict) or {}
        try:
            self.last = datetime.fromisoformat(str(state.get("last") or ""))
            if self.last.tzinfo is not None:
                self.last = None
        except ValueError:
            pass

    def due(self, opts: Mapping) -> bool:
        now = self.clock()
        if self.first and opts["update_check_start"]:
            return True
        if self.retry is not None:
            return now >= self.retry
        if self.last is None or self.last > now + timedelta(days=1):    # never, or the clock was set back
            return True
        return now >= next_look(opts, self.last)

    def sign_is_enough(self, opts: Mapping) -> bool:
        """Is it fine to read the door sign only? (not at the first look and not while a version is built)"""
        return (self.full is not None and self.retry is None and opts["update_check_plan"] != CLOCK
                and interval_minutes(opts) < SIGN_BELOW_MINUTES
                and timedelta(0) <= self.clock() - self.full < timedelta(minutes=FULL_EVERY_MINUTES))

    def looked(self, opts: Mapping, *, failed: bool = False, building: bool = False, full: bool = True) -> None:
        now, self.first, self.retry = self.clock(), False, None
        if failed:
            self.retry = now + timedelta(minutes=min(RETRY_MINUTES, interval_minutes(opts))
                                         if opts["update_check_plan"] != CLOCK else RETRY_MINUTES)
            return
        if building:
            self.retry = now + timedelta(minutes=opts["update_pending_minutes"])
        if full:
            self.full = now
        self.last = now
        try:
            safe_store.atomic_write_json(self.file, {"last": now.isoformat(timespec="seconds")}, keep_backup=False)
        except Exception:  # noqa: BLE001 - in this run it is remembered anyway
            pass
