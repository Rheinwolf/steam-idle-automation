"""The game night (v3.6.7): what a group can play together, what is asked and what the phone gets. Never asks Steam."""
from __future__ import annotations

import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace

from steam_idle import addons, friend_hours as fh, game_night as gn, remote_night as rn
from steam_idle.catalog import CatalogApp
from steam_idle.gone_games import ShopError
from steam_idle.i18n import Translator

from tests.test_friend_hours import ANNA, BEN, CARL, DORA, ME, Fake, played

T = Translator("en")


def app(*cats: int, name: str = "", free: bool = False, kind: int = 0, liked: int = 90, soon: bool = False) -> CatalogApp:
    return CatalogApp(name=name, kind=kind, free=free, cats=cats, rv_pct=liked, rv_count=100, coming_soon=soon)


def paid(price: int, full: int = 0, cut: int = 0) -> addons.Offer:
    return addons.Offer(addons.PAID, 0, "", price, full or price, cut, currency="EUR")


def person(who: str, name: str, state: str = fh.OK, me: bool = False, **hours: float) -> gn.Person:
    return gn.Person(who, name, fh.Shelf(1.0, state, played(**hours)), me)


APPS = {10: app(1, 38, name="Ten"), 20: app(1, 36, 44, name="Twenty"), 30: app(2, name="Alone"), 40: app(1, 24, name="Forty", liked=50),
        50: app(1, 38, name="Fifty", free=True), 60: app(1, 47, name="Sixty"), 70: app(1, name="Tool", kind=6)}
OFFERS = {40: paid(999), 60: paid(4000, 8000, 50)}
NAMES = {10: "Ten", 20: "Twenty"}


class OptionTests(unittest.TestCase):
    def test_everything_is_cleaned(self) -> None:
        group = {"name": "  The   gang ", "ids": [ANNA, "me", ANNA]}
        o = gn.options_from({"ng_people": [ANNA, ANNA, 7, BEN], "ng_groups": [group, {"name": "the gang", "ids": [BEN]}, {"name": "", "ids": [BEN]}, 5],
                             "ng_kind": "poker", "ng_sort": 3, "ng_missing": 99, "ng_most": "x", "ng_share": "no", "ng_skip": "30, 10; 10 abc"})
        self.assertEqual((o["ng_people"], o["ng_groups"]), ([ANNA, BEN], [{"name": "The gang", "ids": [ANNA]}]))
        self.assertEqual((o["ng_kind"], o["ng_sort"], o["ng_missing"], o["ng_most"], o["ng_share"], o["ng_skip"]), ("any", "played", 10, 2000, True, "10, 30"))
        self.assertEqual((set(o), gn.options_from(o)), (set(gn.DEFAULTS), o))

    def test_the_settings_know_every_option(self) -> None:
        from steam_idle.config import Settings
        for key, value in gn.DEFAULTS.items():
            self.assertEqual(getattr(Settings(), key), value, key)

    def test_saving_a_group_replaces_the_one_of_that_name(self) -> None:
        one = gn.with_group([], "Gang", [ANNA])
        two = gn.with_group(gn.with_group(one, "Sofa", [BEN]), "GANG", [BEN, ANNA])
        self.assertEqual(two, [{"name": "GANG", "ids": [BEN, ANNA]}, {"name": "Sofa", "ids": [BEN]}])
        self.assertEqual(gn.without_group(two, "gang"), [{"name": "Sofa", "ids": [BEN]}])
        self.assertEqual(gn.with_group(two, "Empty", []), two)
        full = [{"name": f"G{i}", "ids": [ANNA]} for i in range(gn.MOST_GROUPS)]
        self.assertEqual([g["name"] for g in gn.with_group(full, "New", [BEN])][:2], ["New", "G0"])
        self.assertEqual(len(gn.with_group(full, "New", [BEN])), gn.MOST_GROUPS)


