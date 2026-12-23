"""The Inventory tab of the classic interface, with a desk that never asks Steam."""
import gc
import os
import queue
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, inventory as inv, market as mk
from steam_idle.i18n import Translator

from tests.test_inventory import make_desk

try:
    import tkinter as tk
    from tkinter import ttk
    from steam_idle import inventory_tab as it, market_window as mw
except ImportError:
    tk = None


@unittest.skipIf(tk is None or (sys.platform.startswith("linux") and not os.environ.get("DISPLAY")), "needs a display")
class InventoryTabTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = tmp.name
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        root.withdraw()
        self.addCleanup(self._forget)
        self.addCleanup(root.destroy)
        self.desk, self.client, self.s = make_desk(tmp.name)
        self.app = types.SimpleNamespace(root=root, t=Translator("en"), settings=self.s, events=queue.Queue(),
                                         _save_settings=lambda _s: None, _sync_free_vars_to_settings=lambda: None,
                                         _account_busy=False, _stop_tools={})
        frame = ttk.Frame(root)
        frame.pack(fill="both", expand=True)

        def open_desk(_settings, _t, *, changed, allowed):
            self.desk.changed, self.desk.allowed = changed, allowed
            return self.desk
        for p in (mock.patch.object(inv, "open_desk", open_desk),
                  mock.patch.object(it.messagebox, "askyesno", lambda *_a, **_k: True),
                  mock.patch.object(it.messagebox, "showwarning", lambda _t, text, **_k: self.told.append(text))):
            p.start()
        self.addCleanup(mock.patch.stopall)
        self.told = []
        self.tab = it.InventoryTab(self.app, frame)
        self.tab.shown()
        self.wait()

    def _forget(self):
        """Free the Tk interpreter here, see test_market_window."""
        self.tab = self.app = self.desk = self.client = None
        gc.collect()

    def wait(self):
        self.desk.join()
        while not self.app.events.empty():
            self.app.events.get()[1]()
        self.app.root.update()

    def price(self):
        for i in self.desk.items:
            if i.marketable:
                self.desk.book.put(i.market_key, self.desk.currency, mk.Price(50, 50, 10, time.time()))

    def test_lists_and_filter(self):
        self.assertEqual(len(self.tab.items.get_children()), 8)
        self.assertEqual(len(self.tab.games.get_children()), 5)
        self.tab.games.selection_set(["Counter-Strike 2"])
        self.tab.show_game()
        self.assertEqual(len(self.tab.items.get_children()), 3)
        self.tab.set_filter("state", "locked")
        self.assertEqual(self.tab.items.get_children(), ("730:Service Medal|00",))
        self.tab.reset()
        self.assertEqual(self.s.inventory_filter, {})
        self.assertEqual(len(self.tab.items.get_children()), 8)

    def test_sells_what_is_shown_after_a_yes(self):
        self.price()
        self.tab.set_filter("game", "Counter-Strike 2")
        asked = []

        def no(_self, _title, _head, rows, _yes):
            asked.append(rows)
            return len(asked) > 1
        with mock.patch.object(mw.MarketWindow, "ask_list", no):
            self.tab.sell_all()
            self.wait()
            self.assertFalse([x for x in self.client.sent if x[0] == "sell"])
            self.tab.sell_all()
            self.wait()
            self.wait()
        self.assertIn("3 × Glove Case", asked[0])
        self.assertEqual([x[1] for x in self.client.sent if x[0] == "sell"][:1], ["904"])
        self.assertEqual(len(self.tab.sold.get_children()), 4)

    def test_protect_options_and_file(self):
        self.tab.items.selection_set(["730:Glove Case|11"])
        self.tab.protect()
        self.assertEqual(self.s.inventory_protect, ["730:Glove Case"])
        self.tab.never_sell()
        self.assertEqual((self.s.market_exclude, self.tab.controls["market_exclude"].get()), ("730", "730"))
        self.assertEqual(set(self.tab.controls), {k for k, _kind in inv.SELL_OPTIONS + inv.MORE_OPTIONS
                                                  + inv.VIEW_OPTIONS})
        self.assertEqual(self.tab._put("inventory_fresh_hours", 500), 72)
        self.tab.set_filter("game", "Counter-Strike 2")
        self.tab.sell_all()
        self.assertEqual(self.told, [self.app.t("inv_nothing")])
        target = Path(self.dir) / "out.csv"
        self.tab.write_csv(target)
        self.assertEqual(len(target.read_text(encoding="utf-8-sig").splitlines()), 4)


if __name__ == "__main__":
    unittest.main()
