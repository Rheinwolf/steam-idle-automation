"""v2.3.9: the window does not stand still because somebody is saving, and the log says where it did."""
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store, changelog, config as cfg, give_way  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

LOG = "# Change log\n\n## [0.3.8] - 2026-01-01\n\n- **One** thing\n"


class Busy:
    """Somebody who holds the cache like a big save does."""
    def __enter__(self):
        self.done, held = threading.Event(), threading.Event()

        def hold():
            with cache_store._lock:
                held.set()
                self.done.wait(20)
        self.thread = threading.Thread(target=hold)
        self.thread.start()
        held.wait(5)
        return self

    def __exit__(self, *_exc):
        self.done.set()
        self.thread.join()


class ReadWhileSavingTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = Path(tmp.name)
        self.path = self.dir / "prices_cache.json"
        self.big = {str(n): {"n": n} for n in range(100)}
        cache_store.save(self.path, {"version": 1, "apps": self.big})

    def test_reads_do_not_wait(self):
        begun = time.monotonic()
        with Busy():
            self.assertEqual(cache_store.load(self.path)["apps"], self.big)
            self.assertEqual(cache_store.load_entries(self.path, "apps", [7]), {"7": {"n": 7}})
            self.assertEqual(cache_store.load_map(self.path, "apps", lambda e: e["n"])[1]["9"], 9)
            self.assertTrue(cache_store.exists(self.path))
            self.assertLess(time.monotonic() - begun, 5)

    def test_nor_when_the_main_connection_is_closed(self):
        """v3.7.0: somebody closed the databases just before the save began."""
        cache_store.close_all()
        begun = time.monotonic()
        with Busy():
            self.assertEqual(cache_store.load(self.path)["apps"], self.big)
            self.assertTrue(cache_store.exists(self.path))
            self.assertLess(time.monotonic() - begun, 5)

    def test_a_file_without_tables_is_left_to_the_one_with_the_lock(self):
        (self.dir / "new").mkdir()
        (self.dir / "new" / cache_store.DB_NAME).touch()
        self.assertIsNone(cache_store._beside(self.dir / "new"))
        self.assertIsNone(cache_store._beside(self.dir / "none"))
        self.assertFalse(cache_store.exists(self.dir / "new" / "prices.json"))

    def test_windows_may_spell_the_folder_differently(self):
        """v3.6.2: for a moment the real path came back in its long form, and the read queued behind the save."""
        real, long = os.path.realpath, "\\\\?\\"
        begun = time.monotonic()
        with Busy(), mock.patch.object(cache_store.os.path, "realpath", lambda p, **kw: long + real(p, **kw)), \
                mock.patch.object(cache_store, "_inside", lambda folder, name: os.path.join(real(folder), name)):
            self.assertTrue(cache_store.exists(self.path))
            self.assertTrue(cache_store.exists(self.path.parent / "." / self.path.name))
            self.assertLess(time.monotonic() - begun, 5)
        self.assertEqual(cache_store._usual(long + "C:\\x"), os.path.normcase("C:\\x"))
        self.assertEqual(cache_store._usual(long + "UNC\\pc\\x"), os.path.normcase("\\\\pc\\x"))

    def test_what_was_read_past_a_save_never_hides_a_change(self):
        cache_store._rows.clear()
        with Busy():
            cache_store.load(self.path)
        self.assertEqual(cache_store._rows, {})     # an old text there would make the next save skip rows
        self.assertEqual(cache_store.save(self.path, {"version": 1, "apps": {**self.big, "7": {"n": 0}}}), 1)
        self.assertEqual(cache_store.load(self.path)["apps"]["7"], {"n": 0})

    def test_nothing_there_and_ram_only(self):
        self.assertEqual(cache_store.load(self.dir / "nothing.json", "none"), "none")
        self.assertEqual(cache_store.load(self.dir / "nothing.json", "none", gentle=True), "none")
        cache_store.set_memory_only(True)
        self.addCleanup(cache_store.set_memory_only, False)
        cache_store.save(self.path, {"a": 1})
        self.assertEqual((cache_store.load(self.path), cache_store.load(self.path, gentle=True)), ({"a": 1}, {"a": 1}))