class PickTests(unittest.TestCase):
    def setUp(self) -> None:
        self.group = [person(ME, "You", me=True, a10=5, a20=1, a30=9, a40=2, a70=3), person(ANNA, "Anna", a10=20, a40=0, a50=1, a60=3),
                      person(BEN, "Ben", a10=0, a30=1, a40=1, a60=1)]

    def look(self, group=None, **kw) -> list[gn.Pick]:
        return gn.picks(group or self.group, APPS, OFFERS, NAMES, gn.options_from({"ng_" + k: v for k, v in kw.items()}))

    def states(self, **kw) -> dict[int, str]:
        return {r.appid: r.state for r in self.look(**kw)}

    def test_who_has_what(self) -> None:
        self.assertEqual(self.states(), {10: "all", 40: "all", 50: "all", 20: "share", 60: "buy"})
        rows = {r.appid: r for r in self.look()}
        self.assertEqual([p.name for p in rows[60].missing], ["You"])
        self.assertEqual((rows[60].price, rows[60].cut, rows[60].currency), (4000, 50, "EUR"))
        self.assertEqual((rows[10].minutes, rows[10].mine, rows[10].best, rows[10].best_minutes, rows[10].never), (1500, 300, "Anna", 1200, 1))
        self.assertTrue(rows[50].free)
        self.assertEqual({p.name for p in rows[50].missing}, {"You", "Ben"})

    def test_alone_and_tools_never_come(self) -> None:
        self.assertFalse({30, 70} & set(self.states(missing=10)))

    def test_the_choices(self) -> None:
        self.assertEqual(self.states(share=False), {10: "all", 40: "all", 50: "all", 60: "buy"})        # two lack it, one may
        self.assertEqual(self.states(share=False, missing=2)[20], "buy")
        self.assertNotIn(60, self.states(missing=0))
        self.assertNotIn(60, self.states(price=39))
        self.assertNotIn(50, self.states(free=False))
        self.assertNotIn(40, self.states(reviews=60))
        self.assertNotIn(10, self.states(skip="10"))
        self.assertEqual(set(self.states(kind="online")), {10, 20, 50})
        self.assertEqual(set(self.states(kind="lan")), {60})
        self.assertEqual(set(self.states(kind="couch")), {40})
        self.assertEqual(set(self.states(played="known")), set())

    def test_new_for_everyone_and_hidden_hours(self) -> None:
        group = [person(ME, "You", me=True, a10=0, a40=1), person(ANNA, "Anna", fh.NO_HOURS, a10=0, a40=0)]
        self.assertEqual([r.appid for r in self.look(group, played="new")], [])       # Anna's hours are hidden: nobody knows
        group[1] = person(ANNA, "Anna", a10=0, a40=2)
        self.assertEqual([r.appid for r in self.look(group, played="new")], [10])
        self.assertEqual([r.appid for r in self.look(group, played="known")], [40])

    def test_a_private_friend_is_not_said_to_lack_anything(self) -> None:
        closed = person(CARL, "Carl", fh.PRIVATE)
        self.assertEqual([r.appid for r in self.look([*self.group, closed])], [r.appid for r in self.look()])
        self.assertEqual(self.look([self.group[0], closed]), [])

    def test_a_game_that_is_not_out_or_not_for_sale_is_no_suggestion(self) -> None:
        for offer in (addons.Offer(addons.OFF), addons.Offer(addons.SOON)):
            rows = gn.picks(self.group, {60: APPS[60]}, {60: offer}, {}, gn.options_from({}))
            self.assertEqual(rows, [])
        unknown = gn.picks(self.group, {60: APPS[60]}, {}, {}, gn.options_from({"ng_price": 5}))
        self.assertEqual([(r.state, r.price) for r in unknown], [("buy", -1)])

    def test_orders(self) -> None:
        def order(sort: str) -> list[int]:
            return [r.appid for r in self.look(sort=sort)]
        self.assertEqual(order("played")[0], 10)
        self.assertEqual(order("name"), [50, 40, 60, 10, 20])
        self.assertEqual(order("fresh")[:2], [50, 20])        # an hour each: what everyone has comes first
        self.assertEqual(order("liked")[-1], 40)
        self.assertEqual(order("price")[-1], 60)

    def test_the_limit_keeps_what_most_own(self) -> None:
        opts = {**gn.options_from({}), "ng_most": 2}
        self.assertEqual(gn.candidates(self.group, opts), ([10, 40], 5))

    def test_the_draw_does_not_repeat_itself(self) -> None:
        rows = self.look()
        self.assertEqual(gn.draw(rows, [r.appid for r in rows[1:]]), rows[0])
        self.assertIsNotNone(gn.draw(rows, [r.appid for r in rows]))
        self.assertIsNone(gn.draw([]))

    def test_the_text_for_the_chat(self) -> None:
        text = gn.invitation(T, self.group, self.look(sort="name"), True, lambda c, cur: f"{c} {cur}")
        self.assertEqual(text.splitlines(), ["Game night with Anna, Ben:", "• Fifty: Missing: me, Ben (free)", "• Forty", "• Sixty: Missing: me (4000 EUR)", "• Ten",
                                             "• Twenty: One copy is enough"])
        self.assertIn("Missing for 1", gn.invitation(T, self.group, self.look(sort="name"), False, lambda c, cur: ""))


