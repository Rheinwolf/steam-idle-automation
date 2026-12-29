"""How many people play the games of the library (v3.5.2): what Steam says, what is usual, the second look, the file, the desk and what a phone gets."""
import io
import json
import re
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, folder_merge, folder_move, hidden_games, outlets, players_desk as pd, players_now as pn, remote_players, remote_server
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import KIND_APP, KIND_FAMILY, Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("players").TEXTS

ME, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
HOUR, DAY = 3600.0, 86400.0
NOW = 20_800 * DAY + 12 * HOUR


def options(**kw):
    return pn.options_from(kw)


def says(body=b"", code=200):
    def go(request, timeout=0):
        if code != 200:
            raise urllib.error.HTTPError(request.full_url, code, "no", {}, io.BytesIO(body))
        return io.BytesIO(body)
    return go


def book_of(n, days=5, appid=10, o=None):
    """Some quiet days, one look on each, the last one yesterday."""
    book = pn.Book()
    for back in range(days, 0, -1):
        book.learn(appid, n, NOW - back * DAY, o or options())
    return book


class SteamTest(unittest.TestCase):
    def test_what_steam_says(self):
        asked = []

        def opener(request, timeout=0):
            asked.append(request.full_url)
            return io.BytesIO(b'{"response":{"player_count":2199,"result":1}}')
        self.assertEqual(pn.fetch(400, opener), 2199)
        self.assertTrue(asked[0].endswith("?appid=400"))
        self.assertNotIn("key=", asked[0])
        self.assertEqual(pn.fetch(400, says(b'{"response":{"player_count":0,"result":1}}')), 0)
        self.assertIsNone(pn.fetch(400, says(b'{"response":{"result":42}}', 404)))          # as Steam really answered on 2026-12-29

    def test_troubles(self):
        for opener, code in ((says(code=429), pn.LIMIT), (says(code=403), pn.LIMIT), (says(code=500), pn.NET), (says(b"<html>"), pn.CHANGED), (says(b"<html>", 404), pn.CHANGED), (says(b"[]"), pn.CHANGED),
                             (says(b'{"response":{}}'), pn.CHANGED), (says(b'{"response":{"player_count":"5","result":1}}'), pn.CHANGED), (says(b'{"response":{"player_count":-5,"result":1}}'), pn.CHANGED),
                             (says(b'{"response":{"player_count":5,"result":8}}'), pn.CHANGED), (mock.Mock(side_effect=TimeoutError), pn.NET)):
            with self.assertRaises(pn.PlayersError) as caught:
                pn.fetch(400, opener)
            self.assertEqual(caught.exception.code, code)

    def test_options_are_checked_and_the_settings_agree(self):
        o = options(players_on=1, players_tell="x", players_hours=1, players_fall=500, players_batch="a", players_pause=float("nan"), players_skip=[5, -1, True, "7", 5])
        self.assertEqual((o["players_on"], o["players_tell"], o["players_hours"], o["players_fall"], o["players_batch"], o["players_pause"], o["players_skip"]), (True, "none", 3, 95, 200, 1.5, [5]))
        self.assertEqual(pn.options_from(cfg.Settings()), options())


