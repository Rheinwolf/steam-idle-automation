"""The DLCs of the own games (v3.4.9): what the shop says, what counts as missing, sales and news, the file, the desk and what a phone gets."""
import io
import json
import re
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

from steam_idle import addon_desk as desk_, addons as ad, config as cfg, folder_merge, free_dlc, hidden_games, remote_addons
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import KIND_APP, KIND_FAMILY, Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("addons").TEXTS

ME, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
NOW = 1_800_000_000.0
HOUR, DAY = 3600.0, 86_400.0
EN = Translator("en")


def item(appid, final=None, full=None, cut=0, ends=0, **more):
    out = {"id": appid, "appid": appid, "success": 1, "visible": True, "name": f"DLC {appid}", "type": 4, "release": {"steam_release_date": 1_600_000_000}, **more}
    if final is not None:
        out["best_purchase_option"] = {"final_price_in_cents": str(final), "original_price_in_cents": str(full or final), "discount_pct": cut, "formatted_final_price": f"{final / 100:.2f}€".replace(".", ",")}
        if ends:
            out["best_purchase_option"]["active_discounts"] = [{"discount_amount": "1", "discount_end_date": ends}]
    return out


def options(**kw):
    return ad.options_from(kw)


def paid(price, full=0, cut=0, ends=0.0, name="", kind=4):
    return ad.Offer(ad.PAID, kind, name, price, full or price, cut, ends, 1_600_000_000.0, "EUR")


FREE, SOON, OFF = ad.Offer(ad.FREE, 4, "Gift"), ad.Offer(ad.SOON, 4, "Later"), ad.Offer(ad.OFF, -1, "")
NAMES = {1: "Alpha", 2: "Beta", 3: "Gamma"}


def book_of(lists, offers=None, owned=(), at=NOW):
    book = ad.Book(at, "DE")
    book.learn_lists(lists, lists, at)
    book.learn(offers or {}, at)
    book.know(owned)
    return book


class ShopTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = options(addon_on=1, addon_tell="x", addon_hours=1, addon_cut=0, addon_batch="a", addon_pause=float("nan"), addon_max=-3, addon_games_order=5, addon_skip=[5, -1, True, "7", 5])
        self.assertEqual((o["addon_on"], o["addon_tell"], o["addon_hours"], o["addon_cut"], o["addon_batch"], o["addon_pause"], o["addon_max"], o["addon_games_order"], o["addon_skip"]),
                         (True, "none", 6, 1, 200, 2.0, 0.0, "near", [5]))
        self.assertEqual(ad.options_from(cfg.Settings()), options())

    def test_what_the_shop_says(self):
        asked = []
        rows = [item(1, 499), item(2, 249, 499, 50, 1_800_100_000), item(3, is_free=True), item(4), item(5, 999, release={"is_coming_soon": True}), {"id": 6, "success": 15, "visible": False},
                item(7, 0, 499, 100), "rubbish", {"id": 8, "success": 2}, item(9, 99, type=11), item(77, 5)]

        def opener(request, timeout=0):
            asked.append(request.full_url)
            return io.BytesIO(json.dumps({"response": {"store_items": rows}}).encode())

        got = ad.ask_offers(range(1, 11), "DE", "german", opener)
        self.assertEqual({a: (x.state, x.price, x.full, x.cut) for a, x in got.items()},
                         {1: ("paid", 499, 499, 0), 2: ("paid", 249, 499, 50), 3: ("free", 0, 0, 0), 4: ("off", 0, 0, 0), 5: ("soon", 0, 0, 0), 6: ("off", 0, 0, 0), 7: ("paid", 0, 499, 100), 9: ("paid", 99, 99, 0)})
        self.assertEqual((got[2].ends, got[2].currency, got[9].kind, got[1].released), (1_800_100_000, "EUR", ad.SOUNDTRACK, 1_600_000_000))
        ask = json.loads(parse_qs(urlsplit(asked[0]).query)["input_json"][0])
        self.assertEqual((ask["context"], ask["ids"][0]), ({"language": "german", "country_code": "DE"}, {"appid": 1}))
        self.assertNotIn("key=", asked[0])

    def test_the_lists(self):
        body = {"response": {"dlc_lists": [{"parent_appid": 1, "dlc_appids": [11, 12]}, {"parent_appid": 2}]}}
        self.assertEqual(ad.ask_lists([1, 2], "DE", lambda *_a, **_k: io.BytesIO(json.dumps(body).encode())).get(1), [11, 12])

    def test_troubles(self):
        def opener(body=b"", code=0):
            def go(request, timeout=0):
                if code:
                    raise urllib.error.HTTPError(getattr(request, "full_url", request), code, "no", {}, None)
                return io.BytesIO(body)
            return go

        for made, code in ((opener(code=429), ad.LIMIT), (opener(code=500), ad.NET)):
            for ask in (ad.ask_offers, ad.ask_lists):
                with self.assertRaises(ad.ShopError) as caught:
                    ask([400], "DE", opener=made)
                self.assertEqual(caught.exception.code, code)
        for body in (b"{}", b"[]", b'{"response":{"store_items":5}}'):
            with self.assertRaises(ad.ShopError) as caught:
                ad.ask_offers([400], "DE", opener=opener(body))
            self.assertEqual(caught.exception.code, ad.CHANGED)

    def test_a_few_without_a_word_are_no_error(self):
        def opener(_request, timeout=0):
            return io.BytesIO(json.dumps({"response": {"store_items": [{"id": i, "success": 2} for i in range(1, 30)]}}).encode())
        self.assertEqual(ad.ask_offers([7, 8], "DE", opener=opener), {})
        for ids in ([77], range(1, 30)):                    # not even a row, or a word about nobody: Steam has changed something
            with self.assertRaises(ad.ShopError):
                ad.ask_offers(ids, "DE", opener=opener)


