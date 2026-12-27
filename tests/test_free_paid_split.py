"""v3.0.3: free and paid games in two tables, one after the other, and free games only."""
from __future__ import annotations

import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import playlists as pl, scheduler as sch  # noqa: E402
from steam_idle.config import PT_ORDER_LEAST_LEFT, PT_ORDER_MOST_LEFT, Settings  # noqa: E402
from steam_idle.eta import playtime_load, simulate_total  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.price_target import StorePrice  # noqa: E402
from steam_idle.progress import ROW_FILTERED, build_view  # noqa: E402

HOUR = 3600.0
FREE_GAMES = (1, 2, 3)
PAID_GAMES = (11, 12, 13)


def game(appid: int, hours: float = 0.0, kind: str = "game") -> Game:
    return Game(appid, f"G{appid}", int(hours * 60), kind=kind)


def library() -> list[Game]:
    """With a target of 10 hours: 1 and 11 are closest to it, 3 and 13 have the most left."""
    return [game(13, 1), game(3, 2), game(12, 4), game(2, 5), game(11, 8), game(1, 9)]


def settings(active: str, **kw) -> Settings:
    split = {k: kw.pop(k) for k in list(kw) if k in pl.SPLIT_DEFAULTS}
    s = Settings(**{"excluded": [], "skip_above_hours": 10, "hours_per_game": 0, "max_parallel": 2,
                    "playtime_order": PT_ORDER_LEAST_LEFT, **kw})
    s.playlist_active, s.playlist_split = active, {**pl.SPLIT_DEFAULTS, **split}
    return s


class Job:
    """Stands in for a worker process: running until asked to stop."""

    def __init__(self, g: Game, seconds: float, *_a, **_k) -> None:
        self.game, self.seconds, self.started = g, seconds, time.monotonic()
        self.state, self.final_status, self.stopped, self.unlocked_now = "running", None, False, 0
        self.achievements = self.achievements_total = self.achievements_remaining = None
        self.process = SimpleNamespace(returncode=0, pid=0)

    def running(self) -> bool:
        return not self.stopped

    def elapsed(self) -> float:
        return time.monotonic() - self.started

    def remaining(self) -> float:
        return max(0.0, self.seconds - self.elapsed())

    def request_stop(self) -> None:
        self.stopped, self.final_status = True, "stopped"

    def finish(self) -> None:
        pass


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.addCleanup(pl.set_groups, None)
        self.addCleanup(pl.set_paid, None)
        pl.set_groups({**dict.fromkeys(FREE_GAMES, "free"), **dict.fromkeys(PAID_GAMES, "paid")})
        patch = mock.patch.object(sch, "Job", Job)
        patch.start()
        self.addCleanup(patch.stop)

    def sched(self, s: Settings, games=None) -> sch.Scheduler:
        games = library() if games is None else games
        run = sch.select_games(games, set(), pl.view(s)).todo
        folder = Path(tempfile.mkdtemp())
        out = sch.Scheduler(run, pl.view(s), set(), log=lambda m: None, on_change=lambda *a: None,
                            done_file=folder / "done.json", cleanup_delay=0)
        return out


class Groups(unittest.TestCase):
    def group(self, kind="game", store=None, own=0.0, **options) -> str:
        return pl.group(1, kind, store, {1: own}, {**pl.SPLIT_DEFAULTS, **options})

    def test_every_game_has_one_side(self) -> None:
        self.assertEqual(self.group(store=StorePrice(999, 1999)), "paid")
        self.assertEqual(self.group(store=StorePrice(free=True)), "free")
        self.assertEqual(self.group(kind="free", store=StorePrice(999, 999)), "free")       # got as a gift
        self.assertEqual(self.group(kind="free", own=5.0), "paid")                          # its own price counts most

    def test_the_doubtful_ones_go_where_the_options_say(self) -> None:
        self.assertEqual((self.group(), self.group(store=StorePrice())), ("paid", "paid"))
        self.assertEqual(self.group(unknown="free"), "free")
        self.assertEqual(self.group(unknown="skip"), "skip")
        self.assertEqual(self.group(kind="family", store=StorePrice(999, 999)), "free")
        self.assertEqual(self.group(kind="family", family="paid"), "paid")

    def test_nonsense_in_the_file(self) -> None:
        self.assertEqual(pl.normalize_split({"fill": 1, "unknown": "x", "family": None, "goal": "?", "parallel": 99}),
                         {**pl.SPLIT_DEFAULTS, "parallel": 32})
        for mode in pl.MODES:
            self.assertEqual(pl.normalize_active(mode, []), mode)


