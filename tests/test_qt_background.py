"""Icon next to the clock, closing, window memory, autostart and updates of the Qt window."""
import atexit
import gc
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import (__version__, autostart, changelog, config as cfg, engine_lifecycle, handoff, other_device, safe_store,  # noqa: E402
                        update_auto, update_tools, updater, window_memory)
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402
from steam_idle.scheduler import SteamSlotPool  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
    from PySide6.QtCore import QRect
    from PySide6.QtWidgets import QLabel
except ImportError:
    HAVE_QT = False


class Runner:
    """A run that only remembers what was done to it."""
    def __init__(self, mode, games=2, fixed=None):
        self.mode, self.fixed_seconds, self.adopted, self.started = mode, fixed, [], False
        self.games = [SimpleNamespace(name=f"Game {i}") for i in range(games)]

    def snapshot(self): return SimpleNamespace(running=self.games)
    def detach_for_handoff(self): return [job(self.mode, 10 + i) for i in range(len(self.games))]

    def adopt(self, jobs):
        self.adopted = list(jobs)
        return [SimpleNamespace(name=j.name) for j in jobs]


def job(mode, appid):
    return handoff.HandoffJob(mode=mode, appid=appid, name=f"Game {appid}", pid=1, created="x", stop_file="s",
                              seconds=0.0, started_wall=0.0)


class Base:
    """Only what the mixin uses of the engine."""
    def __init__(self, **options):
        self.settings, self.t = Settings(language="en", **options), Translator("en")
        self.runners, self._want, self.lines, self.control, self.stopped = {}, [], [], None, False
        self.slot_pool = SteamSlotPool()
        self.phones = None
        self.free = SimpleNamespace(baton=lambda: None, carry_on=mock.Mock(return_value=""))
        folder = tempfile.mkdtemp(prefix="steam_idle_")
        atexit.register(shutil.rmtree, folder, True)
        self._other_prober = SimpleNamespace(memory=other_device.OwnMemory(path=lambda: Path(folder) / "own_games.json"))

    def log(self, text, _level=""): self.lines.append(text)
    def request_stop(self): self.stopped = True
    def post(self, fn): fn()
    def _run(self, mode, runner): self.runners[mode] = runner
    def _stop_mode(self, mode, forget=True): self._want = [m for m in self._want if m != mode]


class Engine(engine_lifecycle.LifecycleMixin, Base):
    def __init__(self, **options):
        super().__init__(**options)
        self.phone_relay = None
        self._lifecycle_init()


