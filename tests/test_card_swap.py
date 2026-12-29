"""Swapping spare cards with friends (v2.6.5): the rules, the people, what is read and that nothing is ever sent."""
import io
import json
import re
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
from pathlib import Path

from steam_idle import cache_manager, cache_store, card_swap as cs, config, folder_move, i18n, market as mk
from steam_idle.config import Settings

from tests.test_inventory import make_desk

i18n_swap = i18n.area("swap")

SRC = Path(cs.__file__).parent
ME, ANNA, BEN = "76561197960265729", "76561197960265730", "76561197960265731"
OPTS = cs.options_from({})


def cards(prefix, *rows, game="Game", appid=10, foil=False, tradable=None):
    """``("A", 3)`` = three copies of card A."""
    out = {}
    for name, count in rows:
        assets = tuple(f"{prefix}{name}{n}" for n in range(count if tradable is None else tradable))
        key = f"{appid}-{name}" + (" (Foil)" if foil else "")
        out[key] = cs.Card(key, name, game, appid, foil, count, assets)
    return out


def names(pairs):
    return [(p.give.name, p.get.name) for p in pairs]


class RulesTest(unittest.TestCase):
    def find(self, mine, theirs, **more):
        rules = {k: more.pop(k) for k in list(more) if k.startswith("swap_")}
        return cs.find(mine, theirs, {**OPTS, **rules}, **more)

    def test_both_get_a_card_they_do_not_have(self):
        found = self.find(cards("m", ("A", 3), ("B", 1)), cards("t", ("C", 2), ("B", 2)))
        self.assertEqual(names(found), [("A", "C")])

    def test_the_last_copy_stays_on_both_sides(self):
        self.assertEqual(self.find(cards("m", ("A", 1)), cards("t", ("C", 5))), [])
        self.assertEqual(self.find(cards("m", ("A", 5)), cards("t", ("C", 1))), [])
        self.assertEqual(self.find(cards("m", ("A", 3)), cards("t", ("C", 5)), swap_keep=3), [])

    def test_never_across_games_or_kinds(self):
        self.assertEqual(self.find(cards("m", ("A", 3)), cards("t", ("C", 3), appid=20)), [])
        self.assertEqual(self.find(cards("m", ("A", 3)), cards("t", ("C", 3), foil=True)), [])
        foil = cards("m", ("A", 2), foil=True), cards("t", ("C", 2), foil=True)
        self.assertEqual(len(self.find(*foil)), 1)
        self.assertEqual(self.find(*foil, swap_foil=False), [])

    def test_a_card_is_missing_only_once(self):
        """After one swap neither of us lacks the card any more, however many spare ones there are."""
        self.assertEqual(names(self.find(cards("m", ("A", 9)), cards("t", ("C", 9)))), [("A", "C")])

    def test_evening_out_stops_when_it_is_even(self):
        found = self.find(cards("m", ("A", 5), ("C", 1)), cards("t", ("A", 1), ("C", 5)), swap_need="even", swap_fair="even")
        self.assertEqual(len(found), 2)
        self.assertEqual(self.find(cards("m", ("A", 2), ("C", 1)), cards("t", ("C", 5)), swap_need="even", swap_fair="any"), [])

    def test_no_card_twice(self):
        found = self.find(cards("m", ("A", 4), ("B", 4)), cards("t", ("C", 4), ("D", 4), ("E", 4)), swap_need="even", swap_fair="any")
        self.assertGreater(len(found), 2)
        for side in ([p.give_asset for p in found], [p.get_asset for p in found]):
            self.assertEqual(len(side), len(set(side)))

    def test_what_cannot_be_traded_is_not_promised(self):
        self.assertEqual(self.find(cards("m", ("A", 3), tradable=0), cards("t", ("C", 3))), [])
        self.assertEqual(self.find(cards("m", ("A", 3)), cards("t", ("C", 3), tradable=0)), [])

    def test_protected_taken_skipped_and_finished(self):
        mine, theirs = cards("m", ("A", 2)), cards("t", ("C", 2))
        self.assertEqual(self.find(mine, theirs, protected={"10-A"}), [])
        self.assertEqual(self.find(mine, theirs, taken={"mA0", "mA1"}), [])
        self.assertEqual(self.find(mine, theirs, taken={"mA0"})[0].give_asset, "mA1")
        self.assertEqual(self.find(mine, theirs, swap_skip_games="10"), [])
        self.assertEqual(self.find(mine, theirs, full={(10, False)}), [])
        self.assertEqual(len(self.find(mine, theirs, full={(10, True)})), 1)

    def test_price_limit_only_with_known_prices(self):
        mine, theirs = cards("m", ("A", 2)), cards("t", ("C", 2))
        prices = {"10-A": 50, "10-C": 5}
        self.assertEqual(self.find(mine, theirs, price=prices.get, swap_max_loss=0.10), [])
        self.assertEqual(len(self.find(mine, theirs, price=prices.get, swap_max_loss=0.45)), 1)
        self.assertEqual(len(self.find(mine, theirs, price=prices.get)), 1)
        self.assertEqual(len(self.find(mine, theirs, swap_max_loss=0.10)), 1)

    def test_at_most_so_many(self):
        mine = {k: v for n in range(5) for k, v in cards("m", (f"A{n}", 2), appid=n + 1).items()}
        theirs = {k: v for n in range(5) for k, v in cards("t", (f"C{n}", 2), appid=n + 1).items()}
        self.assertEqual(len(self.find(mine, theirs, swap_max=3)), 3)
        self.assertEqual(len(self.find(mine, theirs, swap_max=0)), 5)


