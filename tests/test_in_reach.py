"""The window stays within reach when monitors are switched off and on (v3.9.4)."""
import gc
import sys
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.window_memory import Monitor

try:
    from PySide6.QtCore import QRect, Qt
    from PySide6.QtWidgets import QApplication
    from qfluentwidgets import FluentWindow
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

PLACE = (60, 60, 600, 450)
ABOVE = (60, -53, 600, 450)         # as on the evening of 1 January 2027: the title bar above the edge


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class InReachTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import in_reach
        from steam_idle.qt_ui.full_screen import FullScreen
        self.mod = in_reach
        self.win = FluentWindow()
        self.win.setMinimumSize(300, 200)
        self.full = FullScreen(self.win)
        self.reach = self.full.reach = in_reach.InReach(self.win, self.full)
        self.win.setGeometry(*PLACE)
        self.win.show()
        self.spin(0.3)

    def tearDown(self):
        self.win.close()
        self.win.deleteLater()
        self.spin()
        self.win = self.full = self.reach = None
        gc.collect()

    def spin(self, seconds=0.1):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.002)

    def settle(self):
        self.reach.settled()
        self.spin(0.4)

    def rect(self):
        return self.win.geometry().getRect()

    def test_title_bar_above_the_edge_comes_back(self):
        self.win.setGeometry(*ABOVE)
        self.spin(0.3)
        self.reach.note()
        self.spin(0.3)
        x, y, w, h = self.rect()
        self.assertGreaterEqual(y, 0)
        self.assertEqual((w, h), (600, 450))

    def test_monitors_gone_and_back(self):
        """Thrown around meanwhile: afterwards it stands as it stood before."""
        self.reach.note()
        self.reach.stir("monitor gone")
        self.win.setGeometry(*ABOVE)
        self.spin(0.3)
        self.reach.note()               # not while they are still settling
        self.assertEqual(self.reach.steady.rect.getRect(), PLACE)
        self.settle()
        self.assertEqual(self.rect(), PLACE)
        self.assertFalse(self.reach.busy)
        self.assertIsNone(self.reach.home)

    def test_maximized_and_full_screen_come_back_as_such(self):
        for state in ("zoomed", "fullscreen"):
            with self.subTest(state):
                self.win.showMaximized() if state == "zoomed" else self.full.toggle("F11")
                self.spin(0.4)
                self.reach.note()
                self.assertEqual(self.reach.steady.state, state)
                self.reach.stir("monitor gone")
                self.win.showNormal()
                self.win.setGeometry(*ABOVE)
                self.spin(0.3)
                self.settle()
                self.assertEqual(self.reach.now().state, state)
                self.assertEqual(self.full.rect.getRect(), PLACE)
                self.win.showNormal()
                self.win.setGeometry(*PLACE)
                self.spin(0.3)

    def test_both_at_once_is_no_way_out_while_monitors_change(self):
        """Full screen + maximized: normally the user's Windows + Up, here only the jolt."""
        self.full.toggle("F11")
        self.spin(0.3)
        self.reach.stir("monitor gone")
        with mock.patch.object(self.full, "leave") as leave:
            self.win.setWindowState(Qt.WindowState.WindowFullScreen | Qt.WindowState.WindowMaximized)
            self.spin(0.5)
        leave.assert_not_called()

    def test_waits_for_its_own_monitor(self):
        """Overnight on the other monitor, in the morning back home. Unless it was moved by hand in between."""
        mine = Monitor(2000, 0, 1000, 800, primary=False, name="mine")
        other = self.mod.monitors()
        other[0].name = "other"
        for moved in (False, True):
            with self.subTest(moved=moved), mock.patch.object(self.mod, "monitors", lambda: list(now)):
                now = other
                self.reach.busy, self.reach._parked = False, None
                self.reach.home = None
                self.reach.steady = self.mod.Place("normal", QRect(2100, 100, 500, 400), "mine", [2000, 0, 1000, 800])
                self.reach.stir("monitor gone: mine")
                self.settle()
                self.reach.note()
                self.assertIsNotNone(self.reach.home)
                self.assertLess(self.rect()[0], other[0].w)
                if moved:
                    self.win.setGeometry(10, 20, 500, 400)
                    self.spin(0.3)
                    self.reach.note()
                    self.assertIsNone(self.reach.home)
                now = other + [mine]
                self.reach.stir("new monitor: mine")
                with mock.patch.object(self.mod, "true_rect", lambda w: w.geometry()), \
                        mock.patch.object(self.win, "setGeometry") as place:
                    self.reach.settled()
                targets = [c.args[0].getRect() for c in place.call_args_list]
                self.assertEqual(targets, [] if moved else [(2100, 100, 500, 400)])
                self.win.setGeometry(*PLACE)
                self.spin(0.3)

    def test_hidden_window_is_put_back_when_it_shows(self):
        self.reach.note()
        self.win.hide()
        self.reach.stir("monitor gone")
        self.win.setGeometry(*ABOVE)
        self.reach.settled()
        self.assertTrue(self.reach._late)
        with mock.patch.object(self.mod, "BACK_MS", 50):
            self.win.show()
            self.spin(0.8)
        self.assertEqual(self.rect(), PLACE)

    def test_rect_fits_a_smaller_monitor(self):
        mons = [Monitor(0, 0, 1280, 720, (0, 0, 1280, 680), True, "A")]
        self.assertEqual(self.mod.fitted(QRect(3840, 116, 2560, 1493), mons, (900, 600)).getRect(), (0, 0, 1280, 680))

    def test_key_held_down_counts_once(self):
        self.assertFalse(self.full._f11.autoRepeat())
        self.assertFalse(self.full._esc.autoRepeat())

    def test_quick_in_and_out_keeps_the_old_size(self):
        for _n in range(12):
            self.full.toggle("F11")
            self.spin(0.02)
        self.assertEqual(self.full.rect.getRect(), PLACE)
        self.full.leave("test")
        self.spin(0.5)
        self.assertEqual(self.rect(), PLACE)

    def test_full_screen_never_leads_to_a_place_out_of_reach(self):
        self.full.toggle("F11")
        self.spin(0.3)
        self.full.rect = QRect(60, -53, 5000, 4000)
        self.full.leave("F11")
        self.spin(0.4)
        work = self.mod.monitors()[0].work
        self.assertTrue(QRect(*work).contains(self.win.geometry()), (work, self.rect()))

    @unittest.skipUnless(sys.platform == "win32", "the real thing")
    def test_real_change_of_the_monitor(self):
        import win32api
        import win32con
        old = win32api.EnumDisplaySettings(None, win32con.ENUM_CURRENT_SETTINGS)
        size = (old.PelsWidth, old.PelsHeight)

        def change(w, h):
            mode = win32api.EnumDisplaySettings(None, win32con.ENUM_CURRENT_SETTINGS)
            mode.PelsWidth, mode.PelsHeight, mode.Fields = w, h, win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
            return win32api.ChangeDisplaySettings(mode, 0)
        self.win.showMaximized()
        self.spin(0.5)
        self.reach.note()
        other = next((s for s in ((800, 600), (1280, 1024), (1280, 720)) if s != size and change(*s) == 0), None)
        if other is None:
            self.skipTest("this screen has only one size")
        try:
            self.spin(1.0)
        finally:
            change(*size)
        self.spin(1.0)
        self.assertTrue(self.reach.busy)
        self.settle()
        self.assertTrue(self.reach.lies_well("zoomed"))
        self.assertTrue(self.win.isMaximized())


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class MainWindowTest(unittest.TestCase):
    """The cause of it all: a page with rows of buttons demanded more height than the monitor has."""

    def test_no_page_makes_the_window_higher_than_asked(self):
        import tempfile
        from steam_idle import config as cfg
        from steam_idle.config import Settings
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window as qw
        app = QApplication.instance() or QApplication([])
        folder, old = tempfile.TemporaryDirectory(ignore_cleanup_errors=True), cfg.DATA_DIR
        self.addCleanup(folder.cleanup)
        self.addCleanup(cfg.set_data_dir, old)
        cfg.set_data_dir(Path(folder.name))

        def spin(seconds):
            end = time.monotonic() + seconds
            while time.monotonic() < end:
                app.processEvents()
                time.sleep(0.002)
        with mock.patch.object(qw.MainWindow, "_begin", lambda s: None), mock.patch.object(qw, "save_settings", lambda s: None):
            win = qw.MainWindow(Settings(language="de", tray_hint_shown=True, close_action="quit"), Translator("de"))
            win.show()
            spin(0.5)
            room = win.screen().availableGeometry()
            size = (max(win.minimumWidth(), room.width() - 20), min(620, room.height() - 60))
            for n in range(win.stackedWidget.count()):
                page = win.stackedWidget.widget(n)
                win.stackedWidget.setCurrentWidget(page)
                spin(0.1)
                with self.subTest(page.objectName()):
                    self.assertFalse(win.layout().hasHeightForWidth())
                    win.setGeometry(room.x() + 10, room.y() + 40, *size)
                    spin(0.2)
                    self.assertEqual((win.width(), win.height()), size)
                    win.background.full.toggle("F11")
                    spin(0.3)
                    if sys.platform == "win32":     # elsewhere the tests run without a window manager
                        self.assertEqual(win.geometry(), win.screen().geometry())
                    win.background.full.toggle("F11")
                    spin(0.3)
                    self.assertEqual((win.width(), win.height()), size)
            win.close()
            win.deleteLater()
            spin(0.2)


if __name__ == "__main__":
    unittest.main()