class LifecycleTest(unittest.TestCase):
    def test_games_move_to_the_new_version(self):
        old = Engine()
        old.runners = {"playtime": Runner("idle"), "achievements": Runner("achievements", 1)}
        old._want = []
        self.assertEqual(old.running_games(), 3)
        jobs, modes = old.hand_over()
        self.assertEqual((len(jobs), sorted(modes)), (3, ["achievements", "playtime"]))
        self.assertTrue(old.stopped)
        self.assertEqual(old.runners, {})           # so closing does not stop them
        # Steam goes on showing them for a while: the next program must know that they are not another device
        self.assertEqual(other_device.OwnMemory(path=old._other_prober.memory._path).current(), {j.appid for j in jobs})

        new = Engine()
        with mock.patch.object(handoff, "same_process", lambda _pid, _c: True), \
                mock.patch.object(handoff, "claim_worker", return_value=True) as claim:
            new.take_over(handoff.Handoff("python", 1, time.time(), "1.5.7", jobs, modes))
        self.assertEqual(claim.call_count, 3)
        self.assertEqual(new._other_prober.memory.current(), {j.appid for j in jobs})
        self.assertEqual(sorted(new._want), ["achievements", "playtime"])
        run = Runner("idle")
        new._run("playtime", run)
        self.assertEqual([j.appid for j in run.adopted], [10, 11])
        self.assertIn("2", new.lines[-1])
        again = Runner("idle")
        new._run("playtime", again)                 # the baton is passed only once
        self.assertEqual(again.adopted, [])

    def test_free_packages_move_to_the_new_version(self):
        old, new = Engine(), Engine()
        note = handoff.free_note({"until": time.time() + 600, "reason": "limit"}, 4)
        old.free.baton = lambda: note
        old.hand_over()
        extra = update_tools.window_extra("tray", "free", True, old.free_left)
        new.take_over(handoff.Handoff("python", 1, time.time(), "1.8.0", [], [], extra))
        new.free.carry_on.assert_called_once_with(note)
        other = Engine()
        other.hand_over()                           # nothing was running
        self.assertNotIn("free", update_tools.window_extra("tray", "free", True, other.free_left))

    def test_games_are_shown_until_their_run_begins(self):
        e = Engine()
        jobs = [job("idle", 10), job("idle", 11), job("achievements", 12)]
        with mock.patch.object(handoff, "same_process", lambda _pid, _c: True), \
                mock.patch.object(handoff, "claim_worker", return_value=True):
            e.take_over(handoff.Handoff("python", 1, time.time(), "1.5.7", jobs, ["playtime", "achievements"]))
        self.assertEqual((e._handed_over("playtime"), e._handed_over("achievements")), (2, 1))
        self.assertEqual(e.slot_pool.counts(), (3, {"idle": 2, "achievements": 1}))     # nobody else gets their places
        e._run("playtime", Runner("idle"))
        self.assertEqual((e._handed_over("playtime"), e._handed_over("achievements")), (0, 1))

    def test_stop_before_the_run_begins_ends_the_kept_games(self):
        e = Engine()
        folder = Path(tempfile.mkdtemp(prefix="steam_idle_"))
        self.addCleanup(shutil.rmtree, folder, True)
        kept, other = job("idle", 10), job("achievements", 12)
        kept.stop_file, other.stop_file = str(folder / "stop_10"), str(folder / "stop_12")
        with mock.patch.object(handoff, "same_process", lambda _pid, _c: True), \
                mock.patch.object(handoff, "claim_worker", return_value=True):
            e.take_over(handoff.Handoff("python", 1, time.time(), "1.5.7", [kept, other], ["playtime", "achievements"]))
        e._stop_mode("playtime")
        self.assertTrue((folder / "stop_10").exists())
        self.assertFalse((folder / "stop_12").exists())
        self.assertEqual((e._handed_over("playtime"), e._want), (0, ["achievements"]))
        run = Runner("idle")
        e._run("playtime", run)
        self.assertEqual(run.adopted, [])

    def test_a_test_run_stays_and_stops(self):
        e = Engine()
        e.runners = {"playtime": Runner("idle", fixed=120)}
        e._want = ["achievements"]                  # was about to start: starts in the new version
        self.assertEqual(e.running_games(), 0)
        self.assertEqual(e.hand_over(), ([], ["achievements"]))
        self.assertIn("playtime", e.runners)

    def test_autostart_waits_for_steam(self):
        e = Engine(autostart_delay=60)
        steam = mock.patch.object(engine_lifecycle, "steam_is_running", return_value=False).start()
        self.addCleanup(mock.patch.stopall)
        mock.patch.object(engine_lifecycle.autostart, "resume_modes", lambda: ["playtime", "free"]).start()
        e.resume_after_sign_in()
        now = e._resume_since
        e._lifecycle_tick(now + 1)
        self.assertEqual(e._want, [])
        steam.return_value = True
        e._lifecycle_tick(now + 10)
        e._lifecycle_tick(now + 60)
        self.assertEqual(e._want, [])               # Steam was seen, now the chosen delay
        e._lifecycle_tick(now + 75)
        self.assertEqual(e._want, ["playtime"])
        e._lifecycle_tick(now + 90)
        self.assertEqual(e._want, ["playtime"])

        off = Engine(autostart_resume=False)
        off.resume_after_sign_in()
        self.assertEqual(off._resume, [])

    def test_autostart_gives_up_without_steam(self):
        e = Engine()
        with mock.patch.object(engine_lifecycle, "steam_is_running", return_value=False), \
                mock.patch.object(engine_lifecycle.autostart, "resume_modes", lambda: ["playtime"]):
            e.resume_after_sign_in()
            e._lifecycle_tick(e._resume_since + 100_000)
        self.assertEqual((e._resume, e._want), ([], []))
        self.assertEqual(e.lines[-1], e.t("autostart_no_steam"))

    def test_control_line_follows_the_option(self):
        e = Engine(cli_enabled=True)
        server = mock.Mock()
        with mock.patch.object(engine_lifecycle.control, "ControlServer", return_value=server):
            e._control_sync()
            self.assertIsNone(e.control)            # another program may still answer
            e.allow_control()
            self.assertIs(e.control, server)
            e.settings.cli_enabled = False
            e._control_sync()
        server.stop.assert_called_once()
        self.assertIsNone(e.control)


class UpdateToolsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        mock.patch.object(cfg, "DATA_DIR", self.dir).start()
        self.addCleanup(mock.patch.stopall)

    def test_baton_goes_from_one_version_to_the_next(self):
        update_tools.save_baton([job("idle", 10)], ["playtime"])
        time.sleep(0.11)                            # its time is rounded to a tenth of a second
        self.assertEqual(update_tools.after_update([], Settings()), (False, None))      # a normal start
        updated, baton = update_tools.after_update(["--after-update", "1"], Settings())
        self.assertTrue(updated)
        self.assertEqual((baton.modes, baton.jobs[0].appid), (["playtime"], 10))
        self.assertEqual(update_tools.after_update(["--after-update", "1"], Settings()), (True, None))  # read once

    def test_old_portable_is_deleted_only_beside_the_program(self):
        folder = self.dir / "Program"
        folder.mkdir()
        old = self.dir / "SteamIdleAutomation-Python-Portable.exe"
        other = folder / "SteamIdleAutomation-Python-Portable.exe"
        for f in (old, other):
            f.write_bytes(b"x")
        with mock.patch.object(sys, "executable", str(folder / "app.exe")):
            for f in (old, other):
                update_tools._remember_old_portable(f)
            self.assertFalse(update_tools.sweep_old_portables())
        self.assertFalse(old.exists())
        self.assertTrue(other.exists())
        self.assertFalse(os.path.exists(safe_store.inside(self.dir, update_tools._leftover_file().name)))


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class WindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import background, updates, version_back, window as qw
        self.bg, self.up = background, updates
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.said, self.asked, self.answer = [], [], True

        def ask(_win, text, _title=""):
            self.asked.append(text)
            return self.answer

        def at_once(_owner, work, done):
            try:
                value = work()
            except Exception as exc:  # noqa: BLE001
                value = exc
            done(value)

        for target, name, value in (
                (qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                (cfg, "WINDOW_FILE", self.dir / "window_python.json"), (cfg, "DATA_DIR", self.dir),
                (cfg, "CONFIG_FILE", self.dir / "config.json"),
                (background.Background, "possible", staticmethod(lambda: self.tray)), (qw, "ask", ask),
                (background, "ask", ask), (updates, "ask", ask), (updates, "in_background", at_once),
                (updates, "tell", lambda _w, text, **_k: self.said.append(text)),
                (version_back, "in_background", at_once),
                (version_back, "tell", lambda _w, text, **_k: self.said.append(text)),
                (changelog, "keep_in_background", lambda *_a: None),      # a thread with a download: Python may tidy up windows in it
                (updater, "fetch_releases", lambda: [])):
            mock.patch.object(target, name, value).start()
        self.addCleanup(mock.patch.stopall)
        self.tray = True
        self.s = Settings(language="en", tray_hint_shown=True, qt_update_card=False)
        self.windows = []
        self.win = self.new_window()
        self.win.show()

    def new_window(self):
        from steam_idle.qt_ui import window as qw
        win = qw.MainWindow(self.s, Translator("en"))
        win.live.post = lambda fn: fn()             # no engine thread: at once
        win.live.engine.log = self.said.append
        self.windows.append(win)
        return win

    def tearDown(self):
        for win in self.windows:
            win._leaving = True
            win.close()
            win.deleteLater()
        self.spin()
        self.windows, self.win = [], None
        gc.collect()        # here, in Qt's thread: collected by a background thread, a dead window crashes Windows

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    # -- icon and closing -----------------------------------------------------------------------
    def test_icon_is_there_as_long_as_the_program_runs(self):
        b = self.win.background
        self.tray = False                           # signed in, but the taskbar is not there yet
        b.sync()
        self.assertIsNone(b.icon)
        self.assertTrue(b._retry.isActive())
        self.tray = True
        b._retry.timeout.emit()
        self.assertIsNotNone(b.icon)
        self.assertFalse(b._retry.isActive())
        b.hide_window()
        b.show_window()
        self.assertIsNotNone(b.icon)
        self.win.set_option("tray_always", False)
        self.assertIsNone(b.icon)

    def test_the_place_in_the_taskbar_is_kept(self):
        """v2.7.0: the switch in the taskbar settings is remembered and put back, a renamed file stays silent."""
        from steam_idle import tray_places
        with mock.patch.object(tray_places, "tidy", return_value=(True, False)) as tidy:
            b = self.win.background
            b.sync()
            tidy.assert_called_with(False, True)
            self.assertTrue(self.s.tray_shown and b._place.isActive())
            tidy.return_value = (True, True)
            with mock.patch.object(b.icon, "hide") as hide, mock.patch.object(b.icon, "show") as show:
                b.check_place()
            self.assertEqual((hide.call_count, show.call_count), (1, 1))
            tidy.return_value = (None, False)
            b.check_place()
            self.assertTrue(self.s.tray_shown)
            tidy.return_value = (False, False)          # switched off by hand
            b.check_place()
            self.assertFalse(self.s.tray_shown)
            b.remove_icon()
            self.assertFalse(b._place.isActive())

    def test_x_hides_next_to_the_clock_and_comes_back(self):
        self.s.tray_always = False
        b, gone = self.win.background, []
        self.win.left.connect(lambda: gone.append(1))
        self.assertIsNone(b.icon)
        self.win.set_option("close_action", "tray")
        self.assertIsNotNone(b.icon)
        self.win.close()
        self.assertTrue(b.hidden and not self.win.isVisible())
        self.assertEqual(gone, [])
        b.act("open")
        self.assertTrue(self.win.isVisible() and not b.hidden)
        self.win.set_option("close_action", "quit")
        self.assertIsNone(b.icon)
        self.win.close()
        self.assertEqual(gone, [1])

    def test_without_a_tray_the_window_is_minimized(self):
        self.tray = False
        self.s.close_action = "tray"
        self.win.close()
        self.assertTrue(self.win.isMinimized())
        self.assertFalse(self.win.background.hidden)

    def test_question_can_be_remembered(self):
        def pick(action, remember):
            def run(dialog):
                dialog.remember.setChecked(remember)
                dialog.action = action
                return bool(action)
            return mock.patch.object(self.bg.CloseDialog, "exec", run)

        with pick("", True):
            self.win.close()
            self.assertTrue(self.win.isVisible())
        with pick("tray", False):
            self.win.close()
        self.assertEqual((self.s.close_action, self.win.background.hidden), ("ask", True))
        self.win.background.show_window()
        with pick("quit", True):
            self.assertEqual(self.win.background.closing(), "quit")
        self.assertEqual(self.s.close_action, "quit")

    def test_quit_asks_only_while_something_runs(self):
        self.s.close_action = "tray"
        self.win.close()
        with mock.patch.object(self.win.live, "busy", lambda: True):
            self.answer = False
            self.win.background.act("quit")
            self.assertTrue(self.win.isVisible())
            self.answer = True
            self.win.background.act("quit")
        self.assertEqual(len(self.asked), 2)
        self.assertFalse(self.win.isVisible())

    def test_menu_and_overview_follow_the_status(self):
        b = self.win.background
        self.assertIn(("Start Playtime", "playtime_start"), b.menu_spec())
        self.s.close_action = "tray"
        b.sync()
        b._got_status({"playtime": {"running": True, "done": 1, "total": 4, "active": 2, "slots": 5, "fraction": 0.25}})
        spec = b.menu_spec()
        self.assertIn(("Stop Playtime", "playtime_stop"), spec)
        self.assertIn(("Start Achievements …", "achievements_start"), spec)
        b.toggle_panel()
        self.assertTrue(b.panel.isVisible())
        self.assertIn("2/5", b.panel.cards[0].detail.text())
        b.toggle_panel()
        b.toggle_panel()                            # the same click must not open it again
        self.assertFalse(b.panel.isVisible())

    def test_achievements_never_start_without_a_yes(self):
        self.answer, started = False, []
        self.win.live.start_mode = started.append
        self.win.background.act("achievements_start")
        self.assertEqual(started, [])
        self.answer = True
        self.win.background.act("achievements_start")
        self.assertEqual(started, ["achievements"])

    # -- place on the screen ---------------------------------------------------------------------
    def test_window_comes_back_where_it_was(self):
        self.win.setGeometry(40, 30, 1000, 640)
        self.spin()
        size = self.win.width(), self.win.height()  # Windows needs a few pixels more for its content
        self.win.background.save_window()
        win, steps = self.win, [("set", self.win.geometry().getRect(), self.win.normalGeometry().getRect())]
        for _start in range(3):                     # it must not grow a little with every start
            saved = window_memory.load(self.bg.window_file())
            steps.append(("saved", saved.x, saved.y, saved.w, saved.h))
            win.hide()
            win = self.new_window()
            win.background.restore_window()
            steps.append(("restored", win.geometry().getRect(), win.normalGeometry().getRect()))
            win.show()
            self.spin()
            steps.append(("shown", win.geometry().getRect(), win.normalGeometry().getRect()))
            win.background.save_window()
        self.assertEqual((win.width(), win.height()), size, steps)
        self.s.remember_window = False
        third = self.new_window()
        third.background.restore_window()
        self.assertEqual(third.width(), min(1360, third.screen().availableSize().width()))

    def test_full_screen_shows_its_way_out(self):
        boxes, bg = self.win.title_buttons, self.win.background
        self.win.setGeometry(40, 30, 1000, 640)
        self.spin()
        size = self.win.width(), self.win.height()      # Windows needs a few pixels more for its content
        self.assertTrue(boxes.leave.isHidden())
        bg.full.toggle("F11")
        self.spin(0.3)
        self.assertFalse(boxes.leave.isHidden())
        self.assertIn("full_leave", [action for _text, action in bg.menu_spec()])
        bg.save_window()
        saved = window_memory.load(self.bg.window_file())
        self.assertEqual((saved.state, saved.w, saved.h), ("fullscreen", *size))
        boxes.leave.click()
        self.spin(0.3)
        self.assertEqual((self.win.isFullScreen(), self.win.width(), self.win.height()), (False, *size))
        self.assertTrue(boxes.leave.isHidden())
        self.assertNotIn("full_leave", [action for _text, action in bg.menu_spec()])

    def test_second_start_brings_this_window_to_the_front(self):
        bg, told = self.win.background, []
        with mock.patch.object(self.bg, "tell", lambda _w, text, **_k: told.append(text)):
            self.assertTrue(bg.hide_window())
            bg.second_start(__version__, True)          # signing in: stays where it is
            self.assertTrue(bg.hidden)
            bg.second_start(__version__, False)
            self.assertTrue(self.win.isVisible())
            bg.full.toggle("F11")
            self.spin(0.3)
            bg.second_start("99.0.0", False)
            self.spin(0.3)
        self.assertFalse(self.win.isFullScreen())
        self.assertEqual(len(told), 2)
        self.assertIn("99.0.0", told[1])

    def test_maximized_window_returns_to_its_monitor(self):
        bg, rect = self.win.background, QRect(3000, 100, 900, 600)
        far = SimpleNamespace(geometry=lambda: QRect(2560, 0, 1920, 1080), name=lambda: "second")
        self.win.showMaximized()
        with mock.patch.object(self.bg.QGuiApplication, "screenAt", return_value=far), \
                mock.patch.object(self.win, "setGeometry") as move:
            bg._wanted = (rect, self.win.windowState())
            bg.check_monitor()
            move.assert_called_once_with(rect)
            bg.check_monitor()                      # only once after the start
            move.assert_called_once()
        self.assertTrue(self.win.isMaximized())

    def test_kept_games_are_on_the_overview(self):
        engine, page = self.win.live.engine, self.win.overview
        engine._kept = {"playtime": 3}
        page.on_snapshot(engine.snapshot("playtime"))
        self.assertIn(self.win.t("takeover_row", count=3), page.state_label.text())
        self.assertIn("3 /", page.card_running.value.text())
        self.assertTrue(page.run_buttons["playtime"].on)
        self.assertFalse(page.test_btn.isEnabled())
        self.assertTrue(engine.remote_status()["playtime"]["running"])

    # -- autostart ------------------------------------------------------------------------------------
    def test_autostart_begins_hidden(self):
        self.s.close_action = "tray"
        win = self.new_window()
        with mock.patch.object(win.live.engine, "resume_after_sign_in") as resume:
            win.start([autostart.FLAG])
            resume.assert_called_once()
        self.assertTrue(win.background.hidden)
        win = self.new_window()
        win.start([])
        self.assertTrue(win.isVisible())

    # -- updates ------------------------------------------------------------------------------------------
    def info(self, version="9.9.9"):
        return updater.ReleaseInfo(version=version, page_url="https://x", notes="# New", assets={}, digests={})

    def test_update_is_loaded_and_changed_to(self):
        u, info, file = self.win.updates, self.info(), self.dir / "x-Update.zip"
        file.write_bytes(b"zip")
        launched = []
        with mock.patch.object(update_tools, "look", lambda *_a: updater.Look(info)), \
                mock.patch.object(update_tools, "swap_file", lambda _i: ("x-Update.zip", "https://x")), \
                mock.patch.object(updater, "download", lambda *_a, **_k: file), \
                mock.patch.object(update_tools, "install", lambda *_a: Path("new.exe")), \
                mock.patch.object(self.up.self_update, "launch", launched.append):
            u.check()
            self.assertEqual(u.ready, file)         # loaded in the background, nothing else happens
            self.assertIsNotNone(u.bar)
            self.assertNotIn(self.up.ROUTE, self.win.navigationInterface.panel.items)
            self.s.qt_title_update = False          # v2.3.5: the entry stands in for the box in the title bar
            u.changed.emit()
            self.assertIn(self.up.ROUTE, self.win.navigationInterface.panel.items)
            self.win.live.engine.runners = {"playtime": Runner("idle")}
            u.now(info)
            self.spin()
            self.win.live.engine.runners = {}
            self.assertFalse(self.win.isVisible())
            self.assertEqual(launched, [])          # only once this program has ended
            u.finish()
        self.assertEqual(launched[0][:2], ["new.exe", "--after-update"])
        self.assertEqual(self.asked, [])
        baton = handoff.load_app_handoff(handoff.app_handoff_file(self.dir, "python"), "python")
        self.assertEqual((len(baton.jobs), baton.modes), (2, ["playtime"]))

    def auto_update(self, **options):
        """A window at the level "install by itself" with a loaded version."""
        for key, value in {"update_mode": "auto", "update_install_when": "now", **options}.items():
            setattr(self.s, key, value)
        u, file = self.win.updates, self.dir / "x-Update.zip"
        file.write_bytes(b"zip")
        self.now = time.time()
        u.auto = update_auto.Auto(self.dir, clock=lambda: self.now)
        u.watch.looked(update_tools.options(self.s))
        for target, name, value in ((update_tools, "swap_file", lambda _i: (file.name, "https://x")),
                                    (update_tools, "installs_alone", lambda: self.alone),
                                    (updater, "download", lambda *_a, **_k: file),
                                    (update_tools, "look", lambda *_a: updater.Look(self.info()))):
            mock.patch.object(target, name, value).start()
        self.alone = True
        return u

    def test_update_by_itself_with_notice_and_way_out(self):
        u = self.auto_update()
        u.check()
        self.assertIsNone(u.bar)                    # nothing to do for anybody
        u._auto_tick()
        self.assertIn("9.9.9", u.count_bar.contentLabel.text())
        dialog = self.up.QDialog(self.win)          # a question is open: not now
        dialog.show()
        u._auto_tick()
        self.spin()
        self.assertIsNone(u.count_bar)
        dialog.close()
        dialog.deleteLater()
        self.spin()
        u._auto_tick()
        u.later()
        u._auto_tick()
        self.assertEqual(u.auto.reason, "later")
        self.now += 4 * 3600
        u._auto_tick()
        self.now += 30
        self.win.live.engine.runners = {"playtime": Runner("idle")}
        self.win.background.hide_window()
        launched = []
        with mock.patch.object(update_tools, "install", lambda _p, _i, quietly: Path("new.exe")), \
                mock.patch.object(self.win.live, "tied_up", lambda: False), \
                mock.patch.object(self.win.live, "playing", lambda: 2), \
                mock.patch.object(self.up.self_update, "launch", launched.append):
            u._auto_tick()
            self.spin()
            self.win.live.engine.runners = {}
            u.finish()
        self.assertEqual(len(launched), 1)
        self.assertEqual(self.asked, [])
        baton = handoff.load_app_handoff(update_tools.baton_file(), "python")
        self.assertEqual((baton.extra["auto"], baton.extra["window"], baton.modes), (True, "tray", ["playtime"]))

    def test_failed_update_by_itself_is_not_repeated(self):
        u = self.auto_update(update_countdown_seconds=0)
        u.check()
        with mock.patch.object(update_tools, "install", side_effect=OSError("locked")) as install:
            u._auto_tick()
            u._auto_tick()
        install.assert_called_once()
        self.assertTrue(any("locked" in str(x) for x in self.said))
        self.assertFalse(u.busy)
        self.assertEqual(u.auto.reason, "tried")

    def test_locked_program_folder_is_told_once(self):
        u = self.auto_update()
        self.alone = False
        u.check()
        self.assertIsNotNone(u.bar)
        with mock.patch.object(update_tools, "install") as install:
            u._auto_tick()
        install.assert_not_called()

    def test_new_version_stands_where_the_old_one_stood(self):
        update_tools.save_baton([], [], update_tools.window_extra("tray", "", True))
        old = handoff.load_app_handoff(update_tools.baton_file(), "python")
        old.version_from = "0.3.8"
        win = self.new_window()
        with mock.patch.object(update_tools, "after_update", lambda *_a: (True, old)), \
                mock.patch.object(win.live.engine, "take_over"), \
                mock.patch.object(win.updates, "tell_installed") as tell:
            win.start(["--after-update", "1"])
            self.assertTrue(win.background.hidden)
            end = time.monotonic() + 5
            while not tell.called and time.monotonic() < end:
                self.app.processEvents()
        tell.assert_called_once_with("0.3.8")

    def test_a_setup_gets_the_files_while_the_games_run_on(self):
        """v1.7.3: the window goes, the hand-over stays, and the program starts again when the Setup is done."""
        from steam_idle import self_update, setup_live

        u, folder = self.win.updates, self.dir / "app"
        folder.mkdir()
        signs, pid = setup_live.FileSigns(folder), os.getpid()
        u.setup = setup_live.SetupLive(self_update.CopyInfo(self_update.KIND_FOLDER, folder / "program", folder), signs)
        u._look_for_setup()
        self.assertTrue((signs.dir / f"Live-{pid}").exists())
        signs.request_file.write_text(json.dumps({"pid": pid, "token": "abcd1234", "v": 1}), encoding="utf-8")
        u.swapping = True                           # an update of its own is under way: the Setup asks as before
        u._look_for_setup()
        self.assertFalse((signs.dir / f"Heard-{pid}-abcd1234").exists())
        self.assertTrue(self.win.isVisible())
        u.swapping = False
        signs.request_file.write_text(json.dumps({"pid": pid, "token": "efgh5678", "v": 1}), encoding="utf-8")
        self.win.live.engine.runners = {"playtime": Runner("idle")}
        u._look_for_setup()
        self.spin()
        self.win.live.engine.runners = {}
        self.assertFalse(self.win.isVisible())
        self.assertEqual(self.asked, [])
        signs.request_file.unlink()                 # the Setup is done
        started = []
        with mock.patch.object(u.setup, "start_again", lambda: started.append(1)):
            u.finish()
        self.assertEqual(started, [1])
        self.assertFalse(signs.dir.exists())
        baton = handoff.load_app_handoff(update_tools.baton_file(), "python")
        self.assertEqual((len(baton.jobs), baton.modes), (2, ["playtime"]))

    def test_failed_update_changes_nothing(self):
        u, info = self.win.updates, self.info()
        file = self.dir / "x-Update.zip"
        file.write_bytes(b"zip")
        u.found, u.ready = info, file
        with mock.patch.object(update_tools, "swap_file", lambda _i: ("x-Update.zip", "https://x")), \
                mock.patch.object(update_tools, "install", side_effect=OSError("locked")):
            u.now(info)
        self.assertIn("locked", self.said[-1])
        self.assertFalse(u.busy)
        self.assertTrue(self.win.isVisible())

    def test_going_back_to_an_older_version(self):
        """v2.2.0: warn, copy, load, swap, switch the automatic updates off, hand over, restart."""
        from steam_idle import version_back
        from steam_idle.qt_ui import version_back as page

        u, old = self.win.updates, self.info("0.3.8")
        self.s.update_mode = "auto"
        view, launched, told = SimpleNamespace(say=mock.Mock()), [], []
        with mock.patch.object(version_back, "find", return_value=old), \
                mock.patch.object(update_tools, "swap_file", lambda _i: ("x-Update.zip", "https://x")), \
                mock.patch.object(page, "Warning10", lambda _w, version, lines: told.append((version, lines)) or mock.Mock(
                    exec=lambda: answer)), \
                mock.patch.object(version_back, "carry_out", return_value=Path("old.exe")) as work, \
                mock.patch.object(self.up.self_update, "launch", launched.append):
            answer = False
            u.go_back("0.3.8", view)
            work.assert_not_called()                # cancelled: nothing happens
            self.assertFalse(u.busy or u.swapping)
            answer = True
            work.side_effect = version_back.BackupFailed("disk full")
            u.go_back("0.3.8", view)
            self.assertIn("nothing was changed", self.said[-1])
            self.assertFalse(u.busy or u.swapping)
            self.assertEqual(self.s.update_mode, "auto")
            work.side_effect = None
            u.go_back("0.3.8", view)
            self.spin()
            u.finish()
        self.assertEqual(launched[0][:2], ["old.exe", "--after-update"])
        self.assertEqual(told[0][0], "0.3.8")
        saved = safe_store.read_json(cfg.CONFIG_FILE)
        self.assertEqual((saved["update_mode"], saved["update_auto_download"], saved["check_updates"]), ("off", False, True))
        self.assertTrue(version_back.come_back(cfg.DATA_DIR))
        self.assertEqual(safe_store.read_json(cfg.CONFIG_FILE)["update_mode"], "auto")

    def test_an_old_version_without_a_file_opens_its_page(self):
        from steam_idle import version_back
        from steam_idle.qt_ui import version_back as page

        view = SimpleNamespace(say=mock.Mock())
        with mock.patch.object(version_back, "find", return_value=self.info("0.3.8")), \
                mock.patch.object(update_tools, "swap_file", lambda _i: None), \
                mock.patch.object(page, "Warning10", lambda *_a: mock.Mock(exec=lambda: True)), \
                mock.patch.object(page.webbrowser, "open") as opened:
            self.win.updates.go_back("0.3.8", view)
        opened.assert_called_once_with("https://x")
        self.assertTrue(list((cfg.DATA_DIR / version_back.BACKUPS).iterdir()))
        self.assertFalse(self.win.updates.busy or self.win.updates.swapping)

    def test_check_by_hand_always_answers(self):
        u = self.win.updates
        with mock.patch.object(update_tools, "look", lambda *_a: updater.Look()):
            u.check()
            self.assertEqual(self.said, [])
            u.check(manual=True)
        self.assertIn("newest", self.said[-1])
        with mock.patch.object(update_tools, "look", side_effect=OSError("offline")):
            u.check(manual=True)
        self.assertIn("offline", self.said[-1])

    def test_dialog_without_a_fitting_file_offers_the_page(self):
        with mock.patch.object(changelog, "read", side_effect=OSError("offline")):
            dialog = self.up.UpdateDialog(self.win, self.info(), releases=[self.info()])
            self.addCleanup(dialog.done, 0)
            self.spin()
        self.assertIsNone(dialog.now_btn)
        self.assertIn("New", dialog.log.text.toPlainText())     # the release text, as nothing else could be loaded

    def test_version_without_files_is_explained(self):
        u, shown = self.win.updates, []
        seen = updater.Look(None, self.info(), [self.info()])
        with mock.patch.object(update_tools, "look", lambda *_a: seen), \
                mock.patch.object(changelog, "read", lambda *_a: changelog.Log()), \
                mock.patch.object(self.up.UpdateDialog, "exec", lambda dialog: shown.append(dialog)):
            u.check()
            self.assertEqual(shown, [])         # by itself it only looks again soon
            self.assertIsNotNone(u.watch.retry)
            u.check(manual=True)
            self.spin()
        self.addCleanup(shown[0].done, 0)
        self.assertIsNone(shown[0].now_btn)
        self.assertIsNone(u.found)
        self.assertTrue(any("still being built" in label.text() for label in shown[0].findChildren(QLabel)))

    def test_change_log_shows_all_new_versions_and_finds_older_ones(self):
        log = changelog.Log([changelog.Entry(v, "2026-12-22", (("shared", f"- Text {v}"),))
                             for v in ("9.9.9", "9.9.8", __version__, "0.3.8")])
        with mock.patch.object(changelog, "read", lambda *_a: log):
            dialog = self.up.UpdateDialog(self.win, self.info())
            self.addCleanup(dialog.done, 0)
            self.spin()
        view = dialog.log
        self.assertEqual(view.list.count(), 5)
        self.assertIn("Text 9.9.8", view.text.toPlainText())
        self.assertNotIn("Text 0.3.8", view.text.toPlainText())
        view.search.setText("0.3.8")
        self.assertIn("Text 0.3.8", view.text.toPlainText())
        view.search.setText("nowhere")
        self.assertEqual(view.text.toPlainText(), self.win.t("upd_log_empty"))


if __name__ == "__main__":
    unittest.main()
