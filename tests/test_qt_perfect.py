"""Lost 100 % in the window: the list, the button above the achievements, the statistics page and the settings (v3.2.0)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, perfect_games as pg
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ME = "76561197960287930"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtPerfectTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import perfect_dialog, window as qw
        self.pd = perfect_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(pg.set_held, None, pg.options_from({}))
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                      mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        now = time.time()
        rows = (pg.Lost(1, "Alpha & Co", pg.NEW, 10, 14, 10, now), pg.Lost(2, "Beta", pg.GONE, 20, 20, 4, now - 9, muted=True),
                pg.Lost(3, "Gamma", pg.OLD, 5, 9, 5, now - 99), pg.Lost(4, "Delta", pg.NEW, 5, 9, 9, now - 999, back=now))
        pg.save(cfg.DATA_DIR / pg.FILE, {ME: pg.Book(now, {1: 10, 2: 20, 4: 9, 8: 3}, {r.appid: r for r in rows})})
        self.s = Settings(language="en", steam_id=ME, perfect_again="wait")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1300, 900)
        self.win.live.post = lambda fn: fn()
        self.addCleanup(self.win.deleteLater)
        self.desk = self.win.live.engine.perfect
        self.desk.options_changed()
        self.app.processEvents()

    def dialog(self):
        dialog = self.pd.PerfectDialog(self.win)
        self.addCleanup(dialog.on_close)
        return dialog

    def test_the_list(self):
        dialog = self.dialog()
        rows, t = dialog.table.model.rows(), self.win.t
        self.assertEqual([r.name for r in rows], ["Alpha & Co", "Beta", "Gamma", "Delta"])
        self.assertEqual([self.pd.what_text(t, r) for r in rows], ["New achievements (+4)", "Reset", "Open since before the watch", "New achievements (+4)"])
        state = [self.pd.state_text(t, r, dialog.opts) for r in rows]
        self.assertTrue(state[0].startswith("Waits until 2") and state[1].endswith("muted"))
        self.assertEqual((state[2], state[3][:18]), ("Waits for you", "100 % again since "))
        self.assertIn("At 100 %: 2, lost: 3", dialog.status.text())
        self.assertEqual(len(dialog.game_menu(rows[0]).menuActions()), 3)

    def test_hidden_games_stay_away(self):
        self.win.settings.hidden_games = [1]
        dialog = self.dialog()
        self.assertEqual([r.name for r in dialog.table.model.rows()], ["Beta", "Gamma", "Delta"])
        with mock.patch.object(self.pd, "ask", return_value=True), mock.patch.object(self.pd, "tell"):
            dialog.unlock()                         # "all" are the ones in the list
        self.assertEqual([r.appid for r in self.desk.view.rows if r.free], [2, 3])

    def test_unlock_again_asks_first(self):
        dialog = self.dialog()
        with mock.patch.object(self.pd, "ask", return_value=False) as asked, mock.patch.object(self.pd, "tell"):
            dialog.unlock()
            self.assertIn("mode: 3", asked.call_args[0][1])
            self.assertFalse(any(r.free for r in self.desk.view.rows))
            asked.return_value = True
            dialog.unlock([dialog.table.model.rows()[0]])
        self.app.processEvents()
        self.assertEqual([bool(r.free) for r in self.desk.view.rows], [True, False, False, False])
        self.assertEqual(self.pd.state_text(self.win.t, dialog.table.model.rows()[0], dialog.opts), "With the achievements mode")

    def test_button_and_line(self):
        from steam_idle.qt_ui.stats_page import StatsPage
        self.win.pages.make_all()
        page = self.win.overview
        for mode, there in (("achievements", True), ("playtime", False)):
            page.mode = mode
            page._show_perfect()
            self.assertEqual(not page.perfect_btn.isHidden(), there, mode)
        stats = self.win.findChildren(StatsPage)[0]
        stats._show_perfect()
        self.assertEqual((stats.perfect_line.isHidden(), stats.perfect_line.text()), (False, "Lost 100 % (3) …"))

    def test_the_details_for_the_phone(self):
        from steam_idle import remote_details
        block = remote_details.overview(self.win.live.engine.remote_snapshot())["perfect"]
        self.assertEqual((block["open"], block["perfect"], block["again"], [g["appid"] for g in block["games"]]), (3, 2, "wait", [1, 2, 3, 4]))

    def test_every_language(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for r in self.desk.view.rows:
                self.assertNotIn("{", self.pd.state_text(t, r, pg.options_from(self.s)) + self.pd.what_text(t, r))


if __name__ == "__main__":
    unittest.main()
