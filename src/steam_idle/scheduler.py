"""Chooses which games to idle and runs up to N workers at the same time."""

from __future__ import annotations

import hashlib
import heapq
import os
import random
import re
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable, Iterable, Mapping, Optional

from .config import (
    ACH_ORDER_LEAST,
    ACH_ORDER_MOST,
    ACH_ORDER_MOST_OPEN,
    ACH_ORDER_NAME_ASC,
    ACH_ORDER_NAME_DESC,
    ACH_ORDER_PROGRESS,
    ACH_ORDER_RANDOM,
    PT_ORDER_LEAST_LEFT,
    PT_ORDER_MOST_DONE,
    PT_ORDER_MOST_LEFT,
    PT_ORDER_NAME_ASC,
    PT_ORDER_NAME_DESC,
    PT_ORDER_RANDOM,
    STEAM_PARALLEL_LIMIT,
    Settings,
    normalize_achievements_order,
    normalize_playtime_order,
    save_done,
)
from .debug_log import LVL_DEBUG, LVL_INFO, LVL_WARN, dlog_debug, dlog_error, dlog_info, dlog_warn, get_logger, is_debug_all
from . import ach_sets, demo_check, dlc_sets, family, handoff, hidden_games, licence, pace_templates, perfect_games, plans, playlists, price_target, problems, refund_guard, slot_share, unlock_pacing, play_history
from .give_way import breathe
from .i18n import Translator
from .library import Game
from .steamworks import environment_for

SRC_DIR = Path(__file__).resolve().parent.parent
CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

# Each game runs a little past the target so Steam's rounding never leaves it just below.
TARGET_BUFFER_HOURS = 0.1  # 6 minutes

# Achievements mode: how long one game is expected to take (only used for estimates).
ACHIEVEMENT_SECONDS = 15.0
MODE_IDLE = "idle"
MODE_ACHIEVEMENTS = "achievements"

# Reasons why a game is skipped
SKIP_DONE = "done"
SKIP_EXCLUDED = "excluded"
SKIP_PLAYTIME = "playtime"
SKIP_NO_STATS = "no_stats"
SKIP_FILTERED = "filtered"
SKIP_REFUND = "refund"
SKIP_NO_PRICE = "no_price"
SKIP_FAMILY = "family"
SKIP_LICENCE = "licence"


def price_mode(settings: Settings) -> bool:
    """True when each game's target comes from its price ("price per hour" goal)."""
    return price_target.normalize_mode(getattr(settings, "target_mode", "hours")) == price_target.TARGET_PRICE


def combo_mode(settings: Settings) -> bool:
    """True when priced games use the price goal and all others the fixed target."""
    return price_target.normalize_mode(getattr(settings, "target_mode", "hours")) == price_target.TARGET_COMBO


def beat_mode(settings: Settings) -> bool:
    """True when each game runs as long as people need to finish it (``beat_times``)."""
    return price_target.normalize_mode(getattr(settings, "target_mode", "hours")) == price_target.TARGET_BEAT


def own_targets(settings: Settings) -> bool:
    """True when every game has its own target (price, combined or playthrough time)."""
    return price_target.per_game(getattr(settings, "target_mode", "hours"))


def game_target(appid: int, settings: Settings, hours: Optional[float] = None) -> float:
    """Target playtime of one game in hours; ``0`` = no target.

    A plan (v3.1.7) has a target per block: with ``hours`` (what the game has) it is the one of the block the game is in
    now, without them the highest it works towards.

    In price mode the target is computed per game from its price; a game without
    a price (free, not sold, not loaded yet) has no target there and is not idled.
    In combo mode a game with a price uses that target and every other title
    (free games, apps, tools, games without a price) the fixed target playtime.
    In playthrough mode the target is the time people need to finish the game; what
    happens to games without such a time is the setting ``beat_missing``.
    """
    breathe()       # every loop over the whole library comes by here
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.final(appid) if hours is None else plan.target(appid, hours)
    fixed = max(0.0, float(settings.skip_above_hours or 0.0))
    if price_mode(settings):
        return price_target.target_for(appid) or 0.0
    if combo_mode(settings):
        if not price_target.is_active():
            return 0.0  # prices not loaded yet: wait instead of guessing
        return price_target.target_for(appid) or fixed
    if beat_mode(settings):
        if not price_target.is_active():
            return 0.0  # times not loaded yet
        return price_target.target_for(appid) or (fixed if settings.beat_missing == "fixed" else 0.0)
    return fixed


def lacks_price(game: Game, settings: Settings) -> bool:
    """True when the target mode needs a price and this title has no target from it.

    Combo mode only skips titles while the prices are still loading, or titles
    without a price when the fixed target playtime is 0.
    """
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.lacks(game.appid, game.playtime_hours)
    if price_mode(settings):
        return not price_target.target_for(game.appid)
    if combo_mode(settings) or beat_mode(settings):
        return game_target(game.appid, settings) <= 0
    return False


def passes_filter(game: Game, settings: Settings) -> bool:
    """Type checkboxes and the name search from the settings."""
    breathe()
    allowed = {"game": settings.include_games, "free": settings.include_free,
               "app": settings.include_apps, "tool": settings.include_tools, "demo": settings.include_demos, "extra": settings.include_extra,
               "family": settings.include_family}
    if not allowed.get(game.kind, True):
        return False
    needle = settings.name_filter.strip().lower()
    return not needle or needle in game.name.lower()


@dataclass
class Selection:
    todo: list[Game] = field(default_factory=list)
    skipped: dict[str, list[Game]] = field(default_factory=lambda: {
        SKIP_DONE: [], SKIP_EXCLUDED: [], SKIP_PLAYTIME: [], SKIP_FILTERED: [], SKIP_NO_STATS: [],
        SKIP_REFUND: [], SKIP_NO_PRICE: [], SKIP_FAMILY: [], SKIP_LICENCE: []})

    def estimated_hours(self, settings: Settings) -> float:
        """How long the whole queue takes when every free slot takes the next game."""
        settings = playlists.still(settings)
        plan = playlists.plan(settings)
        if plan is not None:
            return plan_outlook(plan, (), self.todo, slot_share.playtime_slots(settings))[0] / 3600
        durations = [run_seconds(g, settings) for g in self.todo]
        return estimate_remaining([], durations, slot_share.playtime_slots(settings)) / 3600


def buffer_hours(settings: Settings) -> float:
    return playlists.extra_hours(settings, TARGET_BUFFER_HOURS)


def run_seconds(game: Game, settings: Settings) -> float:
    """How long one game runs (``0.0`` means endless until stopped).

    * ``skip_above_hours > 0`` and ``hours_per_game > 0``: runs until just past the
      target, capped at ``hours_per_game`` per pass.
    * ``skip_above_hours > 0`` and ``hours_per_game == 0``: only target playtime
      applies – each game runs straight until ``skip_above_hours + 0.1 h``.
    * ``skip_above_hours == 0`` and ``hours_per_game > 0``: runs ``hours_per_game``.
    * Both ``0``: endless mode (``0.0`` seconds sentinel) until stopped manually.
    """
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.seconds(game.appid, game.playtime_hours, TARGET_BUFFER_HOURS)
    limit = settings.hours_per_game
    target = game_target(game.appid, settings)
    if target > 0:
        needed = target - game.playtime_hours + buffer_hours(settings)
        hours = min(limit, needed) if limit > 0 else needed
        return max(60.0, hours * 3600)
    if limit > 0:
        return limit * 3600
    return 0.0


def start_minutes(rec: "handoff.HandoffJob", settings: Settings) -> int:
    """Playtime a worker taken over from another window had when its run started.

    Up to v1.8.1 a window that had itself taken the worker over wrote a playtime that
    already contained part of the run. The planned run time shows the real start:
    it was "target - start + buffer".
    """
    minutes = max(0, int(rec.playtime_minutes))
    if playlists.plan(settings) is not None:
        return minutes      # its version is newer than that mistake
    target = game_target(rec.appid, settings)
    if target > 0 and settings.hours_per_game <= 0 and rec.seconds > 60:
        planned = round((target + buffer_hours(settings)) * 60 - rec.seconds / 60)
        if 0 <= planned < minutes - 5:
            return planned
    return minutes


def note_hours(into: dict[int, float], reached: Mapping[int, float]) -> None:
    """Remember the hours ended runs reached; the highest number per game counts.
    The same for achievement counts (v2.1.8)."""
    for appid, hours in reached.items():
        into[appid] = max(into.get(appid, 0), hours)


def reaches_target(game: Game, settings: Settings) -> bool:
    """False when ``hours_per_game`` cuts the run short or both limits are off (endless)."""
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.reaches(game.appid, game.playtime_hours)
    target = game_target(game.appid, settings)
    if target <= 0:
        return settings.hours_per_game > 0
    if settings.hours_per_game <= 0:
        return True
    return target - game.playtime_hours + buffer_hours(settings) <= settings.hours_per_game


def is_endless_mode(settings: Settings) -> bool:
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.endless
    return settings.hours_per_game <= 0 and settings.skip_above_hours <= 0 and not own_targets(settings)


class SteamSlotPool:
    """Shared thread-safe pool enforcing Steam's 32 concurrent-app limit across all runners."""

    def __init__(self, max_slots: int = STEAM_PARALLEL_LIMIT) -> None:
        self.max_slots = max(1, int(max_slots))
        self._lock = threading.Lock()
        self._active: dict[int, str] = {}  # appid -> owner tag ("idle" | "achievements" | "test")
        # v1.6.6 (slot_share): what Achievements asks Playtime for; written by its runner only
        self.borrowed = 0
        self.wanted: frozenset[int] = frozenset()  # the games that start next
        self._asked: dict[int, str] = {}  # v1.7.0: games of trading cards that wait for a place
        self._watched: dict[int, Callable[[], bool]] = {}  # v2.1.7: held games no runner follows yet -> alive?

    def ask(self, borrowed: int, wanted: Iterable[int] = ()) -> None:
        self.borrowed, self.wanted = max(0, int(borrowed)), frozenset(wanted)

    def owner_of(self, appid: int) -> Optional[str]:
        with self._lock:
            return self._active.get(appid)

    def free(self) -> int:
        with self._lock:
            return self.max_slots - len(self._active)

    def try_acquire(self, appid: int, owner: str) -> bool:
        with self._lock:
            if appid in self._active or len(self._active) >= self.max_slots:
                reason = f"already owned by {self._active[appid]}" if appid in self._active else "pool full"
                dlog_debug("pool", f"acquire DENIED appid={appid} owner={owner} ({len(self._active)}/{self.max_slots}, {reason})")
                return False
            self._active[appid] = owner
            dlog_debug("pool", f"acquire OK appid={appid} owner={owner} ({len(self._active)}/{self.max_slots})")
            return True

    def hold(self, appid: int, owner: str, alive: Optional[Callable[[], bool]] = None) -> None:
        """v2.1.7: this game runs already (left by the previous version), so it has its place even in
        a full pool. While no runner follows it, ``alive`` tells :meth:`sweep` whether it still runs."""
        with self._lock:
            self._active.setdefault(appid, owner)
            if alive is None:
                self._watched.pop(appid, None)
            else:
                self._watched[appid] = alive

    def let_go(self, appid: int) -> None:
        """A held game that no runner took over has ended. Leaves a place somebody else has since alone."""
        with self._lock:
            if self._watched.pop(appid, None) is not None:
                self._active.pop(appid, None)

    def sweep(self) -> None:
        """Free the places of held games that ended before a runner took them over."""
        with self._lock:
            watched = list(self._watched.items())
        for appid, alive in watched:
            if not alive():
                self.let_go(appid)

    @property
    def asked(self) -> int:
        """Places somebody waits for in :meth:`wait_acquire` (Playtime makes room for them)."""
        return len(self._asked)

    def wait_acquire(self, appid: int, owner: str, seconds: float,
                     cancelled: Callable[[], bool] = lambda: False) -> bool:
        """v1.7.0: like :meth:`try_acquire`, but with shared places a full pool is no final answer.

        Playtime fills every place then. It sees that somebody asks, pauses one game and the
        place it leaves goes to this ``owner``."""
        if self.try_acquire(appid, owner):
            return True
        if seconds <= 0 or self.owner_of(appid) is not None:
            return False
        until = time.monotonic() + seconds
        with self._lock:
            self._asked[appid] = owner
        try:
            while time.monotonic() < until and not cancelled() and self.owner_of(appid) is None:
                time.sleep(0.2)
                if self.counts()[0] < self.max_slots and self.try_acquire(appid, owner):
                    return True
            return False
        finally:
            with self._lock:
                self._asked.pop(appid, None)

    def release(self, appid: int) -> None:
        with self._lock:
            prev = self._active.pop(appid, None)
            self._watched.pop(appid, None)
            if prev is not None:
                dlog_debug("pool", f"release appid={appid} owner={prev} ({len(self._active)}/{self.max_slots})")

    def counts(self) -> tuple[int, dict[str, int]]:
        with self._lock:
            per_owner: dict[str, int] = {}
            for owner in self._active.values():
                per_owner[owner] = per_owner.get(owner, 0) + 1
            return len(self._active), per_owner

    def active_appids(self) -> set[int]:
        with self._lock:
            return set(self._active)


