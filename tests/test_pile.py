"""The pile of shame (v3.4.4): the rules, the desk and what a phone gets. Every game and every hour is made up."""
import datetime as dt
import json
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import beat_times, config as cfg, folder_merge, folder_move, pile_desk as pk, play_history, remote_pile, shame_pile as sp
from steam_idle.beat_times import BeatTime
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import KIND_APP, KIND_FAMILY, KIND_FREE, KIND_GAME, Game
from steam_idle.savegames import STEAMID64_BASE

SID = str(STEAMID64_BASE + 7)
HOUR, DAY = 3600, sp.DAY
NOW = int(dt.datetime(2026, 6, 17, 20).timestamp())       # a Wednesday
TIMES = {1: BeatTime(main=10.0, extra=20.0, full=40.0, reports=5), 2: BeatTime(full=30.0, reports=5), 3: BeatTime(main=5.0, reports=5)}
BEAT = beat_times.options_from({"beat_next_best": True})


def options(**kw):
    return sp.options_from(kw)


def fact(appid=1, minutes=0, name="", kind=KIND_GAME, **kw):
    return sp.Fact(appid, name or f"Game {appid}", kind, minutes, **kw)


def judge(f, marks=None, own=None, **kw):
    o = options(**kw)
    return sp.judge(f, TIMES, own or {}, marks or {}, sp.beat_options(cfg.Settings(), o), o, NOW)


def history(idle=None, ach=None):
    return SimpleNamespace(runs={"idle": idle or {}, "ach": ach or {}}, since=0, log_from=0)


