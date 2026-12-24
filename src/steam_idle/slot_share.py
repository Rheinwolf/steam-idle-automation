"""Shared places (v4.0.9): Playtime fills every place and lends some to Achievements.

Steam runs at most 32 games at once. Without this option Playtime and Achievements each keep a
fixed number of places, so the achievement places stay empty while there is nothing to unlock.
With it, Playtime may use all of them. As soon as games with open achievements wait, as many
playtime games as needed are paused (by default the ones with the most time left), Achievements
works through its list and hands the places back.

Everything here is plain logic without threads or Steam; ``flutter_preview/lib/core/slot_share.dart``
does the same and both are checked against ``tests/fixtures/shared/slot_share.json``.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable, Optional

STEAM_LIMIT = 32
ASK_SECONDS = 30.0
SWAP_MARGIN_SECONDS = 600.0  # a waiting game has to be this much closer to its target to take a place
PICK_MOST_LEFT, PICK_LEAST_LEFT, PICK_NEWEST, PICK_LONGEST_RUN = "most_left", "least_left", "newest", "longest_run"
PICKS = (PICK_MOST_LEFT, PICK_LEAST_LEFT, PICK_NEWEST, PICK_LONGEST_RUN)
RESUME_FIRST, RESUME_QUEUE = "first", "queue"
RESUMES = (RESUME_FIRST, RESUME_QUEUE)

DEFAULTS = {
    "slot_share": False,
    "slot_share_total": 32,             # games at once, both modes together
    "slot_share_pick": PICK_MOST_LEFT,  # which playtime game makes room
    "slot_share_same_game": True,       # new achievements in a game that idles right now: use its own place
    "slot_share_resume": RESUME_FIRST,  # paused games continue first, or join the normal order
    "slot_share_batch": 1,              # borrow only once this many games wait
    "slot_share_wait_minutes": 60.0,    # ... or the first one has waited this long (0 = wait for the full number)
    "slot_share_keep_minutes": 5.0,     # never pause a game that is done within this time
    "slot_share_min_run_minutes": 0.0,  # never pause a game that has run for less than this
    "slot_share_return_seconds": 30.0,  # keep an empty place this long before Playtime gets it back
    "slot_share_slow_minutes": 30.0,    # an unlock run at least this long counts as slow
    "slot_share_slow_max": 0,           # slow runs at once (0 = no extra limit)
}
LIMITS = {
    "slot_share_total": (1, STEAM_LIMIT),
    "slot_share_batch": (1, 1000),
    "slot_share_wait_minutes": (0, 10_080),
    "slot_share_keep_minutes": (0, 1440),
    "slot_share_min_run_minutes": (0, 1440),
    "slot_share_return_seconds": (0, 3600),
    "slot_share_slow_minutes": (1, 10_080),
    "slot_share_slow_max": (0, STEAM_LIMIT),
}
_CHOICES = {"slot_share_pick": PICKS, "slot_share_resume": RESUMES}


def normalize_options(values: dict) -> dict:
    """Every option with a valid value (unknown or broken ones fall back to the default)."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in _CHOICES:
            out[key] = raw if raw in _CHOICES[key] else default
        else:
            try:
                number = float(raw)
                if not math.isfinite(number):
                    raise ValueError
            except (TypeError, ValueError):
                number = float(default)
            low, high = LIMITS[key]
            number = max(low, min(number, high))
            out[key] = int(number) if isinstance(default, int) else float(number)
    return out


def options_from(settings: object) -> dict:
    """The options of a Settings object (or a dict)."""
    if isinstance(settings, dict):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


def playtime_slots(settings: object) -> int:
    """The most games Playtime may run at once with these settings."""
    opts = options_from(settings)
    return opts["slot_share_total"] if opts["slot_share"] else int(getattr(settings, "max_parallel"))


def ask_seconds(settings: object) -> float:
    """How long trading cards wait until Playtime has made room (0 = places are not shared)."""
    return ASK_SECONDS if options_from(settings)["slot_share"] else 0.0


def pool_size(settings: object) -> int:
    """How many games both modes together may run at once."""
    opts = options_from(settings)
    return opts["slot_share_total"] if opts["slot_share"] else STEAM_LIMIT


def playtime_limit(total: int, others: int, borrowed: int) -> int:
    """Places left for Playtime; ``others`` = trading cards and tests."""
    return max(0, int(total) - max(0, int(others)) - max(0, int(borrowed)))


@dataclass(frozen=True)
class Running:
    """One running playtime game."""
    appid: int
    left: float        # seconds until it is done
    ran: float         # seconds since its start
    endless: bool = False