class RulesTest(unittest.TestCase):
    def test_usual_needs_three_days_and_today_does_not_count(self):
        self.assertIsNone(pn.usual([(1, 10), (2, 20)], 3, 14))
        self.assertEqual(pn.usual([(1, 10), (2, 20), (3, 900), (4, 5)], 4, 14), 20)
        self.assertIsNone(pn.usual([(1, 10), (2, 20), (3, 900)], 17, 14))       # too long ago

    def test_whoever_looks_rarely_learns_it_too(self):
        """v3.5.4: with a look every week or two there were never three numbers in the last 14 days."""
        for hours in (24, 72, 168, 336):
            o, book, now = options(players_hours=hours, players_keep=7), pn.Book(), NOW
            for _ in range(5):
                book.learn(10, 100, now, o)
                now += hours * HOUR + 600
            self.assertEqual(pn.shelf(book, o, {10: "Alpha"}, {}, now).rows[0].usual, 100, hours)

    def test_from_nobody_to_somebody_is_the_biggest_change(self):
        """v3.5.4: such a game was at the very end of that order."""
        book = book_of(0)
        for appid in (20, 30, 40):
            book.facts.update(book_of(100 if appid < 40 else 0, appid=appid).facts)
        for appid, n in ((10, 500), (20, 300), (30, 100), (40, 0)):
            book.learn(appid, n, NOW, options())
        self.assertEqual([r.appid for r in pn.shelf(book, options(players_order="change"), {a: f"G{a}" for a in (40, 30, 20, 10)}, {}, NOW).rows], [10, 20, 30, 40])

    def test_moods(self):
        o = options()
        for n, base, want in ((301, 100, pn.WAKE), (299, 100, ""), (30, 100, pn.FALL), (31, 100, ""), (4, 1, ""), (1, 40, ""), (60, 0, pn.WAKE), (-1, 100, ""), (900, None, "")):
            self.assertEqual(pn.mood(n, base, o), want, (n, base))

    def test_a_second_look_decides(self):
        o, book = options(), book_of(100)
        self.assertIsNone(book.learn(10, 500, NOW, o))
        self.assertEqual((book.facts[10].mood, book.facts[10].told, book.facts[10].base), (pn.WAKE, False, 100))
        self.assertIsNone(book.learn(10, 480, NOW + HOUR, o))
        self.assertEqual(book.learn(10, 450, NOW + 3 * HOUR, o), pn.News(10, pn.WAKE, NOW + 3 * HOUR, 450, 100))
        self.assertIsNone(book.learn(10, 460, NOW + 4 * HOUR, o))               # said once
        book.learn(10, 100, NOW + 5 * HOUR, o)
        self.assertEqual((book.facts[10].mood, book.facts[10].told, len(book.news)), ("", False, 1))

    def test_a_quiet_night_is_no_news(self):
        o, book = options(), book_of(100)
        self.assertIsNone(book.learn(10, 10, NOW, o))
        self.assertIsNone(book.learn(10, 90, NOW + 3 * HOUR, o))
        self.assertEqual(book.news, [])

    def test_the_first_look_counts_if_somebody_wants_that(self):
        o = options(players_sure=0)
        self.assertIsNotNone(book_of(100, o=o).learn(10, 5, NOW, o))

    def test_a_clock_that_was_set_back(self):
        o, book = options(), book_of(100)
        book.learn(10, 500, NOW, o)
        self.assertIsNone(book.learn(10, 500, NOW - 9 * HOUR, o))
        self.assertEqual(book.facts[10].mood_at, NOW - 9 * HOUR)

    def test_steam_stops_counting_and_the_highest_number_stays(self):
        o, book = options(), book_of(100)
        book.learn(10, 500, NOW, o)
        book.learn(10, None, NOW + HOUR, o)
        f = book.facts[10]
        self.assertEqual((f.n, f.peak, f.peak_at, f.mood, pn.state(f, o)), (-1, 500, NOW, "", pn.UNKNOWN))

    def test_states(self):
        o = options()
        for n, mine, want in ((10_000, False, "crowd"), (9_999, False, "alive"), (20, False, "alive"), (19, False, "tiny"), (1, False, "tiny"), (1, True, "alone"), (0, True, "empty"), (-1, True, "unknown")):
            self.assertEqual(pn.state(pn.Fact(n, NOW, mine=mine), o), want, n)
        self.assertEqual(pn.state(pn.Fact(150, NOW), options(players_tiny=1000, players_big=100)), "tiny")

    def test_what_is_due(self):
        o, games = options(), {a: Game(a, "x", m) for a, m in ((10, 5), (20, 900), (30, 0), (40, 0))}
        book = pn.Book()
        book.learn(30, 5, NOW - 25 * HOUR, o)
        book.learn(40, 5, NOW - HOUR, o)
        self.assertEqual(book.due(games, o, NOW), [20, 10, 30])
        self.assertEqual(book.due(games, o, NOW, 600), [20, 10, 30, 40])
        waiting = book_of(100)
        waiting.learn(10, 500, NOW, o)
        self.assertEqual((waiting.due({10: games[10]}, o, NOW + 2 * HOUR), waiting.due({10: games[10]}, o, NOW + 3 * HOUR)), ([], [10]))

    def test_the_list_and_its_orders(self):
        o, book = options(), book_of(100)
        for appid, n in ((10, 150), (20, 4), (30, 0), (40, None), (50, 70)):
            book.learn(appid, n, NOW, o)
        names, minutes = {10: "Beta", 20: "alpha", 30: "Gamma", 40: "", 50: "Hidden"}, {20: 600}
        want = {"most": [10, 20, 30, 40], "least": [30, 20, 10, 40], "change": [10, 20, 40, 30], "name": [20, 40, 10, 30], "hours": [20, 40, 10, 30]}
        for order, ids in want.items():
            shelf = pn.shelf(book, options(players_order=order), names, minutes, NOW, {50})
            self.assertEqual([r.appid for r in shelf.rows], ids, order)
        self.assertEqual((shelf.players, shelf.count("empty"), shelf.count("unknown"), shelf.waiting), (154, 1, 1, 0))
        self.assertEqual([r.change for r in shelf.rows if r.appid == 10], [50])
        self.assertEqual([r.name for r in shelf.rows if r.appid == 40], ["App 40"])