class RuleTest(unittest.TestCase):
    def test_options_are_checked(self):
        bad = options(pile_on="yes", pile_touch="x", pile_rest=99999, pile_done=float("inf"), pile_order=[], pile_time="all", pile_never=[5, "6", True, -1, 5])
        self.assertEqual([bad[k] for k in ("pile_on", "pile_touch", "pile_rest", "pile_done", "pile_order", "pile_time", "pile_never")], [True, 15, 3650, 100, "near", "main", [5]])
        usual = {k: v for k, v in vars(cfg.Settings()).items() if k.startswith("pile_")}
        self.assertEqual(usual, options())                  # both files name the same usual values
        self.assertEqual(usual, sp.options_from(cfg.Settings()))

    def test_the_states(self):
        for want, f, kw in (("new", fact(minutes=14), {}), ("stalled", fact(minutes=15), {}), ("stalled", fact(minutes=14), {"pile_touch": 0}), ("new", fact(minutes=0), {"pile_touch": 0}),
                            ("going", fact(minutes=60, last=NOW - 59 * DAY), {}), ("stalled", fact(minutes=60, last=NOW - 60 * DAY), {}), ("going", fact(minutes=60, recent=30), {}),
                            ("done", fact(minutes=600, last=NOW), {}), ("going", fact(minutes=600, last=NOW), {"pile_done": 120}), ("done", fact(minutes=480), {"pile_done": 80}),
                            ("full", fact(minutes=60, whole=True), {}), ("stalled", fact(minutes=60, whole=True), {"pile_full": False}), ("new", fact(minutes=0, whole=True), {}),
                            ("stalled", fact(9, 6000), {}), ("done", fact(9, 6000), {"pile_guess": 100})):
            self.assertEqual(judge(f, **kw).state, want, (f, kw))

    def test_the_time_left(self):
        r = judge(fact(minutes=150, last=NOW))
        self.assertEqual((r.need, r.left, r.guess, r.share), (600, 450, False, 0.25))
        self.assertEqual(judge(fact(minutes=150), pile_done=50).left, 150)
        self.assertEqual(judge(fact(minutes=150), pile_time="full").left, 2250)
        self.assertEqual(judge(fact(2)).left, 1800)         # the closest other time is better than none
        self.assertEqual(judge(fact(minutes=60), own={1: 2.0}).left, 60)
        self.assertEqual([judge(fact(minutes=m)).percent for m in (150, 174, 399, 598, 600)], [25, 29, 66, 99, 100])       # v3.4.5: a phone said 67 and 100
        r = judge(fact(9))
        self.assertEqual((r.need, r.left, r.share, r.percent), (0, -1, -1, -1))
        r = judge(fact(9), pile_guess=8)
        self.assertEqual((r.need, r.left, r.guess), (480, 480, True))
        self.assertEqual(judge(fact(minutes=9000)).left, 0)

    def test_what_was_said_by_hand_wins(self):
        for state in sp.MARKS:
            r = judge(fact(minutes=60, last=NOW), {1: state})
            self.assertEqual((r.state, r.by_hand, r.left), (state, True, 540 if state in sp.OPEN else 0))
        r = judge(fact(minutes=9000), {1: "stalled"})       # played long enough, but not at the end
        self.assertEqual((r.left, r.share), (0, 1.0))

    def test_what_is_a_game_at_all(self):
        self.assertTrue(sp.counts(fact(), options()))
        self.assertFalse(sp.counts(fact(), options(pile_never=[1])))
        self.assertFalse(sp.counts(fact(kind=KIND_APP), options(pile_free=True, pile_family=True)))
        self.assertFalse(sp.counts(fact(name="Steamworks Common Redistributables"), options()))
        for kind, key in ((KIND_FREE, "pile_free"), (KIND_FAMILY, "pile_family")):
            self.assertEqual([sp.counts(fact(kind=kind), options(**{key: on})) for on in (False, True)], [False, True])

    def test_idling_is_not_playing(self):
        games = [Game(1, "Idled", 600, achievements_unlocked=5, achievements_total=5), Game(2, "Played", 300, achievements_unlocked=5, achievements_total=5), Game(3, "Helped", 90, achievements_unlocked=2, achievements_total=2)]
        end = NOW - 10 * DAY
        found = sp.facts(games, {1: end, 2: NOW - DAY, 3: 5}, {2: NOW - HOUR}, history({1: [(end - 600 * 60, end)]}, {3: [(1, 2)]}), NOW)
        self.assertEqual([(f.minutes, f.last, f.hidden, f.whole) for f in found], [(0, 0, True, True), (300, NOW - HOUR, False, True), (90, 0, False, False)])
        self.assertEqual([judge(f).state for f in found], ["new", "full", "stalled"])       # hours by this program and 100 % finish nothing

    def test_what_comes_next(self):
        rows = [judge(fact(1, 540, "Nearly", last=NOW - 5 * DAY)), judge(fact(2, 0, "Long")), judge(fact(3, 0, "Short")), judge(fact(9, 60, "Unknown")), judge(fact(1, 700, "Through"))]

        def names(**kw):
            return [r.name for r in sp.queue(rows, options(**kw), NOW)]
        self.assertEqual(names(), ["Nearly", "Short", "Long", "Unknown"])
        self.assertEqual(names(pile_order="short"), ["Nearly", "Short", "Long", "Unknown"])
        self.assertEqual(names(pile_order="long"), ["Long", "Short", "Nearly", "Unknown"])
        self.assertEqual(names(pile_order="old"), ["Long", "Short", "Unknown", "Nearly"])
        self.assertEqual(names(pile_next_max=5), ["Nearly", "Short"])
        self.assertEqual(names(pile_going=False), ["Short", "Long", "Unknown"])

    def test_the_sums(self):
        rows = [judge(fact(1, 540, last=NOW)), judge(fact(3)), judge(fact(9)), judge(fact(1, 700)), judge(fact(2), {2: "dropped"}), judge(fact(2), {2: "endless"})]
        s = sp.sums(rows, options())
        self.assertEqual((s.pile, s.left, s.unknown, s.guessed, s.share), (3, 360, 1, 0, 25))         # given up and endless do not count
        self.assertEqual(sp.sums(rows, options(pile_going=False)).pile, 2)
        self.assertEqual((sp.sums([], options()).share, sp.note(s)), (0, [2, 1, 0, 1, 0, 360]))
        self.assertEqual(sp.sums([judge(fact(9), pile_guess=1)], options()).guessed, 1)

    def test_the_pace(self):
        week = [(NOW - i * DAY - 2 * HOUR, NOW - i * DAY) for i in range(30)]
        self.assertEqual(sp.pace(options(pile_pace=5), week, NOW - 90 * DAY, 0, NOW), sp.Pace(300.0, "own"))
        got = sp.pace(options(), week, NOW - 90 * DAY, 0, NOW)
        self.assertEqual((round(got.minutes), got.source), (840, "diary"))
        self.assertEqual(sp.pace(options(), week, NOW - 5 * DAY, 600, NOW), sp.Pace(300.0, "steam"))
        self.assertEqual(sp.pace(options(), week, 0, 600, NOW).source, "steam")
        self.assertEqual(sp.pace(options(pile_pace_days=7), week[:4], NOW - 8 * DAY, 0, NOW).minutes, 480)
        self.assertEqual(sp.finish(600, sp.Pace(300.0)), 14 * DAY)
        self.assertIsNone(sp.finish(600, sp.Pace(0.0)))

    def test_playing_on_another_device_counts(self):
        """v3.4.5: the diary only knows this PC; a fortnight on the Steam Deck was a pace of nothing."""
        since = NOW - 90 * DAY
        self.assertEqual(sp.pace(options(), [], since, 1200, NOW), sp.Pace(600.0, "diary"))
        week = [(NOW - i * DAY - 2 * HOUR, NOW - i * DAY) for i in range(30)]          # 28 hours of it within the last two weeks
        got = [round(sp.pace(options(), iter(week), since, recent, NOW).minutes) for recent in (0, 28 * 60, 30 * 60)]
        self.assertEqual(got, [840, 840, 900])

    def test_how_it_develops(self):
        day, o = dt.date(2026, 6, 17), options()
        days = {"2026-06-17": [5, 1, 4, 0, 0, 9], "2026-06-10": [6, 2, 4, 0, 0, 9], "2026-01-01": [20, 0, 0, 0, 0, 9]}
        self.assertEqual(sp.trend(days, o, day), (dt.date(2026, 6, 10), -2))
        self.assertEqual(sp.trend(days, options(pile_going=False), day), (dt.date(2026, 6, 10), -1))
        self.assertIsNone(sp.trend({"2026-06-17": [1, 0, 0, 0, 0, 0]}, o, day))
        bars, group = sp.bars({k: v for k, v in days.items() if k > "2026-06"}, o, day)
        self.assertEqual(([n for _d, n in bars], group), ([12] * 7 + [10], "day"))
        self.assertEqual(sp.bars(days, o, day)[1], "week")
        self.assertEqual(sp.bars({**days, "2024-01-01": [1, 0, 0, 0, 0, 0]}, o, day)[1], "month")
        self.assertEqual(sp.bars({}, o, day), ([], "day"))

    def test_only_a_game_that_was_just_finished_is_news(self):
        rows = [judge(fact(1, 700, last=NOW - DAY)), judge(fact(3, 700, last=NOW - 90 * DAY)), judge(fact(2, 60, last=NOW), {2: "done"})]
        self.assertEqual(sp.news(rows, None, NOW), ([], [1, 2, 3]))         # the first look
        self.assertEqual([r.appid for r in sp.news(rows, [], NOW)[0]], [1])
        self.assertEqual(sp.news(rows, [1, 8], NOW), ([], [1, 2, 3, 8]))

    def test_two_copies_of_the_file(self):
        def doc(marks, days, done, **told):
            return {"accounts": {SID: {"marks": marks, "days": days, "done": done, "told": told}}}
        a = doc({"1": ["done", 50], "2": ["", 90], "3": ["new", 5]}, {"2026-06-01": [1] * 6, "2026-06-02": [1] * 6}, [1], week="2026-06-08")
        b = doc({"1": ["dropped", 60], "2": ["done", 80]}, {"2026-06-02": [2] * 6}, [2], week="2026-06-15")
        for got, last in ((sp.combine(a, b), 2), (sp.combine(b, a, False), 2), (sp.combine(b, a), 1)):
            mine = got["accounts"][SID]
            self.assertEqual((mine["marks"], mine["done"], mine["told"]), ({"1": ["dropped", 60], "2": ["", 90], "3": ["new", 5]}, [1, 2], {"week": "2026-06-15"}))
            self.assertEqual(mine["days"], {"2026-06-01": [1] * 6, "2026-06-02": [last] * 6})
        self.assertIsNone(sp.combine(doc({}, {}, None), doc({}, {}, None))["accounts"][SID]["done"])
        self.assertIn(sp.FILE_NAME, folder_merge.JSON_RULES)

    def test_a_broken_file_is_no_trouble(self):
        for bad in ([], {"accounts": []}, {"accounts": {SID: 5}}, {"accounts": {SID: {"marks": {"x": ["done", 1], "1": "done", "2": ["bad", 1], "3": ["done", -1], "٣": ["done", 1], "4": [["done"], 1]},
                                                                                     "days": {"2026-13-01": [1] * 6, "2026-01-01": [1], "x": 5, "2026-01-02": [1, 2, 3, 4, 5, "6"]}, "done": 5, "told": {"week": "soon"}}}}):
            self.assertTrue(all(m == sp.empty() for m in sp.clean(bad)["accounts"].values()), bad)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / sp.FILE_NAME
            path.write_text("{oh no", encoding="utf-8")
            self.assertEqual(sp.load(path), {"accounts": {}})


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old, cache = cfg.DATA_DIR, cfg.CACHE_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(lambda: (cfg.set_data_dir(old), setattr(cfg, "CACHE_DIR", cache)))
        cfg.CACHE_DIR = Path(tmp.name) / "cache"
        self.file = cfg.DATA_DIR / sp.FILE_NAME
        self.s = cfg.Settings(language="en", steam_id=SID, hidden_games=[])
        self.jobs, self.said, self.lines, self.changes = [], [], [], []
        self.is_blocked, self.wall, self.clock = False, float(NOW), 1000.0
        self.played, self.history = {10: NOW - DAY, 20: NOW - 400 * DAY}, history()
        games = [Game(10, "Alpha", 540, recent_minutes=120), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Free", kind=KIND_FREE)]
        self.engine = SimpleNamespace(settings=self.s, t=Translator("en"), log=self.lines.append, catalog=None, games=games, diary=None)
        for where, name, value in ((pk.PileDesk, "_played", lambda _self: dict(self.played)), (play_history, "load", lambda *_a: self.history),
                                   (beat_times, "load_cache", lambda _p: {10: BeatTime(main=10.0, reports=5), 20: BeatTime(main=5.0, reports=5)})):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.desk = self.make()

    def make(self):
        return pk.PileDesk(self.engine, log=self.lines.append, post=self.jobs.append, changed=lambda: self.changes.append(1),
                           desktop=lambda *a: self.said.append(("pc", *a)), phone=lambda *a: self.said.append(("phone", *a)),
                           out=lambda *a: self.said.append(("out", *a)), blocked=lambda: self.is_blocked, clock=lambda: self.wall)

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)

    def go(self, minutes=1.0):
        """So much time passes, with a look every minute."""
        for _ in range(max(1, round(minutes))):
            self.clock, self.wall = self.clock + 60, self.wall + 60
            self.desk.tick(self.clock)
            self.run_jobs()

    def look(self):
        self.desk.start()
        self.run_jobs()

    def states(self, place="tools"):
        return {r.name: r.state for r in self.desk.rows(place)}

    def there(self):
        return sp.load(self.file)["accounts"][SID]

    def test_a_locked_file_is_left_alone(self):
        """v3.6.2: what can be read is the old backup, and that must not replace the file. The mark is written as soon as it can be."""
        self.go(4)
        self.desk.mark([1], "done")
        before = self.file.read_text()
        def locked(path, **_k):
            sp.safe_store._last_status[sp.safe_store._key(path)] = sp.safe_store.STATUS_LOCKED
            return {}
        with mock.patch.object(sp.safe_store, "read_json", locked):
            self.desk.mark([2], "endless")
        self.assertEqual((self.file.read_text(), self.desk.view.marks), (before, {1: "done", 2: "endless"}))
        self.go(2)
        self.assertEqual({k: v[0] for k, v in self.there()["marks"].items()}, {"1": "done", "2": "endless"})
        with mock.patch.object(sp.safe_store, "read_json", locked):
            self.desk.mark([3], "dropped")
        self.desk.close()
        self.assertIn("3", self.there()["marks"])

    def test_it_looks_by_itself(self):
        self.go(2)
        self.assertFalse(self.desk.view.loaded)             # Steam and the library come first
        self.go(2)
        self.assertEqual(self.states(), {"Alpha": "going", "Beta": "stalled", "Gamma": "new"})
        self.assertEqual(self.there()["days"], {"2026-06-17": [1, 1, 1, 0, 0, 60 + 240]})
        with mock.patch.object(self.desk, "start") as start:
            self.go(5 * 60)
            start.assert_not_called()
            self.go(70)
            start.assert_called()

    def test_off_is_off_but_the_page_works(self):
        self.s.pile_on = False
        self.go(10)
        self.assertFalse(self.desk.view.loaded)
        self.desk.wake()
        self.run_jobs()
        self.assertEqual(len(self.states()), 3)
        self.assertFalse(self.file.exists())

    def test_an_option_counts_at_once(self):
        self.look()
        self.desk.options_changed()
        self.changes.clear()
        self.s.pile_free, self.s.pile_rest = True, 500
        self.desk.options_changed()
        self.desk.options_changed()
        self.assertEqual((len(self.changes), self.states()), (1, {"Alpha": "going", "Beta": "going", "Free": "new", "Gamma": "new"}))

    def test_idling_since_the_library_was_read(self):
        """v3.4.2: the hours of the library plus what was idled since then, minus everything that was idled."""
        self.history = history({30: [(NOW - 5 * HOUR, NOW)]})
        self.engine.games[2] = Game(30, "Gamma", 300)
        self.played[30] = NOW
        self.look()
        self.assertEqual(self.states()["Gamma"], "new")
        row = next(r for r in self.desk.rows("tools") if r.appid == 30)
        self.assertEqual((row.fact.minutes, row.fact.last), (0, 0))

    def test_marks(self):
        self.look()
        self.desk.mark([10, 20], "done")
        self.assertEqual(self.states(), {"Alpha": "done", "Beta": "done", "Gamma": "new"})
        self.assertEqual(self.there()["days"], {"2026-06-17": [1, 0, 0, 2, 0, 0]})         # the chart goes along at once
        self.wall -= 5 * DAY                                # the clock was put back, and the last word still counts
        self.desk.mark([10], "")
        self.assertEqual(self.states()["Alpha"], "going")
        self.desk = self.make()
        self.look()
        self.assertEqual(self.states(), {"Alpha": "going", "Beta": "done", "Gamma": "new"})
        self.assertEqual(self.there()["marks"]["10"][0], "")

    def test_a_disk_that_is_full(self):
        self.look()
        with mock.patch.object(sp.safe_store, "atomic_write_json", side_effect=OSError("full")):
            self.desk.mark([10], "done")
        self.assertEqual(self.states()["Alpha"], "done")
        self.desk.mark([20], "done")
        self.assertEqual(set(self.there()["marks"]), {"10", "20"})

    def test_a_finished_game_is_said_once(self):
        self.s.pile_cheer = True
        self.engine.games[1] = Game(20, "Beta", 6000)
        self.look()
        self.assertEqual(self.said, [])                     # the first look is no news
        self.engine.games[0] = Game(10, "Alpha", 660, recent_minutes=240)
        self.look()
        self.assertEqual([x[0] for x in self.said], ["pc", "phone", "out"])
        self.assertIn("Finished: Alpha (11.0 h). One less on the pile!", self.said[0][2])
        self.assertEqual(self.said[1][3], "There is news about your pile of shame.")
        self.look()
        self.desk = self.make()
        self.look()
        self.assertEqual(len(self.said), 3)
        self.s.pile_done = 50
        self.engine.games[2] = Game(30, "Gamma", 60)
        self.look()
        self.assertEqual(len(self.said), 3)

    def test_a_hidden_game_stays_at_home(self):
        self.s.pile_cheer = True
        self.look()
        self.engine.games[0] = Game(10, "Alpha", 660, recent_minutes=240)
        with mock.patch.object(pk.hidden_games, "gone", lambda _s, place: {10} if place == "phone" else set()):
            self.look()
            self.assertEqual([x[0] for x in self.said], ["pc"])
            for show in remote_pile.SHOWN:
                self.assertNotIn("Alpha", json.dumps(remote_pile.answer(self.desk, {"show": show})))
            self.assertFalse(self.desk.action("pile_mark", {"appid": 10, "state": "done"})["ok"])

    def test_the_report(self):
        self.s.pile_report, self.s.pile_hour = "week", 21
        self.go(4)
        self.assertEqual(self.said, [])
        self.s.pile_hour, self.s.pile_phone = 9, False
        with mock.patch.object(pk.hidden_games, "gone", lambda _s, place: {20} if place == "phone" else set()):
            self.go(3)
        self.assertEqual([x[0] for x in self.said], ["pc", "out"])
        self.assertIn("Games on the pile: 3, time left: 5.0 h", self.said[0][2])
        self.assertIn("Next: Alpha (1.0 h)", self.said[0][2])
        self.assertIn("Beta", self.said[0][2])
        self.assertNotIn("Beta", self.said[1][2])
        self.assertEqual(self.there()["told"], {"week": "2026-06-15"})

    def test_the_pace_of_the_diary(self):
        self.look()
        self.assertEqual(self.desk.pace(), sp.Pace(60.0, "steam"))
        begin = NOW - 60 * DAY
        self.engine.diary = SimpleNamespace(options={"diary_on": True, **__import__("steam_idle.play_diary", fromlist=["x"]).options_from({"diary_min": 0})},
                                            view=SimpleNamespace(runs=((10, NOW - 7 * HOUR, NOW), (20, NOW - 7 * HOUR, NOW)), since=begin), last_played=lambda: {})
        got = self.desk.pace()
        self.assertEqual((got.source, round(got.minutes)), ("diary", round(7 * 60 / 30 * 7)))       # two games at once are one hour of life

    def test_every_account_has_its_own(self):
        self.look()
        self.desk.mark([10], "done")
        other = self.s.steam_id = str(STEAMID64_BASE + 8)
        self.desk.other_account()
        self.assertEqual(self.desk.view, pk.View())
        self.look()
        self.assertEqual(self.states()["Alpha"], "going")
        self.assertEqual(set(sp.load(self.file)["accounts"]), {SID, other})

    def test_another_steamid_while_it_reads(self):
        """v3.4.5: the hours of one person never end up in the notes of another."""
        self.desk.start()
        thread = self.desk._thread
        other = self.s.steam_id = str(STEAMID64_BASE + 8)
        self.engine.games = [Game(50, "Theirs", 60)]
        thread.join(20)
        self.run_jobs()
        self.assertEqual(self.states(), {"Theirs": "stalled"})
        self.assertEqual({k: v["days"] for k, v in sp.load(self.file)["accounts"].items() if v["days"]}, {other: {"2026-06-17": [0, 0, 1, 0, 0, 0]}})
        self.s.steam_id = SID
        self.desk.options_changed()                         # at once, not with the next look
        self.assertFalse(self.desk.view.loaded)

    def test_a_change_while_it_reads_is_not_lost(self):
        """v3.4.5: a playthrough time of one's own that was typed in while the list was being read."""
        self.desk.start()
        self.assertFalse(self.desk.start(True))
        with mock.patch.object(self.desk, "_work", side_effect=self.desk._work) as work:
            self.run_jobs()
            self.assertEqual(work.call_count, 1)
        self.assertEqual(self.states()["Alpha"], "going")

    def test_new_games_in_the_list_get_their_times(self):
        """v3.4.5: free games that are switched on were without a time for up to six hours."""
        with mock.patch.object(beat_times, "refresh", return_value=SimpleNamespace(times={}, own={}, error="")) as ask:
            self.look()
            self.s.igdb_client_id = self.s.igdb_client_secret = "x"
            self.desk.options_changed()
            self.run_jobs()
            self.s.pile_free = True
            self.desk.options_changed()
            self.run_jobs()
            self.s.pile_order = "old"
            self.desk.options_changed()
            self.run_jobs()
        self.assertEqual([sorted(c[0][0]) for c in ask.call_args_list], [[10, 20, 30], [10, 20, 30, 40]])

    def test_the_account_becomes_known_later(self):
        with mock.patch.object(play_history, "account_of", lambda _s: ""):
            self.look()
            self.desk.mark([10], "done")
        self.look()
        self.assertEqual((self.states()["Alpha"], set(sp.load(self.file)["accounts"])), ("done", {SID}))

    def test_it_waits_while_a_folder_moves_or_the_account_changes(self):
        self.is_blocked = True
        self.go(5)
        self.assertFalse(self.desk.start())
        self.assertFalse(self.desk.action("pile_look", {})["ok"])
        self.is_blocked = False
        folder_move.MOVING.set()
        self.addCleanup(folder_move.MOVING.clear)
        self.desk.mark([10], "done")
        self.assertFalse(self.file.exists())

    def test_the_library_comes_later(self):
        games, self.engine.games = self.engine.games, []
        self.desk.wake()
        self.assertIn("not there yet", self.desk.action("pile_look", {})["error"])
        self.go(3)
        self.assertFalse(self.desk.view.loaded)
        self.engine.games = games
        self.go(2)
        self.assertEqual((self.desk.view.loaded, self.desk.view.failed), (True, False))

    def test_a_failure_is_not_repeated_at_every_question(self):
        reads = []
        with mock.patch.object(play_history, "load", side_effect=lambda *_a: reads.append(1) or 1 / 0):
            for _ in range(5):
                remote_pile.answer(self.desk, {})
                self.run_jobs()
            self.assertEqual((len(reads), self.desk.view.failed, self.desk.view.running), (1, True, False))
            self.wall += pk.RETRY
            self.desk.wake()
            self.run_jobs()
        self.assertEqual(len(reads), 2)

    def test_igdb_is_only_asked_with_a_key_and_when_wanted(self):
        with mock.patch.object(beat_times, "refresh", return_value=SimpleNamespace(times={30: BeatTime(main=7.0, reports=5)}, own={}, error="key")) as ask:
            self.look()
            ask.assert_not_called()
            with mock.patch.object(beat_times, "has_key", lambda _s: True):
                self.look()
                self.assertEqual(sorted(ask.call_args[0][0]), [10, 20, 30])         # nothing that does not count
                self.assertEqual((self.desk.view.beat_error, next(r for r in self.desk.rows("tools") if r.appid == 30).left), ("key", 420))
                self.s.pile_igdb = False
                self.look()
            self.assertEqual(ask.call_count, 1)

    def test_what_a_phone_gets(self):
        self.look()
        got = remote_pile.answer(self.desk, {})
        self.assertEqual([x["name"] for x in got["items"]], ["Alpha", "Beta", "Gamma"])
        self.assertEqual(got["counts"], {"next": 3, "new": 1, "going": 1, "stalled": 1, "done": 0, "full": 0, "dropped": 0, "endless": 0, "all": 3})
        self.assertEqual(got["pile"], {"games": 3, "left": 300, "unknown": 1, "pace": 60, "source": "steam", "until": 35 * DAY})
        self.assertEqual(got["items"][0], {"appid": 10, "name": "Alpha", "state": "going", "hand": False, "own": 540, "need": 600, "guess": False, "left": 60, "share": 90,
                                           "last": NOW - DAY, "lately": True, "hidden": False, "have": 0, "ach": 0})
        self.assertEqual([x["name"] for x in remote_pile.answer(self.desk, {"show": "all", "q": "bet"})["items"]], ["Beta"])
        self.assertEqual(remote_pile.answer(self.desk, {"show": "x"})["show"], "next")
        self.assertNotIn(str(cfg.DATA_DIR), json.dumps(got))

    def test_what_a_phone_may_do(self):
        self.look()
        for body in ({}, {"appid": "10", "state": "done"}, {"appid": True, "state": "done"}, {"appid": 99, "state": "done"}, {"appid": 10}, {"appid": 10, "state": "going"}, {"appid": 10, "state": ["done"]}):
            self.assertFalse(self.desk.action("pile_mark", body)["ok"], body)
        self.assertFalse(self.desk.action("pile_burn", {"appid": 10})["ok"])
        self.assertTrue(self.desk.action("pile_mark", {"appid": 10, "state": "dropped"})["ok"])
        self.assertEqual(self.states()["Alpha"], "dropped")
        self.assertTrue(self.desk.action("pile_mark", {"appid": 10, "state": ""})["ok"])
        for _ in range(2):                                  # v3.4.5: a look that is under way is no error
            self.assertEqual(self.desk.action("pile_look", {}), {"ok": True, "message": ""})
        self.run_jobs()

    def test_every_language(self):
        self.look()
        self.desk.mark([20], "done")
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            rows = self.desk.rows("tools")
            self.engine.t = t
            text = "\n".join([pk.status_text(t, self.desk), pk.sum_text(t, self.desk, rows), pk.sum_text(t, self.desk, []), pk.count_text(t, rows, self.desk.options), self.desk.report("tools"),
                              *(pk.last_text(t, r) + pk.state_text(t, r) + pk.left_text(t, r) for r in rows)])
            self.assertNotIn("pile_", text, lang)
            self.assertNotIn("{", text, lang)
        self.assertEqual(len({Translator(x)("pile_hint") for x in LANGUAGE_NAMES}), len(LANGUAGE_NAMES))


if __name__ == "__main__":
    unittest.main()
