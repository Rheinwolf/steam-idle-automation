"""Playtime compared with friends (v3.1.2): the rules, what is asked and what is kept. Never asks Steam."""
from __future__ import annotations

import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

from steam_idle import cache_store, friend_hours as fh, market as mk
from steam_idle.card_swap import FriendsClosed
from steam_idle.i18n import LANGUAGE_NAMES, area

TEXTS = area("friend_hours").TEXTS

ME, ANNA, BEN, CARL, DORA = (str(76561198000000000 + n) for n in range(5))


def played(**hours: float) -> dict[int, fh.Played]:
    """``a10=2`` = game 10 with two hours."""
    return {int(k[1:]): fh.Played(int(h * 60)) for k, h in hours.items()}


def opts(**kw):
    return fh.options_from(kw)


def shelf(**hours: float) -> fh.Shelf:
    return fh.Shelf(1.0, fh.OK, played(**hours))


class OptionTests(unittest.TestCase):
    def test_everything_is_cleaned(self):
        o = opts(fc_by="money", fc_view=7, fc_pause=999, fc_hours="0", fc_min_hours="x", fc_skip_games="30, 10; 10 abc",
                 fc_hidden=[ANNA, "me", ANNA], fc_open="yes", fc_played="yes")
        self.assertEqual((o["fc_by"], o["fc_view"], o["fc_pause"], o["fc_hours"], o["fc_min_hours"]), ("total", "friends", 60, 1, 0))
        self.assertEqual((o["fc_skip_games"], o["fc_hidden"], o["fc_open"], o["fc_played"]), ("10, 30", [ANNA], True, False))
        self.assertEqual(set(o), set(fh.DEFAULTS))
        self.assertEqual(fh.options_from(o), o)

    def test_the_settings_know_every_option(self):
        from steam_idle.config import Settings
        self.assertEqual(fh.options_from(Settings()), fh.options_from({}))
        for key, value in fh.DEFAULTS.items():
            self.assertEqual(getattr(Settings(), key), value, key)

    def test_all_languages_have_all_texts(self):
        import re
        marks = {k: sorted(re.findall(r"\{(\w+)\}", v)) for k, v in TEXTS["en"].items()}
        self.assertEqual(len(TEXTS), len(LANGUAGE_NAMES))
        for lang, texts in TEXTS.items():
            self.assertEqual({k: sorted(re.findall(r"\{(\w+)\}", v)) for k, v in texts.items()}, marks, lang)


