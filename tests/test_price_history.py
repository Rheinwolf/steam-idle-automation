"""What things used to cost (v4.7.6): Steam's answer, the kept rows, and the inventory that uses them."""
import math
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, inventory as inv, market as mk, price_history as ph
from steam_idle.i18n import Translator

from tests.test_inventory import make_desk

DAY = ph.DAY
TODAY = 20_000


def answer(*points, currency=3):
    return {"ecurrency": currency, "prices": [{"time": day * DAY + hour * 3600, "price_median": price, "purchases": sold}
                                              for day, hour, price, sold in points]}


class RulesTest(unittest.TestCase):
    def test_hours_become_days(self):
        got = ph.parse(answer((TODAY - 1, 1, 0.10, 1), (TODAY - 1, 2, 0.20, 3), (TODAY, 0, 0.0349, 5)), TODAY * DAY)
        self.assertEqual(got.days, ((TODAY - 1, 18, 4), (TODAY, 3, 5)))      # weighted by the pieces: 0.175
        self.assertEqual(got.currency, 3)

    def test_nonsense_is_left_out(self):
        self.assertEqual(ph.parse(None, 5.0), ph.History(time=5.0))
        bad = {"ecurrency": "x", "prices": [None, 3, {"time": True, "price_median": 1, "purchases": 1},
                                            {"time": 5 * DAY, "price_median": "1", "purchases": 1}]}
        self.assertEqual(ph.parse(bad, 5.0).days, ())
        self.assertEqual(ph.parse({}, 5.0).days, ())

    def test_change(self):
        days = tuple((TODAY - n, 100 if n >= 30 else 150, 1) for n in range(60, -1, -1))
        self.assertEqual(ph.change(days, 30, TODAY), 50)
        self.assertIsNone(ph.change(days, 365, TODAY))
        self.assertEqual((ph.percent(50), ph.percent(-3), ph.percent(None)), ("+50 %", "-3 %", "–"))

    def test_spread(self):
        days = ((TODAY - 100, 5, 1), (TODAY - 10, 7, 2))
        self.assertEqual(ph.spread(days, 0, TODAY), days)
        self.assertEqual(ph.spread(days, 30, TODAY), ((TODAY - 30, 5, 0), (TODAY - 10, 7, 2)))
        self.assertEqual(ph.spread(days, 5, TODAY), ((TODAY - 5, 7, 0),))
        self.assertEqual(ph.spread((), 30, TODAY), ())

    def test_rows(self):
        history = ph.History(3, ((TODAY - 100, 5, 1), (TODAY - 10, 7, 2)), TODAY * DAY)
        self.assertEqual(ph.to_row(history)["days"], [TODAY - 100, 5, 1, 90, 7, 2])
        self.assertEqual(ph.from_row(3, ph.to_row(history)), history)
        self.assertEqual(ph.from_row(3, ph.to_row(history, 30)).days, ((TODAY - 10, 7, 2),))
        for bad in (None, {}, {"days": [1, 2]}, {"days": [1, 2, "x"]}, {"days": [True, 1, 1]}):
            self.assertIsNone(ph.from_row(3, bad))


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = tmp.name


