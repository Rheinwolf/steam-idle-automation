"""The time of a run is counted once: after a library refresh (v3.2.3), after an update
that took running games over, after a stop and after a pause (v4.2.5). Achievements too (v4.6.1)."""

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
from steam_idle.eta import estimate_achievements_eta  # noqa: E402
from steam_idle.library import apply_achievement_progress  # noqa: E402
from steam_idle.progress import ROW_OPEN, ROW_RUNNING, build_achievement_view, build_view, live_played_hours  # noqa: E402
from steam_idle.headless import ACHIEVEMENTS, PLAYTIME, Engine  # noqa: E402
from steam_idle.scheduler import (MODE_ACHIEVEMENTS, MODE_IDLE, Job, JobView, Scheduler, Snapshot,  # noqa: E402
                                  select_games)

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


class LineJob(Job):
    """A job that is fed with the lines of a worker instead of starting one."""

    def __init__(self, game, lines=(), ran=600.0, alive=True, seconds=3000.0):
        self.game, self.seconds, self.started = game, seconds, time.monotonic() - ran
        self.state, self.final_status = "achievements", None
        self.achievements = self.achievements_remaining = self.achievements_protected = None
        self.unlocked_now, self.start_unlocked = 0, game.achievements_unlocked
        self.achievements_total = game.achievements_total
        self.stop_file, self.process = Path("stop_x"), FakeProcess(alive)
        for line in lines:
            self._handle_line(line, lambda *_a: None)

    def finish(self):
        pass


