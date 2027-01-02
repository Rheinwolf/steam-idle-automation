"""Games that can no longer be bought (v3.4.7): what the shop says, the second look, the file, the desk and what a phone gets."""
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

from steam_idle import config as cfg, folder_merge, gone_desk as gd, gone_games as gg, hidden_games, remote_gone
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import KIND_APP, KIND_FAMILY, Game
from steam_idle.savegames import STEAMID64_BASE
from steam_idle.wishlist import WishItem

TEXTS = area("gone").TEXTS

ME, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
NOW = 1_800_000_000.0
HOUR = 3600.0
PRICE = {"best_purchase_option": {"packageid": 1, "final_price_in_cents": "193"}}
# as Steam really answered on 2026-12-29: sold, free, off sale with a page, no page at all, not in Germany, a tool
STEAM = [{"id": 400, "appid": 400, "success": 1, "visible": True, "name": "Portal", "type": 0, **PRICE},
         {"id": 570, "appid": 570, "success": 1, "visible": True, "name": "Dota 2", "type": 0, "is_free": True},
         {"id": 241560, "appid": 241560, "success": 1, "visible": True, "name": "The Crew™", "type": 0, "unlisted": True, "release": {"steam_release_date": 1417543200}},
         {"item_type": 0, "id": 224060, "success": 15, "visible": False, "name": "", "appid": 224060},
         {"id": 21090, "success": 15, "visible": False, "unvailable_for_country_restriction": True, "name": "F.E.A.R."},
         {"id": 100, "appid": 100, "success": 1, "visible": True, "name": "Deleted Scenes", "type": 14}]
SOLD, UNSOLD, PAGE, REGION = (gg.Offer(s, 0) for s in (gg.SOLD, gg.UNSOLD, gg.PAGE, gg.REGION))


def options(**kw):
    return gg.options_from(kw)


def book_of(at=NOW, **states):
    book = gg.Book(at, "DE")
    book.learn({int(a[1:]): gg.Offer(s, 0) for a, s in states.items()}, at, 0)
    return book


class ShopTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = options(gone_on=1, gone_tell="x", gone_hours=1, gone_sure=99, gone_batch="a", gone_pause=float("nan"), gone_skip=[5, -1, True, "7", 5])
        self.assertEqual((o["gone_on"], o["gone_tell"], o["gone_hours"], o["gone_sure"], o["gone_batch"], o["gone_pause"], o["gone_skip"]), (True, "none", 6, 72, 200, 2.0, [5]))
        self.assertEqual(gg.options_from(cfg.Settings()), options())

    def test_what_the_shop_says(self):
        asked = []

        def opener(request, timeout=0):
            asked.append(request.full_url)
            return io.BytesIO(json.dumps({"response": {"store_items": [*STEAM, "rubbish", {"id": 7, "success": 2}, {"id": 8, "success": 1, "type": 0, "release": {"is_coming_soon": True}}]}}).encode())

        got = gg.fetch([400, 570, 241560, 224060, 21090, 100, 7, 8, 9], "DE", opener)
        self.assertEqual({a: (x.state, x.kind) for a, x in got.items()},
                         {400: ("sold", 0), 570: ("sold", 0), 241560: ("unsold", 0), 224060: ("page", -1), 21090: ("region", -1), 100: ("unsold", 14), 8: ("soon", 0)})     # 7 and 9: nothing said
        ask = json.loads(parse_qs(urlsplit(asked[0]).query)["input_json"][0])
        self.assertEqual((ask["context"]["country_code"], ask["ids"][0]), ("DE", {"appid": 400}))
        self.assertNotIn("key=", asked[0])

    def test_troubles(self):
        def opener(body=b"", code=0):
            def go(request, timeout=0):
                if code:
                    raise urllib.error.HTTPError(request.full_url, code, "no", {}, None)
                return io.BytesIO(body)
            return go

        for made, code in ((opener(code=429), gg.LIMIT), (opener(code=500), gg.NET), (opener(b"<html>"), gg.NET), (opener(b"{}"), gg.CHANGED), (opener(b"[]"), gg.CHANGED), (opener(b'{"response":{"store_items":5}}'), gg.CHANGED)):
            with self.assertRaises(gg.ShopError) as caught:
                gg.fetch([400], "DE", made)
            self.assertEqual(caught.exception.code, code)

    def test_a_few_games_without_a_word_are_no_error(self):
        def opener(_request, timeout=0):
            return io.BytesIO(json.dumps({"response": {"store_items": [{"id": i, "success": 2} for i in range(1, 30)]}}).encode())
        self.assertEqual(gg.fetch([7, 8], "DE", opener), {})
        for ids in ([77], range(1, 30)):                    # not even a row, or a word about nobody: Steam has changed something
            with self.assertRaises(gg.ShopError):
                gg.fetch(ids, "DE", opener)

    def test_what_was_never_for_sale(self):
        self.assertEqual([gg.trial(k, "x") for k in (0, 2, 6, 1, 4, 12, 13, 14)], ["", "", "apps", "demos", "tools", "demos", "tools", "tools"])
        for name in ("Hunt Playtest", "Dying Light - Public Test", "Dead by Daylight PTB", "Left 4 Dead 2 Beta", "Rust Dedicated Server", "Source SDK", "Rage Demo"):
            self.assertTrue(gg.trial(-1, name), name)
        for name in ("Test Drive Unlimited 2", "Alpha Protocol", "Demolition Company", "Deadpool", "Betadwarf"):
            self.assertFalse(gg.trial(-1, name), name)