class BookTest(Folder):
    def history(self, currency=3, now=None):
        now = time.time() if now is None else now
        day = int(now // DAY)
        return ph.History(currency, ((day - 40, 10, 5), (day, 20, 1)), now)

    def test_stays_after_a_restart(self):
        ph.Book(Path(self.dir)).put("730:Case", 3, self.history())
        book = ph.Book(Path(self.dir))
        self.assertEqual(book.look("730:Case", 3).last, 20)
        self.assertTrue(book.young("730:Case", 3, 1))
        self.assertFalse(book.young("730:Case", 1, 1))
        self.assertEqual(len(book.get("730:Case", 3).days), 2)
        self.assertIsNone(book.get("730:Other", 3))

    def test_dollars_for_somebody_who_counts_in_euros(self):
        """Without a login Steam answers in dollars; the item must still count as asked for."""
        book = ph.Book(Path(self.dir))
        book.put("730:Case", 3, self.history(currency=1))
        self.assertEqual(book.look("730:Case", 3).currency, 1)
        self.assertEqual(book.get("730:Case", 3).currency, 1)

    def test_refresh_marks_old_and_delete_empties(self):
        book = ph.Book(Path(self.dir))
        book.put("730:Case", 3, self.history())
        cache_store.expire(book.path)
        self.assertFalse(book.young("730:Case", 3, 1000))
        self.assertEqual(len(book.get("730:Case", 3).days), 2)      # nothing is lost
        cache_store.delete(book.path)
        self.assertIsNone(book.look("730:Case", 3))

    def test_worth_of_every_day(self):
        book = ph.Book(Path(self.dir))
        now = time.time()
        for back, value in ((2, 100), (1, 150), (0, 120), (0, 130)):
            book.note_worth(7, 3, value, 5, 1, now - back * DAY)
        book.note_worth(8, 3, 999, 5, 1, now)
        self.assertEqual([w.value for w in book.worth(7, 3)], [100, 150, 130])
        self.assertEqual(book.worth(7, 1), [])
        book.note_account(7, 5)
        self.assertEqual(ph.Book(Path(self.dir)).accounts, {"7": 5})


class DeskTest(Folder):
    def loaded(self, **options):
        desk, client, s = make_desk(self.dir, **options)
        desk.load()
        desk.join()
        return desk, client, s

    def put(self, desk, age_hours=0.0, cents=50):
        for i in desk.items:
            if i.marketable:
                desk.book.put(i.market_key, desk.currency, mk.Price(cents, cents, 10, time.time() - age_hours * 3600))

    def test_old_prices_are_shown_but_never_sold_by(self):
        desk, _client, s = self.loaded(market_price_hours=24)
        self.put(desk, age_hours=500)
        item = next(i for i in desk.items if i.marketable)
        self.assertEqual(desk.price_of(item).lowest, 50)
        self.assertTrue(desk.is_old(item))
        self.assertEqual(desk.plan(desk.items).lines, [])
        s.inventory_old_prices = False
        self.assertIsNone(desk.price_of(item))
        s.inventory_old_prices, desk.careful = True, True       # the market window has its own rule
        self.assertIsNone(desk.price_of(item))

    def test_long_runs_are_written_down_in_between(self):
        desk, client, _s = self.loaded()
        asked = []

        def price(name, _currency):
            if len(asked) == 30:
                raise mk.MarketError("offline")
            asked.append(name)
            return mk.Price(5, 5, 1, time.time())
        client.price = price
        with mock.patch.object(desk.book, "save", wraps=desk.book.save) as save:
            desk.run("prices", lambda: desk._ask_prices(f"x{n}" for n in range(40)))
            desk.join()
        self.assertEqual(save.call_count, 2)            # after 25, and what the broken run got

    def test_history_of_the_items(self):
        desk, client, _s = self.loaded()
        day = int(time.time() // DAY)
        asked = []
        client.history = lambda key: asked.append(key) or answer((day - 1, 0, 0.5, 2))
        items = [i for i in desk.items if i.marketable]
        desk.load_history(desk.items)
        desk.join()
        self.assertEqual(sorted(asked), sorted({i.market_key for i in items}))
        self.assertEqual(desk.trend(items[0]).last, 50)
        desk.load_history(desk.items)               # all young: no second question
        desk.join()
        self.assertEqual(len(asked), len({i.market_key for i in items}))
        self.assertEqual(desk.status, Translator("en")("inv_history_fresh"))

    def test_history_together_with_the_prices(self):
        for on in (False, True):
            desk, client, _s = self.loaded(inventory_history_auto=on)
            client.price, client.history = lambda *_a: mk.Price(5, 5, 1, time.time()), mock.Mock(return_value=None)
            desk.load_prices(desk.items)
            desk.join()
            self.assertEqual(client.history.called, on)

    def test_worth_is_noted(self):
        desk, _client, s = self.loaded()
        self.assertEqual(desk.past.worth(desk.client.steamid, desk.currency), [])       # no price known
        self.put(desk)
        desk.load()
        desk.join()
        self.assertEqual(len(desk.past.worth(desk.client.steamid, desk.currency)), 1)
        self.assertEqual(desk.past.accounts, {str(desk.client.steamid): desk.currency})

    def test_without_a_login_the_kept_inventory_opens(self):
        desk, client, s = self.loaded()
        s.steam_id = str(client.steamid)
        with mock.patch.object(cfg, "CACHE_DIR", Path(self.dir)), mock.patch.object(cfg, "DATA_DIR", Path(self.dir)):
            def open_it():
                return inv.desk_for(None, lambda: s, Translator("en"), changed=lambda: None, allowed=lambda: True)
            shown = open_it()
            self.assertTrue(shown.closed and shown.signed_out)
            self.assertEqual({i.key for i in shown.items}, {i.key for i in desk.items})
            shown.load()
            shown.join()
            self.assertTrue(shown.problem and shown.items)
            s.steam_id = "76561197960265999"            # somebody else's
            self.assertIsNone(open_it())
            s.steam_id = ""
            self.assertIsNone(open_it())

    def test_ages(self):
        self.assertEqual(make_desk(self.dir)[0].view_hours, math.inf)
        item = SimpleNamespace(marketable=False)
        self.assertEqual(make_desk(self.dir)[0].price_time(item), 0.0)


if __name__ == "__main__":
    unittest.main()
