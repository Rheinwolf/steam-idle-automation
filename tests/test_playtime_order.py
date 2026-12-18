"""Playtime order (queue + overview) and the target-playtime stop guard."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.config import (PT_ORDER_LEAST_LEFT, PT_ORDER_MODES, PT_ORDER_MOST_LEFT,  # noqa: E402
                               PT_ORDER_NAME_ASC, PT_ORDER_NAME_DESC, PT_ORDER_RANDOM, Settings,
                               load_settings, normalize_playtime_order, save_settings)
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import ROW_WAITING, build_view  # noqa: E402
from steam_idle.scheduler import (JobView, Scheduler, Snapshot, at_target,  # noqa: E402
                                  playtime_sort_key, select_games)


def games():
    # target 26 h: time left = 1 h, 25 h, 6 h, 16 h
    return [Game(1, "Bravo", 25 * 60), Game(2, "alpha", 1 * 60), Game(3, "Delta", 20 * 60),
            Game(4, "charlie", 10 * 60)]


def settings(order=PT_ORDER_LEAST_LEFT, **kw):
    kw.setdefault("skip_above_hours", 26)
    kw.setdefault("hours_per_game", 0)
    kw.setdefault("excluded", [])
    return Settings(playtime_order=order, **kw)


def make_sched(todo, s):
    return Scheduler(list(todo), s, set(), log=lambda _m: None, on_change=lambda *_: None)


class PlaytimeOrderTests(unittest.TestCase):
    def test_default_is_least_time_left(self):
        self.assertEqual(Settings().playtime_order, PT_ORDER_LEAST_LEFT)
        self.assertEqual(normalize_playtime_order("nonsense"), PT_ORDER_LEAST_LEFT)
        self.assertEqual(len(PT_ORDER_MODES), 5)
        sel = select_games(games(), set(), settings())
        self.assertEqual([g.appid for g in sel.todo], [1, 3, 4, 2])

    def test_other_orders(self):
        self.assertEqual([g.appid for g in select_games(games(), set(), settings(PT_ORDER_MOST_LEFT)).todo],
                         [2, 4, 3, 1])
        self.assertEqual([g.appid for g in select_games(games(), set(), settings(PT_ORDER_NAME_ASC)).todo],
                         [2, 1, 4, 3])
        self.assertEqual([g.appid for g in select_games(games(), set(), settings(PT_ORDER_NAME_DESC)).todo],
                         [3, 4, 1, 2])

    def test_random_is_stable_per_seed(self):
        a = [g.appid for g in select_games(games(), set(), settings(PT_ORDER_RANDOM), random_seed=7).todo]
        b = [g.appid for g in select_games(games(), set(), settings(PT_ORDER_RANDOM), random_seed=7).todo]
        self.assertEqual(a, b)
        self.assertEqual(sorted(a), [1, 2, 3, 4])

    def test_endless_mode_least_played_first(self):
        s = settings(skip_above_hours=0, hours_per_game=0)
        self.assertEqual([g.appid for g in select_games(games(), set(), s).todo], [2, 4, 3, 1])

    def test_setting_roundtrip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(playtime_order=PT_ORDER_NAME_DESC), path)
            self.assertEqual(load_settings(path).playtime_order, PT_ORDER_NAME_DESC)
            path.write_text('{"playtime_order": "bogus"}', encoding="utf-8")
            self.assertEqual(load_settings(path).playtime_order, PT_ORDER_LEAST_LEFT)


class PlaytimeQueueTests(unittest.TestCase):
    def test_new_games_slot_into_order(self):
        s = settings()
        sched = make_sched(select_games(games()[:2], set(), s).todo, s)  # 1 (1 h left), 2 (25 h left)
        sched.enqueue_games([Game(9, "new", 23 * 60)])  # 3 h left -> between 1 and 2
        self.assertEqual([g.appid for g in sched.pending], [1, 9, 2])

    def test_refresh_uses_fresh_playtime_and_drops_finished(self):
        s = settings()
        sched = make_sched(select_games(games(), set(), s).todo, s)
        fresh = {1: Game(1, "Bravo", 27 * 60),   # reached the target elsewhere -> dropped
                 2: Game(2, "alpha", 24 * 60)}   # got 23 h elsewhere -> now 2 h left, moves up
        dropped = sched.refresh_playtime_queue(fresh)
        self.assertEqual(dropped, 1)
        self.assertEqual([g.appid for g in sched.pending], [2, 3, 4])
        self.assertEqual(sched.pending[0].playtime_minutes, 24 * 60)

    def test_refresh_changes_order_live(self):
        s = settings()
        sched = make_sched(select_games(games(), set(), s).todo, s)
        sched.refresh_playtime_queue(order=PT_ORDER_NAME_ASC)
        self.assertEqual([g.appid for g in sched.pending], [2, 1, 4, 3])

    def test_never_starts_a_game_at_target(self):
        s = settings()
        sched = make_sched([Game(5, "already done", 26 * 60)], s)
        sched._fill()  # would spawn a worker if the guard were missing
        self.assertEqual(sched.jobs, [])
        self.assertEqual(sched.pending, [])
        self.assertEqual(sched.finished, 1)

    def test_at_target(self):
        self.assertTrue(at_target(Game(1, "x", 26 * 60), settings()))
        self.assertFalse(at_target(Game(1, "x", 25 * 60), settings()))
        self.assertFalse(at_target(Game(1, "x", 999 * 60), settings(skip_above_hours=0)))


class PlaytimeViewOrderTests(unittest.TestCase):
    def test_one_list_running_waiting_open_by_hours(self):
        # Tobias (v2.9.1): one list, worked top to bottom; a running game does not jump
        # into a block on top but sits where its hours put it and climbs live.
        s = settings()
        g = games() + [Game(7, "running", 18 * 60)]       # 18 h played + 1 h idled = 19 h
        snap = Snapshot([JobView(7, "running", "running", 3600, 3600, 7200)],
                        [Game(4, "charlie", 600), Game(2, "alpha", 60)], [], 0, 3, 0)
        view = build_view(g, s, set(), snap, active=True)
        # hours: Bravo 25 (open), Delta 20 (open), running 19, charlie 10 (waiting), alpha 1 (waiting)
        self.assertEqual([r.appid for r in view.rows], [1, 3, 7, 4, 2])
        self.assertEqual([r.state for r in view.rows][3:], [ROW_WAITING, ROW_WAITING])
        # more idled time -> the running game moves up past Delta
        snap2 = Snapshot([JobView(7, "running", "running", 3 * 3600, 3600, 7200)],
                         [Game(4, "charlie", 600), Game(2, "alpha", 60)], [], 0, 3, 0)
        view2 = build_view(g, s, set(), snap2, active=True)
        self.assertEqual([r.appid for r in view2.rows][:3], [1, 7, 3])

    def test_old_done_list_does_not_hide_games_below_target(self):
        # A game in done.json (earlier run / other app) with Steam hours below the target
        # must still be started; with a target, only the real hours decide.
        s = settings()
        sel = select_games(games(), {1, 2}, s)
        self.assertEqual([g.appid for g in sel.todo], [1, 3, 4, 2])
        sched = Scheduler([], s, {1}, log=lambda _m: None, on_change=lambda *_: None)
        self.assertEqual([g.appid for g in sched.enqueue_games([Game(1, "Bravo", 25 * 60)])], [1])
        # without a target the done list still counts
        endless = settings(skip_above_hours=0, hours_per_game=1)
        self.assertNotIn(1, [g.appid for g in select_games(games(), {1}, endless).todo])

    def test_sort_key_name_desc(self):
        s = settings(PT_ORDER_NAME_DESC)
        keys = sorted([(playtime_sort_key(1, "a", 0, s), 1), (playtime_sort_key(2, "b", 0, s), 2)])
        self.assertEqual([k[1] for k in keys], [2, 1])


if __name__ == "__main__":
    unittest.main()
