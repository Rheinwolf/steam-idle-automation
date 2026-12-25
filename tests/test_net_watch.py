"""v4.8.9: an internet outage. The games run on, and afterwards the app checks what Steam really got."""
from __future__ import annotations

import json
import os
import importlib.util
import shutil
import string
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests"), str(ROOT / "packaging")]

import net_l10n  # noqa: E402
from steam_idle import (config as cfg, folder_merge, folder_move, i18n_net, licence, net_desk as nd, net_watch as nw,  # noqa: E402
                        problems, safe_store, scheduler as sch, steam_state)
from steam_idle.headless import Engine, Options  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402

ME = "76561190000000001"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        nw.take_minutes()
        self.addCleanup(nw.take_minutes)


class OptionTests(unittest.TestCase):
    def test_defaults_and_rubbish(self) -> None:
        opts = nw.options_from({})
        self.assertEqual((opts["net_check_minutes"], opts["net_watch"]), (1, True))
        self.assertEqual(opts, nw.options_from(cfg.Settings()))
        self.assertEqual(nw.options_from({"net_check_minutes": 0, "net_compare_minutes": 9999, "net_min_minutes": "x",
                                          "net_watch": "no"}),
                         {**opts, "net_check_minutes": 1, "net_compare_minutes": 720})

    def test_files_and_texts(self) -> None:
        self.assertTrue(folder_move._DATA_FILE.fullmatch(nd.STATE_FILE))
        self.assertEqual(folder_merge.merge_json(nd.STATE_FILE, {"report": {"id": 1}}, {"report": {"id": 2}}, True),
                         {"report": {"id": 2}})

        def names(text: str) -> list:
            return sorted(f for _a, f, _b, _c in string.Formatter().parse(text) if f)
        self.assertEqual(set(i18n_net.TEXTS), set(TEXTS))
        for lang, texts in i18n_net.TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(names(text), names(i18n_net.TEXTS["en"][key]), (lang, key))
        for key in i18n_net.PHONE:
            self.assertLessEqual(len(names(i18n_net.TEXTS["en"][key])), 1, key)

    def test_phone_texts_are_up_to_date(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            phone = Path(tmp) / "strings"
            shutil.copytree(net_l10n.PHONE, phone)
            with mock.patch.object(net_l10n, "PHONE", phone):
                net_l10n.phone()
            for path in phone.glob("*.tsv"):
                self.assertEqual(path.read_text("utf-8"), (net_l10n.PHONE / path.name).read_text("utf-8"),
                                 f"{path.name}: run python packaging/net_l10n.py")


class DeskTests(Folder):
    """A PC with two games, minute by minute, next to a Steam that reports every half hour."""

    def desk(self, **settings) -> nd.NetDesk:
        self.jobs, self.log, self.pc, self.phone, self.again, self.hooks = [], [], [], [], [], []
        self.now, self.wall = getattr(self, "now", 0.0), getattr(self, "wall", 1_800_000_000.0)
        self.line, self.games = getattr(self, "line", True), {10: "Ten", 20: "Twenty"}
        self.steam = getattr(self, "steam", {10: 600, 20: 60})
        self.pending = getattr(self, "pending", {10: 0, 20: 7})
        self.credit = getattr(self, "credit", True)
        self.unlocked, self.server = {10: ("Ten", 3), 20: ("Twenty", 0)}, {}
        self.s = cfg.Settings(steam_id=ME, api_key=settings.pop("api_key", "K" * 32), **settings)

        def ask(s, appids):
            self.asked = list(appids)
            if s.api_key:
                nw.note_minutes(ME, self.steam)
            return {a: self.server[a] for a in appids if a in self.server}

        def again(minutes, unlocks):
            self.again.append((dict(minutes), list(unlocks)))
            return True
        desk = nd.NetDesk(
            lambda: self.s, lambda: Translator("en"), log=self.log.append, post=self.jobs.append,
            running=lambda: self.games, unlocks=lambda: dict(self.unlocked), waiting=lambda: True,
            gone=lambda: self.hooks.append("gone"), back=lambda: self.hooks.append("back"), again=again,
            desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n),
            probe=lambda: self.line, ask=ask, clock=lambda: self.wall, sleep=lambda _s: None)
        return desk

    def minutes(self, desk: nd.NetDesk, count: int, poll: int = 3) -> None:
        for i in range(count * 4):              # four ticks a minute
            self.now, self.wall = self.now + 15, self.wall + 15
            if i % 4 == 0:
                for a in self.games:
                    if self.line or self.credit:
                        self.pending[a] += 1
                    if self.line and self.pending[a] >= 30:
                        self.steam[a] += self.pending[a]
                        self.pending[a] = 0
            if self.line and i % (poll * 4) == 0 and self.s.api_key:
                nw.note_minutes(ME, self.steam)                     # the regular look at the library
                nw.note_minutes("76561190000000002", {10: 99999})   # somebody of the family
            desk.tick(self.now)
            self.settle(desk)

    def settle(self, desk: nd.NetDesk) -> None:
        end = time.monotonic() + 5
        while (desk.busy or desk._asking or self.jobs) and time.monotonic() < end:
            while self.jobs:
                self.jobs.pop(0)()
            time.sleep(0.0002)
        self.assertFalse(desk.busy or desk._asking)

    def outage(self, desk: nd.NetDesk, minutes: int) -> None:
        self.line = False
        self.minutes(desk, minutes)
        self.assertTrue(desk.offline)
        self.line = True
        self.minutes(desk, 2)
        self.assertFalse(desk.offline)

    def test_everything_arrives(self) -> None:
        desk = self.desk()
        self.minutes(desk, 100)
        self.assertEqual((desk.status()["state"], self.log), ("online", []))
        self.line = False
        self.minutes(desk, 10)
        self.unlocked[10] = ("Ten", 5)
        self.minutes(desk, 5)
        status = desk.status()
        self.assertEqual((status["state"], status["report"], self.hooks), ("offline", None, ["gone"]))
        self.assertGreaterEqual(status["seconds"], 14 * 60)
        self.line = True
        self.minutes(desk, 2)
        self.assertEqual((self.hooks, desk.status()["state"]), (["gone", "back"], "checking"))
        self.assertEqual(self.phone[0][0], "The PC is online again")
        self.assertIn("Games that kept running: 2", self.phone[0][1])
        self.server = {10: (5, 9)}
        self.minutes(desk, 118)
        report = desk.status()["report"]
        self.assertEqual((desk.status()["state"], report["verdict"], report["games"], report["ach"]), ("online", "good", 2, 2))
        self.assertEqual([row[:2] for row in report["lines"]],
                         [["ok", "net_li_games"], ["ok", "net_li_time_ok"], ["ok", "net_li_ach_ok"], ["ok", "net_li_free"]])
        self.assertEqual((len(self.phone), len(self.pc), self.again), (2, 2, []))
        self.assertEqual(self.phone[1][0], "The PC was offline, but all is well")
        self.assertIn("✓ Achievements that arrived: 2", self.phone[1][1])
        self.assertIn("all is well", "\n".join(desk.lines()))

    def test_steam_forgets_the_time(self) -> None:
        self.credit = False
        desk = self.desk()
        self.minutes(desk, 100)
        self.line = False
        self.minutes(desk, 5)
        self.unlocked[20] = ("Twenty", 1)
        self.minutes(desk, 20)
        self.line = True
        self.server = {20: (0, 4)}
        self.minutes(desk, 124)
        report = desk.status()["report"]
        self.assertEqual((report["verdict"], report["caught_up"], report["ach_missing"]), ("partly", True, 1))
        self.assertEqual(self.again[0], ({}, [20]))                    # after a quarter of an hour
        lost, unlocks = self.again[-1]
        self.assertEqual((len(self.again), unlocks), (2, [20]))
        for minutes in lost.values():
            self.assertAlmostEqual(minutes, 24, delta=3)
        self.assertEqual(set(lost), {10, 20})
        self.assertIn("✗ Playtime that did not arrive", self.phone[-1][1])

    def test_nobody_claims_what_nobody_knows(self) -> None:
        desk = self.desk(api_key="")
        self.minutes(desk, 5)
        self.outage(desk, 12)
        self.minutes(desk, 5)
        report = desk.status()["report"]
        self.assertEqual((report["state"], report["verdict"]), ("done", "unsure"))
        self.assertIn(["unsure", "net_li_time_nokey", 0], report["lines"])
        # with a key, but the games had just been started: no number from before
        self.pending = {10: 0, 20: 0}
        fresh = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(fresh.cleanup)
        cfg.set_data_dir(Path(fresh.name))
        desk = self.desk()
        self.minutes(desk, 4)
        self.outage(desk, 20)
        self.minutes(desk, 5)
        self.assertEqual(desk.status()["report"]["verdict"], "unsure")
        self.assertEqual(self.again, [])

    def test_short_drop_and_hiccup(self) -> None:
        desk = self.desk(net_min_minutes=5)
        answers = iter([False, True])
        with mock.patch.object(desk, "_probe", lambda: next(answers)):
            desk.check(0.0)
            self.settle(desk)
        self.assertFalse(desk.offline)                  # the second look counts
        self.outage(desk, 3)
        self.assertEqual((desk.report, self.pc, self.phone, len(self.log)), (None, [], [], 2))
        self.assertEqual(self.hooks, ["gone", "back"])

    def test_two_in_a_row_are_one_story(self) -> None:
        self.pending = {10: 20, 20: 20}         # Steam reports only after the second one
        desk = self.desk()
        self.minutes(desk, 100)
        self.outage(desk, 10)
        first = desk.report.id
        self.outage(desk, 10)
        self.assertEqual((desk.report.id, desk.status()["state"]), (first, "checking"))
        self.assertAlmostEqual(desk.report.seconds, 20 * 60, delta=150)
        self.minutes(desk, 118)
        self.assertEqual(desk.report.verdict, "good")

    def test_survives_a_restart(self) -> None:
        desk = self.desk()
        self.minutes(desk, 100)
        self.line = False
        self.minutes(desk, 10)
        desk = self.desk()                              # the program starts again, still without internet
        self.minutes(desk, 5)
        self.assertTrue(desk.offline)
        self.assertEqual((self.log, self.hooks), ([], []))
        self.line = True
        self.minutes(desk, 2)
        self.assertEqual((desk.status()["state"], desk.report.games[10].name), ("checking", "Ten"))
        self.assertGreater(desk.report.seconds, 13 * 60)
        desk = self.desk()
        self.minutes(desk, 1)
        self.assertEqual(desk.status()["state"], "checking")
        safe_store.atomic_write_json(cfg.DATA_DIR / nd.STATE_FILE, {"report": {"id": "x", "games": 3}, "meter": 5})
        desk = self.desk()
        self.minutes(desk, 1)
        self.assertEqual(desk.status()["report"], None)

    def test_interval_switch_and_blocked(self) -> None:
        desk = self.desk(net_check_minutes=10)
        looks = []
        with mock.patch.object(desk, "_probe", lambda: looks.append(1) or True):
            self.minutes(desk, 31)
        self.assertEqual(len(looks), 4)
        self.line = False
        desk.options_changed()
        self.minutes(desk, 1)
        self.assertTrue(desk.offline)
        self.s.net_watch = False                        # switched off in the middle: nothing stays behind
        self.minutes(desk, 1)
        self.assertEqual((desk.offline, desk.report, desk.status()["state"]), (False, None, "off"))
        self.assertEqual(desk.lines(), ["Switched off."])

    def test_explain_asks_before_it_complains(self) -> None:
        desk, said = self.desk(), []
        desk.explain(lambda: said.append("server"), lambda: said.append("line"))
        self.settle(desk)
        self.line = False
        desk.explain(lambda: said.append("server"), lambda: said.append("line"))
        self.settle(desk)
        desk.explain(lambda: said.append("server"), lambda: said.append("line"))
        self.assertEqual(said, ["server", "line", "line"])

    def test_without_comparison(self) -> None:
        desk = self.desk(net_compare=False)
        self.outage(desk, 10)
        self.assertEqual((desk.report, len(self.phone)), (None, 1))
        self.assertNotIn("checks", self.phone[0][1])