def pick_to_pause(games: Iterable[Running], count: int, opts: dict,
                  wanted: Iterable[int] = ()) -> list[int]:
    """AppIDs of the playtime games that make room.

    A game Achievements is waiting for gives up its own place in any case (``wanted``); the
    others follow the chosen order and are skipped while they are protected.
    """
    games = list(games)
    own = [g.appid for g in games if g.appid in set(wanted)] if opts["slot_share_same_game"] else []
    keep, min_run = opts["slot_share_keep_minutes"] * 60, opts["slot_share_min_run_minutes"] * 60
    rest = [g for g in games if g.appid not in own and g.ran >= min_run
            and (g.endless or keep <= 0 or g.left > keep)]

    def left(g: Running) -> float:
        return math.inf if g.endless else g.left

    order = {
        PICK_MOST_LEFT: lambda g: (-left(g), g.ran, g.appid),
        PICK_LEAST_LEFT: lambda g: (left(g), g.ran, g.appid),
        PICK_NEWEST: lambda g: (g.ran, g.appid),
        PICK_LONGEST_RUN: lambda g: (-g.ran, g.appid),
    }[opts["slot_share_pick"]]
    rest.sort(key=order)
    return own + [g.appid for g in rest[:max(0, count - len(own))]]


def pick_swap(games: Iterable[Running], waiting: Iterable[tuple[int, float]], opts: dict) -> Optional[tuple[int, int]]:
    """v4.6.9: (AppID that makes room, AppID that starts instead), or None when the places are right.

    While Playtime lends places, the game furthest from its target is the one that has to wait. After
    a restart or a new game in the list that is not always so: then a nearly finished game waits while
    one with many hours left runs. ``waiting`` = (AppID, seconds left); 0 seconds = endless.
    """
    if opts["slot_share_pick"] != PICK_MOST_LEFT:
        return None
    near = min(((left, appid) for appid, left in waiting if left > 0), default=None)
    games = list(games)
    far = pick_to_pause(games, 1, opts)
    if near is None or not far:
        return None
    game = next(g for g in games if g.appid == far[0])
    if not game.endless and game.left - near[0] <= SWAP_MARGIN_SECONDS:
        return None
    return game.appid, near[1]


class Loan:
    """How many places Achievements needs right now."""

    def __init__(self) -> None:
        self.borrowed = 0
        self.open = False
        self._waiting_since: Optional[float] = None
        self._less_since: Optional[float] = None

    def reset(self) -> None:
        self.__init__()

    def update(self, now: float, running: int, waiting: int, limit: int, opts: dict) -> int:
        """``running`` / ``waiting`` = achievement games, ``limit`` = achievement games at once."""
        if waiting <= 0:
            self._waiting_since = None
        elif self._waiting_since is None:
            self._waiting_since = now
        if not self.open and waiting > 0:
            patience = opts["slot_share_wait_minutes"] * 60
            self.open = (waiting >= opts["slot_share_batch"]
                         or (patience > 0 and now - self._waiting_since >= patience))
        need = max(running, min(limit, running + waiting)) if self.open else running
        if need >= self.borrowed:
            self.borrowed, self._less_since = need, None
        else:
            if self._less_since is None:
                self._less_since = now
            if now - self._less_since >= opts["slot_share_return_seconds"]:
                self.borrowed, self._less_since = need, None
        if self.borrowed == 0:
            self.open = False
        return self.borrowed


def is_slow(seconds: float, opts: dict) -> bool:
    return seconds >= opts["slot_share_slow_minutes"] * 60


def slots_key(settings: object) -> str:
    """The setting behind "playtime games at once" (the phone, the AI and the box above the list change it)."""
    return "slot_share_total" if getattr(settings, "slot_share", False) else "max_parallel"


def note(t, settings: object) -> tuple[str, bool]:
    """What the options mean together, and whether that deserves a warning colour."""
    from . import unlock_pacing
    from .eta import format_eta_duration
    opts = options_from(settings)
    if not opts["slot_share"]:
        return "", False
    lines = [t("share_note", total=opts["slot_share_total"],
               ach=min(settings.achievements_max_parallel, opts["slot_share_total"]))]
    full = opts["slot_share_total"] >= STEAM_LIMIT and not settings.pause_when_playing
    if full:
        lines.append(t("share_note_full"))
    pace = unlock_pacing.options_from(settings)
    if unlock_pacing.is_active(pace):
        seconds = unlock_pacing.estimate_seconds(40, 40, pace, settings.achievements_max)
        if is_slow(seconds, opts):
            lines.append(t("share_note_slow", time=format_eta_duration(t, seconds)))
    return "\n".join(lines), full