@unittest.skipUnless(HAVE_QT, "needs PySide6")
class WindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def test_the_change_log_is_read_beside_the_window(self):
        from PySide6.QtWidgets import QWidget
        from steam_idle.qt_ui import changelog_view
        win = QWidget()
        win.t, win.settings = Translator("en"), cfg.Settings()
        threads = []

        def slow(*_a, **_k):
            threads.append(threading.get_ident())
            time.sleep(0.3)
            return changelog.Log([changelog.Entry("0.3.8", "", (("shared", "text"),))])
        with mock.patch.object(changelog, "stored", side_effect=slow), mock.patch.object(changelog, "read", side_effect=slow):
            begun = time.monotonic()
            view = changelog_view.ChangelogView(win, "0.3.8")
            self.assertLess(time.monotonic() - begun, 0.3)
            end = time.monotonic() + 10
            while (len(threads) < 2 or not view.list.count()) and time.monotonic() < end:
                self.app.processEvents()
        self.assertEqual((len(threads), view.list.count()), (2, 1))
        self.assertNotIn(threading.get_ident(), threads)
        view.deleteLater()

    def test_the_log_says_where_it_stood_still(self):
        from steam_idle.qt_ui import stall_log
        here = threading.get_ident()
        look = stall_log.StallLog()
        with mock.patch.object(stall_log, "dlog_warn") as said:
            for busy in ((1.0, here, 0.2), (1.0, here, 2.0), (1.0, here, 2.5), (1.0, here, 0.0), (9.0, here, 0.1)):
                with mock.patch.object(give_way, "busy", return_value=busy):
                    look.look()
        texts = [c.args[1] for c in said.call_args_list]
        self.assertEqual(len(texts), 2)
        self.assertIn("no answer for 2.0s", texts[0])
        self.assertIn("test_window_never_queues.py", texts[0])
        self.assertIn("answers again", texts[1])

    def test_the_log_says_who_was_at_work_meanwhile(self):
        from steam_idle.qt_ui import stall_log
        here, stop = threading.get_ident(), threading.Event()

        side, seen, stacks = [0], [None], stall_log.stacks

        def grinding():
            while not stop.is_set():
                while side[0] == 0:
                    seen[0] = 0
                while side[0] == 1:
                    seen[0] = 1

        def one_look():
            """The real look; the busy thread is at another line at the next one. By chance it can be the same one four times."""
            out = stacks()
            side[0] = 1 - side[0]
            end = time.monotonic() + 10
            while seen[0] != side[0] and time.monotonic() < end:
                time.sleep(0.001)
            return out

        threads = [threading.Thread(target=grinding, daemon=True), threading.Thread(target=stop.wait, daemon=True)]
        for thread in threads:
            thread.start()
        look = stall_log.StallLog()
        try:
            with mock.patch.object(stall_log, "dlog_warn") as said, mock.patch.object(stall_log, "stacks", one_look):
                for seconds in (2.0, 2.5, 3.0, 3.5, 0.0):
                    with mock.patch.object(give_way, "busy", return_value=(1.0, here, seconds)):
                        look.look()
        finally:
            stop.set()
            side[0] = 2
        last = said.call_args_list[-1].args[1]
        self.assertIn("at work meanwhile", last)
        self.assertIn("grinding", last)
        self.assertNotIn("Event", last.split("at work meanwhile")[1].replace("grinding", ""))

    def test_only_threads_that_move_are_at_work(self):
        from steam_idle.qt_ui import stall_log
        before = {1: ["a.py:1 x"], 2: ["b.py:1 y"], 3: ["c.py:1 z"]}
        after = {1: ["a.py:2 x"], 2: ["b.py:1 y"], 3: ["c.py:2 z", "main.py:9 run"], 4: ["new.py:1 n"]}
        self.assertEqual(stall_log.at_work(before, after, (1,)), ["main.py:9 run > c.py:2 z"])


class BusyTest(unittest.TestCase):
    def test_looking_keeps_nothing_alive(self):
        """v2.4.0: a painter that outlived its paintEvent crashed Qt on Windows."""
        from steam_idle.qt_ui import stall_log
        me, late, stop = threading.get_ident(), [], threading.Event()

        class Painter:
            def __init__(self, died):
                self.died = died

            def __del__(self):
                self.died.append(threading.get_ident())

        def paint(died):
            painter = Painter(died)
            return sum(range(300)) + len(painter.died)

        def look():
            while not stop.is_set():
                stall_log.where(me)

        other = threading.Thread(target=look)
        other.start()
        try:
            end = time.monotonic() + 2.0
            while time.monotonic() < end:
                died = []
                paint(died)
                if died != [me]:
                    late.append(died)
        finally:
            stop.set()
            other.join()
        self.assertEqual(late, [])

    def test_how_long_the_window_is_at_it(self):
        self.addCleanup(give_way.window_rests)
        give_way.window_rests()
        self.assertEqual(give_way.busy()[2], 0.0)
        give_way.window_works()
        time.sleep(0.02)
        self.assertGreater(give_way.busy()[2], 0.01)
        self.assertEqual(give_way.busy()[1], threading.get_ident())


if __name__ == "__main__":
    unittest.main()