class SchedulerTests(Folder):
    def test_lost_minutes_run_again(self) -> None:
        s = cfg.Settings(skip_above_hours=2.0, target_mode="hours")
        game = Game(10, "Ten", 100, False)
        runner = sch.Scheduler([Game(20, "Twenty", 60, False)], s, set(), log=lambda _m: None, on_change=lambda *_a: None)
        job = mock.Mock(game=game, final_status="finished", state="running", unlocked_now=0, achievements=None,
                        achievements_total=None, start_unlocked=-1, seconds=1200.0, started=time.monotonic() - 1200,
                        achievements_remaining=None, turned_away=False)
        job.running.return_value, job.elapsed.return_value = False, 1200.0
        runner.jobs = [job]
        runner.take_back({10: 14, 20: 10})
        self.assertEqual((job.game.playtime_minutes, runner.pending[0].playtime_minutes), (86, 50))
        runner._reap()
        self.assertEqual([(g.appid, g.playtime_minutes) for g in runner.pending], [(10, 106), (20, 50)])
        self.assertEqual((runner.done, runner.finished), (set(), 0))


class EngineTests(Folder):
    def engine(self) -> Engine:
        engine = Engine(Options(modes=()), echo=lambda _l: None, probe=lambda *_a: steam_state.OK)
        engine.settings.steam_id, engine.settings.api_key = ME, "K" * 32
        self.addCleanup(setattr, steam_state, "running_game", lambda: 0)
        return engine

    def test_load_error_is_no_complaint_while_offline(self) -> None:
        engine = self.engine()
        problems.take()
        engine.net.offline = True
        engine._load_failed("Could not reach the Steam Web API")
        self.assertEqual(problems.take(), [])
        self.assertIn("as soon as the internet is back", engine.lines[-1])
        self.assertNotIn("Could not reach", "\n".join(engine.lines))
        engine.settings.net_watch = False
        engine._load_failed("Could not reach the Steam Web API")
        self.assertIn("Could not reach", engine.lines[-1])
        self.assertEqual(len(problems.take()), 1)

    def test_what_the_outage_broke_is_tried_again(self) -> None:
        engine = self.engine()
        engine.games = [Game(10, "Ten", 0, True), Game(20, "Twenty", 0, True), Game(30, "Thirty", 0, True)]
        ach, engine.runners = mock.Mock(is_paused=False), {}
        ach.snapshot.return_value.running, ach.snapshot.return_value.history = [], []
        ach.enqueue_games.return_value = [1]
        engine.runners["achievements"] = ach
        engine.ach_done.add(30)
        engine._net_gone()
        engine._failed_games = {"achievements": {"Ten"}}
        engine._requeue_failed(steam_state.OFFLINE)
        ach.enqueue_games.assert_not_called()
        engine.ach_done.add(20)                     # its achievements were not on the disk: looked finished
        engine._net_back()
        self.assertEqual(engine.ach_done, {30})
        engine._steam_answer(steam_state.OFFLINE)
        ach.enqueue_games.assert_not_called()       # the line is back, Steam is not signed in yet
        engine._steam_answer(steam_state.OK)
        self.assertEqual([g.appid for g in ach.enqueue_games.call_args.args[0]], [10, 20])
        self.assertFalse(engine._net_due or engine._net_failed)

    def test_lost_time_leaves_the_numbers(self) -> None:
        engine = self.engine()
        engine.settings.skip_above_hours = 2.0
        engine.games = [Game(10, "Ten", 125, False), Game(20, "Twenty", 200, False)]
        engine._session_hours = {10: 125 / 60}
        engine.done |= {10, 20}
        self.assertFalse(engine._net_again({10: 14, 20: 14}, []))       # no run: only the numbers are put right
        self.assertEqual([g.playtime_minutes for g in engine.games], [111, 186])
        self.assertAlmostEqual(engine._session_hours[10], 111 / 60)
        self.assertEqual(engine.done, {20})
        merged = engine._merge([Game(10, "Ten", 111, False)])
        self.assertEqual(merged[0].playtime_minutes, 111)

    def test_status_and_tripwire(self) -> None:
        engine = self.engine()
        self.assertEqual(engine.remote_status()["net"]["state"], "online")
        engine.net.offline = True
        self.assertTrue(engine.tripwire.paused())
        with mock.patch.object(engine.tripwire, "check") as check:
            engine.tripwire.tick(5000.0)
        check.assert_not_called()

    def test_licence_refused_while_offline(self) -> None:
        self.addCleanup(licence.reset)
        with mock.patch.object(licence, "_refused", {5: 1}):
            self.assertEqual(licence.refused(), {5})


