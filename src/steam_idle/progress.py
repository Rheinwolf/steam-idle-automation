"""The whole library as rows for the overview table (playtime and achievements), with overall progress."""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Iterable, Mapping, Optional

from . import demo_check, dlc_sets, family, hidden_games, licence, plans, playlists
from .config import Settings
from .give_way import breathe
from .library import Game
from .scheduler import (Snapshot, achievement_sort_key, game_target, lacks_price, note_hours, passes_filter,
                        playtime_sort_key)

# Row states, in the order they are sorted in the table
ROW_RUNNING = "running"
ROW_WAITING = "waiting"
ROW_OPEN = "open"
ROW_CHECKED = "checked"
ROW_DONE = "done"
ROW_NO_ACHIEVEMENTS = "no_achievements"
ROW_EXCLUDED = "excluded"
ROW_FILTERED = "filtered"
ORDER = {
    ROW_RUNNING: 0,
    ROW_WAITING: 0,
    ROW_OPEN: 0,
    ROW_CHECKED: 3,
    ROW_DONE: 4,
    ROW_NO_ACHIEVEMENTS: 5,
    ROW_EXCLUDED: 6,
    ROW_FILTERED: 7,
}


# The Achievements table keeps running / waiting / open as separate blocks.
ACH_ORDER = dict(ORDER, **{ROW_RUNNING: 0, ROW_WAITING: 1, ROW_OPEN: 2})

# Running, waiting and open titles share one list in the chosen order, so the table
# reads top to bottom exactly in the order the games are worked through. A running
# game climbs live as it gains time; it does not jump to a separate block on top.
ACTIVE_STATES = (ROW_RUNNING, ROW_WAITING, ROW_OPEN)

# Status tabs above the Achievements table (like the Free Packages tabs)
ACH_TAB_ALL = "all"
ACH_TAB_OPEN = "open"
ACH_TAB_DONE = "done"
ACH_TAB_CHECKED = "checked"
ACH_TAB_SKIPPED = "skipped"
ACH_TABS = (ACH_TAB_ALL, ACH_TAB_OPEN, ACH_TAB_DONE, ACH_TAB_CHECKED, ACH_TAB_SKIPPED)
# The Playtime table has the same tabs, only nothing to check there (v2.1.0).
PT_TABS = (ACH_TAB_ALL, ACH_TAB_OPEN, ACH_TAB_DONE, ACH_TAB_SKIPPED)
_ACH_TAB_OF_STATE = {
    ROW_RUNNING: ACH_TAB_OPEN,
    ROW_WAITING: ACH_TAB_OPEN,
    ROW_OPEN: ACH_TAB_OPEN,
    ROW_DONE: ACH_TAB_DONE,
    ROW_CHECKED: ACH_TAB_CHECKED,
    ROW_NO_ACHIEVEMENTS: ACH_TAB_SKIPPED,
    ROW_EXCLUDED: ACH_TAB_SKIPPED,
    ROW_FILTERED: ACH_TAB_SKIPPED,
}


def achievement_tab_of(state: str) -> str:
    """The status tab a row of the Playtime or Achievements table belongs to."""
    return _ACH_TAB_OF_STATE.get(state, ACH_TAB_OPEN)


def count_achievement_tabs(rows: Iterable["Row"]) -> dict[str, int]:
    """Number of rows per status tab (``all`` counts every row)."""
    counts = {tab: 0 for tab in ACH_TABS}
    for row in rows:
        counts[ACH_TAB_ALL] += 1
        counts[achievement_tab_of(row.state)] += 1
    return counts


def checked_appids(rows: Iterable["Row"]) -> list[int]:
    """AppIDs of the "Checked" tab: the rest is protected, or Steam refuses the game (no licence)."""
    return [r.appid for r in rows if r.state == ROW_CHECKED]


def without_protected(games: Optional[list[Game]], appids: Iterable[int]) -> Optional[list[Game]]:
    """Copy of ``games`` where the given titles count no protected achievements.

    Used by "Retry protected": such a title is no longer "reachable done", so it
    shows as open again and the Achievements run picks it up and re-checks it
    against Steam's current schema. Steam re-reports the real number on that run.
    """
    if games is None:
        return None
    wanted = set(appids)
    if not wanted:
        return games
    return [replace(g, achievements_protected=0) if g.appid in wanted and g.achievements_protected else g
            for g in games]


