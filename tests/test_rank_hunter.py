"""Rank hunter (v4.3.8): shared rules, the file, Steam Ladder, the engine and the Qt card."""
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, debug_log, rank_engine, rank_hunter as rh, secret_box
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS
from steam_idle.library import KIND_APP, KIND_FAMILY, KIND_FREE, Game, parse_owned_games

SHARED = json.loads((Path(__file__).parent / "fixtures/shared/rank_hunter.json").read_text(encoding="utf-8"))
SID = SHARED["ladder"]["own_id"]
KEY = "0123456789abcdef"


def pairs(rows):
    return [tuple(r) for r in rows]


def shared_answers():
    c = SHARED["ladder"]
    rows = [{"pos": i, "steam_user": {"steam_id": sid, "steam_name": name},
             "steam_stats": {"games": {"total_playtime_min": hours * 60}}}
            for i, (sid, name, hours) in enumerate(c["rows"])]
    return c["profile"], {"ladder": rows}


def shared_ladder():
    c = SHARED["ladder"]
    last = rh.Ladder(at=c["last_at"], players=tuple(rh.Player(*p) for p in c["before"]))
    return rh.parse_ladder(*shared_answers(), "country", c["at"], last)


def setUpModule():
    rh.LADDER_READY = True      # the rules stay tested although the program does not offer it yet


def tearDownModule():
    rh.LADDER_READY = False


class LadderNotReadyTest(unittest.TestCase):
    def setUp(self):
        rh.LADDER_READY = False
        self.addCleanup(setattr, rh, "LADDER_READY", True)

    def test_config_cannot_switch_it_on(self):
        self.assertFalse(rh.normalize_options({"rank_ladder": True})["rank_ladder"])
        engine = SimpleNamespace(settings=Settings(steam_id=SID, rank_ladder=True, ladder_key=KEY), rank=mock.Mock())
        self.assertFalse(rank_engine.RankMixin.ask_ladder(engine))
        engine.rank.fetch.assert_not_called()

    def test_settings_do_not_mention_it(self):
        from steam_idle.qt_ui import settings_fields
        group = next(g for g in settings_fields.GROUPS if g.key == "rank")
        names = repr(group)
        self.assertIn("rank_goals", names)
        self.assertNotIn("ladder", names)


class SharedRulesTest(unittest.TestCase):
    def test_options(self):
        self.assertEqual(SHARED["defaults"], rh.DEFAULTS)
        self.assertEqual(rh.options_from(Settings()), rh.DEFAULTS)
        for case in SHARED["options"]:
            got = rh.normalize_options(case["in"])
            self.assertEqual({k: got[k] for k in case["out"]}, case["out"])

    def test_goals_titles_and_clock(self):
        for case in SHARED["goals"]:
            self.assertEqual([[g.name, g.hours] for g in rh.parse_goals(case["text"])], case["goals"])
            self.assertEqual(rh.goals_ok(case["text"]), case["ok"], case["text"])
        for case in SHARED["goals_for"]:
            got = rh.goals_for(case["total"], rh.normalize_options(case["options"]))
            self.assertEqual([g.hours for g in got], case["goals"])
        for hours, title in SHARED["titles"]:
            self.assertEqual(rh.title_of(hours), title, hours)
        for seconds, parts in SHARED["clock"]:
            self.assertEqual(list(rh.clock_parts(seconds)), parts)

    def test_pace(self):
        for case in SHARED["measure"]:
            gained, span = rh.measure(pairs(case["samples"]), case["now"], case["days"])
            self.assertAlmostEqual(gained, case["gained"])
            self.assertAlmostEqual(span, case["span"])
        for case in SHARED["pace"]:
            got = rh.pace(pairs(case["samples"]), case["recent"], case["slots"], rh.normalize_options(case["options"]),
                          case["now"])
            self.assertAlmostEqual(got.per_day, case["per_day"])
            self.assertEqual(got.source, case["source"])
        for case in SHARED["add_sample"]:
            got = rh.add_sample(pairs(case["samples"]), case["now"], case["total"], case["keep"])
            self.assertEqual(got, None if case["result"] is None else pairs(case["result"]))
        for case in SHARED["needed_target"]:
            self.assertAlmostEqual(rh.needed_target(case["hours"], case["missing"]), case["target"])

    def test_ladder_and_report(self):
        c, ladder = SHARED["ladder"], shared_ladder()
        for key in ("world", "region", "country", "code", "hours"):
            self.assertEqual(getattr(ladder, key), c[key])
        want = SHARED["report"]
        r = rh.report(want["total"], rh.Pace(want["per_day"], "measured", 24), rh.normalize_options(want["options"]),
                      want["limit"], want["open_hours"], ladder, SID)
        self.assertEqual(len(r.steps), len(want["steps"]))
        for step, w in zip(r.steps, want["steps"]):
            self.assertEqual((step.goal.hours, step.goal.name, step.goal.place, step.goal.speed, step.beyond),
                             (w["hours"], w["name"], w["place"], w["speed"], w["beyond"]))
            if w["days"] is None:
                self.assertIsNone(step.days)
            else:
                self.assertAlmostEqual(step.days, w["days"], 6)
        self.assertEqual((r.reached, r.next.goal.hours, r.rival.goal.name), (want["reached"], want["next"], "Near"))
        self.assertAlmostEqual(r.seconds_to(r.next.goal, r.total), want["seconds"], 3)
        self.assertAlmostEqual(r.target, want["target"])


class KeeperTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / rh.FILE
        self.keeper = rh.Keeper(lambda: self.path)

    def test_file_format_other_features_read(self):
        """The yearly review reads this file: the shape must stay."""
        self.assertTrue(self.keeper.note(SID, 100.0, 0, 1_000_000))
        self.assertFalse(self.keeper.note(SID, 101.0, 0, 1_000_100))
        self.assertTrue(self.keeper.note(SID, 130.0, 0, 1_003_600))
        self.assertTrue(self.keeper.note("1", 5.0, 0, 1_003_600))
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")),
                         {"1": {"samples": {"1003600": 5.0}}, SID: {"samples": {"1000000": 100.0, "1003600": 130.0}}})
        self.assertEqual(self.keeper.samples(SID), [(1_000_000.0, 100.0), (1_003_600.0, 130.0)])
        self.assertFalse(self.keeper.note("", 5.0, 0))
        self.assertFalse(self.keeper.note(SID, 0.0, 0))

    def test_broken_file(self):
        self.path.write_text(json.dumps({SID: {"samples": {"x": 1, "5": None}, "ladder": {"at": 1}}}), encoding="utf-8")
        self.assertEqual(self.keeper.samples(SID), [])
        self.assertIsNone(self.keeper.ladder(SID))

    def test_ladder_round_trip_keeps_the_samples(self):
        self.keeper.note(SID, 100.0, 0, 1_000_000)
        ladder = shared_ladder()
        self.keeper.save_ladder(SID, ladder)
        self.assertEqual(self.keeper.ladder(SID), ladder)
        self.assertEqual(len(self.keeper.samples(SID)), 1)

    def test_due(self):
        opts = rh.normalize_options({"rank_ladder": True})
        self.assertTrue(self.keeper.is_due(SID, opts, KEY, 5))
        self.assertFalse(self.keeper.is_due(SID, opts, "", 5))
        self.assertFalse(self.keeper.is_due(SID, rh.DEFAULTS, KEY, 5))
        self.keeper.save_ladder(SID, rh.Ladder(at=1000))
        self.assertFalse(self.keeper.is_due(SID, opts, KEY, 1000 + 86399))
        self.assertTrue(self.keeper.is_due(SID, opts, KEY, 1000 + 86400))
        self.assertFalse(self.keeper.is_due(SID, {**opts, "rank_ladder_hours": 0}, KEY, 10 ** 9))

    def wait(self):
        end = time.monotonic() + 5
        while self.keeper.busy and time.monotonic() < end:
            time.sleep(0.01)

    def test_fetch(self):
        asked, (profile, ladder) = [], shared_answers()

        def get(path, key):
            asked.append((path, key))
            return profile if path.startswith("/profile") else ladder
        self.assertTrue(self.keeper.fetch(SID, "country", KEY, get))
        self.wait()
        self.assertEqual(asked, [(f"/profile/{SID}/", KEY), ("/ladder/playtime/de/", KEY)])
        self.assertEqual(self.keeper.error, "")
        self.assertEqual(self.keeper.ladder(SID).country, 8685)

    def test_failures_wait_before_asking_again(self):
        def get(_path, _key):
            raise rh.LadderError("throttled")
        self.keeper.fetch(SID, "world", KEY, get)
        self.wait()
        self.assertEqual(self.keeper.error, "throttled")
        self.assertFalse(self.keeper.is_due(SID, rh.normalize_options({"rank_ladder": True}), KEY))
        for key, sid, code in (("a\nb" * 9, SID, "key"), ("", SID, "key"), (KEY, "../x", "unknown")):
            with self.assertRaises(rh.LadderError) as e:
                rh.fetch_ladder(key, sid, "world", get=get)
            self.assertEqual(e.exception.code, code)

    def test_odd_answers(self):
        for answer in (None, [], "x", {"ladder": [None, 5, {"steam_user": 7}]}):
            ladder = rh.fetch_ladder(KEY, SID, "country", get=lambda _p, _k, a=answer: a, now=5)
            self.assertEqual((ladder.world, ladder.players, ladder.area), (0, (), "world"))


