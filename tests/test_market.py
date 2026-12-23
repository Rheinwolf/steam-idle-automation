"""Inventory and market (v4.0.4): rules, readers and the desk both windows use. Steam is never asked."""
import json
import tempfile
import time
import unittest
import urllib.error
from io import BytesIO
from pathlib import Path

from steam_idle import cache_store, card_farming as cf, i18n_market, i18n_trade, market as mk, market_desk as md, trade_stock as ts
from steam_idle.config import Settings
from steam_idle.i18n import Translator

FIX = json.loads((Path(__file__).parent / "fixtures" / "shared" / "market.json").read_text(encoding="utf-8"))
WALLET = mk.parse_wallet(FIX["wallet"]["page"])


def items() -> dict[str, mk.Item]:
    return {i.hash_name: i for i in mk.parse_inventory(FIX["inventory"])}


class RulesTest(unittest.TestCase):
    def test_money_and_fees(self):
        for text, cents in FIX["money"]:
            self.assertEqual(mk.parse_money(text), cents, text)
        for net, price in FIX["fees"]:
            self.assertEqual(mk.buyer_pays(net, WALLET), price, net)
        for price, net in FIX["seller_gets"]:
            self.assertEqual(mk.seller_gets(price, WALLET), net, price)
        for price in range(3, 400):
            net = mk.seller_gets(price, WALLET)
            self.assertLessEqual(mk.buyer_pays(net, WALLET), price)
            self.assertGreater(mk.buyer_pays(net + 1, WALLET), price)
        self.assertEqual(mk.money_text(123, 3, True), "1,23 EUR")

    def test_wallet(self):
        self.assertTrue(WALLET.known)
        self.assertEqual(WALLET.currency, FIX["wallet"]["currency"])
        self.assertFalse(mk.parse_wallet("<html>nothing</html>").known)
        self.assertTrue(mk.parse_wallet(r'x = JSON.parse("{\"wallet_currency\":1}")').known)

    def test_readers(self):
        found, want = mk.parse_inventory(FIX["inventory"]), FIX["parsed"]
        self.assertEqual([[i.hash_name, i.name, i.game, i.game_appid, i.kind, i.marketable, list(i.assets), i.count,
                           list(i.gem_type), i.note] for i in found], want["items"])
        self.assertEqual([[b.appid, b.name, b.foil, b.level, b.have, b.total, b.ready, b.drops]
                          for b in mk.parse_badge_sets(FIX["badges"])], want["badges"])
        self.assertEqual([[c.name, c.owned] for c in mk.parse_card_set(FIX["cards"])], want["cards"])
        self.assertEqual([[x.listing_id, x.name, x.game, x.price, x.net, x.waiting, x.hash_name]
                          for x in mk.parse_listings(FIX["listings"])], want["listings"])
        for broken in (None, [], {}, {"listings": [None, {"listingid": "x"}]}):
            self.assertEqual(mk.parse_listings(broken), [])

    def test_plans(self):
        prices = {k: mk.Price(*v) for k, v in FIX["prices"].items()}
        for case in FIX["plans"]:
            with self.subTest(case["name"]):
                plan = mk.make_plan([items()[i] for i in case["items"]], prices, WALLET,
                                    mk.options_from(case["options"]), *case["sold"])
                self.assertEqual([[x.item.hash_name, list(x.assets), x.price, x.net] for x in plan.lines],
                                 case["lines"])
                self.assertEqual([[i.hash_name, why] for i, why in plan.skipped], case["skipped"])

    def test_options(self):
        for case in FIX["options"]:
            got = mk.options_from(case["in"])
            self.assertEqual({k: got[k] for k in case["out"]}, case["out"])
        s = Settings()
        self.assertEqual({k: getattr(s, k) for k in mk.DEFAULTS}, mk.DEFAULTS)
        self.assertEqual({k for k, _kind in md.BASIC_OPTIONS + md.MORE_OPTIONS}, set(mk.DEFAULTS))
        self.assertFalse(s.market_sell_enabled or s.market_destroy_enabled)

    def test_farming_order_and_warm_up(self):
        far = FIX["farming"]
        games = [cf.CardGame(*g) for g in far["games"]]
        self.assertEqual(set(far["orders"]), set(cf.ORDERS))
        for order, want in far["orders"].items():
            self.assertEqual([g.appid for g in cf.with_drops(games, (), order, far["seed"])], want, order)
        todo = cf.with_drops(games)
        for case in far["rounds"]:
            self.assertEqual([g.appid for g in cf.pick_round(todo, case["parallel"], case["hours"], case["side"])],
                             case["run"], case)

    def test_texts(self):
        every = (*i18n_market.KEYS, *i18n_trade.KEYS)
        keys = set(every)
        self.assertEqual(len(keys), len(every))
        for order in cf.ORDERS:
            self.assertIn("cards_order_" + order, keys)
        for key in mk.DEFAULTS:
            self.assertIn("mk_opt_" + key.removeprefix("market_"), keys)
        for kind in mk.KINDS:
            self.assertIn("mk_kind_" + kind, keys)