def select_games(games: Iterable[Game], done: set[int], settings: Settings,
                 *, random_seed: Optional[int] = None) -> Selection:
    if isinstance(settings, playlists.RunView) and playlists.has_plan(settings):
        games = list(games)
        plans.learn(games)      # the blocks look at kind and name
    settings = playlists.still(settings)
    selection = Selection()
    plan = playlists.plan(settings)
    # a list can bring excluded games along, so the blocks look at that themselves
    excluded = {a for a in hidden_games.left_alone(settings) if plan is None or not plan.contains(a)}
    only = playlists.pool(settings)
    ranks = playlists.ranks(settings)
    for game in games:
        if plan is not None and game.appid in excluded:
            selection.skipped[SKIP_EXCLUDED].append(game)
        elif (only is not None and game.appid not in only) or not passes_filter(game, settings):
            selection.skipped[SKIP_FILTERED].append(game)
        elif game.appid in done and not playtime_decides(settings):
            selection.skipped[SKIP_DONE].append(game)
        elif game.appid in excluded:
            selection.skipped[SKIP_EXCLUDED].append(game)
        elif licence.held(game.appid):
            selection.skipped[SKIP_LICENCE].append(game)
        elif family.held(game.appid):
            selection.skipped[SKIP_FAMILY].append(game)
        elif lacks_price(game, settings):
            selection.skipped[SKIP_NO_PRICE].append(game)
        elif at_target(game, settings):
            selection.skipped[SKIP_PLAYTIME].append(game)
        elif refund_guard.is_held(game.appid):
            selection.skipped[SKIP_REFUND].append(game)
        else:
            selection.todo.append(game)
    # Default: games closest to the target first, so they are finished soonest
    # (least played first in endless mode). The user can pick another order.
    selection.todo.sort(key=lambda g: playtime_sort_key(g.appid, g.name, g.playtime_hours, settings,
                                                        random_seed=random_seed, ranks=ranks))
    phase = playlists.phase(settings)
    if phase is not None:           # v3.0.3: free and paid games one after the other, each in the order above
        selection.todo.sort(key=lambda g: phase(g.appid))
    return selection


def playtime_decides(settings: Settings) -> bool:
    """With a target playtime, Steam's real hours decide what is finished, not done.json.

    A title can be in the "done" list from an earlier run (or from the other app) while
    Steam still reports less than the target. It would show as "open" in the table but
    be skipped silently at the start. With a target, only ``at_target`` counts. The blocks of a plan look for themselves.
    """
    return playlists.plan(settings) is not None or playlists.ignores_done(settings) or settings.skip_above_hours > 0 or own_targets(settings)


def at_target(game: Game, settings: Settings) -> bool:
    """True when the game already has the target playtime (nothing left to idle)."""
    plan = playlists.plan(settings)
    if plan is not None:
        return plan.reached(game.appid, game.playtime_hours)
    target = game_target(game.appid, settings)
    return target > 0 and game.playtime_hours >= target


def playtime_sort_key(appid: int, name: str, played_hours: float, settings: Settings,
                      order: Optional[str] = None, *, random_seed: Optional[int] = None,
                      ranks: Optional[Mapping[int, int]] = None) -> tuple:
    """Return one sort key for both the Playtime queue and the overview table.

    ``least_left`` (default) puts the games with the least time left to the target
    first, ``most_left`` the opposite. Without a target (endless mode or only
    ``hours_per_game``) "time left" means "least played first".
    ``most_done`` puts the largest part of the target first (without one: the most played).
    ``ranks`` (AppID -> place) is the order of a playlist and beats all of them.
    With a plan every block has its own order, and the blocks stand one after the other.
    """
    plan = playlists.plan(settings)
    if plan is not None:
        place = plan.place(appid, played_hours)
        stage = plan.stages[min(place, len(plan.stages) - 1)]
        return (place, *_order_key(appid, name, played_hours, stage.target(appid) or 0.0, stage.order, random_seed, stage.ranks))
    return _order_key(appid, name, played_hours, game_target(appid, settings),
                      settings.playtime_order if order is None else order, random_seed, ranks)


def _order_key(appid: int, name: str, played_hours: float, target: float, order: str, random_seed: Optional[int],
               ranks: Optional[Mapping[int, int]]) -> tuple:
    if ranks is not None:
        return (ranks.get(appid, len(ranks)), name.lower(), appid)
    mode = normalize_playtime_order(order)
    low = name.lower()
    if mode == PT_ORDER_NAME_ASC:
        return (low, appid)
    if mode == PT_ORDER_NAME_DESC:
        return (_ReverseText(low), appid)
    if mode == PT_ORDER_RANDOM:
        seed = 0 if random_seed is None else int(random_seed)
        digest = hashlib.blake2b(f"pt:{seed}:{appid}".encode("ascii"), digest_size=8).digest()
        return (digest, appid)
    if mode == PT_ORDER_MOST_DONE:
        return (-(played_hours / target if target > 0 else played_hours), low, appid)
    left = max(0.0, target - played_hours) if target > 0 else played_hours
    if mode == PT_ORDER_MOST_LEFT:
        return (-left, low, appid)
    return (left, low, appid)


class _ReverseText:
    """Comparable wrapper that orders strings in descending lexicographical order."""

    __slots__ = ("value",)

    def __init__(self, value: str) -> None:
        self.value = value

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, _ReverseText):
            return NotImplemented
        return self.value > other.value

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, _ReverseText):
            return NotImplemented
        return self.value < other.value

    def __le__(self, other: object) -> bool:
        if not isinstance(other, _ReverseText):
            return NotImplemented
        return self.value >= other.value

    def __ge__(self, other: object) -> bool:
        if not isinstance(other, _ReverseText):
            return NotImplemented
        return self.value <= other.value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, _ReverseText):
            return NotImplemented
        return self.value == other.value


def achievement_sort_key(
    appid: int,
    name: str,
    unlocked: int,
    total: Optional[int],
    order: str,
    *,
    random_seed: Optional[int] = None,
) -> tuple:
    """Return a consistent sort key for both the Achievements queue and overview table."""
    mode = normalize_achievements_order(order)
    low = name.lower()
    if mode == ACH_ORDER_NAME_ASC:
        return (low, appid)
    if mode == ACH_ORDER_NAME_DESC:
        return (_ReverseText(low), appid)
    if mode == ACH_ORDER_RANDOM:
        seed = 0 if random_seed is None else int(random_seed)
        digest = hashlib.blake2b(f"{seed}:{appid}".encode("ascii"), digest_size=8).digest()
        return (digest, appid)
    if mode == ACH_ORDER_MOST:
        if total is not None and total > 0:
            return (0, -total, -unlocked, low, appid)
        return (1, 0, 0, low, appid)
    if mode == ACH_ORDER_LEAST:
        if total is not None and total > 0:
            return (0, total, -unlocked, low, appid)
        return (1, 0, 0, low, appid)
    if mode == ACH_ORDER_MOST_OPEN:
        if total is not None and total > 0:
            return (0, -max(0, total - unlocked), -total, low, appid)
        return (1, 0, 0, low, appid)
    # Default: ACH_ORDER_PROGRESS – closest to 100 % first, then A–Z
    return (-(unlocked / total) if total is not None and total > 0 else 0.0, low, appid)


def select_achievement_games(
    games: Iterable[Game],
    done: set[int],
    settings: Settings,
    *,
    random_seed: Optional[int] = None,
) -> Selection:
    """Achievements mode: every game with open achievements that is not excluded or already done."""
    settings = playlists.still(settings)
    selection = Selection()
    excluded = set(hidden_games.left_alone(settings))
    for game in games:
        if not passes_filter(game, settings):
            selection.skipped[SKIP_FILTERED].append(game)
        elif game.appid in excluded:
            selection.skipped[SKIP_EXCLUDED].append(game)
        elif licence.held(game.appid):
            selection.skipped[SKIP_LICENCE].append(game)
        elif family.held(game.appid, True):
            selection.skipped[SKIP_FAMILY].append(game)
        elif game.appid in done or game.achievements_reachable_done or dlc_sets.held(game.appid) or perfect_games.held(game):
            selection.skipped[SKIP_DONE].append(game)
        elif not game.has_achievements:
            selection.skipped[SKIP_NO_STATS].append(game)
        elif refund_guard.is_held(game.appid):
            selection.skipped[SKIP_REFUND].append(game)
        else:
            selection.todo.append(game)
    order = normalize_achievements_order(settings.achievements_order)
    seed = random_seed
    if order == ACH_ORDER_RANDOM and seed is None:
        seed = random.randrange(1, 2**31)
    selection.todo.sort(
        key=lambda g: achievement_sort_key(
            g.appid, g.name, g.achievements_unlocked, g.achievements_total,
            order, random_seed=seed,
        )
    )
    return selection


def worker_command(appid: int, seconds: float, achievements: bool, dll: Optional[str],
                   stop_file: Optional[str], achievements_only: bool = False,
                   frozen: Optional[bool] = None, achievements_max: int = 0,
                   achievements_delay: float = 0.0, debug: bool = False, steam_path: str = "",
                   achievements_natural: bool = False, achievements_delay_max: float = 0.0,
                   achievements_pacing: str = "", dlc_mode: str = "", set_goals: str = "") -> list[str]:
    from .worker_launch import worker_prefix

    prefix = worker_prefix(frozen)
    cmd = [*prefix, "--appid", str(appid),
           "--minutes", f"{seconds / 60:.4f}", "--parent-pid", str(os.getpid())]
    if achievements_only:
        cmd.append("--achievements-only")
    elif achievements:
        cmd.append("--achievements")
    if achievements or achievements_only:
        if achievements_max > 0:
            cmd += ["--achievements-max", str(achievements_max)]
        if achievements_delay > 0:
            cmd += ["--achievements-delay", f"{achievements_delay:g}"]
        if achievements_delay_max > achievements_delay:
            cmd += ["--achievements-delay-max", f"{achievements_delay_max:g}"]
        if achievements_natural:
            cmd.append("--achievements-natural")
        if achievements_pacing:
            cmd += ["--achievements-pacing", achievements_pacing]
        if dlc_mode:
            cmd += ["--dlc-sets", dlc_mode]
        if set_goals:
            cmd += ["--set-goals", set_goals]
    if dll:
        cmd += ["--dll", dll]
    if stop_file:
        cmd += ["--stop-file", stop_file]
    if steam_path.strip() and (achievements or achievements_only):
        cmd += ["--steam-path", steam_path.strip()]
    if debug:
        cmd.append("--debug")
    return cmd


