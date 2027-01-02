"""Missing trading cards as one parcel (v3.2.7): how many, under which name, for how much, and the address of Steam's page. Never asks Steam."""
from __future__ import annotations

import json
import re
import sys
import tempfile
import threading
import unittest
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, card_buy as cb, card_farming as cf, config as cfg, market as mk, phones as ph, remote_server as rs
from steam_idle.i18n import LANGUAGE_NAMES, area

TEXTS = area("card_buy").TEXTS

ME = "76561198000000001"
TEN = [cf.SetCard(f"Card {i}", 1 if i <= 5 else 0) for i in range(1, 11)]       # 5 of 10, one of each


def names(appid: int, cards, foil=False) -> tuple[str, ...]:
    return tuple(mk.card_hash_names(appid, c.name, foil)[0] for c in cards if not c.owned)


class Fake:
    """Steam: badges, set pages and order books."""
    steamid = ME

    def __init__(self) -> None:
        self.asked: list[str] = []
        self.list = [mk.Badge(10, "Ten", False, 0, 5, 10), mk.Badge(20, "Twenty", False, 3, 1, 2, drops=2), mk.Badge(30, "Never", False, 0, 0, 5),
                     mk.Badge(40, "Done", False, 5, 0, 5), mk.Badge(10, "Ten", True, 0, 1, 10)]
        two = [cf.SetCard("A/B", 2), cf.SetCard("C (x)", 0)]
        self.cards = {"10": (TEN, names(10, TEN), 0), "20": (two, names(20, two), 3), "10f": (TEN, names(10, TEN, True), 0),
                      "30": ([cf.SetCard("N", 0)], (), 0)}
        self.price = 10
        self.unknown: set[str] = set()
        self.fail: dict[str, mk.MarketError] = {}

    def _ask(self, what: str):
        self.asked.append(what)
        if what in self.fail:
            raise self.fail[what]

    def badges(self, pause=None):
        self._ask("badges")
        return list(self.list)

    def set_page(self, badge):
        self._ask(badge.key)
        return self.cards[badge.key]

    def offers(self, name):
        self._ask(name)
        return None if name in self.unknown else cb.Offers(((self.price, 3), (self.price + 5, 100)), 3)


