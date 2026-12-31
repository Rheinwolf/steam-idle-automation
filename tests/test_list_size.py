"""v3.0.5: whole rows only, zoom steps that fit. v3.7.6: every list fills its page, whatever the window or the zoom."""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    from PySide6.QtWidgets import QWidget
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

if HAVE_QT and sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


PAGES = ("playtime", "achievements", "free", "store", "saves", "media", "inventory")


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class ListSizeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.library import KIND_GAME
        from steam_idle.progress import Row
        from steam_idle.qt_ui import window
        cls.old_dir = cfg.DATA_DIR
        cls.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)     # Windows: the cache is still open
        cfg.set_data_dir(Path(cls.tmp.name))
        cls.app = QApplication.instance() or QApplication([])
        begin = mock.patch.object(window.MainWindow, "_begin", lambda self: None)
        begin.start()
        cls.addClassCleanup(begin.stop)
        cls.win = window.MainWindow(cfg.Settings(language="en", close_action="quit"), Translator("en"))
        cls.rows = [Row(100 + i, f"Game {i}", KIND_GAME, "open", 1.0, 0.1) for i in range(400)]
        cls.win.resize(1300, 760)
        cls.win.show()

    @classmethod
    def tearDownClass(cls):
        cls.win.close()
        cls.win.deleteLater()
        cls.pump(0.1)
        cfg.set_data_dir(cls.old_dir)
        cls.tmp.cleanup()

    def setUp(self):
        for key in ("qt_zoom_snap", "qt_zoom_rows", "qt_list_zoom",
                    "qt_scroll_snap", "qt_smooth_scroll"):
            self.win.set_option(key, getattr(cfg.Settings(), key))
        self.win.overview.model.set_rows(self.rows)

    @classmethod
    def pump(cls, seconds=0.15):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            cls.app.processEvents()
            time.sleep(0.002)

    @classmethod
    def settled(cls, height):
        """The height once it has stopped moving. A slow machine is still busy with the change before (Windows: 227 instead of 188)."""
        end, since, last = time.monotonic() + 10, time.monotonic(), height()
        while time.monotonic() < end and time.monotonic() - since < 0.4:
            cls.pump(0.02)
            if height() != last:
                since, last = time.monotonic(), height()
        return last

    def table(self, name):
        self.win.open_page(name)
        self.pump()
        return self.win.stackedWidget.currentWidget().table

    def look_at_all(self, names):
        for name in names:
            self.table(name)

    def shown(self, table):
        rows, rest = divmod(table.viewport().height(), table.verticalHeader().defaultSectionSize())
        self.assertEqual(rest, 0, "a row is cut")
        return rows

    def rest(self, bar, value):
        """A busy test machine may need longer than the glide takes."""
        end = time.monotonic() + 5
        while bar.value() != value and time.monotonic() < end:
            self.pump(0.05)
        self.assertEqual(bar.value(), value, (bar.minimum(), bar.maximum()))

    def gap(self, table):
        """Pixels between the frame of the list and the first thing below it, or the edge of its page."""
        page, room = self.win.stackedWidget.currentWidget(), table.room
        bottom = room.mapTo(page, room.rect().bottomLeft()).y() + 1
        below = [page.height()]
        for w in page.findChildren(QWidget):
            top = w.mapTo(page, w.rect().topLeft()).y()
            left = w.mapTo(page, w.rect().topLeft()).x()
            if w.isVisible() and w.height() and top >= bottom and left < room.mapTo(page, room.rect().topRight()).x():
                below.append(top)
        return min(below) - bottom

    def test_every_list_goes_down_to_the_edge_in_every_window_and_zoom(self):
        self.addCleanup(self.win.resize, 1300, 760)
        for width, height in ((1300, 760), (1100, 700), (1920, 1040), (2560, 1400)):
            self.win.resize(width, height)
            for name in PAGES:
                table = self.table(name)
                heights = set()
                for zoom in (70, 108, 115, 160, 250):
                    self.win.set_option("qt_list_zoom", zoom)
                    self.pump(0.03)
                    with self.subTest(page=name, window=(width, height), zoom=zoom):
                        self.assertLessEqual(self.gap(table), 30)       # the usual edge of a page
                        self.assertEqual(table.width(), table.room.width())
                        self.assertLess(table.room.height() - table.height(), table.room.row())
                    heights.add(table.room.height())
                self.assertEqual(len(heights), 1, f"{name}: the zoom moved the frame")

    def test_old_settings_do_not_make_a_list_shorter(self):
        old = {"qt_list_same": True, "qt_list_where": "all", "qt_list_rows": 3, "qt_list_seen": {"free": [[1280, 720, 600]]}}
        cfg.CONFIG_FILE.write_text(json.dumps(old), encoding="utf-8")
        s = cfg.load_settings()
        self.assertFalse([key for key in old if hasattr(s, key)])

    def test_no_row_is_cut_whatever_the_window_or_the_zoom(self):
        table = self.table("playtime")
        self.addCleanup(self.win.resize, 1300, 760)
        for height, zoom in ((700, 115), (723, 101), (751, 87), (788, 133)):
            self.win.resize(1300, height)
            self.win.set_option("qt_list_zoom", zoom)
            self.pump()
            with self.subTest(height=height, zoom=zoom):
                self.assertGreater(self.shown(table), 0)
                bar = table.verticalScrollBar()
                self.assertEqual(bar.maximum() % table.room.row(), 0)       # the end of the list as well
        self.win.set_option("qt_zoom_snap", False)
        self.assertEqual(table.height(), table.room.height())

    def test_a_zoom_step_shows_one_row_more_or_fewer(self):
        table = self.table("playtime")
        rows = self.shown(table)
        for step, change in ((-1, 1), (-1, 1), (1, -1), (1, -1)):
            self.win.zoom_lists(step)
            self.pump(0.05)
            rows += change
            self.assertEqual(self.shown(table), rows)
            # and hardly any room is left over
            self.assertLess(table.room.height() - table.height(), table.room.row())
        self.win.set_option("qt_zoom_rows", 2)
        self.win.zoom_lists(-1)
        self.pump(0.05)
        self.assertEqual(self.shown(table), rows + 2)
        self.win.zoom_lists(0)
        self.assertEqual(self.win.settings.qt_list_zoom, 115)
        for step, end in ((1, 250), (-1, 70)):
            for _i in range(60):
                self.win.zoom_lists(step)
            self.assertEqual(self.win.settings.qt_list_zoom, end)
            self.pump(0.05)
            self.shown(table)
        self.win.set_option("qt_zoom_snap", False)      # the even steps of before
        self.win.zoom_lists(1)
        self.assertEqual(self.win.settings.qt_list_zoom, 80)

    def test_a_dragged_list_comes_to_rest_on_a_whole_row(self):
        from steam_idle.qt_ui import scrolling
        table = self.table("playtime")
        bar, row = table.verticalScrollBar(), table.room.row()
        bar.setValue(10 * row + 5)
        self.rest(bar, 10 * row)
        engine = scrolling.engine_of(table.scrollDelagate)
        engine.glide_to(20 * row)
        bar.setValue(12 * row + 5)          # taken by hand in the middle of a glide
        self.rest(bar, 12 * row)
        self.win.set_option("qt_scroll_snap", "pixel")
        bar.setValue(10 * row + 5)
        self.pump(0.4)
        self.assertEqual(bar.value(), 10 * row + 5)

    def test_two_tables_share_the_height_of_one(self):
        page = self.win.overview
        table = self.table("playtime")
        one = self.settled(page.stack.height)
        low = page.lower or page._make_lower()
        low.model.set_rows(self.rows[:50])
        low.show()
        page.stack.share()
        try:
            self.assertEqual(self.settled(page.stack.height), one)
            self.assertGreater(self.shown(table), 0)
            self.assertGreater(self.shown(low.table), 0)
        finally:
            low.hide()
            self.pump()


if __name__ == "__main__":
    unittest.main()