@dataclass
class Row:
    appid: int
    name: str
    kind: str
    state: str
    played_hours: float
    fraction: float
    detail: str = ""  # worker state, or why a game is held back (family.HOLDS, licence.NO_LICENCE, dlc_sets.MISSING)
    unlocked: int = 0
    total_achievements: Optional[int] = None
    protected: int = 0  # server-only achievements a client cannot unlock
    blocked: int = 0    # locked ones that need a missing DLC or are archived (dlc_sets.py)
    target: float = 0.0  # target hours of this game (per game in price-per-hour mode)
    group: str = ""      # v3.0.3: its table when free and paid games run one after the other (playlists.GROUPS, the id of a block)
    whole: float = -1.0  # v3.1.7: how far it is on the way through all blocks of the plan; -1 = like ``fraction``

    @property
    def counts(self) -> bool:
        """Excluded, filtered and no-achievement titles do not count towards overall progress."""
        return self.state not in (ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS)


@dataclass
class LibraryView:
    rows: list[Row]
    fraction: float  # overall progress of every counted title
    counted: int
    done: int
    unlocked_total: int = 0
    achievements_total: int = 0


def live_played_hours(library_hours: float, job) -> float:
    """Hours of a running game without counting the current run twice.

    The library is reloaded while games run (auto refresh) and Steam's own number
    already contains part of the current run. Adding the whole run time on top of
    that showed e.g. 30.8 h for a game that really had 25.9 h with a 26 h target.
    The run itself started at ``job.start_hours``, so start + run time is the true
    value; Steam's number wins only when it is higher.
    """
    start = getattr(job, "start_hours", -1.0)
    if start is None or start < 0:
        return library_hours + job.elapsed / 3600
    return max(library_hours, start + job.elapsed / 3600)


def live_unlocked(library_count: int, job) -> int:
    """Achievements of a running game, counted once like :func:`live_played_hours` (v2.1.8).

    Seen with "Zup! X": 628 of 2880 unlocked, the window showed 1093, because the library was
    read again after 465 of them and the whole run was added on top.
    """
    start = getattr(job, "start_unlocked", -1)
    if start is None or start < 0:
        return library_count + job.unlocked_now
    return max(library_count, start + job.unlocked_now)