@dataclass
class JobView:
    """What the window shows for one running game."""
    appid: int
    name: str
    state: str
    elapsed: float
    remaining: float
    total: float
    unlocked_now: int = 0
    achievements_total: Optional[int] = None
    # Playtime the game had when this run started (-1 = unknown). The window shows
    # start + elapsed instead of "library + elapsed": the library is refreshed while
    # the game runs and Steam's number already contains part of this run.
    start_hours: float = -1.0
    # Achievements the game had when this run started (-1 = unknown), for the same reason:
    # shown is start + unlocked_now, never "library + unlocked_now" (v2.1.8).
    start_unlocked: int = -1

    @property
    def fraction(self) -> float:
        return 0.0 if self.total <= 0 else min(1.0, self.elapsed / self.total)


@dataclass
class Snapshot:
    """A consistent picture of a run, taken under the scheduler's lock."""
    running: list[JobView]
    pending: list[Game]
    history: list[tuple[str, str, str]]  # (game name, "finished" | "stopped" | "error", detail)
    finished: int
    total: int
    remaining_seconds: float
    # appid -> hours the game had when its run ended (start + run time). Never "add this on top":
    # the library may be newer than the start of the run and contain part of it (v1.8.2).
    completed: dict[int, float] = field(default_factory=dict)
    completed_unlocked: dict[int, int] = field(default_factory=dict)  # appid -> count reached by ended jobs
    known_totals: dict[int, int] = field(default_factory=dict)  # appid -> total achievements reported by worker
    endless: bool = False
    waiting_for_games: bool = False
    later: frozenset[int] = frozenset()     # v3.0.3: games of the second table that wait until the first is through

    @property
    def fraction(self) -> float:
        if self.total <= 0:
            return 0.0
        part = sum(j.fraction for j in self.running)
        return min(1.0, (self.finished + part) / self.total)


def estimate_remaining(running_remaining: Iterable[float], pending: Iterable[float], slots: int) -> float:
    """Seconds until the whole queue is done: each pending game takes the next free slot.

    ``pending`` holds the run time of every waiting game, in queue order.
    """
    free_at = sorted(running_remaining)
    slots = max(1, slots)
    while len(free_at) < slots:
        free_at.append(0.0)
    heapq.heapify(free_at)
    end = max(free_at) if free_at else 0.0
    for seconds in pending:
        start = heapq.heappop(free_at)
        heapq.heappush(free_at, start + seconds)
        end = max(end, start + seconds)
    return end


def estimate_two_tables(first: Iterable[float], first_pending: Iterable[float], second: Iterable[float],
                        second_pending: Iterable[float], slots: int) -> float:
    """Like :func:`estimate_remaining`, but the second table only begins when the first is through (v3.0.3)."""
    end = estimate_remaining(first, first_pending, slots)
    rest = [r - end for r in second if r > end]
    return end + estimate_remaining(rest, second_pending, slots)


def plan_outlook(plan: "plans.Compiled", running: Iterable[tuple[int, float, float]], pending: Iterable[Game], slots: int,
                 ratio: float = 1.0) -> tuple[float, list[float], list[float]]:
    """(seconds until the plan is through, waiting runs of the first blocks, all runs of the blocks behind them).

    ``running``: AppID, hours it began with, seconds left. Blocks that run side by side are one step; a step begins when the
    one before it has ended. Every game brings the runs of its later blocks along. An endless block counts nothing."""
    count = len(plan.stages)
    now: list[list[float]] = [[] for _ in range(count)]
    wait: list[list[float]] = [[] for _ in range(count)]
    for appid, hours, left in running:
        now[min(plan.place(appid, hours), count - 1)].append(left)
        for index, seconds in plan.further(appid, hours, TARGET_BUFFER_HOURS):
            wait[index].append(seconds * ratio)
    for game in pending:
        hours = game.playtime_hours
        seconds = plan.seconds(game.appid, hours, TARGET_BUFFER_HOURS)
        if seconds > 0:
            wait[min(plan.place(game.appid, hours), count - 1)].append(seconds * ratio)
        for index, seconds in plan.further(game.appid, hours, TARGET_BUFFER_HOURS):
            wait[index].append(seconds * ratio)
    end, first, later = 0.0, None, []
    for start in sorted(set(plan.barriers)):
        blocks = [i for i in range(count) if plan.barriers[i] == start]
        runs = [r - end for i in blocks for r in now[i] if r > end]
        queue = [s for i in blocks for s in wait[i]]
        if not runs and not queue:
            continue
        took = estimate_remaining(runs, queue, slots)
        for i in blocks:        # a block with fewer places of its own can be what takes longest
            most = plan.places(i)
            if 0 < most < slots:
                took = max(took, estimate_remaining([r - end for r in now[i] if r > end], wait[i], most))
        end += took
        if first is None:
            first = queue
        else:
            later += queue + runs
    return end, first or [], later


ACHIEVEMENT_LINE = re.compile(
    r"Achievements: (\d+) newly unlocked, (\d+) in total(?:, (\d+) remaining)?(?:, (\d+) protected)?")
SINGLE_ACHIEVEMENT_LINE = re.compile(r"Achievement (\d+)/(\d+):")
DLC_LINE = re.compile(r"DEBUG " + dlc_sets.LINE + r"(\{.*\})$")
START_ACHIEVEMENT_LINE = re.compile(r"Achievements at start: (\d+)/(\d+)")


class Job:
    """One running worker process."""

    turned_away = False             # v2.3.6: Steam did not let this game connect
    remembered = True               # its hours go into the history of this program
    flags = 0                       # more creation flags for Windows, see self_destruct.py

    def __init__(self, game: Game, seconds: float, achievements: bool, dll: Optional[str],
                 stop_dir: Path, on_line: Callable[["Job", str], None], achievements_only: bool = False,
                 achievements_max: int = 0, achievements_delay: float = 0.0, debug: bool = False,
                 achievements_natural: bool = False, achievements_delay_max: float = 0.0,
                 steam_path: str = "", achievements_pacing: str = "", pacing_key: str = "",
                 dlc_mode: str = "", pacing_dir: str = "", set_goals: str = "") -> None:
        demo_check.guard(game.appid)        # v4.0.6: whoever asks, no demo gets playtime while demos are off
        self.game = game
        self.seconds = seconds
        self.started = time.monotonic()
        self.state = "starting"
        self.stop_file = stop_dir / f"stop_{game.appid}"
        try:
            self.stop_file.unlink(missing_ok=True)      # from a pause: it would end the game again at once
        except OSError as exc:
            dlog_warn("sched", f"[{game.appid}] could not remove the old stop file: {exc}")
        self.final_status: Optional[str] = None
        self.achievements: Optional[tuple[int, int]] = None  # (newly unlocked, total)
        self.achievements_remaining: Optional[int] = None
        self.achievements_protected: Optional[int] = None
        self.unlocked_now = 0
        self.start_unlocked = game.achievements_unlocked  # until the worker has asked Steam itself
        self.achievements_total: Optional[int] = game.achievements_total
        env = environment_for(game.appid)
        if not getattr(sys, "frozen", False):
            env["PYTHONPATH"] = str(SRC_DIR) + os.pathsep + env.get("PYTHONPATH", "")
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUNBUFFERED"] = "1"
        env.pop(unlock_pacing.KEY_ENV, None)
        if pacing_key:
            env[unlock_pacing.KEY_ENV] = pacing_key
        env.pop(pace_templates.DIR_ENV, None)
        if pacing_dir:
            env[pace_templates.DIR_ENV] = pacing_dir
        cmd = worker_command(game.appid, seconds, achievements, dll, str(self.stop_file), achievements_only,
                             achievements_max=achievements_max, achievements_delay=achievements_delay, debug=debug,
                             achievements_natural=achievements_natural, achievements_delay_max=achievements_delay_max,
                             steam_path=steam_path, achievements_pacing=achievements_pacing, dlc_mode=dlc_mode,
                             set_goals=set_goals)
        self.process = subprocess.Popen(
            cmd,
            env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL, creationflags=CREATE_NO_WINDOW | self.flags,
        )
        dlog_debug(
            "sched",
            f"spawned worker pid={self.process.pid} appid={game.appid} name={game.name!r} "
            f"seconds={seconds:.1f} ach={achievements} ach_only={achievements_only} "
            f"ach_max={achievements_max} ach_delay={achievements_delay}",
        )
        self._reader = threading.Thread(target=self._read, args=(on_line,), daemon=True)
        self._reader.start()
        if self.remembered:
            play_history.watch(self, play_history.ACH if achievements_only else play_history.IDLE)

    def _read(self, on_line) -> None:
        assert self.process.stdout is not None
        try:
            for raw in self.process.stdout:
                self._handle_line(raw.decode("utf-8", "replace").rstrip(), on_line)
        except (OSError, ValueError):
            pass  # pipe closed

    def _handle_line(self, line: str, on_line) -> None:
        single = SINGLE_ACHIEVEMENT_LINE.search(line)
        if single:
            self.unlocked_now = max(self.unlocked_now, int(single.group(1)))
        began = START_ACHIEVEMENT_LINE.search(line)
        if began:
            self.start_unlocked, self.achievements_total = int(began.group(1)), int(began.group(2))
        out_of_reach = DLC_LINE.search(line)
        if out_of_reach:
            dlc_sets.note(self.game.appid, out_of_reach.group(1))
        found = ACHIEVEMENT_LINE.search(line)
        if found:
            self.achievements = (int(found.group(1)), int(found.group(2)))
            self.unlocked_now = max(self.unlocked_now, int(found.group(1)))
            self.achievements_total = int(found.group(2))
            self.achievements_remaining = int(found.group(3)) if found.group(3) is not None else 0
            if found.group(4) is not None:
                self.achievements_protected = int(found.group(4))
        if " STATUS " in f" {line} ":
            parts = line.split("STATUS ", 1)[1].split()
            if parts:
                if parts[0] == "running" and self.state != "running":
                    # the clock starts when Steam has accepted the game
                    self.started = time.monotonic()
                self.state = parts[0]
            if parts and parts[0] in ("finished", "stopped", "error", licence.NO_LICENCE):
                self.final_status = parts[0]
                self.turned_away = parts[0] == "error" and "ConnectToGlobalUser" in line
        on_line(self, line)

    def handoff_record(self, mode: str) -> "handoff.HandoffJob":
        """What the next program version needs to take this worker over (v1.2.5)."""
        pid = int(self.process.pid)
        return handoff.HandoffJob(
            mode=mode, appid=self.game.appid, name=self.game.name, pid=pid,
            created=handoff.pid_created(pid), stop_file=str(self.stop_file), seconds=float(self.seconds),
            started_wall=time.time() - max(0.0, time.monotonic() - self.started), state=self.state,
            unlocked_now=self.unlocked_now, achievements_total=self.achievements_total,
            playtime_minutes=self.game.playtime_minutes, achievements_unlocked=self.start_unlocked,
        )

    def running(self) -> bool:
        return self.process.poll() is None

    def elapsed(self) -> float:
        raw = max(0.0, time.monotonic() - self.started)
        return raw if self.seconds <= 0 else min(self.seconds, raw)

    def remaining(self) -> float:
        return 0.0 if self.seconds <= 0 else max(0.0, self.seconds - self.elapsed())

    def request_stop(self) -> None:
        try:
            self.stop_file.parent.mkdir(exist_ok=True)      # somebody may have tidied the temp folder
            self.stop_file.write_text("stop")
        except OSError:
            pass

    def kill(self) -> None:
        if self.running():
            self.process.kill()

    def finish(self) -> None:
        self._reader.join(timeout=5)


