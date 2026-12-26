"""The rank hunter inside the engine (v1.9.5): hourly samples of the total and the daily look at the ladder."""
from __future__ import annotations

import dataclasses
import threading
import time
from dataclasses import dataclass
from typing import Any, Container, Mapping, Optional

from . import cache_store, config as cfg, playlists, price_target, profile_features, rank_hunter as rh, slot_share
from .debug_log import dlog_warn
from .library import Game, detect_local_steam_id, find_steam_folder

LOOK_SECONDS = 600.0
PROFILE_FILE = "profile_features_cache.json"


def account_id(settings: Any) -> str:
    """The Steam ID from the settings, else who is signed in to Steam here."""
    steam_id = str(settings.steam_id or "").strip()
    return steam_id if steam_id.isdigit() else detect_local_steam_id(find_steam_folder(settings.steam_path)) or ""


@dataclass(frozen=True)
class Paid:
    """Which games cost money (rules: :func:`playlists.is_paid`), and what is known about the rest."""

    ids: frozenset[int] = frozenset()
    priced: bool = False            # at least one price is there, so the view can be shown
    unasked: int = 0                # games nobody looked up a price for yet
    unsold: int = 0                 # games Steam sells no more and that do not count
    unsold_hours: float = 0.0


def paid_games(games, s: Any) -> Paid:
    """From the prices that are on this computer. Reads files: not for the thread of a window."""
    opts = rh.options_from(s)
    pool = [g for g in list(games or []) if rh.counts(g.kind, opts)]
    try:
        store = price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME, [g.appid for g in pool])
        own = price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME)
    except Exception:  # noqa: BLE001 - a broken cache file must not cost the total
        return Paid()
    ids = playlists.paid_ids(pool, store, own, opts["rank_paid_unsold"])
    rest = [g for g in pool if g.appid not in ids and g.kind not in ("free", "family")]
    unsold = [g for g in rest if g.kind == "game" and g.appid in store and not store[g.appid].free]
    return Paid(ids, bool(store or own), sum(1 for g in rest if g.appid not in store), len(unsold),
                sum(g.playtime_hours for g in unsold))


@dataclass(frozen=True)
class Known:
    """Which games Steam knows well enough to count (:mod:`profile_features`). A game without an answer counts for now."""

    ids: frozenset[int] = frozenset()
    checked: bool = False           # at least one answer is there, so the view can be shown
    unchecked: int = 0
    learning: int = 0               # games Steam "is learning about", left out
    learning_hours: float = 0.0


def known_games(games, s: Any) -> Known:
    """From the profile check on this computer. Reads a file: not for the thread of a window."""
    pool = counted(games, rh.options_from(s))
    try:
        rows = cache_store.load_entries(cfg.CACHE_DIR / PROFILE_FILE, "apps", [g.appid for g in pool])
        status = {int(key): str(row.get("status") or "") for key, row in rows.items()}
    except Exception:  # noqa: BLE001 - a broken cache file must not cost the total
        return Known()
    learning = [g for g in pool if status.get(g.appid) == profile_features.LIMITED]
    left_out = {g.appid for g in learning}
    return Known(frozenset(g.appid for g in pool if g.appid not in left_out), bool(status),
                 sum(1 for g in pool if not status.get(g.appid)), len(learning), sum(g.playtime_hours for g in learning))


def counted(games, opts: Mapping, only: Optional[Container[int]] = None) -> list[Game]:
    """``only``: the games of a view, None = the whole library."""
    return [g for g in list(games or []) if rh.counts(g.kind, opts) and (only is None or g.appid in only)]


def total_hours(games, opts: Mapping, only: Optional[Container[int]] = None) -> float:
    return sum(g.playtime_hours for g in counted(games, opts, only))


def live_games(games, session_hours: Mapping, snapshot: Any = None) -> list[Game]:
    """The library with the hours of this minute. A run counts from its start, never on top of
    Steam's number, which already contains part of it."""
    reached = dict(session_hours)
    if snapshot is not None:
        now_at = {**snapshot.completed, **{j.appid: j.start_hours + j.elapsed / 3600
                                           for j in snapshot.running if j.start_hours >= 0}}
        for appid, hours in now_at.items():
            reached[appid] = max(reached.get(appid, 0.0), hours)
    return [dataclasses.replace(g, playtime_minutes=max(g.playtime_minutes, int(reached[g.appid] * 60)))
            if g.appid in reached else g for g in list(games or [])]


def running_games(games, playing, opts: Mapping, only: Optional[Container[int]] = None) -> int:
    """How many games add to the total right now (hours per hour). ``playing``: the AppIDs that run."""
    kinds = {g.appid: g.kind for g in list(games or [])}
    return sum(1 for appid in playing if rh.counts(kinds.get(appid, ""), opts) and (only is None or appid in only))


@dataclass(frozen=True)
class View:
    """The whole library or a part of it, with everything the card shows about it."""

    report: rh.Report
    running: int        # so many games add to it right now
    games: int