class BookTest(unittest.TestCase):
    def test_what_is_missing_and_how_complete(self):
        book = book_of({1: [11, 12, 13], 2: [21], 3: []}, {11: paid(499), 12: paid(250, 500, 50), 13: FREE, 21: paid(100)}, owned={11, 21, 999})
        c = ad.shelf(book, options(), NAMES, {1: 60}, NOW)
        self.assertEqual([r.appid for r in c.rows], [12, 13])
        self.assertEqual([(g.name, g.have, g.all, g.left, g.cost, g.full, g.percent) for g in c.games], [("Alpha", 1, 3, 2, 250, 500, 33), ("Beta", 1, 1, 0, 0, 0, 100)])
        self.assertEqual((c.cost, c.full, len(c.sale), [r.appid for r in c.free], c.known, c.asked, book.owned), (250, 500, 1, [13], True, 3, frozenset({11, 21})))

    def test_nobody_knows_what_is_owned(self):
        book = book_of({1: [11]}, {11: paid(499)}, owned=None)
        c = ad.shelf(book, options(), NAMES, {}, NOW)
        self.assertEqual((c.known, len(c.rows)), (False, 1))
        self.assertIn(EN("addon_unsure"), desk_.sum_text(EN, c))
        book.know({11})
        book.know(None)                                     # no answer wipes nothing
        self.assertEqual(ad.shelf(book, options(), NAMES, {}, NOW).rows, ())

    def test_what_the_options_leave_out(self):
        offers = {11: paid(5, name="Alpha - Song", kind=ad.SOUNDTRACK), 12: SOON, 13: OFF, 14: paid(9)}
        book = book_of({1: [11, 12, 13, 14], 2: [14]}, offers)

        def ids(gone=(), minutes=None, **kw):
            return sorted((r.appid, r.base) for r in ad.shelf(book, options(**kw), NAMES, minutes or {}, NOW, gone).rows)
        self.assertEqual(ids(), [(11, 1), (14, 1), (14, 2)])
        self.assertEqual(ids(addon_music=False, addon_soon=True, addon_off=True), [(12, 1), (13, 1), (14, 1), (14, 2)])
        self.assertEqual(ids({1}), [(14, 2)])
        self.assertEqual(ids(addon_skip=[14]), [(11, 1)])
        self.assertEqual(ids(addon_skip=[1]), [(14, 2)])
        self.assertEqual(ids(minutes={2: 600}, addon_played=10), [(14, 2)])
        c = ad.shelf(book, options(), NAMES, {}, NOW)
        self.assertEqual((c.cost, c.rows[0].name, [r.music for r in c.rows if r.appid == 11]), (14, "Song", [True]))        # 14 belongs to two games and is paid once

    def test_orders(self):
        book = book_of({1: [11, 12], 2: [21], 3: [31]}, {11: paid(300, name="B"), 12: paid(500, 1000, 50, name="C"), 21: paid(100, name="A"), 31: SOON}, owned=())

        def ids(order):
            return [r.appid for r in ad.shelf(book, options(addon_order=order, addon_soon=True), NAMES, {}, NOW).rows]
        self.assertEqual([ids(o) for o in ("cut", "price", "name", "game")], [[12, 21, 11, 31], [21, 11, 12, 31], [21, 11, 12, 31], [11, 12, 21, 31]])
        self.assertEqual(len(ids("newest")), 4)
        book.know({21})

        def games(order):
            return [g.appid for g in ad.shelf(book, options(addon_games_order=order), NAMES, {1: 5, 2: 900}, NOW).games]
        self.assertEqual([games(o) for o in ad.GAME_ORDERS], [[1, 2]] * 4)                                                  # what is complete comes last

    def test_a_sale_that_is_over(self):
        book = book_of({1: [11]}, {11: paid(100, 400, 75, NOW + HOUR)})
        self.assertEqual([(r.price, r.cut) for r in ad.shelf(book, options(), NAMES, {}, NOW + 2).rows], [(100, 75)])
        self.assertEqual([(r.price, r.cut, r.ends) for r in ad.shelf(book, options(), NAMES, {}, NOW + HOUR).rows], [(400, 0, 0.0)])
        self.assertEqual((book.due([1], 24, NOW + HOUR - 1), book.due([1], 24, NOW + HOUR)), ([], [11]))

    def test_what_is_due(self):
        book = book_of({1: [11, 12, 13], 2: []}, {11: paid(1), 12: OFF, 13: paid(1)}, owned={13})
        self.assertEqual((book.lists_due([1, 2, 3], 7, NOW + DAY), sorted(book.lists_due([1, 2], 7, NOW + 7 * DAY)), book.lists_due([1], 7, NOW, True)), ([3], [1, 2], [1]))
        self.assertEqual([book.due([1], 24, NOW + d * DAY) for d in (0.5, 1, 7, 30)], [[], [11], [11, 12], [11, 12, 13]])
        self.assertEqual((book.due([1], 24, NOW, True), sorted(book.due([1], 24, NOW - 5))), ([11, 12], [11, 12, 13]))      # by hand; the clock was set back

    def test_new_ones_and_announced_ones(self):
        book = book_of({1: [11]}, {11: SOON})
        self.assertEqual(book.news, [])                     # the first list of a game is no news
        self.assertEqual([(n.appid, n.kind) for n in book.learn_lists([1, 2], {1: [11, 12], 2: [21]}, NOW + 1)], [(12, "new")])
        self.assertEqual([(n.appid, n.kind) for n in book.learn({11: paid(5), 12: paid(7)}, NOW + 2)], [(11, "out")])
        self.assertEqual([(n.kind, r.appid) for n, r in ad.shelf(book, options(), NAMES, {}, NOW).news], [("out", 11), ("new", 12)])
        book.learn_lists([1], {}, NOW + 3)                  # a list only grows
        self.assertEqual(book.lists[1], (NOW + 3, (11, 12)))
        book.tidy([2], NOW + 9)                              # Steam only named a part of the library: what is known and told stays
        self.assertEqual((sorted(book.lists), sorted(book.facts), len(book.news)), ([1, 2], [11, 12], 2))
        book.tidy([2], NOW + 3 + ad.KEEP)
        self.assertEqual((list(book.lists), list(book.facts), book.news), ([2], [], []))

    def test_deals_are_told_once(self):
        o, book = options(addon_max=5), book_of({1: [11, 12, 13]}, {11: paid(400, 1000, 60, NOW + DAY), 12: paid(600, 2000, 70), 13: paid(400, 500, 20)})

        def told(now=NOW):
            return [r.appid for r in ad.deals(book, ad.shelf(book, o, NAMES, {}, now).rows, o)]
        self.assertEqual((told(), told()), ([11], []))
        book.learn({11: paid(300, 1000, 70, NOW + DAY)}, NOW + 5)
        self.assertEqual((told(), told()), ([11], []))      # cheaper still
        book.learn({11: paid(400, 1000, 60, NOW + 9 * DAY)}, NOW + 8 * DAY)
        self.assertEqual(told(NOW + 8 * DAY), [11])         # the next sale

    def test_another_country(self):
        book = book_of({1: [11]}, {11: paid(400, 1000, 60)})
        book.move("DE")
        self.assertTrue(book.facts[11].at)
        book.move("US")
        self.assertEqual((book.facts[11].at, book.currency, book.due([1], 24, NOW), ad.shelf(book, options(), NAMES, {}, NOW).rows), (0.0, "", [11], ()))

    def test_a_hiccup(self):
        book = book_of({i: [i * 10] for i in range(1, 12)})
        self.assertTrue(ad.hiccup(book, range(1, 12), {}))
        self.assertFalse(ad.hiccup(book, range(1, 12), {3: [30]}))
        self.assertFalse(ad.hiccup(book, range(1, 5), {}))

    def test_the_file_and_two_folders(self):
        a, b = book_of({1: [11]}, {11: paid(400, 800, 50)}, owned={11}), book_of({1: [11, 12], 2: [21]}, {11: paid(300), 12: FREE}, owned=None, at=NOW + 100)
        b.learn_lists([1], {1: [11, 12, 13]}, NOW + 200)
        self.assertEqual(ad.books_from(json.loads(json.dumps(ad.books_to({ME: b}))))[ME], b)
        got = ad.books_from(folder_merge.JSON_RULES[ad.FILE](ad.books_to({ME: a}), ad.books_to({ME: b, OTHER: a}), True))
        self.assertEqual((got[ME].lists[1], got[ME].facts[11].price, got[ME].owned, len(got[ME].news), got[OTHER]), ((NOW + 200, (11, 12, 13)), 300, frozenset({11}), 1, a))
        for rubbish in (None, [], {"accounts": 5}, {"accounts": {ME: 5}}, {"accounts": {ME: {"games": {"x": 1, "5": []}, "dlcs": {"6": ["odd"], "7": 3}, "news": [5, [1, 2, "x", 3]], "owned": "a"}}}):
            for book in ad.books_from(rubbish).values():
                self.assertEqual((book.lists, book.facts, book.news, book.owned), ({}, {}, [], None))

    def test_names(self):
        self.assertEqual([ad.bare(n, "Portal") for n in ("Portal - Extra Maps", "Portal: OST", "Portal", "Portal 2", "Other")], ["Extra Maps", "OST", "Portal", "Portal 2", "Other"])
        self.assertEqual([ad.bare(n, "Rust") for n in ("Rustic Pack", "Rust Voice Props", "RUST: Sunburn", "Rust2 Extra")], ["Rustic Pack", "Voice Props", "Sunburn", "Rust2 Extra"])     # v3.5.1

    def test_a_list_that_was_cut_off_grows_without_news(self):
        """v3.5.1: Train Simulator has 897 DLCs, and only 500 were asked for."""
        self.assertGreater(free_dlc.DLC_PER_GAME, 2000)
        book = book_of({1: range(100, 600), 2: range(1000, 1499)})
        self.assertEqual(len(book.learn_lists([1, 2], {1: range(100, 997), 2: range(1000, 1500)}, NOW + 1)), 1)
        self.assertEqual((len(book.lists[1][1]), len(book.learn_lists([1], {1: range(100, 998)}, NOW + 2))), (897, 1))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, wishlist_country="DE", addon_pause=0.5)
        self.now, self.jobs, self.logs, self.asked, self.notes, self.broken = NOW, [], [], [], [], ""
        self.dlcs = {10: [11, 12], 20: [21]}
        self.shop = {11: paid(400, name="Alpha: One"), 12: paid(250, 500, 50, name="Two"), 21: paid(100, name="Three")}
        self.mine = {10, 20, 21}
        self.games = [Game(10, "Alpha", 600), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Lent", kind=KIND_FAMILY), Game(50, "Tool", kind=KIND_APP)]
        self.desk = desk_.AddonDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, owned=lambda: self.mine, log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                                    desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                                    lists=self.lists, offers=self.offers, clock=lambda: self.now)

    def lists(self, appids, country):
        self.asked.append(("lists", country, tuple(appids)))
        if self.broken:
            raise ad.ShopError(self.broken)
        return {a: self.dlcs[a] for a in appids if a in self.dlcs}

    def offers(self, appids, country, language):
        self.asked.append(("prices", country, tuple(appids)))
        return {a: self.shop[a] for a in appids if a in self.shop}

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def look(self, manual=True):
        got = self.desk.start(manual)
        self.run_jobs()
        return got

    def rows(self, place=hidden_games.TOOLS):
        return [(r.game, r.name) for r in self.desk.shelf(place).rows]

    def test_a_look(self):
        self.assertTrue(self.look())
        self.assertEqual(self.asked, [("lists", "DE", (10, 20, 30)), ("prices", "DE", (11, 12, 21))])
        self.assertEqual((self.rows(), self.desk.view.at, self.desk.view.error), ([("Alpha", "Two"), ("Alpha", "One")], NOW, ""))
        self.assertEqual(self.logs, ["DLCs of your games: " + EN("addon_log", games=3, n=2, sale=1)])
        self.assertEqual(ad.load(cfg.DATA_DIR / ad.FILE)[ME].owned, frozenset({21}))
        self.look(False)
        self.assertEqual(len(self.asked), 2)
        self.look()
        self.assertEqual(self.asked[2:], [("lists", "DE", (10, 20, 30)), ("prices", "DE", (11, 12))])           # by hand everything, but what is owned has no news

    def test_by_itself(self):
        clock = 0.0

        def tick(hours=0.0):
            nonlocal clock
            clock += 300.0
            self.now += hours * HOUR
            self.desk.tick(clock)
            self.run_jobs()
        self.desk.tick(0.0)
        self.assertIsNone(self.desk._thread)
        tick()                                              # first whose list it is, then the look
        tick()
        self.assertEqual(len(self.asked), 2)
        tick(23)
        self.assertEqual(len(self.asked), 2)
        tick(1)
        self.assertEqual(self.asked[2:], [("prices", "DE", (11, 12))])                                         # the lists only once a week
        self.s.addon_on = False
        tick(500)
        self.assertEqual(len(self.asked), 3)

    def test_messages(self):
        self.look()
        self.assertEqual(self.notes, [])
        self.shop[11], self.now = paid(100, 400, 75, name="Alpha: One"), self.now + 25 * HOUR
        self.look()
        self.assertEqual(self.notes, [])                    # off until somebody wants them
        self.s.addon_tell, self.now = "both", self.now + 25 * HOUR
        self.look()
        self.assertEqual(self.notes, [])                    # known already
        self.dlcs[20], self.shop[22], self.shop[11] = [21, 22], paid(700, name="Four"), paid(80, 400, 80, name="Alpha: One")
        self.now += 25 * HOUR
        self.look()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertEqual(self.notes[1][2].splitlines(), [EN("addon_say_new", game="Beta", name="Four", price="7.00 €"), EN("addon_say_sale", game="Alpha", name="One", price="0.80 € (−80 %)")])
        self.assertEqual(self.notes[1][3], EN("addon_plain", n=2))
        self.assertNotIn("Alpha", self.notes[1][3])

    def test_a_big_sale(self):
        """v3.5.1: every line built the whole list anew, and the window stood still for seconds."""
        self.games = [Game(i, f"G{i}") for i in range(1, 61)]
        self.dlcs = {i: [i + 100] for i in range(1, 61)}
        self.shop = {i + 100: paid(500) for i in range(1, 61)}
        self.s.addon_tell = "both"
        self.look()
        self.shop, self.now = {a: paid(100, 500, 80) for a in self.shop}, self.now + 25 * HOUR
        self.dlcs[1] = [101, 999]
        self.shop[999] = paid(100, 500, 80, name="Fresh")   # new and cheap: named once
        built, real = [], ad.shelf
        with mock.patch.object(ad, "shelf", lambda *a: (built.append(1), real(*a))[1]):
            self.look()
        self.assertLess(len(built), 6)
        lines = self.notes[1][2].splitlines()
        self.assertEqual((len(lines), lines[0], lines[-1], self.notes[1][3]),
                         (desk_.LINES + 1, EN("addon_say_new", game="G1", name="Fresh", price="1.00 € (−80 %)"), EN("trophy_more", n=61 - desk_.LINES), EN("addon_plain", n=61)))

    def test_another_country_is_no_sale(self):
        """v3.5.1: prices of another country are new to the program, not on sale since today."""
        self.s.addon_tell = "both"
        self.look()
        self.s.wishlist_country, self.shop[11] = "US", paid(100, 400, 75, name="Alpha: One")
        self.desk.options_changed()
        self.look(False)
        self.assertEqual((self.asked[-1], self.notes), (("prices", "US", (11, 12, 21)), []))
        self.shop[11], self.now = paid(50, 400, 87, name="Alpha: One"), self.now + 25 * HOUR
        self.look(False)
        self.assertEqual(len(self.notes), 3)

    def test_an_option_changed_during_a_look(self):
        """v3.5.1: the look on its way knows nothing of it, so another one follows at once and not only tomorrow."""
        real = self.desk._offers

        def change(*a):
            self.s.wishlist_country = "US"
            self.desk.options_changed()
            return real(*a)
        self.desk.tick(0.0)
        self.desk._offers = change
        self.look()
        self.desk._offers = real
        for clock in (300.0, 600.0, 900.0):
            self.desk.tick(clock)
            self.run_jobs()
        self.assertEqual([a[1] for a in self.asked if a[0] == "prices"], ["DE", "US"])

    def test_a_message_names_nothing_hidden_or_perhaps_owned(self):
        self.s.addon_tell, self.s.hidden_games = "sale", [10]
        self.look()
        self.shop[11], self.now = paid(100, 400, 75), self.now + 25 * HOUR
        self.look()
        self.assertEqual(self.notes, [])
        self.s.hidden_games, self.mine = [], None
        self.desk._books[ME].owned = None
        self.shop[11], self.now = paid(50, 400, 87), self.now + 25 * HOUR
        self.look()
        self.assertEqual((self.notes, self.desk.shelf(hidden_games.TOOLS).known), ([], False))

    def test_the_library(self):
        self.s.addon_family, self.s.addon_played = True, 1
        self.look()
        self.assertEqual(self.asked[0], ("lists", "DE", (10, 20)))
        self.s.addon_played, self.asked[:] = 0, []
        self.desk.options_changed()
        self.assertTrue(self.desk._soon)
        self.look(False)
        self.assertEqual(self.asked[0], ("lists", "DE", (30, 40)))
        self.games = []
        self.look()
        self.assertEqual((self.desk.view.error, len(ad.load(cfg.DATA_DIR / ad.FILE)[ME].lists)), (desk_.NO_GAMES, 4))        # an empty library wipes nothing

    def test_troubles(self):
        for code in (ad.NET, ad.CHANGED):
            self.broken = code
            self.look()
            self.assertEqual((self.desk.view.error, self.desk.view.at), (code, 0))
            self.assertIn(EN(desk_.ERRORS[code]), desk_.status_text(EN, self.desk))
        self.broken = ad.LIMIT
        self.look()
        self.assertEqual((self.look(), self.desk.action("addon_look")["ok"], self.desk.resting), (False, False, True))
        self.now, self.broken = self.now + desk_.REST, ""
        self.assertTrue(self.look())
        self.assertEqual((self.desk.view.error, len(self.rows())), ("", 2))

    def test_a_hiccup_changes_nothing(self):
        self.games = [Game(i, f"G{i}") for i in range(1, 21)]
        self.dlcs = {i: [i + 100] for i in range(1, 21)}
        self.shop = {i + 100: paid(5) for i in range(1, 21)}
        self.look()
        self.dlcs = {}
        self.look()
        self.assertEqual((self.desk.view.error, len(self.rows())), (ad.CHANGED, 20))

    def test_stopping_and_another_account(self):
        self.s.addon_batch = 20
        self.games = [Game(i, f"G{i}") for i in range(1, 60)]
        real = self.desk._lists
        self.desk._lists = lambda *a: (self.desk.stop(), real(*a))[1]
        self.look()
        self.assertEqual((len(self.asked), self.desk.view.at), (1, 0))
        self.desk._lists = real
        self.s.language = "de"                              # any other setting must not lift the stop
        self.desk.options_changed()
        self.s.addon_order = "name"
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.desk.tick(999.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 1)

        def switch(*a):
            self.s.steam_id = OTHER
            self.desk.options_changed()
            return real(*a)
        self.desk._lists = switch
        self.look()
        self.assertEqual((self.desk.view.at, self.rows()), (0, []))
        self.assertNotIn(OTHER, ad.load(cfg.DATA_DIR / ad.FILE))

    def test_what_was_bought_since(self):
        self.look()
        self.mine = {*self.mine, 12}
        self.desk.wake(True)
        self.assertIsNone(self.desk._thread)                # just now
        self.now += desk_.LICENCES
        self.desk.wake(True)
        self.run_jobs()
        self.assertEqual((self.rows(), len(self.asked)), ([("Alpha", "One")], 2))           # no question to Steam for that

    def test_for_the_phone(self):
        first = remote_addons.answer(self.desk, {"open": "1"})
        self.assertTrue(first["running"])
        self.jobs.pop(0)()
        self.run_jobs()
        got = remote_addons.answer(self.desk, {})
        self.assertEqual((got["running"], got["asked"], got["known"], got["counts"], got["total"]), (False, 3, True, {"all": 2, "sale": 1, "free": 0, "news": 0, "games": 2}, 2))
        self.assertEqual((got["left"], got["cost"], got["full"]), (1, "6.50 €", "9.00 €"))
        self.assertEqual(got["items"][0], {"appid": 12, "name": "Alpha: Two", "title": "Two", "game": "Alpha", "state": "paid", "price": "2.50 €", "full": "5.00 €", "cut": 50, "ends": 0,
                                           "released": 1_600_000_000, "at": 0})
        games = remote_addons.answer(self.desk, {"show": "games"})["items"]
        self.assertEqual(games, [{"appid": 10, "name": "Alpha", "have": 0, "all": 2, "left": 2, "percent": 0, "price": "6.50 €", "full": "9.00 €"},
                                 {"appid": 20, "name": "Beta", "have": 1, "all": 1, "left": 0, "percent": 100, "price": "", "full": ""}])
        self.assertEqual([len(remote_addons.answer(self.desk, a)["items"]) for a in ({"game": "10"}, {"game": "20"}, {"game": "x"}, {"q": "one"}, {"show": "sale"})], [2, 0, 2, 1, 1])
        self.s.hidden_games = [10]
        self.assertEqual(remote_addons.answer(self.desk, {"show": "x"})["items"], [])
        self.assertNotIn(ME, json.dumps(got))
        self.assertEqual([self.desk.action(a)["ok"] for a in ("addon_stop", "addon_x", "addon_look")], [True, False, True])
        self.run_jobs()


