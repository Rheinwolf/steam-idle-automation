"""The time of a run is counted once: after a library refresh (v3.2.3), after an update
that took running games over, after a stop and after a pause (v4.2.5)."""

import os
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import handoff  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import build_view, live_played_hours  # noqa: E402
from steam_idle.headless import PLAYTIME, Engine  # noqa: E402
from steam_idle.scheduler import MODE_IDLE, JobView, Scheduler, Snapshot, select_games  # noqa: E402

HOUR = 3600.0


def settings():
    s = Settings()
    s.skip_above_hours = 26.0
    s.hours_per_game = 0.0
    return s


class LiveHoursTests(unittest.TestCase):
    def test_refreshed_library_does_not_double_count(self):
        # Tobias' log (Among Us): started at 18.63 h, ran 7.2 h -> 25.85 h for real.
        # Steam's refreshed number already had ~5 h of this run; the window showed 30.8 h.
        run = 7.22 * 3600
        job = JobView(945360, "Among Us", "running", run, 0.25 * 3600, 7.47 * 3600, start_hours=18.63)
        g = Game(945360, "Among Us", int(round(23.6 * 60)))  # library after refresh
        view = build_view([g], settings(), set(), Snapshot([job], [], [], 0, 1, 0), active=True)
        self.assertAlmostEqual(view.rows[0].played_hours, 25.85, places=1)
        self.assertLess(view.rows[0].played_hours, 26.0)

    def test_steam_number_wins_when_higher(self):
        job = JobView(1, "x", "running", 3600, 0, 7200, start_hours=10.0)
        self.assertAlmostEqual(live_played_hours(12.5, job), 12.5)
        self.assertAlmostEqual(live_played_hours(9.0, job), 11.0)

    def test_unknown_start_keeps_old_behaviour(self):
        job = JobView(1, "x", "running", 3600, 0, 7200)
        self.assertAlmostEqual(live_played_hours(5.0, job), 6.0)


class FakeProcess:
    """A worker that ends as soon as the test says so."""
    pid, returncode = 4711, 0

    def __init__(self, alive=True):
        self.alive = alive

    def poll(self):
        return None if self.alive else 0


class FakeJob:
    """What Scheduler._reap needs of a job, without a process and without waiting for hours."""
    final_status, state = "stopped", "stopped"
    unlocked_now, achievements_total, achievements, achievements_remaining = 0, None, None, None

    def __init__(self, game, ran, seconds):
        self.game, self.ran, self.seconds, self.process = game, ran, seconds, FakeProcess(False)

    def running(self):
        return False

    def finish(self):
        pass

    def elapsed(self):
        return self.ran


class CountedOnceTests(unittest.TestCase):
    """Tobias' log of 22 December 2026, Bang Bang Fruit 3: started at 13.17 h with 12:56 h to go,
    updated after 7.56 h, stopped after 8.83 h. Real 22.0 h, the window showed 29.5 h."""

    START, SECONDS, AT_UPDATE, AT_STOP = 790, 46560.0, 27227.0, 31798.0

    def _scheduler(self, games):
        return Scheduler(games, settings(), set(), log=lambda m: None, on_change=lambda *a: None, remember=False)

    def _record(self, ran, playtime_minutes):
        stop = Path(tempfile.mkdtemp(prefix="steam_idle_")) / "stop_905350"
        return handoff.HandoffJob(
            mode=MODE_IDLE, appid=905350, name="Bang Bang Fruit 3", pid=os.getpid(),
            created=handoff.pid_created(os.getpid()), stop_file=str(stop), seconds=self.SECONDS,
            started_wall=time.time() - ran, playtime_minutes=playtime_minutes)

    def _adopt(self, ran, recorded):
        library = Game(905350, "Bang Bang Fruit 3", self.START + int(self.AT_UPDATE // 60))
        sched = self._scheduler([library])
        self.assertEqual(len(sched.adopt([self._record(ran, recorded)])), 1)
        self.addCleanup(lambda: setattr(sched.jobs[0].process, "returncode", 0))
        return library, sched

    def test_update_while_the_game_runs(self):
        library, sched = self._adopt(self.AT_STOP, self.START)
        view = build_view([library], settings(), set(), sched.snapshot(), active=True)
        self.assertAlmostEqual(view.rows[0].played_hours, 22.0, places=1)

    def test_second_update_keeps_the_real_start(self):
        _library, sched = self._adopt(self.AT_STOP, self.START)
        self.assertEqual(sched.jobs[0].handoff_record(MODE_IDLE).playtime_minutes, self.START)

    def test_wrong_start_written_by_an_older_version_is_repaired(self):
        library, sched = self._adopt(self.AT_STOP, self.START + int(self.AT_UPDATE // 60))
        view = build_view([library], settings(), set(), sched.snapshot(), active=True)
        self.assertAlmostEqual(view.rows[0].played_hours, 22.0, places=1)

    def _ended(self, requeue=False):
        game = Game(905350, "Bang Bang Fruit 3", self.START)
        sched = self._scheduler([])
        sched.jobs = [FakeJob(game, self.AT_STOP, self.SECONDS)]
        if requeue:
            sched._requeue.add(game.appid)
        sched._reap()
        # The library was read again shortly before the end and contains nearly the whole run.
        return sched, Game(905350, "Bang Bang Fruit 3", self.START + int(self.AT_STOP // 60) - 3)

    def test_stop_shows_the_real_hours(self):
        sched, library = self._ended()
        view = build_view([library], settings(), set(), sched.snapshot())
        self.assertAlmostEqual(view.rows[0].played_hours, 22.0, places=1)

    def _merged_by_window(self, sched, library, fresh):
        from test_realtime_handoff import _make_harness
        app = _make_harness([library])
        app.playtime_scheduler = sched
        return app._merge_live_library([fresh])[0]

    def _merged_by_engine(self, sched, library, fresh):
        engine = Engine.__new__(Engine)
        engine.games, engine.runners = [library], {PLAYTIME: sched}
        engine._session_hours, engine._session_unlocked, engine._session_totals = {}, {}, {}
        return engine._merge([fresh])[0]

    def test_game_is_started_again_after_a_stop(self):
        for merge in (self._merged_by_window, self._merged_by_engine):
            with self.subTest(merge=merge.__name__):
                sched, library = self._ended()
                merged = merge(sched, library, library)
                self.assertAlmostEqual(merged.playtime_hours, 22.0, places=1)
                self.assertEqual([g.appid for g in select_games([merged], set(), settings()).todo], [905350])

    def test_late_steam_number_does_not_lose_the_run(self):
        for merge in (self._merged_by_window, self._merged_by_engine):
            with self.subTest(merge=merge.__name__):
                sched, _library = self._ended()
                late = Game(905350, "Bang Bang Fruit 3", self.START)
                self.assertAlmostEqual(merge(sched, late, late).playtime_hours, 22.0, places=1)

    def test_paused_game_stays_in_the_queue_after_a_refresh(self):
        sched, library = self._ended(requeue=True)
        merged = self._merged_by_window(sched, library, library)
        self.assertEqual(sched.refresh_playtime_queue({merged.appid: merged}), 0)
        self.assertEqual([g.appid for g in sched.pending], [905350])
        self.assertAlmostEqual(sched.seconds_for(sched.pending[0]) / HOUR, 26.1 - 22.0, places=1)


if __name__ == "__main__":
    unittest.main()