@dataclass(frozen=True)
class Views:
    all: View
    paid: Optional[View]            # None = no prices yet
    prices: Paid = Paid()
    known: Optional[View] = None    # None = no game was checked yet
    steam: Known = Known()

    def pick(self, name: str) -> View:
        return {"paid": self.paid, "known": self.known}.get(name) or self.all


def make_views(games: list[Game], done: set, s: cfg.Settings, keeper: rh.Keeper,
               playing=()) -> Optional[Views]:
    """Every view, from :func:`live_games`; ``None`` without a library. Reads files: not for a window's thread."""
    if not games:
        return None
    opts, prices, steam = rh.options_from(s), paid_games(games, s), known_games(games, s)

    def view(name: str, only: Optional[Container[int]]) -> View:
        report = make_report(games, done, s, keeper, name, only)
        return View(report, running_games(games, playing, opts, only), len(counted(games, opts, only)))

    return Views(view("all", None), view("paid", prices.ids) if prices.priced else None, prices,
                 view("known", steam.ids) if steam.checked else None, steam)


def make_report(games: list[Game], done: set, s: cfg.Settings, keeper: rh.Keeper, name: str = "all",
                only: Optional[Container[int]] = None) -> Optional[rh.Report]:
    """One view (its ``name`` in :data:`rh.VIEWS`, its games in ``only``)."""
    if not games:
        return None
    opts, steam_id = rh.options_from(s), account_id(s)
    total = total_hours(games, opts, only)
    recent = sum(g.recent_minutes for g in counted(games, opts, only)) / 60
    now = time.time()
    samples = [*keeper.samples(steam_id, name), (now, total)]
    the_pace = rh.pace(samples, recent, slot_share.playtime_slots(s), opts, now)
    limit, open_hours = rh.outlook(games, set(done), playlists.view(s), total, only)
    return rh.report(total, the_pace, opts, limit, open_hours, keeper.ladder(steam_id), steam_id, keeper.looks(steam_id))


def take_sample(keeper: rh.Keeper, games: list[Game], s: cfg.Settings) -> None:
    """Remember the totals of :func:`live_games` for the pace (at most once an hour). Not for a window's thread."""
    opts, prices, steam = rh.options_from(s), paid_games(games, s), known_games(games, s)
    try:
        keeper.note(account_id(s), total_hours(games, opts), opts["rank_history_days"])
        if prices.priced:
            keeper.note(account_id(s), total_hours(games, opts, prices.ids), opts["rank_history_days"], view="paid")
        if steam.checked:
            keeper.note(account_id(s), total_hours(games, opts, steam.ids), opts["rank_history_days"], view="known")
    except OSError as exc:
        dlog_warn("rank", f"{rh.FILE}: {exc.__class__.__name__}")


def ask_ladder(keeper: rh.Keeper, s: cfg.Settings) -> bool:
    """Look at Steam Ladder now, on a thread of its own."""
    steam_id, key = account_id(s), s.ladder_key.strip()
    return bool(steam_id and key and s.rank_ladder) and keeper.fetch(
        steam_id, s.rank_ladder_area, key, refresh=rh.refresh_profile if s.rank_ladder_refresh else None)


def look_at_ladder(keeper: rh.Keeper, s: cfg.Settings) -> None:
    """The look on its own, when the last answer is old enough. Not for a window's thread."""
    if keeper.is_due(account_id(s), rh.options_from(s), s.ladder_key.strip()):
        ask_ladder(keeper, s)


class RankMixin:
    """Expects the attributes of :class:`headless.Engine`."""

    settings: cfg.Settings
    runners: dict
    games: Optional[list[Game]]
    done: set

    def _rank_init(self) -> None:
        self.rank = rh.Keeper(lambda: cfg.DATA_DIR / rh.FILE)
        self._rank_next = 0.0
        self._rank_writing = False

    def rank_games(self) -> list[Game]:
        run = self.runners.get("playtime")
        return live_games(self.games, self._session_hours, run.snapshot() if run is not None else None)

    def rank_playing(self) -> frozenset[int]:
        """The games that collect playtime right now."""
        run = self.runners.get("playtime")
        return frozenset() if run is None or run.is_paused else frozenset(j.appid for j in run.snapshot().running)

    def rank_views(self) -> Optional[Views]:
        return make_views(self.rank_games(), self.done, self.settings, self.rank, self.rank_playing())

    def ask_ladder(self) -> bool:
        return ask_ladder(self.rank, self.settings)

    def _rank_tick(self, now: float) -> None:
        """Every ten minutes; the files are read and written on a thread."""
        if now < self._rank_next or self._rank_writing or self.loading or not self.games:
            return
        self._rank_next, self._rank_writing = now + LOOK_SECONDS, True
        s, games = self.settings, self.rank_games()

        def work() -> None:
            try:
                take_sample(self.rank, games, s)
                if not self._holds("scans"):
                    look_at_ladder(self.rank, s)
            except OSError as exc:
                dlog_warn("rank", f"{rh.FILE}: {exc.__class__.__name__}")
            finally:
                self._rank_writing = False

        threading.Thread(target=work, name="rank-sample", daemon=True).start()
