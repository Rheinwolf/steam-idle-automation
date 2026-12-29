"""v3.2.2: hiding games in the window: right-click, the way back, the page with both lists, the settings."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtHiddenTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import hidden_dialog, window as qw
        self.hd = hidden_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cache_store.close_all)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None)):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", skip_above_hours=26)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1280, 860)
        self.win.live.engine.games = [Game(10, "Alpha", 60), Game(20, "Beta", 120), Game(30, "Gamma", 0)]
        self.win.show()
        self.win.overview.refresh()

    def tearDown(self):
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def look(self):
        """What the counting thread sends to the window, without the thread."""
        self.win.overview.on_snapshot(self.win.live.engine.snapshot("playtime"))
        return self.win.overview.hidden_btn.isHidden()

    def listed(self):
        return sorted(r.appid for r in self.win.live.engine.snapshot("playtime").view.rows)

    def dialog(self):
        shown = []
        with mock.patch.object(self.hd, "show", shown.append):
            self.hd.open_hidden(self.win)
        self.addCleanup(lambda: shown[0].closed or shown[0].done(0))
        return shown[0]

    def names(self, d):
        return [g.name for g in d.table.model.rows()]

    def test_hide_and_undo(self):
        self.spin(0.3)                                       # a small screen (Windows runner: 1024 px) shrinks the window first
        view = self.win.live.engine.snapshot("playtime").view
        self.spin(0.5)                                       # Windows makes the window as narrow as a small screen only now
        bar = self.hd.hide_game(self.win, 10, "Alpha")
        end = time.monotonic() + 5                           # it slides in, on a busy computer later; it goes by itself after 8 s
        while bar.x() + bar.width() > self.win.width() and time.monotonic() < end:
            self.spin()
        self.assertLessEqual(bar.x() + bar.width(), self.win.width())       # "Undo" is not cut off
        snap = self.win.live.engine.snapshot("playtime")
        self.assertEqual((self.listed(), self.s.hidden_games, snap.hidden, snap.hidden_open), ([20, 30], [10], 1, 1))
        self.assertEqual((snap.view.counted, snap.view.fraction), (view.counted, view.fraction))      # it still counts
        self.assertFalse(self.look())
        self.assertEqual(self.win.overview.hidden_btn.text(), "Hidden: 1")
        bar.undo.click()
        self.assertEqual((self.listed(), self.s.hidden_games), ([10, 20, 30], []))
        self.assertTrue(self.look())

    def test_not_in_the_sums_and_no_line(self):
        self.s.hide_sums = self.s.hide_note = False
        self.hd.set_hidden(self.win, [10])
        self.assertEqual(self.win.live.engine.snapshot("playtime").view.counted, 2)
        self.assertTrue(self.look())

    def test_the_menu_offers_it(self):
        overview = self.win.overview
        row = next(r for r in self.win.live.engine.snapshot("playtime").view.rows if r.appid == 20)
        def texts():
            return [a.text() for a in overview.game_menu(row).actions()]

        self.assertIn("Hide game", texts())
        self.s.hidden_games = [20]
        self.assertIn("Show again", texts())

    def test_page_with_both_lists(self):
        d = self.dialog()
        self.assertEqual((d.tab, self.names(d), d.status.text()), ("shown", ["Alpha", "Beta", "Gamma"], "No game is hidden."))
        d.change([10, 30])
        self.assertEqual((self.names(d), self.s.hidden_games), (["Beta"], [10, 30]))
        d.set_tab("hidden")
        self.assertEqual((self.names(d), d.status.text(), d.move_btn.text()), (["Alpha", "Gamma"], "Hidden: 2", "Show again"))
        d.search.setText("gam")
        self.assertEqual(self.names(d), ["Gamma"])
        d.search.setText("")
        d.all_btn.click()
        self.assertEqual((self.names(d), self.s.hidden_games, d.all_btn.isHidden()), ([], [], True))

    def test_the_settings_have_it(self):
        self.win.open_settings("library")
        self.spin()
        self.s.hidden_games = [10]
        for key, value in (("hide_places", ["files"]), ("hide_running", True), ("hide_alone", True), ("hide_sums", False), ("hide_note", False)):
            self.win.set_option(key, value)
            self.assertEqual(getattr(self.s, key), value)
        self.assertEqual(self.listed(), [10, 20, 30])       # hidden among the files only


if __name__ == "__main__":
    unittest.main()
