"""Background work steps aside while the window works (v4.4.3). No network."""
import importlib.util
import os
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import give_way, progress
from steam_idle.config import Settings
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


class GiveWayTest(unittest.TestCase):
    def setUp(self):
        interval = sys.getswitchinterval()
        self.addCleanup(sys.setswitchinterval, interval)
        self.addCleanup(give_way.window_rests)

    def in_thread(self, work):
        took = []

        def run():
            start = time.perf_counter()
            work()
            took.append(time.perf_counter() - start)
        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        return thread, took

    def test_waits_while_the_window_works(self):
        give_way.window_works()
        thread, took = self.in_thread(give_way.breathe)
        time.sleep(0.05)
        self.assertEqual(took, [])
        give_way.window_rests()
        thread.join(2)
        self.assertEqual(len(took), 1)

    def test_nobody_waits_for_ever(self):
        """The thread might hold a lock the window is waiting for."""
        with mock.patch.object(give_way, "PATIENCE_S", 0.05):
            give_way.window_works()
            thread, took = self.in_thread(lambda: [give_way.breathe() for _ in range(1000)])
            thread.join(5)
        self.assertEqual(len(took), 1)              # one wait for all of them, not a thousand
        self.assertLess(took[0], 1.0)

    def test_the_window_never_waits_for_itself(self):
        give_way.window_works()
        start = time.perf_counter()
        for _i in range(100):
            give_way.breathe()
        self.assertLess(time.perf_counter() - start, 0.1)

    def test_two_speeds(self):
        with mock.patch.object(give_way, "RESTING_S", 0.005):
            give_way.window_works()
            self.assertAlmostEqual(sys.getswitchinterval(), give_way.WORKING_S)
            give_way.window_rests()
            self.assertAlmostEqual(sys.getswitchinterval(), 0.005)

    def test_the_large_lists_give_way(self):
        games = [Game(i, f"Game {i}") for i in range(1, 400)]
        for build, args in ((progress.build_view, (set(), None)), (progress.build_achievement_view, (set(),))):
            with mock.patch.object(progress, "breathe") as breathe:
                build(games, Settings(), *args)
            self.assertGreaterEqual(breathe.call_count, 6)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class EventLoopTest(unittest.TestCase):
    def test_the_check_for_graphics_libraries_runs_beside_the_window(self):
        """Naming every loaded library in the window's thread cost Windows hundreds of waits, once a second."""
        from PySide6.QtWidgets import QApplication, QLabel
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import gpu_guard
        from steam_idle.qt_ui.overview_page import OverviewPage
        app = QApplication.instance() or QApplication([])
        page = QLabel()
        page.render_label, page.win, page._next_gpu = page, mock.Mock(t=Translator("en")), 0.0
        seen = []

        def look():
            seen.append(threading.current_thread())
            return ["nvwgf2umx.dll"]
        with mock.patch.object(gpu_guard, "gpu_render_modules", look):
            for _i in range(5):
                OverviewPage._look_for_gpu(page)
            end = time.monotonic() + 5
            while "nvwgf2umx" not in page.text() and time.monotonic() < end:
                app.processEvents()
                time.sleep(0.005)
        self.assertIn("nvwgf2umx", page.text())
        self.assertEqual(len(seen), 1)                      # once a minute, however often the numbers come
        self.assertIsNot(seen[0], threading.main_thread())

    @unittest.skipUnless(sys.platform == "win32", "only the loop of Windows tells when it wakes up")
    def test_the_loop_tells_when_the_window_works(self):
        from PySide6.QtCore import QTimer
        from PySide6.QtWidgets import QApplication
        from steam_idle.qt_ui.live import Live
        app = QApplication.instance() or QApplication([])
        live = Live(Settings())
        self.addCleanup(sys.setswitchinterval, sys.getswitchinterval())
        self.addCleanup(give_way.window_rests)
        inside, outside, stop = [], [], threading.Event()

        def watch():
            while not stop.wait(0.005):
                outside.append(give_way._working)
        with mock.patch.object(live.engine, "run", lambda: None):
            live.start()
        QTimer.singleShot(50, lambda: inside.append(give_way._working))
        QTimer.singleShot(400, app.quit)
        thread = threading.Thread(target=watch, daemon=True)
        thread.start()
        app.exec()
        stop.set()
        thread.join(2)
        self.assertEqual(inside, [True])
        self.assertGreater(outside.count(False), 10)         # while nothing happens the background is free


class EndTest(unittest.TestCase):
    @unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
    def test_nothing_hangs_on_the_loop_after_the_end(self):
        """Python functions still tied to Qt's loop could crash the program while Windows ends it."""
        from PySide6.QtWidgets import QApplication
        from steam_idle.qt_ui.live import Live
        self.addCleanup(sys.setswitchinterval, sys.getswitchinterval())
        app = QApplication.instance() or QApplication([])
        live = Live(Settings())
        with mock.patch.object(live.engine, "run", lambda: None):
            live.start()
            self.assertEqual(len(live._give_way), 2)
            give_way.window_works()
            live.stop(wait=2)
        self.assertEqual(live._give_way, [])
        with mock.patch.object(give_way, "_window", -1):
            app.processEvents()
            self.assertFalse(give_way._working)

    def test_the_process_ends_with_its_code(self):
        code = "import sys; from steam_idle.window_choice import end_process; print('saved'); end_process(3)"
        env = dict(os.environ, PYTHONPATH=str(Path(give_way.__file__).parents[1]))
        done = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, timeout=60)
        self.assertEqual((done.returncode, done.stdout.strip()), (3, "saved"))


class SourceTest(unittest.TestCase):
    def test_nobody_else_changes_the_interval(self):
        folder = Path(give_way.__file__).parent
        found = [p.name for p in folder.rglob("*.py") if "setswitchinterval" in p.read_text(encoding="utf-8")]
        self.assertEqual(found, ["give_way.py"])


if __name__ == "__main__":
    unittest.main()
