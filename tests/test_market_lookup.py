"""Market values for the pages the browser shows (v3.6.4). Never asks Steam."""
from __future__ import annotations

import io
import json
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, card_buy as cb, card_farming as cf, kept, market as mk, market_catalog as mc, market_lookup as ml, price_history as ph
from steam_idle.config import Settings
from test_card_buy import Fake

ME = "76561198000000001"
CASE, CARD = "730:Glove Case", "10-Card 1"
TODAY = int(time.time() // ph.DAY)


class Web:
    """Steam's market without a login."""

    def __init__(self):
        self.calls, self.error = [], 0
        self.price = {"success": True, "lowest_price": "2,00€", "median_price": "1,90€", "volume": "1,234"}

    def __call__(self, req, timeout=0):
        assert timeout <= ml.ASK_SECONDS and not req.has_header("Cookie")
        self.calls.append("price" if "priceoverview" in req.full_url else "history")
        if self.error:
            raise urllib.error.HTTPError(req.full_url, self.error, "no", {}, io.BytesIO(b""))
        body = self.price if self.calls[-1] == "price" else {"data": {"ecurrency": 1, "prices": [
            {"time": (TODAY - back) * ph.DAY, "price_median": price, "purchases": 10} for back, price in ((500, 9.0), (300, 0.5), (30, 1.0), (1, 2.0))]}}
        return io.BytesIO(json.dumps(body).encode())


class LookupTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.folder, self.web, self.s, self.desk = Path(tmp.name), Web(), Settings(steam_id=ME), None
        self.now = time.time() + 5
        self.look = ml.MarketLookup(lambda: self.s, lambda: self.folder, lambda: self.desk, self.web, lambda: self.now)
        kept.Shelf(ME, self.folder).put(items=[
            mk.Item(CARD, "Card 1", "Ten", 10, mk.CARD, True, True, ("5", "6"), 2),
            mk.Item("Glove Case", "Glove Case", "CS2", 730, mk.OTHER, True, True, ("7",), 1, 0.10, app=730, context=2),
            mk.Item("Coin", "Coin", "CS2", 730, mk.OTHER, False, False, ("8",), 1, app=730, context=2)])
        book = mk.PriceBook(self.folder / mk.PRICES_FILE)
        book.put(CARD, 3, mk.Price(115, 120, 9, self.now - 90 * 86400))
        book.save()

    def put_rate(self):
        cache_store.write_rows(self.folder / mc.CACHE_FILE, {mc.part_of(730): {"Glove Case": mc.to_row(mc.Thing(730, "Glove Case", "Glove Case", "", 1000, 5, TODAY))}},
                               head={"rates": {"3": [0.9, TODAY]}})

    def test_signs_come_from_the_caches_only(self):
        got = self.look.things([[753, CARD], [730, "Glove Case"], [440, "Hat"]], ["753_6_5", "730_2_8", "730_2_99", "<b>", 5], True)
        self.assertEqual(got["currency"], "EUR")
        self.assertEqual([(t["price"], t["net"], t["owned"], t["about"]) for t in got["things"]],
                         [(1.15, 1.0, 2, False), (None, None, 1, False), (None, None, 0, False)])
        self.assertEqual(list(got["assets"]), ["753_6_5"], "neither what cannot be sold nor what is not ours")
        self.assertEqual((got["inventory"]["pieces"], got["inventory"]["value"], got["inventory"]["unpriced"]), (4, 2.0, 1))
        self.assertEqual(self.web.calls, [])

    def test_the_catalogue_of_the_market_fills_the_gaps(self):
        self.put_rate()
        got = self.look.things([[730, "Glove Case"], [753, CARD]], [])["things"]
        self.assertEqual([(t["price"], t["about"]) for t in got], [(9.0, True), (1.15, False)])
        self.assertEqual(self.look.things([], [], True)["inventory"]["unpriced"], 1, "a guess does not count in the sum")

    def test_somebody_else_sees_nothing_of_it(self):
        self.s.steam_id = "76561198000000002"
        got = self.look.things([[753, CARD]], ["753_6_5"], True)
        self.assertEqual((got["things"][0]["owned"], got["assets"], got["inventory"]), (0, {}, None))

    def test_the_open_page_asks_steam_once(self):
        self.put_rate()
        got = self.look.thing(730, "Glove Case")
        self.assertEqual((got["price"], got["net"], got["owned"], got["sold"], got["about"]), (2.0, 1.75, 1, 1234, False))
        self.assertEqual((got["month"], got["year"]), (100, None))
        self.assertEqual((got["low"], got["high"]), (0.45, 1.8), "dollars turned into the own currency, only the last year")
        self.assertEqual(self.web.calls, ["price", "history"])
        self.assertEqual(self.look.thing(730, "Glove Case"), got)
        self.assertEqual(len(self.web.calls), 2)
        self.assertEqual(self.look.things([[753, CARD]], [])["things"][0]["price"], 1.15, "the other prices are still there")
        self.assertEqual(ph.Book(self.folder).look(CASE, 3).month, 100, "the inventory of the program knows it, too")

    def test_an_old_price_is_better_than_none(self):
        self.web.error = 429
        got = self.look.thing(753, CARD)
        self.assertEqual((got["price"], got["month"], got["low"]), (1.15, None, None))
        self.assertEqual(self.web.calls, ["price"], "too many requests: not even the second question")
        self.look.thing(730, "Glove Case")
        self.assertEqual(len(self.web.calls), 1)
        self.now += 60 * mk.DEFAULTS["market_backoff_minutes"] + 1
        self.web.error = 0
        self.assertEqual(self.look.thing(753, CARD)["price"], 2.0)

    def test_a_second_page_does_not_wait_for_the_first(self):
        """v3.7.0: Steam is slow with one page, the next one says what the caches know instead of "offline"."""
        self.look._lock.acquire()
        self.addCleanup(self.look._lock.release)
        got = []
        with mock.patch.object(ml, "WAIT_SECONDS", 0.05):
            thread = threading.Thread(target=lambda: got.append(self.look.thing(753, CARD)), daemon=True)
            thread.start()
            thread.join(5)
        self.assertEqual([g["price"] for g in got], [1.15])
        self.assertEqual(self.web.calls, [])
        self.assertLess(ml.WAIT_SECONDS + 2 * ml.ASK_SECONDS, 20, "the extension waits that long")

    def test_what_nobody_offers_is_not_asked_again_and_again(self):
        self.web.price = {"success": False}
        for _ in range(4):
            self.assertIsNone(self.look.thing(730, "Glove Case")["price"])
        self.assertEqual(self.web.calls.count("price"), 1)

    def test_a_lost_connection_is_no_error(self):
        self.look.client._open = lambda *_a, **_k: (_ for _ in ()).throw(OSError("offline"))
        self.assertIsNone(self.look.thing(730, "Glove Case")["price"])

    def test_questions_that_make_no_sense(self):
        for names, assets in ((None, []), ([[753]], []), ([["753", "a"]], []), ([[True, "a"]], []), ([[753, ""]], []), ([[753, "x" * 301]], []),
                              ([[753, "a"]] * 2, []), ([[753, str(i)] for i in range(101)], []), ([], None), ([], ["1_1_1"] * 301)):
            with self.assertRaises(ValueError, msg=(names, assets)):
                self.look.things(names, assets)
        with self.assertRaises(ValueError):
            self.look.cards(10, False, "buy")

    def test_switched_off(self):
        self.s.browser_market = False
        self.assertEqual([self.look.things([[753, CARD]], []), self.look.thing(753, CARD), self.look.cards(10)], [None] * 3)
        self.assertEqual(self.web.calls, [])

    # -- badges
    def begin(self):
        self.steam = Fake()
        self.s.buy_pause = 0
        self.desk = cb.Desk(self.folder / cb.DOC_FILE, self.steam, lambda: SimpleNamespace(**{**vars(self.s)}))
        self.desk._pause = lambda _s: None

    def test_cards_are_read_on_a_click_only(self):
        self.assertEqual(self.look.cards(10), {"login": False})
        self.begin()
        got = self.look.cards(10)
        self.assertEqual((got["known"], got["read"], got["looked"], self.steam.asked), (False, False, False, []))
        self.look.cards(10, False, "read")
        self.desk.join()
        got = self.look.cards(10)
        self.assertEqual((got["level"], got["top"], got["have"], got["total"], got["read"], got["current"]), (0, 5, 5, 10, True, True))
        self.assertEqual(got["next"], {"cards": 5, "cost": 0.5, "nowhere": 0}, "one of each of the five that are missing")
        self.assertEqual(got["full"], {"cards": 45, "cost": 5.25, "nowhere": 0})
        self.assertEqual([c["name"] for c in got["cards"]], [f"Card {i}" for i in range(6, 11)])
        self.assertEqual(len(got["pages"]), 1)
        self.assertTrue(got["pages"][0].startswith("https://steamcommunity.com/market/multibuy?") and got["pages"][0].count("&qty%5B%5D=1") == 5)
        self.assertFalse(self.look.cards(999)["known"])
        self.assertTrue(self.look.cards(999)["looked"])
        got = self.look.cards(10, False, "opened")
        self.assertEqual((got["current"], got["pages"]), (False, []), "bought or not, it is read again before the next time")

    def test_the_badges_change_while_the_browser_asks(self):
        """v3.7.0: the program renews its list between two looks at it."""
        self.begin()
        self.look.cards(10, False, "read")
        self.desk.join()
        real, seen = self.desk.row, []

        def row(key, level):
            seen.append(key)
            return real(key, level) if len(seen) == 1 else None
        self.desk.row = row
        got = self.look.cards(10)
        self.assertEqual((got["known"], got["read"], "next" in got), (True, False, False))

    def test_nobody_sells_any_of_them_is_not_free(self):
        self.begin()
        self.look.cards(10, False, "read")
        self.desk.join()
        self.desk.book.offers = {n: cb.replace(o, levels=()) for n, o in self.desk.book.offers.items()}
        self.assertEqual(self.look.cards(10)["next"], {"cards": 5, "cost": None, "nowhere": 5})

    def test_the_foil_badge_has_one_level(self):
        self.begin()
        self.look.cards(10, True, "read")
        self.desk.join()
        got = self.look.cards(10, True)
        self.assertEqual((got["top"], got["next"], got["full"]["cards"]), (1, {"cards": 5, "cost": 0.5, "nowhere": 0}, 5))

    def test_a_finished_badge_needs_nothing(self):
        self.begin()
        self.desk.load()
        self.desk.join()
        got = self.look.cards(40)
        self.assertEqual((got["level"], got["top"], "next" in got), (5, 5, False))

    def test_steam_said_no(self):
        self.begin()
        self.steam.fail["badges"] = mk.MarketError("login")
        self.look.cards(10, False, "read")
        self.desk.join()
        self.assertEqual(self.look.cards(10)["error"], "login")


if __name__ == "__main__":
    unittest.main()