class Farmed:
    def __init__(self, stopped, appid):
        self.stopped, self.appid = stopped, appid

    def running(self):
        return True

    def request_stop(self):
        self.stopped.append(self.appid)


class WarmUpTest(unittest.TestCase):
    def test_warm_up_then_one_by_one(self):
        started, stopped, hours = [], [], {1: 0.0, 2: 0.0, 3: 5.0}

        def start(game):
            started.append(game.appid)
            return Farmed(stopped, game.appid)

        farmer = cf.CardFarmer(lambda: [cf.CardGame(a, str(a), a, h) for a, h in hours.items()], start,
                               lambda _g: None, lambda *_a: None, max_parallel=1, warmup_hours=2, warmup_parallel=8)
        farmer.run_round()
        self.assertEqual(sorted(started), [1, 2])
        hours.update({1: 2.5, 2: 2.5})
        farmer.run_round()
        self.assertEqual(stopped, [2])
        self.assertEqual(farmer.running_appids(), {1})


class FakeClient:
    """Answers like :class:`market.MarketClient`, remembers what would have been sent."""
    steamid = 76561197960265729

    def __init__(self):
        self.sent, self.fail = [], {}

    def wallet(self):
        return WALLET

    def inventory(self, pause=None):
        return mk.parse_inventory(FIX["inventory"])

    def price(self, name, currency):
        self.sent.append(("price", name))
        low, median = FIX["prices"].get(name, (None, None))
        return mk.Price(59 if name == mk.SACK_OF_GEMS else low, median, 5, time.time())

    def gem_value(self, item):
        return 100

    def badges(self, pause=None):
        return mk.parse_badge_sets(FIX["badges"])

    def card_set(self, badge):
        return mk.parse_card_set(FIX["cards"])

    def listings(self, pause=None):
        return mk.parse_listings(FIX["listings"])

    def sell(self, asset, net):
        if asset in self.fail:
            raise self.fail.pop(asset)
        self.sent.append(("sell", asset, net))
        return mk.Sold("mobile")

    def cancel(self, listing):
        self.sent.append(("cancel", listing))

    def to_gems(self, item, asset, expected):
        self.sent.append(("gems", asset))
        return expected

    def craft(self, badge):
        self.sent.append(("craft", badge.key))


class FakeTrader:
    """Stands in for :class:`trade_stock.TradeClient`."""

    def __init__(self):
        self.asked, self.error = [], None
        self.fix = json.loads((Path(__file__).parent / "fixtures/shared/trade_stock.json").read_text(encoding="utf-8"))

    def stock(self):
        if self.error:
            raise self.error
        self.asked.append("list")
        return ts.parse_stock(self.fix["list"])

    def cards(self, appid):
        self.asked.append(appid)
        return ts.parse_game(self.fix["page"])