class BookTest(unittest.TestCase):
    def test_the_first_look_knows_no_day(self):
        book = book_of(a1="sold", a2="page")
        self.assertEqual((book.facts[2].since, book.facts[2].seen, book.news), (0, NOW, []))
        self.assertEqual(gd.since_text(Translator("en"), gg.shelf(book, options(), {2: "B"}, {}).rows[0]), "before " + time.strftime("%Y-%m-%d", time.localtime(NOW)))

    def test_only_a_second_look_counts(self):
        book, sure = book_of(a1="sold"), 12 * HOUR
        self.assertEqual(book.learn({1: UNSOLD}, NOW + HOUR, sure), [])
        self.assertEqual((book.facts[1].state, book.second({1}), gg.shelf(book, options(), {1: "A"}, {}).waiting), ("sold", NOW + HOUR, 1))
        self.assertEqual(book.learn({1: UNSOLD}, NOW + 5 * HOUR, sure), [])
        self.assertEqual([(n.kind, n.at, n.state) for n in book.learn({1: PAGE}, NOW + 13 * HOUR, sure)], [("gone", NOW + HOUR, "page")])     # the day it was noticed, not the day it was certain
        self.assertEqual((book.facts[1].since, book.second({1})), (NOW + HOUR, 0))
        self.assertEqual(book.learn({1: UNSOLD}, NOW + 20 * HOUR, sure), [])
        self.assertEqual((book.facts[1].state, book.facts[1].since), ("unsold", NOW + HOUR))
        self.assertEqual([n.kind for n in book.learn({1: SOLD}, NOW + 21 * HOUR, sure)], ["back"])
        self.assertEqual((book.facts[1].since, [n.kind for n in book.news]), (0, ["back", "gone"]))

    def test_a_bad_day_of_the_shop_leaves_no_trace(self):
        book = book_of(a1="sold")
        book.learn({1: PAGE}, NOW + HOUR, 12 * HOUR)
        self.assertEqual(book.learn({1: SOLD}, NOW + 14 * HOUR, 12 * HOUR), [])
        self.assertEqual((book.facts[1].maybe, book.news), ("", []))
        self.assertEqual([n.kind for n in book.learn({1: PAGE}, NOW + 15 * HOUR, 0)], ["gone"])        # 0 hours: at once

    def test_most_of_them_at_once_is_a_hiccup(self):
        book = book_of(**{f"a{i}": "sold" for i in range(1, 13)})
        self.assertTrue(gg.hiccup(book, {i: PAGE for i in range(1, 13)}))
        self.assertFalse(gg.hiccup(book, {i: PAGE if i < 5 else SOLD for i in range(1, 13)}))
        self.assertFalse(gg.hiccup(book, {i: PAGE for i in range(1, 6)}))
        self.assertFalse(gg.hiccup(gg.Book(), {i: PAGE for i in range(1, 30)}))         # the first look

    def test_what_is_due(self):
        o, book = options(), book_of(a1="sold", a2="sold")
        self.assertEqual(book.due([1, 2, 3], o, NOW + HOUR), [3])
        self.assertEqual(sorted(book.due([1, 2], o, NOW + 24 * HOUR)), [1, 2])
        self.assertEqual(sorted(book.due([1, 2], o, NOW - 5)), [1, 2])                  # the clock was set back
        book.learn({1: PAGE}, NOW + 2 * HOUR, 12 * HOUR)
        self.assertEqual((book.due([1, 2], o, NOW + 13 * HOUR), book.due([1, 2], o, NOW + 14 * HOUR)), ([], [1]))
        self.assertEqual(sorted(book.due([1, 2], o, NOW + 3 * HOUR, True)), [1, 2])

    def test_another_country_is_no_news(self):
        book = book_of(a1="sold", a2="region", a3="page")
        book.learn({3: SOLD}, NOW + 1, 0)
        book.learn({3: PAGE}, NOW + 2, 0)
        news = list(book.news)
        book.move("US")
        self.assertEqual(sorted(book.due([1, 2, 3], options(), NOW + 3)), [1, 2, 3])
        self.assertEqual(book.learn({1: UNSOLD, 2: SOLD, 3: UNSOLD}, NOW + 4, 0), [])
        self.assertEqual((book.news, book.facts[1].since, book.facts[1].seen, book.facts[3].since), (news, 0, NOW + 4, NOW + 2))

    def test_a_game_that_is_missing_for_a_while_keeps_its_day(self):
        book = book_of(a1="sold", a2="sold")
        book.learn({1: PAGE}, NOW + 5, 0)
        book.tidy({2}, NOW + 9)                             # Steam only named a part of the library, or an option was switched off
        self.assertEqual((book.facts[1].since, len(book.news)), (NOW + 5, 1))
        book.tidy({2}, NOW + 5 + gg.KEEP)
        self.assertEqual((set(book.facts), book.news), ({2}, []))

    def test_the_shelf(self):
        book = book_of(a1="unsold", a2="page", a3="region", a4="sold")
        book.learn({4: UNSOLD, 5: gg.Offer("unsold", 14, "Tool"), 6: gg.Offer("page", -1, ""), 7: gg.Offer("unsold", 0, "Wished")}, NOW + 9, 0)
        book.wished = frozenset({7})
        names, minutes = {1: "delta", 2: "Alpha", 3: "Charlie", 4: "Bravo", 5: "Tool", 6: "Some Playtest"}, {2: 60, 3: 600}

        def ids(gone=(), **kw):
            return [r.appid for r in gg.shelf(book, options(**kw), names, minutes, gone).rows]
        self.assertEqual(ids(), [4, 2, 3, 1])
        self.assertEqual(ids(gone_order="name"), [2, 4, 3, 1])
        self.assertEqual(ids(gone_order="hours"), [3, 2, 4, 1])
        self.assertEqual(sorted(ids(gone_tools=True)), [1, 2, 3, 4, 5])
        self.assertEqual(sorted(ids(gone_demos=True)), [1, 2, 3, 4, 6])
        self.assertEqual(ids({4}, gone_skip=[2], gone_wishes=True, gone_order="name"), [3, 1, 7])
        c = gg.shelf(book, options(gone_wishes=True), names, minutes)
        self.assertEqual(([c.count(s) for s in gg.LOST], c.asked, [r.wish for r in c.rows if r.appid == 7], [n.appid for n in c.news]), ([3, 1, 1], 5, [True], [4]))

    def test_the_file_and_two_folders(self):
        a, b = book_of(a1="sold", a2="page"), book_of(NOW + 100, a1="sold", a2="page")
        a.learn({1: UNSOLD}, NOW + 50, 0)
        b.learn({1: UNSOLD}, NOW + 200, 0)
        b.learn({9: gg.Offer("sold", 0, "Nine")}, NOW + 200, 0)
        b.learn({9: PAGE}, NOW + 201, HOUR)
        self.assertEqual(gg.books_from(json.loads(json.dumps(gg.books_to({ME: b}))))[ME], b)
        got = gg.books_from(folder_merge.JSON_RULES[gg.FILE](gg.books_to({ME: a}), gg.books_to({ME: b, OTHER: a}), True))
        self.assertEqual((got[ME].facts[1].since, got[ME].facts[2].seen, got[ME].facts[9].maybe, len(got[ME].news)), (NOW + 50, NOW, "page", 2))
        self.assertEqual(got[OTHER], a)
        b.country = "US"
        self.assertEqual(len(gg.books_from(gg.merge(gg.books_to({ME: a}), gg.books_to({ME: b}), True))[ME].news), 1)
        for rubbish in (None, [], {"accounts": 5}, {"accounts": {ME: 5}}, {"accounts": {ME: {"games": {"x": 1, "5": ["sold"], "6": ["odd", 0, 0, 0, 0, "", "", 0]}, "news": [5, [1, "gone"]], "wished": [None, "a"]}}}):
            for book in gg.books_from(rubbish).values():
                self.assertEqual((book.facts, book.news, book.wished), ({}, [], frozenset()))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, wishlist_country="DE", gone_pause=0.5, gone_sure=0)
        self.now, self.jobs, self.logs, self.asked, self.notes, self.broken, self.wish = NOW, [], [], [], [], {}, []
        self.shop = {"DE": {10: SOLD, 20: UNSOLD, 30: REGION}, "US": {}, "GB": {}}
        self.games = [Game(10, "Alpha", 600), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Lent", kind=KIND_FAMILY), Game(50, "Tool", kind=KIND_APP)]
        self.desk = gd.GoneDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                                desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                                fetch=self.fetch, wishes=lambda *_a: self.wish, clock=lambda: self.now)

    def fetch(self, appids, country):
        self.asked.append((country, tuple(appids)))
        if country in self.broken:
            raise gg.ShopError(self.broken[country])
        return {a: self.shop[country][a] for a in appids if a in self.shop[country]}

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
        return [(r.name, r.state) for r in self.desk.shelf(place).rows]

    def test_a_look(self):
        self.assertTrue(self.look())
        self.assertEqual(self.asked, [("DE", (10, 20, 30)), ("US", (20,))])             # Steam itself says that Gamma is only missing here
        self.assertEqual((self.rows(), self.desk.view.at, self.desk.view.error), ([("Beta", "unsold"), ("Gamma", "region")], NOW, ""))
        self.assertEqual(self.logs, ["No longer for sale: games asked about: 3 · no longer for sale: 2"])
        self.assertEqual(gd.sum_text(Translator("en"), self.desk.shelf(hidden_games.TOOLS)), "No longer for sale: 2 of 3 games.")
        self.assertEqual(gg.load(cfg.DATA_DIR / gg.FILE)[ME].country, "DE")
        self.look(False)
        self.assertEqual(len(self.asked), 2)
        self.look()
        self.assertEqual(len(self.asked), 4)                # by hand every game is asked about

    def test_still_sold_elsewhere(self):
        self.shop["US"][20] = SOLD
        self.look()
        self.assertEqual(self.rows(), [("Beta", "region"), ("Gamma", "region")])
        self.s.wishlist_country, self.shop["US"], self.shop["GB"] = "US", {10: SOLD, 20: UNSOLD, 30: SOLD}, {20: UNSOLD}
        self.asked.clear()
        self.desk.options_changed()
        self.look(False)
        self.assertEqual((self.asked, self.rows(), self.desk.shelf(hidden_games.TOOLS).news), ([("US", (10, 20, 30)), ("GB", (20,))], [("Beta", "unsold")], ()))
        self.s.gone_elsewhere = False
        self.look()
        self.assertEqual(self.asked[-1][0], "US")

    def test_by_itself_and_the_second_look(self):
        self.s.gone_sure = 6
        self.desk.tick(0.0)
        self.assertIsNone(self.desk._thread)
        clock = 0.0

        def tick(hours=0.0):
            nonlocal clock
            clock += 300.0
            self.now += hours * HOUR
            self.desk.tick(clock)
            self.run_jobs()
        tick()                      # first whose list it is, then the look
        tick()
        self.assertEqual(len(self.asked), 2)
        self.shop["DE"][10] = PAGE
        tick(23)
        self.assertEqual(len(self.asked), 2)
        tick(1)
        self.assertEqual((self.desk.shelf(hidden_games.TOOLS).waiting, len(self.rows())), (1, 2))
        self.asked.clear()
        tick(5)
        self.assertEqual(self.asked, [])
        tick(1)
        self.assertEqual(self.asked, [("DE", (10,)), ("US", (10,))])                    # only the one that was missing
        self.assertEqual((self.rows()[0], self.desk.shelf(hidden_games.TOOLS).waiting), (("Alpha", "page"), 0))
        self.s.gone_on = False
        tick(50)
        self.assertEqual(len(self.asked), 2)

    def later(self, clock, hours=0.0):
        self.now += hours * HOUR
        self.desk.tick(clock)
        self.run_jobs()

    def test_no_word_at_the_second_look_is_not_asked_for_ever(self):
        self.s.gone_sure = 6
        self.look()
        self.shop["DE"][10] = PAGE
        self.look()
        del self.shop["DE"][10]                             # from now on Steam says nothing about it
        self.asked.clear()
        self.desk.tick(0.0)
        for n in range(1, 11):
            self.later(n * 300.0, 7 if n == 1 else 30 / 3600)       # ten times within five minutes
        self.assertEqual(len(self.asked), 1)
        self.later(9000.0, 1)
        self.assertEqual(len(self.asked), 2)

    def test_a_game_to_leave_out_waits_for_nothing(self):
        self.s.gone_sure = 6
        self.look()
        self.shop["DE"][10] = PAGE
        self.look()
        self.s.gone_skip = [10]
        self.desk.options_changed()
        self.desk.tick(0.0)
        with mock.patch.object(self.desk, "_begin", side_effect=AssertionError):
            self.later(300.0, 8)
            self.later(600.0, 1)

    def test_the_list_is_drawn_anew_when_an_option_changes(self):
        self.look()
        before = self.desk.view
        self.desk.options_changed()
        self.assertEqual(self.desk.view, before)
        self.s.gone_order = "name"
        self.desk.options_changed()
        self.assertNotEqual(self.desk.view, before)

    def test_messages(self):
        self.look()
        self.shop["DE"] = {10: UNSOLD, 20: SOLD, 30: REGION}
        self.now += 25 * HOUR
        self.look()
        self.assertEqual(self.notes, [])                    # off until somebody wants them
        self.shop["DE"] = {10: SOLD, 20: PAGE, 30: SOLD}
        self.s.gone_tell, self.s.hidden_games = "gone", [30]
        self.now += 25 * HOUR
        self.look()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertEqual(self.notes[1], ("phone", "No longer for sale", "The store page of Beta is gone.", "Changes in Steam's shop: 1"))
        self.notes.clear()
        self.shop["DE"] = {10: PAGE, 20: SOLD, 30: PAGE}
        self.s.gone_tell, self.s.gone_desktop, self.s.gone_skip = "both", False, [10]
        self.now += 25 * HOUR
        self.look()
        self.assertEqual([n[:3] for n in self.notes], [("phone", "No longer for sale", "Beta can be bought again."), ("out", "No longer for sale", "Beta can be bought again.")])

    def test_the_wishlist(self):
        self.wish, self.shop["DE"][70] = [WishItem(70), WishItem(10)], gg.Offer("sold", 0, "Dream")
        self.look()
        self.assertNotIn(70, self.asked[0][1])
        self.s.gone_wishes, self.s.gone_tell = True, "gone"
        self.desk.options_changed()
        self.look(False)
        self.assertEqual(self.asked[-1], ("DE", (70,)))
        self.shop["DE"][70] = gg.Offer("page", -1, "")
        self.now += 25 * HOUR
        self.wish = None                                    # Steam does not say: the last known list counts
        self.look()
        self.assertEqual(self.notes[0][2], "The store page of Dream is gone.")
        self.assertEqual([(r.name, r.wish) for r in self.desk.shelf(hidden_games.TOOLS).rows if r.appid == 70], [("Dream", True)])

    def test_turning_the_wishlist_on_looks_at_once(self):
        self.look()
        self.desk.tick(0.0)
        self.s.gone_wishes, self.wish, self.shop["DE"][70] = True, [WishItem(70)], SOLD
        self.desk.options_changed()
        self.desk.tick(1.0)
        self.run_jobs()
        self.assertEqual(self.asked[-1], ("DE", (70,)))
        self.desk.tick(100.0)
        self.assertIsNone(self.desk._thread)                # once, not every half a minute

    def test_an_option_changed_during_a_look(self):
        """v3.5.1: the look on its way knows nothing of it, so another one follows at once."""
        real = self.desk._fetch

        def change(appids, country):
            if not self.s.gone_wishes:
                self.s.gone_wishes, self.wish, self.shop["DE"][70] = True, [WishItem(70)], SOLD
                self.desk.options_changed()
            return real(appids, country)
        self.desk.tick(0.0)
        self.desk._fetch = change
        self.look()
        for clock in (300.0, 600.0, 900.0):
            self.desk.tick(clock)
            self.run_jobs()
        self.assertEqual([a for a in self.asked if 70 in a[1]], [("DE", (70,))])

    def test_troubles(self):
        t = Translator("en")
        for code in (gg.NET, gg.CHANGED):
            self.broken = {"DE": code}
            self.look()
            self.assertEqual((self.desk.view.error, self.desk.view.at), (code, 0))
            self.assertTrue(gd.status_text(t, self.desk))
        self.broken = {"US": gg.CHANGED}                    # nobody there knows the game either
        self.look()
        self.assertEqual((self.desk.view.error, len(self.rows())), ("", 2))
        self.broken = {"US": gg.LIMIT}
        self.assertTrue(self.look())
        self.assertEqual((self.desk.view.error, self.look()), (gg.LIMIT, False))
        self.assertFalse(self.desk.action("gone_look")["ok"])
        self.now += gd.REST
        self.broken = {}
        self.assertTrue(self.look())
        self.games = []
        self.look()
        self.assertEqual((self.desk.view.error, len(gg.load(cfg.DATA_DIR / gg.FILE)[ME].facts)), (gd.NO_GAMES, 3))     # an empty library wipes nothing

    def test_a_hiccup_notes_nothing(self):
        self.games = [Game(i, f"G{i}") for i in range(1, 21)]
        self.shop["DE"] = {i: SOLD for i in range(1, 21)}
        self.look()
        self.shop["DE"] = {i: PAGE for i in range(1, 21)}
        self.now += 25 * HOUR
        self.look()
        self.assertEqual((self.desk.view.error, self.rows(), self.desk.shelf(hidden_games.TOOLS).waiting), (gg.CHANGED, [], 0))

    def test_stopping_and_another_account(self):
        self.s.gone_batch = 20
        self.games = [Game(i, f"G{i}") for i in range(1, 60)]
        self.shop["DE"] = {i: SOLD for i in range(1, 60)}
        real = self.desk._fetch
        self.desk._fetch = lambda *a: (self.desk.stop(), real(*a))[1]
        self.look()
        self.assertEqual((len(self.asked), self.desk.view.at), (1, 0))
        self.desk._fetch = real
        self.s.language = "de"                              # any other setting must not lift the stop
        self.desk.options_changed()
        self.s.gone_order = "name"
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.desk.tick(999.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 1)
        self.look()
        self.assertEqual(len(self.asked), 4)

        def switch(*a):
            self.s.steam_id = OTHER
            self.desk.options_changed()
            return real(*a)
        self.desk._fetch = switch
        self.look()
        self.assertEqual((self.desk.view.at, self.rows()), (0, []))
        self.assertNotIn(OTHER, gg.load(cfg.DATA_DIR / gg.FILE))

    def test_for_the_phone(self):
        first = remote_gone.answer(self.desk, {"open": "1"})
        self.assertTrue(first["running"])
        self.jobs.pop(0)()
        self.run_jobs()
        got = remote_gone.answer(self.desk, {})
        self.assertEqual((got["running"], got["asked"], got["counts"], got["total"]), (False, 3, {"all": 2, "unsold": 1, "page": 0, "region": 1, "news": 0}, 2))
        self.assertEqual(got["items"][0], {"appid": 20, "name": "Beta", "state": "unsold", "since": 0, "seen": int(NOW), "minutes": 60, "wish": False})
        self.s.hidden_games = [20]
        self.assertEqual([r["name"] for r in remote_gone.answer(self.desk, {"show": "x", "q": "a"})["items"]], ["Gamma"])
        self.shop["DE"][10], self.shop["DE"][30] = UNSOLD, SOLD
        self.now += 25 * HOUR
        self.look()
        self.assertEqual(sorted((r["name"], r["state"], r["since"]) for r in remote_gone.answer(self.desk, {"show": "news"})["items"]), [("Alpha", "unsold", int(self.now)), ("Gamma", "back", int(self.now))])
        self.assertNotIn(ME, json.dumps(got))
        self.assertEqual([self.desk.action(a)["ok"] for a in ("gone_stop", "gone_x", "gone_look")], [True, False, True])
        self.run_jobs()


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
            for key in gd.ERRORS.values():
                self.assertNotEqual(t(key), key)


if __name__ == "__main__":
    unittest.main()
