"""The counter left of the titles (v4.1.9): shows the place in the list and sorts nothing. No network, no Steam."""
import importlib.util
import os
import sys
import time
import unittest
from unittest import mock

from steam_idle.config import Settings
from steam_idle.freepackages import FreeItem
from steam_idle.i18n import Translator
from steam_idle.library import KIND_GAME
from steam_idle.progress import Row

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
NAMES = ("Celeste", "Astro", "Braid", "Doom")


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtWindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import window as qw
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None)):
            p.start()
            self.addCleanup(p.stop)
        self.win = qw.MainWindow(Settings(language="en"), Translator("en"))
        self.win.resize(1280, 820)
        self.win.show()
        self.spin()

    def tearDown(self):
        self.win._leaving = True     # no questions
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    @staticmethod
    def shown(model):
        return [(model.index(i, 0).data(), model.index(i, 1).data()) for i in range(model.rowCount())]

    def click_header(self, table, column):
        from PySide6.QtCore import QPoint, Qt
        from PySide6.QtTest import QTest
        head = table.horizontalHeader()
        QTest.mouseClick(head.viewport(), Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier,
                         QPoint(head.sectionViewportPosition(column) + head.sectionSize(column) // 2, head.height() // 2))
        self.spin()

    def check(self, table, model):
        """A click on "#" changes neither the order of the program nor one chosen at another column."""
        from PySide6.QtCore import Qt
        head = table.horizontalHeader()
        plain = [(str(i), n) for i, n in enumerate(NAMES, 1)]
        self.assertEqual(self.shown(model), plain)
        self.click_header(table, 0)
        self.assertEqual((self.shown(model), head.sortIndicatorSection()), (plain, -1))
        head.setSortIndicator(1, Qt.SortOrder.DescendingOrder)
        turned = [("1", "Doom"), ("2", "Celeste"), ("3", "Braid"), ("4", "Astro")]
        self.assertEqual(self.shown(model), turned)
        for _ in range(3):
            self.click_header(table, 0)
            self.assertEqual((self.shown(model), head.sortIndicatorSection(), head.sortIndicatorOrder()),
                             (turned, 1, Qt.SortOrder.DescendingOrder))

    def test_library(self):
        from steam_idle.qt_ui.models import COL_NAME, COL_PLACE
        page = self.win.overview
        page.model.set_rows([Row(100 + i, n, KIND_GAME, "open", 1.0, 0.1) for i, n in enumerate(NAMES)])
        self.spin()
        self.check(page.table, page.model)
        self.assertNotIn(COL_PLACE, page.column_search.columns)
        page.column_search.box(COL_NAME).setText("r")
        page.apply_search()
        self.assertEqual(self.shown(page.model), [("1", "Braid"), ("2", "Astro")])

    def test_free_packages(self):
        free = self.win.free
        self.win.switchTo(free)
        items = [FreeItem(appid=i, subid=i, name=n) for i, n in enumerate(NAMES, 1)]
        free.free.items, free.free.total = items, len(items)
        with mock.patch.object(self.win.live, "post"):       # the engine would sort by its own menu
            free.on_view(free.free._build_view())
            free.list.set_rows([(item, "waiting", "") for item in items])
            self.spin()
            self.check(free.table, free.list.model)

    def test_switch(self):
        tables = (self.win.overview.table, self.win.free.table)
        for on in (False, True):
            self.win.set_option("row_numbers", on)
            self.assertEqual([t.isColumnHidden(0) for t in tables], [not on] * 2)


if __name__ == "__main__":
    unittest.main()
