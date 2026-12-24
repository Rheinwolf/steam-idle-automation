"""Python's clean-up runs in the window's thread only, or Qt objects die in the wrong one (v4.7.0)."""
import gc
import importlib.util
import os
import threading
import unittest
from unittest import mock

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


class Knot:
    def __init__(self):
        self.me = self


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class SweepTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import sweep
        self.sweep = sweep
        self.sweeper = sweep.Sweeper(is_quiet=lambda: False)
        self.addCleanup(self.sweeper.stop)
        self.addCleanup(gc.enable)

    def test_no_other_thread_cleans_up(self):
        seen = set()

        def note(phase, _info):
            seen.add(threading.get_ident())
        self.sweeper.start()
        gc.callbacks.append(note)
        self.addCleanup(gc.callbacks.remove, note)
        worker = threading.Thread(target=lambda: [Knot() for _ in range(50_000)])
        worker.start()
        worker.join()
        self.assertEqual(seen, set())
        self.assertEqual(self.sweeper.sweep(), 0)
        self.assertEqual(seen, {threading.main_thread().ident})
        self.assertLess(gc.get_count()[0], 2_000)

    def test_everything_only_when_nobody_is_at_the_window(self):
        with mock.patch.object(self.sweep, "FULL_S", 0.0):
            gc.collect()
            self.assertEqual(self.sweeper.sweep(), -1)
            self.sweeper._quiet = lambda: True
            self.assertEqual(self.sweeper.sweep(), 2)
            self.sweeper._full_took = 10.0          # a large library: the next one has to wait longer
            self.assertEqual(self.sweeper.sweep(), -1)
            self.sweeper._quiet = lambda: False
            with mock.patch.object(self.sweep, "FULL_LATEST_S", 0.0):
                self.assertEqual(self.sweeper.sweep(), 2)

    def test_python_takes_over_again(self):
        self.sweeper.start()
        self.assertFalse(gc.isenabled())
        self.sweeper.start()
        self.sweeper.stop()
        self.assertTrue(gc.isenabled())

    def test_the_window_uses_it(self):
        from steam_idle.config import Settings
        from steam_idle.qt_ui.live import Live
        live = Live(Settings())
        with mock.patch.object(live.engine, "run", lambda: None):
            live.start()
            self.assertTrue(live._sweeper.running)
            live.stop(wait=5)
        self.assertFalse(live._sweeper.running)
        self.assertTrue(gc.isenabled())


if __name__ == "__main__":
    unittest.main()