class AdoptedProcess:
    """Stands in for ``subprocess.Popen`` for a worker another window started (v1.2.5)."""

    def __init__(self, pid: int, created: str) -> None:
        self.pid = pid
        self.created = created
        self.returncode: Optional[int] = None

    def poll(self) -> Optional[int]:
        if self.returncode is None and not handoff.same_process(self.pid, self.created):
            self.returncode = 0
        return self.returncode

    def kill(self) -> None:
        if self.poll() is None:
            handoff.kill_pid(self.pid)

    def wait(self, timeout: Optional[float] = None) -> int:
        deadline = None if timeout is None else time.monotonic() + timeout
        while self.poll() is None:
            if deadline is not None and time.monotonic() >= deadline:
                raise subprocess.TimeoutExpired("worker", timeout or 0.0)
            time.sleep(0.2)
        return self.returncode or 0


class AdoptedJob(Job):
    """A worker that kept running through an update; its output comes from the ``.out`` file."""

    def __init__(self, game: Game, record: "handoff.HandoffJob", on_line: Callable[["Job", str], None]) -> None:  # noqa: D107
        self.game = game
        self.seconds = record.seconds
        self.started = time.monotonic() - max(0.0, time.time() - record.started_wall)
        self.state = record.state or "running"
        self.stop_file = Path(record.stop_file)
        self.final_status = None
        self.achievements = None
        self.achievements_remaining = None
        self.achievements_protected = None
        self.unlocked_now = record.unlocked_now
        self.start_unlocked = game.achievements_unlocked
        self.achievements_total = record.achievements_total if record.achievements_total is not None \
            else game.achievements_total
        self.adopted = True
        self.process = AdoptedProcess(record.pid, record.created)  # type: ignore[assignment]
        self._offset = 0
        self._reader = threading.Thread(target=self._follow, args=(on_line,), daemon=True)
        self._reader.start()
        play_history.watch(self, play_history.ACH if record.mode == MODE_ACHIEVEMENTS else play_history.IDLE)

    def _drain(self, on_line) -> None:
        lines, self._offset = handoff.read_out_lines(self.stop_file, self._offset)
        for line in lines:
            self._handle_line(line, on_line)

    def _follow(self, on_line) -> None:
        while self.process.poll() is None:
            self._drain(on_line)
            time.sleep(1.0)
        time.sleep(0.3)  # the last lines are written right before the process ends
        self._drain(on_line)
        if self.final_status is None and self.seconds > 0 and self.remaining() <= 1.0:
            self.final_status = "finished"  # ran its full time, the last line was lost

    def finish(self) -> None:
        super().finish()
        handoff.remove_worker_files(self.stop_file)


