"""The paid prices in the window: the list, the choice by hand, the line of the statistics and the settings (v3.3.0)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, paid_prices as pp
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.library import Game

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ME = "76561197960287930"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtPaidTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import paid_dialog, window as qw
        self.pd = paid_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(pp.set_known, {}, pp.options_from({}))
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                      mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        now = time.time()

        def buy(n, days, name, cents, kind=pp.BUY, back=False):
            return pp.Buy(str(n), now - days * pp.DAY, kind, cents, "EUR", [pp.Item(x, back) for x in name.split("|")])

        pp.save(cfg.DATA_DIR / pp.FILE, {ME: pp.Book(now, True, [
            buy(1, 3, "Alpha & Co", 1999), buy(2, 400, "Beta|Gamma", 3000), buy(3, 500, "Odd Bundle", 999), buy(4, 600, "Beta - Soundtrack", 499),
            buy(5, 700, "Delta", 500, back=True), buy(6, 800, "Beta", 1000, pp.GIFT)])})
        self.s = Settings(language="en", steam_id=ME)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1300, 900)
        self.win.live.post = lambda fn: fn()
        self.addCleanup(self.win.deleteLater)
        self.engine = self.win.live.engine
        self.engine.games = [Game(1, "Alpha & Co", 30), Game(2, "Beta", 600), Game(3, "Gamma", 60), Game(4, "Delta", 0)]
        self.desk = self.engine.paid
        self.desk.learn(self.engine.games, self.s)
        self.app.processEvents()

    def dialog(self):
        dialog = self.pd.PaidDialog(self.win)
        self.addCleanup(dialog.on_close)
        return dialog

    def test_the_list(self):
        dialog = self.dialog()
        rows, t = dialog.table.model.rows(), self.win.t
        self.assertEqual([f.line.name for f in rows], ["Alpha & Co", "Beta", "Gamma", "Odd Bundle", "Beta - Soundtrack", "Delta", "Beta"])
        state = [self.pd.state_text(t, f, dialog.name_of) for f in rows]
        self.assertTrue(state[0].startswith("Refund until 2"))
        self.assertEqual(state[1:], ["", "", "Game not found", "Extra for Beta", "Refunded", "Gift for someone"])
        self.assertIn("price known for 3 games", dialog.status.text())
        self.assertIn("1 names not matched", dialog.status.text())
        dialog.search.setText("alp")
        self.assertEqual(len(dialog.table.model.rows()), 1)

    def test_the_button_really_opens_the_window(self):
        dialog = self.pd.open_paid(self.win)
        self.app.processEvents()
        self.assertTrue(dialog.isVisible() or dialog.isModal())
        dialog.close()

    def test_hidden_games_stay_away(self):
        self.win.settings.hidden_games = [1]
        self.assertNotIn("Alpha & Co", [f.line.name for f in self.dialog().table.model.rows()])

    def test_choose_the_game_by_hand(self):
        dialog = self.dialog()
        odd = dialog.table.model.rows()[3]
        self.assertEqual([len(dialog.line_menu(f).menuActions()) for f in dialog.table.model.rows()], [4, 4, 4, 3, 4, 4, 1])
        with mock.patch.object(self.pd, "show") as shown:
            dialog.open_line(odd)
        pick = shown.call_args[0][0]
        self.addCleanup(pick.on_close)
        self.assertEqual(len(pick.table.model.rows()), 4)
        with mock.patch.object(self.desk, "assign") as assign:
            pick.take(self.engine.games[3])
        assign.assert_called_once_with("Odd Bundle", 4)

    def test_the_page_of_steam_only_opens(self):
        dialog = self.dialog()
        with mock.patch.object(self.pd.webbrowser, "open") as opened:
            dialog.line_menu(dialog.table.model.rows()[0]).menuActions()[-1].trigger()
        opened.assert_called_once_with(pp.HELP_URL + "1")

    def test_the_line_in_the_statistics(self):
        from steam_idle.qt_ui.stats_page import StatsPage
        self.win.pages.make_all()
        stats = self.win.findChildren(StatsPage)[0]
        stats._show_paid()
        self.assertIn("Paid prices: ", stats.paid_line.text())
        self.assertIn("74.97", stats.paid_line.text())

    def test_every_language(self):
        dialog = self.dialog()
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            self.assertNotIn("{", self.pd.status_text(t, self.desk) + "".join(self.pd.state_text(t, f, dialog.name_of) for f in dialog.table.model.rows()))


if __name__ == "__main__":
    unittest.main()
