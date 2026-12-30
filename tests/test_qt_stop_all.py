"""v1.9.7: "Stop everything" and "Stop everything and quit" in the Qt window, with real worker processes."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import autostart, config as cfg, stop_all as sa  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import Scheduler  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

ROOT = Path(__file__).resolve().parent.parent
CC = shutil.which("gcc") or shutil.which("cc")
ALWAYS = [{"days": list(range(7)), "start": "00:00", "end": "24:00", "modes": ["playtime"], "enabled": True}]


@unittest.skipUnless(HAVE_QT and CC and sys.platform != "win32", "needs PySide6 and a C compiler")
class QtStopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])
        cls.lib_dir = Path(tempfile.mkdtemp())
        cls.dll = str(cls.lib_dir / "fake.so")
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", cls.dll,
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    @classmethod
    def tearDownClass(cls) -> None:
        shutil.rmtree(cls.lib_dir, ignore_errors=True)

    def setUp(self) -> None:
        from steam_idle.qt_ui import stop_buttons
        from steam_idle.qt_ui.window import MainWindow
        self.tmp, old, old_cache = tempfile.mkdtemp(), cfg.DATA_DIR, cfg.CACHE_DIR
        cfg.set_data_dir(Path(self.tmp))
        cfg.set_cache_dir("")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.addCleanup(cfg.set_cache_dir, str(old_cache))
        self.addCleanup(cfg.set_data_dir, old)
        self.asked: list[str] = []
        for target, value in (("steam_idle.control.find_running", mock.Mock(return_value=None)),):
            p = mock.patch(target, value)
            p.start()
            self.addCleanup(p.stop)
        p = mock.patch.object(stop_buttons, "ask", lambda _w, text, _t="": bool(self.asked.append(text)))
        p.start()
        self.addCleanup(p.stop)
        self.s = Settings(language="en", steam_path="/nope", catalog_cache=False, check_updates=False,
                          update_mode="off", max_parallel=8)
        self.win = MainWindow(self.s, Translator("en"))
        self.engine = self.win.live.engine
        self.engine._check_steam = lambda _now: None
        self.win.show()
        self.addCleanup(self._close)
        self.assertTrue(self.pump(10, lambda: self.win.live.running))

    def _close(self) -> None:
        self.win._leaving = True
        self.win.close()
        self.win.live.stop(wait=20)
        self.pump(0.2)

    def pump(self, seconds: float, until=lambda: False) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            if until():
                return True
            time.sleep(0.02)
        return until()

    def on_engine(self, fn):
        out: list = []
        self.win.live.post(lambda: out.append(fn()))
        self.assertTrue(self.pump(10, lambda: bool(out)))
        return out[0]

    def play(self, *ids: int) -> list:
        games = [Game(i, f"g{i}") for i in ids]
        self.on_engine(lambda: self.engine._run("playtime", Scheduler(
            games, self.s, set(), log=lambda *_a: None, on_change=lambda *_a: None, dll=self.dll,
            slot_pool=self.engine.slot_pool, allow_achievements=False)))
        run = self.engine.runners["playtime"]
        self.assertTrue(self.pump(20, lambda: len(run.jobs) == len(ids)))
        return [j.process for j in run.jobs]

    def click(self, name: str) -> None:
        self.win.stopper.items[name].clicked.emit(True)

    def test_stop_everything_ends_the_games_and_keeps_the_window(self) -> None:
        games, tool = self.play(480, 570), mock.Mock()
        self.engine.stop_tools["keys"] = (tool, lambda: False)
        self.click("stop")
        self.assertTrue(self.pump(25, lambda: "playtime" not in self.engine.runners))
        bar = self.win.stopper.bar
        self.assertTrue(self.pump(5, lambda: "rest until you start" in bar.text.text()))
        self.assertTrue(all(p.poll() is not None for p in games))
        tool.assert_called_once()
        self.assertTrue(self.win.isVisible() and bar.isVisible() and bar.button.isVisible())
        self.assertEqual((autostart.resume_modes(), self.asked), ([], []))
        bar.button.click()
        self.assertTrue(self.pump(5, lambda: not bar.isVisible()))
        self.assertFalse(self.engine.hold.active)

    def test_unticked_parts_and_new_starts_do_not_count_as_stopping(self) -> None:
        games, engine = self.play(480), self.engine
        self.s.stop_all_parts = ["free"]
        self.on_engine(engine.stop_all)
        self.assertEqual(self.on_engine(lambda: (engine.stop_counts()["playtime"], engine._stop_left())), (1, 0))
        self.assertIsNone(games[0].poll())
        self.s.stop_all_parts = ["playtime"]
        self.assertEqual(self.on_engine(lambda: (engine.stop_all(), engine._stop_left())[1]), 1)       # at once, before the game has ended
        self.on_engine(lambda: engine.by_hand("playtime"))
        self.assertEqual(self.on_engine(engine._stop_left), 0)
        self.assertTrue(self.pump(25, lambda: "playtime" not in engine.runners))

    def test_schedule_stays_quiet_until_the_user_starts_something(self) -> None:
        engine = self.engine
        engine._start_wanted = lambda: None
        engine._ready = lambda: False

        def look() -> list[str]:
            engine._watcher.reset()
            engine._schedule_first, engine._next_schedule = True, 0.0
            engine._check_schedule(time.monotonic())
            return list(engine._want)

        self.on_engine(engine.stop_all)
        self.s.schedule_rules, self.s.schedule_modes = ALWAYS, {"playtime": {"auto_start": True, "outside": "stop"}}
        self.s.schedule_enabled = True
        self.assertEqual(self.on_engine(look), [])
        self.on_engine(lambda: engine.by_hand("cards"))
        self.assertFalse(engine.hold.active)
        self.assertEqual(self.on_engine(look), ["playtime"])

    def test_everything_that_starts_by_itself_asks_first(self) -> None:
        engine = self.engine
        self.on_engine(engine.stop_all)
        self.assertTrue(engine.free.rests())
        for part in sa.PARTS:
            self.assertTrue(engine._holds(part), part)
        self.on_engine(lambda: engine._pictures_tick(time.monotonic() + 60))
        self.assertTrue(engine.store_pictures.held)
        engine.steam_events.tick = mock.Mock()
        self.pump(2.5)
        engine.steam_events.tick.assert_not_called()

    def test_what_came_since_the_button_was_planned_listens_too(self) -> None:
        engine, free = self.engine, self.engine.free
        desk, look = SimpleNamespace(stop=mock.Mock(), busy="load"), mock.Mock()
        self.win.inventory.desk = desk
        self.addCleanup(setattr, self.win.inventory, "desk", None)
        self.assertEqual(engine.stop_counts()["tools"], 1)
        self.s.free_live, free.live.look_now, free.live.next_at = True, look, 0.0
        self.on_engine(engine.stop_all)
        desk.stop.assert_called_once()
        desk.busy = ""
        look.reset_mock()
        with mock.patch("steam_idle.free_live.env_disabled", return_value=False):
            self.on_engine(free.live.tick)
            look.assert_not_called()
            free.session = lambda: SimpleNamespace(is_configured=True)
            free._watch_one = mock.Mock(return_value="")
            item = SimpleNamespace(key="sub:1", dlc_of=None)
            free.filtered_out, free._playing_now = lambda _i: None, lambda: False
            free._add_finds([item])
            free._watch_one.assert_not_called()
            engine.runners["playtime"] = SimpleNamespace(restart_games=mock.Mock(return_value=1))
            self.assertEqual(engine._tripwire_restart([480]), 0)
            del engine.runners["playtime"]
            self.on_engine(engine.stop_resume)
            self.on_engine(free.live.tick)
        look.assert_called()
        with mock.patch.object(free, "_breathe"):
            free._add_finds([item])
        free._watch_one.assert_called_once()

    def test_the_lists_that_came_later_listen_too(self) -> None:
        """v3.3.2: the 100 % list and the paid prices; and the card watch when nothing rests afterwards."""
        engine = self.engine
        for desk in (engine.perfect, engine.paid):
            desk.stop = mock.Mock()
            self.addCleanup(delattr, desk, "stop")
        before = engine.stop_counts()["events"]
        engine.paid._thread = threading.current_thread()
        self.assertEqual(engine.stop_counts()["events"], before + 1)
        engine.paid._thread = None
        with mock.patch.object(engine, "stop_cards_by_hand") as by_hand:
            self.on_engine(engine.stop_all)
            by_hand.assert_not_called()                 # the automatic starts rest anyway
            self.s.stop_all_hold = "none"
            self.on_engine(engine.stop_all)
            by_hand.assert_called_once()
        for desk in (engine.perfect, engine.paid):
            self.assertEqual(desk.stop.call_count, 2)

    def test_what_asks_steam_about_the_library_listens_too(self) -> None:
        """v3.4.8: the games that can no longer be bought were neither counted nor stopped, and began again by themselves."""
        engine = self.engine
        desks = engine.gone, engine.trophies, engine.addons, engine.players
        for desk in desks:
            desk.stop, desk.tick = mock.Mock(), mock.Mock()
            self.addCleanup(delattr, desk, "stop")
            self.addCleanup(delattr, desk, "tick")
        self.assertTrue(self.pump(5, lambda: all(desk.tick.called for desk in desks)))
        before = engine.stop_counts()["scans"]
        engine.gone._thread, engine.gone._asking = threading.current_thread(), True
        self.assertEqual(engine.stop_counts()["scans"], before + 1)
        self.assertTrue(engine._account_unfinished())
        engine.gone._thread = None
        engine.addons._thread, engine.addons._asking = threading.current_thread(), True
        self.assertEqual(engine.stop_counts()["scans"], before + 1)
        self.assertTrue(engine._account_unfinished())
        engine.addons._thread = None
        engine.players._thread = threading.current_thread()                 # v3.5.2
        self.assertEqual(engine.stop_counts()["scans"], before + 1)
        self.assertTrue(engine._account_unfinished())
        engine.players._thread = None
        self.on_engine(engine.stop_all)
        for desk in desks:
            desk.stop.assert_called_once()
            desk.tick.reset_mock()
        self.pump(2.5)
        for desk in desks:
            desk.tick.assert_not_called()
        self.on_engine(engine.stop_resume)
        self.assertTrue(self.pump(5, lambda: all(desk.tick.called for desk in desks)))
        with mock.patch.object(engine.net, "tick"), mock.patch.object(engine.net, "offline", True):
            self.pump(1.5)
            for desk in desks:
                desk.tick.reset_mock()
            self.pump(2.5)
            for desk in desks:
                desk.tick.assert_not_called()

    def test_remote_action_and_rest_in_the_next_version(self) -> None:
        engine = self.engine
        self.assertTrue(self.on_engine(lambda: engine.remote_action("stop_all", {}))["ok"])
        note = engine.stop_note()
        self.on_engine(engine.stop_resume)
        self.assertIsNone(engine.stop_note())
        baton = SimpleNamespace(jobs=[], modes=[], extra={"stop_hold": note}, jobs_for=lambda _m: [])
        self.on_engine(lambda: engine.take_over(baton))
        self.assertTrue(engine._holds("cards"))

    def test_quit_ends_games_and_program_and_remembers_what_ran(self) -> None:
        games = self.play(480, 570)
        server, client = [True], SimpleNamespace(kind="server", call=mock.Mock(side_effect=lambda *_a: server.clear()))
        with mock.patch("steam_idle.control.find_running", lambda: client if server else None):
            self.click("quit")
            self.assertFalse(self.win.close())              # the X does not interfere
            self.assertTrue(self.pump(40, lambda: not self.win.isVisible()))
        self.assertFalse(self.win.live.running)
        self.assertTrue(all(p.poll() is not None for p in games))
        client.call.assert_called_once_with("quit")
        self.assertEqual((autostart.resume_modes(), self.asked), (["playtime"], []))

    def test_quit_without_carrying_on_next_time(self) -> None:
        self.s.stop_quit_resume = False
        self.play(480)
        self.click("quit")
        self.assertTrue(self.pump(40, lambda: not self.win.isVisible()))
        self.assertEqual(autostart.resume_modes(), [])

    def test_quit_right_now_does_not_wait(self) -> None:
        games = self.play(480)
        run = self.engine.runners["playtime"]
        run.ask_stop = lambda: None
        run.stop = lambda wait=15.0: time.sleep(3)          # a run that does not listen
        self.click("quit")
        self.pump(0.5)
        self.assertTrue(self.win.isVisible())
        self.win.stopper._dialog.yesButton.click()
        self.assertTrue(self.pump(3, lambda: not self.win.isVisible()))
        games[0].wait(5)

    def test_asks_only_when_wanted_and_no_means_no(self) -> None:
        self.s.stop_all_ask = self.s.stop_quit_ask = "always"
        self.click("stop")
        self.click("quit")
        self.pump(0.5)
        self.assertEqual(len(self.asked), 2)
        self.assertIn("nothing", self.asked[0])
        self.assertFalse(self.engine.hold.active or self.engine.stop_quitting)

    def test_buttons_follow_the_option_and_the_menu_has_both(self) -> None:
        items = self.win.stopper.items
        self.win.set_option("stop_all_buttons", "stop")
        self.assertEqual([n for n, w in items.items() if not w.isHidden()], ["stop"])
        self.win.set_option("stop_all_buttons", "none")
        self.assertTrue(all(w.isHidden() for w in items.values()))
        self.assertEqual([a for _t, a in self.win.background.menu_spec()][-2:], ["stop_all", "stop_all_quit"])
        self.win.background.act("stop_all")
        self.assertTrue(self.pump(5, lambda: self.engine.hold.active))


@unittest.skipUnless(HAVE_QT, "needs PySide6")
class EndServerModeTest(unittest.TestCase):
    def test_yes_ends_the_running_server_mode(self) -> None:
        """v2.0.2: the name was missing in window.py, so the window only claimed that it had ended."""
        from steam_idle import control
        from steam_idle.qt_ui import window
        client = mock.Mock(kind=control.KIND_SERVER)
        win = mock.Mock(t=Translator("en"))
        win.isMinimized.return_value = False
        with mock.patch.object(window, "ask", return_value=True), \
                mock.patch.object(window, "in_background", lambda _o, work, done: done(work())), \
                mock.patch.object(control, "find_running", return_value=None):
            window.MainWindow._other_program(win, client)
        client.call.assert_called_once_with("quit")


if __name__ == "__main__":
    unittest.main()