class Scheduler:
    """Runs the selected games in the background, ``max_parallel`` at a time."""

    def __init__(self, games: list[Game], settings: Settings, done: set[int],
                 log: Callable[[str], None], on_change: Callable[[int, int, int], None],
                 dll: Optional[str] = None, seconds: Optional[float] = None,
                 done_file: Optional[Path] = None, remember: bool = True, mode: str = MODE_IDLE,
                 on_cleanup: Optional[Callable[[set[int]], None]] = None,
                 cleanup_delay: float = 3.0, slot_pool: Optional[SteamSlotPool] = None,
                 allow_achievements: Optional[bool] = None,
                 on_job_done: Optional[Callable[[int, str, float, float, int], None]] = None,
                 watch_mode: bool = False) -> None:
        self.pending = list(games)
        self.total = len(games)
        self.settings = settings
        self.done = done
        self.log = log
        self.on_change = on_change
        self.dll = dll
        self.fixed_seconds = seconds  # tests and the Test button use a fixed time
        self.mode = mode
        self.done_file = done_file
        self.remember = remember
        self.on_cleanup = on_cleanup
        self.cleanup_delay = max(0.0, cleanup_delay)
        self.slot_pool = slot_pool
        self.allow_achievements = allow_achievements
        self.on_job_done = on_job_done
        self.watch_mode = bool(watch_mode)
        self.hold: Callable[[], bool] = lambda: False     # v3.2.9: True = no game may start yet (friend_status.py)
        self.playtime_seed: Optional[int] = None  # random order seed for the Playtime queue
        self._seen_appids: set[int] = {g.appid for g in games}
        self._cleanup_queue: dict[int, float] = {}  # appid -> earliest monotonic time to clean
        self._standby_cleanup_flushed = False
        self.jobs: list[Job] = []
        self.history: list[tuple[str, str, str]] = []
        self._noted = False               # v3.1.7: the game that just ended belongs into done.json, see _next_block()
        self.unlocked = 0  # achievements unlocked in this run
        self.completed: dict[int, float] = {}
        self.completed_unlocked: dict[int, int] = {}
        self.known_totals: dict[int, int] = {}
        self.turned_away: dict[int, Game] = {}      # failed because Steam refused the connection (headless.py asks why)
        self.finished = 0
        self._stop = threading.Event()
        self._wake = threading.Event()
        self._paused = threading.Event()  # #16: you play yourself -> no workers
        self._requeue: set[int] = set()   # appids stopped by pause(), back into the queue when reaped
        self._owed: set[int] = set()      # v2.5.1: ran without counting, so its time is not over when the worker ends
        self._begun = 0                   # v3.0.3: the last table (free / paid) or block of the plan that has begun
        self._anew: set[int] = set()      # v3.1.6: stopped by a saved setting; nothing starts before all of them are back
        self._by_hand: set[int] = set()   # started by hand: the family rules do not apply (v1.6.9)
        self._lent: set[int] = set()      # ... stopped to make room for Achievements (v1.6.6)
        self._swapped: dict[int, int] = {}  # v2.2.7: stopped game -> the one closer to its target that starts instead
        self._swapped_in: set[int] = set()  # each game gets a place this way once per run
        self._was_shared = False          # Playtime runs (or ran a moment ago) with shared places
        self._loan = slot_share.Loan()
        self._lock = threading.Lock()
        self._stop_dir = Path(tempfile.mkdtemp(prefix="steam_idle_"))
        self._thread = threading.Thread(target=self._loop, daemon=True)

    # -- public ------------------------------------------------------------
    def start(self) -> None:
        dlog_info(
            "sched",
            f"Scheduler start mode={self.mode} total={self.total} parallel={self.parallel_limit} "
            f"watch_mode={self.watch_mode} remember={self.remember}",
        )
        self._thread.start()

    def ask_stop(self) -> None:
        """Only ask, wait for nobody; :meth:`stop` is still needed afterwards."""
        self._stop.set()
        self._wake.set()
        with self._lock:
            jobs = list(self.jobs)
        for job in jobs:
            job.request_stop()

    def stop(self, wait: float = 15.0) -> None:
        """Ask every worker to shut down cleanly; kill whatever is left after ``wait``."""
        dlog_info("sched", f"Scheduler stop requested mode={self.mode} active_jobs={len(self.jobs)} pending={len(self.pending)}")
        self._stop.set()
        self._wake.set()
        with self._lock:
            jobs = list(self.jobs)
        for job in jobs:
            job.request_stop()
        deadline = time.monotonic() + wait
        while time.monotonic() < deadline and any(j.running() for j in jobs):
            time.sleep(0.2)
        for job in jobs:
            if job.running():
                dlog_warn("sched", f"Force-killing unresponsive worker pid={job.process.pid} appid={job.game.appid}")
            job.kill()
        self._thread.join(timeout=5)
        for job in jobs:
            try:
                job.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
        self._reap()
        self._flush_cleanup(force=True)
        self._notify()

    # -- v1.2.5: hand running workers over to the next program version ------------
    def detach_for_handoff(self, grace: float = handoff.WORKER_GRACE_SECONDS) -> list["handoff.HandoffJob"]:
        """Stop managing the run WITHOUT stopping the running games.

        Every running worker gets a ``.handoff`` file (it now waits up to
        ``grace`` seconds for a new owner instead of stopping with this window)
        and is described in the returned list. Nothing new is started.
        """
        self._stop.set()
        self._wake.set()
        if self._thread.is_alive():
            self._thread.join(timeout=5)
        records: list[handoff.HandoffJob] = []
        deadline = time.time() + max(1.0, grace)
        with self._lock:
            jobs = [j for j in self.jobs if j.running()]
        for job in jobs:
            try:
                handoff.write_worker_handoff(job.stop_file, deadline)
            except OSError as exc:
                dlog_warn("update", f"[{job.game.appid}] could not hand the worker over: {exc}")
                continue
            records.append(job.handoff_record(self.mode))
        dlog_info("update", f"handed over {len(records)} worker(s) mode={self.mode}")
        return records

    def adopt(self, records: Iterable["handoff.HandoffJob"]) -> list[Game]:
        """Take over workers the previous program version left running (call before :meth:`start`).

        A game that is in the queue leaves the queue; a game that is not is
        added to the run. A worker that ended during the update is put back at
        the front of the queue unless it reported that it finished. Returns
        the games that are now followed.
        """
        adopted: list[Game] = []
        me = os.getpid()
        with self._lock:
            for rec in records:
                if rec.mode != self.mode or any(j.game.appid == rec.appid for j in self.jobs):
                    continue
                try:  # only our own stop files in the temp folder, never a path from elsewhere
                    rec = replace(rec, stop_file=handoff.safe_stop_file(rec.stop_file))
                except OSError:
                    dlog_info("update", f"[{rec.appid}] hand-over ignored: unexpected stop file")
                    continue
                idx = next((i for i, g in enumerate(self.pending) if g.appid == rec.appid), None)
                if idx is not None:
                    game = self.pending.pop(idx)
                else:
                    game = Game(rec.appid, rec.name or f"App {rec.appid}", playtime_minutes=rec.playtime_minutes,
                                achievements_unlocked=rec.achievements_unlocked,
                                achievements_total=rec.achievements_total)
                    self.total += 1
                    self._seen_appids.add(rec.appid)
                fresh = game
                if self.mode == MODE_IDLE:
                    # The library read just now already contains the run so far. The run time is
                    # counted from its start, so the playtime has to be the one from back then.
                    game = replace(game, playtime_minutes=start_minutes(rec, self.settings))
                # The same for achievements (v2.1.8). Never more than Steam has now: v2.1.7 and
                # older could hand over a number that was counted twice.
                start = rec.achievements_unlocked
                if game.achievements_total is not None:
                    start = min(start, game.achievements_unlocked)
                game = replace(game, achievements_unlocked=start)
                if not handoff.same_process(rec.pid, rec.created):
                    lines, _ = handoff.read_out_lines(rec.stop_file)
                    if handoff.final_status_in(lines) == "finished":
                        self.history.append((game.name, "finished", "update"))
                        self.finished += 1
                    else:
                        self.pending.insert(0, fresh)
                    handoff.remove_worker_files(rec.stop_file)
                    if self.slot_pool is not None:
                        self.slot_pool.let_go(rec.appid)
                    continue
                handoff.claim_worker(rec.stop_file, me)
                if self.slot_pool is not None:
                    self.slot_pool.hold(rec.appid, self.mode)
                self.jobs.append(AdoptedJob(game, rec, self._on_line))
                adopted.append(game)
                dlog_info("update", f"[{rec.appid}] {game.name}: worker pid={rec.pid} taken over "
                                    f"({max(0.0, time.time() - rec.started_wall):.0f}s run so far)")
        return adopted

    # -- pause while you play yourself (#16) ---------------------------------
    @property
    def is_paused(self) -> bool:
        return self._paused.is_set()

    def pause(self) -> int:
        """Stop every running worker and start nothing new until :meth:`resume`.

        The stopped games go back to the front of the queue with the time they
        already ran credited. Returns how many workers were asked to stop.
        """
        if self._paused.is_set():
            return 0
        self._paused.set()
        with self._lock:
            jobs = list(self.jobs)
            self._requeue.update(j.game.appid for j in jobs)
        for job in jobs:
            job.request_stop()
        dlog_info("sched", f"Scheduler paused mode={self.mode} stopping={len(jobs)}")
        self._wake.set()
        self._notify()
        return len(jobs)

    def resume(self) -> None:
        if not self._paused.is_set():
            return
        self._paused.clear()
        dlog_info("sched", f"Scheduler resumed mode={self.mode} pending={len(self.pending)}")
        self._wake.set()
        self._notify()

    @property
    def parallel_limit(self) -> int:
        base = self.settings.achievements_max_parallel if self.mode == MODE_ACHIEVEMENTS else self.settings.max_parallel
        cap = getattr(self, "schedule_cap", 0)
        if self.mode == MODE_IDLE and getattr(self.settings, "slot_share", False):
            share = self._share()
            if share is not None:
                base = max(1, self._playtime_places(share))
        return max(1, min(base, cap)) if cap and cap > 0 else base

    # -- shared places (v1.6.6, slot_share.py) -------------------------------
    def _share(self) -> Optional[dict]:
        """The options while Playtime and Achievements share their places, else None."""
        if self.slot_pool is None or self.fixed_seconds is not None or not getattr(self.settings, "slot_share", False):
            return None
        return slot_share.options_from(self.settings)

    def _playtime_places(self, share: dict) -> int:
        """Places Playtime may use right now (0 while Achievements needs all of them)."""
        _, owners = self.slot_pool.counts()
        ach = owners.get(MODE_ACHIEVEMENTS, 0)
        others = sum(n for owner, n in owners.items() if owner not in (MODE_IDLE, MODE_ACHIEVEMENTS))
        others += self.slot_pool.asked
        total = min(share["slot_share_total"], self.slot_pool.max_slots)   # fewer while your own game needs one
        return slot_share.playtime_limit(total, others, max(ach, self.slot_pool.borrowed))

    def _share_waiting(self, share: dict) -> list[int]:
        """The next achievement games that could start (only as many as matter; caller holds the lock)."""
        need = max(self.parallel_limit, share["slot_share_batch"])
        slow_room, slow = self._slow_room(share), self._slow_test(share)
        out: list[int] = []
        for game in self.pending:
            if len(out) >= need:
                break
            owner = self.slot_pool.owner_of(game.appid)
            if owner is not None and not (owner == MODE_IDLE and share["slot_share_same_game"]):
                continue
            if slow_room is not None and slow(game):
                if slow_room <= 0:
                    continue
                slow_room -= 1
            out.append(game.appid)
        return out

    def _slow_room(self, share: dict) -> Optional[int]:
        """How many more slow unlock runs may start; None = no extra limit."""
        most = share["slot_share_slow_max"]
        return max(0, most - sum(slot_share.is_slow(j.seconds, share) for j in self.jobs)) if most else None

    def _slow_test(self, share: dict) -> Callable[[Game], bool]:
        """Is this unlock run a slow one? Remembers equal games, a queue can hold thousands."""
        known: dict[tuple, bool] = {}

        def slow(game: Game) -> bool:
            key = (game.achievements_unlocked, game.achievements_total)
            if key not in known:
                known[key] = slot_share.is_slow(self.seconds_for(game), share)
            return known[key]
        return slow

    def _share_ask(self) -> None:
        """Achievements: say how many places are needed."""
        if self.mode != MODE_ACHIEVEMENTS or self.slot_pool is None:
            return
        share = self._share()
        if share is None or self._stop.is_set() or self._paused.is_set():
            self._loan.reset()
            self.slot_pool.ask(0)
            return
        with self._lock:
            waiting = self._share_waiting(share)
            running, limit = len(self.jobs), self.parallel_limit
        before = self._loan.borrowed
        borrowed = self._loan.update(time.monotonic(), running, len(waiting), limit, share)
        self.slot_pool.ask(borrowed, waiting[:max(0, limit - running)] if self._loan.open else ())
        if borrowed != before:
            dlog_info("sched", f"Shared places: Achievements needs {borrowed} (running={running} waiting={len(waiting)})")

    def _share_end(self) -> None:
        if self.mode == MODE_ACHIEVEMENTS and self.slot_pool is not None:
            self._loan.reset()
            self.slot_pool.ask(0)

    def _share_give(self) -> None:
        """Playtime: pause games until Achievements has the places it needs."""
        if self.mode != MODE_IDLE or self._paused.is_set() or self._stop.is_set():
            return
        share = self._share()
        if share is None:
            if self._was_shared:  # v1.7.0: switched off while more games run than Playtime may have on its own
                self._was_shared = False
                self._stop_surplus()
            return
        self._was_shared = True
        with self._lock:
            active = [j for j in self.jobs if j.game.appid not in self._requeue]
            count = len(active) - self._playtime_places(share)
            wanted = self.slot_pool.wanted
            swap = None
            if count <= 0 and not wanted:
                swap = self._share_swap(active, share) if count == 0 else None
                if swap is None:
                    return
                self._swapped[swap[0]] = swap[1]
                self._swapped_in.add(swap[1])
            picked = {swap[0]} if swap is not None else set(slot_share.pick_to_pause(
                [slot_share.Running(j.game.appid, j.remaining(), j.elapsed(), j.seconds <= 0) for j in active],
                count, share, wanted))
            jobs = [j for j in active if j.game.appid in picked]
            self._requeue |= picked
            self._lent |= picked
        for job in jobs:
            job.request_stop()
            text = Translator(self.settings.language)("share_log_paused", name=job.game.name)
            dlog_info("sched", f"[{job.game.appid}] {job.game.name}: paused to make room for Achievements")
            self.log(text)

    def _share_swap(self, active: list[Job], share: dict) -> Optional[tuple[int, int]]:
        """v2.2.7: while a place is lent, the game furthest from its target waits, not one that is nearly
        done. Returns (game that stops, game that starts), one pair at a time (caller holds the lock)."""
        if (self.slot_pool.borrowed <= 0 or len(active) != len(self.jobs) or self.fixed_seconds is not None
                or not self._least_left_first()):
            return None
        full = family.is_full(self.slot_pool.active_appids(), self.settings)
        phase = self._phase()       # v3.0.3: a game of the second table never takes the place of one of the first
        first = min((phase(j.game) for j in active), default=0) if phase is not None else 0
        # the queue is in order, so the closest ones are at its front (behind games that were paused)
        waiting = [(g.appid, self.seconds_for(g)) for g in self.pending[:2 * slot_share.STEAM_LIMIT]
                   if not (phase is not None and phase(g) > first) and g.appid not in self._swapped_in and self.slot_pool.owner_of(g.appid) is None
                   and not licence.held(g.appid) and not (full and family.is_borrowed(g.appid))
                   and not at_target(g, self.settings) and not lacks_price(g, self.settings)]
        return slot_share.pick_swap(
            [slot_share.Running(j.game.appid, j.remaining(), j.elapsed(), j.seconds <= 0) for j in active
             if j.game.appid not in self._by_hand], waiting, share)

    def _least_left_first(self) -> bool:
        plan = playlists.plan(self.settings)
        if plan is not None:
            return all(s.ranks is None and s.order == PT_ORDER_LEAST_LEFT for s in plan.stages)
        return (normalize_playtime_order(self.settings.playtime_order) == PT_ORDER_LEAST_LEFT
                and playlists.ranks(self.settings) is None)

    def set_schedule_cap(self, cap: int) -> None:
        """v1.3.8: an idle schedule may lower the number of games at the same time (0 = no cap).

        Games above the new limit are stopped and go back to the front of the queue."""
        cap = max(0, int(cap or 0))
        if cap == getattr(self, "schedule_cap", 0):
            return
        self.schedule_cap = cap
        extra = self._stop_surplus()
        dlog_info("sched", f"Schedule cap mode={self.mode} cap={cap} stopping={extra}")
        self._wake.set()
        self._notify()

    def _stop_surplus(self) -> int:
        """Games above the limit go back to the front of the queue. Returns how many."""
        extra = []
        with self._lock:
            active = [j for j in self.jobs if j.game.appid not in self._requeue]
            over = len(active) - self.parallel_limit
            if over > 0:
                extra = active[-over:]
                self._requeue.update(j.game.appid for j in extra)
        for job in extra:
            job.request_stop()
        return len(extra)

    def make_room(self, pick: str) -> int:
        """v1.9.9 (limit_watch): the pool has fewer places than games because the person plays a game
        of their own. The surplus goes back to the front of the queue. Returns how many."""
        if self.slot_pool is None or self._paused.is_set() or self._stop.is_set():
            return 0
        with self._lock:
            active = [j for j in self.jobs if j.game.appid not in self._requeue]
            leaving = len(self.jobs) - len(active)
            count = self.slot_pool.counts()[0] - leaving - self.slot_pool.max_slots
            if count <= 0 or not active:
                return 0
            opts = {**slot_share.DEFAULTS, "slot_share_pick": pick, "slot_share_keep_minutes": 0.0}
            picked = set(slot_share.pick_to_pause(
                [slot_share.Running(j.game.appid, j.remaining(), j.elapsed(), j.seconds <= 0) for j in active],
                count, opts))
            jobs = [j for j in active if j.game.appid in picked]
            self._requeue |= picked
        t = Translator(self.settings.language)
        for job in jobs:
            job.request_stop()
            dlog_info("sched", f"[{job.game.appid}] {job.game.name}: paused to make room for a game of your own")
            self.log(t("lw_log_room", name=job.game.name))
        self._wake.set()    # the lists show it as soon as the game has closed
        self._notify()
        return len(jobs)

    def restart_games(self, appids: Iterable[int]) -> int:
        """Stop these running games and start them again, with the time they already ran (v1.9.4)."""
        wanted = set(appids)
        with self._lock:
            jobs = [j for j in self.jobs if j.game.appid in wanted and j.game.appid not in self._requeue]
            self._requeue.update(j.game.appid for j in jobs)
        for job in jobs:
            job.request_stop()
        self._wake.set()
        return len(jobs)

    def take_back(self, minutes: Mapping[int, int]) -> None:
        """Steam never got these minutes (v2.5.1): the games count from where Steam sees them and run on."""
        def less(game: Game) -> Game:
            gone = minutes.get(game.appid, 0)
            return replace(game, playtime_minutes=max(0, game.playtime_minutes - gone)) if gone > 0 else game

        plans.recall(a for a, gone in minutes.items() if gone > 0)
        with self._lock:
            self.pending = [less(g) for g in self.pending]
            for job in self.jobs:
                if minutes.get(job.game.appid, 0) > 0:
                    job.game = less(job.game)
                    if self.mode == MODE_IDLE and self.fixed_seconds is None:
                        self._owed.add(job.game.appid)
            for appid, gone in minutes.items():
                if appid in self.completed:
                    self.completed[appid] = max(0.0, self.completed[appid] - gone / 60)
        self._notify()

    def correct(self, minutes: Mapping[int, int]) -> None:
        """These games have so many minutes, says Steam (v2.8.6): count from there and run on until the target."""
        plans.recall(minutes)
        with self._lock:
            self.pending = [replace(g, playtime_minutes=minutes[g.appid]) if g.appid in minutes else g for g in self.pending]
            for job in self.jobs:
                appid = job.game.appid
                if appid not in minutes:
                    continue
                before = minutes[appid] - int(job.elapsed() // 60)
                job.game = replace(job.game, playtime_minutes=before)
                if self.mode == MODE_IDLE and self.fixed_seconds is None:
                    self._owed.add(appid)
                if before < 0 and appid not in self._requeue:   # below zero means "unknown" elsewhere: begin a new run
                    self._requeue.add(appid)
                    job.request_stop()
            self.completed.update({a: m / 60 for a, m in minutes.items() if a in self.completed})
        self._wake.set()
        self._notify()

    def is_alive(self) -> bool:
        return self._thread.is_alive()

    @property
    def is_waiting_for_games(self) -> bool:
        with self._lock:
            return bool(self.watch_mode and not self.jobs and not self.pending and not self._stop.is_set())

    def enqueue_games(
        self,
        games: Iterable[Game],
        *,
        sort_order: Optional[str] = None,
        random_seed: Optional[int] = None,
        force_requeue: bool = False,
        front: bool = False,
    ) -> list[Game]:
        """Append (or prepend when ``front=True``) games into the live queue and wake Standby.

        Skips AppIDs that are already running, done, or were already queued during
        this scheduler run (unless ``force_requeue=True`` for explicit user re-queue).
        When ``front=True``, games already waiting further back in ``self.pending`` are
        promoted to the very front (index 0) so they start next.
        When ``sort_order`` is provided (Achievements mode) and ``front=False``, re-sorts
        ``self.pending`` so newly discovered games slot into the active ordering right away.
        """
        added: list[Game] = []
        promoted = False
        with self._lock:
            if self._stop.is_set():
                return []
            if front:
                games = list(games)
                self._by_hand.update(g.appid for g in games)
            running_ids = {j.game.appid for j in self.jobs}
            pending_ids = {g.appid for g in self.pending}
            to_prepend: list[Game] = []
            for game in games:
                if game.appid in running_ids:
                    continue
                if game.appid in self.done and not (self.mode == MODE_IDLE and playtime_decides(self.settings)):
                    continue
                if game.appid in pending_ids:
                    if front:
                        self.pending = [g for g in self.pending if g.appid != game.appid]
                        to_prepend.append(game)
                        promoted = True
                    continue
                if not force_requeue and game.appid in self._seen_appids:
                    continue
                self._seen_appids.add(game.appid)
                pending_ids.add(game.appid)
                if front:
                    to_prepend.append(game)
                else:
                    self.pending.append(game)
                added.append(game)
            if to_prepend:
                self.pending = to_prepend + self.pending
            if added:
                if self.mode == MODE_IDLE and not front:
                    # New games slot into the chosen Playtime order instead of piling up at the end.
                    self._sort_playtime_pending()
                elif sort_order is not None and not front:
                    order = normalize_achievements_order(sort_order)
                    seed = random.randrange(1, 2**31) if (order == ACH_ORDER_RANDOM and random_seed is None) else random_seed
                    self.pending.sort(
                        key=lambda g: achievement_sort_key(
                            g.appid, g.name, g.achievements_unlocked, g.achievements_total,
                            order, random_seed=seed,
                        )
                    )
                self.total += len(added)
                self._standby_cleanup_flushed = False
        if added or promoted:
            dlog_info("sched", f"Enqueued {len(added)} new game(s) (promoted={promoted}, front={front}) into mode={self.mode} (total={self.total})")
            dlog_debug("sched", f"Enqueued appids={[(g.appid, g.name) for g in (added or to_prepend)[:20]]}")
            self._wake.set()
            self._notify()
        return added or (to_prepend if promoted else [])

    def _sort_playtime_pending(self) -> None:
        """Sort waiting Playtime games by the chosen order (caller holds the lock)."""
        if self.fixed_seconds is not None:
            return
        settings = playlists.still(self.settings)
        ranks = playlists.ranks(settings)
        self.pending.sort(key=lambda g: playtime_sort_key(g.appid, g.name, g.playtime_hours, settings,
                                                          random_seed=self.playtime_seed, ranks=ranks))
        self._sort_tables()

    # -- one table or block after the other (v3.0.3, v3.1.7; the caller holds the lock) ------------------------
    def _phase(self) -> Optional[Callable[[Game], int]]:
        """Game -> the number of its table or block, None = the run knows only one."""
        found = playlists.phases(self.settings) if self.mode == MODE_IDLE and self.fixed_seconds is None else None
        return None if found is None else lambda game: found(game.appid, game.playtime_hours)

    def _sort_tables(self) -> None:
        """Waiting games table by table, those started by hand before all of them."""
        phase = self._phase()
        if phase is not None:
            self.pending.sort(key=lambda g: -1 if g.appid in self._by_hand else phase(g))

    def _waits(self, phase: Callable[[Game], int], index: int) -> bool:
        """True while a table before this one still has something to do. Once a table has begun, it is not
        interrupted by games that come in later: they just get the next free place."""
        before = playlists.barrier(self.settings, index) if index > self._begun else 0
        if before <= 0:
            return False
        # a game without a target never ends, so it cannot hold up the others either
        return (any(self._counts_before(phase, j.game, before) and j.seconds > 0 for j in self.jobs)
                or any(self._counts_before(phase, g, before) for g in self.pending))

    def _counts_before(self, phase: Callable[[Game], int], game: Game, index: int) -> bool:
        """Table ``index`` waits for this game. Not for games started by hand, for those the achievements run
        has right now, nor for borrowed ones that may only run a few at a time."""
        appid = game.appid
        if phase(game) >= index or appid in self._by_hand:
            return False
        if self.slot_pool is not None and self.slot_pool.owner_of(appid) not in (None, self.mode):
            return False
        return not (int(getattr(self.settings, "family_max_parallel", 0) or 0) and family.is_borrowed(appid))

    def _wrong_table(self) -> list[Job]:
        """Running games of a later table whose places an earlier one needs now, after a change of the settings."""
        phase = self._phase()
        self._begun = 0
        plan = playlists.plan(self.settings)
        out = self._over_limit(plan, phase) if plan is not None else []
        if phase is None:
            return out
        jobs = sorted((j for j in self.jobs if phase(j.game) and j.game.appid not in self._by_hand
                       and j.game.appid not in self._requeue and j not in out), key=lambda j: phase(j.game))
        if not jobs:
            return out
        waiting: dict[int, int] = {}        # table -> games that wait in it
        for g in self.pending:
            if self._counts_before(phase, g, phase(jobs[-1].game)):
                waiting[phase(g)] = waiting.get(phase(g), 0) + 1
        free, stopped = max(0, self.parallel_limit - len(self.jobs)), []
        for job in reversed(jobs):
            index = phase(job.game)
            first = playlists.barrier(self.settings, index)
            need = sum(n for table, n in waiting.items() if table < index)
            if any(table < first for table in waiting) or need > free + len(stopped):
                stopped.insert(0, job)
        return out + stopped

    def _over_limit(self, plan: "plans.Compiled", phase: Optional[Callable[[Game], int]]) -> list[Job]:
        """Running games above the number their block allows now."""
        out: list[Job] = []
        for index in range(len(plan.stages)):
            most = plan.places(index)
            if most:
                out += [j for j in self.jobs if (phase is None or phase(j.game) == index) and j.game.appid not in self._by_hand
                        and j.game.appid not in self._requeue][most:]
        return out

    def retarget(self, games: Iterable[Game], fresh: bool = False) -> tuple[int, int]:
        """Apply a target change (mode, hours, price goal) to a running Playtime run.

        The waiting queue is rebuilt from the whole library with the new settings, so
        titles the old target skipped (free games, games without a price, games that
        were already "done") can join and titles the new target no longer wants drop
        out. Running games whose run time changes are stopped and put back at the
        front of the queue with the time they ran credited; they restart at once with
        the new time left, or count as finished when they already reached the new
        target. Running games that a playlist chosen meanwhile does not contain just leave
        the run, unless they were started by hand. Returns ``(restarted, waiting)``.

        ``fresh`` (v3.1.6, the Save button): every running game stops, with its time credited, and once
        all of them have ended the run begins again from the top of the new list.
        """
        if self.mode != MODE_IDLE or self.fixed_seconds is not None or playlists.waits_for_prices(self.settings):
            return 0, len(self.pending)
        by_id = {g.appid: g for g in games}
        restart: list[Job] = []
        settings = playlists.still(self.settings)
        only = playlists.pool(settings)

        def ran(job: Job) -> Game:
            minutes = 0 if job.state == "starting" else int(job.elapsed() // 60)
            return replace(job.game, playtime_minutes=job.game.playtime_minutes + minutes)

        with self._lock:
            leaving = [j for j in self.jobs
                       if only is not None and j.game.appid not in only and j.game.appid not in self._by_hand]
            if fresh:       # what the new settings leave out, for another reason than a target it has reached
                others = [j for j in self.jobs if j not in leaving and j.game.appid in by_id and j.game.appid not in self._by_hand]
                wanted = {g.appid for g in select_games([ran(j) for j in others], self.done, settings).todo}
                leaving += [j for j in others if j.game.appid not in wanted
                            and not at_target(ran(j), settings) and not lacks_price(ran(j), settings)]
            running_ids = {j.game.appid for j in self.jobs}
            candidates = [g for g in by_id.values() if g.appid not in running_ids]
            for g in self.pending:  # keep extra AppIDs and other titles queued outside the library
                if g.appid not in by_id and g.appid not in running_ids:
                    candidates.append(g)
            sel = select_games(candidates, self.done, settings, random_seed=self.playtime_seed)
            chosen = {g.appid for g in sel.todo}
            self.pending = [g for g in self.pending if g.appid in self._by_hand and g.appid not in chosen
                            and (family.held(g.appid) or (only is not None and g.appid not in only))] + sel.todo
            self._seen_appids.update(g.appid for g in self.pending)
            gone = {j.game.appid for j in leaving}
            self._requeue -= gone
            self._seen_appids -= gone
            for job in self.jobs:
                if job.game.appid in gone or (job.state == "starting" and not fresh):
                    continue
                new_seconds = run_seconds(job.game, settings)
                endless_changed = (new_seconds <= 0) != (job.seconds <= 0)
                if fresh or endless_changed or abs(new_seconds - job.seconds) > 60 or at_target(ran(job), settings) \
                        or lacks_price(ran(job), settings):
                    restart.append(job)
            restart += [j for j in self._wrong_table() if j not in restart and j.game.appid not in gone]
            self._requeue.update(j.game.appid for j in restart)
            if fresh:
                self._anew.update(j.game.appid for j in self.jobs)
            self.total = self.finished + len(self.jobs) - len(leaving) + len(self.pending)
            self._sort_playtime_pending()
        for job in (*restart, *leaving):
            job.request_stop()
        dlog_info("sched", f"Retarget mode={getattr(self.settings, 'target_mode', 'hours')} "
                           f"fresh={fresh} restart={len(restart)} leaving={len(leaving)} waiting={len(self.pending)}")
        self._wake.set()
        self._notify()
        return len(restart), len(self.pending)

    def drop_held(self) -> int:
        """Let go of games the family rules hold back by now (v1.6.9), waiting or running.

        They leave the run and may come back once the rules allow them. Games started by hand stay,
        demos do not (v4.0.6). Games without a licence go as well (v1.7.5); the result counts the borrowed ones only.
        """
        if self.fixed_seconds is not None:
            return 0
        ach = self.mode == MODE_ACHIEVEMENTS
        with self._lock:
            out = {g.appid for g in (*self.pending, *(j.game for j in self.jobs))
                   if g.appid not in self._by_hand and family.held(g.appid, ach) or demo_check.held(g.appid)}
            # Steam did not answer, which proves nothing: what runs already may finish, only the waiting ones stay out
            out -= {j.game.appid for j in self.jobs if demo_check.held(j.game.appid) == demo_check.HOLD_UNCLEAR and not licence.held(j.game.appid)}
        if not out:
            return 0
        self._let_go(out, "Family and licence rules")
        return sum(1 for a in out if not licence.held(a) and not demo_check.held(a))

    def drop(self, appids: Iterable[int]) -> None:
        """v3.2.2: these games leave the run, waiting or running, unless they were started by hand."""
        out = set(appids) - self._by_hand
        if out and self.fixed_seconds is None:
            self._let_go(out, "Hidden games")

    def _let_go(self, out: set[int], why: str) -> None:
        with self._lock:
            jobs = [j for j in self.jobs if j.game.appid in out]
            before = len(self.pending)
            self.pending = [g for g in self.pending if g.appid not in out]
            self.total = max(self.finished, self.total - (before - len(self.pending)) - len(jobs))
            self._seen_appids -= out
            self._requeue -= out
        for job in jobs:
            job.request_stop()
        dlog_info("sched", f"{why}: {len(out)} game(s) left the {self.mode} run ({len(jobs)} running)")
        self._wake.set()
        self._notify()

    def refresh_playtime_queue(
        self,
        games_by_id: Optional[Mapping[int, Game]] = None,
        *,
        order: Optional[str] = None,
        random_seed: Optional[int] = None,
    ) -> int:
        """Bring waiting Playtime games up to date and re-sort them.

        * Replaces each waiting game with its fresh library entry, so a game that got
          playtime elsewhere (another run, the other app, Steam itself) is not started
          again with its old, too long time left.
        * Drops waiting games that have already reached the target.
        * Sorts the rest by ``order`` (default: the setting ``playtime_order``).

        Returns how many waiting games were dropped because they reached the target.
        """
        if self.mode != MODE_IDLE or self.fixed_seconds is not None:
            return 0
        if order is not None:
            self.settings.playtime_order = normalize_playtime_order(order)
        if random_seed is not None:
            self.playtime_seed = random_seed
        dropped: list[Game] = []
        with self._lock:
            if games_by_id:
                self.pending = [games_by_id.get(g.appid, g) for g in self.pending]
            keep, settings = [], playlists.still(self.settings)
            for g in self.pending:
                (dropped if (at_target(g, settings) or lacks_price(g, settings)) else keep).append(g)
            self.pending = keep
            self._sort_playtime_pending()
            if dropped:
                self.finished += len(dropped)
                for g in dropped:
                    self.history.append((g.name, "finished", "target"))
        if dropped:
            dlog_info("sched", f"Dropped {len(dropped)} waiting game(s) that already reached the target: "
                               f"{[(g.appid, g.name) for g in dropped[:20]]}")
        self._notify()
        return len(dropped)

    def reorder_pending(
        self,
        order: str,
        *,
        random_seed: Optional[int] = None,
        games_by_id: Optional[Mapping[int, Game]] = None,
    ) -> int:
        """Live re-sort waiting games in ``self.pending`` without interrupting active jobs."""
        mode = normalize_achievements_order(order)
        seed = random.randrange(1, 2**31) if (mode == ACH_ORDER_RANDOM and random_seed is None) else random_seed
        with self._lock:
            if games_by_id:
                self.pending = [games_by_id.get(g.appid, g) for g in self.pending]
            self.pending.sort(
                key=lambda g: achievement_sort_key(
                    g.appid, g.name, g.achievements_unlocked, g.achievements_total,
                    mode, random_seed=seed,
                )
            )
            count = len(self.pending)
        dlog_debug("sched", f"Reordered {count} pending game(s) in mode={self.mode} -> order={mode}")
        self._notify()
        return count

    def flush_completed_deltas(self) -> tuple[dict[int, float], dict[int, int]]:
        """Atomically read and clear what ended runs reached (hours, achievements), for a fresh library merge."""
        with self._lock:
            comp = dict(self.completed)
            comp_u = dict(self.completed_unlocked)
            self.completed.clear()
            self.completed_unlocked.clear()
            return comp, comp_u

    def forget_unlocked(self, appid: int) -> None:
        """The count of this game was just read from Steam, so what a run reached is out of date."""
        with self._lock:
            self.completed_unlocked.pop(appid, None)

    def seconds_for(self, game: Game, pace: Optional[dict] = None) -> float:
        if self.fixed_seconds is not None:
            return self.fixed_seconds
        if self.mode == MODE_ACHIEVEMENTS:
            if pace is None:
                pace = unlock_pacing.options_from(self.settings)
            if unlock_pacing.is_active(pace):
                total = game.achievements_total or 0
                open_count = max(0, total - game.achievements_unlocked) if total else 12
                return ACHIEVEMENT_SECONDS + unlock_pacing.estimate_seconds(
                    open_count, total, pace, self.settings.achievements_max)
            if self.settings.achievements_delay_seconds > 0:
                est_count = self.settings.achievements_max if self.settings.achievements_max > 0 else 10
                delay = self.settings.achievements_delay_seconds
                delay_max = getattr(self.settings, "achievements_delay_max_seconds", 0.0) or 0.0
                pause = (delay + delay_max) / 2 if delay_max > delay else delay
                return max(ACHIEVEMENT_SECONDS, est_count * pause + 5.0)
            return ACHIEVEMENT_SECONDS
        return run_seconds(game, self.settings)

    def snapshot(self) -> Snapshot:
        with self._lock:
            running = [JobView(j.game.appid, j.game.name, j.state, j.elapsed(), j.remaining(), j.seconds,
                               j.unlocked_now, j.achievements_total, j.game.playtime_hours,
                               getattr(j, "start_unlocked", -1))
                       for j in self.jobs]
            pending = list(self.pending)
            history = list(self.history)
            finished = self.finished
            completed = dict(self.completed)
            completed_unlocked = dict(self.completed_unlocked)
            known_totals = dict(self.known_totals)
            phase = self._phase()
            later: frozenset[int] = frozenset()
            if phase is not None:
                known: dict[int, bool] = {}
                here = [(g.appid, phase(g)) for g in (*(j.game for j in self.jobs), *pending)]
                for index in {i for _a, i in here}:
                    known[index] = self._waits(phase, index)
                later = frozenset(appid for appid, index in here if known[index])
            plan = playlists.plan(playlists.still(self.settings)) if self.mode == MODE_IDLE and self.fixed_seconds is None else None
            waiting = bool(self.watch_mode and not self.jobs and not self.pending and not self._stop.is_set())
        endless = (self.fixed_seconds is None and self.mode != MODE_ACHIEVEMENTS and is_endless_mode(self.settings))
        pace = unlock_pacing.options_from(self.settings) if self.mode == MODE_ACHIEVEMENTS else None  # once, not per game
        if endless:
            remaining = 0.0
        elif plan is not None:
            remaining = plan_outlook(plan, [(j.appid, j.start_hours, j.remaining) for j in running], pending,
                                     self.parallel_limit)[0]
        elif later:
            remaining = estimate_two_tables(
                [j.remaining for j in running if j.appid not in later],
                [self.seconds_for(g) for g in pending if g.appid not in later],
                [j.remaining for j in running if j.appid in later],
                [self.seconds_for(g) for g in pending if g.appid in later], self.parallel_limit)
        else:
            remaining = estimate_remaining([j.remaining for j in running],
                                           [self.seconds_for(g, pace) for g in pending], self.parallel_limit)
        return Snapshot(running, pending, history, finished, self.total, remaining,
                        completed, completed_unlocked, known_totals, endless=endless,
                        waiting_for_games=waiting, later=later)

    # -- internals -----------------------------------------------------------
    def _notify(self) -> None:
        self.on_change(len(self.jobs), self.finished, self.total)

    def _on_line(self, job: Job, line: str) -> None:
        body = line.split("] ", 1)[-1]
        if body.startswith("DEBUG "):
            dlog_debug("worker", f"[{job.game.appid}] {job.game.name}: {body[6:]}")
            return
        if "STATUS error" in body or f"STATUS {licence.NO_LICENCE}" in body or body.startswith("Achievements skipped:"):
            sev = LVL_WARN
        elif body.startswith("Achievements: ") or body.startswith("STATUS finished") or body.startswith("STATUS stopped"):
            sev = LVL_INFO
        else:
            sev = LVL_DEBUG
        get_logger().log(sev, "worker", f"[{job.game.appid}] {job.game.name}: {body}")
        self.log(f"{job.game.name}: {body}")

    def _reap(self) -> None:
        with self._lock:
            still = []
            for job in self.jobs:
                if job.running():
                    still.append(job)
                    continue
                job.finish()
                if self.slot_pool is not None:
                    self.slot_pool.release(job.game.appid)
                if job.state != "starting":     # Steam counts the time in both modes
                    note_hours(self.completed, {job.game.appid: job.game.playtime_hours + job.elapsed() / 3600})
                detail = ""
                reached = max(0, getattr(job, "start_unlocked", job.game.achievements_unlocked)) + job.unlocked_now
                if job.unlocked_now > 0 or job.achievements is not None:
                    note_hours(self.completed_unlocked, {job.game.appid: reached})
                if job.achievements_total is not None:
                    self.known_totals[job.game.appid] = job.achievements_total
                if job.achievements is not None:
                    self.unlocked += job.achievements[0]
                    detail = f"{job.achievements[0]}/{job.achievements[1]}"
                if job.game.appid in self._requeue and job.final_status != "finished" and not self._stop.is_set():
                    self._requeue.discard(job.game.appid)
                    game = replace(job.game, achievements_unlocked=max(job.game.achievements_unlocked, reached))
                    if self.mode == MODE_IDLE and job.state != "starting":
                        game = replace(game, playtime_minutes=game.playtime_minutes + int(job.elapsed() // 60))
                    if (self.mode == MODE_IDLE and self.fixed_seconds is None
                            and (at_target(game, self.settings) or lacks_price(game, self.settings))):
                        # a live target change made this game finished (or no longer wanted)
                        self.history.append((game.name, "finished", "target"))
                        self.finished += 1
                        if self.remember and at_target(game, self.settings) and self._writes_down(job.game):
                            self.done.add(game.appid)
                        if self.on_cleanup is not None:
                            self._cleanup_queue[job.game.appid] = time.monotonic() + self.cleanup_delay
                        continue
                    self.pending.insert(0, game)
                    if job.game.appid in self._lent:
                        self._lent.discard(job.game.appid)
                        if slot_share.options_from(self.settings)["slot_share_resume"] == slot_share.RESUME_QUEUE:
                            self._sort_playtime_pending()
                    near = self._swapped.pop(job.game.appid, None)
                    if near is not None:    # its place is for this one
                        self.pending.sort(key=lambda g: g.appid != near)
                    dlog_debug("sched", f"requeued paused appid={game.appid} ran={job.elapsed():.0f}s")
                    if self.on_cleanup is not None:
                        self._cleanup_queue[job.game.appid] = time.monotonic() + self.cleanup_delay
                    continue
                if job.game.appid in self._owed:
                    self._owed.discard(job.game.appid)
                    rest = replace(job.game, playtime_minutes=job.game.playtime_minutes + int(job.elapsed() // 60))
                    if job.final_status == "finished" and not self._stop.is_set() and self._same_aim(job.game, rest) \
                            and run_seconds(rest, self.settings) > 0:
                        self.pending.insert(0, rest)
                        continue
                self._requeue.discard(job.game.appid)
                self._lent.discard(job.game.appid)
                self._swapped.pop(job.game.appid, None)
                self.history.append((job.game.name, job.final_status or "error", detail))
                if (job.final_status or "error") == "error":
                    problems.note(problems.GAME, job.game.name)
                    if job.turned_away and self.fixed_seconds is None:
                        self.turned_away[job.game.appid] = job.game
                moved = self._next_block(job)
                if job.final_status == "finished":
                    self.finished += not moved
                    if self.on_job_done is not None:
                        try:
                            actual = max(0.0, time.monotonic() - job.started)
                            self.on_job_done(job.game.appid, self.mode, job.seconds, actual, job.unlocked_now)
                        except Exception:
                            pass
                    if self.fixed_seconds is not None:
                        complete = True
                    elif self.mode == MODE_ACHIEVEMENTS:
                        complete = job.achievements_remaining in (None, 0)
                        if complete and dlc_sets.finish(job.game.appid):
                            # v2.4.5: not done, it waits for a DLC. dlc_sets.py says when it may come back.
                            complete = False
                            self._seen_appids.discard(job.game.appid)
                            self.log(dlc_sets.log_line(Translator(self.settings.language), job.game.appid, job.game.name))
                    else:
                        complete = self._noted if playlists.plan(self.settings) is not None else (
                            reaches_target(job.game, self.settings) and not playlists.ignores_done(self.settings))
                    if self.remember and complete:
                        self.done.add(job.game.appid)
                        try:
                            if self.done_file is not None:
                                save_done(self.done, self.done_file)
                            else:
                                save_done(self.done)
                        except OSError as exc:
                            # Stays in memory; retried with the next finished game / on exit.
                            dlog_warn("store", f"done list not saved: {exc}")
                            self.log(f"⚠ Could not save the done list ({exc.__class__.__name__}); "
                                     "it is kept in memory and saved again with the next finished game.")
                elif job.final_status == licence.NO_LICENCE and self.fixed_seconds is None \
                        and licence.note_refused(job.game):
                    # v1.7.5: Steam answers but refuses this game. No error of the run, and no reason to
                    # try it again at once; it may come back later (licence.py says when).
                    self.finished += 1
                    self._seen_appids.discard(job.game.appid)
                elif job.final_status != "stopped":
                    err_msg = f"{job.game.name}: worker ended without finishing (exit code {job.process.returncode})"
                    dlog_warn("worker", f"[{job.game.appid}] {err_msg}")
                    self.log(err_msg)
                    if not self._stop.is_set():
                        self.finished += 1  # count it so the run can complete
                dlog_debug(
                    "sched",
                    f"reaped appid={job.game.appid} name={job.game.name!r} mode={self.mode} "
                    f"final={job.final_status} rc={job.process.returncode} elapsed={job.elapsed():.1f}s "
                    f"unlocked={job.unlocked_now} remaining_ach={job.achievements_remaining}",
                )
                if self.on_cleanup is not None:
                    self._cleanup_queue[job.game.appid] = time.monotonic() + self.cleanup_delay
            changed = len(still) != len(self.jobs)
            self.jobs = still
        if changed:
            self._notify()

    # -- what a finished game does next (v3.1.7; the caller holds the lock) ----------------------------------
    def _same_aim(self, before: Game, now: Game) -> bool:
        """Is this game still in the block (or on the way to the target) its run was for?"""
        plan = playlists.plan(self.settings)
        if plan is None:
            return not at_target(now, self.settings)
        index = plan.stage(before.appid, before.playtime_hours)
        return index >= 0 and plan.stage(now.appid, now.playtime_hours) == index

    def _writes_down(self, game: Game) -> bool:
        """Does a game that is through belong into the list of finished games?"""
        plan = playlists.plan(self.settings)
        if plan is None:
            return not playlists.ignores_done(self.settings)
        return plan.remembers(plan.stage(game.appid, game.playtime_hours), True)

    def _next_block(self, job: Job) -> bool:
        """The run of this game ended. With a plan its block is behind it now; True = it waits for the next one."""
        self._noted = False
        plan = playlists.plan(self.settings) if self.mode == MODE_IDLE and self.fixed_seconds is None else None
        if plan is None or job.final_status != "finished":
            return False
        game = job.game
        index = plan.stage(game.appid, game.playtime_hours)
        if index < 0 or not plan.reaches(game.appid, game.playtime_hours):
            return False
        plans.passed(plan.stages[index].id, game.appid)
        after = replace(game, playtime_minutes=game.playtime_minutes + int(job.elapsed() // 60))
        more = plan.stage(after.appid, after.playtime_hours) >= 0
        self._noted = plan.remembers(index, not more)
        if not more or self._stop.is_set():
            return False
        self._by_hand.discard(game.appid)
        self.pending.append(after)
        self._sort_playtime_pending()
        return True

    def _flush_cleanup(self, force: bool = False) -> None:
        if self.on_cleanup is None:
            return
        now = time.monotonic()
        with self._lock:
            active = {j.game.appid for j in self.jobs}
            ready = {aid for aid, due in self._cleanup_queue.items()
                     if aid not in active and (force or due <= now)}
            for aid in ready:
                self._cleanup_queue.pop(aid, None)
        if ready:
            try:
                self.on_cleanup(ready)
            except Exception:
                pass

    def _places_now(self, share: Optional[dict]) -> int:
        """Like :attr:`parallel_limit`, but Playtime may get no place at all while it lends them."""
        limit = self.parallel_limit
        return min(limit, self._playtime_places(share)) if share is not None and self.mode == MODE_IDLE else limit

    def _fill(self) -> None:
        if self._paused.is_set() or self.pending and self.hold():
            return
        with self._lock:
            if self._anew:
                self._anew &= {j.game.appid for j in self.jobs}
                if self._anew:
                    return      # stop first, then begin again (v3.1.6)
                self._sort_playtime_pending()
                self.pending.sort(key=lambda g: g.appid not in self._by_hand)
            started = False
            idx = 0
            share = self._share()
            slow = self._slow_test(share) if share is not None else None
            reserved = 0  # places kept for games that Playtime is just letting go
            phase = self._phase()
            plan = playlists.plan(self.settings) if self.mode == MODE_IDLE and self.fixed_seconds is None else None
            if phase is not None and self.pending:
                self._sort_tables()     # paused games come back to the front, also those of the second table
            while idx < len(self.pending) and not self._stop.is_set():
                if len(self.jobs) + reserved >= self._places_now(share):
                    break
                game = self.pending[idx]
                table = phase(game) if phase is not None and game.appid not in self._by_hand else 0
                if table and self._waits(phase, table):
                    break       # everything behind it belongs to this table or a later one
                if plan is not None and game.appid not in self._by_hand:
                    most = plan.places(table)
                    if most and sum(j.game.appid not in self._by_hand and (phase is None or phase(j.game) == table)
                                    for j in self.jobs) >= most:
                        idx += 1
                        while phase is not None and idx < len(self.pending) and phase(self.pending[idx]) == table:
                            idx += 1        # the whole block has to wait for a place of its own
                        if phase is None:
                            break
                        continue
                if demo_check.held(game.appid) or (self.fixed_seconds is None and game.appid not in self._by_hand
                                                   and licence.held(game.appid)):
                    # a demo, however it got here (v4.0.6), or the other run has just learned that Steam refuses it
                    self.pending.pop(idx)
                    self._seen_appids.discard(game.appid)
                    self.finished += 1
                    started = True
                    continue
                if share is not None:
                    if self.mode == MODE_IDLE and game.appid in self.slot_pool.wanted:
                        idx += 1  # Achievements comes first with this game
                        continue
                    if self.mode == MODE_ACHIEVEMENTS:
                        if self.slot_pool.counts()[0] >= share["slot_share_total"]:
                            break
                        if game.appid in self.slot_pool.wanted and self.slot_pool.owner_of(game.appid) == MODE_IDLE:
                            reserved += 1
                            idx += 1
                            continue
                        if self._slow_room(share) == 0 and slow(game):
                            idx += 1
                            continue
                if (self.slot_pool is not None and self.fixed_seconds is None and family.is_borrowed(game.appid)
                        and game.appid not in self._by_hand
                        and family.is_full(self.slot_pool.active_appids(), self.settings)):
                    idx += 1
                    continue
                if self.slot_pool is not None and not self.slot_pool.try_acquire(game.appid, self.mode):
                    # Either the shared 32-slot Steam pool is full or another runner is currently using this AppID
                    total_active, _ = self.slot_pool.counts()
                    if total_active >= self.slot_pool.max_slots:
                        break
                    idx += 1
                    continue
                self.pending.pop(idx)
                if (self.mode == MODE_IDLE and self.fixed_seconds is None
                        and (at_target(game, self.settings) or lacks_price(game, self.settings))):
                    # Never start a game that already has the target playtime.
                    if self.slot_pool is not None:
                        self.slot_pool.release(game.appid)
                    dlog_info("sched", f"[{game.appid}] {game.name}: already at target "
                                       f"({game.playtime_hours:.1f} h) – not started")
                    self.finished += 1
                    continue
                try:
                    ach_only = self.mode == MODE_ACHIEVEMENTS
                    already_100 = (game.achievements_total is not None and game.achievements_total > 0
                                   and game.achievements_unlocked >= game.achievements_total)
                    allow_ach = self.settings.unlock_achievements if self.allow_achievements is None else self.allow_achievements
                    want_ach = allow_ach and game.has_achievements and not already_100
                    pace = unlock_pacing.options_from(self.settings)
                    pace = unlock_pacing.for_game(pace, self.settings.ach_pace_games, game.appid)
                    pacing = unlock_pacing.encode_options(pace) if unlock_pacing.is_active(pace) else ""
                    friend_mode = bool(pacing) and pace["ach_pace_mode"] == unlock_pacing.MODE_FRIEND
                    self.jobs.append(Job(game, self.seconds_for(game), want_ach,
                                         self.dll, self._stop_dir, self._on_line,
                                         achievements_only=ach_only,
                                         achievements_max=self.settings.achievements_max,
                                         achievements_delay=self.settings.achievements_delay_seconds,
                                         achievements_natural=bool(getattr(self.settings, "achievements_natural", False)),
                                         achievements_delay_max=float(getattr(self.settings, "achievements_delay_max_seconds", 0.0) or 0.0),
                                         debug=is_debug_all(),
                                         steam_path=getattr(self.settings, "steam_path", "") or "",
                                         achievements_pacing=pacing, dlc_mode=dlc_sets.worker_mode(self.settings),
                                         set_goals=ach_sets.worker_goals(self.settings, game.appid),
                                         pacing_key=self.settings.api_key if friend_mode and (ach_only or want_ach)
                                         else "",
                                         pacing_dir=str(pace_templates.folder()) if friend_mode else ""))
                    started = True
                    self._begun = max(self._begun, table)
                except OSError as exc:
                    if self.slot_pool is not None:
                        self.slot_pool.release(game.appid)
                    err_msg = f"{game.name}: could not start worker: {exc}"
                    dlog_error("sched", f"[{game.appid}] {err_msg}", exc_info=exc)
                    self.log(err_msg)
                    self.finished += 1
        if started:
            self._notify()

    def _loop(self) -> None:
        self._notify()
        while not self._stop.is_set():
            self._reap()
            self._flush_cleanup(force=False)
            self._share_ask()
            self._share_give()
            self._fill()
            if not self.pending and not self.jobs and not self._paused.is_set():
                if not self.watch_mode:
                    break
                if not self._standby_cleanup_flushed and self._cleanup_queue:
                    deadline = max(self._cleanup_queue.values())
                    wait_sec = max(0.0, deadline - time.monotonic())
                    if wait_sec > 0:
                        self._wake.wait(min(wait_sec, 0.5))
                        self._wake.clear()
                        continue
                    self._flush_cleanup(force=True)
                    self._standby_cleanup_flushed = True
            self._wake.wait(0.5)
            self._wake.clear()
        self._share_end()
        self._reap()
        if self.on_cleanup is not None and self._cleanup_queue and not self._stop.is_set():
            deadline = max(self._cleanup_queue.values())
            while not self._stop.is_set() and time.monotonic() < deadline:
                time.sleep(0.2)
        self._flush_cleanup(force=True)
        self._notify()
