"""v3.3.1: the card watch looks for open cards by itself and starts the run."""
from __future__ import annotations

import datetime as dt
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import card_farming as cf, card_watch as cw, config as cfg, engine_extras as ee, folder_merge, folder_move, outlets, refund_guard, remote_settings
from steam_idle.i18n import TEXTS
from test_engine_extras import FakeEngine as Plain, FakeJob

A = "76561198000000001"


def game(appid: int, drops: int) -> cf.CardGame:
    return cf.CardGame(appid, f"Game {appid}", drops, 9.0)


class BookTest(unittest.TestCase):
    def test_first_look_is_only_a_start(self) -> None:
        b = cw.Book()
        b.take([game(1, 3), game(2, 0)], 100)
        self.assertEqual((b.open, b.due(cw.NEW), b.due(cw.ALL)), ({1: 3}, {}, {1: 3}))
        b.take([game(1, 2), game(3, 4)], 200)            # one card has come, another game is new
        self.assertEqual((b.due(cw.NEW), b.due(cw.ALL)), ({3: 4}, {1: 2, 3: 4}))
        b.take([game(1, 2), game(3, 1)], 300)
        self.assertEqual(b.due(cw.NEW), {3: 1}, "still not finished")
        b.take([game(1, 5)], 400)                         # more cards for an old game, the other one is done
        self.assertEqual(b.due(cw.NEW), {1: 5})

    def test_stopped_by_hand_rests_until_more_comes(self) -> None:
        b = cw.Book()
        b.take([game(1, 3), game(2, 5)], 100)
        b.rest()
        self.assertEqual(b.due(cw.ALL), {})
        b.take([game(1, 3), game(2, 2)], 200)             # played by the person themselves
        self.assertEqual(b.due(cw.ALL), {})
        b.take([game(1, 3), game(2, 4)], 300)             # fewer than at the stop, but more than last time
        self.assertEqual((b.due(cw.ALL), b.due(cw.NEW)), ({2: 4}, {2: 4}))

    def test_file_survives_rubbish(self) -> None:
        b = cw.Book()
        b.take([game(1, 3)], 100)
        b.rest()
        b.told = {1: 3}
        again = cw.books_from(json.loads(json.dumps(cw.books_to({A: b}))))
        self.assertEqual(again, {A: b})
        for raw in (None, [], {"accounts": []}, {"accounts": {"x": {}, A: 5}}):
            self.assertIn(cw.books_from(raw), ({}, {A: cw.Book()}))
        odd = cw.Book.read({"good": True, "open": {"1": "3", "x": 2, "4": True, "5": 6}, "fresh": ["1", 5, True], "rested": []})
        self.assertEqual(odd, cw.Book(0.0, {5: 6}, {5}))

    def test_folders_become_one(self) -> None:
        old, new = cw.Book(100, {1: 1}), cw.Book(200, {2: 2})
        for a, b in ((old, new), (new, old)):
            out = cw.books_from(folder_merge.merge_json(cw.FILE, cw.books_to({A: a}), cw.books_to({A: b, "7": old}), True))
            self.assertEqual(out, {A: new, "7": old})
        self.assertIn(cw.FILE[:-5], folder_move._DATA_JSON)

    def test_options_are_repaired(self) -> None:
        usual = cw.options_from({})
        self.assertFalse(usual["cw_on"], "off until somebody wants it")
        self.assertEqual({k: getattr(cfg.Settings(), k) for k in usual}, usual)
        bad = cw.options_from({"cw_on": "yes", "cw_hours": 0, "cw_min": "x", "cw_do": "buy", "cw_which": None, "cw_busy": 3})
        self.assertEqual(bad, {**usual, "cw_hours": 1})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"cw_hours": 999, "cw_which": "new", "cw_do": "x"}), encoding="utf-8")
            s = cfg.load_settings(path)
        self.assertEqual((s.cw_hours, s.cw_which, s.cw_do), (168, "new", "start"))


class FakeEngine(Plain):
    boom_phase = ""

    def __init__(self, settings: cfg.Settings) -> None:
        self.net, self.outlets, self.stopped = SimpleNamespace(offline=False), mock.Mock(), set()
        super().__init__(settings)
        self._holds = lambda part: part in self.stopped       # type: ignore[method-assign]


class WatchTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.s = cfg.Settings(language="en", free_sessionid="sid", free_steam_login_secure=A + "%7C%7Ctoken", cards_mode="all", steam_id=A,
                              wishlist_check_hours=0, cw_on=True)
        self.cards: list | None = [game(10, 3), game(20, 1)]
        self.asked = 0
        for where, name, value in ((cfg, "DATA_DIR", root), (cfg, "CACHE_DIR", root), (ee, "Job", FakeJob), (cf, "fetch_card_games", self.page),
                                   (cf, "fetch_game", lambda *_a: None), (ee, "find_steam_folder", lambda _p: None)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(refund_guard.set_held, {})
        self.now = time.time()
        self.e = FakeEngine(self.s)
        self.e.card_watch._clock = lambda: self.now

    def page(self, *_a) -> list | None:
        self.asked += 1
        if isinstance(self.cards, Exception):
            raise self.cards
        return self.cards

    def tick(self) -> None:
        """One turn of the watch, and everything it has started comes to an end."""
        self.e._watch_cards()
        self.assertTrue(self.e.until(lambda: not self.e._card_loading and not self.e.jobs))

    def end(self) -> None:
        self.assertTrue(self.e.until(lambda: ee.CARDS not in self.e.runners))

    def runs(self, appids: set[int]) -> None:
        self.assertTrue(self.e.until(lambda: self.e.card_status().running == appids), self.e.card_status().running)

    def test_looks_starts_and_ends(self) -> None:
        self.tick()
        self.assertEqual((self.asked, len(self.e.runners)), (1, 0))
        self.assertIn("Game 10 (3)", self.e.notes[0][0])
        self.assertNotIn("Game 10", self.e.notes[0][1], "a foreign push server gets no names")
        self.assertEqual(self.e.outlets.send.call_args[0][0], "cards")
        self.assertEqual([k for k, _d in self.e.events if k == "event_note"], ["event_note"])
        self.tick()
        self.runs({10, 20})
        self.cards = [game(10, 0), game(20, 0)]
        self.e.runners[ee.CARDS].farmer.new_round()
        self.end()
        asked = self.asked
        self.tick()
        self.assertEqual((self.asked, len(self.e.runners), len([n for n in self.e.notes if "Game 10 (3)" in n[0]])), (asked, 0, 1))
        self.now += 13 * 3600
        self.tick()
        self.assertEqual(self.asked, asked + 1, "the next look comes after the chosen hours")

    def test_off_does_nothing_and_writes_nothing(self) -> None:
        self.s.cw_on = False
        self.tick()
        self.assertEqual((self.asked, self.e.card_watch_text(), self.e.card_block()["watch"]["on"]), (0, "", False))
        self.e.load_cards()                                # the button works all the same
        self.tick()
        self.assertEqual((self.asked, self.e.card_status().drops, self.e.notes), (1, 4, []))
        self.assertFalse((cfg.DATA_DIR / cw.FILE).exists())

    def test_only_tells(self) -> None:
        self.s.cw_do = cw.TELL
        self.tick()
        self.tick()
        self.assertFalse(self.e.runners)
        self.assertEqual(len(self.e.notes), 1)
        self.s.cw_desktop = self.s.cw_phone = False
        self.cards, self.now = [*self.cards, game(30, 2)], self.now + 13 * 3600
        self.tick()
        self.assertEqual(len(self.e.notes), 1)
        self.assertIn("Game 30 (2)", self.e.outlets.send.call_args[0][2])
        self.assertNotIn("Game 10", self.e.outlets.send.call_args[0][2], "told once")

    def test_stop_by_hand_is_respected(self) -> None:
        self.tick()
        self.tick()
        self.runs({10, 20})
        self.e.stop_cards_by_hand()
        self.end()
        self.now += 13 * 3600
        for _ in range(3):
            self.tick()
        self.assertFalse(self.e.runners)
        self.assertIn(TEXTS["en"]["cw_why_stopped"], self.e.card_watch_text())
        self.cards = [*self.cards, game(30, 2)]
        self.now += 13 * 3600
        self.tick()
        self.tick()
        self.runs({10, 20, 30})                            # something new: the run takes everything again
        self.e.stop_cards()                                # the schedule stops it: no reason to rest
        self.end()
        self.tick()
        self.assertTrue(self.e.runners)
        self.e.stop_cards_by_hand()
        self.end()
        self.e.card_watch.by_hand()
        self.assertTrue(self.e.card_watch.due())

    def test_only_new_cards(self) -> None:
        self.s.cw_which, self.s.cw_only = cw.NEW, True
        self.tick()
        self.tick()
        self.assertFalse(self.e.runners)
        self.assertEqual(self.e.notes, [])
        self.assertIn(TEXTS["en"]["cw_none_new"], self.e.card_watch_text())
        self.cards, self.now = [*self.cards, game(30, 2)], self.now + 13 * 3600
        self.tick()
        self.tick()
        self.runs({30})
        self.cards = [game(10, 3), game(20, 1), game(30, 0)]
        self.e.runners[ee.CARDS].farmer.new_round()
        self.end()
        self.assertEqual({g.appid for g in self.e.card_status().games}, {10, 20}, "the window still knows the others")

    def test_refund_minimum_schedule_and_other_runs(self) -> None:
        refund_guard.set_held({10: time.time() + 9999, 20: time.time() + 9999})
        self.tick()
        self.tick()
        self.assertFalse(self.e.runners)
        self.assertEqual(self.e.card_block()["watch"]["why"], cw.REFUND)
        refund_guard.set_held({10: time.time() + 9999})
        self.s.cw_min = 2
        self.assertEqual(self.e.card_block()["watch"]["why"], cw.FEW)
        self.s.cw_min = 1
        self.s.schedule_enabled = True
        self.s.schedule_rules = [{"enabled": True, "action": "block", "modes": ["cards"], "days": list(range(7)), "start": "00:00", "end": "24:00"}]
        if not ee.schedule.is_allowed(ee.schedule.normalize_rules(self.s.schedule_rules), "cards", dt.datetime.now()):
            self.assertEqual(self.e.card_block()["watch"]["why"], cw.SCHEDULE)
            self.tick()
            self.assertFalse(self.e.runners)
        self.s.schedule_enabled = False
        self.s.cw_busy, self.e.runners["playtime"] = cw.WAIT, SimpleNamespace(resume=lambda: None, pause=lambda: None)
        self.assertEqual(self.e.card_block()["watch"]["why"], cw.PLAY)
        self.tick()
        self.assertNotIn(ee.CARDS, self.e.runners)
        self.s.cw_busy = cw.NOW
        self.tick()
        self.runs({20})                                    # not the one that can still be returned
        self.s.cw_refund = False
        self.e.runners[ee.CARDS].farmer.new_round()
        self.runs({10, 20})
        self.e.stop_cards()
        self.end()

    def test_errors_do_not_make_a_loop(self) -> None:
        self.cards = OSError("no net")                     # type: ignore[assignment]
        self.tick()
        self.tick()
        self.assertEqual(self.asked, 1)
        self.assertIn("no net", self.e.card_watch_text())
        self.now += cw.RETRY + 1
        self.cards = None                                  # signed out
        self.tick()
        self.assertEqual(self.asked, 2)
        self.cards, self.now = [game(10, 1)], self.now + cw.RETRY + 1
        self.tick()
        self.cards = None
        self.tick()                                        # the run finds no login and ends
        self.end()
        asked = self.asked
        self.tick()
        self.assertEqual((self.asked, len(self.e.runners)), (asked, 0), "not again at once")
        self.now += cw.AGAIN + 1
        self.cards = [game(10, 1)]
        self.tick()
        self.assertTrue(self.e.runners)
        self.e.stop_cards()
        self.end()

    def test_rests_while_everything_is_stopped_or_offline(self) -> None:
        self.e.stopped = {ee.CARDS}
        self.tick()
        self.e.stopped, self.e.net.offline = set(), True
        self.tick()
        self.assertEqual(self.asked, 0)
        self.e.net.offline = False
        self.s.free_sessionid = ""
        self.tick()
        self.tick()
        self.assertEqual(self.asked, 0)
        self.assertIn("sessionid", self.e.card_watch_text())
        self.s.free_sessionid = "sid"
        self.e._extras_options({"free_sessionid"})
        self.tick()
        self.assertEqual(self.asked, 1, "a new login is tried at once")

    def test_hidden_and_excluded_games(self) -> None:
        self.s.excluded, self.s.hidden_games = [20], [10]
        self.tick()
        self.assertEqual(self.e.notes, [], "no message names a hidden game")
        self.assertEqual(self.e.card_watch.due(), {10: 3})
        self.s.hide_alone = True
        self.assertEqual(self.e.card_watch.due(), {})

    def test_every_account_has_its_own_book(self) -> None:
        self.s.cw_which = cw.NEW
        self.tick()
        self.s.free_steam_login_secure = "76561198000000002%7C%7Ctoken"
        self.e.card_watch.options_changed()
        self.cards = [game(50, 9)]
        self.tick()
        self.assertEqual(self.e.card_watch.due(), {}, "the first look at this account")
        self.assertEqual(set(cw.books_from(json.loads((cfg.DATA_DIR / cw.FILE).read_text(encoding="utf-8")))), {A, "76561198000000002"})

    def test_the_first_minutes_belong_to_others(self) -> None:
        self.e._extras_tick(1000.0)
        self.assertEqual(self.asked, 0)
        self.e._extras_tick(1000.0 + cw.FIRST_SECONDS)
        self.assertTrue(self.e.until(lambda: self.asked == 1))

    # -- v3.3.2 --------------------------------------------------------------------------------------
    def started(self) -> ee.CardRun:
        self.tick()
        self.tick()
        self.assertTrue(self.e.until(lambda: self.e.card_status().running))
        return self.e.runners[ee.CARDS]

    def test_a_page_on_its_way_does_not_undo_the_stop(self) -> None:
        run = self.started()
        self.cards, hold = [*self.cards, game(30, 2)], threading.Event()
        page = self.page

        def slow(*a) -> list | None:
            hold.wait(5)
            return page(*a)

        with mock.patch.object(cf, "fetch_card_games", slow):
            run.farmer.new_round()
            time.sleep(1.2)                                # the look has begun
            self.e.stop_cards_by_hand()
            hold.set()
            self.end()
        self.tick()
        self.assertFalse(self.e.runners, "Game 30 came with a page asked for before the stop")

    def test_switched_on_while_a_run_by_hand_is_going(self) -> None:
        self.s.cw_on = False
        self.e.start_cards()
        self.runs({10, 20})
        self.s.cw_on = True
        self.e.stop_cards_by_hand()
        self.end()
        self.tick()
        self.tick()
        self.assertFalse(self.e.runners)

    def test_all_done_is_only_said_when_it_is_true(self) -> None:
        refund_guard.set_held({10: time.time() + 9999})
        run = self.started()
        self.cards = [game(10, 3), game(20, 0)]
        run.farmer.new_round()
        self.end()
        said = "\n".join(self.e.lines)
        self.assertNotIn(TEXTS["en"]["cards_all_done"], said)
        self.assertIn("Card watch: Games: 1 · cards still to come: 3 · " + TEXTS["en"]["cw_why_refund"], said)
        self.s.cw_refund = False
        run = self.started()
        self.cards = [game(10, 0)]
        run.farmer.new_round()
        self.end()
        self.assertIn(TEXTS["en"]["cards_all_done"], "\n".join(self.e.lines))

    def test_a_page_of_the_account_before_is_thrown_away(self) -> None:
        self.e._watch_cards()                              # asks for the page of A
        self.s.free_steam_login_secure = "76561198000000002%7C%7Ctoken"
        self.assertTrue(self.e.until(lambda: not self.e._card_loading and not self.e.jobs))
        self.assertEqual((self.e.card_watch.due(), self.e.card_status().games), ({}, ()))
        self.e.card_watch.take(self.cards or [], A)
        self.assertEqual(self.e.card_watch.due(), {})

    def test_everywhere(self) -> None:
        self.assertEqual(remote_settings.BUTTONS["card_watch"], ("gw_look",))
        self.assertIn("cards", outlets.DEFAULT_KINDS)
        self.assertEqual({w for w in cw.WHY if "cw_why_" + w not in TEXTS["hi"]}, set())


if __name__ == "__main__":
    unittest.main()
