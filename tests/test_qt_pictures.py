"""Game pictures in the library list of the Qt window (v4.1.1). No network."""
import importlib.util
import io
import os
import sys
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from qt_box import on_a_box
from steam_idle import config as cfg, pictures as gp
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import KIND_GAME
from steam_idle.progress import Row

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class LibraryPicturesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from PySide6.QtCore import QBuffer
        from PySide6.QtGui import QColor, QImage
        from steam_idle.qt_ui import window as qw
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda s: None),
                  mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name))):
            p.start()
            self.addCleanup(p.stop)
        image = QImage(460, 215, QImage.Format.Format_RGB32)
        image.fill(QColor("#ff0000"))
        buffer = QBuffer()
        buffer.open(QBuffer.OpenModeFlag.WriteOnly)
        image.save(buffer, "PNG")
        self.red = bytes(buffer.data().data()).ljust(400, b"\0")
        self.asked = []
        self.s = Settings(language="en", qt_row_height=20)    # enough rows on the small screen of a test machine too
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.pictures._opener = self.net
        self.page = self.win.overview
        self.win.resize(1300, 850)
        self.win.show()
        self.rows = [Row(100 + i, f"Game {i}", KIND_GAME, "open", 1.0, 0.1) for i in range(300)]
        self.page.model.set_rows(self.rows)

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.pump(0.05)

    def net(self, req, timeout=None):
        self.asked.append(req.full_url)
        if req.full_url.endswith("/100/header.jpg"):
            return io.BytesIO(self.red)
        raise urllib.error.HTTPError(req.full_url, 404, "no", {}, io.BytesIO())

    def pump(self, seconds, until=None):
        end = time.monotonic() + seconds
        while time.monotonic() < end and not (until and until()):
            self.app.processEvents()
            time.sleep(0.005)

    def color_of_first(self):
        """Mean colour of a spot in the picture's place. One pixel alone can be the coloured edge of a letter."""
        from PySide6.QtCore import QRect
        from PySide6.QtGui import QColor
        from steam_idle.qt_ui.models import COL_NAME
        rect = self.page.table.visualRect(self.page.model.index(0, COL_NAME))
        ratio = self.page.table.devicePixelRatioF()
        spot = QRect(round((rect.left() + 16) * ratio), round((rect.center().y() - 4) * ratio),
                     round(26 * ratio), round(9 * ratio))
        image = self.page.table.viewport().grab().toImage().copy(spot)
        pixels = [image.pixelColor(x, y) for x in range(image.width()) for y in range(image.height())]
        return QColor(*(sum(channel) // len(pixels) for channel in zip(*(p.getRgb()[:3] for p in pixels))))

    def test_picture_appears_and_only_visible_rows_are_asked(self):
        pics = self.win.pictures
        on_a_box(self.win, self.page, 1250, 800)
        self.pump(8, lambda: pics.get(100) is not None)
        self.assertIsNotNone(pics.get(100))
        self.pump(0.3)
        self.assertGreater(self.color_of_first().red(), 230)
        self.assertLess(self.color_of_first().green(), 30)
        fixed = [u for u in self.asked if u.endswith("header.jpg")]
        self.assertLess(len(fixed), 60)
        # every row on the screen, not only the last ones that were looked for on the disk
        rows = self.page.table.rowAt(self.page.table.viewport().height() - 1) + 1
        self.assertGreater(rows, 12)                # more than are read from the disk in one go
        for appid in range(100, 100 + rows):
            self.assertTrue(any(f"/{appid}/" in u for u in fixed), appid)
        self.assertEqual(len(fixed), len(set(fixed)))

    def test_switched_off_nothing_is_loaded_or_painted(self):
        self.win.set_option("pic_library", False)
        self.asked.clear()
        self.page.model.set_rows(self.rows[50:])
        self.pump(0.4)
        self.assertEqual(self.asked, [])
        self.assertLess(self.color_of_first().red() - self.color_of_first().green(), 30)

    def test_author_in_the_tooltip(self):
        from PySide6.QtCore import Qt
        from steam_idle.qt_ui.models import COL_NAME
        pics = self.win.pictures
        self.pump(8, lambda: pics.get(100) is not None)
        tip = lambda: self.page.model.index(0, COL_NAME).data(Qt.ItemDataRole.ToolTipRole)   # noqa: E731
        self.assertNotIn("SteamGridDB", tip())
        self.pump(8, lambda: 101 in pics.finder._wait_until)     # its round is over: no more notes about 100
        pics.store.write_notes({100: {"src": gp.SRC_SGDB, "by": "Ada"}})
        self.assertIn("Ada (SteamGridDB)", tip())

    def test_settings_block(self):
        from steam_idle.qt_ui import settings_parts as sp
        self.pump(8, lambda: self.win.pictures.get(100) is not None)
        self.win.switchTo(self.win.settings_page)
        self.win.settings_page.open("library")
        part = self.win.settings_page.pages["library"].parts()["pictures"]
        part.tick()
        self.pump(5, lambda: "1 pictures" in part.state.text())
        self.assertIn("1 pictures", part.state.text())
        self.win.pictures.finder.error = gp.ERR_KEY
        part.tick()
        self.assertIn("does not accept", part.problem.text())
        with mock.patch.object(sp, "ask", return_value=True):
            part._clear()
        self.assertFalse(self.win.pictures.store.has(100))


if __name__ == "__main__":
    unittest.main()