class FileTest(unittest.TestCase):
    def full(self):
        o, book = options(), book_of(100)
        for h in (0, 3):
            book.learn(10, 500 + h, NOW + h * HOUR, o, True)
        book.learn(20, None, NOW, o)
        book.at = NOW
        return book

    def test_there_and_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            pn.save(Path(tmp) / "x.json", self.full())
            got = pn.load(Path(tmp) / "x.json")
        self.assertEqual((got.facts, got.news, got.at), (self.full().facts, self.full().news, NOW))
        self.assertEqual(len(got.news), 1)

    def test_rubbish(self):
        for raw in (None, [], {"games": 5, "news": 5, "at": "x"}, {"games": {"x": 1, "5": [1], "0": [1] * 9 + [[]], "7": ["a"] * 10}, "news": [5, [1], [1, "x", 1, 1, 1]]}):
            self.assertEqual(pn.book_from(raw), pn.Book())
        got = pn.book_from({"games": {"5": [7, 100, "x", None, 1, "dance", 5, 5, 1, [1, 2, "a", {}]]}})
        self.assertEqual((got.facts[5].n, got.facts[5].mood, got.facts[5].told), (7, "", False))

    def test_two_folders_become_one(self):
        a, b, o = book_of(100), pn.Book(), options()
        a.learn(10, 900, NOW - 5 * HOUR, o)
        b.learn(10, 40, NOW, o)
        b.learn(20, 7, NOW, o)
        for got in (pn.merge(pn.book_to(a), pn.book_to(b), True), pn.merge(pn.book_to(b), pn.book_to(a), False)):
            book = pn.book_from(got)
            self.assertEqual((book.facts[10].n, book.facts[10].peak, len(book.facts[10].days), book.facts[10].days[-1][1]), (40, 900, 6, 900))
            self.assertIn(20, book.facts)
        self.assertEqual(pn.book_from(pn.merge("x", 5, True)), pn.Book())
        self.assertIs(folder_merge.JSON_RULES[pn.FILE], pn.merge)
        self.assertIn("players_now", folder_move._DATA_JSON)

    def test_tidy(self):
        book = book_of(100)
        book.tidy([], NOW)
        self.assertIn(10, book.facts)
        book.tidy([10], NOW + 200 * DAY)
        self.assertIn(10, book.facts)
        book.tidy([], NOW + 200 * DAY)
        self.assertEqual(book.facts, {})


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, players_pause=0.5)
        self.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Tool", kind=KIND_APP), Game(50, "Lent", kind=KIND_FAMILY)]
        self.steam = {10: 100, 20: 1, 30: 0, 40: 9, 50: None}
        self.now, self.jobs, self.asked, self.notes, self.logged, self.ours, self.changes = NOW, [], [], [], [], set(), 0
        self.desk = self.make()
        waits = mock.patch.object(pd.threading.Event, "wait", lambda event, _s=None: event.is_set())
        waits.start()
        self.addCleanup(waits.stop)

    def make(self):
        def changed():
            self.changes += 1
        return pd.PlayersDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, log=self.logged.append, post=self.jobs.append, changed=changed, ours=lambda: self.ours,
                              desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                              fetch=self.fetch, clock=lambda: self.now)

    def fetch(self, appid):
        self.asked.append(appid)
        got = self.steam[appid]
        if isinstance(got, str):
            raise pn.PlayersError(got)
        return got

    def run_jobs(self):
        end = time.monotonic() + 10
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def look(self):
        got = self.desk.start()
        self.run_jobs()
        return got

    def days(self, n=5):
        """Some days on which nothing happened."""
        for _ in range(n):
            self.look()
            self.now += DAY

    def rows(self):
        return [(r.name, r.state, r.n) for r in self.desk.shelf(hidden_games.TOOLS).rows]

    def test_one_look(self):
        self.ours = {20}
        self.assertEqual(pd.status_text(Translator("en"), self.desk), "Steam has not been asked yet.")
        self.assertTrue(self.look())
        self.assertEqual(self.asked, [10, 20, 30, 50])
        self.assertEqual(self.rows(), [("Alpha", "alive", 100), ("Beta", "alone", 1), ("Gamma", "empty", 0), ("Lent", "unknown", -1)])
        self.assertIn("Players right now: 101 in 4 of your games. Games without a single soul: 1. Games in which your PC is the whole community: 1.", self.logged[-1])
        self.asked.clear()
        self.look()
        self.assertEqual(self.asked, [])                    # ten minutes have not gone by
        self.now += 700
        self.s.players_tools, self.s.players_family = True, False
        self.look()
        self.assertEqual(sorted(self.asked), [10, 20, 30, 40])
        self.asked.clear()
        self.now += 700
        self.s.players_played, self.s.players_skip = True, [10]
        self.look()
        self.assertEqual(self.asked, [20])

    def test_a_new_start_still_knows_it(self):
        self.look()
        self.desk = self.make()
        self.desk._book()
        self.assertEqual(len(self.rows()), 4)

    def test_by_itself_in_handfuls(self):
        self.games = [Game(i, f"G{i}") for i in range(1, 51)]
        self.steam = {i: i for i in range(1, 51)}
        self.s.players_batch = 20
        self.desk.tick(0.0)
        for at, want in ((100.0, 0), (271.0, 20), (400.0, 20)):
            self.desk.tick(at)
            self.run_jobs()
            self.assertEqual(len(self.asked), want, at)
        for at, want in ((1300.0, 40), (2300.0, 50), (3300.0, 50)):
            self.now += 901
            self.desk.tick(at)
            self.run_jobs()
            self.assertEqual(len(set(self.asked)), want)
        self.now += DAY
        self.s.players_on = False
        self.desk.tick(9999.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 50)
        self.assertTrue(self.look())                        # by hand it works all the same, and for all of them at once
        self.assertEqual(len(self.asked), 100)

    def test_no_library_yet(self):
        self.games = None
        self.desk.tick(0.0)
        self.desk.tick(999.0)
        self.assertIsNone(self.desk._thread)
        self.assertEqual(self.rows(), [])
        self.assertFalse(self.desk.waking)
        self.look()
        self.assertEqual(self.desk.view.error, pd.NO_GAMES)

    def test_messages(self):
        self.days()
        self.steam[10], self.steam[30] = 900, 800
        self.look()
        self.now += 3 * HOUR
        self.look()
        self.assertEqual(self.notes, [])                    # off until somebody wants them …
        self.assertEqual({n.appid for n in self.desk.shelf(hidden_games.TOOLS).news}, {10, 30})           # … but it can be read
        self.now += DAY
        self.steam[10] = 100
        self.look()
        self.steam[10], self.s.players_tell = 900, "wake"
        self.look_twice()
        self.assertEqual([n[0] for n in self.notes], ["pc", "phone", "out"])
        self.assertEqual(self.notes[1], ("phone", "Player numbers", "Alpha wakes up: 900 are playing, usually 100", "Games with unusual player numbers: 1"))

    def look_twice(self):
        self.now += DAY
        self.look()
        self.now += 3 * HOUR
        self.look()

    def test_which_messages(self):
        self.days()
        self.steam[10], self.s.players_tell = 5, "wake"
        self.look_twice()
        self.assertEqual(self.notes, [])
        self.s.players_tell, self.s.players_desktop, self.steam[30] = "both", False, 700
        self.look_twice()
        self.assertEqual([n[:3] for n in self.notes], [("phone", "Player numbers", "Gamma wakes up: 700 are playing, usually 0"), ("out", "Player numbers", "Gamma wakes up: 700 are playing, usually 0")])

    def test_hidden_games_stay_out_of_messages(self):
        self.days()
        self.s.players_tell, self.s.hidden_games, self.steam[10] = "both", [10], 900
        self.look_twice()
        self.assertEqual(self.notes, [])
        self.assertNotIn("Alpha", [r[0] for r in self.rows()])

    def test_a_long_message(self):
        news = [pn.News(10, pn.FALL, NOW, 1, 1234)] * 7
        self.assertEqual(self.desk.message(news).split("\n")[0], "Alpha falls asleep: only 1 are playing, usually 1,234")
        self.assertEqual(len(self.desk.message(news).split("\n")), pd.LINES + 1)

    def test_troubles(self):
        t = Translator("en")
        self.steam[20] = pn.NET                             # one game without an answer is no trouble
        self.look()
        self.assertEqual((self.desk.view.error, len(self.rows())), ("", 3))
        self.now += DAY
        for code in (pn.NET, pn.CHANGED):
            self.steam = dict.fromkeys(self.steam, code)
            self.asked.clear()
            self.look()
            self.assertEqual((self.desk.view.error, len(self.asked), len(self.rows())), (code, 3, 3))
            self.assertIn(t(pd.ERRORS[code]), pd.status_text(t, self.desk))
        self.steam = dict.fromkeys(self.steam, pn.LIMIT)
        self.asked.clear()
        self.assertTrue(self.look())
        self.assertEqual((len(self.asked), self.desk.view.error, self.look()), (1, pn.LIMIT, False))
        self.assertFalse(self.desk.action("players_look")["ok"])
        self.now += pd.REST
        self.steam = dict.fromkeys(self.steam, 5)
        self.assertTrue(self.look())
        self.assertEqual((self.desk.view.error, len(self.rows())), ("", 4))

    def test_all_failing_is_said_even_with_two_games(self):
        self.games, self.steam = self.games[:2], {10: pn.NET, 20: pn.NET}
        self.look()
        self.assertEqual(self.desk.view.error, pn.NET)

    def test_stopping(self):
        real = self.desk._fetch
        self.desk._fetch = lambda a: (self.desk.stop(), real(a))[1]
        self.look()
        self.assertEqual(len(self.asked), 1)
        self.desk._fetch = real
        self.s.players_order = "name"
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.now += GAP
        self.desk.tick(999.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 1)                # an option does not lift the stop
        self.now += HOUR
        self.desk.tick(1999.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 5)                # the first one had no answer kept

    def test_another_account_has_another_library(self):
        def switch(appid):
            self.asked.append(appid)
            self.games = [Game(99, "Other")]
            self.desk.other_account()
            return 5
        self.desk._fetch = switch
        self.desk.start()
        end = time.monotonic() + 5
        while not self.jobs and time.monotonic() < end:
            time.sleep(0.002)
        self.run_jobs()
        self.assertEqual((len(self.asked), self.rows(), self.desk.running), (1, [], False))

    def test_the_list_is_drawn_anew_when_an_option_changes(self):
        self.look()
        before = self.desk.view
        self.desk.options_changed()
        self.assertEqual(self.desk.view, before)
        self.s.players_order = "name"
        self.desk.options_changed()
        self.assertNotEqual(self.desk.view, before)

    def test_for_the_phone(self):
        first = remote_players.answer(self.desk, {"open": "1"})
        self.assertTrue(first["running"])
        self.jobs.pop(0)()
        self.run_jobs()
        got = remote_players.answer(self.desk, {})
        self.assertEqual((got["running"], got["total"], got["players"], got["show"]), (False, 4, 101, "all"))
        self.assertEqual(got["counts"], {"all": 4, "crowd": 0, "alive": 1, "tiny": 1, "alone": 0, "empty": 1, "unknown": 1, "wake": 0, "fall": 0, "news": 0})
        self.assertEqual(got["items"][0], {"appid": 10, "name": "Alpha", "state": "alive", "mood": "", "n": 100, "usual": -1, "peak": 100, "peak_at": int(NOW), "at": int(NOW), "minutes": 6000})
        self.assertNotIn(ME, json.dumps(got))
        self.s.hidden_games = [10]
        self.assertEqual([r["name"] for r in remote_players.answer(self.desk, {"show": "x", "q": "MM"})["items"]], ["Gamma"])
        self.s.hidden_games = []
        self.now += DAY
        self.days(4)
        self.steam[10] = 900
        self.look_twice()
        self.assertEqual(remote_players.answer(self.desk, {"show": "news"})["items"], [{"appid": 10, "name": "Alpha", "state": "wake", "n": 900, "usual": 100, "at": int(self.now)}])
        self.assertEqual([r["name"] for r in remote_players.answer(self.desk, {"show": "wake"})["items"]], ["Alpha"])
        self.assertEqual([self.desk.action(a)["ok"] for a in ("players_stop", "players_x", "players_look")], [True, False, True])
        self.run_jobs()

    def test_the_server_without_a_window(self):
        """The real engine, from the phone's question to Steam's answer."""
        from steam_idle.headless import Engine, Options
        self.addCleanup(cache_store.close_all)
        e = Engine(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None, probe=lambda *_a: "ready")
        e.settings, e.games = self.s, self.games
        e.players._fetch, e.players._clock = self.fetch, lambda: self.now

        def finish():
            end = time.monotonic() + 10
            while (e.players._thread is not None or not e.events.empty()) and time.monotonic() < end:
                if e.events.empty():
                    time.sleep(0.002)
                else:
                    e.events.get()()
        self.assertTrue(e.remote_players({"open": "1"})["running"])
        finish()
        self.assertEqual([(r["name"], r["n"]) for r in e.remote_players({})["items"]], [("Alpha", 100), ("Beta", 1), ("Gamma", 0), ("Lent", -1)])
        self.now += HOUR
        self.assertTrue(e.remote_action("players_look", {})["ok"])
        finish()
        self.assertEqual(len(self.asked), 8)

    def test_games_without_an_answer_hold_up_nobody(self):
        """v3.5.4: three of them at the front ended every look before it began."""
        self.games = [Game(i, f"G{i}", 9000 - i) for i in range(1, 9)]
        self.steam = {i: pn.CHANGED if i < 4 else i for i in range(1, 9)}
        self.look()
        self.assertEqual((self.asked, self.desk.view.error), ([1, 2, 3], pn.CHANGED))
        self.asked.clear()
        self.now += HOUR
        self.look()
        self.assertEqual((self.asked, self.desk.view.error, len(self.rows())), ([4, 5, 6, 7, 8, 1, 2, 3], pn.CHANGED, 5))
        self.steam[1] = 7                                   # answered again: it is like all the others
        self.now += DAY
        self.look()
        self.assertEqual(self.desk._mute, {2, 3})

    def test_switched_off_while_it_looks(self):
        """v3.5.4: a look by itself ends, one that somebody wanted goes on."""
        real = self.desk._fetch

        def off(appid):
            if len(self.asked) == 1:
                self.s.players_on = False
                self.desk.options_changed()
            return real(appid)
        for start, want in ((lambda: self.desk._begin(False), 1), (self.desk.wake, 4), (self.desk.start, 4)):
            self.s.players_on, self.desk._fetch = True, real
            self.desk.options_changed()
            self.asked.clear()
            self.desk._fetch = off
            start()
            self.run_jobs()
            self.assertEqual(len(self.asked) - (want == 1), want, start)
            self.now += 2 * DAY

    def test_the_library_comes_later(self):
        """v3.5.4: the note that it is missing went only with the next look, an hour later."""
        games, self.games = self.games, None
        self.assertFalse(self.desk.action("players_look")["ok"])
        self.look()
        self.desk.tick(0.0)
        self.assertEqual(self.desk.view.error, pd.NO_GAMES)
        self.games = games
        self.desk.tick(300.0)
        self.run_jobs()
        self.assertEqual((self.desk.view.error, len(self.asked)), ("", 4))

    def test_the_program_ends_while_it_looks(self):
        """v3.5.4: up to a hundred answers were lost."""
        real, kept = self.desk._fetch, []

        def closing(appid):
            if len(self.asked) == 2:
                self.desk.close()
                kept.extend(sorted(pn.load(cfg.DATA_DIR / pn.FILE).facts))
            return real(appid)
        self.desk._fetch = closing
        self.look()
        self.assertEqual(kept, [10, 20])

    def test_nobody_waits_for_the_disk(self):
        """v3.5.4: with thousands of games the window stood still while the file was written."""
        free = []

        def slow(_path, _book):
            t = threading.Thread(target=lambda: free.append(self.desk._lock.acquire(timeout=2) and (self.desk._lock.release() or True)))
            t.start()
            end = time.monotonic() + 5
            while not free and time.monotonic() < end:
                time.sleep(0.002)
        with mock.patch.object(pn, "save", slow):
            self.look()
        self.assertEqual(free, [True])

    def test_everybody_knows_about_it(self):
        self.assertIn("players", outlets.KINDS)
        self.assertTrue({"players", "action:players_look", "action:players_stop"} <= set(remote_server.CAPABILITIES))


class OldSettingsTest(unittest.TestCase):
    def test_the_steam_check_gets_the_new_question_once(self):
        for data, wanted in (({"sc_probes": ["price"], "addon_on": True}, ["price", "players"]), ({"sc_probes": ["page"], "addon_on": True}, ["page"]),
                             ({"sc_probes": ["price"], "addon_on": True, "players_on": True}, ["price"])):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "config.json"
                path.write_text(json.dumps(data), encoding="utf-8")
                self.assertEqual(cfg.load_settings(path).sc_probes, wanted)


GAP = pd.GAP + 1


class TextTest(unittest.TestCase):
    def test_every_language_says_everything(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            self.assertEqual(set(texts), set(TEXTS["en"]))
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))

    def test_every_error_and_every_list_has_a_name(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for key in (*pd.ERRORS.values(), *("players_state_" + s for s in pn.STATES + pn.MOODS), *("players_new_" + m for m in pn.MOODS)):
                self.assertNotEqual(t(key), key)


if __name__ == "__main__":
    unittest.main()
