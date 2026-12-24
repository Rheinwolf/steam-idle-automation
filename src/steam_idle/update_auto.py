"""Automatic updates like on a phone: off, load only, or install by itself (v4.2.0).

Loading and swapping are old friends (:mod:`updater`, :mod:`self_update`), and the running games
survive a change (:mod:`handoff`). What was missing is the question a polite waiter asks himself:
*is this a good moment to take the plate away?* This module answers it and knows no window:
:func:`decide` looks at the facts, :class:`Auto` remembers the countdown, "Later" and what was
already tried. The Flutter edition (``flutter_preview/lib/core/update_auto.dart``) follows the same
rules; both are checked with ``tests/fixtures/shared/update_auto.json``.
"""
from __future__ import annotations

import sys
import time
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Mapping, Optional

from . import safe_store

OFF, LOAD, AUTO = MODES = ("off", "load", "auto")
UNUSED, AWAY, NO_GAMES, START, NOW = WHEN = ("unused", "away", "no_games", "start", "now")
START_MINUTES = 10          # "right after the start" means this long
STATE_FILE = "update_auto_python.json"
GO = "go"
FREE_REST, FREE_BUSY = "rest", "busy"   # Free Packages: sits out Steam's limit | adds packages right now
FREE_PATIENCE = 600.0       # seconds an update lets packages be added before it goes ahead anyway
FREE_TRIAL = 20.0           # a trial claim in the middle of the wait does not count as work


def mode_from(raw: Mapping) -> str:
    """The level of a config.json; one written before v4.2.0 only knows the two old switches."""
    mode = raw.get("update_mode")
    if mode in MODES:
        return mode
    return LOAD if raw.get("check_updates", True) and raw.get("update_auto_download", True) else OFF


def looks(settings: object) -> bool:
    """Does the program look for new versions by itself? The switch only matters at the level "off"."""
    return getattr(settings, "update_mode", LOAD) != OFF or bool(getattr(settings, "check_updates", True))


def fits(key: str, opts: Mapping, looking: bool = True) -> bool:
    """Does this option change anything together with the others? (the settings grey it out otherwise)"""
    if key.startswith(("update_check_", "update_push_")):
        push = opts["update_check_plan"] == "push"
        return looking and (not push if key in ("update_check_every", "update_check_unit")
                            else push if key.startswith("update_push_") else True)
    if key == "update_back_keep":
        return bool(opts["update_back_backup"])
    if key not in _ONLY_AUTO:
        return True
    return opts["update_mode"] == AUTO and (
        opts["update_install_when"] in (UNUSED, AWAY) if key == "update_quiet_minutes"
        else opts["update_hours_on"] if key in ("update_hours_from", "update_hours_to") else True)


_ONLY_AUTO = ("update_install_when", "update_quiet_minutes", "update_hours_on", "update_hours_from", "update_hours_to",
              "update_countdown_seconds", "update_later_hours", "update_min_age_hours", "update_min_gap_hours",
              "update_tell_after")


@dataclass(frozen=True)
class Facts:
    """How things stand right now. Times in minutes, ages in hours; ``None`` = unknown."""
    hour: int = 12                          # the clock on the wall, 0-23
    age_hours: Optional[float] = None       # since the version was published
    gap_hours: Optional[float] = None       # since the last automatic update
    unused_minutes: float = 0.0             # since one of our windows was last in front
    away_minutes: float = 0.0               # since the last key or mouse movement at the PC
    uptime_minutes: float = 0.0             # since the program was started
    games: int = 0                          # running games
    dialog: bool = False                    # a question or an editor is open
    work: bool = False                      # something that cannot be handed over (an account change, a test run)
    later: bool = False                     # "Later" was pressed and still counts
    tried: bool = False                     # this version was already tried once by itself


def in_window(hour: int, start: int, end: int) -> bool:
    """22 to 6 goes over midnight; the same hour twice means the whole day."""
    if start == end:
        return True
    return start <= hour < end if start < end else hour >= start or hour < end


def decide(opts: Mapping, f: Facts) -> str:
    """:data:`GO`, or the one reason to wait that matters most."""
    when = opts["update_install_when"]
    if f.tried:
        return "tried"
    if f.age_hours is not None and f.age_hours < opts["update_min_age_hours"]:
        return "age"
    if f.gap_hours is not None and f.gap_hours < opts["update_min_gap_hours"]:
        return "gap"
    if opts["update_hours_on"] and not in_window(f.hour, opts["update_hours_from"], opts["update_hours_to"]):
        return "hours"
    if f.later:
        return "later"
    if f.dialog:
        return "dialog"
    if f.work:
        return "work"
    if when == UNUSED and f.unused_minutes < opts["update_quiet_minutes"]:
        return UNUSED
    if when == AWAY and f.away_minutes < opts["update_quiet_minutes"]:
        return AWAY
    if when == NO_GAMES and f.games:
        return NO_GAMES
    if when == START and f.uptime_minutes > START_MINUTES:
        return START
    return GO


