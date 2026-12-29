"""Games that lose their 100 % (v3.2.0): noticed once, never invented, and taken by the achievements mode again."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, folder_merge, folder_move, i18n, outlets, perfect_games as pg, remote_server, scheduler
from steam_idle.headless import Engine, Options
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.perfect_desk import FIRST_SECONDS, RETRY, PerfectDesk, message

texts = i18n.area("perfect")

ME = "76561197960287930"
NOW = 1_798_000_000.0
NAMES = {1: "Alpha", 2: "Beta", 3: "Gamma"}
OPTS = pg.options_from({})


def book(**perfect: int) -> pg.Book:
    return pg.Book(NOW - pg.DAY, {int(k[1:]): v for k, v in perfect.items()})


def look(b: pg.Book, found: dict, now: float = NOW, ticked=()) -> list:
    return [(r.appid, "back" if r.back else r.kind) for r in b.look(found, NAMES, ticked, now)]


class RulesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.addCleanup(pg.set_held, None, OPTS)

    def test_first_look_only_takes_note(self) -> None:
        b = pg.Book()
        self.assertEqual(look(b, {1: (10, 10), 2: (3, 9), 3: (0, 5)}, ticked={2, 3}), [])
        self.assertEqual((b.perfect, [(r.appid, r.kind, r.missing) for r in b.rows()]), ({1: 10}, [(2, pg.OLD, 6)]))
        self.assertEqual(b.due(OPTS, NOW), [])          # nobody asked for the old ones

    def test_new_achievements_are_news_once(self) -> None:
        b = book(a1=10)
        self.assertEqual(look(b, {1: (10, 14)}), [(1, "new")])
        self.assertEqual(look(b, {1: (10, 14)}, NOW + 9), [])
        self.assertEqual(look(b, {1: (12, 14)}, NOW + 10), [])
        self.assertEqual((b.lost[1].before, b.lost[1].missing, b.lost[1].at), (10, 2, NOW))
        self.assertEqual(look(b, {1: (12, 20)}, NOW + 11), [(1, "new")])     # one more update of the game
        self.assertEqual(look(b, {1: (20, 20)}, NOW + 12), [(1, "back")])
        self.assertEqual(look(b, {1: (20, 20)}, NOW + 13), [])
        self.assertEqual(look(b, {1: (20, 21)}, NOW + 14), [(1, "new")])
        self.assertEqual(b.lost[1].before, 20)

    def test_a_reset_has_to_be_said_twice(self) -> None:
        b = book(a1=10)
        self.assertEqual(look(b, {1: (4, 10)}), [])
        self.assertEqual(look(b, {1: (10, 10)}), [])        # only a hiccup
        self.assertEqual(look(b, {1: (4, 10)}), [])
        self.assertEqual(look(b, {1: (4, 10)}), [(1, "gone")])

    def test_nothing_unlocked_is_never_believed(self) -> None:
        b = book(a1=10)
        for _ in range(4):
            self.assertEqual(look(b, {1: (0, 10)}), [])
            self.assertEqual(look(b, {1: (0, 12), 2: (0, 0)}), [])
        self.assertEqual((b.perfect, b.lost), ({1: 10}, {}))

    def test_locked_by_hand_is_no_loss(self) -> None:
        b = book(a1=10, a2=5)
        self.assertTrue(b.own_doing(1, 3, 10))
        self.assertFalse(b.own_doing(2, 5, 8))              # that was the developer
        self.assertEqual(look(b, {1: (3, 10), 2: (5, 8)}), [(2, "new")])

    def test_when_the_mode_takes_them(self) -> None:
        b = book(a1=10)
        look(b, {1: (10, 14)})
        wait = pg.options_from({"perfect_again": "wait", "perfect_wait_days": 3})
        hand = pg.options_from({"perfect_again": "hand"})
        self.assertEqual((b.due(OPTS, NOW), b.due(wait, NOW + 2.9 * pg.DAY), b.due(wait, NOW + 3 * pg.DAY), b.due(hand, NOW + 99 * pg.DAY)),
                         ([1], [], [1], []))
        game = Game(1, "Alpha", 60, achievements_unlocked=10, achievements_total=14)
        for opts, held in ((OPTS, False), (wait, True), (hand, True)):
            pg.set_held(b, opts)
            self.assertEqual(pg.held(game), held)
            todo = scheduler.select_achievement_games([game], set(), cfg.Settings()).todo
            self.assertEqual([g.appid for g in todo], [] if held else [1])
        b.lost[1].free = NOW
        pg.set_held(b, hand)
        self.assertFalse(pg.held(game))

    def test_what_is_worth_a_message(self) -> None:
        b = book(a1=10, a2=10)
        news = b.look({1: (10, 11), 2: (10, 30)}, NAMES, (), NOW)
        self.assertEqual([r.appid for r in pg.worth_telling(pg.options_from({"perfect_min": 5}), news)], [2])
        b.lost[2].muted = True
        self.assertEqual([r.appid for r in pg.worth_telling(OPTS, news)], [1])
        back = b.look({1: (11, 11)}, NAMES, (), NOW)
        self.assertEqual(pg.worth_telling(OPTS, back), [])
        self.assertEqual(len(pg.worth_telling(pg.options_from({"perfect_tell": ["back"]}), back)), 1)

    def test_forgets_what_is_done(self) -> None:
        b = book(a1=10, a2=10)
        look(b, {1: (10, 11), 2: (10, 11)})
        look(b, {1: (11, 11)}, NOW + 1)
        b.forget(0, NOW + 9999 * pg.DAY)
        self.assertEqual(set(b.lost), {1, 2})
        b.forget(30, NOW + 31 * pg.DAY)
        self.assertEqual(set(b.lost), {2})

    def test_options(self) -> None:
        self.assertEqual(pg.options_from(cfg.Settings()), OPTS)
        bad = pg.options_from({"perfect_on": 1, "perfect_hours": 0, "perfect_min": "x", "perfect_again": "now", "perfect_tell": "new"})
        self.assertEqual((bad["perfect_on"], bad["perfect_hours"], bad["perfect_min"], bad["perfect_again"], bad["perfect_tell"]),
                         (True, 1, 1, "run", ["new", "gone"]))

    def test_the_file(self) -> None:
        b = book(a1=10, a2=7)
        look(b, {1: (10, 14), 2: (3, 7)})
        again = pg.Book.read(json.loads(json.dumps(b.to_dict())))
        self.assertEqual((again.perfect, again.lost, again.doubt), (b.perfect, b.lost, b.doubt))
        for raw in (None, [], {"perfect": 3, "lost": [1, {"appid": True}, {"appid": 5, "kind": "x"}], "doubt": "a", "good": "x"}):
            self.assertEqual(pg.Book.read(raw).lost, {})
        self.assertTrue(folder_move._DATA_FILE.fullmatch(pg.FILE))

    def test_two_folders_become_one(self) -> None:
        a, b = book(a1=10), book(a1=12, a2=5)
        look(a, {1: (10, 14)})
        b.good = NOW + 5
        b.lost[1] = pg.Lost(1, "Alpha", pg.NEW, 12, 14, 12, NOW, muted=True)
        both = folder_merge.merge_json(pg.FILE, pg.books_to({ME: a, "1": a}), pg.books_to({ME: b}), True)
        merged = pg.books_from(both)
        self.assertEqual(set(merged), {ME, "1"})
        self.assertEqual((merged[ME].perfect, merged[ME].lost[1].before, merged[ME].lost[1].muted), ({1: 12, 2: 5}, 12, True))

    def test_texts(self) -> None:
        self.assertEqual(set(texts.TEXTS), set(i18n.TEXTS))
        b = book(a1=10, a2=10, a3=10)
        b.doubt = {2}
        news = b.look({1: (10, 14), 2: (4, 10)}, NAMES, (), NOW)
        for lang in texts.TEXTS:
            text = message(Translator(lang), news)
            self.assertIn("Alpha", text)
            self.assertNotIn("{", text, lang)
        self.assertEqual(message(Translator("de"), news[:1]), "Alpha: +4 Achievements, jetzt 10 von 14")
        self.assertIn("perfect", outlets.DEFAULT_KINDS)


class DeskTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        patch = mock.patch.object(cfg, "DATA_DIR", Path(folder.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.addCleanup(pg.set_held, None, OPTS)
        self.settings = cfg.Settings(steam_id=ME, api_key="k", language="de")
        self.now, self.said, self.freed, self.steam = NOW, [], [], {1: (10, 10), 2: (5, 9)}
        self.games = [Game(1, "Alpha", 60), Game(2, "Beta", 60), Game(3, "Gamma", 60, kind="family")]
        self.asked: list = []
        self.desk = self.make()

    def make(self) -> PerfectDesk:
        def note(kind):
            return lambda *a: self.said.append((kind, *a))

        def ask(_s, ids):
            self.asked.append(ids)
            if isinstance(self.steam, Exception):
                raise self.steam
            return self.steam

        self.queue: list = []
        return PerfectDesk(
            lambda: self.settings, lambda: Translator("de"), games=lambda: self.games, ticked=lambda: {2}, again=self.freed.append,
            log=note("log"), post=self.queue.append, changed=lambda: None, desktop=note("desktop"), phone=note("phone"), out=note("out"),
            ask=ask, owner=lambda _s: ME, clock=lambda: self.now)

    def run_thread(self, start) -> None:
        with mock.patch("threading.Thread") as thread:
            start()
            if thread.called:
                thread.call_args.kwargs["target"]()
        while self.queue:
            self.queue.pop(0)()

    def look(self, hours: float = 13) -> list[str]:
        self.now, self.said = self.now + hours * 3600, []
        for _ in range(3):          # whose library is it, then the look
            self.desk._next = 0.0
            self.run_thread(lambda: self.desk.tick(FIRST_SECONDS))
        return [kind for kind, *_ in self.said]

    def test_news(self) -> None:
        self.assertEqual(self.look(), [])
        self.assertEqual(self.asked, [[1, 2]])              # not the borrowed one
        self.assertEqual((self.desk.view.perfect, [r.kind for r in self.desk.view.rows]), (1, ["old"]))
        self.assertEqual(self.look(1), [])
        self.assertEqual(len(self.asked), 1)                # not due yet
        self.steam = {1: (10, 14), 2: (5, 9)}
        self.assertEqual(self.look(), ["log", "desktop", "phone", "out"])
        self.assertIn("Alpha: +4", self.said[2][2])
        self.assertNotIn("Alpha", self.said[2][3])          # for a foreign ntfy server
        self.assertEqual(self.freed, [{1: (10, 14)}])
        self.desk = self.make()                             # a restart
        self.assertEqual(self.look(), [])
        self.assertEqual((self.desk.view.perfect, self.desk.view.open, len(self.freed)), (0, 2, 1))

    def test_waiting_and_by_hand(self) -> None:
        self.settings.perfect_again, self.settings.perfect_wait_days = "wait", 2
        self.look()
        self.steam = {1: (10, 14), 2: (5, 9)}
        self.look()
        self.assertEqual(self.freed, [])
        self.look(47)
        self.assertEqual(self.freed, [])
        self.look(2)
        self.assertEqual(self.freed, [{1: (10, 14)}])
        self.assertEqual(self.desk.unlock_again(), 2)       # the old one too, the person said so
        self.assertEqual(self.freed[-1], {1: (10, 14), 2: (5, 9)})

    def test_steam_says_nothing(self) -> None:
        self.look()
        kept = (cfg.DATA_DIR / pg.FILE).read_bytes()
        for answer, error in ((OSError("x"), "net"), ({1: (0, 10), 2: (0, 9)}, "hidden")):
            self.steam = answer
            self.assertEqual(self.look(), ["log"])
            self.assertEqual(self.desk.view.error, error)
        self.assertEqual((cfg.DATA_DIR / pg.FILE).read_bytes(), kept)
        self.steam = {1: (10, 10)}
        self.look(1)                                        # an error is asked again sooner
        self.assertEqual(self.desk.view.error, "")

    def test_a_look_that_was_stopped_comes_again_soon(self) -> None:
        """v3.3.2: "Stop everything" in the middle of a look."""
        self.look()
        self.now += 13 * 3600
        for by_hand in (False, True):
            asked, self.desk._next = len(self.asked), 0.0

            def begin() -> None:
                self.desk.start() if by_hand else self.desk.tick(FIRST_SECONDS)
                self.desk.stop()

            self.run_thread(begin)
            self.assertEqual(len(self.asked), asked + 1)
        self.look(0)
        self.assertEqual(len(self.asked), 3, "not at once")
        self.look(RETRY / 3600 + 0.1)
        self.assertEqual(len(self.asked), 4)
        self.look(RETRY / 3600 + 0.1)
        self.assertEqual(len(self.asked), 4, "a whole look counts for the chosen hours")

    def test_switched_off(self) -> None:
        self.settings.perfect_on = False
        self.look()
        self.assertEqual(self.asked, [])
        self.assertIsNone(self.desk.for_phone())
        self.run_thread(self.desk.start)
        self.assertEqual(len(self.asked), 1)
        self.assertIsNotNone(self.desk.for_phone())

    def test_another_account_has_its_own_list(self) -> None:
        self.look()
        self.settings.steam_id = "76561197960287931"
        self.desk.options_changed()
        self.assertEqual(self.desk.view.rows, ())

    def test_a_hidden_game_is_neither_shown_nor_unlocked_with_all(self) -> None:
        self.look()
        self.steam = {1: (10, 14), 2: (5, 9)}
        self.settings.perfect_again, self.settings.hidden_games = "hand", [1]
        self.look()
        block = self.desk.for_phone()
        assert block is not None
        self.assertEqual(([g["appid"] for g in block["games"]], block["open"]), ([2], 1))
        self.assertTrue(self.desk.action("perfect_again", {"confirm": True})["ok"])
        self.assertEqual(self.freed, [{2: (5, 9)}])

    def test_the_phone(self) -> None:
        self.look()
        self.steam = {1: (10, 14), 2: (5, 9)}
        self.look()
        block = self.desk.for_phone()
        assert block is not None
        json.dumps(block)
        self.assertEqual([(g["appid"], g["kind"], g["unlocked"], g["total"]) for g in block["games"]], [(1, "new", 10, 14), (2, "old", 5, 9)])
        act = self.desk.action
        self.assertFalse(act("perfect_again", {"appid": 2})["ok"])          # needs a yes
        self.assertTrue(act("perfect_again", {"appid": 2, "confirm": True})["ok"])
        self.assertFalse(act("perfect_again", {"appid": 77, "confirm": True})["ok"])
        self.assertTrue(act("perfect_mute", {"appid": 1, "value": True})["ok"])
        self.assertTrue(self.desk.view.rows[0].muted)
        for body in ({}, {"appid": "1"}, {"appid": True}):
            self.assertFalse(act("perfect_mute", body)["ok"])
        self.assertFalse(act("perfect_dance", {"appid": 1})["ok"])
        self.assertLessEqual({"action:perfect_look", "action:perfect_again", "action:perfect_mute"}, set(remote_server.CAPABILITIES))


class EngineTest(unittest.TestCase):
    def test_a_ticked_game_is_taken_again(self) -> None:
        """Once in the list of finished games, a game was never looked at again; that was the gap."""
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(folder.name))
        engine = Engine(Options(modes=()), echo=lambda _line: None)
        engine.games = [Game(1, "Alpha", 60, achievements_unlocked=10, achievements_total=10)]
        engine.ach_done = {1, 5}
        engine.perfect_back({1: (10, 14)})
        self.assertEqual((engine.ach_done, engine.games[0].achievements_total), ({5}, 14))
        self.assertEqual(cfg.load_done(cfg.ACHIEVEMENTS_DONE_FILE), {5})
        todo = scheduler.select_achievement_games(engine.games, engine.ach_done, engine.settings).todo
        self.assertEqual([g.appid for g in todo], [1])


if __name__ == "__main__":
    unittest.main()
