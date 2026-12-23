"""v4.3.7: the tripwire notices missing or wrong playtime (tripwire.py, tripwire_desk.py) and hardly ever cries wolf."""
from __future__ import annotations

import importlib.util
import json
import os
import string
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tests")]

from steam_idle import config as cfg, folder_move, i18n_tripwire, problems, scheduler as sch, tripwire as tw, tripwire_desk as td  # noqa: E402
from steam_idle.i18n import TEXTS, Translator  # noqa: E402
from steam_idle.library import Game, LibraryError  # noqa: E402
from tripwire_scenarios import play  # noqa: E402

SHARED = json.loads((ROOT / "tests" / "fixtures" / "shared" / "tripwire.json").read_text("utf-8"))
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


class SharedCases(unittest.TestCase):
    """The same file is checked by flutter_preview/test/tripwire_test.dart."""

    def test_cases(self) -> None:
        for case in SHARED["cases"]:
            with self.subTest(case["name"]):
                found, watch = play(case)
                self.assertEqual(found, case["expect"])
                self.assertEqual(watch.learned, case["learned"])

    def test_options(self) -> None:
        for case in SHARED["options"]:
            self.assertEqual(tw.options_from(case["in"]), case["out"])


class RuleTests(unittest.TestCase):
    def test_state_survives_and_rubbish_does_not(self) -> None:
        watch = tw.Watch(learned=90.0, told={"stall:10": 1000.0})
        again = tw.Watch()
        again.load(json.loads(json.dumps(watch.state())), 2000.0)
        self.assertEqual((again.learned, again.told), (90.0, {"stall:10": 1000.0}))
        for bad in (None, [], {"learned": "x", "told": 3}, {"learned": float("nan"), "told": {"all": "x", "diff:1": 9e12}}):
            fresh = tw.Watch()
            fresh.load(bad, 2000.0)
            self.assertEqual((fresh.learned, fresh.told), (0.0, {}))

    def test_learned_gap_makes_it_wait_longer(self) -> None:
        opts = tw.options_from({})
        self.assertEqual(tw.Watch(learned=200).limit(opts), 300)
        self.assertEqual(tw.Watch(learned=40).limit(opts), 120)
        self.assertEqual(tw.Watch(learned=200).limit({**opts, "tripwire_learn": False}), 120)


class TextTests(unittest.TestCase):
    def test_17_languages_with_the_same_placeholders(self) -> None:
        def names(text: str) -> list:
            return sorted(f for _a, f, _b, _c in string.Formatter().parse(text) if f)
        self.assertEqual(set(i18n_tripwire.TEXTS), set(TEXTS))
        for lang, texts in i18n_tripwire.TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(names(text), names(i18n_tripwire.TEXTS["en"][key]), (lang, key))


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.state_file = Path(tmp.name) / td.STATE_FILE


