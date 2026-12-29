"""Price and lowest price for the store page in the browser (v3.2.3)."""
from __future__ import annotations

import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import price_lookup as pl, price_target as pt
from steam_idle.config import Settings

DAY = 86_400.0
NOW = 1_800_000_000.0


class Web:
    """Steam and IsThereAnyDeal, with one game."""

    def __init__(self):
        self.final, self.regular, self.text = 1999, 3999, "19,99€"
        self.low = {"amount": 9.99, "amountInt": 999, "currency": "EUR"}
        self.calls, self.down = [], False

    def __call__(self, req, timeout=0):
        self.calls.append(req.full_url)
        if self.down:
            raise OSError("no network")
        assert timeout <= pl.ASK_SECONDS
        if "GetItems" in req.full_url:
            body = {"response": {"store_items": [{"appid": 620, "best_purchase_option": {
                "final_price_in_cents": str(self.final), "original_price_in_cents": str(self.regular), "formatted_final_price": self.text}}]}}
        elif "lookup" in req.full_url:
            body = {"app/620": "gid"}
        else:
            body = [{"id": "gid", "lows": [{"shop": {"id": 61}, "price": self.low, "cut": 75, "timestamp": "2025-03-12T18:00:00+01:00"}]}]
        return io.BytesIO(json.dumps(body).encode())


class LookupTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder, self.web, self.s = Path(tmp.name), Web(), Settings(itad_key="k")
        self.ask = pl.PriceLookup(lambda: self.s, lambda: self.folder, self.web)
        clock = mock.patch.object(pl.time, "time", lambda: self.now)
        self.now = NOW
        clock.start()
        self.addCleanup(clock.stop)

    def test_price_and_lowest_price(self):
        got = self.ask(620)
        self.assertEqual((got["current"], got["regular"], got["cut"], got["currency"]), (19.99, 39.99, 50, "EUR"))
        self.assertEqual((got["lowest"], got["lowest_kind"], got["lowest_at"]), (9.99, "ever", 1741798800))
        self.assertEqual(len(self.web.calls), 3)
        self.assertEqual(self.ask(620), got)
        self.assertEqual(len(self.web.calls), 3, "the second page is answered from the cache")

    def test_a_younger_sale_is_the_new_lowest(self):
        self.ask(620)
        self.now += 2 * DAY
        self.web.final, self.web.low = 499, dict(self.web.low)
        got = self.ask(620)
        self.assertEqual((got["current"], got["lowest"], got["lowest_at"]), (4.99, 4.99, round(self.now)))

    def test_without_a_key_only_what_was_seen(self):
        self.s.itad_key = ""
        self.assertEqual(self.ask(620)["lowest_kind"], "", "one look is no history")
        self.assertEqual(len(self.web.calls), 1)
        self.now += 2 * DAY
        self.web.final = 3999
        got = self.ask(620)
        self.assertEqual((got["lowest_kind"], got["lowest"], got["since"]), ("seen", 19.99, round(NOW)))

    def test_a_game_without_a_lowest_price_is_not_asked_again_and_again(self):
        self.web.low = {}
        for _ in range(5):
            self.assertEqual(self.ask(620)["lowest_kind"], "")
        self.assertEqual(len(self.web.calls), 3)

    def test_no_network(self):
        self.web.down = True
        self.assertIsNone(self.ask(620))
        self.assertIsNone(self.ask(620))
        self.assertEqual(len(self.web.calls), 1)
        self.web.down = False
        self.now += pl.AGAIN_SECONDS + 1
        self.assertEqual(self.ask(620)["current"], 19.99)
        self.web.down = True
        self.now += 2 * DAY
        self.assertEqual(self.ask(620)["asked"], round(NOW + pl.AGAIN_SECONDS + 1), "better yesterday's price than none")

    def test_switched_off_asks_nobody(self):
        self.s.browser_prices = False
        self.assertIsNone(self.ask(620))
        self.assertEqual(self.web.calls, [])

    def test_free_or_not_for_sale(self):
        self.assertIsNone(pl.answer(pt.StorePrice(free=True), NOW))
        self.assertIsNone(pl.answer(pt.StorePrice(), NOW))
        self.assertIsNone(pl.answer(None, NOW))

    def test_other_prices_stay(self):
        path = self.folder / pt.CACHE_FILE_NAME
        pt.save_cache(path, {a: pt.StorePrice(final=a, regular=a, fetched=NOW) for a in range(1, 400)})
        self.ask(620)
        cache = pt.load_cache(path)
        self.assertEqual(len(cache), 400)
        self.assertEqual((cache[7].final, cache[620].lowest), (7, 999))


class CurrencyTest(unittest.TestCase):
    def test_signs(self):
        for text, code in (("19,99€", "EUR"), ("$19.99", "USD"), ("£16.75", "GBP"), ("CHF 19.50", "CHF"), ("71,99zł", "PLN"), ("R$ 37,99", "BRL"),
                           ("CDN$ 25.99", "CAD"), ("A$ 29.50", "AUD"), ("186,00 kr", "NOK"), ("R 179.00", "ZAR"), ("RM36.00", "MYR"),
                           ("Rp 108 999", "IDR"), ("385 руб.", "RUB"), ("¥ 2,050", "JPY"), ("", "EUR")):
            self.assertEqual(pt.currency_of(text, "DE"), code, text)
        self.assertEqual(pt.currency_of("¥ 70.00", "cn"), "CNY")

    def test_another_currency_is_not_compared(self):
        old = pt.StorePrice(final=500, regular=500, lowest=100, currency="EUR", fetched=1.0, seen=100, seen_at=1.0, seen_since=1.0)
        new = pt.StorePrice(final=600, regular=600, currency="USD", fetched=2.0)
        pt.note_seen(new, old)
        self.assertEqual((new.lowest, new.seen, new.seen_since), (None, 600, 2.0))
        self.assertFalse(pt.note_low(new, pt.Low(100, 0.0, "EUR")))
        self.assertIsNone(new.lowest)


if __name__ == "__main__":
    unittest.main()
