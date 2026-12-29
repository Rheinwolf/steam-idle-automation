"""The trophy cabinet (v3.4.3): what Steam says, the sums, the file, the desk and what a phone gets. Every achievement is made up."""
import io
import json
import re
import tempfile
import threading
import time
import unittest
import urllib.error
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

from steam_idle import config as cfg, folder_merge, hidden_games, remote_trophies, trophies as tr, trophies_desk as td
from steam_idle.i18n import LANGUAGE_NAMES, Translator
from steam_idle.i18n import area
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

TEXTS = area("trophies").TEXTS

ME, OTHER = str(STEAMID64_BASE + 7), str(STEAMID64_BASE + 8)
NOW = 1_800_000_000.0


def options(**kw):
    return tr.options_from(kw)


def raw(appid, *percents, total=None, start=0):
    """One game as Steam writes it; ``None`` = without a percentage."""
    rows = [{"statid": 1 + (start + i) // 32, "bit": (start + i) % 32, "name": f"T{appid}-{start + i}", "desc": f"Do {start + i}", "hidden": i == 0,
             **({} if p is None else {"player_percent_unlocked": f"{p:.1f}"})} for i, p in enumerate(percents)]
    return {"appid": appid, "total_achievements": len(rows) + 5 if total is None else total, "achievements": rows}


def answer(*games):
    return {"response": {"games": list(games)}}


def sheets(*games):
    return tr.parse(answer(*games))


def book_of(*games, at=NOW):
    book = tr.Book()
    found = sheets(*games)
    book.learn(found, {a: s.unlocked for a, s in found.items()}, at)
    book.at = at
    return book


class RuleTest(unittest.TestCase):
    def test_options_are_checked_and_the_settings_agree(self):
        o = options(trophy_on=1, trophy_tell="x", trophy_hours=9999, trophy_batch=0, trophy_days="a", trophy_rare=float("nan"), trophy_pause="2.26", trophy_skip=[5, -1, True, "7", 5])
        self.assertEqual((o["trophy_on"], o["trophy_tell"], o["trophy_hours"], o["trophy_batch"], o["trophy_days"], o["trophy_rare"], o["trophy_pause"], o["trophy_skip"]),
                         (False, "none", 336, 5, 30, 5.0, 2.3, [5]))
        self.assertEqual(tr.options_from(cfg.Settings()), options())

    def test_points_and_steps(self):
        self.assertEqual([round(tr.points(p), 1) for p in (100, 10, 1, 0.1, 0)], [1, 10, 100, 1000, 1000])
        self.assertEqual([tr.step(p) for p in (0, 1, 1.1, 5, 10, 25, 25.1, 100)], [0, 0, 1, 1, 2, 3, 4, 4])

    def test_the_answer_of_steam(self):
        got = sheets(raw(10, 50, 0.4, None), {"appid": "x"}, "rubbish", {"appid": 20, "total_achievements": 0}, {"appid": 30, "total_achievements": 3, "achievements": 5})
        self.assertEqual((got[10].unlocked, got[10].total, [x.percent for x in got[10].trophies]), (3, 8, [50.0, 0.4]))
        self.assertEqual(sorted(got), [10, 20, 30])
        self.assertEqual((got[20].unlocked, got[30].unlocked), (0, 0))
        for payload in (None, [], {}, {"response": {}}, {"response": {"games": 3}}):
            self.assertEqual(tr.parse(payload), {})

    def test_without_steams_numbers_the_name_tells_them_apart(self):
        rows = [{"name": n, "player_percent_unlocked": 3} for n in ("A", "B", "A")]
        got = tr.parse(answer({"appid": 10, "total_achievements": 9, "achievements": rows}))[10]
        self.assertEqual([x.name for x in got.trophies], ["A", "B"])
        self.assertTrue(tr.Game.of(got, NOW, 2).knows(got.trophies[1]))

    def test_the_question_and_its_troubles(self):
        asked = []

        def opener(body=b"", code=0):
            def go(request, timeout=0):
                asked.append(request.full_url)
                if code:
                    raise urllib.error.HTTPError(request.full_url, code, "no", {}, None)
                return io.BytesIO(body)
            return go

        good = json.dumps(answer(raw(10, 3))).encode()
        self.assertEqual(list(tr.fetch(" KEY ", ME, [10, 20], "german", opener=opener(good))), [10])
        ask = parse_qs(urlsplit(asked[0]).query)
        self.assertEqual((ask["key"], ask["steamid"], ask["appids[0]"], ask["appids[1]"], ask["language"], ask["max_achievements"]), (["KEY"], [ME], ["10"], ["20"], ["german"], ["10000"]))
        blind = json.dumps(answer(raw(10, None))).encode()
        for made, code in ((opener(code=403), tr.KEY), (opener(code=429), tr.LIMIT), (opener(code=500), tr.NET), (opener(b" "), tr.LIMIT), (opener(b"<html>"), tr.NET), (opener(blind), tr.CHANGED)):
            with self.assertRaises(tr.TrophyError) as caught:
                tr.fetch("KEY", ME, [10], opener=made)
            self.assertEqual(caught.exception.code, code)
            self.assertIsNone(caught.exception.__cause__)
            self.assertTrue(caught.exception.__suppress_context__ or caught.exception.__context__ is None)      # the address carries the key