class SpacewarTests(unittest.TestCase):
    def test_the_second_question_borrows_a_running_game(self) -> None:
        asked = []

        def run(_library, _timeout, appid=""):
            asked.append(appid)
            return steam_state.OK if appid else steam_state.LOGGED_OUT
        with mock.patch.object(steam_state, "_run", run), \
                mock.patch.object(steam_state, "find_steamclient", lambda _p: Path("x")):
            with mock.patch.object(steam_state, "running_game", lambda: 570):
                self.assertEqual(steam_state.probe(), steam_state.OFFLINE)
            self.assertEqual(steam_state.probe(), steam_state.OFFLINE)
        self.assertEqual(asked, ["", "570", "", "480"])


class ReportTests(unittest.TestCase):
    def test_json_round_trip(self) -> None:
        r = nw.Report(id=5, start=5, end=9, seconds=900, state=nw.CHECKING)
        r.games[10] = nw.GameLine("Ten", 900.0, before=(1.0, 2.0))
        r.unlocked(10, "Ten", 1, 4)
        again = nw.Report.load(json.loads(json.dumps(r.data())))
        self.assertEqual(again, r)
        for bad in (None, [], {"games": {"10": 3}}, {"start": float("inf")}, {"state": "x"},
                    {"games": {"10": {"before": "abc"}}}):
            self.assertIsNone(nw.Report.load(bad), bad)

    def test_a_sleeping_pc_is_no_running_time(self) -> None:
        meter, r = nw.Meter(), nw.Report()
        for seconds in (30.0, 4000.0, -5.0):
            meter.tick([10], seconds)
            r.ran({10: "Ten"}, seconds)
        self.assertEqual((meter.ran[10], r.games[10].seconds), (30.0, 30.0))


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class WindowTests(Folder):
    def test_settings_part(self) -> None:
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QWidget
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_net import Net
        app = QApplication.instance() or QApplication([])

        class Live(QObject):
            net = Signal(object)
        live, s, win = Live(), cfg.Settings(language="en"), QWidget()
        live.engine, live.post = QtEngine(s, lambda *_a: None), lambda fn: fn()
        self.addCleanup(setattr, steam_state, "running_game", lambda: 0)
        win.settings, win.live, win.t = s, live, Translator("en")
        part = Net(mock.Mock(win=win, t=win.t))
        self.addCleanup(app.processEvents)
        part.sync()
        self.assertEqual(part.state.text(), "Not checked yet.")
        live.engine.net.offline = True
        live.engine.net._gone_at = time.time() - 600
        live.net.emit(True)
        self.assertIn("No internet for 10 min", part.state.text())
        self.assertTrue(live.engine.free.net_gone())
        self.assertEqual(live.engine.free.remote_status()["pause_reason"], "no internet")


if __name__ == "__main__":
    unittest.main()
