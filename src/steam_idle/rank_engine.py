"""The rank hunter inside the engine (v4.3.8): hourly samples of the total and the daily look at the ladder."""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Mapping, Optional

from . import config as cfg, rank_hunter as rh, slot_share
from .debug_log import dlog_warn
from .library import Game, detect_local_steam_id, find_steam_folder

LOOK_SECONDS = 600.0


def account_id(settings: Any) -> str:
    """The Steam ID from the settings, else who is signed in to Steam here."""
    steam_id = str(settings.steam_id or "").strip()
    return steam_id if steam_id.isdigit() else detect_local_steam_id(find_steam_folder(settings.steam_path)) or ""


def total_hours(games, opts: Mapping) -> float:
    return sum(g.playtime_hours for g in games if rh.counts(g.kind, opts))


def build_report(games: list[Game], s: Any, done: set[int], keeper: rh.Keeper) -> rh.Report:
    """Also for the phone (v4.4.8). Reads files."""
    opts, steam_id = rh.options_from(s), account_id(s)
    total = total_hours(games, opts)
    recent = sum(g.recent_minutes for g in games if rh.counts(g.kind, opts)) / 60
    now = time.time()
    samples = [*keeper.samples(steam_id), (now, total)]
    the_pace = rh.pace(samples, recent, slot_share.playtime_slots(s), opts, now)
    limit, open_hours = rh.outlook(games, done, s, total)
    return rh.report(total, the_pace, opts, limit, open_hours, keeper.ladder(steam_id), steam_id)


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
        """The library with the hours of this minute. A run counts from its start, never on top of
        Steam's number, which already contains part of it."""
        reached = dict(self._session_hours)
        run = self.runners.get("playtime")
        if run is not None:
            snap = run.snapshot()
            now_at = {**snap.completed, **{j.appid: j.start_hours + j.elapsed / 3600
                                           for j in snap.running if j.start_hours >= 0}}
            for appid, hours in now_at.items():
                reached[appid] = max(reached.get(appid, 0.0), hours)
        return [dataclasses.replace(g, playtime_minutes=max(g.playtime_minutes, int(reached[g.appid] * 60)))
                if g.appid in reached else g for g in list(self.games or [])]

    def rank_running(self) -> int:
        """How many games add to the total right now (hours per hour)."""
        run, opts = self.runners.get("playtime"), rh.options_from(self.settings)
        if run is None or run.is_paused:
            return 0
        kinds = {g.appid: g.kind for g in list(self.games or [])}
        return sum(1 for j in run.snapshot().running if rh.counts(kinds.get(j.appid, ""), opts))

    def rank_report(self) -> Optional[rh.Report]:
        """Everything the window shows; ``None`` without a library. Reads files: not for the window's thread."""
        games = self.rank_games()
        if not games:
            return None
        return build_report(games, self.settings, set(self.done), self.rank)

    def ask_ladder(self) -> bool:
        s = self.settings
        steam_id, key = account_id(s), s.ladder_key.strip()
        if not rh.LADDER_READY or not steam_id or not key or not s.rank_ladder:
            return False
        return self.rank.fetch(steam_id, s.rank_ladder_area, key)

    def _rank_tick(self, now: float) -> None:
        """Every ten minutes; the files are read and written on a thread."""
        if now < self._rank_next or self._rank_writing or self.loading or not self.games:
            return
        self._rank_next, self._rank_writing = now + LOOK_SECONDS, True
        s, games = self.settings, self.rank_games()
        opts = rh.options_from(s)

        def work() -> None:
            try:
                steam_id = account_id(s)
                self.rank.note(steam_id, total_hours(games, opts), opts["rank_history_days"])
                if not self._holds("scans") and self.rank.is_due(steam_id, opts, s.ladder_key.strip()):
                    self.ask_ladder()
            except OSError as exc:
                dlog_warn("rank", f"{rh.FILE}: {exc.__class__.__name__}")
            finally:
                self._rank_writing = False

        threading.Thread(target=work, name="rank-sample", daemon=True).start()