def build_view(games: Iterable[Game], settings: Settings, done: set[int], snapshot: Optional[Snapshot],
               session_hours: Optional[Mapping[int, float]] = None, active: bool = False,
               *, random_seed: Optional[int] = None, other: Optional[Snapshot] = None) -> LibraryView:
    """Playtime overview of the whole library.

    ``session_hours``: hours the titles had when their run in this session ended.
    Steam reports late, so the higher number of the two is shown. They are never added
    up: a library loaded during the run already contains part of it (v1.8.2).
    ``other``: the achievements run. Steam counts the time of its games too (v2.1.8).
    """
    if playlists.has_plan(settings):
        games = list(games)
        plans.learn(games)
    settings = playlists.table_view(settings)
    plan = playlists.plan(settings)
    session = dict(session_hours or {})
    running = {}
    pending: dict[int, int] = {}  # appid -> position in the live queue
    if snapshot is not None:
        note_hours(session, snapshot.completed)
        if active:
            running = {job.appid: job for job in snapshot.running}
            pending = {g.appid: i for i, g in enumerate(snapshot.pending)}
    if other is not None:
        note_hours(session, other.completed)
        note_hours(session, {j.appid: j.start_hours + j.elapsed / 3600 for j in other.running
                             if j.start_hours >= 0 and j.state != "starting"})
    excluded = set(hidden_games.left_alone(settings))
    if plan is not None:        # a list may bring excluded games along
        excluded = {a for a in excluded if not plan.contains(a)}
    only, phase = playlists.shown_pool(settings), playlists.phases(settings)     # v3.0.3
    rows = []
    for count, game in enumerate(games):
        if count % 64 == 0:
            breathe()
        job = running.get(game.appid)
        played = max(game.playtime_hours, session.get(game.appid, 0.0))
        if job is not None:
            played = live_played_hours(played, job)
        # a running game belongs to the block its run began in, even when it is past that target by now
        at = job.start_hours if plan is not None and job is not None and job.start_hours >= 0 else played
        target = game_target(game.appid, settings, at)
        whole = -1.0
        if plan is not None:
            through = job is None and plan.reached(game.appid, played)
            fraction = 1.0 if through else min(1.0, played / target) if target > 0 else job.fraction if job else 0.0
            if phase is not None and not through:
                final = plan.final(game.appid)
                whole = min(1.0, played / final) if final > 0 else fraction
        elif target > 0:
            fraction = min(1.0, played / target)
        elif game.appid in done:
            fraction = 1.0
        else:
            fraction = job.fraction if job else 0.0
        why = family.held(game.appid) if job is None and game.appid not in pending else ""
        if why in (licence.NO_LICENCE, demo_check.HOLD_UNCLEAR) and fraction >= 1.0:
            why = ""  # already done: the missing licence changes nothing
        if why or not passes_filter(game, settings) or (job is None and only is not None and game.appid not in only) \
                or (job is None and lacks_price(game, settings)):
            state = ROW_FILTERED
        elif game.appid in excluded:
            state = ROW_EXCLUDED
        elif job is not None:
            state = ROW_RUNNING
        elif game.appid in pending:
            state = ROW_WAITING
        elif fraction >= 1.0 or (plan is None and target <= 0 and game.appid in done):
            state = ROW_DONE
        else:
            state = ROW_OPEN
        rows.append(Row(game.appid, game.name, game.kind, state, played, fraction, job.state if job else why,
                        target=target, whole=whole, group="" if phase is None else playlists.group_of(settings, game.appid)
                        if plan is None else plan.of(game.appid, at).id))

    def order_key(r: Row) -> tuple:
        # One list for running, waiting and open games, sorted live by the chosen order
        # (default: least time left first). The queue uses the same order, so the games
        # are started top to bottom, and a running game climbs as its hours grow.
        if r.state in ACTIVE_STATES:
            return (ORDER[r.state], playtime_sort_key(r.appid, r.name, r.played_hours, settings,
                                                      random_seed=random_seed))
        return (ORDER[r.state], r.name.lower(), r.appid)

    rows.sort(key=order_key)
    if phase is not None:       # the phone shows one list, so its games stand there in the same order as here
        if plan is None:
            rows.sort(key=lambda r: phase(r.appid, r.played_hours))
        else:
            place = {s.id: s.index for s in plan.stages}
            rows.sort(key=lambda r: place[r.group])
    counted = [r for r in rows if r.counts]
    overall = sum(r.fraction if r.whole < 0 else r.whole for r in counted) / len(counted) if counted else 0.0
    return LibraryView(rows, overall, len(counted), sum(1 for r in counted if r.state == ROW_DONE))


