"""A second start brings the running window to the front instead of opening another program (v3.7.7)."""
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

SRC = str(Path(__file__).resolve().parents[1] / "src")
sys.path.insert(0, SRC)

try:
    from PySide6.QtWidgets import QApplication
    from steam_idle.qt_ui import one_window as ow
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

SECOND = """
import sys; sys.path.insert(0, {src!r})
from pathlib import Path
from steam_idle.qt_ui import one_window as ow
ow.ANSWER_SECONDS, ow.CLOSING_SECONDS = {answer}, 30
me = ow.claim({argv!r}, Path({folder!r}))
print("second" if me is None else "first", flush=True)
"""


@unittest.skipUnless(HAVE_QT, "needs PySide6")
class OneWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.rang = Path(folder.name), []
        self.first = ow.claim([], self.folder)
        self.first.rang.connect(lambda version, quiet: self.rang.append((version, quiet)))
        self.addCleanup(lambda: self.first.let_go())

    def start(self, *argv, answer=20, folder=None):
        code = SECOND.format(src=SRC, argv=list(argv), folder=str(folder or self.folder), answer=answer)
        p = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                             env={**os.environ, "QT_QPA_PLATFORM": "offscreen"})
        self.addCleanup(lambda: (p.poll() is None and p.kill(), p.communicate()))
        return p

    def end(self, p, seconds=40):
        end = time.monotonic() + seconds
        while p.poll() is None and time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)
        self.assertIsNotNone(p.poll(), "the second program hangs")
        out, err = p.communicate()
        self.assertTrue(out, err)
        return out.strip()

    def test_second_start_steps_back(self):
        self.assertEqual(self.end(self.start()), "second")
        self.assertEqual(self.end(self.start("--autostart")), "second")
        self.assertEqual(self.rang, [(ow.__version__, False), (ow.__version__, True)])

    def test_another_data_folder_is_another_program(self):
        with tempfile.TemporaryDirectory() as other:
            self.assertEqual(self.end(self.start(folder=other)), "first")
        self.assertEqual(self.rang, [])

    def test_waits_for_a_program_that_is_closing(self):
        self.first.closing = lambda: True
        p = self.start()
        end = time.monotonic() + 6
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)
        self.assertIsNone(p.poll())         # still waiting, although the first one no longer wants to be seen
        self.first.shut_door()
        time.sleep(0.5)
        self.first.let_go()
        self.assertEqual(self.end(p), "first")
        self.assertEqual(self.rang, [])

    def test_a_program_that_hangs_does_not_lock_anybody_out(self):
        p = self.start(answer=1)
        out, err = p.communicate(timeout=40)        # nobody turns the event loop of the first one
        self.assertEqual(out.strip(), "first", err)

    def test_new_version_after_an_update_never_steps_back(self):
        self.assertEqual(self.end(self.start("--after-update", "0")), "first")
        self.assertEqual(self.rang, [])

    def test_crash_leaves_nothing_in_the_way(self):
        self.first.let_go()
        code = SECOND.format(src=SRC, argv=[], folder=str(self.folder), answer=1) + "\nimport os; os._exit(3)"
        subprocess.run([sys.executable, "-c", code], timeout=40, env={**os.environ, "QT_QPA_PLATFORM": "offscreen"}, stdout=subprocess.DEVNULL)
        self.first = ow.claim([], self.folder)
        self.assertTrue(self.first.lock.isLocked() and self.first.server.isListening())

    def test_nonsense_at_the_door_is_ignored(self):
        for text in (b"hello\n", b'{"version": 1}\n', b"x" * 5000):
            s = ow.QLocalSocket()
            s.connectToServer(self.first.name)
            self.assertTrue(s.waitForConnected(2000))
            s.write(text)
            s.flush()
            for _ in range(30):
                self.app.processEvents()
                time.sleep(0.005)
            s.abort()
        self.assertEqual(self.rang, [])


if __name__ == "__main__":
    unittest.main()
