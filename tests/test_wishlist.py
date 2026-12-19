"""Tests for the wishlist and deal alarm (checklist item E)."""

import io
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import wishlist as wl  # noqa: E402

ITEMS = {"response": {"store_items": [
    {"appid": 440, "id": 440, "name": "Team Fortress 2", "is_free": True},
    {"appid": 1091500, "name": "Cyberpunk 2077", "best_purchase_option": {
        "final_price_in_cents": "1799", "original_price_in_cents": "5999", "formatted_final_price": "17,99€",
        "formatted_original_price": "59,99€", "discount_pct": 70,
        "active_discounts": [{"discount_end_date": 1799085600}]}},
    {"appid": 620, "name": "Portal 2", "best_purchase_option": {
        "final_price_in_cents": "969", "formatted_final_price": "9,69€", "discount_pct": 0}},
    {"appid": 10, "name": "Counter-Strike", "best_purchase_option": {
        "final_price_in_cents": "409", "original_price_in_cents": "819", "formatted_final_price": "4,09€",
        "formatted_original_price": "8,19€", "discount_pct": 50}},
]}}


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def opener_for(*payloads):
    calls = []

    def opener(req, timeout=0):
        calls.append(req.full_url)
        return _Resp(json.dumps(payloads[min(len(calls), len(payloads)) - 1]).encode())
    return opener, calls


class WishlistTests(unittest.TestCase):
    def test_parse_wishlist(self):
        data = {"response": {"items": [{"appid": 10, "priority": 1, "date_added": 5}, {"appid": 10}, {"appid": "x"},
                                       {"appid": 620, "priority": 2}]}}
        self.assertEqual([(i.appid, i.priority) for i in wl.parse_wishlist(data)], [(10, 1), (620, 2)])
        self.assertEqual(wl.parse_wishlist({"response": {}}), [])

    def test_parse_items_prices(self):
        items = wl.parse_items(ITEMS)
        cp = items[1091500]
        self.assertEqual((cp.final_cents, cp.original_cents, cp.discount_pct), (1799, 5999, 70))
        self.assertEqual(cp.discount_end, 1799085600)
        self.assertTrue(items[440].is_free)
        self.assertEqual(items[440].price_text, "Free")
        self.assertEqual(items[620].original_cents, 969)
        self.assertFalse(items[620].on_sale)

    def test_is_deal_rules(self):
        items = wl.parse_items(ITEMS)
        self.assertTrue(wl.is_deal(items[1091500], 50, 0))
        self.assertFalse(wl.is_deal(items[1091500], 80, 0))
        self.assertTrue(wl.is_deal(items[1091500], 80, 18))      # price rule: 17.99 <= 18
        self.assertFalse(wl.is_deal(items[620], 0, 20))          # not discounted -> never a deal
        self.assertFalse(wl.is_deal(items[440], 50, 0))          # free-to-play, no price

    def test_new_deals_reported_once_and_again_after_sale(self):
        items = list(wl.parse_items(ITEMS).values())
        fresh, rep = wl.new_deals(items, {}, 50, 0)
        self.assertEqual([i.appid for i in fresh], [1091500, 10])  # biggest discount first
        fresh2, rep2 = wl.new_deals(items, rep, 50, 0)
        self.assertEqual(fresh2, [])
        cheaper = wl.parse_items(ITEMS)
        cheaper[10].final_cents = 300
        fresh3, _ = wl.new_deals(list(cheaper.values()), rep2, 50, 0)
        self.assertEqual([i.appid for i in fresh3], [10])          # new price -> reported again
        cheaper[1091500].discount_pct = 0
        _, rep4 = wl.new_deals(list(cheaper.values()), rep2, 50, 0)
        self.assertNotIn(1091500, rep4)                            # sale over -> forgotten

    def test_fetch_and_batches(self):
        wish = {"response": {"items": [{"appid": a} for a in range(1, 61)]}}
        opener, calls = opener_for(wish)
        got = wl.fetch_wishlist("76561197960287930", "k" * 32, opener=opener)
        self.assertEqual(len(got), 60)
        self.assertIn("key=" + "k" * 32, calls[0])
        opener, calls = opener_for(ITEMS)
        prices = wl.fetch_prices([w.appid for w in got], "DE", opener=opener, sleep=lambda s: None)
        self.assertEqual(len(calls), 2)                            # 50 + 10
        self.assertIn("country_code", calls[0].replace("%22", ""))
        self.assertIn(1091500, prices)

    def test_alert_file_roundtrip_and_due(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / wl.ALERTS_FILE
            self.assertEqual(wl.load_alerts(p), {})
            wl.save_alerts(p, {10: 409}, 1000.0)
            self.assertEqual(wl.load_alerts(p), {10: 409})
            self.assertEqual(wl.load_last_check(p), 1000.0)
        self.assertFalse(wl.is_due(0, 0))
        self.assertTrue(wl.is_due(0, 6, now=6 * 3600))
        self.assertFalse(wl.is_due(100, 6, now=200))

    def test_normalizers_and_country(self):
        self.assertEqual(wl.country_from_locale("de_DE"), "DE")
        self.assertEqual(wl.country_from_locale("en-GB"), "GB")
        self.assertEqual(wl.country_from_locale("C"), "US")
        self.assertEqual(wl.normalize_country(" de "), "DE")
        self.assertEqual(wl.normalize_country("Germany"), "")
        self.assertEqual(wl.normalize_price("4,99"), 4.99)
        self.assertEqual(wl.normalize_discount("150"), 100)
        self.assertEqual(wl.normalize_hours("-3"), 0)


class WishlistWindowTests(unittest.TestCase):
    def test_window_lists_wishlist_and_logs_deals(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       steam_id="76561197960287930"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    wish = wl.parse_wishlist({"response": {"items": [{"appid": 10}, {"appid": 620}, {"appid": 1091500}]}})
                    with mock.patch.object(app_mod.wishlist, "fetch_wishlist", lambda *a, **k: wish), \
                            mock.patch.object(app_mod.wishlist, "fetch_prices",
                                              lambda ids, *a, **k: wl.parse_items(ITEMS)), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_wishlist()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def find(widget, cls):
                            for child in widget.winfo_children():
                                if child.winfo_class() == cls:
                                    return child
                                hit = find(child, cls)
                                if hit is not None:
                                    return hit
                            return None

                        btn = [b for b in win.winfo_children()[0].winfo_children()[-1].winfo_children()
                               if str(b.cget("text")) == app.t("wish_check_now")][0]
                        btn.invoke()
                        tree = find(win, "Treeview")
                        end = time.monotonic() + 5
                        while time.monotonic() < end and not tree.get_children():
                            root.update()
                            time.sleep(0.02)
                        root.update()
                        self.assertEqual(list(tree.get_children()), ["1091500", "10", "620"])
                        self.assertIn("deal", tree.item("1091500", "tags"))
                        self.assertEqual(wl.load_alerts(Path(tmp) / wl.ALERTS_FILE), {1091500: 1799, 10: 409})
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
