"""The inventory and market dialog of the Qt window, with a desk that never asks Steam."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

from steam_idle import cache_store, market as mk, market_desk as md
from steam_idle.config import Settings
from steam_idle.i18n import Translator

from tests.test_market import make_desk

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class MarketDialogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import market_dialog, window as qw
        self.md = market_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None)):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", free_sessionid="sid", free_steam_login_secure="76561197960265729%7C%7Cx")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1400, 900)
        self.win.show()
        self.desk, self.client, _ = make_desk(tmp.name)
        self.desk._options = lambda: self.win.settings
        self.dialog = market_dialog.MarketDialog(self.win, self.desk)
        self.dialog.show()
        self.wait()

    def tearDown(self):
        self.dialog.close()
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    def wait(self):
        self.desk.join()
        self.spin()

    def test_lists_and_tabs(self):
        self.assertEqual(len(self.dialog.items.model.rows()), 5)
        self.dialog.set_tab("badges")
        self.wait()
        self.assertEqual(len(self.dialog.badges.model.rows()), 2)
        self.dialog.badges.select(lambda b: b.appid == 440)
        self.dialog.show_set()
        self.wait()
        self.assertEqual(len(self.dialog.cards.model.rows()), 3)
        self.dialog.set_tab("boosters")
        self.wait()
        self.assertEqual(len(self.dialog.boosters.model.rows()), 3)
        self.dialog.set_tab("listings")
        self.wait()
        self.assertEqual(len(self.dialog.listings.model.rows()), 2)
        self.assertEqual({x[0] for x in self.client.sent}, {"price"})

    def test_exchange_bot(self):
        from steam_idle import trade_stock as ts
        d = self.dialog
        d.set_tab("badges")
        self.wait()
        d.buttons["mk_trade_load"].click()
        self.wait()
        self.assertEqual(self.desk.trader.asked, ["list"])
        d.badges.select(lambda b: b.appid == 440)
        d.show_set()
        with mock.patch.object(self.md.webbrowser, "open") as opened:
            d.buttons["mk_trade_open"].click()              # links work while something runs
            d.buttons["mk_trade_matcher"].click()
        self.assertEqual([c.args[0] for c in opened.call_args_list], [ts.game_url(440), ts.MATCHER_URL])
        self.wait()
        self.assertEqual(self.desk.trader.asked, ["list", 440])
        last = len(d.badges.model.columns) - 1
        self.assertFalse(d.badges.table.isColumnHidden(last))
        self.s.market_trade_bot = False
        d.refresh()
        self.assertTrue(d.badges.table.isColumnHidden(last))
        self.assertFalse(d.buttons["mk_trade_load"].isVisible())
        self.s.market_trade_bot = True
        d.refresh()
        self.assertTrue(d.buttons["mk_trade_load"].isVisible())
        d.controls["market_trade_filter"].setCurrentIndex(mk.TRADE_FILTERS.index("complete"))
        d.refresh()
        self.assertEqual([b.appid for b in d.badges.model.rows()], [440])

    def test_switched_off_leads_to_the_options(self):
        self.dialog.suggest()
        self.assertEqual([i.hash_name for i in self.dialog.chosen()], ["440-Red Spy"])
        self.dialog.sell()
        self.assertEqual(self.dialog.stack.currentIndex(), self.md.TABS.index("options"))
        self.assertFalse(self.desk.busy)

    def test_sale_only_after_yes(self):
        self.s.market_sell_enabled = True
        for answer, sold in ((0, 0), (1, 2)):
            with mock.patch.object(self.md.PlanDialog, "exec", lambda _self, a=answer: a):
                self.dialog.suggest()
                self.dialog.sell()
                self.wait()
                self.wait()
            self.assertEqual(sum(x[0] == "sell" for x in self.client.sent), sold)

    def test_new_price_and_boosters_only_after_yes(self):
        self.s.market_sell_enabled = self.s.market_destroy_enabled = True
        self.s.market_min_price = 0.01
        for load in (self.desk.load_listings, self.desk.load_boosters):
            load()
            self.wait()
        self.desk.listings = [mk.replace(x, price=10, net=8) for x in self.desk.listings]
        self.dialog.refresh()
        self.dialog.listings.select(lambda x: x.listing_id == "11")
        self.dialog.boosters.select(lambda b: b.appid == 620)
        for answer, sent in ((0, []), (1, ["reprice", "create"])):
            with mock.patch.object(self.md.PlanDialog, "exec", lambda _self, a=answer: a):
                self.dialog.reprice()
                self.wait()
                self.wait()
                self.dialog.create()
                self.wait()
            self.assertEqual([x[0] for x in self.client.sent if x[0] != "price"], sent)

    def test_options(self):
        c = self.dialog.controls
        self.assertEqual(set(c), {k for k, _ in md.BASIC_OPTIONS + md.MORE_OPTIONS})
        c["market_strategy"].setCurrentIndex(mk.STRATEGIES.index("median"))
        c["market_keep_copies"].setValue(3)
        self.dialog.kind_boxes["foil"].setChecked(True)
        c["market_min_price"].setValue(0.25)
        self.assertEqual((self.s.market_strategy, self.s.market_keep_copies, self.s.market_kinds,
                          self.s.market_min_price), ("median", 3, "card,foil", 0.25))


if __name__ == "__main__":
    unittest.main()