class CompareTests(unittest.TestCase):
    friends = [fh.Friend(ANNA, "Anna"), fh.Friend(BEN, "Ben"), fh.Friend(CARL, "Carl"), fh.Friend(DORA, "Dora")]
    shelves = {ANNA: shelf(a10=100, a20=50), BEN: shelf(a10=5, a99=1), CARL: fh.Shelf(1.0, fh.PRIVATE)}

    def rank(self, **kw):
        return fh.ranking(fh.Friend(ME, "Me"), shelf(a10=30, a20=20, a30=0), self.friends, self.shelves, opts(**kw))

    def test_places_and_difference(self):
        rows = self.rank()
        self.assertEqual([(r.name, r.place, r.minutes // 60, r.ahead // 60, r.shared) for r in rows[:3]],
                         [("Anna", 1, 150, 100, 2), ("Me", 2, 50, 0, 0), ("Ben", 3, 6, -44, 1)])
        self.assertEqual([(r.name, r.state, r.place) for r in rows[3:]], [("Dora", fh.NEW, 0), ("Carl", fh.PRIVATE, 0)])
        above, me, below = fh.around(rows)
        self.assertEqual((above.name, me.place, below.name), ("Anna", 2, "Ben"))

    def test_private_people_can_be_left_out_and_games_skipped(self):
        rows = self.rank(fc_private=False, fc_skip_games="10")
        self.assertEqual([(r.name, r.minutes // 60) for r in rows], [("Anna", 50), ("Me", 20), ("Ben", 1)])

    def test_same_hours_share_a_place(self):
        rows = fh.ranking(fh.Friend(ME, "Me"), shelf(a1=5), self.friends[:3],
                          {ANNA: shelf(a1=5), BEN: shelf(a1=5), CARL: shelf(a1=1)}, opts())
        self.assertEqual([(r.name, r.place) for r in rows], [("Me", 1), ("Anna", 1), ("Ben", 1), ("Carl", 4)])
        above, _me, below = fh.around(rows)
        self.assertIsNone(above)
        self.assertEqual(below.ahead, 0)

    def test_the_last_two_weeks_have_their_own_places(self):
        mine = fh.Shelf(1.0, fh.OK, {1: fh.Played(600, 60)})
        rows = fh.ranking(fh.Friend(ME, "Me"), mine, self.friends[:1], {ANNA: fh.Shelf(1.0, fh.OK, {1: fh.Played(60, 120)})},
                          opts(fc_by="recent"))
        self.assertEqual([(r.name, r.ahead) for r in rows], [("Anna", 60), ("Me", 0)])

    def test_without_my_own_hours_nobody_is_ahead(self):
        rows = fh.ranking(fh.Friend(ME, "Me"), fh.Shelf(), self.friends[:1], self.shelves, opts())
        self.assertEqual([(r.name, r.ahead) for r in rows], [("Anna", 0)])
        self.assertEqual(fh.around(rows), (None, None, None))

    def test_two_people_game_by_game(self):
        mine, names = played(a10=30, a20=20, a30=0, a40=9), {10: "Ten", 20: "Twenty"}
        theirs = played(a10=100, a20=5, a30=3, a99=1)
        rows = fh.together(mine, theirs, names, opts())
        self.assertEqual([(g.name, g.ahead // 60) for g in rows], [("Ten", -70), ("Twenty", 15), ("App 30", -3)])
        self.assertEqual([g.appid for g in fh.together(mine, theirs, names, opts(fc_played=True))], [10, 20])
        self.assertEqual([g.appid for g in fh.together(mine, theirs, names, opts(fc_min_hours=20, fc_skip_games="10"))], [20])

    def test_my_games_among_everybody(self):
        rows = fh.by_game(played(a10=30, a20=60, a30=0, a40=9), self.friends, {**self.shelves, DORA: shelf(a10=40, a30=0)}, {10: "Ten"}, opts())
        self.assertEqual([(g.appid, g.place, g.owners, g.best) for g in rows], [(10, 3, 4, "Anna"), (20, 1, 2, "Anna"), (30, 1, 2, "")])

    def test_running_games_come_on_top(self):
        live = [SimpleNamespace(appid=10, playtime_minutes=75), SimpleNamespace(appid=20, playtime_minutes=5),
                SimpleNamespace(appid=77, playtime_minutes=500)]
        out = fh.with_live({10: fh.Played(60, 10), 20: fh.Played(9, 1)}, live)
        self.assertEqual(out, {10: fh.Played(75, 25), 20: fh.Played(9, 1)})

    def test_hidden_hours_are_not_zero_hours(self):
        self.assertEqual(fh.shelf_of(None, 1).state, fh.PRIVATE)
        self.assertEqual(fh.shelf_of({1: fh.Played(), 2: fh.Played()}, 1).state, fh.NO_HOURS)
        self.assertEqual(fh.shelf_of({}, 1).state, fh.OK)
        self.assertEqual(fh.shelf_of({1: fh.Played(3), 2: fh.Played()}, 1).state, fh.OK)


class ClientTests(unittest.TestCase):
    def client(self, *answers):
        self.asked = []
        left = list(answers)

        def get(method, service="", **query):
            self.asked.append((method, query))
            return left.pop(0)
        c = fh.Client("key")
        c._get = get
        return c

    def test_friends_with_names(self):
        c = self.client({"friendslist": {"friends": [{"steamid": ANNA}, {"steamid": BEN}, {"steamid": "x"}]}},
                        {"response": {"players": [{"steamid": ANNA, "personaname": "Anna", "communityvisibilitystate": 3}]}})
        self.assertEqual(c.everyone(ME), [fh.Friend(ANNA, "Anna", True), fh.Friend(BEN, "", False)])

    def test_hours(self):
        c = self.client({"response": {"game_count": 2, "games": [
            {"appid": 10, "playtime_forever": 90, "playtime_2weeks": 5, "name": "Ten"}, {"appid": 20}, {"no": 1}]}},
            {"response": {}}, {"response": {"game_count": 0}})
        hours, names = c.games(ME, True, True)
        self.assertEqual(hours, {10: fh.Played(90, 5), 20: fh.Played()})
        self.assertEqual(names, {10: "Ten", 20: "App 20"})
        self.assertEqual((self.asked[0][1]["include_played_free_games"], self.asked[0][1]["include_appinfo"]), ("1", "1"))
        self.assertIsNone(c.games(ANNA, False))
        self.assertEqual(c.games(ANNA, False), ({}, {}))
        self.assertEqual(self.asked[1][1]["include_played_free_games"], "0")


class Fake:
    """Steam for the desk."""

    def __init__(self) -> None:
        self.asked: list[str] = []
        self.people = [fh.Friend(ANNA, "Anna"), fh.Friend(BEN, "Ben"), fh.Friend(CARL, "Carl", False)]
        self.shelves = {ME: played(a10=10), ANNA: played(a10=20), BEN: None}
        self.fail: dict[str, Exception] = {}

    def __call__(self, key: str) -> "Fake":
        self.key = key
        return self

    def everyone(self, _me):
        self.asked.append("list")
        if "list" in self.fail:
            raise self.fail["list"]
        return self.people

    def games(self, steam_id, _free, names=False):
        self.asked.append(steam_id)
        if steam_id in self.fail:
            raise self.fail[steam_id]
        games = self.shelves[steam_id]
        return None if games is None else (games, {10: "Ten"} if names else {})


class DeskTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / fh.DOC_FILE
        self.now, self.steam = 1_000_000.0, Fake()
        self.settings = {"fc_pause": 0}
        self.s = SimpleNamespace(api_key="key", **{**fh.DEFAULTS, **self.settings})
        self.desk = self.new()

    def new(self, me: str = ME) -> fh.Desk:
        return fh.Desk(self.path, me, lambda: self.s, client=self.steam, clock=lambda: self.now)

    def read(self, *args, **kw) -> list[str]:
        self.steam.asked.clear()
        self.assertTrue(self.desk.start(*args, **kw))
        self.desk.join()
        self.assertFalse(self.desk.running)
        return self.steam.asked[:]

    def state(self, who: str) -> str:
        return self.desk.book.shelf(who).state

    def test_reads_everybody_but_never_asks_for_a_closed_profile(self):
        self.assertEqual(self.read(), ["list", ME, ANNA, BEN])
        self.assertEqual([self.state(i) for i in (ME, ANNA, BEN, CARL)], [fh.OK, fh.OK, fh.PRIVATE, fh.PRIVATE])
        self.assertEqual((self.desk.done, self.desk.total, self.desk.error), (4, 4, ""))
        self.assertTrue(self.desk.fresh)
        self.assertEqual(self.read(), [])

    def test_kept_on_disk_and_only_for_this_account(self):
        self.read()
        again = self.new()
        self.assertEqual(again.book.shelf(ANNA), self.desk.book.shelf(ANNA))
        self.assertEqual((again.book.names, again.fresh), ({10: "Ten"}, True))
        self.assertEqual(self.new(DORA).book.friends, {})

    def test_too_old_is_read_again(self):
        self.read()
        self.now += 25 * 3600
        self.assertFalse(self.desk.fresh)
        self.assertEqual(self.read(), ["list", ME, ANNA, BEN])

    def test_one_person_by_hand(self):
        self.read()
        self.steam.shelves[CARL] = played(a10=1)
        self.assertEqual(self.read(only=(CARL,)), [CARL])
        self.assertEqual(self.state(CARL), fh.OK)

    def test_hidden_people_are_not_asked(self):
        self.s.fc_hidden = [ANNA]
        self.assertEqual(self.read(), ["list", ME, BEN])
        self.assertEqual([f.name for f in self.desk.friends()], ["Ben", "Carl"])

    def test_most_people_in_one_go(self):
        self.s.fc_most = 1
        self.assertEqual(len(self.read()), 3)
        self.s.fc_most = 0
        self.assertEqual(len(self.read()), 1)

    def test_free_games_switched_reads_all_again(self):
        self.read()
        self.s.fc_free = False
        self.assertFalse(self.desk.fresh)
        self.assertEqual(self.read(), [ME, ANNA, BEN])

    def test_without_a_key(self):
        self.s.api_key = " "
        self.assertEqual((self.read(), self.desk.error), ([], "key"))

    def test_errors(self):
        for where, exc, want in (("list", FriendsClosed(), "closed"), (ME, mk.MarketError("limit"), "limit"),
                                 (ANNA, mk.MarketError("offline"), "offline"), (ANNA, ValueError("x"), "unknown")):
            with self.subTest(want):
                self.steam.fail = {where: exc}
                self.read(True)
                self.assertEqual(self.desk.error, want)
        self.steam.fail = {ANNA: mk.MarketError("answer")}
        self.read(True)
        self.assertEqual((self.desk.error, self.state(ANNA), self.state(BEN)), ("", fh.ERROR, fh.PRIVATE))
        self.assertFalse(self.desk.fresh)

    def test_somebody_who_is_no_friend_any_more_goes(self):
        self.read()
        self.steam.people = self.steam.people[1:]
        self.read(True)
        self.assertNotIn(ANNA, self.desk.book.shelves)

    def test_emptied_cache_stays_empty(self):
        self.read()
        cache_store.save(self.path, {})
        self.assertEqual(self.new().book.shelves, {})

    def test_stop(self):
        self.s.fc_pause = 60
        self.desk.start()
        for _ in range(200):
            if self.desk.done:
                break
            time.sleep(0.01)
        self.desk.stop()
        self.desk.join(5)
        self.assertEqual((self.desk.running, self.desk.done), (False, 1))
        self.assertEqual(self.new().book.shelf(ME).state, fh.OK)


if __name__ == "__main__":
    unittest.main()