class BookTest(unittest.TestCase):
    def test_only_what_has_changed_is_asked(self):
        book = book_of(raw(10, 5), raw(20, 5, 6))
        self.assertEqual(book.due({10: 1, 20: 3, 30: 4, 40: 0}, 30, NOW + 60), [30, 20])
        self.assertEqual(book.due({10: 1, 20: 2, 40: 0}, 30, NOW + 60, every={10, 40}), [40, 10])
        self.assertEqual(sorted(book.due({10: 1, 20: 2}, 30, NOW + 31 * tr.DAY)), [10, 20])
        self.assertEqual(sorted(book.due({10: 1, 20: 2}, 30, NOW - 5)), [10, 20])       # the clock was set back
        book.speak("german")
        self.assertEqual(sorted(book.due({10: 1, 20: 2}, 30, NOW)), [10, 20])
        self.assertEqual(book.learn(sheets(raw(10, 5), raw(20, 5, 6)), {10: 1, 20: 2}, NOW), [])       # other names are no news
        book.speak("german")
        self.assertEqual(book.due({10: 1, 20: 2}, 30, NOW), [])

    def test_what_is_new(self):
        book = book_of(raw(10, 5))
        self.assertEqual(book.news, [])
        fresh = book.learn(sheets(raw(10, 5, 0.7), raw(20, 0.2)), {10: 2, 20: 1}, NOW + 9)
        self.assertEqual([x.name for x in fresh], ["T10-1"])            # game 20 was never asked about before
        self.assertEqual([(n.trophy.name, n.at) for n in book.news], [("T10-1", NOW + 9)])
        self.assertEqual(book.learn(sheets(raw(10, 5, 0.6)), {10: 2}, NOW + 10), [])

    def test_the_first_ones_of_a_game_are_news(self):
        """v3.4.5: a game without any was never asked about, so its first achievements came as if they had always been there."""
        book = book_of(raw(10, 5))
        book.note_empty({10: 7, 20: 6}, NOW)
        self.assertEqual((book.games[10].unlocked, book.games[20].total, book.due({10: 1, 20: 0}, 30, NOW + 60 * tr.DAY, ())), (1, 6, [10]))
        self.assertEqual([x.name for x in book.learn(sheets(raw(20, 2), raw(30, 3), raw(40, 4)), {20: 1, 30: 1, 40: 1}, NOW + 9, begun={30})], ["T20-0", "T30-0"])

    def test_a_library_without_counts(self):
        book = book_of(raw(10, 5))
        self.assertEqual(book.due({10: None, 20: None}, 30, NOW + 60), [20])
        self.assertEqual(book.due({10: None}, 30, NOW + 31 * tr.DAY), [10])
        self.assertEqual(book.learn(sheets(raw(10, total=0)), {10: None}, NOW + 9), [])        # nobody confirms that they are gone
        self.assertEqual(book.games[10].unlocked, 1)
        self.assertEqual([x.name for x in book.learn(sheets(raw(10, 5, 6)), {10: None}, NOW + 9)], ["T10-1"])
        self.assertEqual((book.games[10].lib, book.due({10: 2}, 30, NOW + 60)), (2, []))

    def test_another_language_is_no_news_without_steams_numbers(self):
        def named(*names):
            return tr.parse(answer({"appid": 10, "total_achievements": 9, "achievements": [{"name": n, "player_percent_unlocked": 3} for n in names]}))
        book = tr.Book(NOW, "english")
        book.learn(named("One", "Two"), {10: 2}, NOW)
        self.assertEqual([x.name for x in book.learn(named("One", "Two", "Three"), {10: 3}, NOW)], ["Three"])
        book.speak("german")
        self.assertEqual(book.learn(named("Eins", "Zwei", "Drei"), {10: 3}, NOW), [])
        self.assertEqual([x.name for x in book.learn(named("Eins", "Zwei", "Drei", "Vier"), {10: 4}, NOW)], ["Vier"])

    def test_unlocked_twice_is_one_line(self):
        book = book_of(raw(10, 5))
        book.learn(sheets(raw(10, 5, 1)), {10: 2}, NOW + 1)
        book.learn(sheets(raw(10, 5)), {10: 1}, NOW + 2)
        book.learn(sheets(raw(10, 5, 1)), {10: 2}, NOW + 3)
        self.assertEqual([(n.trophy.name, n.at) for n in book.news], [("T10-1", NOW + 3)])

    def test_a_game_full_of_zeros(self):
        """v3.4.5: with 0.0 % switched off, nothing was left of a game that has 50 of them."""
        book = book_of(raw(10, *[0.0] * 60, 3, 4))
        self.assertEqual([x.percent for x in tr.cabinet(book, options(trophy_zero=False)).trophies], [3.0, 4.0])

    def test_two_folders_in_two_languages(self):
        a, b = book_of(raw(10, 5), at=NOW + 50), book_of(raw(20, 5))
        a.language, b.language = "german", "english"
        got = tr.books_from(tr.merge(tr.books_to({ME: a}), tr.books_to({ME: b}), True))[ME]
        self.assertEqual((got.language, got.due({10: 1, 20: 1}, 30, NOW + 60)), ("german", [20]))

    def test_an_empty_answer_forgets_nothing(self):
        book = book_of(raw(10, 5, 6))
        self.assertEqual(book.learn(sheets(raw(10)), {10: 2}, NOW + 9), [])
        self.assertEqual((book.games[10].unlocked, len(book.trophies)), (2, 2))
        self.assertEqual(book.learn(sheets(raw(10, 5, 6)), {10: 2}, NOW + 10), [])      # they do not all count as new
        book.learn(sheets(raw(10)), {10: 0}, NOW + 11)                  # the library says so, too: locked again
        self.assertEqual((book.games[10].unlocked, len(book.trophies)), (0, 0))

    def test_the_cabinet_has_an_end_but_the_sums_have_not(self):
        book = book_of(raw(10, *[0.0] * 300), raw(20, 60, 70))
        self.assertEqual(sum(i[0] == 10 for i in book.trophies), tr.KEPT_PER_GAME)
        c = tr.cabinet(book, options())
        self.assertEqual((c.unlocked, c.steps), (302, (300, 0, 0, 0, 2)))
        kept, tr.KEPT = tr.KEPT, 3
        self.addCleanup(setattr, tr, "KEPT", kept)
        book.tidy(None, helped={10})
        self.assertEqual(sorted(x.percent for x in book.trophies.values()), [0, 0, 0, 60, 70])      # those above 0.0 % and without help keep a place
        book.tidy({20}, ())
        self.assertEqual((list(book.games), len(book.trophies)), ([20], 2))

    def test_the_cabinet(self):
        book = book_of(raw(10, 50, 0.0, 3, total=3), raw(20, 0.5), raw(30, 0.1), raw(40, None))
        c = tr.cabinet(book, options())
        self.assertEqual([x.percent for x in c.trophies], [0.0, 0.1, 0.5, 3.0, 50.0])
        self.assertEqual((c.unlocked, c.points, c.perfect, c.left_out, c.steps), (6, 1035 + 200 + 1000, 1, 0, (3, 1, 0, 0, 1)))
        self.assertEqual([(g.appid, g.points, g.rare, g.rarest) for g in c.games], [(10, 1035, 2, 0.0), (30, 1000, 1, 0.1), (20, 200, 1, 0.5), (40, 0, 0, -1.0)])
        c = tr.cabinet(book, options(trophy_zero=False, trophy_skip=[30]), gone={40})
        self.assertEqual(([x.percent for x in c.trophies], c.unlocked, c.points, c.left_out), ([0.5, 3.0, 50.0], 3, 235, 1))
        self.assertEqual({g.appid: (g.unlocked, g.rarest) for g in c.games}, {10: (2, 3.0), 20: (1, 0.5)})
        c = tr.cabinet(book, options(trophy_own=True, trophy_per_game=1), helped={20})
        self.assertEqual(([(x.appid, x.percent) for x in c.trophies], c.left_out, c.unlocked), ([(10, 0.0), (30, 0.1)], 1, 5))
        self.assertEqual(tr.cabinet(book, options(trophy_most=4)).left_out, 3)

    def test_worth_a_message(self):
        fresh = sheets(raw(10, 9, 4, 0.0), raw(20, 1))
        fresh = [x for s in fresh.values() for x in s.trophies]
        self.assertEqual(tr.worth_telling(fresh, options(), ()), [])
        self.assertEqual([x.percent for x in tr.worth_telling(fresh, options(trophy_tell="all"), {10})], [0.0, 1.0, 4.0])
        self.assertEqual([x.percent for x in tr.worth_telling(fresh, options(trophy_tell="own", trophy_rare=9), {10})], [1.0])
        self.assertEqual([x.percent for x in tr.worth_telling(fresh, options(trophy_tell="all", trophy_zero=False, trophy_skip=[20]), ())], [4.0])

    def test_the_file(self):
        book = book_of(raw(10, 5, 0.0))
        book.learn(sheets(raw(10, 5, 0.0, 1.5)), {10: 3}, NOW + 5)
        book.language = "german"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / tr.FILE
            tr.save(path, {ME: book})
            self.assertEqual(tr.load(path), {ME: book})
            for text in ("[]", '{"accounts": 3}', json.dumps({"accounts": {ME: {"games": {"10": [1], "x": 2}, "trophies": [[10], None], "news": [[1, [2]], 3], "at": "x"}, OTHER: 5}})):
                path.write_text(text)
                self.assertFalse(any(b.games or b.trophies or b.news for b in tr.load(path).values()))

    def test_two_folders_become_one(self):
        a, b = book_of(raw(10, 5), raw(20, 9)), book_of(raw(10, 5, 0.5), raw(30, 2), at=NOW + 50)
        a.learn(sheets(raw(20, 9, 1)), {20: 2}, NOW + 90)               # asked later than the whole other side
        for one, two in ((a, b), (b, a)):
            got = tr.books_from(folder_merge.JSON_RULES[tr.FILE](tr.books_to({ME: one}), tr.books_to({ME: two}), True))[ME]
            self.assertEqual({k: g.unlocked for k, g in got.games.items()}, {10: 2, 20: 2, 30: 1})
            self.assertEqual((sorted(x.name for x in got.trophies.values()), len(got.news), got.at), (["T10-0", "T10-1", "T20-0", "T20-1", "T30-0"], 1, NOW + 50))


class DeskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name) / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.s = cfg.Settings(language="en", steam_id=ME, api_key="SECRETKEY", trophy_on=True, trophy_pause=0.5)
        self.now, self.jobs, self.logs, self.asked, self.notes = NOW, [], [], [], []
        self.steam = {10: raw(10, 5, 60), 20: raw(20, 0.4)}
        self.games = [Game(10, "Alpha", 60, achievements_unlocked=2, achievements_total=7), Game(20, "Beta", 60, achievements_unlocked=1, achievements_total=6), Game(30, "Empty", 5, achievements_total=4),
                      Game(40, "Plain", 5, has_stats=False)]
        self.broken = None
        self.desk = td.TrophyDesk(lambda: self.s, lambda: Translator("en"), games=lambda: self.games, ticked=lambda: {20}, log=self.logs.append, post=self.jobs.append, changed=lambda: None,
                                  desktop=lambda *n: self.notes.append(("pc", *n)), phone=lambda *n: self.notes.append(("phone", *n)), out=lambda *n: self.notes.append(("out", *n)),
                                  unlocks=lambda _a: (), fetch=self.fetch, clock=lambda: self.now)

    def fetch(self, key, account, appids, language):
        self.asked.append((account, tuple(appids), language))
        if self.broken:
            raise tr.TrophyError(self.broken)
        return tr.parse(answer(*(self.steam[a] for a in appids if a in self.steam)))

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.002)
        self.assertIsNone(self.desk._thread)

    def look(self, manual=True):
        got = self.desk.start(manual)
        self.run_jobs()
        return got

    def test_a_look(self):
        self.assertTrue(self.look())
        self.assertEqual(self.asked, [(ME, (10, 20), "english")])
        c = self.desk.cabinet(hidden_games.TOOLS)
        self.assertEqual([(x.name, self.desk.name(x.appid)) for x in c.trophies], [("T20-0", "Beta"), ("T10-0", "Alpha"), ("T10-1", "Alpha")])
        self.assertEqual((self.desk.view.at, self.desk.view.error, self.desk.view.running), (NOW, "", False))
        self.assertIn("As of ", td.status_text(Translator("en"), self.desk))
        self.assertEqual(self.logs, ["Trophy cabinet: games asked about: 2 · achievements in the cabinet: 3"])
        self.assertEqual(tr.load(cfg.DATA_DIR / tr.FILE)[ME].at, NOW)
        self.look()
        self.assertEqual(len(self.asked), 1)                # nothing has changed, so Steam is left alone
        self.assertEqual(self.desk.cabinet(hidden_games.TOOLS, {**self.desk.options, "trophy_own": True}).unlocked, 2)

    def test_by_itself(self):
        self.desk.tick(0.0)
        self.assertIsNone(self.desk._thread)
        for now in (200.0, 300.0):                          # first whose cabinet it is, then the look
            self.desk.tick(now)
            self.run_jobs()
        self.assertEqual(len(self.asked), 1)
        self.games[0] = Game(10, "Alpha", 90, achievements_unlocked=3, achievements_total=7)
        self.desk.tick(400.0)
        self.run_jobs()
        self.assertEqual(len(self.asked), 1)
        self.now += 25 * 3600
        self.desk.tick(500.0)
        self.run_jobs()
        self.assertEqual(self.asked[1][1], (10,))
        self.s.trophy_on = False
        self.now += 25 * 3600
        self.desk.tick(600.0)
        self.assertIsNone(self.desk._thread)

    def test_a_library_that_does_not_know_the_achievements(self):
        """v3.4.5: they are only counted while the achievements mode runs. Without it the cabinet stayed empty."""
        self.games = [Game(10, "Alpha", 60), Game(20, "Beta", 60), Game(30, "Empty", 5)]
        self.steam[30] = raw(30)
        self.look(False)
        self.assertEqual((self.asked[-1][1], self.desk.cabinet(hidden_games.TOOLS).unlocked, self.desk.view.error), ((10, 20, 30), 3, ""))
        self.now += 25 * 3600
        self.look(False)
        self.assertEqual(len(self.asked), 1)                # no more than before v3.4.5: nothing was played
        self.games[2] = Game(30, "Empty", 65, recent_minutes=60)
        self.steam[30] = raw(30, 1)
        self.look(False)
        self.look(False)
        self.assertEqual([a[1] for a in self.asked[1:]], [(30,)])
        self.assertEqual([n.trophy.name for n in self.desk.cabinet(hidden_games.TOOLS).news], ["T30-0"])

    def test_a_new_game_and_an_old_one_that_turns_up(self):
        self.look()
        self.now += 60
        self.steam |= {50: raw(50, 1), 60: raw(60, 2)}
        self.games += [Game(50, "Bought", 90, recent_minutes=90), Game(60, "Borrowed", 900, recent_minutes=90)]
        self.look()
        self.assertEqual([n.trophy.name for n in self.desk.cabinet(hidden_games.TOOLS).news], ["T50-0"])

    def test_a_game_steam_never_says_anything_about(self):
        """v3.4.5: as soon as only that one was left, the profile counted as private, once an hour."""
        self.games.append(Game(70, "Gone", 5, achievements_unlocked=3, achievements_total=3))
        self.look()
        self.now += 60
        self.look()
        self.assertEqual((self.asked[-1][1], self.desk.view.error, self.desk.view.at), ((70,), "", self.now))
        self.games = [Game(a, f"G{a}", 1, achievements_unlocked=1) for a in (1, 2, 3)]
        self.steam = {a: raw(a, a) for a in (1, 2, 3)}
        self.look()
        self.steam = {}
        self.now += 31 * tr.DAY
        self.look()
        self.assertEqual(self.desk.view.error, tr.PRIVATE)

    def test_an_empty_library_wipes_nothing(self):
        self.look()
        self.games = []
        self.look()
        self.assertEqual((self.desk.view.error, self.desk.cabinet(hidden_games.TOOLS).unlocked), (td.NO_GAMES, 3))

    def test_messages_name_no_hidden_game(self):
        self.s.trophy_tell, self.s.trophy_desktop = "all", True
        self.look()
        self.assertEqual(self.notes, [])
        self.steam = {10: raw(10, 5, 60, 0.0), 20: raw(20, 0.4, 2)}
        self.games = [Game(10, "Alpha", 60, achievements_unlocked=3), Game(20, "Beta", 60, achievements_unlocked=2)]
        self.s.hidden_games, self.s.hide_places = [10], [hidden_games.PHONE]
        self.look(False)
        said = {n[0]: n[2] for n in self.notes}
        self.assertEqual(said["pc"], "T10-2 in Alpha: < 0.1 % of the players have it\nT20-1 in Beta: 2.0 % of the players have it")
        self.assertEqual((said["phone"], said["out"]), ("T20-1 in Beta: 2.0 % of the players have it",) * 2)
        self.assertNotIn("Alpha", " ".join(self.logs))
        self.s.trophy_tell = "own"                          # the achievements mode has finished Beta
        self.notes.clear()
        self.steam[20] = raw(20, 0.4, 2, 1)
        self.games = [self.games[0], Game(20, "Beta", 60, achievements_unlocked=3)]
        self.look(False)
        self.assertEqual(self.notes, [])

    def test_steam_has_had_enough(self):
        self.broken = tr.LIMIT
        self.look()
        self.assertEqual((self.desk.view.error, self.look(), len(self.asked)), (tr.LIMIT, False, 1))
        self.desk.options_changed()
        self.assertFalse(self.look())                       # a changed option does not lift the rest
        self.assertEqual(self.desk.action("trophy_look")["ok"], False)
        self.now, self.broken = NOW + td.REST, None
        self.assertTrue(self.look())
        self.assertEqual(self.desk.view.error, "")

    def test_troubles(self):
        for code in (tr.KEY, tr.NET, tr.CHANGED):
            self.broken = code
            self.look()
            self.assertEqual((self.desk.view.error, self.desk.view.at), (code, 0.0))
        self.broken, self.steam = None, {}
        self.look()
        self.assertEqual(self.desk.view.error, tr.PRIVATE)
        self.s.api_key = " "
        self.look()
        self.assertEqual(self.desk.view.error, td.NO_KEY)
        self.games = None
        self.s.api_key = "SECRETKEY"
        self.look()
        self.assertEqual(self.desk.view.error, td.NO_GAMES)
        self.assertNotIn("SECRETKEY", " ".join(self.logs))
        self.assertNotIn(ME, " ".join(self.logs))

    def test_a_broken_look_keeps_what_was_read(self):
        self.s.trophy_batch = 5
        self.games = [Game(a, f"G{a}", 1, achievements_unlocked=1) for a in range(1, 11)]
        self.steam = {a: raw(a, a) for a in range(1, 11)}
        ask = self.desk._fetch

        def second_fails(*args):
            if self.asked:
                self.broken = tr.NET
            return ask(*args)

        self.desk._fetch = second_fails
        self.look()
        self.assertEqual((self.desk.cabinet(hidden_games.TOOLS).unlocked, self.desk.view.error, self.desk.view.at), (5, tr.NET, 0.0))
        self.broken, self.desk._fetch = None, ask
        self.look()
        self.assertEqual((self.desk.cabinet(hidden_games.TOOLS).unlocked, self.asked[-1][1]), (10, (6, 7, 8, 9, 10)))

    def test_stopping_and_another_account(self):
        gate = threading.Event()
        ask = self.desk._fetch
        self.desk._fetch = lambda *a: gate.wait(20) and ask(*a)
        self.desk.start()
        self.assertTrue(self.desk.running)
        self.desk.stop()
        gate.set()
        self.run_jobs()
        self.assertEqual((self.desk.view.at, self.desk.cabinet(hidden_games.TOOLS).unlocked), (0.0, 0))
        gate.clear()
        self.desk.start()
        old = self.desk._thread
        self.s.steam_id = OTHER
        self.desk.other_account()
        gate.set()
        old.join(20)
        self.desk.wake()
        self.run_jobs()
        self.assertEqual(self.desk.cabinet(hidden_games.TOOLS).unlocked, 0)
        self.assertFalse(any(b.games for b in tr.load(cfg.DATA_DIR / tr.FILE).values()))

    def test_stopped_is_stopped(self):
        """v3.4.5: any changed option began the look again that "Stop everything" had ended."""
        gate, ask = threading.Event(), self.desk._fetch
        self.desk._fetch = lambda *a: gate.wait(20) and ask(*a)
        self.desk.tick(0.0)
        self.desk.start()
        self.desk.stop()
        gate.set()
        self.run_jobs()
        self.desk._fetch = ask
        self.desk.options_changed()
        self.s.trophy_rare = 9.0
        self.desk.options_changed()
        for now in (200.0, 300.0):
            self.desk.tick(now)
            self.assertIsNone(self.desk._thread)
        self.desk.wake(True)
        self.assertIsNone(self.desk._thread)
        self.assertTrue(self.look())                        # by hand at any time

    def test_any_other_setting_changes_nothing(self):
        self.desk.tick(0.0)
        self.broken = tr.NET
        self.look()
        self.desk.options_changed()
        self.assertFalse(self.desk._old())                  # an error still waits its hour
        self.s.api_key = "OTHER"
        self.desk.options_changed()
        self.assertTrue(self.desk._old())
        self.s.steam_id = OTHER
        self.desk.options_changed()
        self.assertFalse(self.desk._loaded)

    def test_the_first_look_keeps_its_distance(self):
        self.s.trophy_rare = 9.0
        self.desk.options_changed()
        self.desk.tick(0.0)
        self.desk.tick(td.FIRST_SECONDS - 1)
        self.assertIsNone(self.desk._thread)

    def test_what_was_read_before_a_stop_is_told(self):
        self.s.trophy_tell, self.s.trophy_batch = "all", 5
        self.games = [Game(a, f"G{a}", 1, achievements_unlocked=1) for a in range(1, 11)]
        self.steam = {a: raw(a, a) for a in range(1, 11)}
        self.look()
        self.games = [Game(a, f"G{a}", 1, achievements_unlocked=2) for a in range(1, 11)]
        self.steam = {a: raw(a, a, 1) for a in range(1, 11)}
        ask = self.desk._fetch

        def stop_at_the_second(*args):
            if len(self.asked) == 3:
                self.desk.stop()
            return ask(*args)

        self.desk._fetch = stop_at_the_second
        self.look()
        self.assertEqual({n[0] for n in self.notes}, {"pc", "phone", "out"})
        self.assertEqual((self.desk.view.error, len(self.desk.cabinet(hidden_games.TOOLS).news)), ("", 5))

    def test_a_stop_while_the_book_is_opened(self):
        self.desk.wake(True)
        self.desk.stop()
        self.run_jobs()
        self.assertEqual((self.desk._loaded, self.asked), (True, []))

    def test_steams_wish_for_a_rest_counts_after_a_stop(self):
        def fetch(*_a):
            self.desk.stop()
            raise tr.TrophyError(tr.LIMIT)
        self.desk._fetch = fetch
        self.look()
        self.assertTrue(self.desk.resting)

    def test_for_the_phone(self):
        first = remote_trophies.answer(self.desk, {"open": "1"})
        self.assertTrue(first["running"])
        self.jobs.pop(0)()
        self.run_jobs()
        self.s.hidden_games, self.s.trophy_secret = [10], False
        got = remote_trophies.answer(self.desk, {})
        self.assertEqual((got["running"], got["unlocked"], got["counts"], got["total"], got["steps"][0]), (False, 1, {"rarest": 1, "games": 1, "news": 0}, 1, {"to": 1.0, "n": 1}))
        self.assertEqual(got["items"][0], {"id": "20/1/0", "appid": 20, "name": "T20-0 · Beta", "title": "T20-0", "game": "Beta", "text": "Hidden achievement", "percent": 0.4})
        self.s.hidden_games = []
        got = remote_trophies.answer(self.desk, {"show": "games", "q": "alp", "own": "1"})
        self.assertEqual([(r["name"], r["unlocked"], r["of"], r["points"], r["rarest"]) for r in got["items"]], [("Alpha", 2, 7, 22, 5.0)])
        self.assertEqual((got["own"], got["left_out"], self.s.trophy_own), (True, 1, False))
        self.assertEqual([r["title"] for r in remote_trophies.answer(self.desk, {"game": "10"})["items"]], ["T10-0", "T10-1"])
        self.assertEqual(remote_trophies.answer(self.desk, {"show": "x", "game": "9" * 5000, "offset": "-3"})["show"], "rarest")
        for text in (ME, "SECRETKEY"):
            self.assertNotIn(text, json.dumps(got))
        self.assertEqual([self.desk.action(a)["ok"] for a in ("trophy_stop", "trophy_x")], [True, False])