class DeskTests(Folder):
    def desk(self, **settings) -> td.TripwireDesk:
        self.jobs, self.lines, self.pc, self.phone, self.again = [], [], [], [], []
        self.running, self.steam, self.blocked, self.now, self.asked = [10, 20], {10: 600, 20: 600}, False, 0.0, 0
        self.wall = getattr(self, "wall", 1_800_000_000.0)
        self.s = cfg.Settings(tripwire_minutes=30, tripwire_confirm=2, **settings)

        def ask(_s):
            self.asked += 1
            if isinstance(self.steam, Exception):
                raise self.steam
            return "76561190000000001", dict(self.steam)

        def restart(ids):
            self.again.append(ids)
            return len(ids)
        return td.TripwireDesk(
            lambda: self.s, lambda: Translator("en"), log=self.lines.append, post=self.jobs.append,
            running=lambda: self.running, shown=lambda: {10: ("Ten", 10.0), 20: ("Twenty", 10.0)}, restart=restart,
            desktop=lambda *n: self.pc.append(n), phone=lambda *n: self.phone.append(n),
            blocked=lambda: self.blocked, ask=ask, clock=lambda: self.wall)

    def minutes(self, desk, count: int, step: float = 60.0) -> None:
        for _ in range(count):
            self.now, self.wall = self.now + step, self.wall + step
            desk.tick(self.now)
            end = time.monotonic() + 5
            while desk.busy and time.monotonic() < end:
                while self.jobs:
                    self.jobs.pop(0)()
                time.sleep(0.001)
            self.assertFalse(desk.busy)

    def test_alarm_reaches_log_pc_and_phone_once(self) -> None:
        problems.take()
        desk = self.desk()
        self.minutes(desk, 90)
        self.assertEqual(problems.take(), [(problems.CHECK, "Ten"), (problems.CHECK, "Twenty")])     # good-morning report
        self.assertEqual(len(self.lines), 1)
        self.assertIn("2 games are running", self.lines[0])
        self.assertEqual((len(self.pc), len(self.phone)), (1, 1))
        self.assertEqual((desk.status()["state"], desk.status()["problems"]), ("bad", [10, 20]))
        self.assertIn("2 games", desk.lines()[0])
        # a new program (restart, update) does not tell it again
        old = json.loads(self.state_file.read_text("utf-8"))
        self.assertIn("all", old["told"])
        desk = self.desk()
        self.minutes(desk, 90)
        self.assertEqual(self.lines, [])

    def test_quiet_while_steam_counts(self) -> None:
        desk = self.desk()
        for _ in range(6):
            self.minutes(desk, 20)
            self.steam = {k: v + 20 for k, v in self.steam.items()}
        self.assertEqual((self.lines, desk.state), ([], "ok"))
        self.assertEqual(problems.take(), [])
        self.assertIn("2 games", desk.lines()[0])

    def test_restart_only_once_and_only_when_wanted(self) -> None:
        for action, expect in (("notify", []), ("restart", [[20]])):
            desk = self.desk(tripwire_action=action, tripwire_repeat_hours=1)
            self.state_file.unlink(missing_ok=True)
            for _ in range(20):
                self.minutes(desk, 10)
                self.steam[10] += 10
            self.assertEqual(self.again, expect)
            self.assertGreater(len(self.lines), 1)

    def test_no_answer_and_no_key_are_no_alarm(self) -> None:
        for problem, state in ((LibraryError("down"), "error"), (td.NoKey(), "no_key"), (OSError("x"), "error")):
            desk = self.desk()
            self.steam = problem
            self.minutes(desk, 100)
            self.assertEqual((self.lines, desk.state), ([], state))

    def test_off_blocked_or_idle_never_asks(self) -> None:
        desk = self.desk(tripwire=False)
        self.minutes(desk, 60)
        self.assertEqual((self.asked, desk.status()["state"]), (0, "off"))
        desk = self.desk()
        self.blocked = True
        self.minutes(desk, 60)
        self.blocked, self.running = False, []
        self.minutes(desk, 60)
        self.assertEqual((self.asked, desk.state), (0, "idle"))

    def test_memory_moves_along_with_the_folder(self) -> None:
        self.assertTrue(folder_move._DATA_FILE.fullmatch(td.STATE_FILE))

    def test_a_sleeping_pc_is_no_alarm(self) -> None:
        desk = self.desk()
        self.minutes(desk, 25)
        self.wall += 8 * 3600       # the monotonic clock may stand still meanwhile
        self.minutes(desk, 25)
        self.assertEqual(self.lines, [])

    def test_ask_steam_takes_the_higher_number(self) -> None:
        s = cfg.Settings(api_key="k" * 32, steam_id="76561190000000001")
        games = [Game(10, "Ten", playtime_minutes=100), Game(20, "Twenty", playtime_minutes=50)]
        with mock.patch.object(td.library, "find_steam_folder", return_value=None), \
                mock.patch.object(td.library, "fetch_owned_games", return_value=games), \
                mock.patch.object(td.library, "read_local_playtimes", return_value={10: 130, 20: 7, 30: 1}):
            self.assertEqual(td.ask_steam(s), ("76561190000000001", {10: 130, 20: 50}))
            self.assertRaises(td.NoKey, td.ask_steam, cfg.Settings())


