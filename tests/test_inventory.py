"""The rules of the Inventory page (v1.9.3), and its desk. Steam is never asked."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, i18n, inventory as inv, market as mk, market_desk as md
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

from tests.test_market import FIX as MARKET, WALLET, FakeClient

i18n_inventory = i18n.area("inventory")

FIX = json.loads((Path(__file__).parent / "fixtures" / "shared" / "inventory.json").read_text(encoding="utf-8"))
GUARD = FIX["protect"]


def game_items() -> list[mk.Item]:
    return mk.parse_inventory(FIX["game_inventory"], 730, 2, FIX["owner"])


def items() -> list[mk.Item]:
    return mk.parse_inventory(MARKET["inventory"]) + game_items()


def net(item: mk.Item):
    return FIX["nets"].get(item.market_key) if item.marketable else None


def row(x: inv.Totals) -> list:
    return [x.name, x.lines, x.pieces, x.sellable, x.value, x.unpriced]


class RulesTest(unittest.TestCase):
    def test_items_of_a_game(self):
        self.assertEqual([[i.key, i.market_key, i.hash_name, i.name, i.game, i.game_appid, i.kind, i.app, i.context,
                           i.type, list(i.assets), i.count, i.marketable] for i in game_items()], FIX["game_items"])
        for app, name, key in FIX["keys"]:
            self.assertEqual(mk.market_key(app, name), key)
            self.assertEqual(mk.split_key(key), (app, name))
        self.assertEqual(mk.market_url("730:Glove Case"),
                         "https://steamcommunity.com/market/listings/730/Glove%20Case")

    def test_which_inventories_there_are(self):
        for case in FIX["sources"]:
            self.assertEqual([[s.app, s.context, s.name, s.count] for s in inv.parse_sources(case["page"])],
                             case["out"])

    def test_filter(self):
        for case in FIX["filters"]:
            with self.subTest(case["in"]):
                wanted = inv.Filter.from_dict(case["in"])
                self.assertEqual(wanted.to_dict(), case["saved"])
                self.assertEqual([i.key for i in items() if wanted.matches(i, net(i), i.market_key in GUARD)],
                                 case["out"])

    def test_what_sell_everything_takes(self):
        for case in FIX["for_sale"]:
            own = inv.options_from(case["options"])
            opts = {**mk.options_from(case["options"]), **{rule: own[key] for rule, key in inv.RULES.items()},
                    "inventory_kinds": own["inventory_kinds"]}
            self.assertEqual([i.key for i in inv.for_sale(items(), opts, GUARD)], case["out"])

    def test_options(self):
        for case in FIX["options"]:
            got = inv.options_from(case["in"])
            self.assertEqual({k: got[k] for k in case["out"]}, case["out"])
        s = Settings()
        self.assertEqual({k: getattr(s, k) for k in inv.DEFAULTS}, inv.DEFAULTS)
        shown = {k for k, _kind in inv.SELL_OPTIONS + inv.MORE_OPTIONS + inv.VIEW_OPTIONS + inv.KEEP_OPTIONS
                 + inv.LOG_OPTIONS}
        self.assertEqual({k for k in inv.DEFAULTS} - shown,
                         {"inventory_filter", "inventory_protect", "inventory_columns", "inventory_chart_days",
                          "inventory_log_items", "inventory_update_days"})        # that one is in the settings
        for key in shown:
            self.assertIn(inv.option_key(key), TEXTS["en"])

    def test_protection_totals_time_and_file(self):
        for case in FIX["toggle"]:
            self.assertEqual(inv.toggled(case["protect"], [i for i in items() if i.market_key in case["items"]]),
                             case["out"])
        self.assertEqual(row(inv.totals(items(), net)), FIX["totals"])
        self.assertEqual([row(x) for x in inv.by_game(items(), net)], FIX["by_game"])
        for steps, pause, out in FIX["minutes"]:
            self.assertEqual(inv.minutes(steps, pause), out)
        self.assertEqual(inv.csv_text([tuple(r) for r in FIX["csv"]["rows"]], FIX["csv"]["heads"]), FIX["csv"]["out"])

    def test_texts(self):
        self.assertEqual(len(i18n_inventory.TEXTS), len(i18n.LANGUAGE_NAMES))
        for lang, texts in i18n_inventory.TEXTS.items():
            for key, text in texts.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual({w for w in ("{n}", "{total}", "{name}", "{names}", "{minutes}", "{value}")
                                  if w in text},
                                 {w for w in ("{n}", "{total}", "{name}", "{names}", "{minutes}", "{value}")
                                  if w in i18n_inventory.TEXTS["en"][key]}, (lang, key))


class InventoryFake(FakeClient):
    """Two inventories and a third that Steam does not hand out."""
    closed = "refused"

    def sources(self):
        return [inv.STEAM, inv.Source(730, 2, FIX["owner"], 5), inv.Source(440, 2, "Closed Game", 1)]

    def inventory(self, app=753, context=6, pause=None, limit=50, owner=""):
        self.sent.append(("inventory", app))
        if app == 440:
            raise mk.MarketError(self.closed)
        return mk.parse_inventory(MARKET["inventory"]) if app == 753 else game_items()

    def sell(self, asset, net, app=753, context=6):
        self.sent.append(("sell", asset, net, app, context))
        return mk.Sold("mobile")


def make_desk(folder: str, **options):
    s = Settings()
    for key, value in options.items():
        setattr(s, key, value)
    client = InventoryFake()
    waits: list = []
    desk = inv.InventoryDesk(lambda: s, client, Translator("en"), prices=Path(folder) / mk.PRICES_FILE,
                             log=Path(folder) / mk.LOG_FILE, sleep=waits.append)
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

    def price(self, desk, lowest=50):
        for i in desk.items:
            if i.marketable:
                desk.book.put(i.market_key, desk.currency, mk.Price(lowest, lowest, 10, time.time()))

    def test_loads_every_inventory_and_names_the_closed_one(self):
        desk, client, _s = self.loaded()
        self.assertEqual({i.app for i in desk.items}, {753, 730})
        self.assertEqual(desk.failed, ["Closed Game"])
        self.assertIn("Closed Game", desk.status)
        self.assertFalse(desk.problem)
        self.assertEqual(len(desk.waits), 2)

    def test_skipped_games_are_not_asked_for(self):
        _desk, client, _s = self.loaded(inventory_skip_games="440, 730")
        self.assertEqual([x for x in client.sent if x[0] == "inventory"], [("inventory", 753)])

    def test_a_lost_login_keeps_the_old_list(self):
        desk, client, _s = self.loaded()
        before = list(desk.items)
        client.closed = "login"
        desk.load()
        desk.join()
        self.assertTrue(desk.problem)
        self.assertEqual(desk.items, before)

    def test_sells_a_game_item_from_its_own_inventory(self):
        desk, client, _s = self.loaded(market_sell_enabled=True)
        self.price(desk)
        case = [i for i in desk.items if i.market_key == "730:Glove Case"]
        desk.prepare(case)
        desk.join()
        plan = desk.take_plan()
        self.assertEqual(plan.pieces, 3)
        with self.assertRaises(md.NotAllowed):
            desk.sell(plan)
        desk.sell(plan, confirmed=True)
        desk.join()
        sold = [x for x in client.sent if x[0] == "sell"]
        self.assertEqual([x[1] for x in sold], ["901", "902", "903"])
        self.assertEqual({x[3:] for x in sold}, {(730, 2)})
        self.assertFalse([i for i in desk.items if i.market_key == "730:Glove Case"])
        self.assertEqual([e["hash_name"] for e in desk.history()], ["730:Glove Case"] * 3)
        self.assertIn("3 pieces", desk.history_text(desk.history()))

    def test_sells_to_the_buy_orders_of_the_right_game(self):
        desk, client, _s = self.loaded(market_sell_enabled=True, market_order_min_percent=0)
        cases = [i for i in desk.items if i.market_key == "730:Glove Case"]
        desk.prepare_orders(cases)
        desk.join()
        self.assertEqual([x for x in client.sent if x[0] == "orders"], [("orders", "730:Glove Case")])
        self.assertEqual(desk.highest_order("730:Glove Case"), 5)
        plan = desk.take_plan()
        self.assertTrue(plan.to_orders)
        self.assertEqual([(x.price, x.assets) for x in plan.lines], [(5, ("901", "902"))])   # two are wanted

    def test_opened_boosters_keep_the_game_items(self):
        desk, _client, s = self.loaded(market_destroy_enabled=True)
        pack = mk.Item("440-Pack Booster Pack", "Pack", "Game", 440, "booster", True, True, ("77",), 1)
        desk.items.append(pack)
        s.inventory_protect = [pack.market_key]
        self.assertEqual(desk.unpack_plan([pack]), [])
        s.inventory_protect = []
        desk.unpack(desk.unpack_plan([pack]), confirmed=True)
        desk.join()
        self.assertEqual({i.app for i in desk.items}, {753, 730})

    def test_protection_holds_for_every_way(self):
        desk, _client, s = self.loaded(market_sell_enabled=True, market_destroy_enabled=True,
                                       inventory_protect=["730:Glove Case", "440-Red Spy"])
        self.price(desk)
        self.assertFalse({"730:Glove Case", "440-Red Spy"} & {i.market_key for i in desk.for_sale(desk.items)})
        plan = desk.plan(desk.items)
        self.assertFalse({"730:Glove Case", "440-Red Spy"} & {x.item.market_key for x in plan.lines})
        self.assertEqual({i.market_key for i, why in plan.skipped if why == md.SKIP_PROTECTED},
                         {"730:Glove Case", "440-Red Spy"})
        self.assertIn("protected by you", desk.preview(plan)[1])
        card = [i for i in desk.items if i.market_key == "440-Red Spy"]
        desk.gems[card[0].gem_type] = 20
        self.assertEqual(desk.gem_plan(card), [])
        s.inventory_protect = []
        self.assertTrue(desk.gem_plan(card))

    def test_own_rules_next_to_those_of_the_market_window(self):
        desk, _client, _s = self.loaded(market_keep_copies=5, inventory_keep_copies=1, market_kinds="card")
        self.price(desk)
        cases = [i for i in desk.items if i.market_key == "730:Glove Case"]
        self.assertEqual(desk.plan(cases).pieces, 2)
        self.assertIn("confirmed in the Steam app", desk.preview(desk.plan(cases))[0])
        desk.careful = True
        self.assertEqual(desk.plan(cases).pieces, 0)

    def test_dear_items_only_alone(self):
        desk, _client, _s = self.loaded(inventory_review_above=2.0)
        self.price(desk, lowest=2500)
        many = desk.for_sale(desk.items)
        self.assertEqual(desk.plan(many).lines, [])
        self.assertEqual(len(desk.plan([i for i in many if "Redline" in i.name]).lines), 1)

    def test_rules_are_cleaned_once_and_not_for_every_line(self):
        """v2.4.2: with 1,137 lines the window stood still for seconds after every answer of Steam."""
        desk, _client, s = self.loaded()
        self.price(desk)
        desk.net_of(desk.items[0])
        with mock.patch.object(desk._own_rules, "_make") as own, mock.patch.object(desk._market_rules, "_make") as market, \
                mock.patch.object(cache_store, "_folder_key") as disk:
            for i in desk.items:
                desk.net_of(i)
                desk.is_old(i)
                desk.trend(i)
            for asked in (own, market, disk):
                asked.assert_not_called()
        self.assertEqual(desk.own, inv.options_from(s))
        s.inventory_fresh_hours, s.market_undercut = 3, 7                   # a change counts at once
        self.assertEqual((desk.own["inventory_fresh_hours"], desk.options["market_undercut"]), (3, 7))
        s.inventory_log_items["a"] = "off"                                  # also one inside a value
        self.assertEqual(desk.own["inventory_log_items"], {"a": "off"})
        self.assertEqual(mk.Cleaned(mk.options_from, mk.DEFAULTS)({"market_undercut": 4})["market_undercut"], 4)

    def test_deleting_the_prices_still_reaches_the_lists(self):
        desk, _client, _s = self.loaded()
        self.price(desk)
        desk.book.save()
        thing = next(i for i in desk.items if i.marketable)
        self.assertIsNotNone(desk.price_of(thing))
        cache_store.delete(desk.book.path)
        self.assertIsNone(desk.price_of(thing))


if __name__ == "__main__":
    unittest.main()
