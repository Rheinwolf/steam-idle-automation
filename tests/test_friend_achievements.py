"""Achievements compared with friends (v3.2.6): the rules, what is asked and what is kept. Never asks Steam."""
from __future__ import annotations

import re
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

from steam_idle import cache_store, friend_achievements as fa, friend_hours as fh, market as mk
from steam_idle.card_swap import FriendsClosed
from steam_idle.i18n import LANGUAGE_NAMES, area

from tests.test_friend_hours import ANNA, BEN, CARL, DORA, ME, Fake, played

TEXTS = area("friend_achievements").TEXTS


def opts(**kw):
    return fa.options_from(kw)


def sheet(state: str = fa.OK, **counts: int) -> fa.Sheet:
    """``a10=3`` = three achievements in game 10."""
    return fa.Sheet(1.0, state, {int(k[1:]): (n, 60) for k, n in counts.items()})


class OptionTests(unittest.TestCase):
    def test_everything_is_cleaned(self):
        o = opts(fa_by="money", fa_view=7, fa_show="x", fa_pause=999, fa_hours="0", fa_min_total="x", fa_single=-3, fa_open="yes",
                 fa_secret="yes")
        self.assertEqual((o["fa_by"], o["fa_view"], o["fa_show"], o["fa_pause"], o["fa_hours"], o["fa_min_total"], o["fa_single"]),
                         ("unlocked", "friends", "all", 60, 1, 0, 0))
        self.assertEqual((o["fa_open"], o["fa_secret"]), (True, False))
        self.assertEqual(set(o), set(fa.DEFAULTS))
        self.assertEqual(fa.options_from(o), o)

    def test_the_settings_know_every_option(self):
        from steam_idle.config import Settings
        self.assertEqual(fa.options_from(Settings()), fa.options_from({}))
        for key, value in fa.DEFAULTS.items():
            self.assertEqual(getattr(Settings(), key), value, key)

    def test_all_languages_have_all_texts(self):
        marks = {k: set(re.findall(r"\{(\w+)\}", v)) for k, v in TEXTS["en"].items()}
        self.assertEqual(len(TEXTS), len(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual({k: set(re.findall(r"\{(\w+)\}", v)) for k, v in texts.items()}, marks, lang)


class CompareTests(unittest.TestCase):
    friends = [fh.Friend(ANNA, "Anna"), fh.Friend(BEN, "Ben"), fh.Friend(CARL, "Carl"), fh.Friend(DORA, "Dora")]
    names = {10: "Ten", 20: "Twenty"}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.book = fa.Book(Path(tmp.name) / fa.DOC_FILE, ME)
        self.book.totals = {10: 10, 20: 40, 30: 5, 40: 0}
        self.book.sheets = {ME: sheet(a10=10, a20=10), ANNA: sheet(a10=5, a20=30, a30=5), BEN: sheet(a10=10), CARL: sheet(fa.PRIVATE)}
        self.shelves = {i: fh.Shelf(1.0, fh.OK, played(**h)) for i, h in (
            (ME, dict(a10=1, a20=1, a40=1)), (ANNA, dict(a10=1, a20=1, a30=1)), (BEN, dict(a10=1, a40=1)))}

    def rank(self, skip=(), private=True, **kw):
        return fa.ranking(fh.Friend(ME, "Me"), self.friends, self.book, self.shelves, skip, opts(**kw), private)

    def test_places_by_unlocked(self):
        rows = self.rank()
        self.assertEqual([(r.name, r.place, r.unlocked, r.perfect, r.started, r.shared, r.ahead) for r in rows[:3]],
                         [("Anna", 1, 40, 1, 3, 2, 20), ("Me", 2, 20, 1, 2, 0, 0), ("Ben", 3, 10, 1, 1, 1, -10)])
        self.assertEqual([(r.name, r.state) for r in rows[3:]], [("Dora", fa.NEW), ("Carl", fa.PRIVATE)])
        self.assertEqual([r.name for r in self.rank(private=False)], ["Anna", "Me", "Ben"])

    def test_places_by_average_and_perfect(self):
        self.assertEqual([(r.name, r.average, r.ahead) for r in self.rank(fa_by="average")[:3]],
                         [("Ben", 100.0, 37.5), ("Anna", 75.0, 12.5), ("Me", 62.5, 0)])
        self.assertEqual([(r.name, r.place) for r in self.rank(fa_by="perfect")[:3]], [("Me", 1), ("Anna", 1), ("Ben", 1)])

    def test_left_out_games_do_not_count(self):
        self.assertEqual([(r.name, r.unlocked) for r in self.rank(skip=(20,))[:3]], [("Me", 10), ("Anna", 10), ("Ben", 10)])

    def test_never_more_than_a_game_has(self):
        self.book.totals[10] = 8
        self.assertEqual(next(r.unlocked for r in self.rank() if r.name == "Ben"), 8)

    def test_two_people_game_by_game(self):
        def two(**kw):
            return fa.together(self.shelves[ME].games, self.shelves[ANNA].games, self.book.sheet(ME), self.book.sheet(ANNA),
                               self.book.totals, self.names, kw.pop("skip", ()), opts(**kw))
        rows = two()
        self.assertEqual([(g.name, g.mine, g.theirs, g.ahead) for g in rows], [("Twenty", 10, 30, 20), ("Ten", 10, 5, -5)])
        self.assertEqual([[g.appid for g in fa.pick(rows, s)] for s in fa.SHOWS], [[20, 10], [20], [10]])
        self.assertEqual([g.appid for g in two(fa_min_total=20)], [20])
        self.assertEqual(two(skip=(10, 20)), [])

    def test_only_games_both_have_started(self):
        self.book.sheets[ANNA] = sheet(a20=30)
        rows = fa.together({10, 20}, {10, 20}, self.book.sheet(ME), self.book.sheet(ANNA), self.book.totals, {}, (), opts(fa_started=True))
        self.assertEqual([(g.appid, g.name) for g in rows], [(20, "App 20")])

    def test_my_games_among_everybody(self):
        rows = fa.by_game(self.shelves[ME].games, self.friends, self.book, self.shelves, self.names, (), opts())
        self.assertEqual([(g.appid, g.mine, g.place, g.owners, g.best, g.best_count, g.best_id) for g in rows],
                         [(20, 10, 2, 2, "Anna", 30, ANNA), (10, 10, 1, 3, "Ben", 10, BEN)])

    def test_one_game_in_full(self):
        what = [fa.Achievement(n, n.upper(), percent=p) for n, p in (("a", 5), ("b", 80), ("c", 50), ("d", 9), ("e", 1))]
        rows = fa.lines(what, {"c": 7, "d": 0}, {"a": 1, "b": 0, "c": 9})
        self.assertEqual([(r.what.name, r.group) for r in rows],
                         [("b", fa.THEIRS), ("a", fa.THEIRS), ("e", fa.NOBODY), ("c", fa.BOTH), ("d", fa.MINE)])


class ClientTests(unittest.TestCase):
    def client(self, answer):
        self.asked = []

        def get(method, service="", **query):
            self.asked.append((method, service, query))
            if isinstance(answer, Exception):
                raise answer
            return answer
        c = fa.Client("key")
        c._get = get
        return c

    def test_counts_for_many_games(self):
        c = self.client({"response": {"games": [{"appid": 10, "total_achievements": 3, "achievements": [{}, {}]},
                                                {"appid": 20, "total_achievements": 4}, {"appid": 30}]}})
        found = c.counts(ANNA, [10, 20, 30])
        self.assertEqual((found[10], found[20], found.get(30, (0, 0))), ((2, 3), (0, 4), (0, 0)))
        _method, _service, query = self.asked[0]
        self.assertEqual((query["steamid"], query["appids[0]"], query["appids[2]"]), (ANNA, "10", "30"))
        self.assertGreaterEqual(int(query["max_achievements"]), 1000)

    def test_list_of_a_game(self):
        c = self.client({"response": {"achievements": [
            {"internal_name": "A", "localized_name": "First", "localized_desc": "Do it", "hidden": True, "player_percent_unlocked": "12.5"},
            {"internal_name": "B"}, {"no": 1}, None]}})
        self.assertEqual(c.achievements(10, "german"), [fa.Achievement("A", "First", "Do it", True, 12.5), fa.Achievement("B", "B")])
        self.assertEqual(self.asked[0][2], {"appid": "10", "language": "german"})
        for nothing in ({"response": {}}, {}, None, []):
            self.assertEqual(fa.parse_list(nothing), [])

    def test_who_has_what(self):
        c = self.client({"playerstats": {"success": True, "achievements": [{"apiname": "A", "achieved": 1, "unlocktime": 5},
                                                                          {"apiname": "B", "achieved": 0, "unlocktime": 0},
                                                                          {"apiname": "C", "achieved": 1, "unlocktime": 0}]}})
        self.assertEqual(c.unlocked(ANNA, 10), {"A": 5, "C": 0})
        self.assertIsNone(self.client(FriendsClosed()).unlocked(ANNA, 10))
        with self.assertRaises(mk.MarketError):
            self.client(mk.MarketError("limit")).unlocked(ANNA, 10)


class FakeStats:
    """Steam's achievements for the desk."""

    def __init__(self) -> None:
        self.asked: list = []
        self.totals = {10: 10, 20: 40, 30: 5}
        self.have = {ME: {10: 3}, ANNA: {10: 7, 20: 1}, BEN: {}, CARL: {}, DORA: {}}
        self.single: dict = {}
        self.fail: dict = {}

    def __call__(self, _key: str) -> "FakeStats":
        return self

    def counts(self, steam_id, appids):
        self.asked.append((steam_id, list(appids)))
        if steam_id in self.fail:
            raise self.fail[steam_id]
        return {a: (self.have[steam_id].get(a, 0), self.totals[a]) for a in appids if a in self.totals}

    def unlocked(self, steam_id, appid):
        self.asked.append((steam_id, appid))
        if steam_id in self.fail:
            raise self.fail[steam_id]
        return self.single.get((steam_id, appid), {})

    def achievements(self, appid, language):
        self.asked.append((appid, language))
        return [fa.Achievement("A", "First"), fa.Achievement("B", "Second")] if appid in self.totals else []


class DeskTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.now, self.people, self.steam = 1_000_000.0, Fake(), FakeStats()
        self.people.shelves[ME] = played(a10=10, a20=0, a99=1)
        self.people.shelves[ANNA] = played(a10=20, a20=1, a30=0)
        self.s = SimpleNamespace(api_key="key", **{**fh.DEFAULTS, **fa.DEFAULTS, "fc_pause": 0, "fa_pause": 0})
        self.desk = self.new()

    def new(self) -> fa.Desk:
        hours = fh.Desk(self.dir / fh.DOC_FILE, ME, lambda: self.s, client=self.people, clock=lambda: self.now)
        return fa.Desk(self.dir / fa.DOC_FILE, hours, lambda: self.s, client=self.steam, local=lambda _i, a: {"B": 9} if a == 10 else None)

    def read(self, *args, **kw) -> list:
        self.steam.asked.clear()
        self.people.asked.clear()
        self.assertTrue(self.desk.start(*args, **kw))
        self.desk.join()
        self.assertFalse(self.desk.running)
        return self.steam.asked[:]

    def test_reads_hours_first_and_then_only_played_games(self):
        self.assertEqual(self.read(), [(ME, [10, 99, 20]), (ANNA, [10, 20])])
        self.assertEqual(self.people.asked, ["list", ME, ANNA, BEN])
        book = self.desk.book
        self.assertEqual([book.sheet(i).state for i in (ME, ANNA, BEN, CARL)], [fa.OK, fa.OK, fa.PRIVATE, fa.PRIVATE])
        self.assertEqual((book.sheet(ANNA).count(10), book.totals[99], self.desk.error), (7, 0, ""))
        self.assertTrue(self.desk.fresh)
        self.assertEqual(self.read(), [])

    def test_later_only_games_with_new_playtime(self):
        self.read()
        self.now += 73 * 3600
        self.people.shelves[ANNA] = played(a10=20, a20=2, a30=0)
        self.steam.have[ANNA] = {10: 9, 20: 5}
        self.assertEqual(self.read(), [(ME, [10, 99, 20]), (ANNA, [20])])
        self.assertEqual((self.desk.book.sheet(ANNA).count(20), self.desk.book.sheet(ANNA).count(10)), (5, 7))
        self.assertEqual(self.read(True)[1], (ANNA, [10, 20]))
        self.assertEqual(self.desk.book.sheet(ANNA).count(10), 9)

    def test_games_without_playtime_on_wish(self):
        self.s.fa_unplayed = True
        self.assertEqual(self.read()[1], (ANNA, [10, 20, 30]))

    def test_a_hundred_games_in_one_question(self):
        self.people.shelves[ANNA] = {n: fh.Played(60) for n in range(1000, 1250)}
        self.assertEqual([len(q[1]) for q in self.read()[1:4]], [100, 100, 50])

    def test_nothing_counted_is_checked_with_one_game(self):
        self.steam.have[ANNA] = {}
        self.assertEqual(self.read()[2:], [(ANNA, 10)])
        self.assertEqual((self.desk.book.sheet(ANNA).state, self.desk.book.sheet(ANNA).count(10)), (fa.OK, 0))

    def test_counting_refused_falls_back_to_single_games(self):
        self.steam.have[ANNA] = {}
        self.steam.single = {(ANNA, 10): {"A": 1, "B": 2}, (ANNA, 20): {"A": 1}}
        self.assertEqual(self.read()[2:], [(ANNA, 10), (ANNA, 20)])
        self.assertEqual([self.desk.book.sheet(ANNA).count(a) for a in (10, 20)], [2, 1])
        self.s.fa_single = 1
        self.assertEqual(self.read(True)[2:], [(ANNA, 10)])
        self.s.fa_single = 0
        self.assertEqual(self.read(True)[2:], [])

    def test_hidden_game_details(self):
        self.steam.have[ANNA] = {}
        self.steam.unlocked = lambda _i, _a: None
        self.read()
        self.assertEqual(self.desk.book.sheet(ANNA).state, fa.PRIVATE)

    def test_kept_on_disk_and_only_for_this_account(self):
        self.read()
        again = self.new()
        self.assertEqual((again.book.sheets, again.book.totals), (self.desk.book.sheets, self.desk.book.totals))
        self.assertTrue(again.fresh)
        self.assertEqual(fa.Book(self.dir / fa.DOC_FILE, DORA).sheets, {})
        cache_store.save(self.dir / fa.DOC_FILE, {"steam_id": ME, "totals": [1], "people": {ANNA: 3, "x": {}}})
        self.assertEqual(self.new().book.sheets, {})

    def test_one_person_by_hand(self):
        self.read()
        self.assertEqual(self.read(only=(ANNA,)), [(ANNA, [10, 20])])
        self.assertEqual(self.people.asked, [ANNA])

    def test_errors(self):
        self.s.api_key = " "
        self.assertEqual((self.read(), self.desk.error), ([], "key"))
        self.s.api_key = "key"
        self.people.fail = {"list": FriendsClosed()}
        self.assertEqual((self.read(), self.desk.error), ([], "closed"))
        self.people.fail = {}
        for who, exc, want in ((ME, mk.MarketError("limit"), "limit"), (ANNA, mk.MarketError("offline"), "offline"),
                               (ANNA, ValueError("x"), "unknown")):
            with self.subTest(want):
                self.steam.fail = {who: exc}
                self.read(True)
                self.assertEqual(self.desk.error, want)
        self.steam.fail = {ANNA: mk.MarketError("answer")}
        self.read(True)
        self.assertEqual((self.desk.error, self.desk.book.sheet(ANNA).state, self.desk.fresh), ("", fa.ERROR, False))

    def test_somebody_who_is_no_friend_any_more_goes(self):
        self.read()
        self.people.people = self.people.people[1:]
        self.read(True)
        self.assertNotIn(ANNA, self.desk.book.sheets)

    def test_stop(self):
        self.s.fa_pause = 60
        self.desk.start()
        for _ in range(300):
            if self.desk.done:
                break
            time.sleep(0.01)
        self.desk.stop()
        self.desk.join(5)
        self.assertEqual((self.desk.running, self.desk.done), (False, 1))
        self.assertEqual((self.new().book.sheet(ME).state, self.new().book.sheet(ANNA).state), (fa.OK, fa.NEW))

    def test_one_game_is_asked_once(self):
        self.steam.single = {(ME, 10): {"A": 5}, (ANNA, 10): {"A": 1, "B": 2}}
        g = self.desk.look(10, ANNA, "german")
        self.assertEqual((len(g.what), g.mine, g.theirs, g.error), (2, {"A": 5}, {"A": 1, "B": 2}, ""))
        self.assertEqual(self.steam.asked, [(10, "german"), (ME, 10), (ANNA, 10)])
        self.desk.look(10, ANNA, "german")
        self.assertEqual(len(self.steam.asked), 3)
        self.desk.look(10, ANNA, "german", again=True)
        self.assertEqual(len(self.steam.asked), 6)

    def test_one_game_closed_empty_or_failed(self):
        self.steam.unlocked = lambda _i, _a: None
        g = self.desk.look(10, ANNA, "english")
        self.assertEqual((g.mine, g.theirs), ({"B": 9}, None), "my own come from the files on this computer")
        self.assertEqual(self.desk.look(99, ANNA, "english"), fa.Game(99))
        self.steam.achievements = lambda *_a: (_ for _ in ()).throw(mk.MarketError("limit"))
        self.assertEqual(self.desk.look(20, ANNA, "english").error, "limit")
        self.s.api_key = ""
        self.assertEqual(self.desk.look(20, ANNA, "english").error, "key")


if __name__ == "__main__":
    unittest.main()