def build_achievement_view(games: Iterable[Game], settings: Settings, ach_done: set[int],
                           snapshot: Optional[Snapshot] = None,
                           session_unlocked: Optional[Mapping[int, int]] = None,
                           active: bool = False,
                           session_totals: Optional[Mapping[int, int]] = None,
                           *,
                           random_seed: Optional[int] = None, other: Optional[Snapshot] = None) -> LibraryView:
    """Achievements overview of the whole library: running, waiting, open, done and no-achievement titles.

    ``session_unlocked``: how many achievements the titles had when their run in this session
    ended. Like the hours in :func:`build_view` they are never added up (v2.1.8).
    ``other``: the playtime run, which can unlock achievements along the way.
    """
    extra_unlocked = dict(session_unlocked or {})
    totals_map = dict(session_totals or {})
    running = {}
    pending_pos: dict[int, int] = {}
    if snapshot is not None:
        note_hours(extra_unlocked, snapshot.completed_unlocked)
        for appid, total in snapshot.known_totals.items():
            totals_map[appid] = total
        if active:
            running = {job.appid: job for job in snapshot.running}
            pending_pos = {g.appid: idx for idx, g in enumerate(snapshot.pending)}
    if other is not None:
        note_hours(extra_unlocked, other.completed_unlocked)
        note_hours(extra_unlocked, {j.appid: j.start_unlocked + j.unlocked_now for j in other.running
                                    if j.start_unlocked >= 0 and j.unlocked_now > 0})

    excluded = set(hidden_games.left_alone(settings))
    rows: list[Row] = []
    for count, game in enumerate(games):
        if count % 64 == 0:
            breathe()
        job = running.get(game.appid)
        total = game.achievements_total
        if total is None:
            if job is not None and job.achievements_total is not None:
                total = job.achievements_total
            elif game.appid in totals_map:
                total = totals_map[game.appid]

        unlocked = max(game.achievements_unlocked, extra_unlocked.get(game.appid, 0))
        if job is not None:
            unlocked = live_unlocked(unlocked, job)
        if total is not None and total >= 0:
            unlocked = min(unlocked, total)

        has_ach = (total > 0) if total is not None else game.has_stats
        in_done = has_ach and game.appid in ach_done
        is_complete = (
            (total is not None and total > 0 and unlocked >= total)
            or (total is None and in_done)
        )
        protected = max(0, int(getattr(game, "achievements_protected", 0) or 0))
        blocked = dlc_sets.blocked(game.appid) if has_ach and not is_complete else 0    # v2.4.5: DLC missing
        # Every achievement a client can reach is unlocked: the rest is protected.
        reachable_done = (total is not None and total > 0 and protected > 0
                          and unlocked + protected >= total)
        is_checked_partial = (not is_complete) and (in_done or reachable_done)

        if not has_ach:
            fraction = 0.0
        elif total is not None and total > 0:
            fraction = min(1.0, unlocked / total)
        elif is_complete:
            fraction = 1.0
        else:
            fraction = 0.0

        why = family.held(game.appid, True) if job is None and game.appid not in pending_pos else ""
        no_licence = why == licence.NO_LICENCE
        if (no_licence or why == demo_check.HOLD_UNCLEAR) and (is_complete or not has_ach):
            why = ""
        if (why and not no_licence) or not passes_filter(game, settings):
            state = ROW_FILTERED
        elif game.appid in excluded:
            state = ROW_EXCLUDED
        elif job is not None:
            state = ROW_RUNNING
        elif game.appid in pending_pos:
            state = ROW_WAITING
        elif not has_ach:
            state = ROW_NO_ACHIEVEMENTS
        elif is_complete:
            state = ROW_DONE
        elif no_licence:
            state = ROW_CHECKED  # v1.7.5: Steam refuses it, so there is nothing left to do here
        elif blocked and dlc_sets.held(game.appid):
            state, why = ROW_CHECKED, dlc_sets.MISSING
        elif is_checked_partial:
            state = ROW_CHECKED
        else:
            state = ROW_OPEN

        rows.append(Row(game.appid, game.name, game.kind, state, game.playtime_hours, fraction,
                        job.state if job else why, unlocked=unlocked, total_achievements=total,
                        protected=protected, blocked=blocked))

    def _row_sort_key(r: Row) -> tuple:
        if r.state == ROW_WAITING:
            return (ACH_ORDER[r.state], pending_pos.get(r.appid, 0))
        if r.state == ROW_OPEN:
            return (
                ACH_ORDER[r.state],
                achievement_sort_key(
                    r.appid, r.name, r.unlocked, r.total_achievements,
                    settings.achievements_order, random_seed=random_seed,
                ),
            )
        return (ACH_ORDER[r.state], r.name.lower(), r.appid)

    rows.sort(key=_row_sort_key)
    counted = [r for r in rows if r.counts]
    overall = sum(r.fraction for r in counted) / len(counted) if counted else 0.0
    unlocked_sum = sum(r.unlocked for r in counted if r.total_achievements)
    total_sum = sum(r.total_achievements for r in counted if r.total_achievements)
    done_count = sum(1 for r in counted if r.state in (ROW_DONE, ROW_CHECKED))
    return LibraryView(rows, overall, len(counted), done_count,
                       unlocked_total=unlocked_sum, achievements_total=total_sum)
