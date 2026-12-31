"""Python's clean-up runs in the window's thread only, or Qt objects die in the wrong one (v2.2.8)."""
import gc
import importlib.util
import os
import tempfile
import threading
import unittest
from pathlib import Path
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

    def test_automatic_clean_up_is_off_from_the_first_window_to_the_end(self):
        """Other threads run before the engine starts and after it has stopped; the window is there both times."""
        from steam_idle.qt_ui import main, updates, window
        from steam_idle.qt_ui.sweep import Sweeper
        from steam_idle.config import Settings
        seen = {}

        class Window:
            def __init__(self, *_args):
                seen["building"] = gc.isenabled()
                sweeper = Sweeper()         # as in Live, whose engine would leave files open
                self.live, self.stopper = mock.Mock(start=sweeper.start), mock.Mock(exit_wait=5)
                self.live.stop.side_effect = lambda wait: sweeper.stop()
                self.updates, self.left, self.start = mock.Mock(spec=updates.Updates), mock.Mock(), self.begin
                self.updates.finish.side_effect = lambda: seen.update(ending=gc.isenabled())

            def begin(self, _argv):
                self.live.start()
                seen["open"] = gc.isenabled()

        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(window, "MainWindow", Window), \
                mock.patch.object(type(self.app), "exec", lambda *_a: 0), \
                mock.patch.object(main, "_start_log"), \
                mock.patch("steam_idle.qt_ui.guide_dialog.begin"), \
                mock.patch.object(main, "_card_of_the_old_program", return_value=None), \
                mock.patch("steam_idle.config.load_settings", return_value=Settings()), \
                mock.patch("steam_idle.config.ensure_data_dir", return_value=[]), \
                mock.patch("steam_idle.config.move_cache_files", return_value=[]), \
                mock.patch("steam_idle.config.CACHE_DIR", Path(folder)), \
                mock.patch("steam_idle.config.set_cache_dir"), mock.patch("steam_idle.config.set_log_dir"), \
                mock.patch("steam_idle.folder_move.pending", return_value=False), \
                mock.patch("steam_idle.version_back.come_back"), \
                mock.patch("steam_idle.update_tools.wait_for_old_version"), \
                mock.patch("steam_idle.qt_ui.one_window.claim") as claim:
            self.assertEqual(main.main(["x"]), 0)
            claim.return_value.let_go.assert_called_once_with()
            claim.return_value = None           # another one is open already: no second window
            with mock.patch.object(window, "MainWindow", side_effect=AssertionError):
                self.assertEqual(main.main(["x"]), 0)
        self.assertEqual(seen, {"building": False, "open": False, "ending": False})


if __name__ == "__main__":
    unittest.main()