class DeskBase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.steam, self.now, self.shop, self.prices = Fake(), 1_000_000.0, [], []
        self.steam.shelves[ME] = played(a10=5, a20=1, a40=2)
        self.steam.shelves[ANNA] = played(a10=1, a60=1)
        self.settings = SimpleNamespace(api_key="key", language="en", fc_pause=0, ng_people=[ANNA])
        self.hours = fh.Desk(Path(tmp.name) / "h.json", ME, lambda: self.settings, client=self.steam, clock=lambda: self.now)
        self.country = "DE"

        def load(ids, known, **_kw):
            self.shop.append(sorted(ids))
            return {a: APPS[a] for a in ids if a in APPS}

        def ask(ids, country, _language):
            self.prices.append((sorted(ids), country))
            return {a: OFFERS[a] for a in ids if a in OFFERS}
        self.desk = gn.Desk(self.hours, lambda: self.settings, country=lambda: self.country, load=load, ask=ask, clock=lambda: self.now)
        self.addCleanup(self.hours.stop)
        self.addCleanup(self.desk.stop)

    def read(self, *ids: str, everything: bool = False) -> None:
        self.assertTrue(self.desk.start(everything, ids))
        self.desk.join()
        self.assertFalse(self.desk.running)


class DeskTests(DeskBase):
    def test_reads_the_group_only_and_nothing_twice(self) -> None:
        self.assertFalse(self.desk.fresh((ANNA,)))
        self.read(ANNA)
        self.assertEqual(self.steam.asked, ["list", ME, ANNA])
        self.assertEqual((self.shop, self.prices), ([[10, 20, 40, 60]], [([20, 40, 60], "DE")]))
        self.assertTrue(self.desk.fresh((ANNA,)))
        self.assertFalse(self.desk.want((ANNA,)))
        self.read(ANNA)
        self.assertEqual((len(self.steam.asked), len(self.shop)), (3, 1))
        rows = self.desk.rows(self.desk.people((ANNA,), "You"))
        self.assertEqual({r.appid: r.state for r in rows}, {10: "all", 20: "share", 40: "buy", 60: "buy"})

    def test_a_first_look_without_anybody_brings_the_friend_list(self) -> None:
        self.assertTrue(self.desk.want(()))
        self.desk.join()
        self.assertTrue(self.hours.friends())
        self.assertEqual((self.shop, self.desk.error), ([], ""))

    def test_old_facts_and_another_country_are_asked_again(self) -> None:
        self.read(ANNA)
        self.country = "US"
        self.assertFalse(self.desk.fresh((ANNA,)))
        self.read(ANNA)
        self.assertEqual((len(self.shop), self.prices[-1]), (1, ([20, 40, 60], "US")))
        self.now += 25 * 3600
        self.assertFalse(self.desk.fresh((ANNA,)))
        self.read(ANNA)
        self.assertEqual(len(self.shop), 2)

    def test_new_friends_turn_up(self) -> None:
        """v3.7.0: the list of friends was read once and never again by this window."""
        self.read(ANNA)
        self.steam.people = [fh.Friend(ANNA, "Anna"), fh.Friend(DORA, "Dora")]
        self.steam.shelves[DORA] = played(a10=1)
        self.read(ANNA, everything=True)
        self.assertEqual([f.name for f in self.hours.friends()], ["Anna", "Dora"])
        self.steam.people = [fh.Friend(ANNA, "Anna")]
        self.assertTrue(self.desk.fresh((ANNA,)))
        self.now += (self.hours.options["fc_hours"] + 1) * 3600
        self.hours.start(False, (ANNA,))                # the comparison reads one friend, that is no reason to ask for the list
        self.hours.join()
        self.assertEqual(len(self.hours.friends()), 2)
        self.assertFalse(self.desk.fresh((ANNA,)))
        self.read(ANNA)
        self.assertEqual([f.name for f in self.hours.friends()], ["Anna"])

    def test_known_prices_outlive_a_closed_shop(self) -> None:
        self.read(ANNA)
        real = self.desk._ask

        def limit(*_a):
            raise ShopError(addons.LIMIT)
        self.desk._ask = limit
        self.read(ANNA, everything=True)
        price = {r.appid: r.price for r in self.desk.rows(self.desk.people((ANNA,), ""))}
        self.assertEqual((self.desk.error, price[60]), ("limit", 4000))
        self.desk._ask, before = real, len(self.prices)
        self.read(ANNA, everything=True)
        self.assertEqual(self.prices[before:], [([20, 40, 60], "DE")], "reload asks about all of them again")

    def test_no_key_and_a_closed_shop_are_told(self) -> None:
        self.settings.api_key = ""
        self.read(ANNA)
        self.assertEqual((self.desk.error, self.shop), ("key", []))
        self.settings.api_key = "key"

        def limit(*_a):
            raise ShopError(addons.LIMIT)
        self.desk._ask = limit
        self.read(ANNA)
        self.assertEqual(self.desk.error, "limit")
        self.assertEqual({r.appid for r in self.desk.rows(self.desk.people((ANNA,), ""))}, {10, 20, 40, 60})
        self.assertFalse(self.desk.fresh((ANNA,)), "the prices are still missing")
        self.desk._ask, self.desk._load = (lambda *_a: {}), (lambda ids, *_a, **_kw: {})
        self.read(ANNA, everything=True)
        self.assertEqual(self.desk.error, "offline")

    def test_a_failure_is_not_repeated_right_away(self) -> None:
        self.settings.api_key = ""
        self.read(ANNA)
        self.assertFalse(self.desk.want((ANNA,)))
        self.assertTrue(self.desk.want((ANNA, BEN)))
        self.desk.join()
        self.now += 61
        self.assertTrue(self.desk.want((ANNA, BEN)))
        self.desk.join()

    def test_stop_ends_the_reading_of_the_friends_too(self) -> None:
        gate = threading.Event()
        self.addCleanup(gate.set)
        real, entered = self.steam.games, threading.Event()

        def slow(*a, **kw):
            entered.set()
            gate.wait(5)
            return real(*a, **kw)
        self.steam.games = slow
        self.desk.start(False, (ANNA, BEN))
        self.assertTrue(entered.wait(5))
        self.desk.stop()
        self.desk.join()
        gate.set()
        self.hours.join()
        self.assertEqual(self.shop, [])
        self.assertFalse(self.desk.want((ANNA, BEN)), "Stop means stop")

    def test_seat_gives_another_account_its_own_desk(self) -> None:
        now = [self.hours]
        seat = gn.Seat(lambda: self.settings, lambda: now[0], lambda _ids: {}, lambda: "DE")
        first = seat.get()
        self.assertIs(seat.get(), first)
        now[0] = SimpleNamespace(me=BEN)
        self.assertIsNot(seat.get(), first)
        self.assertFalse(seat.running)