class PeopleTest(unittest.TestCase):
    def test_links(self):
        got = cs.parse_link(" https://steamcommunity.com/tradeoffer/new/?partner=2&token=Ab_-12x ")
        self.assertEqual((got.id, got.token), (ANNA, "Ab_-12x"))
        for text in (ANNA, f"steamcommunity.com/profiles/{ANNA}/", f"https://www.steamcommunity.com/profiles/{ANNA}"):
            self.assertEqual(cs.parse_link(text).id, ANNA)
        for text in ("", "hello", "https://steamcommunity.com/id/anna", f"https://evil.example/profiles/{ANNA}",
                     f"https://steamcommunity.com.evil.example/profiles/{ANNA}", "https://steamcommunity.com/tradeoffer/new/?partner=x",
                     "https://steamcommunity.com/tradeoffer/new/?partner=0", "http://[", "12345678901234567"):
            self.assertIsNone(cs.parse_link(text), text)

    def test_offer_address(self):
        pair = cs.Pair(*[next(iter(cards(p, ("A", 1)).values())) for p in "mt"], "11", "22")
        plain = cs.offer_url(cs.Person(ANNA), [pair])
        self.assertEqual(plain, "https://steamcommunity.com/tradeoffer/new/?partner=2")
        full = urllib.parse.parse_qs(urllib.parse.urlsplit(cs.offer_url(cs.Person(ANNA, token="tok"), [pair, pair], True)).query)
        self.assertEqual(full, {"partner": ["2"], "token": ["tok"], "my_item": ["753_6_11"] * 2, "for_item": ["753_6_22"] * 2})

    def test_friend_list_in_portions_and_errors_without_the_key(self):
        asked = []

        def opener(request, timeout=0):
            asked.append(request.full_url)
            query = urllib.parse.parse_qs(urllib.parse.urlsplit(request.full_url).query)
            if "GetFriendList" in request.full_url:
                rows = [{"steamid": str(int(ANNA) + n)} for n in range(150)] + [{"steamid": "x"}]
                return io.BytesIO(json.dumps({"friendslist": {"friends": rows}}).encode())
            return io.BytesIO(json.dumps({"response": {"players": [
                {"steamid": i, "personaname": "N" + i[-3:]} for i in query["steamids"][0].split(",")]}}).encode())
        found = cs.FriendClient("SECRET", opener).friends(ME)
        self.assertEqual((len(found), len(asked)), (150, 3))
        self.assertEqual(found[0].name, "N730")

        def fail(code):
            def refuse(request, timeout=0):
                raise urllib.error.HTTPError(request.full_url, code, "no", None, None)
            return cs.FriendClient("SECRET", refuse)
        with self.assertRaises(cs.FriendsClosed):
            fail(401).friends(ME)
        for code, kind in ((429, "limit"), (500, "unknown")):
            with self.assertRaises(mk.MarketError) as caught:
                fail(code).friends(ME)
            self.assertEqual(caught.exception.code, kind)
            self.assertNotIn("SECRET", str(caught.exception) + caught.exception.detail)

    def test_options_are_cleaned(self):
        out = cs.options_from({"swap_keep": 0, "swap_need": "x", "swap_pause": "0", "swap_max_loss": "0,5", "swap_login": "yes",
                               "swap_people": [{"id": ANNA, "name": "Anna", "token": "a b"}, {"id": "1"}, 7], "swap_hidden": [BEN, "x", BEN]})
        self.assertEqual((out["swap_keep"], out["swap_need"], out["swap_pause"], out["swap_max_loss"], out["swap_login"]),
                         (1, "missing", 3, 0.5, False))
        self.assertEqual(out["swap_people"], [{"id": ANNA, "name": "Anna", "token": ""}])
        self.assertEqual(out["swap_hidden"], [BEN])
        self.assertEqual({k: getattr(Settings(), k) for k in cs.DEFAULTS}, cs.DEFAULTS)


