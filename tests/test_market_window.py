"""The inventory and market window of the classic interface, with a desk that never asks Steam."""
import gc
import os
import queue
import sys
import tempfile
import types
import unittest
from unittest import mock

from steam_idle import cache_store, market as mk
from steam_idle.i18n import Translator

from tests.test_market import make_desk

try:
    import tkinter as tk
    from steam_idle import market_window as mw
except ImportError:
    tk = None


@unittest.skipIf(tk is None or (sys.platform.startswith("linux") and not os.environ.get("DISPLAY")), "needs a display")
class MarketWindowTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        root.withdraw()
        self.addCleanup(self._forget)
        self.addCleanup(root.destroy)
        self.desk, self.client, self.s = make_desk(tmp.name)
        self.app = types.SimpleNamespace(root=root, t=Translator("de"), settings=self.s, events=queue.Queue(),
                                         _save_settings=lambda _s: None)
        self.desk.t = self.app.t
        self.win = mw.MarketWindow(self.app, self.desk)
        self.wait()

    def _forget(self):
        """Free the Tk interpreter here: Tcl ends the whole process (Tcl_AsyncDelete) when the
        garbage collector does it later inside a thread of another test."""
        self.win = self.app = self.desk = self.client = None
        gc.collect()

    def wait(self):
        self.desk.join()
        while not self.app.events.empty():
            self.app.events.get()[1]()
        self.app.root.update()

    def test_lists(self):
        self.assertEqual(len(self.win.items.get_children()), 5)
        self.win.tabs.select(1)
        self.app.root.update()
        self.wait()
        self.assertEqual(len(self.win.badges.get_children()), 2)
        self.win.badges.selection_set("440")
        self.win.show_set()
        self.wait()
        self.assertIn("✗ Blue & Green", self.win.cards_text.get())
        self.win.tabs.select(2)          # boosters
        self.app.root.update()
        self.wait()
        self.assertEqual(len(self.win.boosters.get_children()), 3)
        self.win.tabs.select(3)
        self.app.root.update()
        self.wait()
        self.assertEqual(len(self.win.listings.get_children()), 2)
        self.win._sort_by("items", 3)
        self.win._sort_by("items", 3)
        self.assertEqual(self.win.items.get_children()[0].split("|")[0], "753-Gems")

    def test_sale_only_after_yes(self):
        self.win.suggest()
        with mock.patch.object(mw.messagebox, "showwarning") as warned:
            self.win.sell()
        self.assertTrue(warned.called)
        self.s.market_sell_enabled = True
        for answer, sold in ((False, 0), (True, 2)):
            with mock.patch.object(self.win, "ask_list", lambda *_a, a=answer: a):
                self.win.suggest()
                self.win.sell()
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
        self.win.refresh()
        self.win.listings.selection_set("11")
        self.win.boosters.selection_set("620")
        for answer, sent in ((False, []), (True, ["reprice", "create"])):
            with mock.patch.object(self.win, "ask_list", lambda *_a, a=answer: a):
                self.win.reprice()
                self.wait()
                self.wait()
                self.win.create()
                self.wait()
            self.assertEqual([x[0] for x in self.client.sent if x[0] != "price"], sent)

    def test_options_are_cleaned(self):
        self.assertEqual(set(self.win.controls), set(mk.DEFAULTS))
        self.assertEqual(self.win._put("market_undercut", 99999), 1000)
        self.assertEqual(self.s.market_undercut, 1000)


if __name__ == "__main__":
    unittest.main()