class EngineTest(unittest.TestCase):
    def engine(self, games, snap=None, **settings):
        e = rank_engine.RankMixin()
        e.settings = Settings(steam_id=SID, **settings)
        e.games, e.done, e.loading, e._session_hours = games, set(), False, {}
        e.runners = {} if snap is None else {"playtime": SimpleNamespace(is_paused=False, snapshot=lambda: snap)}
        e._rank_init()
        return e

    def test_running_time_is_never_counted_on_top(self):
        job = SimpleNamespace(appid=1, start_hours=20.0, elapsed=2 * 3600)
        e = self.engine([Game(1, "A", playtime_minutes=21 * 60), Game(2, "B", playtime_minutes=600),
                         Game(3, "C", playtime_minutes=6000, kind=KIND_FAMILY)],
                        SimpleNamespace(completed={2: 12.0}, running=[job]))
        self.assertEqual({g.appid: g.playtime_hours for g in e.rank_games()}, {1: 22, 2: 12, 3: 100})
        self.assertEqual(e.rank_running(), 1)
        self.assertEqual(rank_engine.total_hours(e.rank_games(), rh.DEFAULTS), 34)

    def test_kinds(self):
        games = [Game(i, "x", playtime_minutes=60 * 10 ** i, kind=k)
                 for i, k in enumerate(("game", KIND_FREE, KIND_APP, KIND_FAMILY))]
        for opts, want in (({}, 111), ({"rank_count_free": False}, 101), ({"rank_count_apps": False}, 11),
                           ({"rank_count_family": True}, 1111)):
            self.assertEqual(rank_engine.total_hours(games, rh.normalize_options(opts)), want)

    def test_report_and_limit(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)):
            games = [Game(1, "A", playtime_minutes=600, recent_minutes=14 * 60), Game(2, "B", playtime_minutes=3000)]
            e = self.engine(games, skip_above_hours=26.0, hours_per_game=0.0, rank_goals="50; 100")
            r = e.rank_report()
            self.assertEqual((r.total, r.pace.source, r.pace.per_day), (60, "two_weeks", 1))
            self.assertGreater(r.limit, 75)
            self.assertLess(r.limit, 77)
            self.assertTrue(r.next.beyond)
            self.assertAlmostEqual(r.target, 50)
            self.assertIsNone(self.engine(games, skip_above_hours=0.0, hours_per_game=0.0).rank_report().limit)
            self.assertIsNone(self.engine([]).rank_report())

    def test_tick_writes_one_sample(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(cfg, "DATA_DIR", Path(tmp)):
            e = self.engine([Game(1, "A", playtime_minutes=600)])
            e._rank_tick(1000.0)
            end = time.monotonic() + 5
            while e._rank_writing and time.monotonic() < end:
                time.sleep(0.01)
            self.assertEqual([h for _t, h in e.rank.samples(SID)], [10.0])
            with mock.patch.object(e, "rank_games") as asked:
                e._rank_tick(1000.0 + rank_engine.LOOK_SECONDS - 1)
                asked.assert_not_called()

    def test_ladder_only_with_key_and_switch(self):
        for kw in ({}, {"rank_ladder": True}, {"ladder_key": KEY}):
            e = self.engine([], **kw)
            with mock.patch.object(e.rank, "fetch") as fetch:
                self.assertFalse(e.ask_ladder())
                fetch.assert_not_called()

    def test_key_is_a_secret(self):
        self.assertIn("ladder_key", secret_box.SECRET_KEYS)
        self.assertIn("ladder_key", debug_log._SENSITIVE_SETTINGS)
        self.assertIn(rh.FILE, cfg.DATA_FILES)

    def test_two_weeks_come_from_steam(self):
        answer = {"response": {"games": [{"appid": 1, "name": "A", "playtime_forever": 100, "playtime_2weeks": 40}]}}
        self.assertEqual(parse_owned_games(answer)[0].recent_minutes, 40)

    def test_texts(self):
        for lang, texts in TEXTS.items():
            for key in (*rh.DEFAULTS, *(f"rk_title_{i}" for i in range(len(rh.TITLES)))):
                self.assertTrue(texts.get(key), f"{lang} {key}")


class QtRankTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import rank_view, window as qw
        self.rv = rank_view
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _s: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(rank_view, "in_background", lambda _o, work, done: done(work()))):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.settings = Settings(language="de", steam_id=SID, skip_above_hours=0.0, hours_per_game=0.0)
        self.win = qw.MainWindow(self.settings, Translator("de"))
        self.win.resize(1280, 900)
        self.engine = self.win.live.engine
        self.engine.games = [Game(1, "A", playtime_minutes=10656 * 60, recent_minutes=8400 * 60)]
        self.win.show()
        self.win.switchTo(self.win.stats)
        self.card = self.win.stats.rank
        self.spin()

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def test_headline_without_ladder(self):
        self.assertEqual(self.card.total.text(), "10.656 h")
        self.assertEqual(self.card.until.text(), "Bis 20.000 h")
        self.assertEqual(self.card.clock.parts, (15, 13, 45, 36))
        self.assertIn("600 h am Tag", self.card.pace.text())
        self.assertIn("still", self.card.pace.text())
        self.assertEqual(self.card.tiles["rank"].value.text(), TEXTS["de"]["rk_title_3"])
        self.assertFalse(self.card.tiles["world"].isVisible())
        self.assertFalse(self.card.ask_btn.isVisible())
        self.assertEqual(self.card.ladder.text(), TEXTS["de"]["rk_ladder_off"])
        self.assertEqual(self.card._rows[1][0].text(), "20.000 h")

    def test_countdown_ticks_only_while_something_runs(self):
        before = self.card.clock.parts
        self.card._count(30)
        self.assertEqual(self.card.clock.parts, before)
        self.card._running = 32
        self.card._count(60)
        self.assertEqual(self.card.total.text(), "10.656,53 h")
        self.assertEqual(self.card.clock.parts, (15, 13, 44, 20))

    def test_steps_and_ladder(self):
        s = self.settings
        s.rank_goal_mode, s.rank_ladder, s.ladder_key, s.rank_clock = "step", True, KEY, "days"
        self.engine.rank.save_ladder(SID, shared_ladder())
        self.card.refresh()
        self.spin()
        self.assertEqual(self.card.until.text(), "Bis 12.000 h")
        self.assertEqual(self.card.clock.shown, 1)
        self.assertEqual(self.card.tiles["country"].value.text(), "#8.685")
        self.assertIn("(DE)", self.card.tiles["country"].heading.text())
        self.assertIn("#3 Near", self.card._rows[1][0].text())
        self.assertTrue(self.card.ask_btn.isVisible())

    def test_ask_and_errors(self):
        self.card.ask()
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.settings_page)
        self.settings.rank_ladder, self.settings.ladder_key = True, KEY
        self.engine.rank.error = "key"
        self.card.refresh()
        self.assertEqual(self.card.ladder.text(), TEXTS["de"]["rk_err_key"])

    def test_all_reached_and_off(self):
        self.settings.rank_goals = "5000"
        self.card.refresh()
        self.assertEqual(self.card.until.text(), TEXTS["de"]["rk_all_reached"])
        self.assertFalse(self.card.clock.isVisible())
        self.settings.rank_card = False
        self.win.switchTo(self.win.settings_page)
        self.win.switchTo(self.win.stats)
        self.spin()
        self.assertFalse(self.card.isVisible())


if __name__ == "__main__":
    unittest.main()