def items(*rows, appid=10):
    """Lines of an inventory: ``("A", 3)``."""
    return [mk.Item(f"{appid}-{n}", n, "Game", appid, mk.CARD, True, True, tuple(f"9{appid}{ord(n)}{c}" for c in range(k)), k)
            for n, k in rows]


class Reader:
    """Answers like an inventory client; ``answers`` = lines or the error of every person."""

    def __init__(self, answers):
        self.answers, self.asked = answers, []

    def __call__(self, steam_id, login):
        self.asked.append((steam_id, login))
        return self

    def inventory(self, pause=None):
        got = self.answers[self.asked[-1][0]]
        if isinstance(got, Exception):
            raise got
        return got


class FinderTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.dir = tmp.name

    def make(self, answers, friends=(cs.Person(ANNA, "Anna"), cs.Person(BEN, "Ben")), **options):
        desk, _client, s = make_desk(self.dir, **{"api_key": "k" * 32, "swap_skip_full": False, **options})
        desk.items = items(("A", 3))
        self.friend_calls = 0

        class Friends:
            def __init__(_self, _key):
                pass

            def friends(_self, steam_id):
                self.assertEqual(steam_id, ME)
                self.friend_calls += 1
                if isinstance(friends, Exception):
                    raise friends
                return list(friends)
        self.reader = Reader(answers)
        return cs.Finder(desk, friends=Friends, inventory=self.reader), desk, s

    def work(self, desk, started):
        self.assertTrue(started)
        desk.join()

    def test_search_reads_friends_once_and_remembers(self):
        finder, desk, _s = self.make({ANNA: items(("C", 2)), BEN: mk.MarketError("refused", "HTTP 403")})
        self.work(desk, finder.search())
        self.assertFalse(desk.problem, desk.status)
        rows = finder.rows()
        self.assertEqual([(r.person.name, r.state, len(r.pairs)) for r in rows], [("Anna", "ok", 1), ("Ben", "private", 0)])
        self.assertEqual(desk.waits.count(8.0), 1)
        self.work(desk, finder.search())
        self.assertEqual((len(self.reader.asked), self.friend_calls), (2, 1))
        self.assertTrue(all(not login for _id, login in self.reader.asked))
        again = cs.Finder(desk)
        self.assertEqual(names(again.pairs(again.people()[0])), [("A", "C")])
        self.work(desk, finder.search([rows[0].person]))        # asked for by hand: at once
        self.assertEqual(len(self.reader.asked), 3)

    def test_too_many_requests_ends_the_search_but_keeps_what_was_read(self):
        finder, desk, _s = self.make({ANNA: items(("C", 2)), BEN: mk.MarketError("offline")})
        self.work(desk, finder.search())
        self.assertTrue(desk.problem)
        self.assertEqual(cs.SwapBook(finder.book.path, ME).shelf(ANNA).state, "ok")
        self.assertEqual(finder.book.shelf(BEN).state, "new")

    def test_a_broken_answer_keeps_the_old_cards(self):
        finder, desk, _s = self.make({ANNA: items(("C", 2)), BEN: []})
        self.work(desk, finder.search())
        self.reader.answers[ANNA] = mk.MarketError("unknown")
        self.work(desk, finder.search([cs.Person(ANNA)]))
        shelf = finder.book.shelf(ANNA)
        self.assertEqual((shelf.state, len(shelf.cards)), ("error", 1))

    def test_without_friends_the_people_added_by_hand_are_enough(self):
        person = {"id": ANNA, "name": "", "token": "t"}
        finder, desk, _s = self.make({ANNA: items(("C", 2))}, cs.FriendsClosed(), swap_people=[person])
        self.work(desk, finder.search())
        self.assertFalse(desk.problem, desk.status)
        self.assertEqual(len(finder.rows()[0].pairs), 1)
        finder, desk, _s = self.make({}, cs.FriendsClosed())
        self.work(desk, finder.search())
        self.assertEqual(desk.status, desk.t("sw_friends_closed"))
        finder, desk, _s = self.make({}, api_key="")
        self.work(desk, finder.search())
        self.assertEqual(desk.status, desk.t("sw_nobody"))
        self.work(desk, finder.load_friends())
        self.assertEqual(desk.status, desk.t("sw_no_key"))

    def test_hidden_people_and_oneself_are_never_asked(self):
        finder, desk, s = self.make({ANNA: []}, (cs.Person(ANNA), cs.Person(BEN), cs.Person(ME)), swap_hidden=[BEN])
        self.work(desk, finder.search())
        self.assertEqual([i for i, _l in self.reader.asked], [ANNA])
        s.swap_only = True
        self.assertEqual(finder.rows(), [])

    def test_most_people_in_one_go_oldest_first(self):
        finder, desk, _s = self.make({ANNA: [], BEN: []}, swap_most=1)
        for _ in range(2):
            self.work(desk, finder.search())
        self.assertEqual({i for i, _l in self.reader.asked}, {ANNA, BEN})

    def test_cards_of_an_open_offer_are_not_offered_to_the_next_one(self):
        finder, desk, s = self.make({ANNA: items(("C", 2)), BEN: items(("C", 2))}, swap_keep=1)
        desk.items = items(("A", 2))
        self.work(desk, finder.search())
        anna, ben = finder.people()
        opened = []
        finder.open(anna, finder.pairs(anna), opened.append)
        self.assertEqual(len(opened), 1)
        self.assertIn("partner=2&my_item=753_6_", opened[0])
        self.assertEqual(finder.pairs(ben)[0].give_asset, desk.items[0].assets[1])
        finder.open(ben, finder.pairs(ben), opened.append)
        self.assertEqual(len(finder.pairs(anna)), 1)
        self.assertTrue(finder.rows()[0].opened)
        finder.book.forget_opened(anna)
        self.assertFalse(finder.book.was_opened(anna, 3))
        self.assertFalse(finder.book.was_opened(ben, 3, time.time() + 4 * 86400))
        s.swap_fill = False
        finder.open(anna, finder.pairs(anna), opened.append)
        self.assertNotIn("my_item", opened[-1])

    def test_new_rules_and_prices_count_at_once(self):
        finder, desk, s = self.make({ANNA: items(("C", 2)), BEN: []})
        self.work(desk, finder.search())
        anna = finder.people()[0]
        pair = finder.pairs(anna)[0]
        self.assertIsNone(finder.difference(pair))
        for name, cents in (("10-A", 40), ("10-C", 10)):
            desk.book.put(name, desk.currency, mk.Price(cents, cents, 1, time.time()))
        self.assertEqual(finder.difference(pair), -30)
        s.swap_max_loss = 0.2
        self.assertEqual(finder.pairs(anna), [])
        s.swap_max_loss = 0.0
        s.inventory_protect = ["10-A"]
        self.assertEqual(finder.pairs(anna), [])

    def test_finished_badges_are_left_out(self):
        finder, desk, _s = self.make({ANNA: items(("C", 2)), BEN: []}, swap_skip_full=True)
        self.work(desk, finder.search())
        self.assertTrue(desk.badges)        # read for this
        anna = finder.people()[0]
        self.assertEqual(len(finder.pairs(anna)), 1)
        desk.badges = [mk.Badge(10, "Game", False, 5, 0, 5, False, 0)]
        self.assertEqual(finder.pairs(anna), [])

    def test_another_account_sees_nothing_of_it(self):
        finder, desk, _s = self.make({ANNA: [], BEN: []})
        self.work(desk, finder.search())
        self.assertEqual(cs.SwapBook(finder.book.path, BEN).friends, {})

    def test_message_is_written_from_the_other_side(self):
        finder, desk, _s = self.make({ANNA: items(("C", 2)), BEN: []})
        self.work(desk, finder.search())
        anna = finder.people()[0]
        text = finder.message(anna, finder.pairs(anna))
        self.assertLess(text.index("You would get"), text.index("1 × A (Game)"))
        self.assertLess(text.index("1 × A (Game)"), text.index("1 × C (Game)"))