class SchedulerTests(unittest.TestCase):
    def test_restart_games(self) -> None:
        from test_slot_share import FakeJob, idle_game
        FakeJob.ends = set()
        with mock.patch.object(sch, "Job", FakeJob):
            s = cfg.Settings(max_parallel=3, skip_above_hours=100, hours_per_game=0, language="en")
            run = sch.Scheduler([idle_game(i, 5) for i in (1, 2, 3)], s, set(), log=lambda _l: None,
                                on_change=lambda *_a: None, remember=False, mode=sch.MODE_IDLE,
                                slot_pool=sch.SteamSlotPool(), watch_mode=True)
            run._fill()
            old = {j.game.appid: j for j in run.jobs}
            self.assertEqual(run.restart_games([2, 99]), 1)
            self.assertEqual(run.restart_games([2]), 0)     # on its way already
            for _ in range(3):
                run._reap()
                run._fill()
            new = {j.game.appid: j for j in run.jobs}
            self.assertEqual(set(new), {1, 2, 3})
            self.assertIsNot(new[2], old[2])
            self.assertIs(new[1], old[1])


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicWindowTests(Folder):
    def test_form_and_state(self) -> None:
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here: the library cannot load
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._finish_destroy)
        root.update()
        self.assertEqual(app._tw_state.get(), app.t("tw_state_idle"))
        app.vars["tripwire_minutes"].set("5")
        app.vars["tripwire_diff_hours"].set("1,5")
        app.vars["tripwire_ignore"].set("30, 10 x")
        app.vars["tripwire_action"].set(app._tw_actions["restart"])
        app._tripwire_save()
        s = cfg.load_settings()
        self.assertEqual((s.tripwire_minutes, s.tripwire_diff_hours, s.tripwire_ignore, s.tripwire_action),
                         (30, 1.5, [10, 30], "restart"))
        self.assertEqual((app.vars["tripwire_minutes"].get(), app.vars["tripwire_ignore"].get()), ("30", "10, 30"))
        app.vars["tripwire"].set(False)
        app._tripwire_save()
        self.assertEqual(app._tw_state.get(), app.t("tw_state_off"))
        self.assertEqual(app.remote_status()["tripwire"]["state"], "off")


class EngineTests(Folder):
    def test_server_mode_watches_too(self) -> None:
        from steam_idle.headless import PLAYTIME, Engine
        engine = Engine(echo=lambda _l: None)
        notes = []
        engine.listeners.append(lambda kind, data: notes.append((kind, data)))
        engine.runners[PLAYTIME] = mock.Mock(fixed_seconds=None, **{
            "snapshot.return_value.running": [mock.Mock(appid=10, state="running"), mock.Mock(appid=20, state="starting")],
            "restart_games.return_value": 1})
        self.assertEqual(engine._tripwire_running(), [10])
        self.assertEqual(engine._tripwire_restart([10]), 1)
        engine.runners[PLAYTIME].fixed_seconds = 5
        self.assertEqual(engine._tripwire_running(), [])
        engine.tripwire._tell([tw.Finding(tw.STALL, (10,), 130)], {10: "Ten"}, engine.tripwire.options())
        self.assertEqual([k for k, _d in notes if k == "event_note"], ["event_note"])
        engine.runners.clear()
        self.assertEqual(engine.remote_status()["tripwire"]["state"], "idle")

    @unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
    def test_part_of_the_new_window(self) -> None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QWidget
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_tripwire import Tripwire
        app = QApplication.instance() or QApplication([])

        class Live(QObject):
            tripwire = Signal(object)

        s, live, win = cfg.Settings(language="de"), Live(), QWidget()
        live.engine, live.post = QtEngine(s, lambda *_a: None), lambda fn: fn()
        win.settings, win.live, win.t = s, live, Translator("de")
        part = Tripwire(mock.Mock(win=win, t=win.t))
        part.sync()
        self.assertIn("Nichts zu überwachen", part.state.text())
        live.engine.tripwire.state, live.engine.tripwire.busy = "no_key", True
        live.tripwire.emit(None)
        self.assertIn("Web-API", part.state.text())
        self.assertFalse(part.check.isEnabled())
        app.processEvents()


if __name__ == "__main__":
    unittest.main()
