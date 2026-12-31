"""Full screen always has a way out (v3.7.7). On Windows with the real mouse and the real window manager."""
import ctypes
import gc
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

try:
    from PySide6.QtCore import QPoint, QPointF, QRect, Qt, QEvent
    from PySide6.QtGui import QMouseEvent
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication
    from qfluentwidgets import FluentWindow
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

WINDOWS = sys.platform == "win32"
PLACE = (100, 100, 700, 500)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class FullScreenTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui.full_screen import FullScreen
        self.win = FluentWindow()
        self.full = FullScreen(self.win)
        self.win.setGeometry(*PLACE)
        self.win.show()
        self.spin(0.3)

    def tearDown(self):
        self.win.close()
        self.win.deleteLater()
        self.spin()
        self.win = self.full = None
        gc.collect()

    def spin(self, seconds=0.1):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.002)

    def go(self, zoomed=False):
        if zoomed:
            self.win.showMaximized()
            self.spin(0.3)
        self.full.toggle("F11")
        self.spin(0.3)
        self.assertTrue(self.win.isFullScreen())

    def outside(self, zoomed=False):
        self.spin(0.5)
        self.assertFalse(self.win.isFullScreen())
        self.assertEqual(self.win.isMaximized(), zoomed)
        if not zoomed:
            self.assertEqual((self.win.width(), self.win.height()), PLACE[2:])

    def mouse(self, kind, target, x, y, buttons=None):
        buttons = Qt.MouseButton.LeftButton if buttons is None else buttons
        at = QPointF(x, y)
        button = Qt.MouseButton.NoButton if kind == QEvent.Type.MouseMove else Qt.MouseButton.LeftButton
        QApplication.sendEvent(target, QMouseEvent(kind, at, target.mapToGlobal(at), button, buttons, Qt.KeyboardModifier.NoModifier))

    def test_back_to_how_it_stood_before(self):
        for zoomed in (False, True):
            with self.subTest(zoomed=zoomed):
                self.go(zoomed)
                self.full.toggle("F11")
                self.outside(zoomed)
                self.win.showNormal()
                self.spin(0.3)

    def test_maximized_window_keeps_its_place_as_a_normal_one(self):
        from steam_idle.qt_ui.full_screen import normal_rect
        self.assertEqual(normal_rect(self.win).getRect(), PLACE)
        for _again in range(3):
            self.win.showMaximized()
            self.spin(0.3)
            rect = normal_rect(self.win)
            self.assertEqual(rect.getRect(), PLACE)
            self.win.showNormal()
            self.win.setGeometry(rect)
            self.spin(0.3)

    def test_the_end_of_the_program_is_quiet(self):
        """While all is torn down the filters are asked once more. An error there fed the next one, up to 12 GB of memory."""
        import subprocess
        code = (
            "import sys, tempfile, time\n"
            "from pathlib import Path\n"
            "from PySide6.QtWidgets import QApplication\n"
            "app = QApplication([])\n"
            "from steam_idle import config as cfg\n"
            "cfg.set_data_dir(Path(tempfile.mkdtemp()))\n"
            "from steam_idle.config import Settings\n"
            "from steam_idle.i18n import Translator\n"
            "from steam_idle.qt_ui import window as qw\n"
            "qw.MainWindow._begin, qw.save_settings = lambda s: None, lambda s: None\n"
            "wins = []\n"
            "for _n in range(3):\n"
            "    wins.append(qw.MainWindow(Settings(language='en', tray_hint_shown=True), Translator('en')))\n"
            "    wins[-1].show()\n"
            "    end = time.time() + 0.3\n"
            "    while time.time() < end:\n"
            "        app.processEvents()\n"
            "print('built', flush=True)\n")
        env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1] / "src"))
        done = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, errors="replace", timeout=120)
        self.assertIn("built", done.stdout)
        self.assertNotIn("full_screen.py", done.stderr[:200_000])
        self.assertNotIn("Error calling Python override", done.stderr[:200_000])

    def test_escape_only_counts_in_full_screen(self):
        self.assertFalse(self.full._esc.isEnabled())
        self.go()
        self.assertTrue(self.full._esc.isEnabled())
        self.full._esc.activated.emit()
        self.outside()
        self.assertFalse(self.full._esc.isEnabled())

    def test_double_click_and_maximize_button_lead_out(self):
        bar = self.win.titleBar
        self.go()
        self.mouse(QEvent.Type.MouseButtonDblClick, bar, 300, 20)
        self.outside()
        self.go()
        QTest.mouseClick(bar.maxBtn, Qt.MouseButton.LeftButton)
        self.outside()

    def test_pulling_the_title_bar_makes_a_window_again(self):
        bar = self.win.titleBar
        with mock.patch("qframelesswindow.utils.startSystemMove") as move, \
                mock.patch("steam_idle.qt_ui.full_screen.QCursor.pos", return_value=QPoint(400, 60)):
            self.go(zoomed=True)
            self.mouse(QEvent.Type.MouseButtonPress, bar, 300, 20)
            self.mouse(QEvent.Type.MouseMove, bar, 301, 20)         # a shaky hand is not a pull
            self.spin()
            self.assertTrue(self.win.isFullScreen())
            self.mouse(QEvent.Type.MouseMove, bar, 340, 60)
            self.outside()
            move.assert_called_once()
        self.assertTrue(self.win.frameGeometry().adjusted(-20, -20, 20, 20).contains(QPoint(400, 60)))

    def test_maximized_by_the_system_is_a_way_out_too(self):
        self.go()
        self.win.setWindowState(Qt.WindowState.WindowFullScreen | Qt.WindowState.WindowMaximized)
        self.outside(zoomed=True)

    def test_started_as_full_screen(self):
        self.full.remember(QRect(*PLACE), False)
        self.win.setWindowState(Qt.WindowState.WindowFullScreen)
        self.spin(0.3)
        self.full.leave("test")
        self.outside()

    def test_changes_are_in_the_log(self):
        with mock.patch("steam_idle.qt_ui.full_screen.dlog_info") as log:
            self.go()
            self.full.leave("the button")
            self.spin(0.3)
        text = "\n".join(c.args[1] for c in log.call_args_list)
        for part in ("full screen on, by F11", "normal -> full screen", "full screen off, by the button", "full screen -> normal"):
            self.assertIn(part, text)

    # -- the real thing --------------------------------------------------------------------------
    def hand(self, *steps, seconds=2.0):
        """A real hand on the mouse: (x, y) = go there in small steps, 1 = press, 0 = let go."""
        user = ctypes.windll.user32
        spot = ctypes.wintypes.POINT()

        def act():
            time.sleep(0.2)
            for step in steps:
                if isinstance(step, tuple):
                    user.GetCursorPos(ctypes.byref(spot))
                    x, y = spot.x, spot.y
                    for i in range(1, 16):
                        user.SetCursorPos(round(x + (step[0] - x) * i / 15), round(y + (step[1] - y) * i / 15))
                        time.sleep(0.015)
                else:
                    user.mouse_event(2 if step else 4, 0, 0, 0, 0)
                time.sleep(0.06)
        thread = threading.Thread(target=act)
        thread.start()
        self.spin(seconds)
        thread.join()

    @unittest.skipUnless(WINDOWS, "the window manager of Windows")
    def test_real_mouse_on_windows(self):
        import ctypes.wintypes  # noqa: F401
        import win32con
        import win32gui
        hwnd = int(self.win.winId())

        def framed():       # full screen takes the frame away; without it Windows would not move it properly
            return win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE) & win32con.WS_THICKFRAME
        for zoomed in (False, True):
            with self.subTest("double click", zoomed=zoomed):
                self.go(zoomed)
                self.hand((330, 22), 1, 0, 1, 0)
                self.outside(zoomed)
                self.assertTrue(framed())
            with self.subTest("maximize button", zoomed=zoomed):
                self.win.showNormal()
                self.spin(0.3)
                self.go(zoomed)
                spot = self.win.titleBar.maxBtn.mapToGlobal(self.win.titleBar.maxBtn.rect().center())
                self.hand((spot.x(), spot.y()), 1, 0)
                self.outside(zoomed)
            with self.subTest("pulled", zoomed=zoomed):
                self.win.showNormal()
                self.spin(0.3)
                self.go(zoomed)
                self.hand((330, 22), 1, (430, 200), 0, seconds=2.5)
                self.outside()
                self.assertTrue(framed())
                x, y, right, _bottom = win32gui.GetWindowRect(hwnd)
                self.assertTrue(x <= 430 <= right and y > 120, (x, y, right))
                self.win.setGeometry(*PLACE)
                self.spin(0.3)


if __name__ == "__main__":
    unittest.main()