class ServerTest(unittest.TestCase):
    def test_the_server_without_a_window(self):
        """v3.5.1: it has no Free Packages, and every look ended as "no connection"."""
        from steam_idle import headless
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name) / "data")
        engine = headless.Engine(echo=lambda *_a: None, probe=lambda *_a: "ready")
        engine.games = [Game(10, "Alpha", 600)]
        self.assertFalse(hasattr(engine, "free"))
        with mock.patch.object(headless, "find_steam_folder", lambda _p: None):
            self.assertIsNone(engine._on_account())
        with mock.patch.object(headless, "find_steam_folder", lambda _p: Path(tmp.name)), \
                mock.patch.object(headless, "owned_packages", lambda _p: (frozenset({10, 11}), frozenset({5}))):
            self.assertEqual(engine._on_account(), {10, 11})
            jobs, desk = [], engine.addons
            desk.post, desk._owner = jobs.append, lambda _s: ME
            desk._lists, desk._offers = lambda _a, _c: {10: [11, 12]}, lambda a, _c, _l: {x: paid(100, name=f"No {x}") for x in a}
            engine.settings.addon_pause = 0.5
            self.assertTrue(desk.start())
            end = time.monotonic() + 20
            while not jobs and time.monotonic() < end:
                time.sleep(0.002)
            jobs.pop()()
        self.assertEqual((desk.view.error, [r.appid for r in desk.shelf(hidden_games.TOOLS).rows]), ("", [12]))


class TextTest(unittest.TestCase):
    def test_every_language_says_everything(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))

    def test_every_error_has_a_text(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for key in desk_.ERRORS.values():
                self.assertNotEqual(t(key), key)


if __name__ == "__main__":
    unittest.main()