class PhoneTests(DeskBase):
    def ask(self, **kw) -> dict:
        return rn.answer(self.desk, kw, T)

    def test_answer(self) -> None:
        self.read(ANNA)
        got = self.ask()
        self.assertEqual([(p["name"], p["chosen"]) for p in got["people"]][:2], [("Anna", True), ("Ben", False)])
        self.assertEqual((got["counts"], got["total"]), ({"all": 1, "share": 1, "buy": 2}, 4))
        row = next(r for r in got["items"] if r["appid"] == 60)
        self.assertEqual((row["missing"], row["price"], row["cut"], row["kinds"]), ([""], "40.00 €", 50, ["versus", "lan"]))
        self.assertEqual([r["appid"] for r in self.ask(show="all")["items"]], [10])
        self.assertEqual(self.ask(show="all")["counts"]["buy"], 2)
        self.assertEqual(self.ask(**{"with": "none"})["items"], [])
        self.assertEqual([r["appid"] for r in self.ask(q="six")["items"]], [60])
        self.assertNotIn(10, [r["appid"] for r in rn.answer(self.desk, {}, T, gone={10})["items"]])
        self.assertEqual(self.ask(roll="1", show="all")["drawn"]["appid"], 10)
        self.assertIsNone(self.ask()["drawn"])
        self.assertTrue(self.ask(text="1")["text"].startswith("Game night with Anna:"))
        self.assertNotIn("text", self.ask())

    def test_draw_and_text_keep_to_the_search(self) -> None:
        self.read(ANNA)
        for _ in range(5):
            self.assertEqual(self.ask(roll="1", q="six")["drawn"]["appid"], 60)
        text = self.ask(text="1", q="six")["text"]
        self.assertTrue("Sixty" in text and "Forty" not in text, text)
        got = self.ask(roll="1", text="1", q="nothing like this")
        self.assertEqual((got["drawn"], got["text"], got["total"]), (None, "", 0))

    def test_a_group_with_a_former_friend_can_be_ticked(self) -> None:
        self.read(ANNA)
        self.settings.ng_groups = [{"name": "Gang", "ids": [ANNA, DORA]}, {"name": "Gone", "ids": [DORA]}]
        self.assertEqual([g["ids"] for g in self.ask()["groups"]], [[ANNA], [DORA]])

    def test_opening_reads_what_is_missing(self) -> None:
        self.ask(open="1")
        self.desk.join()
        self.assertEqual(self.steam.asked, ["list", ME, ANNA])
        self.settings.ng_open = False
        self.ask(**{"open": "1", "with": f"{ANNA},{BEN}"})
        self.assertFalse(self.desk.running)

    def test_no_account(self) -> None:
        got = rn.answer(None, {}, T)
        self.assertEqual((got["reading"]["error"], got["people"], got["items"]), ("key", [], []))

    def test_actions(self) -> None:
        saved: list = []

        def act(action: str, has_key: bool = True, **body) -> dict:
            return rn.action(self.desk, action, body, has_key, T, saved.append)
        self.assertFalse(act("night_load", has_key=False)["ok"])
        self.assertTrue(act("night_load", **{"with": [ANNA]})["ok"])
        self.desk.join()
        self.assertTrue(act("night_save", name="Gang", **{"with": f"{ANNA},{DORA},7"})["ok"])
        self.assertEqual(saved[-1][0]["name"], "Gang")
        self.assertIn(ANNA, saved[-1][0]["ids"])
        self.assertFalse(act("night_save", name=" ", **{"with": [ANNA]})["ok"])
        self.settings.ng_groups = saved[-1]
        self.assertTrue(act("night_forget", name="gang")["ok"])
        self.assertEqual(saved[-1], [])
        self.assertTrue(act("night_stop")["ok"])
        self.assertFalse(act("night_dance")["ok"])


if __name__ == "__main__":
    unittest.main()
