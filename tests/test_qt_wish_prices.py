"""The wishlist in the window: list, filters, the wish for one game, settings (v3.3.3)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, kept, wish_prices as wp
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.wishlist import WishItem

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ME = "76561197960287930"


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtWishTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import window as qw, wish_dialog
        self.wd = wish_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        now = time.time()
        items = [WishItem(1, "Alpha & Co", 499, 1999, 75, "4,99€", "19,99€", discount_end=int(now + 9000)), WishItem(2, "Beta", 2999, 2999, 0, "29,99€", "29,99€"),
                 WishItem(3, "Gamma", None)]
        kept.save_wishlist(ME, items, now)
        book = wp.Book(wishes={2: wp.Wish(1500, "EUR", 40)})
        book.learn(items, "DE", now)
        wp.save(cfg.DATA_DIR / wp.FILE, {ME: book})
        self.win = qw.MainWindow(Settings(language="en", steam_id=ME, wishlist_country="DE"), Translator("en"))
        self.win.resize(1300, 900)
        self.win.live.post = lambda fn: fn()
        self.addCleanup(self.win.deleteLater)
        self.desk = self.win.live.engine.wishes
        self.desk.post = lambda fn: jobs.append(fn)
        jobs = []
        self.desk.wake()
        end = time.monotonic() + 5
        while not jobs and time.monotonic() < end:
            time.sleep(0.01)
        jobs[0]()
        self.app.processEvents()

    def dialog(self):
        dialog = self.wd.WishlistDialog(self.win)
        self.addCleanup(dialog.on_close)
        return dialog

    def names(self, dialog):
        return [r.item.display_name for r in dialog.table.model.rows()]

    def test_list_and_filters(self):
        d = self.dialog()
        self.assertEqual(self.names(d), ["Alpha & Co", "Beta", "Gamma"])
        columns = d.table.model.columns
        self.assertEqual([columns[5].text(r) for r in d.table.model.rows()], ["", "≤ 15.00 € · ≥ 40 %", ""])
        self.assertIn("3 games, 1 on sale, 1 fit", d.status.text())
        for index, expected in ((1, ["Alpha & Co"]), (2, ["Alpha & Co"]), (3, ["Beta"]), (0, ["Alpha & Co", "Beta", "Gamma"])):
            d.which.setCurrentIndex(index)
            self.assertEqual(self.names(d), expected)
        d.search.setText("bet")
        self.assertEqual(self.names(d), ["Beta"])

    def test_the_wish_for_one_game(self):
        d = self.dialog()
        with mock.patch.object(self.wd, "show") as shown:
            d.wish_for(d.table.model.rows()[1])
        one = shown.call_args[0][0]
        self.assertEqual((one.most.value(), one.cut.value(), one.currency), (15.0, 40, "EUR"))
        one.most.setValue(30)
        one.save()
        row = next(r for r in self.desk.view.rows if r.appid == 2)
        self.assertEqual((row.wish.most, row.why), (3000, wp.WISH))
        self.assertEqual(d.table.model.columns[5].text(d.table.model.rows()[1]), "≤ 30.00 € · ≥ 40 %")
        self.assertEqual(len(d.line_menu(row).menuActions()), 3)
        d.line_menu(row).menuActions()[2].trigger()
        self.assertTrue(next(r for r in self.desk.view.rows if r.appid == 2).wish.empty)

    def test_rules_change_the_list_at_once(self):
        d = self.dialog()
        self.win.live.engine.options_changed = mock.Mock()
        self.win.settings.wishlist_min_discount = 90
        self.desk.options_changed()
        self.assertEqual([r.why for r in d.table.model.rows()], ["", "", ""])

    def test_the_button_and_the_settings(self):
        dialog = self.wd.open_wishlist(self.win)
        self.app.processEvents()
        self.assertTrue(dialog.isVisible() or dialog.isModal())
        dialog.open_options()
        self.app.processEvents()
        self.assertIs(self.win.stackedWidget.currentWidget(), self.win.settings_page)

    def test_every_language(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            text = self.wd.status_text(t, self.desk) + "".join(self.wd.low_text(t, r) + self.wd.wish_text(t, r) for r in self.desk.view.rows)
            self.assertNotIn("{", text)


if __name__ == "__main__":
    unittest.main()
