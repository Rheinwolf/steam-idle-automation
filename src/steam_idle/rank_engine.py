"""The rank hunter inside the engine (v4.3.8): hourly samples of the total and the daily look at the ladder."""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Mapping, Optional

from . import config as cfg, playlists, rank_hunter as rh, slot_share
from .debug_log import dlog_warn
from .library import Game, detect_local_steam_id, find_steam_folder

LOOK_SECONDS = 600.0


def account_id(settings: Any) -> str:
    """The Steam ID from the settings, else who is signed in to Steam here."""
    steam_id = str(settings.steam_id or "").strip()
    return steam_id if steam_id.isdigit() else detect_local_steam_id(find_steam_folder(settings.steam_path)) or ""


def total_hours(games, opts: Mapping) -> float:
    return sum(g.playtime_hours for g in games if rh.counts(g.kind, opts))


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


def running_games(games, snapshot: Any, opts: Mapping) -> int:
    """How many games add to the total right now (hours per hour)."""
    kinds = {g.appid: g.kind for g in list(games or [])}
    return sum(1 for j in snapshot.running if rh.counts(kinds.get(j.appid, ""), opts))


def make_report(games: list[Game], done: set, s: cfg.Settings, keeper: rh.Keeper) -> Optional[rh.Report]:
    """Everything the card shows, from :func:`live_games`; ``None`` without a library.
    Reads files: not for the thread of a window."""
    if not games:
        return None
    opts, steam_id = rh.options_from(s), account_id(s)
    total = total_hours(games, opts)
    recent = sum(g.recent_minutes for g in games if rh.counts(g.kind, opts)) / 60
    now = time.time()
    samples = [*keeper.samples(steam_id), (now, total)]
    the_pace = rh.pace(samples, recent, slot_share.playtime_slots(s), opts, now)
    limit, open_hours = rh.outlook(games, set(done), playlists.view(s), total)
    return rh.report(total, the_pace, opts, limit, open_hours, keeper.ladder(steam_id), steam_id)


def take_sample(keeper: rh.Keeper, games: list[Game], s: cfg.Settings) -> None:
    """Remember the total of :func:`live_games` for the pace (at most once an hour). Not for a window's thread."""
    opts = rh.options_from(s)
    try:
        keeper.note(account_id(s), total_hours(games, opts), opts["rank_history_days"])
    except OSError as exc:
        dlog_warn("rank", f"{rh.FILE}: {exc.__class__.__name__}")


def ask_ladder(keeper: rh.Keeper, s: cfg.Settings) -> bool:
    """Look at Steam Ladder now, on a thread of its own."""
    steam_id, key = account_id(s), s.ladder_key.strip()
    return bool(steam_id and key and s.rank_ladder) and keeper.fetch(steam_id, s.rank_ladder_area, key)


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

    def rank_running(self) -> int:
        run = self.runners.get("playtime")
        if run is None or run.is_paused:
            return 0
        return running_games(self.games, run.snapshot(), rh.options_from(self.settings))

    def rank_report(self) -> Optional[rh.Report]:
        return make_report(self.rank_games(), self.done, self.settings, self.rank)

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
