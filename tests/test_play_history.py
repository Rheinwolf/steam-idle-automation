"""The permanent list of runs behind the year in review: recording, reading the log, counting nothing twice."""
import json
import os
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, idle_review as ir, play_history as ph
from steam_idle.freepackages import ClaimedHistory, FreeItem
from steam_idle.library import Game

ME, OTHER = "76561198000000001", "76561198000000002"


def at(month, day, hour=0, minute=0, year=2026):
    return time.mktime((year, month, day, hour, minute, 0, 0, 0, -1))


def stamp(ts):
    return time.strftime("%Y-%m-%d %H:%M:%S.123", time.localtime(ts))


class Process:
    code = None

    def poll(self):
        return self.code


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def doc(self, year=2026):
        return json.loads(ph.file_for(self.dir, year).read_text(encoding="utf-8"))


class RecorderTests(Folder):
    def setUp(self):
        super().setUp()
        self.now, self.who = at(12, 20, 12), ME
        self.mono = 1000.0
        patch = mock.patch.object(ph.time, "monotonic", lambda: self.mono)
        patch.start()
        self.addCleanup(patch.stop)
        self.rec = ph.Recorder(lambda: self.dir, lambda: self.who, lambda: self.now)

    def wait(self, seconds, step=60):
        for _ in range(int(seconds // step)):
            self.now += step
            self.mono += step
            self.rec.look()

    def job(self, appid=10, state="running", kind=ph.IDLE):
        job = SimpleNamespace(game=Game(appid, f"Game {appid}"), process=Process(), state=state, started=self.mono)
        self.rec.watch(job, kind)
        return job

    def test_a_locked_file_is_left_alone(self):
        """v3.6.2: what can be read is the old backup, and that must not replace the file."""
        self.job(10)
        self.wait(600)
        self.rec.flush()
        path = ph.files_in(self.dir)[0][1]
        before = path.read_text()
        self.job(20)
        self.wait(600)
        def locked(path, **_k):
            ph.safe_store._last_status[ph.safe_store._key(path)] = ph.safe_store.STATUS_LOCKED
            return {}
        with mock.patch.object(ph.safe_store, "read_json", locked):
            self.rec.flush()
        self.assertEqual(path.read_text(), before)
        self.rec.flush()
        self.assertEqual(set(ph.load(self.dir, ME).runs[ph.IDLE]), {10, 20})

    def test_a_run_is_kept_with_start_end_and_name(self):
        job = self.job()
        self.wait(600)
        job.process.code = 0
        self.rec.look()
        self.wait(600)
        self.rec.flush()
        start = int(at(12, 20, 12))
        self.assertEqual(self.doc()["accounts"][ME]["idle"], {f"{start}-10": start + 600})
        self.assertEqual(self.doc()["names"], {"10": "Game 10"})

    def test_only_what_steam_accepted_counts(self):
        job = self.job(state="starting")
        self.wait(300)
        job.state = "error"
        job.process.code = 3
        self.wait(60)
        self.rec.flush()
        self.assertFalse(ph.files_in(self.dir))

    def test_waiting_for_steam_is_not_playtime(self):
        job = self.job(state="starting")
        self.wait(300)
        job.state, job.started = "running", self.mono
        self.wait(120)
        self.rec.flush()
        self.assertEqual(ph.load(self.dir, ME).runs["idle"][10], [(at(12, 20, 12, 5), at(12, 20, 12, 7))])

    def test_sleep_of_the_computer_is_left_out(self):
        self.job()
        self.wait(600)
        self.now += 8 * 3600        # asleep: the clock went on, nothing else did
        self.rec.look()
        self.wait(600)
        self.rec.flush()
        spans = ph.load(self.dir, ME).runs["idle"][10]
        self.assertEqual(sum(e - s for s, e in spans), 1200)

    def test_saving_in_between_does_not_split_a_run(self):
        self.job()
        self.wait(600)
        self.rec.flush()
        self.wait(600)
        self.rec.flush()
        self.assertEqual(len(self.doc()["accounts"][ME]["idle"]), 1)

    def test_every_account_has_its_own_list(self):
        self.job(10)
        self.who = OTHER
        self.job(11)
        self.wait(120)
        self.rec.flush()
        self.assertEqual(list(ph.load(self.dir, ME).runs["idle"]), [10])
        self.assertEqual(list(ph.load(self.dir, OTHER).runs["idle"]), [11])

    def test_a_failed_save_loses_nothing(self):
        self.job()
        self.wait(120)
        with mock.patch.object(ph, "save", side_effect=OSError):
            self.rec.flush()
        self.rec.flush()
        self.assertEqual(len(ph.load(self.dir, ME).runs["idle"][10]), 1)

    def test_the_log_is_read_only_the_first_time(self):
        log = self.dir / "a.log"
        log.write_text(f"{stamp(self.now - 86400)} [DEBUG] [sched] reaped appid=7 name='Seven' mode=idle final=finished "
                       "rc=0 elapsed=3600.0s unlocked=0 remaining_ach=None\n", encoding="utf-8")
        self.rec._first_time([log])
        got = ph.load(self.dir, ME)
        self.assertEqual(got.since, int(self.now))
        self.assertEqual(got.log_from, int(self.now - 86400 - 3600))
        with mock.patch.object(ph, "read_log", side_effect=AssertionError):
            self.rec._first_time([log])


class HookTests(Folder):
    def test_without_start_nothing_is_recorded(self):
        ph.stop()
        ph.watch(object(), ph.IDLE)
        ph.note_free(5)
        ph.flush()

    def test_a_claimed_package_is_noted(self):
        ph.start(lambda: self.dir, lambda: ME)
        try:
            ClaimedHistory().record_success(FreeItem(appid=3, subid=77, name="Gift"))
        finally:
            ph.stop()
        self.assertEqual(list(self.doc(ph.year_of(time.time()))["accounts"][ME]["free"]), ["77"])

    def test_the_log_counts_only_with_one_account(self):
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.dir)
        self.addCleanup(cfg.set_data_dir, old)
        self.assertIn(cfg.LOG_FILE, ph._log_parts())
        os.makedirs(self.dir / "accounts")
        (self.dir / "accounts" / "index.json").write_text(json.dumps({"active": ME}), encoding="utf-8")
        self.assertEqual(ph._log_parts(), [])

    def test_the_lists_move_along_to_another_data_folder(self):
        ph.save(self.dir, 2026, {"names": {"1": "A"}})
        with tempfile.TemporaryDirectory() as new:
            self.assertIn("play_history_2026.json", cfg.migrate_data_files(Path(new), [self.dir]))


class LogTests(Folder):
    def read(self, *lines):
        path = self.dir / "steam_idle.log"
        path.write_text("\n".join(lines), encoding="utf-8")
        for year, doc in ph.read_log([path], ME, at(12, 31)).items():
            ph.save(self.dir, year, doc)
        return ph.load(self.dir, ME)

    def test_lines_of_both_programs(self):
        end = at(12, 15, 10)
        got = self.read(
            f"{stamp(end)} [DEBUG] [sched] reaped appid=5 name=\"Baker's\" mode=idle final=finished rc=0 elapsed=7200.0s x",
            f"{stamp(end)} [DEBUG] [sched] reaped appid=6 name='B' mode=achievements final=stopped rc=0 elapsed=60.0s x",
            f"{stamp(end)} [DEBUG] [worker] exited appid=8 owner=idle code=0 stopped=true adopted=false elapsed=300s",
            f"{stamp(end)} [DEBUG] [free] claim_free_license subid=9 -> status=claimed detail='added' ms=3",
            f"{stamp(end)} [DEBUG] [free] claim_free_license subid=10 -> status=error detail='x' ms=3")
        self.assertEqual(got.runs["idle"], {5: [(end - 7200, end)], 8: [(end - 300, end)]})
        self.assertEqual(got.runs["ach"], {6: [(end - 60, end)]})
        self.assertEqual((got.free, got.names[5], got.since), ([end], "Baker's", None))

    def test_unusable_lines_are_ignored(self):
        got = self.read(
            f"{stamp(at(12, 15))} [DEBUG] [sched] reaped appid=5 name='A' mode=idle final=error rc=3 elapsed=9.0s x",
            f"{stamp(at(12, 15))} [DEBUG] [sched] reaped appid=5 name='A' mode=idle final=finished rc=0 elapsed=0.4s x",
            "[09:26:50] [DEBUG/worker] exited appid=5 owner=idle code=0 elapsed=99s", "reaped appid=", "")
        self.assertEqual((got.runs, got.log_from), ({"idle": {}, "ach": {}}, None))

    def test_a_missing_file_is_no_problem(self):
        self.assertEqual(ph.read_log([self.dir / "none.log"], ME, at(12, 31)), {})


class FileTests(Folder):
    def test_two_programs_together(self):
        ph.save(self.dir, 2026, {"accounts": {ME: {"since": 500, "idle": {"100-1": 200}, "free": {"1": 50}, "log": [5, 9]}},
                                 "names": {"1": "A"}, "later": 1})
        ph.save(self.dir, 2026, {"accounts": {ME: {"since": 400, "idle": {"100-1": 150, "300-1": 400}, "free": {"1": 70},
                                                   "log": [7, 12]}}, "names": {"2": "B"}})
        doc = self.doc()
        self.assertEqual(doc["accounts"][ME], {"since": 400, "idle": {"100-1": 200, "300-1": 400}, "free": {"1": 50},
                                               "log": [5, 12]})
        self.assertEqual((doc["names"], doc["later"]), ({"1": "A", "2": "B"}, 1))

    def test_a_damaged_file_does_not_stop_anything(self):
        ph.file_for(self.dir, 2026).write_text('{"accounts": {"%s": {"idle": {"x": 1, "5-a": 9, "9-1": "z"}}}}' % ME)
        self.assertEqual(ph.load(self.dir, ME).runs["idle"], {})
        ph.file_for(self.dir, 2026).write_text("[1, 2")
        self.assertEqual(ph.load(self.dir, ME).runs["idle"], {})

    def test_overlapping_runs_count_once(self):
        self.assertEqual(ph.merge_spans([(5, 9), (1, 4), (3, 6), (20, 20), (12, 13)]), [(1, 9), (12, 13)])


class ReviewTests(unittest.TestCase):
    def build(self, runs, year=2026, now=None, times=None, opts=None, **kw):
        history = ph.History(**kw)
        for kind, games in runs.items():
            history.runs[kind] = games
        return ir.build(history, times or {}, year, now or at(12, 31), {**ir.DEFAULTS, **(opts or {})})

    def test_two_games_for_two_hours(self):
        one = (at(12, 1, 22), at(12, 2, 0))
        r = self.build({"idle": {1: [one], 2: [one]}}, names={1: "One"}, since=at(12, 1))
        self.assertEqual((r.machine, r.clock, r.factor, r.most, r.games), (4 * 3600, 2 * 3600, 2.0, 2, 2))
        self.assertEqual(r.top, [(1, "One", 7200), (2, "App 2", 7200)])
        self.assertEqual((r.hours[22], r.hours[23], r.hours[0]), (7200, 7200, 0))
        self.assertEqual({d.day: s for d, s in r.days.items()}, {1: 14400})
        self.assertFalse(r.from_log)

    def test_one_after_the_other_is_not_at_the_same_time(self):
        a, b, c = at(12, 1, 1), at(12, 1, 2), at(12, 1, 3)
        self.assertEqual(self.build({"idle": {1: [(a, b)], 2: [(b, c)]}}).most, 1)

    def test_new_years_eve_is_split(self):
        night = {"idle": {1: [(at(12, 31, 22), at(1, 1, 1, year=2027))]}}
        now = at(1, 5, year=2027)
        self.assertEqual(self.build(night, 2026, now).machine, 7200)
        self.assertEqual(self.build(night, 2027, now).machine, 3600)

    def test_since_says_where_the_records_begin(self):
        run = {"idle": {1: [(at(12, 14, 5), at(12, 14, 6))]}}
        r = self.build(run, since=at(12, 20), log_from=at(12, 14, 5))
        self.assertEqual((r.since, r.from_log), (at(12, 14, 5), True))
        self.assertIsNone(self.build({}).since)
        self.assertEqual(self.build({}, 2027, at(2, 1, year=2027), since=at(12, 20)).since, at(1, 1, year=2027))

    def test_achievement_runs_can_be_left_out(self):
        runs = {"idle": {1: [(at(5, 1, 1), at(5, 1, 2))]}, "ach": {2: [(at(5, 1, 1), at(5, 1, 2))]}}
        self.assertEqual(self.build(runs).games, 2)
        self.assertEqual(self.build(runs, opts={"review_ach_runs": False}).games, 1)

    def test_unlocks_of_this_year_only(self):
        times = {1: {"a": at(3, 5), "b": at(3, 5, 9), "c": at(3, 5, year=2025), "d": 0}, 2: {"a": at(4, 1)}, 3: {}}
        r = self.build({}, times=times)
        self.assertEqual((r.unlocked, r.unlocked_games, r.unlock_day[1], r.unlock_read), (3, 2, 2, 3))
        self.assertEqual(r.unlock_months[:4], [0, 0, 2, 1])
        self.assertEqual(ir.years(ph.History(), times, at(12, 31)), [2026, 2025])

    def test_season_and_limits(self):
        import datetime as dt
        self.assertEqual([ir.season(dt.date(*d)) for d in ((2026, 12, 26), (2026, 12, 27), (2027, 1, 15), (2027, 1, 16))],
                         [None, 2026, 2026, None])
        self.assertEqual(ir.options_from(SimpleNamespace(review_top=99))["review_top"], 12)
        self.assertEqual(ir.options_from(SimpleNamespace(review_top="x"))["review_top"], 8)


if __name__ == "__main__":
    unittest.main()