class Selection(Base):
    def ids(self, s: Settings) -> list[int]:
        return [g.appid for g in sch.select_games(library(), set(), pl.view(s)).todo]

    def test_the_order_counts_inside_each_table(self) -> None:
        self.assertEqual(self.ids(settings(pl.FREE_FIRST)), [1, 2, 3, 11, 12, 13])
        self.assertEqual(self.ids(settings(pl.PAID_FIRST)), [11, 12, 13, 1, 2, 3])
        self.assertEqual(self.ids(settings(pl.FREE_FIRST, playtime_order=PT_ORDER_MOST_LEFT)), [3, 2, 1, 13, 12, 11])
        self.assertEqual(self.ids(settings("")), [1, 11, 2, 12, 3, 13])                     # mixed as always

    def test_only_one_kind(self) -> None:
        self.assertEqual(self.ids(settings(pl.FREE)), [1, 2, 3])
        pl.set_paid(PAID_GAMES)
        self.assertEqual(self.ids(settings(pl.PAID)), [11, 12, 13])

    def test_left_out_games_run_in_neither(self) -> None:
        pl.set_groups({**dict.fromkeys(FREE_GAMES, "free"), 11: "paid", 12: "skip"})
        self.assertEqual(self.ids(settings(pl.FREE_FIRST)), [1, 2, 3, 11, 13])              # 13 is new: as "unknown" says
        self.assertEqual(self.ids(settings(pl.FREE_FIRST, unknown="free")), [1, 2, 3, 13, 11])

    def test_before_the_prices_are_known(self) -> None:
        pl.set_groups(None)
        s = settings(pl.FREE_FIRST)
        self.assertTrue(pl.waits_for_prices(s))
        self.assertEqual((pl.split(s), pl.phase(s), pl.shown_pool(s)), ((), None, None))


class Running(Base):
    def end(self, run: sch.Scheduler, *appids: int) -> None:
        for job in run.jobs:
            if job.game.appid in appids:
                job.stopped, job.final_status = True, "done"
        run._reap()
        run._fill()

    def running(self, run: sch.Scheduler) -> list[int]:
        return [j.game.appid for j in run.jobs]

    def test_the_second_table_waits_for_the_first(self) -> None:
        run = self.sched(settings(pl.FREE_FIRST))
        run._fill()
        self.assertEqual(self.running(run), [1, 2])
        self.assertEqual(run.snapshot().later, frozenset(PAID_GAMES))
        self.end(run, 1, 2)
        self.assertEqual(self.running(run), [3])                # a place is empty, still no paid game
        self.end(run, 3)
        self.assertEqual(self.running(run), [11, 12])
        self.assertEqual(run.snapshot().later, frozenset())

    def test_empty_places_can_be_filled(self) -> None:
        run = self.sched(settings(pl.FREE_FIRST, fill=True))
        run._fill()
        self.end(run, 1, 2)
        self.assertEqual(self.running(run), [3, 11])

    def test_games_without_a_target_hold_up_nobody(self) -> None:
        run = self.sched(settings(pl.FREE_FIRST, skip_above_hours=0, max_parallel=5))
        run._fill()
        self.assertEqual(sorted(self.running(run)), [1, 2, 3, 12, 13])       # paid ones with the least playtime

    def test_changing_the_order_while_it_runs(self) -> None:
        s = settings(pl.FREE_FIRST)
        run = self.sched(s)
        run._fill()
        s.playlist_active = pl.PAID_FIRST
        run.retarget(library())
        run._reap()
        run._fill()
        self.assertEqual(self.running(run), [11, 12])
        self.assertEqual(run.pending[0].appid, 13)
        self.assertEqual({g.appid for g in run.pending}, {13, 1, 2, 3})      # nothing got lost

    def test_a_late_free_game_does_not_stop_the_paid_ones(self) -> None:
        run = self.sched(settings(pl.FREE_FIRST), [game(1, 9), game(11, 8), game(12, 4), game(13, 1)])
        run._fill()
        self.end(run, 1)
        self.assertEqual(self.running(run), [11, 12])
        run.enqueue_games([game(2, 5)])
        self.end(run, 11)
        self.assertEqual(self.running(run), [12, 2])            # it gets the next free place


class Remaining(Base):
    def test_two_tables_take_longer_than_one(self) -> None:
        self.assertEqual(sch.estimate_two_tables([], [HOUR, 3 * HOUR], [], [2 * HOUR, 2 * HOUR], 2), 5 * HOUR)
        self.assertEqual(sch.estimate_two_tables([HOUR], [], [2 * HOUR], [], 2), 2 * HOUR)
        load = playtime_load(library(), set(), pl.view(settings(pl.FREE_FIRST)))
        self.assertEqual((len(load.pending), len(load.later), load.games), (3, 3, 6))
        apart = simulate_total(None, None, load)
        together = simulate_total(None, None, playtime_load(library(), set(), pl.view(settings(""))))
        self.assertGreater(apart["end"]["playtime"], together["end"]["playtime"])


class View(Base):
    def test_rows_know_their_table(self) -> None:
        rows = build_view(library(), settings(pl.PAID_FIRST), set(), None).rows
        self.assertEqual([(r.appid, r.group) for r in rows],
                         [(11, "paid"), (12, "paid"), (13, "paid"), (1, "free"), (2, "free"), (3, "free")])
        self.assertEqual({r.group for r in build_view(library(), settings(""), set(), None).rows}, {""})

    def test_only_free_games_count(self) -> None:
        view = build_view(library(), settings(pl.FREE), set(), None)
        self.assertEqual({r.appid for r in view.rows if r.state == ROW_FILTERED}, set(PAID_GAMES))
        self.assertEqual(view.counted, 3)


if __name__ == "__main__":
    unittest.main()