class RuleTests(unittest.TestCase):
    def test_everything_is_cleaned_and_the_settings_agree(self):
        o = cb.options_from({"buy_level": 9, "buy_order": "x", "buy_foil": "yes", "buy_skip_games": "30, 20 x", "buy_max_sets": -1, "buy_budget": "a"})
        self.assertEqual((o["buy_level"], o["buy_order"], o["buy_foil"], o["buy_skip_games"], o["buy_max_sets"], o["buy_budget"]),
                         (5, "fewest", False, "20, 30", 0, 0.0))
        self.assertEqual(cb.options_from(o), o)
        self.assertEqual({k: getattr(cfg.Settings(), k) for k in cb.DEFAULTS}, cb.DEFAULTS)

    def test_all_languages_have_all_texts(self):
        marks = {k: set(re.findall(r"\{(\w+)\}", v)) for k, v in TEXTS["en"].items()}
        self.assertEqual(len(TEXTS), len(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual({k: set(re.findall(r"\{(\w+)\}", v)) for k, v in texts.items()}, marks, lang)

    def test_the_phones_have_the_texts(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "packaging"))
        self.addCleanup(sys.path.pop, 0)
        import buy_l10n
        for path in buy_l10n.PHONE.glob("*.tsv"):
            have = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("buy_")]
            self.assertEqual(have, buy_l10n.rows(path.stem), f"{path.name}: run python packaging/buy_l10n.py")

    def test_how_many(self):
        self.assertEqual([cb.needed(0, 0, 5), cb.needed(1, 0, 5), cb.needed(7, 0, 5), cb.needed(1, 3, 5), cb.needed(0, 5, 5)], [5, 4, 0, 1, 0])

    def test_cost_climbs_the_price_steps(self):
        o = cb.Offers(((10, 3), (15, 1)))
        self.assertEqual((o.cost(2), o.cost(4), o.cost(5), cb.Offers().cost(1)), (20, 45, 60, None))

    def test_the_selling_side_of_an_order_book(self):
        o = cb.parse_offers({"success": True, "data": {"eCurrency": 3, "rgCompactSellOrders": [7, 2, 4, 1], "amtMinSellOrder": 4}}, 9.0)
        self.assertEqual((o.levels, o.currency, o.pieces, o.time), (((4, 1), (7, 2)), 3, 3, 9.0))
        self.assertIsNone(cb.parse_offers({"success": False}, 0.0))
        self.assertEqual(cb.parse_offers({"success": 1, "data": {}}, 0.0).levels, ())

    def test_names_come_from_steams_own_link(self):
        page = ('<a href="https://steamcommunity.com/market/multibuy?appid=753&amp;items[]=10-A%20%26%20B&amp;qty[]=1&amp;items%5B%5D=10-C'
                '&amp;qty[]=1">')
        self.assertEqual(cb.steam_names(page), ("10-A & B", "10-C"))
        cards = [cf.SetCard("A & B", 0), cf.SetCard("Odd", 0), cf.SetCard("Mine", 1)]
        found = cb.with_names(cards, ("10-A & B", "10-0dd (Trading Card)"), 10, False)
        self.assertEqual([c.hash_name for c in found], ["10-A & B", "10-0dd (Trading Card)", ""])       # the only one left

    def test_address(self):
        need = cb.Need(cb.Card("C (x)", 0, "20-C (x) & Ü"), 5, cb.Offers(((10, 9),)))
        page, = cb.pages([cb.Row(mk.Badge(20, "T", False, 0, 0, 1), 5, None, (need,), read=True)], 15)
        self.assertEqual((page.pieces, page.cost), (5, 50))
        self.assertNotIn("[", page.url)
        self.assertEqual(urllib.parse.parse_qsl(urllib.parse.urlsplit(page.url).query), [("appid", "753"), ("items[]", "20-C (x) & Ü"), ("qty[]", "5")])

    def test_a_set_stays_on_one_page_if_it_fits(self):
        def row(appid, n):
            return cb.Row(mk.Badge(appid, "T", False, 0, 0, n), 5, None,
                          tuple(cb.Need(cb.Card(str(i), 0, f"{appid}-{i}"), 1, cb.Offers(((1, 9),))) for i in range(n)), read=True)
        found = cb.pages([row(1, 4), row(2, 3), row(3, 2), row(4, 12)], 6)
        self.assertEqual([(len(p.items), p.keys) for p in found], [(4, ("1",)), (5, ("2", "3")), (6, ("4",)), (6, ("4",))])


class DeskTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.path, self.steam, self.now = Path(tmp.name) / cb.DOC_FILE, Fake(), 1_000_000.0
        self.s = cfg.Settings(buy_pause=1, buy_goal="level")
        self.games = [SimpleNamespace(appid=10, playtime_minutes=600), SimpleNamespace(appid=20, playtime_minutes=30)]
        self.desk = self.open()

    def open(self) -> cb.Desk:
        desk = cb.Desk(self.path, self.steam, lambda: self.s, lambda: self.games, lambda: self.now)
        desk._pause = lambda seconds: self.waits.append(seconds)      # type: ignore[method-assign]
        self.waits: list[float] = []
        self.addCleanup(desk.stop)
        return desk

    def load(self) -> None:
        self.assertTrue(self.desk.load())
        self.desk.join()

    def test_no_badges_at_all_are_asked_for_again_after_a_start(self):
        self.steam.list = []
        self.load()
        self.assertTrue(self.desk.fresh)
        self.assertFalse(self.open().fresh)         # v3.7.5: an older version kept "none" although it could not read the page

    def test_a_page_nobody_can_read_keeps_what_is_known(self):
        self.load()
        self.now += 90 * 86400
        self.steam.fail["badges"] = mk.MarketError("changed")
        self.load()
        self.assertEqual((self.desk.error, len(self.desk.book.badges), self.desk.fresh), ("changed", 5, False))

    def ask(self, *keys: str) -> None:
        self.assertTrue(self.desk.ask_prices(keys))
        self.desk.join()

    def keys(self) -> list[str]:
        return [r.key for r in self.desk.rows()]

    def test_the_example_of_the_wish(self):
        """5 of 10 cards: five of each missing one, four of each that is there."""
        self.ask("10")
        row, = self.desk.chosen(["10"])
        self.assertEqual([n.count for n in row.needs], [4] * 5 + [5] * 5)
        self.assertEqual((row.pieces, row.ready, self.desk.current(row)), (45, True, True))
        self.assertEqual(row.cost, 5 * (30 + 15) + 5 * (30 + 30))
        page, = self.desk.pages([row])
        self.assertEqual([n for _name, n in page.items], [4] * 5 + [5] * 5)
        self.assertEqual(self.desk.money(row.cost, True), "5,25 EUR")

    def test_filters(self):
        self.load()
        self.assertEqual(self.keys(), ["20", "10"])              # not started, done and foil are out
        for change, want in (({"buy_min_have": 0}, ["20", "30", "10"]), ({"buy_min_have": 2}, ["10"]), ({"buy_min_hours": 5.0}, ["10"]),
                             ({"buy_min_share": 60}, []), ({"buy_foil": True}, ["20", "10", "10f"]), ({"buy_skip_drops": True}, ["10"]),
                             ({"buy_skip_games": "20"}, ["10"]), ({"buy_level": 3}, ["10"]), ({"buy_order": "played"}, ["10", "20"]),
                             ({"buy_order": "name"}, ["10", "20"]), ({"hidden_games": [10]}, ["20"])):
            before = {k: getattr(self.s, k) for k in change}
            for k, v in change.items():
                setattr(self.s, k, v)
            self.assertEqual(self.keys(), want, change)
            for k, v in before.items():
                setattr(self.s, k, v)

    def test_foil_needs_one_of_each(self):
        self.s.buy_foil = True
        self.ask("10f")
        self.assertEqual(self.desk.chosen(["10f"])[0].pieces, 5)

    # -- v4.0.1: finish the sets once, and what that is good for
    def test_finish_each_set_once(self):
        self.s.buy_goal = "set"
        self.ask("10")
        row, = self.desk.chosen(["10"])
        self.assertEqual(([n.count for n in row.needs], row.target, row.xp), ([0] * 5 + [1] * 5, 1, 100))
        self.assertEqual(len(self.steam.asked), 2 + 5, "only the five missing cards are asked for")
        self.assertEqual(self.desk.chosen(["10"], goal="level")[0].pieces, 45)
        self.assertFalse(self.desk.chosen(["10"], goal="level")[0].ready)
        self.s.buy_level = 3
        self.assertEqual([r.key for r in self.desk.rows()], ["10"], "set 20 is at level 3 already")

    def test_the_round_reads_enough_for_both(self):
        self.s.buy_goal = "set"
        self.load()
        self.assertEqual([r.target for r in self.desk.wanted()], [5, 5])
        for key in ("10", "20"):
            self.desk._read_set(key, 0, self.desk.young, self.desk._patient, self.desk._save)
        self.assertTrue(all(r.ready for goal in cb.GOALS for r in self.desk.rows(goal=goal)))

    def test_a_complete_set_needs_nothing(self):
        self.s.buy_goal = "set"
        self.steam.list.append(mk.Badge(50, "Full", False, 1, 0, 6, ready=True))
        self.load()
        self.assertNotIn("50", self.keys())
        g = self.desk.gain(self.desk.rows())
        self.assertEqual((g["sets"], g["xp"], g["made"], g["made_xp"], g["open"]), (3, 300, 1, 100, 2))
        self.assertIn("50", [r.key for r in self.desk.rows(goal="level")])
        g = self.desk.gain(self.desk.rows(goal="level"), goal="level")
        self.assertEqual((g["sets"], g["xp"], g["made"]), (3, 500 + 200 + 400, 1))

    def test_what_still_drops_for_free(self):
        self.load()
        g = self.desk.gain(self.desk.rows())
        self.assertEqual([g[k] for k in ("cards", "games", "full", "full_xp")], [2, 1, 1, 100])
        self.steam.list[1] = mk.Badge(20, "Twenty", False, 3, 1, 4, drops=2)        # two drops cannot be three cards
        self.load()
        g = self.desk.gain(self.desk.rows())
        self.assertEqual([g[k] for k in ("cards", "games", "full")], [2, 1, 0])
        self.s.hidden_games = [20]
        self.assertEqual(self.desk.gain(self.desk.rows())["cards"], 0)

    def test_an_empty_page_is_not_a_complete_set(self):
        self.steam.cards["20"] = ([], (), 3)
        self.ask("20")
        self.assertEqual(self.desk.gain(self.desk.rows())["made"], 0)

    def test_a_phone_looks_at_it_in_its_own_way(self):
        self.ask("10", "20")
        out = self.desk.answer({"goal": "set", "order": "name"})
        self.assertEqual((out["goal"], out["order"], out["level"]), ("set", "name", 5))
        self.assertEqual([(r["key"], r["target"], r["need"], r["xp"]) for r in out["items"]], [("10", 1, 5, 100), ("20", 4, 1, 100)])
        self.assertEqual((out["gain"]["xp"], out["gain"]["cost"]), (200, 60))
        self.assertEqual((self.s.buy_goal, self.s.buy_order), ("level", "fewest"), "the settings of the PC stay")
        cart = self.desk.change({"do": "cart", "keys": ["10"], "goal": "set"})
        self.assertEqual(sum(p["pieces"] for p in cart["pages"]), 5)
        self.assertEqual(sum(p["pieces"] for p in self.desk.change({"do": "cart", "keys": ["10"]})["pages"]), 45)
        out = self.desk.answer({"goal": "x", "order": "../"})
        self.assertEqual((out["goal"], out["order"]), ("level", "fewest"))
        self.assertTrue(self.desk.change({"do": "cart", "goal": ["a"], "order": {}})["ok"])
        self.assertNotIn("gain", self.desk.answer({"key": "10"}))

    def test_money_limits(self):
        self.ask("10", "20")
        cost = {r.key: r.cost for r in self.desk.rows()}
        self.assertEqual(cost, {"20": 20, "10": 525})
        self.s.buy_max_set = 5.0
        self.assertEqual(self.keys(), ["20"])
        self.s.buy_max_set, self.s.buy_max_card = 0.0, 0.05
        self.assertEqual(self.keys(), [])
        self.s.buy_max_card, self.s.buy_budget = 0.0, 5.3
        self.assertEqual([r.key for r in self.desk.suggested()], ["20"])
        self.s.buy_budget = 5.45
        self.assertEqual([r.key for r in self.desk.suggested()], ["20", "10"])
        self.s.buy_max_sets = 1
        self.assertEqual([r.key for r in self.desk.suggested()], ["20"])

    def test_only_certain_names_get_on_the_page(self):
        cards = [cf.SetCard("Known", 1), cf.SetCard("Gone", 0)]
        self.steam.cards["20"] = (cards, (), 3)
        first, second = mk.card_hash_names(20, "Known", False)[:2]
        self.steam.unknown = {first, *mk.card_hash_names(20, "Gone", False)}
        self.ask("20")
        row, = self.desk.chosen(["20"])
        self.assertEqual((row.nowhere, [n.card.hash_name for n in row.basket]), (1, [second]))
        self.assertTrue(self.desk.current(row))
        self.assertNotIn("Gone", self.desk.pages([row])[0].url)

    def test_asks_only_what_is_old(self):
        self.ask("20")
        asked = len(self.steam.asked)
        self.ask("20")
        self.assertEqual(len(self.steam.asked), asked)
        self.desk = self.open()                                  # another start of the program
        self.ask("20")
        self.assertEqual(len(self.steam.asked), asked)
        self.now += 7 * 3600
        self.assertFalse(self.desk.current(self.desk.chosen(["20"])[0]))
        self.ask("20")
        self.assertEqual(len(self.steam.asked), asked * 2)

    def test_after_opening_it_is_read_again_and_not_suggested(self):
        self.ask("20")
        self.desk.note_opened(["20", "999"])
        row, = self.desk.chosen(["20"])
        self.assertFalse(self.desk.current(row))
        self.assertEqual([r.key for r in self.desk.suggested()], ["10"])
        self.now += 86400
        self.assertEqual([r.key for r in self.desk.suggested()], ["20", "10"])

    def test_a_badge_made_meanwhile_does_not_buy_too_many(self):
        self.load()
        self.steam.cards["20"] = ([cf.SetCard("A/B", 1), cf.SetCard("C (x)", 0)], (), 4)
        self.ask("20")
        row, = self.desk.chosen(["20"])
        self.assertEqual((row.badge.level, [n.count for n in row.needs]), (4, [0, 1]))

    def test_a_page_without_cards_does_not_ask_for_ever(self):
        self.steam.cards["20"] = ([], (), 3)
        self.ask("20")
        self.assertEqual(self.keys(), ["10"])

    def test_waits_when_steam_wants_it_and_says_what_is_wrong(self):
        self.steam.fail = {"badges": mk.MarketError("limit")}
        self.load()
        self.assertEqual((self.desk.error, self.steam.asked, self.desk.running), ("limit", ["badges"] * 3, False))
        self.assertGreaterEqual(max(self.waits), 60)
        self.steam.fail = {"badges": mk.MarketError("login")}
        self.load()
        self.assertEqual(self.desk.error, "login")

    def test_half_a_set_is_kept(self):
        last = names(10, TEN)[-1]
        self.steam.fail = {last: mk.MarketError("offline")}
        self.ask("10")
        self.assertEqual((self.desk.error, self.desk.chosen(["10"])[0].ready), ("offline", False))
        self.steam.fail, before = {}, len(self.steam.asked)
        self.ask("10")
        self.assertEqual(self.steam.asked[before:], [last])

    def test_stop(self):
        del self.desk._pause
        gate = threading.Event()
        self.steam.badges = lambda pause=None: (gate.wait(5), pause())[1]
        self.desk.load()
        self.desk.stop()
        gate.set()
        self.desk.join(5)
        self.assertEqual((self.desk.running, self.desk.error), (False, ""))

    def test_emptied_and_another_account(self):
        self.load()
        cache_store.delete(self.path)
        self.assertEqual(self.desk.rows(), [])
        self.load()
        self.steam.steamid = "76561198000000002"
        self.assertEqual(self.open().rows(), [])

    # -- the phones
    def test_phone_reads_and_gets_the_addresses(self):
        ask = self.desk.answer
        self.assertEqual((ask({})["items"], ask({})["at"]), ([], 0))
        ask({"open": "1"})
        self.desk.join()
        out = ask({})
        self.assertEqual(json.loads(json.dumps(out)), out)
        self.assertEqual([(r["key"], r["take"], r["cost"], r["hours"]) for r in out["items"]], [("20", True, None, 0.5), ("10", True, None, 10.0)])
        self.assertEqual((out["suggest"], out["library"]), ({"sets": 2, "pieces": None, "cost": None}, True))
        self.assertEqual([r["key"] for r in ask({"q": "twe"})["items"]], ["20"])
        cart = self.desk.change({"do": "cart", "keys": ["20"]})
        self.assertEqual((cart["ready"], cart["missing"], cart["pages"]), (False, ["20"], []))
        self.assertTrue(self.desk.change({"do": "prices", "keys": cart["missing"]})["ok"])
        self.desk.join()
        cart = self.desk.change({"do": "cart", "keys": ["20"]})
        self.assertTrue(cart["ready"] and cart["pages"][0]["url"].startswith("https://steamcommunity.com/market/multibuy?appid=753&items%5B%5D=20-"))
        self.assertEqual((cart["pages"][0]["pieces"], cart["pages"][0]["cost"], cart["currency"]), (2, 20, "EUR"))
        one = ask({"key": "20"})
        self.assertEqual([(c["name"], c["need"], c["cost"], c["gone"]) for c in one["cards"]], [("A/B", 0, None, False), ("C (x)", 2, 20, False)])
        self.assertTrue(self.desk.change({"do": "opened", "keys": ["20"]})["ok"])
        self.assertEqual([(r["key"], r["take"], r["current"]) for r in ask({})["items"]], [("20", False, False), ("10", True, False)])

    def test_phone_nonsense(self):
        for body in ({}, {"do": "buy"}, {"do": "cart", "keys": "20"}, {"do": "cart", "keys": ["../x"]}, {"do": "prices", "keys": ["7"]}):
            self.assertFalse(self.desk.change(body)["ok"], body)
        self.assertEqual(self.steam.asked, [])

    def test_seat_follows_the_login(self):
        self.s.free_sessionid = self.s.free_steam_login_secure = ""
        seat = cb.Seat(lambda: self.s, tuple, lambda: self.path)
        self.assertEqual((seat.get(), seat.answer({})["login"], seat.change({"do": "load"})["error"], seat.running), (None, False, "login", False))
        self.assertEqual(set(cb.NO_LOGIN), set(self.desk.answer({})))
        seat = cb.Seat(lambda: self.s, tuple, lambda: self.path, lambda _s: self.steam)
        woken: list[bool] = []
        seat.level = SimpleNamespace(soon=lambda: woken.append(True), with_more=lambda _place, xp: {"level": 9, "more": xp})
        self.assertNotIn("steam", seat.answer({"open": "1"}), "this phone may not see the level")
        seat.get().join()
        self.assertEqual((seat.answer({"open": "1", "xp": "1"})["steam"], woken), ({"level": 9, "more": 700}, [True]))
        seat.level.with_more = lambda _place, _xp: None
        self.assertNotIn("steam", seat.answer({"xp": "1"}))
        first = seat.get()
        self.s.free_sessionid = "new"
        self.assertIs(seat.get(), first)
        self.steam = Fake()
        self.steam.steamid, self.s.free_sessionid = "76561198000000002", "other"
        self.assertIsNot(seat.get(), first)

    def test_over_the_line(self):
        from tests.test_remote_server import call, free_port
        self.load()
        port, asked = free_port(), []
        seat = SimpleNamespace(answer=lambda q: asked.append(q) or self.desk.answer(q), change=self.desk.change)
        server = rs.RemoteServer(rs.UiThreadBridge(SimpleNamespace(remote_buy=lambda: seat), lambda fn: fn()), version="3.2.7")
        server.start(port, "TESTTEST", host="127.0.0.1")
        self.addCleanup(server.stop)

        def ask(method, path="", body=None):
            return call(port, method, "/api/v1/buy" + path, "TESTTEST", body)
        self.assertEqual([r["key"] for r in ask("GET", "?open=1&q=t")[1]["items"]], ["20", "10"])
        self.assertEqual((asked[-1]["open"], asked[-1]["q"]), ("1", "t"))
        self.assertEqual((ask("POST", "", {"do": "stop"})[0], ask("POST", "", {"do": "nothing"})[0]), (200, 400))
        self.assertEqual(call(port, "GET", "/api/v1/buy")[0], 401)
        self.assertIn("buy", rs.CAPABILITIES)
        ask("GET", "?xp=1&goal=set&order=cheap")
        self.assertEqual((asked[-1]["xp"], asked[-1]["goal"], asked[-1]["order"]), ("", "set", "cheap"), "a phone cannot give itself the right")
        with mock.patch.object(rs.ph, "may", lambda _role, right: right != ph.CONTROL):        # a phone that may only look
            self.assertEqual((ask("GET", "?open=1")[0], asked[-1]["open"]), (200, ""))
            for body in ({"do": "load"}, {"do": "cart"}, {}):
                self.assertEqual(ask("POST", "", body)[0], 403, body)


class NeverBuysTest(unittest.TestCase):
    def test_no_way_to_change_anything_at_steam(self):
        text = Path(cb.__file__).read_text(encoding="utf-8")
        for word in ("createbuyorder", "buylisting", ".post(", "_post(", "craft("):
            self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()
