"""You start a game yourself while Steam's places are full (v4.4.2).

Steam counts at most 32 games at once. Whoever idles 32 and starts one more may get no playtime
for the very game they are playing. This module notices that, tells the person (Windows
notification, phone, log) and, if they want, lets idle games make room.

:class:`Watch` is plain logic without Steam or threads; ``flutter_preview/lib/core/limit_watch.dart``
does the same and both are checked against ``tests/fixtures/shared/limit_watch.json``.
:class:`Desk` connects it to a program (classic window, Qt window, server mode).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Iterable

from . import play_detect
from .slot_share import PICK_MOST_LEFT, PICKS, STEAM_LIMIT

ACTION_TELL, ACTION_ROOM = "tell", "room"
ACTIONS = (ACTION_TELL, ACTION_ROOM)
ROOM_KEY = "limit_watch_room_default"   # config.json: the move to "room" (v4.6.0) is done
GONE_AFTER = 2      # looks in a row without the game before it counts as closed

DEFAULTS = {
    "limit_watch": True,
    "limit_watch_action": ACTION_ROOM,      # only tell, or idle games make room as well
    "limit_watch_pick": PICK_MOST_LEFT,     # which idle game makes room (as in slot_share)
    "limit_watch_total": STEAM_LIMIT,       # more games than this at once = full
    "limit_watch_seconds": 5.0,             # look this often
    "limit_watch_after_seconds": 0.0,       # only once your game has run this long
    "limit_watch_repeat_minutes": 0.0,      # tell again while it stays like that (0 = once per game)
    "limit_watch_desktop": True,            # notification on the PC
    "limit_watch_phone": True,              # notice in the phone app
}
LIMITS = {
    "limit_watch_total": (1, STEAM_LIMIT),
    "limit_watch_seconds": (2, 300),
    "limit_watch_after_seconds": (0, 3600),
    "limit_watch_repeat_minutes": (0, 1440),
}
CHOICES = {"limit_watch_action": ACTIONS, "limit_watch_pick": PICKS}


def normalize_options(values: dict) -> dict:
    """Every option with a valid value (unknown or broken ones fall back to the default)."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in CHOICES:
            out[key] = raw if raw in CHOICES[key] else default
        else:
            try:
                value = float(raw)
                if not math.isfinite(value):
                    raise ValueError
            except (TypeError, ValueError):
                value = float(default)
            low, high = LIMITS[key]
            out[key] = type(default)(max(low, min(value, high)))
    return out


def room_by_default(data: dict) -> bool:
    """v4.6.0: making room is the default now, also for a ``config.json`` (``data``) of an older version.
    It wrote "tell" for everybody, chosen or not. Happens once; a later choice stays."""
    return data.get(ROOM_KEY) is not True


def options_from(settings: object) -> dict:
    if isinstance(settings, dict):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


@dataclass(frozen=True)
class Look:
    tell: tuple[int, ...] = ()     # games of the person to report now
    places: int = STEAM_LIMIT      # how many games this program may run


class Watch:
    """Remembers the person's own games from look to look."""

    def __init__(self) -> None:
        self._since: dict[int, float] = {}
        self._missed: dict[int, int] = {}
        self._told: dict[int, float] = {}

    def look(self, now: float, playing: Iterable[int], ours: int, opts: dict, *,
             pausing: bool = False, at_once: bool = False) -> Look:
        """``ours`` = games this program runs. ``pausing`` = they all pause anyway while the person
        plays. ``at_once`` = the pause begins now, so do not wait for ``limit_watch_after_seconds``."""
        playing = set(playing)
        for appid in playing:
            self._since.setdefault(appid, now)
            self._missed[appid] = 0
        for appid in [a for a in self._since if a not in playing]:
            self._missed[appid] += 1
            if self._missed[appid] >= GONE_AFTER:
                for store in (self._since, self._missed, self._told):
                    store.pop(appid, None)
        wait = 0.0 if at_once else opts["limit_watch_after_seconds"]
        own = [a for a, since in self._since.items() if now - since >= wait]
        room = opts["limit_watch_action"] == ACTION_ROOM and not pausing
        places = max(1, min(STEAM_LIMIT, opts["limit_watch_total"] - len(own))) if room and own else STEAM_LIMIT
        tell: list[int] = []
        if ours > 0 and ours + len(own) > opts["limit_watch_total"]:
            again = opts["limit_watch_repeat_minutes"] * 60
            tell = sorted(a for a in own if a in playing
                          and (a not in self._told or (again > 0 and now - self._told[a] >= again)))
            self._told.update(dict.fromkeys(tell, now))
        return Look(tuple(tell), places)


def message(t, games: str, count: int, opts: dict, pausing: bool) -> str:
    then = "pause" if pausing else opts["limit_watch_action"]
    return t("lw_text", game=games, count=count) + " " + t("lw_then_" + then)


class Desk:
    """One per program. ``runners()`` = Playtime first, then Achievements; ``desktop`` and ``phone``
    take (title, text). Call :meth:`tick` often and :meth:`before_pause` right before idling pauses."""

    def __init__(self, *, settings: Callable[[], object], tr: Callable[[], Callable], pool,
                 runners: Callable[[], list], name: Callable[[int], str], log: Callable[[str], None],
                 desktop: Callable[[str, str], None], phone: Callable[[str, str], None]) -> None:
        self._settings, self._tr, self._pool, self._runners = settings, tr, pool, runners
        self._name, self._log, self._desktop, self._phone = name, log, desktop, phone
        self.detector = play_detect.PlayDetector()
        self.watch = Watch()
        self._next = 0.0
        self._on = False

    def tick(self, now: float, ours: set[int], active: bool) -> None:
        self._pool.sweep()
        s = self._settings()
        if not s.limit_watch or play_detect.env_disabled() or not active:
            if self._on:
                self._on = False
                self.watch = Watch()
                self._pool.max_slots = STEAM_LIMIT
            self._next = 0.0
            return
        if now < self._next:
            return
        self._on = True
        self._next = now + options_from(s)["limit_watch_seconds"]
        self.detector.ignored = set(play_detect.DEFAULT_IGNORED) | set(s.pause_ignore)
        self._look(now, self.detector.foreign(ours), len(ours))

    def before_pause(self, now: float, playing: set[int], ours: int) -> None:
        """Afterwards none of our games run any more, so this is the last chance to notice."""
        if self._settings().limit_watch:
            self._on = True
            self._look(now, playing, ours, at_once=True)

    def _look(self, now: float, playing: set[int], ours: int, at_once: bool = False) -> None:
        s = self._settings()
        opts, pausing = options_from(s), bool(s.pause_when_playing)
        seen = self.watch.look(now, playing, ours, opts, pausing=pausing, at_once=at_once)
        if seen.tell:
            t = self._tr()
            text = message(t, ", ".join(self._name(a) for a in seen.tell), ours, opts, pausing)
            self._log("⚠ " + text)
            if opts["limit_watch_desktop"]:
                self._desktop(t("lw_title"), text)
            if opts["limit_watch_phone"]:
                self._phone(t("lw_title"), text)
        self._pool.max_slots = seen.places
        if seen.places < STEAM_LIMIT:
            for runner in self._runners():
                runner.make_room(opts["limit_watch_pick"])
