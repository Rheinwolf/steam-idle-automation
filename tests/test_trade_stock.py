"""Missing cards at the exchange bot: reading, counting, caching. Nothing here asks the site."""
import io
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path

from steam_idle import cache_store, i18n, market as mk, trade_stock as ts

from tests.test_market import FakeTrader, make_desk

i18n_trade = i18n.area("trade")

FIX = json.loads((Path(__file__).parent / "fixtures/shared/trade_stock.json").read_text(encoding="utf-8"))


def badge(have, total, ready=False, foil=False, appid=440):
    return mk.Badge(appid, "Game", foil, 0, have, total, ready, 0)


def game(row):
    return None if row is None else ts.BotGame(*row)


class RulesTest(unittest.TestCase):
    def test_list(self):
        games = ts.parse_stock(FIX["list"])
        self.assertEqual({str(k): [g.worth, g.total, g.stocked, g.open] for k, g in games.items()}, FIX["parsed"])
        for broken in (None, [], {}, {"data": None}, {"data": [1, {}, []]}):
            self.assertEqual(ts.parse_stock(broken), {})

    def test_page(self):
        self.assertEqual([[c.name, c.stock, c.price] for c in ts.parse_game(FIX["page"])], FIX["cards"])
        self.assertEqual(ts.parse_game("<html>Not found</html>"), [])

    def test_names(self):
        for one, other, same in FIX["names"]:
            self.assertEqual(ts.same_name(one) == ts.same_name(other), same, one)

    def test_available(self):
        for have, total, ready, foil, row, want in FIX["available"]:
            with self.subTest(have=have, row=row):
                self.assertEqual(list(ts.available(badge(have, total, ready, foil), game(row))), want)

    def test_filter(self):
        for opts, have, total, row, want in FIX["filter"]:
            with self.subTest(opts=opts, row=row):
                self.assertEqual(ts.fits(badge(have, total), game(row), mk.options_from(opts)), want)

    def test_options(self):
        for case in FIX["options"]:
            opts = mk.options_from(case["in"])
            self.assertEqual({k: opts[k] for k in case["out"]}, case["out"])

    def test_texts(self):
        keys = set(i18n_trade.KEYS)
        for kind in mk.TRADE_FILTERS:
            self.assertIn("mk_trade_filter_" + kind, keys)
        from steam_idle.i18n import area
        TEXTS = area("market").TEXTS
        for lang, texts in i18n_trade.TEXTS.items():
            self.assertIn(TEXTS[lang]["mk_set"], texts["mk_opt_trade_details"], lang)      # names that button
            self.assertEqual(i18n.TEXTS[lang]["mk_trade_col"] if lang in i18n.TEXTS else texts["mk_trade_col"],
                             texts["mk_trade_col"])


class ClientTest(unittest.TestCase):
    def test_requests_carry_no_login(self):
        asked = []

        def opener(request, timeout):
            asked.append(request)
            return io.BytesIO((json.dumps(FIX["list"]) if request.full_url == ts.LIST_URL else FIX["page"]).encode())
        client = ts.TradeClient(opener)
        self.assertEqual(client.stock()[440].stocked, 8)
        self.assertEqual(len(client.cards(440)), 3)
        self.assertEqual([r.full_url for r in asked], [ts.LIST_URL, ts.game_url(440)])
        for request in asked:
            self.assertEqual((request.get_method(), dict(request.headers)), ("GET", {"User-agent": ts.USER_AGENT}))

    def test_errors(self):
        def answers(what):
            def opener(_request, timeout):
                if isinstance(what, Exception):
                    raise what
                return io.BytesIO(what)
            return ts.TradeClient(opener)
        for what in (b"<html>", b"{}", OSError("offline"), urllib.error.HTTPError("u", 503, "x", None, None)):
            with self.assertRaises(ts.TradeError):
                answers(what).stock()


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = tmp.name

    def desk(self, **options):
        desk, client, settings = make_desk(self.dir, **options)
        return desk, client, settings

    def test_one_request_for_all_games(self):
        desk, client, _ = self.desk()
        self.assertTrue(desk.load_trade())          # loads the badges too
        desk.join()
        first = next(b for b in desk.badges if b.appid == 440)
        self.assertEqual(desk.trade_range(first), (0, 1))
        self.assertIn("1", desk.trade_text(first))
        self.assertEqual(desk.trade_text(next(b for b in desk.badges if b.ready)), "–")
        desk.load_trade()
        desk.join()
        self.assertEqual(desk.trader.asked, ["list"])
        again, _, _ = self.desk()                   # a new start uses the stored list
        self.assertEqual(again.stock.games, desk.stock.games)
        self.assertEqual(client.sent, [])           # nothing goes to Steam

    def test_opened_set_is_exact(self):
        desk, _, settings = self.desk()
        desk.load_trade()
        desk.join()
        first = next(b for b in desk.badges if b.appid == 440)
        settings.market_trade_filter = "complete"
        self.assertEqual(desk.shown_badges(), [])
        settings.market_trade_filter = "all"
        for _ in range(2):
            desk.load_set(first)
            desk.join()
        self.assertEqual(desk.trader.asked, ["list", 440])
        self.assertEqual(desk.trade_range(first), (1, 1))
        self.assertFalse(desk.trade_rank(first)[0])
        self.assertEqual(desk.trade_text(first), desk.t("mk_trade_all", n=1))
        texts = {c.name: desk.bot_card_text(first, c) for c in desk.sets[first.key]}
        self.assertEqual(texts, {"Red Spy": "", "Blue & Green": desk.t("mk_trade_card", n=1, credits=9), "Heavy/Light": ""})
        settings.market_trade_filter = "complete"
        self.assertEqual([b.appid for b in desk.shown_badges()], [440])      # the filter knows it too

    def test_only_when_wanted(self):
        desk, _, settings = self.desk()
        desk.load_badges()
        desk.join()
        self.assertEqual(desk.trader.asked, [])
        settings.market_trade_auto = True
        desk.load_badges()
        desk.join()
        self.assertEqual(desk.trader.asked, ["list"])
        settings.market_trade_details = False
        desk.load_set(next(b for b in desk.badges if b.appid == 440))
        desk.join()
        self.assertEqual(desk.trader.asked, ["list"])

    def test_site_away(self):
        desk, _, settings = self.desk(market_trade_auto=True)
        desk.trader.error = ts.TradeError("HTTP 503")
        desk.load_badges()
        desk.join()
        self.assertEqual(len(desk.badges), 2)       # the badges are there all the same
        self.assertIn("HTTP 503", desk.status)
        settings.market_trade_filter = "some"
        self.assertEqual(len(desk.shown_badges()), 2)
        self.assertEqual(desk.trade_text(desk.badges[0]), "")
        desk.load_trade()
        desk.join()
        self.assertIn("HTTP 503", desk.status)


if __name__ == "__main__":
    unittest.main()