class Auto:
    """One per window. :meth:`tick` is called about once a second while a version is ready.

    It answers ``"wait"``, ``"count"`` (show :attr:`left` seconds, with "Now" and "Later") or
    ``"go"``. A version is tried by itself only once, whatever comes out: an update that fails must
    not start again and again.
    """

    def __init__(self, folder: Path, *, clock: Callable[[], float] = time.time) -> None:
        self.file, self.clock = Path(folder) / STATE_FILE, clock
        self.started = clock()
        self.seen_front = clock()
        self.later_until = 0.0
        self.count_until: Optional[float] = None
        self.free_busy: Optional[float] = None      # since when packages are added without a break
        self.free_rested: Optional[float] = None    # last seen waiting for Steam's limit
        self.reason = ""
        state = safe_store.read_json(self.file, default={}, expect=dict) or {}
        self.last_version = str(state.get("version") or "")
        try:
            self.last_time = float(state.get("time") or 0.0)
        except (TypeError, ValueError):
            self.last_time = 0.0

    def see(self, front: bool) -> None:
        """Called all the time, so that "not used for five minutes" is known when a version comes."""
        if front:
            self.seen_front = self.clock()

    def free_blocks(self, state: str) -> bool:
        """Does Free Packages hold the update up? Ask about once a second while a version is ready.

        It runs for days, so waiting for its end would mean: never. Its break is the good moment (the
        new version sits out the rest of it), and without a break the patience ends at some point:
        stopping between two packages loses nothing.
        """
        t = self.clock()
        if state != FREE_BUSY:
            self.free_busy, self.free_rested = None, t if state == FREE_REST else None
            return False
        if self.free_rested is not None and 0 <= t - self.free_rested <= FREE_TRIAL:
            return False
        if self.free_busy is None or t < self.free_busy:
            self.free_busy = t
        return t - self.free_busy < FREE_PATIENCE

    @property
    def left(self) -> int:
        return 0 if self.count_until is None else max(0, round(self.count_until - self.clock()))

    def facts(self, version: str, published: str = "", *, front: bool, **now) -> Facts:
        """The facts this object knows itself, together with what the window sees."""
        self.see(front)
        t = self.clock()
        return replace(
            Facts(**now), hour=datetime.fromtimestamp(t).hour, age_hours=age_hours(published, t),
            gap_hours=max(0.0, t - self.last_time) / 3600 if self.last_time else None,
            unused_minutes=max(0.0, t - self.seen_front) / 60, uptime_minutes=max(0.0, t - self.started) / 60,
            later=t < self.later_until, tried=version == self.last_version)

    def tick(self, opts: Mapping, facts: Facts) -> str:
        self.reason = decide(opts, facts)
        if self.reason != GO:
            self.count_until = None
            return "wait"
        if self.count_until is None:
            self.count_until = self.clock() + opts["update_countdown_seconds"]
        return "count" if self.clock() < self.count_until else GO

    def later(self, opts: Mapping) -> None:
        self.count_until = None
        self.later_until = self.clock() + opts["update_later_hours"] * 3600

    def remember(self, version: str) -> None:
        """Called before the files are touched."""
        self.last_version, self.last_time, self.count_until = version, self.clock(), None
        try:
            safe_store.atomic_write_json(self.file, {"time": round(self.last_time, 1), "version": version},
                                         keep_backup=False)
        except Exception:  # noqa: BLE001 - in this run it is remembered anyway
            pass


def age_hours(published: str, now: float) -> Optional[float]:
    try:
        out = datetime.fromisoformat(published.replace("Z", "+00:00"))
        if out.tzinfo is None:
            out = out.replace(tzinfo=timezone.utc)
        return max(0.0, now - out.timestamp()) / 3600
    except (ValueError, OverflowError):
        return None


def away_minutes() -> float:
    """Since the last key or mouse movement anywhere on this PC (Windows only, else 0)."""
    if sys.platform != "win32":
        return 0.0
    import ctypes

    class LastInput(ctypes.Structure):
        _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

    info = LastInput(ctypes.sizeof(LastInput), 0)
    if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(info)):
        return 0.0
    # both count milliseconds since Windows started, in 32 bits: the difference is right after the overflow too
    return ((ctypes.windll.kernel32.GetTickCount() - info.dwTime) & 0xFFFFFFFF) / 60000