def make_desk(folder: str, **options):
    s = Settings()
    for key, value in options.items():
        setattr(s, key, value)
    client = FakeClient()
    waits: list = []
    desk = md.MarketDesk(lambda: s, client, Translator("en"), prices=Path(folder) / mk.PRICES_FILE,
                         log=Path(folder) / mk.LOG_FILE, sleep=waits.append, trader=FakeTrader())
    desk.waits = waits
    return desk, client, s


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)       # Windows does not delete an open database
        self.dir = tmp.name

    def loaded(self, **options):
        desk, client, s = make_desk(self.dir, **options)
        self.assertTrue(desk.load())
        desk.join()
        return desk, client, s

    def by_name(self, desk, *names):
        return [i for i in desk.items if i.hash_name in names]

    def test_reading_sends_nothing(self):
        desk, client, _s = self.loaded()
        desk.load_prices(desk.items)
        desk.join()
        desk.load_gems(desk.items)
        desk.join()
        desk.load_badges()
        desk.join()
        self.assertIn("1 ready", desk.status)
        desk.load_set(desk.badges[0])
        desk.join()
        self.assertFalse(desk.problem, desk.status)
        desk.load_listings()
        desk.join()
        desk.load_listing_prices()
        desk.join()
        self.assertEqual({s[0] for s in client.sent}, {"price"})
        spy = self.by_name(desk, "440-Red Spy")[0]
        self.assertEqual(desk.net_of(spy), 4)
        self.assertEqual(desk.better(spy), "gems")      # 100 gems bring 5, the card 4
        asked = len(client.sent)
        desk.load_prices(desk.items)                    # still fresh: nothing is asked again
        desk.join()
        self.assertEqual(len(client.sent), asked)

    def test_nothing_is_sent_without_yes_or_switch(self):
        desk, client, s = self.loaded()
        plan = desk.plan(desk.items)
        for call in (lambda: desk.sell(plan, confirmed=True), lambda: desk.to_gems([], confirmed=True),
                     lambda: desk.craft(mk.Badge(1, "x"), confirmed=True), lambda: desk.cancel([])):
            self.assertRaises(md.NotAllowed, call)
        s.market_sell_enabled = s.market_destroy_enabled = True
        for call in (lambda: desk.sell(plan), lambda: desk.to_gems([]), lambda: desk.craft(mk.Badge(1, "x")),
                     lambda: desk.sell(plan, confirmed="yes")):
            self.assertRaises(md.NotAllowed, call)
        desk.allowed = lambda: False
        self.assertRaises(md.NotAllowed, lambda: desk.sell(plan, confirmed=True))
        desk.allowed, desk.wallet = (lambda: True), mk.Wallet()
        self.assertRaises(md.NotAllowed, lambda: desk.sell(plan, confirmed=True))
        self.assertEqual(client.sent, [])

    def test_sale(self):
        desk, client, _s = self.loaded(market_sell_enabled=True)
        desk.prepare(self.by_name(desk, "440-Red Spy", "440-Red Spy (Foil)"))
        desk.join()
        plan = desk.take_plan()
        self.assertIsNone(desk.take_plan())
        head, rows = desk.preview(plan)
        self.assertIn("2 item(s)", head)
        self.assertIn("foil cards stay", rows)
        desk.sell(plan, confirmed=True)
        desk.join()
        self.assertEqual([x for x in client.sent if x[0] == "sell"], [("sell", "1", 4), ("sell", "2", 4)])
        self.assertIn("Please confirm 2", desk.status)
        self.assertEqual(self.by_name(desk, "440-Red Spy")[0].assets, ("3",))
        self.assertEqual(desk.log.today(client.steamid), (2, 8))
        self.assertEqual(desk.log.today(1), (0, 0))

    def test_lost_answer_is_never_repeated(self):
        for code in ("offline", "unknown", "login"):
            with self.subTest(code):
                desk, client, _s = self.loaded(market_sell_enabled=True, market_keep_copies=0, market_daily_items=0)
                client.fail["2"] = mk.MarketError(code)
                desk.prepare(self.by_name(desk, "440-Red Spy"))
                desk.join()
                desk.sell(desk.take_plan(), confirmed=True)
                desk.join()
                self.assertEqual([x[1] for x in client.sent if x[0] == "sell"], ["1"])
                self.assertIn("not tried again", desk.status)

    def test_refused_piece_is_skipped(self):
        desk, client, _s = self.loaded(market_sell_enabled=True, market_keep_copies=0)
        client.fail["1"] = mk.MarketError("refused", "already listed")
        desk.prepare(self.by_name(desk, "440-Red Spy"))
        desk.join()
        desk.sell(desk.take_plan(), confirmed=True)
        desk.join()
        self.assertEqual([x[1] for x in client.sent if x[0] == "sell"], ["2", "3"])
        self.assertIn("already listed", desk.status)

    def test_too_many_requests_waits(self):
        desk, client, _s = self.loaded()
        answers = [mk.MarketError("limit"), mk.Price(5, 5, 1, time.time())]

        def price(_name, _currency):
            answer = answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer

        client.price = price
        desk.load_prices(self.by_name(desk, "440-Red Spy"))
        desk.join()
        self.assertEqual(desk.waits, [300])
        self.assertFalse(desk.problem)

    def test_gems_craft_and_cancel(self):
        desk, client, _s = self.loaded(market_destroy_enabled=True)
        desk.load_gems(desk.items)
        desk.join()
        plan = desk.gem_plan(desk.items)
        self.assertEqual([(i.hash_name, assets) for i, assets, _g in plan], [("440-Red Spy", ("1", "2"))])
        desk.to_gems(plan, confirmed=True)
        desk.join()
        self.assertIn("200 gems", desk.status)
        desk.craft(mk.Badge(620, "Portal", True), confirmed=True)
        desk.join()
        desk.load_listings()
        desk.join()
        desk.cancel(desk.listings[:1], confirmed=True)
        desk.join()
        self.assertEqual([x for x in client.sent if x[0] != "price"],
                         [("gems", "1"), ("gems", "2"), ("craft", "620f"), ("cancel", "12")])