class PromiseTest(unittest.TestCase):
    """The app never sends, accepts or confirms a trade offer."""

    def test_no_such_call_anywhere(self):
        for name in ("card_swap.py", "qt_ui/swap_view.py", "qt_ui/part_swap.py"):
            code = (SRC / name).read_text(encoding="utf-8")
            for word in (r"tradeoffer/(?!new)", r"/new/send", r"/accept", r"mobileconf", r"IEconService", r"\bPOST\b",
                         r"\bdata=", r"_post\(", r"\.sell\(", r"identity_secret", r"password"):
                self.assertIsNone(re.search(word, code), f"{name}: {word}")

    def test_public_inventories_go_without_the_login(self):
        seen = []

        def opener(request, timeout=0):
            seen.append(request)
            raise urllib.error.HTTPError(request.full_url, 403, "no", None, None)
        client = cs.PublicInventory(ANNA, opener)
        with self.assertRaises(mk.MarketError):
            client.inventory()
        self.assertEqual(seen[0].get_method(), "GET")
        self.assertNotIn("Cookie", seen[0].headers)


class PlacesTest(unittest.TestCase):
    def test_the_document_is_known_everywhere(self):
        self.assertIn("card_swaps", cache_manager.CACHES)
        self.assertIn(cs.DOC_FILE, config.CACHE_FILES)
        self.assertTrue(folder_move._CACHE_FILE.fullmatch(cs.DOC_FILE))

    def test_every_language_names_the_same_values(self):
        english = i18n_swap.TEXTS["en"]
        self.assertEqual(len(i18n_swap.TEXTS), len(i18n.LANGUAGE_NAMES))
        for lang, texts in i18n_swap.TEXTS.items():
            for key, text in texts.items():
                self.assertEqual(set(re.findall(r"{\w+}", text)), set(re.findall(r"{\w+}", english[key])), (lang, key))


if __name__ == "__main__":
    unittest.main()