class TextTest(unittest.TestCase):
    def test_every_language_says_everything(self):
        self.assertEqual(set(TEXTS), set(LANGUAGE_NAMES))
        fields = re.compile(r"{\w+}")
        for lang, texts in TEXTS.items():
            for key, text in TEXTS["en"].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(texts[key].strip())
                    self.assertEqual(sorted(fields.findall(texts[key])), sorted(fields.findall(text)))

    def test_numbers(self):
        en, de = Translator("en"), Translator("de")
        self.assertEqual([td.percent_text(t, p) for t in (en, de) for p in (12.34, 0)], ["12.3 %", "< 0.1 %", "12,3 %", "< 0,1 %"])
        self.assertEqual((td.count(en, 12345), td.count(de, 12345)), ("12,345", "12.345"))
        self.assertEqual(td.step_names(de), ["bis 1 %", "1 % bis 5 %", "5 % bis 10 %", "10 % bis 25 %", "25 % bis 100 %"])
        self.assertTrue(td.sum_text(de, SimpleNamespace(unlocked=1234, points=5000, games=(1,), perfect=0)).startswith("Achievements: 1.234 · Punkte: 5.000 · Spiele: 1"))


class OldSettingsTest(unittest.TestCase):
    def test_the_steam_check_gets_the_new_question_once(self):
        for data, wanted in (({"sc_probes": ["page", "counts"]}, ["page", "counts", "trophies"]), ({"sc_probes": ["page"]}, ["page"]),
                             ({"sc_probes": ["page", "counts"], "trophy_on": False}, ["page", "counts"]),
                             ({"sc_probes": ["price", "counts"]}, ["price", "dlcs", "players", "counts", "trophies"]), ({"sc_probes": ["price"], "addon_on": True, "players_on": True}, ["price"])):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "config.json"
                path.write_text(json.dumps(data), encoding="utf-8")
                self.assertEqual(cfg.load_settings(path).sc_probes, wanted)


if __name__ == "__main__":
    unittest.main()
