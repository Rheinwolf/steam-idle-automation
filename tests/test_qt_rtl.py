"""Arabic and Urdu run from right to left, everything else stays as it was (v3.6.3)."""
import importlib.util
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import font_store as fs, i18n  # noqa: E402

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None

# In a process of its own: the mirrored window would stay mirrored for the tests that come after it.
LOOK = r"""
import sys
from PySide6.QtCore import QRect, Qt
from PySide6.QtWidgets import QApplication, QWidget
from qfluentwidgets import BodyLabel, ComboBox, FlowLayout, PushButton, SearchLineEdit, SpinBox
app = QApplication([])
if sys.argv[1] == "rtl":
    from steam_idle.qt_ui import rtl
    rtl.mirror(app)
    rtl.mirror(app)         # a second time changes nothing
box = QWidget(); box.resize(600, 200)
row = FlowLayout(box); row.setContentsMargins(0, 0, 0, 0)
first, second = PushButton("1", box), PushButton("2", box)
row.addWidget(first); row.addWidget(second)
box.show(); app.processEvents()
row.setGeometry(QRect(0, 0, 600, 200))
search, spin, label, combo = SearchLineEdit(), SpinBox(), BodyLabel("12"), ComboBox()
combo.addItems(["a", "b"]); combo.setCurrentIndex(-1); combo.resize(200, 33)
print(int(first.x() > second.x()), int(first.geometry().right() > 590), int(search.textMargins().left() > search.textMargins().right()),
      int(spin.isRightToLeft()), int(bool(label.alignment() & Qt.AlignmentFlag.AlignRight)))
picture = combo.grab().toImage()         # where the arrow is: something is drawn in the last 26 pixels
paper = picture.pixelColor(picture.width() - 60, picture.height() // 2)
def drawn(a, b):
    return int(any(picture.pixelColor(x, y) != paper for x in range(a, b) for y in range(12, picture.height() - 12)))
wide = picture.width()
print(drawn(10, 24), drawn(wide - 24, wide - 10))
"""


class LanguagesTest(unittest.TestCase):
    def test_which_ones(self):
        self.assertEqual({c for c in i18n.LANGUAGE_NAMES if i18n.right_to_left(c)}, {"ar", "ur"})

    def test_a_font_for_every_script(self):
        for lang, font in (("th", "Noto Sans Thai"), ("bn", "Noto Sans Bengali"), ("hi", "Noto Sans Devanagari")):
            self.assertIn(font, fs.chain("", lang, lambda _f: True), lang)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class MirrorTest(unittest.TestCase):
    def look(self, how):
        env = {**os.environ, "PYTHONPATH": str(ROOT / "src"), "QT_QPA_PLATFORM": "offscreen"}
        out = subprocess.run([sys.executable, "-c", LOOK, how], capture_output=True, text=True, timeout=120, env=env)
        self.assertEqual(out.returncode, 0, out.stderr[-1500:])
        return [line.split() for line in out.stdout.strip().splitlines()[-2:]]

    def test_right_to_left(self):
        parts, arrow = self.look("rtl")
        self.assertEqual(parts, ["1", "1", "1", "0", "1"])
        self.assertEqual(arrow, ["1", "0"])

    def test_left_to_right_stays(self):
        parts, arrow = self.look("ltr")
        self.assertEqual(parts, ["0", "0", "0", "0", "0"])
        self.assertEqual(arrow, ["0", "1"])


if __name__ == "__main__":
    unittest.main()
