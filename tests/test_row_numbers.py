"""The counter left of the titles (v4.1.9): shows the place in the list and sorts nothing. No network, no Steam."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg
from steam_idle.config import Settings
from steam_idle.freepackages import FreeItem
from steam_idle.i18n import Translator
from steam_idle.library import KIND_GAME
from steam_idle.progress import Row

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
NAMES = ("Celeste", "Astro", "Braid", "Doom")


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "needs a display")
class ClassicWindowTest(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme

        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        cfg.save_settings(Settings(steam_path="__nonexistent__", language="en"), cfg.CONFIG_FILE)
        root = tk.Tk()
        self.addCleanup(root.destroy)
        root.withdraw()
        apply_theme(root)
        self.app = App(root)
        self.addCleanup(self.app._dlog.remove_listener, self.app._on_dlog_entry)

    @staticmethod
    def cells(table, n=2):
        return [tuple(str(v) for v in table.tree.item(iid, "values")[:n]) for iid in table._slot_iids]

    def rows(self, names):
        self.app._show_rows([(n, (n, "Game", "1.0", "", "0 %", "Open"), ()) for n in names])

    def test_library_counts_the_shown_rows(self):
        table = self.app.lib_vtable
        self.rows(NAMES)
        self.assertEqual(self.cells(table), [("1", "Celeste"), ("2", "Astro"), ("3", "Braid"), ("4", "Doom")])
        self.rows(sorted(NAMES))                    # another order from the menu: counted from 1 again
        self.assertEqual(self.cells(table), [("1", "Astro"), ("2", "Braid"), ("3", "Celeste"), ("4", "Doom")])
        table.set_filter("name", "e")               # the search boxes still belong to their columns
        table._run_filter()
        self.assertEqual(self.cells(table), [("1", "Celeste")])
        self.assertEqual(table.tree.heading("place", "text"), "#")
        self.assertFalse(str(table.tree.heading("place", "command")))
        self.assertNotIn("place", table._filter_entries)

    def test_place_while_scrolling(self):
        table = self.app.lib_vtable
        self.rows([f"Game {i}" for i in range(1, 2001)])
        table.scroll_to(1233)
        self.assertEqual(self.cells(table)[0], ("1,234", "Game 1234"))

    def test_a_hint_has_no_number(self):
        self.app._render()                          # nothing loaded yet: one line of text instead of games
        (number, text), = self.cells(self.app.lib_vtable)
        self.assertEqual(number, "")
        self.assertTrue(text)

    def test_free_packages(self):
        table = self.app.free_vtable
        entries = [(FreeItem(appid=i, subid=i, name=n), "waiting", "") for i, n in enumerate(NAMES, 1)]
        table.set_data(entries, self.app._format_free_entry, key_fn=lambda e: e[0].key)
        table.set_filter("name", "a")
        table._run_filter()
        self.assertEqual(self.cells(table), [("1", "Astro"), ("2", "Braid")])
        self.assertNotIn("place", table._filter_entries)        # there is nothing to search in a counter

    def test_switch(self):
        app = self.app
        for on in (False, True):
            app.vars["row_numbers"].set(on)
            app._on_window_setting_changed()
            for table in (app.lib_vtable, app.free_vtable):
                shown = str(table.tree.cget("displaycolumns"))
                self.assertEqual("place" in shown, on, shown)
            self.assertIs(cfg.load_settings(cfg.CONFIG_FILE).row_numbers, on)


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
