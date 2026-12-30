"""The play diary (v3.4.1): the rules, the desk and what a phone gets. Every game and every hour is made up."""
import datetime as dt
import json
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, diary_desk as dd, folder_merge, folder_move, play_diary as pd, play_history, remote_diary
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

SID = str(STEAMID64_BASE + 7)
MIN, HOUR, DAY = 60, 3600, pd.DAY


def at(day, hour=0, minute=0, month=6):
    """A moment of June 2026, in the time of this computer."""
    return int(dt.datetime(2026, month, day, hour, minute).timestamp())


NOW = at(17, 20)                    # a Wednesday


def options(**kw):
    return pd.options_from({"diary_min": 0, **kw})


class RuleTest(unittest.TestCase):
    def test_options_are_checked(self):
        bad = pd.options_from({"diary_on": "yes", "diary_min": "x", "diary_gap": 9999, "diary_hour": float("inf"), "diary_report": [], "diary_never": [5, "6", True, -1, 5]})
        self.assertEqual((bad["diary_on"], bad["diary_min"], bad["diary_gap"], bad["diary_hour"], bad["diary_report"], bad["diary_never"]), (True, 3, 240, 9, "none", [5]))
        usual = {k: v for k, v in vars(cfg.Settings()).items() if k.startswith("diary_")}
        self.assertEqual(usual, pd.options_from(cfg.Settings()))
        self.assertEqual(usual, pd.options_from({}))        # both files name the same usual values

    def test_a_short_break_stays_one_session(self):
        a = at(17, 10)
        runs = [(1, a, a + 30 * MIN), (1, a + 38 * MIN, a + 60 * MIN), (1, a + 90 * MIN, a + 100 * MIN), (2, a, a + 2 * MIN)]
        got = pd.sessions(runs, pd.options_from({}))
        self.assertEqual([(s.start - a, s.seconds) for s in got], [(90 * MIN, 10 * MIN), (0, 52 * MIN)])       # the break itself is not played, two minutes are nothing
        self.assertEqual(got[1].keys, (f"{a}-1", f"{a + 38 * MIN}-1"))
        self.assertEqual(len(pd.sessions(runs, options(diary_gap=0))), 4)
        self.assertEqual([s.appid for s in pd.sessions(runs, options(diary_never=[1]))], [2])
        self.assertEqual([s.appid for s in pd.sessions(runs, options(), {1})], [2])
        self.assertEqual(pd.sessions([(1, a, a + 25 * HOUR)], options()), [])                 # nobody closed the game
        self.assertEqual(len(pd.sessions([(1, a, a + 25 * HOUR)], options(diary_max=0))), 1)

    def test_a_night_belongs_to_the_evening_before(self):
        span = [(at(16, 23), at(17, 4))]
        self.assertEqual(pd.by_day(span, 0), {dt.date(2026, 6, 16): HOUR, dt.date(2026, 6, 17): 4 * HOUR})
        self.assertEqual(pd.by_day(span, 5), {dt.date(2026, 6, 16): 5 * HOUR})

    def test_every_second_is_on_one_day(self):
        for month in range(1, 13):                          # also where the clocks change
            start = at(1, month=month)
            for hour in (0, 2, 3, 5):
                self.assertAlmostEqual(sum(pd.by_day([(start, start + 40 * DAY)], hour).values()), 40 * DAY)

    def test_the_sums(self):
        runs = [(1, at(17, 10), at(17, 12)), (2, at(17, 11), at(17, 13)), (1, at(11, 23), at(12, 1)), (1, at(10, 23), at(11, 1)), (3, at(5, 10), at(5, 11))]
        found = pd.sessions(runs, options())
        s = pd.summary(found, "week", options(), NOW, at(1))
        self.assertEqual((s.seconds, s.sessions, s.longest), (6 * HOUR, 4, 2 * HOUR))        # two games at once are one hour of life
        self.assertEqual([(g.appid, g.seconds, g.sessions) for g in s.games], [(1, 5 * HOUR, 3), (2, 2 * HOUR, 1)])
        self.assertEqual([(d.day.day, d.seconds, d.games) for d in s.days], [(17, 3 * HOUR, (1, 2)), (12, HOUR, (1,)), (11, 2 * HOUR, (1,))])
        self.assertEqual(s.before, 2 * HOUR)                # one hour before midnight, one hour of game 3
        self.assertIsNone(pd.summary(found, "week", options(), NOW, at(9)).before)            # the diary is younger than that
        self.assertEqual(pd.summary(found, "today", options(), NOW, at(1)).seconds, 3 * HOUR)
        self.assertEqual(pd.summary(found, "all", options(), NOW).seconds, 8 * HOUR)
        self.assertEqual(pd.summary([], "year", options(), NOW), pd.Summary(begin=pd.day_start(dt.date(2025, 6, 18), 0)))

    def test_the_chart_has_every_day(self):
        found = pd.sessions([(1, at(17, 10), at(17, 12)), (1, at(3, 10, month=1), at(3, 11, month=1))], options())
        days, group = pd.bars(pd.summary(found, "week", options(), NOW), "week", options(), NOW)
        self.assertEqual(([n for _d, n in days], group), ([0, 0, 0, 0, 0, 0, 120], "day"))
        for period, group in (("month", "day"), ("year", "week"), ("all", "week")):
            got = pd.bars(pd.summary(found, period, options(), NOW), period, options(), NOW)
            self.assertEqual((got[1], sum(n for _d, n in got[0])), (group, 120 if period == "month" else 180), period)
        self.assertEqual(pd.bars(pd.Summary(), "all", options(), NOW), ([], "day"))
        old = pd.sessions([(1, NOW - 4000 * DAY, NOW - 4000 * DAY + HOUR)], options())
        self.assertEqual(pd.bars(pd.summary(old, "all", options(), NOW), "all", options(), NOW)[1], "year")

    def test_the_last_whole_week_and_month(self):
        self.assertEqual(pd.report_span("week", options(), NOW), (dt.date(2026, 6, 8), dt.date(2026, 6, 15)))
        self.assertEqual(pd.report_span("month", options(), NOW), (dt.date(2026, 5, 1), dt.date(2026, 6, 1)))
        self.assertEqual(pd.report_span("week", options(diary_day=5), at(15, 4))[1], dt.date(2026, 6, 8))       # still Sunday night

    def test_how_long_without_a_break(self):
        runs = [(1, NOW - 60 * MIN, NOW - 30 * MIN), (2, NOW - 25 * MIN, NOW)]
        self.assertEqual(pd.stretch(runs, options(), NOW), (NOW - 60 * MIN, 55 * MIN))
        self.assertEqual(pd.stretch(runs, options(diary_gap=1), NOW), (NOW - 25 * MIN, 25 * MIN))
        self.assertEqual(pd.stretch(runs, options(), NOW + 5 * MIN), (0, 0))
        self.assertEqual(pd.stretch(runs, options(diary_never=[1, 2]), NOW), (0, 0))

    def test_two_copies_of_the_file(self):
        def doc(since, runs, **told):
            return {"accounts": {SID: {"since": since, "runs": runs, "told": told}}, "names": {}}
        a, b = doc(50, {"1-5": 10, "2-5": 0, "3-5": 7}, week="2026-06-08"), doc(40, {"1-5": 12, "2-5": 9, "4-5": 8}, week="2026-06-15")
        for got in (pd.combine(a, b), pd.combine(b, a)):
            mine = got["accounts"][SID]
            self.assertEqual((mine["since"], mine["runs"], mine["told"]), (40, {"1-5": 12, "2-5": 0, "3-5": 7, "4-5": 8}, {"week": "2026-06-15"}))
        self.assertEqual(pd.combine(doc(0, {}), doc(9, {}))["accounts"][SID]["since"], 9)
        self.assertIs(folder_merge.JSON_RULES[pd.FILE_NAME], pd.combine)

    def test_a_broken_file_is_no_trouble(self):
        for bad in ([], {"accounts": []}, {"accounts": {SID: 5}}, {"accounts": {SID: {"runs": {"x-1": 5, "1-x": 5, "1-2": "5", "2-2": True, "3-2": -4, "٣-2": 9}, "since": "a", "told": 3}}, "names": {"a": "b", "5": 6}}):
            got = pd.clean(bad)
            self.assertTrue(all(m == {"since": 0, "runs": {}, "told": {}} for m in got["accounts"].values()), got)
            self.assertEqual(got["names"], {})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / pd.FILE_NAME
            path.write_text("{oh no", encoding="utf-8")
            self.assertEqual(pd.load(path), {"accounts": {}, "names": {}})

    def test_old_sessions_are_forgotten_only_when_wanted(self):
        old, new = NOW - 100 * DAY, NOW - 2 * DAY
        doc = {"accounts": {SID: {"since": 1, "runs": {f"{old}-1": old + 9, f"{old}-2": 0, f"{new}-1": new + 9, f"{new}-2": 0}, "told": {}}}, "names": {}}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / pd.FILE_NAME
            self.assertEqual(len(pd.save(path, doc, 0, NOW)["accounts"][SID]["runs"]), 4)
            self.assertEqual(sorted(pd.save(path, pd.clean({}), 50, NOW)["accounts"][SID]["runs"]), [f"{new}-1", f"{new}-2"])

    def test_the_real_hours(self):
        games = [Game(1, "Idled", 600), Game(2, "Played", 300), Game(3, "Never", 0), Game(4, "Both", 100)]
        runs = {"idle": {1: [(0, 500 * MIN), (400 * MIN, 590 * MIN)], 4: [(0, 900 * MIN)], 3: [(0, 60)]}, "ach": {1: [(0, 10 * MIN)]}}
        self.assertEqual([(g.name, g.idled, g.own) for g in pd.owned(games, play_history.History(runs))], [("Played", 0, 300), ("Idled", 590, 10), ("Both", 100, 0)])


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.file = cfg.DATA_DIR / pd.FILE_NAME
        self.s = cfg.Settings(language="en", steam_id=SID, diary_min=0)
        self.jobs, self.said, self.lines, self.changes = [], [], [], []
        self.is_blocked, self.wall, self.clock, self.plays = False, float(NOW), 1000.0, set()
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None, games=[Game(10, "Alpha", 600), Game(20, "Beta", 60)])
        self.desk = self.make()
        for where, name, value in ((dd, "can_watch", lambda: self.watch), (remote_diary, "can_watch", lambda: self.watch)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.watch = True

    def make(self):
        return dd.DiaryDesk(self.engine, lambda: self.plays, log=self.lines.append, post=self.jobs.append, changed=lambda: self.changes.append(1),
                            desktop=lambda *a: self.said.append(("pc", *a)), phone=lambda *a: self.said.append(("phone", *a)),
                            out=lambda *a: self.said.append(("out", *a)), blocked=lambda: self.is_blocked, clock=lambda: self.wall)

    def go(self, minutes, *plays, step=10):
        """So many minutes pass with these games."""
        self.plays, self.desk._next = set(plays), 0.0
        for _ in range(round(minutes * 60 / step)):
            self.desk.tick(self.clock)
            self.clock, self.wall = self.clock + step, self.wall + step
        self.desk.tick(self.clock)

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def shown(self):
        """The window hears of a running game once a minute."""
        self.desk._publish()

    def sums(self, period="today", place="tools"):
        return self.desk.summary(period, place)

    def test_a_locked_file_is_left_alone(self):
        """v3.6.2: what can be read is the old backup, and that must not replace what another PC has written."""
        self.go(20, 10)
        self.go(5)
        path = cfg.DATA_DIR / pd.FILE_NAME
        before = path.read_text()
        def locked(path, **_k):
            pd.safe_store._last_status[pd.safe_store._key(path)] = pd.safe_store.STATUS_LOCKED
            return {}
        with mock.patch.object(pd.safe_store, "read_json", locked):
            self.go(20, 20)
            self.go(20)
        self.assertEqual(path.read_text(), before)
        self.go(20)
        self.assertEqual({k.split("-")[1] for a in pd.load(path)["accounts"].values() for k in a["runs"]}, {"10", "20"})

    def test_it_notes_what_is_played(self):
        self.go(5)
        self.assertEqual((self.sums().seconds, self.desk.view.since), (0, NOW))
        self.go(30, 10)
        self.assertEqual(self.desk.playing("tools"), [(10, NOW + 5 * MIN)])
        self.go(1)
        self.go(20, 10, 20)
        self.go(1)
        self.assertEqual([(self.desk.name(g.appid), g.seconds // 60) for g in self.sums().games], [("Alpha", 50), ("Beta", 20)])
        self.assertEqual((self.sums().seconds // 60, self.sums().sessions, self.desk.view.playing), (50, 2, ()))
        self.desk.close()
        self.engine.games = []                              # it was sold, and is still known
        again = self.make()
        again.wake()
        self.assertEqual((again.summary("today", "tools").seconds, again.name(20)), (self.sums().seconds, "Beta"))

    def test_a_crash_costs_five_minutes(self):
        self.go(31, 10)
        there = pd.load(self.file)["accounts"][SID]["runs"]
        self.assertGreaterEqual(max(there.values()) - NOW, 25 * MIN)

    def test_a_sleeping_computer_plays_nothing(self):
        self.go(10, 10)
        self.clock, self.wall = self.clock + 5, self.wall + 8 * HOUR
        self.go(10, 10)
        self.assertEqual((self.sums("all").seconds, self.sums("all").sessions), (20 * MIN, 2))
        self.wall -= 2 * HOUR                               # somebody turned the clock back
        self.go(10, 10)
        self.assertEqual(self.sums("all").seconds, 20 * MIN)   # that time was counted already
        self.assertTrue(all(b > a for _i, a, b in self.desk.view.runs))

    def test_off_is_off(self):
        self.s.diary_on = False
        self.go(10, 10)
        self.assertEqual((self.desk.view.runs, self.desk.view.since), ((), 0))
        self.assertFalse(self.file.exists())
        self.s.diary_on = True
        self.go(10, 10)
        self.s.diary_on = False
        self.go(1, 10)
        self.assertEqual((len(self.desk.view.runs), self.desk.view.playing), (1, ()))
        self.assertTrue(self.file.exists())

    def test_games_that_shall_not_be_noted(self):
        self.s.diary_never = [20]
        self.go(10, 10, 20)
        self.assertEqual([r[0] for r in self.desk.view.runs], [10])
        self.assertNotIn("-20", self.file.read_text(encoding="utf-8"))

    def test_an_option_counts_for_the_past(self):
        self.desk.options_changed()
        self.go(10, 10)
        self.s.diary_min = 30
        self.changes.clear()
        self.desk.options_changed()
        self.assertEqual((len(self.changes), self.sums().seconds), (1, 0))
        self.s.diary_min = 5
        self.assertEqual(self.sums().seconds, 10 * MIN)

    def test_deleting(self):
        self.go(10, 10)
        self.go(20)
        self.go(10, 20)
        old, new = [s for s in reversed(self.desk.sessions("tools"))]
        self.desk.forget(old.keys)
        self.assertEqual([s.appid for s in self.desk.sessions("tools")], [20])
        self.desk.forget(new.keys)                          # it still runs
        self.assertEqual(self.desk.sessions("tools"), [])
        self.go(5, 20)
        self.shown()
        self.assertEqual([s.seconds for s in self.desk.sessions("tools")], [5 * MIN])
        self.desk.forget(["1-1", "nonsense"])
        self.desk.close()
        self.assertEqual(pd.load(self.file)["accounts"][SID]["runs"][old.keys[0]], 0)

    def test_every_account_has_its_own(self):
        self.go(10, 10)
        self.s.steam_id = str(STEAMID64_BASE + 8)
        self.desk.other_account()
        self.assertEqual(self.desk.view, dd.View())
        self.go(3, 20)
        self.assertEqual([r[0] for r in self.desk.view.runs], [20])
        self.desk.other_account()
        self.assertEqual(set(pd.load(self.file)["accounts"]), {SID, self.s.steam_id})

    def test_it_waits_while_a_folder_moves_or_the_account_changes(self):
        self.is_blocked = True
        self.go(5, 10)
        self.assertFalse(self.desk.start())
        self.is_blocked = False
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.go(5, 10)
        self.desk.close()
        self.assertFalse(self.desk.action("diary_look")["ok"])
        self.assertFalse(self.file.exists())

    def test_a_disk_that_is_full(self):
        with mock.patch.object(pd.safe_store, "atomic_write_json", side_effect=OSError("full")):
            self.go(10, 10)
        self.assertFalse(self.file.exists())
        self.go(6, 10)
        self.assertGreater(len(pd.load(self.file)["accounts"][SID]["runs"]), 0)

    def test_a_break_is_asked_for(self):
        self.s.diary_break, self.s.diary_break_again = 20, 15
        self.go(19, 10)
        self.assertEqual(self.said, [])
        self.go(2, 10)
        self.assertEqual([x[0] for x in self.said], ["pc", "phone", "out"])
        self.assertIn("for 20 min", self.said[0][2])
        self.go(13, 10)
        self.assertEqual(len(self.said), 3)
        self.go(2, 10)
        self.assertEqual(len(self.said), 6)
        self.go(12)                                         # a real break
        self.go(19, 10)
        self.assertEqual(len(self.said), 6)
        self.s.diary_break_again = 0
        self.go(60, 10)
        self.assertEqual(len(self.said), 9)

    def test_the_daily_limit_is_said_once(self):
        self.s.diary_limit, self.s.diary_phone = 15, False
        self.go(16, 10)
        self.assertEqual([x[0] for x in self.said], ["pc", "out"])
        self.assertIn("Played today: 15 min", self.said[0][2])
        self.desk = self.make()
        self.go(16, 10)
        self.assertEqual(len(self.said), 2)

    def test_the_report(self):
        def noted(*runs):
            pd.save(self.file, {"accounts": {SID: {"since": 1, "runs": {f"{a}-{i}": b for i, a, b in runs}, "told": {}}}, "names": {"10": "Alpha", "20": "Beta"}}, 0, NOW)
        noted((10, at(9, 10), at(9, 12)), (20, at(14, 23), at(15, 1)), (10, at(16, 10), at(16, 11)))
        self.s.diary_report, self.s.hidden_games, self.s.diary_hour = "week", [20], 21
        with mock.patch.object(dd.hidden_games, "gone", lambda _s, place: {20} if place == "phone" else set()):
            self.go(1)
            self.assertEqual(self.said, [])                 # not before nine
            self.s.diary_hour = 9
            self.go(1)
            self.go(1)
        self.assertEqual([x[0] for x in self.said], ["pc", "phone", "out"])
        self.assertIn("Alpha (2 h", self.said[0][2])
        self.assertIn("Beta (1 h", self.said[0][2])
        self.assertIn("days with playing: 2", self.said[0][2])
        for x in self.said[1:]:
            self.assertNotIn("Beta", x[2])
            self.assertIn("days with playing: 1", x[2])
            self.assertEqual(x[3], "The summary of your play diary is there.")

    def test_a_week_without_playing_says_nothing(self):
        self.s.diary_report = "month"
        self.go(2)
        self.assertEqual(self.said, [])
        self.assertEqual(pd.load(self.file)["accounts"][SID]["told"], {"month": "2026-06-01"})

    def test_the_hours_of_the_library(self):
        history = SimpleNamespace(runs={"idle": {10: [(NOW - 9 * HOUR, NOW - HOUR)]}, "ach": {}}, since=NOW - 10 * DAY, log_from=0)
        with mock.patch.object(play_history, "load", lambda *_a: history):
            self.assertTrue(self.desk.action("diary_look")["ok"])
            self.assertFalse(self.desk.action("diary_look")["ok"])
            self.run_jobs()
        text = dd.library_text(Translator("de"), self.desk.library("tools"), self.desk.view.idle_since)
        self.assertIn("Steam sagt 11,0 h, davon sind 8,0 h geidlet, übrig bleiben 3,0 h", text)
        self.assertIn(time.strftime("%Y-%m-%d", time.localtime(NOW - 10 * DAY)), text)
        with mock.patch.object(play_history, "load", side_effect=OSError("gone")):
            self.desk.start()
            self.run_jobs()
        self.assertTrue(self.desk.view.failed and self.desk.view.loaded and not self.desk.view.running)
        self.assertFalse(self.desk.action("diary_delete")["ok"])

    def test_an_empty_library_is_not_asked_for_again_and_again(self):
        self.engine.games = []
        self.assertFalse(self.desk.start())
        self.assertTrue(self.desk.view.failed and not self.desk.view.loaded and not self.desk.view.running)

    def test_a_failure_is_not_repeated_at_every_question(self):
        reads = []
        with mock.patch.object(play_history, "load", side_effect=lambda *_a: reads.append(1) or 1 / 0):
            for _ in range(5):
                remote_diary.answer(self.desk, {})
                self.run_jobs()
            self.assertEqual((len(reads), self.desk.view.failed), (1, True))
            self.assertTrue(self.desk.action("diary_look")["ok"])       # by hand it tries again at once
            self.run_jobs()
            self.wall += dd.RETRY
            self.desk.wake()
            self.run_jobs()
        self.assertEqual(len(reads), 3)

    def test_the_library_comes_later(self):
        games, self.engine.games = self.engine.games, []
        self.desk.wake()
        self.assertIn("not there yet", self.desk.action("diary_look")["error"])
        self.go(1)
        self.assertFalse(self.desk.view.loaded)
        self.engine.games = games
        self.go(1)
        self.run_jobs()
        self.assertEqual((self.desk.view.loaded, self.desk.view.failed, len(self.desk.view.library)), (True, False, 2))

    def test_the_account_becomes_known_later(self):
        with mock.patch.object(play_history, "account_of", lambda _s: ""):
            self.go(10, 10)
        self.assertEqual(set(pd.load(self.file)["accounts"]) - {"unknown"}, set())
        self.go(10, 10)
        self.go(1)
        self.desk.close()
        self.assertEqual([(r[0], (r[2] - r[1]) // 60) for r in self.make_and_read()], [(10, 20)])
        there = pd.load(self.file)["accounts"]
        self.assertEqual((set(there["unknown"]["runs"].values()), there[SID]["since"]), ({0}, NOW))

    def make_and_read(self):
        again = self.make()
        again.wake()
        return again.view.runs

    def test_another_steam_account_gets_its_own_diary(self):
        self.go(10, 10)
        other = str(STEAMID64_BASE + 8)
        self.s.steam_id = other                             # nobody called other_account()
        self.go(5, 20)
        self.desk.close()
        there = pd.load(self.file)["accounts"]
        self.assertEqual(set(there), {SID, other})
        self.assertGreater(sum(end - int(k.split("-")[0]) for k, end in there[other]["runs"].items()), 3 * MIN)
        with mock.patch.object(play_history, "account_of", lambda _s: ""):      # Steam is away for a moment
            self.go(3, 20)
        self.assertEqual(self.desk._account, other)

    def test_what_is_too_old_leaves_the_page_too(self):
        old = NOW - 100 * DAY
        pd.save(self.file, {"accounts": {SID: {"since": 1, "runs": {f"{old}-10": old + HOUR}, "told": {}}}, "names": {}}, 0, NOW)
        self.desk.options_changed()
        self.go(1)
        self.assertEqual(len(self.desk.view.runs), 1)
        self.s.diary_keep = 50
        self.desk.options_changed()
        self.go(6)
        self.assertEqual(self.desk.view.runs, ())

    def test_when_a_game_was_played_last(self):
        self.go(10, 10, 20)
        self.go(1)
        self.s.diary_never, self.s.hidden_games = [20], [10]    # it only counts, nobody sees it
        self.assertEqual(self.desk.last_played(), {10: NOW + 10 * MIN, 20: NOW + 10 * MIN})

    def test_a_mac_notes_nothing_and_says_so(self):
        self.watch = False
        self.go(5, 10)
        self.assertEqual((self.desk.view.runs, self.desk.view.since), ((), 0))
        self.assertIn("does not say which game is running", dd.status_text(Translator("en"), self.desk))
        self.assertFalse(remote_diary.answer(self.desk, {})["watch"])

    def test_what_a_phone_gets(self):
        self.go(30, 10)
        self.go(5)
        self.go(10, 20)
        self.shown()
        got = remote_diary.answer(self.desk, {})
        self.assertEqual(([x["name"] for x in got["items"]], got["period"], got["show"]), (["Alpha", "Beta"], "week", "games"))
        self.assertEqual((got["sum"], got["counts"]["library"], got["items"][0]["own"]),
                         ({"seconds": 40 * MIN, "sessions": 2, "days": 1, "longest": 30 * MIN, "before": -1}, 0, -1))
        self.assertEqual([x["name"] for x in got["playing"]], ["Beta"])
        self.run_jobs()
        library = remote_diary.answer(self.desk, {"show": "library"})
        self.assertEqual([(x["name"], x["own"]) for x in library["items"]], [("Alpha", 600), ("Beta", 60)])
        days = remote_diary.answer(self.desk, {"show": "days", "period": "all"})["items"]
        self.assertEqual(days, [{"day": "2026-06-17", "name": "Alpha, Beta", "seconds": 40 * MIN}])
        self.assertEqual([x["name"] for x in remote_diary.answer(self.desk, {"show": "sessions", "q": "alp"})["items"]], ["Alpha"])
        self.assertEqual(remote_diary.answer(self.desk, {"show": "x", "period": "y"})["show"], "games")
        with mock.patch.object(dd.hidden_games, "gone", lambda _s, place: {20} if place == "phone" else set()):
            for show in remote_diary.SHOWN:
                hidden = json.dumps(remote_diary.answer(self.desk, {"show": show}))
                self.assertNotIn("Beta", hidden)
        self.assertNotIn(str(cfg.DATA_DIR), json.dumps(got))

    def test_every_language(self):
        self.go(30, 10)
        self.desk.start()
        self.run_jobs()
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            s = self.sums("week")
            text = "\n".join((dd.status_text(t, self.desk), dd.sum_text(t, s, "week"), dd.sum_text(t, pd.Summary(), "week"), dd.library_text(t, self.desk.library("tools"), NOW),
                              *(dd.report_text(t, kind, s, self.desk.name) for kind in ("week", "month"))))
            self.assertNotIn("diary_", text, lang)
            self.assertNotIn("{", text, lang)


if __name__ == "__main__":
    unittest.main()
