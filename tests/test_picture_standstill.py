"""Pictures read in the background must not stop the window for ever (v4.0.5). No network."""
import ast
import importlib.util
import os
import subprocess
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
DEVICES = {"QBuffer", "QFile", "QIODevice", "QSaveFile", "QTemporaryFile"}

# A standstill cannot be caught from inside: nobody gets Python any more. So it happens in a program of its own, which
# ends itself from a thread that needs no Python.
BOTH_AT_ONCE = """
import faulthandler, sys, threading, time
faulthandler.dump_traceback_later(60, exit=True)
from PySide6.QtCore import QBuffer, QSize
from PySide6.QtGui import QColor, QGuiApplication, QImage
app = QGuiApplication([])
from steam_idle.qt_ui.knot import Art
from steam_idle.qt_ui.list_pictures import read_picture
image = QImage(600, 900, QImage.Format.Format_RGB32)
image.fill(QColor("#ff8800"))
box = QBuffer()
box.open(QBuffer.OpenModeFlag.WriteOnly)
image.save(box, "JPG")
raw, read, going = bytes(box.data().data()), [0], [True]
sys.setswitchinterval(0.0001)                   # as the program does while it gives way to the window
def reader():
    while going[0]:
        assert not read_picture(raw, QSize(92, 43)).isNull()
        read[0] += 1
threads = [threading.Thread(target=reader, daemon=True) for _ in range(2)]
for t in threads:
    t.start()
art, end, drawn = Art.get(), time.monotonic() + 5, 0
while time.monotonic() < end or not read[0]:
    assert not art.picture("c", drawn % 96, 100).isNull()
    drawn += 1
going[0] = False
for t in threads:
    t.join()
print("both went on", drawn > 0 and read[0] > 0)
"""


class PictureStandstillTest(unittest.TestCase):
    @unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
    def test_knot_and_game_pictures_at_the_same_time(self):
        env = dict(os.environ, QT_QPA_PLATFORM="offscreen", PYTHONPATH=str(SRC), PYTHONIOENCODING="utf-8")
        done = subprocess.run([sys.executable, "-c", BOTH_AT_ONCE], env=env, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr[-3000:])
        self.assertIn("both went on True", done.stdout)

    def test_no_python_device_near_the_picture_reader(self):
        """Qt reads such a device while it keeps all other pictures waiting, and needs Python for every piece."""
        for path in sorted(SRC.rglob("*.py")):
            text = path.read_text(encoding="utf-8")
            if "QImage" not in text:
                continue
            used = {n.id for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Name)} & DEVICES
            with self.subTest(path.name):
                self.assertFalse(used, "give Qt the bytes (QImage.fromData) or the path instead")


if __name__ == "__main__":
    unittest.main()