class Answer(BytesIO):
    def __init__(self, text, url="https://steamcommunity.com/x"):
        super().__init__(text.encode())
        self.url = url

    def geturl(self):
        return self.url


class ClientTest(unittest.TestCase):
    def client(self, answer):
        class Session:
            def current_sessionid(self):
                return "abc"

        self.asked = []

        def opener(req, timeout=0):
            self.asked.append(req)
            if isinstance(answer, Exception):
                raise answer
            return Answer(answer)

        return mk.MarketClient(Session(), 76561197960265729, opener)

    def test_sale_request(self):
        got = self.client('{"success":true,"needs_mobile_confirmation":true}').sell("5", 19)
        self.assertEqual(got.confirm, "mobile")
        body = self.asked[0].data.decode()
        for part in ("price=19", "assetid=5", "amount=1", "contextid=6", "sessionid=abc"):
            self.assertIn(part, body)

    def test_errors(self):
        def http(code, body=b""):
            return urllib.error.HTTPError("u", code, "x", {}, BytesIO(body))

        for answer, code in ((http(429), "limit"), (http(502), "unknown"), (http(400, b'{"message":"No"}'), "refused"),
                             (urllib.error.URLError("gone"), "offline"), ("<html>?</html>", "unknown"),
                             ('{"success":false,"message":"No"}', "refused")):
            with self.assertRaises(mk.MarketError) as caught:
                self.client(answer).sell("5", 19)
            self.assertEqual(caught.exception.code, code, answer)
        # no price is an answer, not a problem
        self.assertFalse(self.client(http(500)).price("x", 3).known)


if __name__ == "__main__":
    unittest.main()