class AchievementsCountedOnceTests(unittest.TestCase):
    """Tobias' log of 23 December 2026, Zup! X: all 2880 locked at the start, the library was read
    again after 465, 628 were done. The window showed 1093."""

    APP, TOTAL, REFRESHED, DONE = 508900, 2880, 465, 628
    LINES = ("[508900] DEBUG Achievements at start: 0/2880", "[508900] Achievement 628/2880: x")

    def _game(self, unlocked, minutes=0):
        return Game(self.APP, "Zup! X", minutes, achievements_unlocked=unlocked, achievements_total=self.TOTAL)

    def _sched(self, *jobs, mode=MODE_ACHIEVEMENTS):
        sched = Scheduler([], settings(), set(), log=lambda m: None, on_change=lambda *a: None,
                          remember=False, mode=mode)
        sched.jobs = list(jobs)
        return sched

    def _shown(self, game, snapshot, **more):
        return build_achievement_view([game], settings(), set(), snapshot, active=True, **more).rows[0]

    def test_refreshed_library_does_not_double_count(self):
        sched = self._sched(LineJob(self._game(0), self.LINES))
        row = self._shown(self._game(self.REFRESHED), sched.snapshot())
        self.assertEqual((row.state, row.unlocked, row.total_achievements), (ROW_RUNNING, self.DONE, self.TOTAL))

    def test_worker_knows_the_start_better_than_the_library(self):
        """The library was late: Steam already had 40 when the run began."""
        job = LineJob(self._game(0), ("[1] DEBUG Achievements at start: 40/2880", "[1] Achievement 5/2840: x"))
        self.assertEqual(self._shown(self._game(0), self._sched(job).snapshot()).unlocked, 45)

    def test_steam_number_wins_when_higher(self):
        sched = self._sched(LineJob(self._game(0), self.LINES))
        self.assertEqual(self._shown(self._game(700), sched.snapshot()).unlocked, 700)

    def _merged_by_window(self, sched, library, fresh):
        from test_realtime_handoff import _make_harness
        app = _make_harness([library])
        app.ach_scheduler = sched
        return app._merge_live_library([fresh])[0]

    def _merged_by_engine(self, sched, library, fresh):
        engine = Engine.__new__(Engine)
        engine.games, engine.runners = [library], {ACHIEVEMENTS: sched}
        engine._session_hours, engine._session_unlocked, engine._session_totals = {}, {}, {}
        return engine._merge([fresh])[0]

    def test_game_is_not_finished_after_a_stop(self):
        for merge in (self._merged_by_window, self._merged_by_engine):
            for late in (0, self.REFRESHED, self.DONE):
                with self.subTest(merge=merge.__name__, steam=late):
                    sched = self._sched(LineJob(self._game(0), self.LINES, alive=False))
                    sched._reap()
                    self.assertEqual(self._shown(self._game(self.REFRESHED), sched.snapshot()).unlocked, self.DONE)
                    merged = merge(sched, self._game(self.REFRESHED), self._game(late))
                    self.assertEqual(merged.achievements_unlocked, self.DONE)
                    self.assertEqual(self._shown(merged, None).state, ROW_OPEN)

    def test_two_runs_of_one_game_are_not_added_up(self):
        sched = self._sched(LineJob(self._game(0), self.LINES, alive=False))
        sched._reap()
        sched.jobs = [LineJob(self._game(self.DONE), ("[1] DEBUG Achievements at start: 628/2880",
                                                      "[1] Achievement 2/2252: x"), alive=False)]
        sched._reap()
        self.assertEqual(sched.snapshot().completed_unlocked, {self.APP: 630})

    def test_paused_game_goes_on_from_where_it_was(self):
        sched = self._sched(LineJob(self._game(0), self.LINES, alive=False))
        sched._requeue.add(self.APP)
        sched._reap()
        self.assertEqual([g.achievements_unlocked for g in sched.pending], [self.DONE])

    def test_update_while_the_game_runs(self):
        for recorded in (0, 1093):          # 1093: written by a version that counted twice
            with self.subTest(recorded=recorded):
                stop = Path(tempfile.mkdtemp(prefix="steam_idle_")) / f"stop_{self.APP}"
                record = handoff.HandoffJob(
                    mode=MODE_ACHIEVEMENTS, appid=self.APP, name="Zup! X", pid=os.getpid(),
                    created=handoff.pid_created(os.getpid()), stop_file=str(stop), seconds=3000.0,
                    started_wall=time.time() - 600, unlocked_now=self.DONE, achievements_total=self.TOTAL,
                    achievements_unlocked=recorded)
                sched = self._sched()
                sched.pending = [self._game(self.REFRESHED if recorded == 0 else 0)]
                self.assertEqual(len(sched.adopt([record])), 1)
                self.addCleanup(setattr, sched.jobs[0].process, "returncode", 0)
                self.assertEqual(self._shown(self._game(self.REFRESHED), sched.snapshot()).unlocked, self.DONE)
                self.assertEqual(sched.jobs[0].handoff_record(MODE_ACHIEVEMENTS).achievements_unlocked, 0)

    def test_late_count_does_not_jump_back(self):
        game = self._game(self.DONE)
        late = {self.APP: (self.REFRESHED, self.TOTAL)}
        self.assertEqual(apply_achievement_progress([game], late, keep=True)[0].achievements_unlocked, self.DONE)
        self.assertEqual(apply_achievement_progress([game], late)[0].achievements_unlocked, self.REFRESHED)

    def test_locked_again_by_hand_shows_the_lower_number(self):
        from test_realtime_handoff import _make_harness
        app = _make_harness([self._game(self.DONE)], view_mode="achievements")
        app.session_unlocked = {self.APP: self.DONE}
        app.ach_scheduler = self._sched()
        app.ach_scheduler.completed_unlocked[self.APP] = self.DONE
        app._achievements_read(self.APP, 3, self.TOTAL)
        self.assertEqual((app.games[0].achievements_unlocked, app.session_unlocked), (3, {}))
        self.assertEqual(app.ach_snapshot.completed_unlocked, {})

    def test_time_left_does_not_shrink_with_a_refresh(self):
        s = settings()
        s.achievements_delay_seconds = 1.0
        snap = self._sched(LineJob(self._game(0), self.LINES)).snapshot()
        before, after = (estimate_achievements_eta([self._game(n)], set(), s, snap, True).work_seconds
                         for n in (0, self.REFRESHED))
        self.assertAlmostEqual(before, after, delta=1)

    def test_each_view_knows_the_other_run(self):
        """Steam counts the time of a game in the achievements run, and playtime can unlock on the way."""
        ach = self._sched(LineJob(self._game(0, 60), self.LINES, ran=1800.0)).snapshot()
        view = build_view([self._game(0, 60)], settings(), set(), None, other=ach)
        self.assertAlmostEqual(view.rows[0].played_hours, 1.5, places=2)
        idle = self._sched(LineJob(self._game(0), self.LINES), mode=MODE_IDLE).snapshot()
        self.assertEqual(self._shown(self._game(self.REFRESHED), None, other=idle).unlocked, self.DONE)


if __name__ == "__main__":
    unittest.main()
