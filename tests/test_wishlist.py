"""Tests for the wishlist and deal alarm (checklist item E)."""

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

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

    def test_a_stop_ends_the_questions(self):
        opener, calls = opener_for(ITEMS)
        self.assertEqual(wl.fetch_prices(list(range(1, 200)), "DE", opener=opener, sleep=lambda s: None, stopped=lambda: len(calls) > 0) != {}, True)
        self.assertEqual(len(calls), 1)

    def test_what_was_reported_before_the_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / wl.ALERTS_FILE
            self.assertEqual(wl.load_alerts(p), {})
            p.write_text('{"last_check": 1, "reported": {"10": 409}}', encoding="utf-8")
            self.assertEqual(wl.load_alerts(p), {10: 409})

    def test_normalizers_and_country(self):
        self.assertEqual(wl.country_from_locale("de_DE"), "DE")
        self.assertEqual(wl.country_from_locale("en-GB"), "GB")
        self.assertEqual(wl.country_from_locale("C"), "US")
        self.assertEqual(wl.normalize_country(" de "), "DE")
        self.assertEqual(wl.normalize_country("Germany"), "")
        self.assertEqual(wl.normalize_price("4,99"), 4.99)
        self.assertEqual(wl.normalize_discount("150"), 100)
        self.assertEqual(wl.normalize_hours("-3"), 0)


if __name__ == "__main__":
    unittest.main()
