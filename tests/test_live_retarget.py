"""Changing the target while Playtime runs (v3.5.1): queue rebuilt, running games restarted."""

import tempfile
import time
import unittest
from pathlib import Path

from steam_idle import price_target as pt
from steam_idle import scheduler
from steam_idle.config import Settings
from steam_idle.library import Game


def _game(appid, hours=0.0, kind="game"):
    return Game(appid=appid, name=f"G{appid}", playtime_minutes=int(hours * 60), kind=kind)


class _FakeJob:
    """Stands in for a worker process: running until asked to stop."""

    def __init__(self, game, seconds, ran_seconds):
        self.game = game
        self.seconds = seconds
        self.started = time.monotonic() - ran_seconds
        self.state = "running"
        self.final_status = None
        self.achievements = None
        self.achievements_total = None
        self.achievements_remaining = None
        self.unlocked_now = 0
        self.stopped = False

    def running(self):
        return not self.stopped

    def elapsed(self):
        return max(0.0, time.monotonic() - self.started)

    def request_stop(self):
        self.stopped = True
        self.final_status = "stopped"

    def finish(self):
        pass


class LiveRetargetTests(unittest.TestCase):
    def tearDown(self):
        pt.clear()

    def _sched(self, settings, pending):
        tmp = Path(tempfile.mkdtemp())
        return scheduler.Scheduler(pending, settings, set(), log=lambda m: None, on_change=lambda *a: None,
                                   done_file=tmp / "done.json", cleanup_delay=0)

    def test_hours_to_combo(self):
        s = Settings()
        s.include_free = True
        s.include_apps = True
        s.hours_per_game = 0
        s.skip_above_hours = 2.0
        paid, free, tool, paid2 = _game(1, 3.0), _game(2, 0.5, "free"), _game(3, 0, "app"), _game(4, 10)
        library = [paid, free, tool, paid2]
        # hours mode: the paid games are above 2 h and skipped, free + tool wait
        sched = self._sched(s, [free, tool])
        job = _FakeJob(free, scheduler.run_seconds(free, s), ran_seconds=600)
        sched.jobs = [job]
        sched.pending = [tool]
        # switch to combined: paid games by price, the rest still by 2 h
        s.target_mode = pt.TARGET_COMBO
        pt.set_targets({1: 98.0, 2: None, 3: None, 4: 50.0})
        restarted, waiting = sched.retarget(library)
        self.assertEqual(restarted, 0)  # the free game keeps its 2 h target
        self.assertEqual({g.appid for g in sched.pending}, {1, 3, 4})
        self.assertFalse(job.stopped)

    def test_running_game_restarts_with_new_time_and_finishes_at_target(self):
        s = Settings()
        s.hours_per_game = 0
        s.skip_above_hours = 100.0
        g = _game(1, 10.0)
        sched = self._sched(s, [g])
        job = _FakeJob(g, scheduler.run_seconds(g, s), ran_seconds=3 * 3600)
        sched.jobs = [job]
        sched.pending = []
        # lower target: 12 h – with 3 h credited the game is at 13 h, so it is finished
        s.skip_above_hours = 12.0
        restarted, waiting = sched.retarget([g])
        self.assertEqual(restarted, 1)
        self.assertTrue(job.stopped)
        sched._reap()
        self.assertEqual(sched.pending, [])
        self.assertIn(1, sched.done)
        self.assertEqual(sched.history[-1], ("G1", "finished", "target"))

    def test_running_game_requeued_with_credit(self):
        s = Settings()
        s.hours_per_game = 0
        s.skip_above_hours = 20.0
        g = _game(1, 10.0)
        sched = self._sched(s, [g])
        job = _FakeJob(g, scheduler.run_seconds(g, s), ran_seconds=3600)
        sched.jobs = [job]
        sched.pending = []
        s.skip_above_hours = 0  # -> endless
        restarted, _ = sched.retarget([g])
        self.assertEqual(restarted, 1)
        sched._reap()
        self.assertEqual([x.appid for x in sched.pending], [1])
        self.assertEqual(sched.pending[0].playtime_minutes, 11 * 60)
        self.assertEqual(scheduler.run_seconds(sched.pending[0], s), 0.0)  # endless now

    def test_fixed_test_run_is_not_touched(self):
        s = Settings()
        sched = scheduler.Scheduler([_game(480)], s, set(), log=lambda m: None, on_change=lambda *a: None,
                                    seconds=120, remember=False)
        self.assertEqual(sched.retarget([_game(1)]), (0, 1))


if __name__ == "__main__":
    unittest.main()
