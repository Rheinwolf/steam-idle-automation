"""The background round of "Buy missing cards" (v3.9.8): every set gets its price, whoever clicks goes first, nothing is asked twice. Never asks Steam."""
from __future__ import annotations

import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, card_buy as cb, card_farming as cf, card_round as cr, config as cfg, market as mk

ME = "76561198000000001"
CARDS = [cf.SetCard("A", 1), cf.SetCard("B", 0)]


class Many:
    """Steam with so many games of two cards each."""
    steamid = ME

    def __init__(self, count: int) -> None:
        self.asked: list[str] = []
        self.badge_list = [mk.Badge(100 + i, f"Game {i:03}", False, 0, 1, 2) for i in range(count)]
        self.fail: dict[str, Exception] = {}
        self.before = lambda _what: None

    def _ask(self, what: str) -> None:
        self.asked.append(what)
        self.before(what)
        if what in self.fail:
            raise self.fail[what]

    def badges(self, pause=None):
        self._ask("badges")
        return list(self.badge_list)

    def set_page(self, badge):
        self._ask(badge.key)
        return CARDS, (mk.card_hash_names(badge.appid, "B", False)[0],), 0

    def offers(self, name):
        self._ask(name)
        return cb.Offers(((10, 99),), 3)

    def pages(self) -> list[str]:
        return [a for a in self.asked if a.isdigit()]


class RoundTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.path, self.steam, self.now = Path(tmp.name) / cb.DOC_FILE, Many(25), 1_000_000.0
        self.s = cfg.Settings(buy_pause=1, buy_goal="level")
        self.desk = self.open()

    def open(self) -> cb.Desk:
        desk = cb.Desk(self.path, self.steam, lambda: self.s, lambda: [], lambda: self.now)
        desk._pause = lambda seconds: None                                          # type: ignore[method-assign]
        self.waits: list[float] = []

        def pause(seconds: float = 0.0) -> None:
            self.waits.append(max(seconds, desk.options["buy_all_pause"]))
            self.now += self.waits[-1]
            if desk.round._halt.is_set():
                raise cr.Stopped
        desk.round._pause = pause                                                   # type: ignore[method-assign]
        self.addCleanup(desk.round.close)
        return desk

    def badges(self) -> None:
        self.assertTrue(self.desk.load())
        self.desk.join()

    def go(self, block: str = "") -> dict:
        self.desk.round.tick(block)
        self.desk.round.join()
        return self.info()

    def info(self) -> dict:
        return self.desk.round.info(self.desk.rows())

    def test_nobody_who_never_opened_the_list_is_asked_for(self):
        self.assertEqual((self.go()["state"], self.steam.asked), (cr.NEVER, []))

    def test_it_reads_all_levels_also_when_the_list_only_finishes_sets(self):
        self.s.buy_goal = "set"
        self.badges()
        self.assertEqual(self.info()["left"], 12)
        self.assertEqual((self.go()["done"], len(self.desk.rows())), (25, 25))
        self.assertTrue(all(r.ready for r in self.desk.rows(goal="level")))

    def test_every_set_gets_its_price_and_not_only_ten(self):
        self.badges()
        self.assertEqual(self.info()["left"], 12)       # 25 sets, a page and two cards each, nine seconds: 11.25 minutes
        got = self.go()
        self.assertEqual((got["state"], got["done"], got["total"], got["left"]), (cr.DONE, 25, 25, 0))
        self.assertEqual(self.steam.pages(), [str(100 + i) for i in range(25)])
        self.assertEqual(set(self.waits), {8})
        asked = len(self.steam.asked)
        self.now += 61
        self.go()
        self.assertEqual(len(self.steam.asked), asked, "nothing is asked twice")

    def test_a_restart_goes_on_where_it_ended(self):
        self.badges()
        self.steam.before = lambda _what: self.desk.round.halt() if len(self.steam.pages()) == 11 else None
        self.go()
        self.desk.round.close()
        seen = self.steam.pages()
        self.steam.before = lambda _what: None
        self.desk = self.open()
        self.assertEqual(self.go()["done"], 25)
        again = self.steam.pages()[len(seen):]
        self.assertEqual(again, [str(k) for k in range(111, 125)] if seen[-1] != again[0] else [str(k) for k in range(110, 125)])

    def test_old_prices_stay_to_be_seen_but_are_never_bought_by(self):
        self.badges()
        self.go()
        self.now += 7 * 3600
        row = self.desk.answer({})["items"][0]
        self.assertEqual((row["cost"], row["current"], row["failed"]), (90, False, False))
        self.assertTrue(0 < row["at"] < self.now - 6 * 3600)
        cart = self.desk.change({"do": "cart", "keys": [row["key"]]})
        self.assertEqual((cart["ready"], cart["missing"], cart["pages"]), (False, [row["key"]], []))

    def test_old_ones_are_read_again_the_oldest_first(self):
        self.badges()
        self.go()
        del self.steam.asked[:]
        self.now = min(s.time for s in self.desk.book.sets.values()) + 7 * 86400 + 200
        self.steam.before = lambda _what: self.desk.round.halt() if len(self.steam.pages()) == 3 else None
        self.go()
        self.assertEqual((self.steam.asked[0], self.steam.pages()), ("badges", ["100", "101", "102"]))
        self.assertEqual(self.info()["done"], 25, "the old price stays until the new one is there")

    def test_a_click_goes_first_and_the_round_goes_on_later(self):
        self.badges()
        inside, free = threading.Event(), threading.Event()

        def hold(what: str) -> None:
            if what == "103":
                inside.set()
                free.wait(5)
        self.steam.before = hold
        self.desk.round.tick()
        self.assertTrue(inside.wait(5))
        self.assertTrue(self.desk.round.running)
        self.assertTrue(self.desk.ask_prices(["120"]))
        self.desk.round.tick()
        self.assertEqual((self.desk.round.state, self.desk.round.why), (cr.WAIT, cr.BUSY))
        free.set()
        self.desk.join()
        self.assertTrue(self.desk.current(self.desk.chosen(["120"])[0]))
        self.assertEqual((self.steam.pages()[-1], len(self.steam.pages())), ("120", 5))
        self.assertEqual(self.go()["done"], 25)

    def test_one_broken_set_does_not_keep_the_others(self):
        self.badges()
        self.steam.fail = {"103": ValueError("odd"), "107": mk.MarketError("changed")}
        got = self.go()
        self.assertEqual((got["state"], got["done"], got["failed"], got["left"]), (cr.DONE, 23, 2, 0))
        self.assertEqual({r["key"] for r in self.desk.answer({})["items"] if r["failed"]}, {"103", "107"})
        self.steam.fail = {}
        self.now += 86400
        got = self.go()
        self.assertEqual((got["done"], got["failed"]), (25, 0))

    def test_three_in_a_row_are_not_the_fault_of_the_sets(self):
        self.badges()
        self.steam.fail = {str(k): mk.MarketError("refused") for k in range(102, 125)}
        got = self.go()
        self.assertEqual((got["state"], got["why"], got["done"], got["failed"], len(self.steam.pages())), (cr.WAIT, cr.FAILED, 2, 0, 5))
        self.go()
        self.assertEqual(len(self.steam.pages()), 5)
        self.steam.fail = {}
        self.now += 3600
        self.assertEqual(self.go()["done"], 25)

    def test_steam_gets_its_rest_and_longer_every_time(self):
        self.badges()
        self.steam.fail = {"100": mk.MarketError("limit")}
        rests = []
        for _ in range(9):
            got = self.go()
            self.assertEqual((got["state"], got["why"], got["until"]), (cr.WAIT, cr.LIMIT, int(self.desk.round.until)))
            self.assertTrue(self.desk.round.resting)
            rests.append(self.desk.round.until - self.now)
            self.now = self.desk.round.until
        self.assertEqual((rests[1], rests[-1]), (rests[0] * 2, cr.LIMIT_MOST))
        self.go()
        self.desk.round.resume()
        self.assertGreater(self.desk.round.until, self.now, "whoever presses: Steam said no")
        self.steam.fail, self.now = {}, self.desk.round.until
        self.assertEqual(self.go()["done"], 25)

    def test_the_click_had_enough_so_the_round_waits_as_well(self):
        self.badges()
        self.steam.fail = {"100": mk.MarketError("limit")}
        self.desk.ask_prices(["100"])
        self.desk.join()
        self.assertEqual((self.desk.error, self.go()["why"]), ("limit", cr.LIMIT))

    def test_login_and_line(self):
        self.badges()
        for code, why, wait in (("login", cr.LOGIN, 1800), ("offline", cr.OFFLINE, 300)):
            self.steam.fail = {"100": mk.MarketError(code)}
            with mock.patch.object(cr.community_login, "drop") as drop:
                self.assertEqual(self.go()["why"], why)
            self.assertEqual((drop.called, self.desk.round.until - self.now), (code == "login", wait))
            if code == "login":
                self.desk.round.look_again()            # new cookies: no reason to wait
                self.assertLessEqual(self.desk.round.until, self.now)
            self.now += wait
        self.steam.fail = {}
        self.assertEqual(self.go()["done"], 25)

    def test_what_holds_it_back(self):
        self.badges()
        for block, state, why in ((cr.HELD, cr.HELD, ""), (cr.OFFLINE, cr.WAIT, cr.OFFLINE), (cr.BUSY, cr.WAIT, cr.BUSY)):
            got = self.go(block)
            self.assertEqual((got["state"], got["why"]), (state, why))
        self.s.buy_all = False
        self.assertEqual(self.go()["state"], cr.OFF)
        self.assertEqual(self.steam.asked, ["badges"])

    def test_switched_off_it_ends_at_once(self):
        self.badges()

        def off(what: str) -> None:
            if what == "102":
                self.s.buy_all = False
                self.desk.round.tick()
        self.steam.before = off
        self.go()
        self.assertEqual((self.info()["state"], len(self.steam.pages())), (cr.OFF, 3))

    def test_stop_means_stop_until_somebody_wants_prices(self):
        self.badges()
        self.desk.change({"do": "stop"})
        self.assertEqual((self.go()["state"], self.steam.pages()), (cr.REST, []))
        self.assertTrue(self.desk.change({"do": "round"})["ok"])
        self.assertEqual(self.go()["done"], 25)
        self.desk.change({"do": "stop"})
        self.desk.change({"do": "prices"})
        self.desk.join()
        self.assertFalse(self.desk.round.rested)

    def test_options_count_from_the_next_set_on(self):
        self.badges()

        def choose(what: str) -> None:
            if what == "104":
                self.s.buy_skip_games = ", ".join(str(k) for k in range(105, 125))
        self.steam.before = choose
        got = self.go()
        self.assertEqual((got["state"], got["done"], got["total"], len(self.steam.pages())), (cr.DONE, 5, 5, 5))

    def test_too_dear_ones_are_looked_at_again(self):
        self.badges()
        self.go()
        self.s.buy_max_set = 0.5
        self.assertEqual((self.desk.rows(), len(self.desk.wanted())), ([], 25))

    def test_emptied_meanwhile_stays_empty(self):
        self.badges()
        self.steam.before = lambda what: cache_store.delete(self.path) if what == "105" else None
        self.go()
        self.assertEqual((self.desk.every(), self.go()["state"]), ([], cr.NEVER))

    def test_the_disk_is_spared(self):
        self.badges()
        with mock.patch.object(self.desk.book, "save") as save:
            self.go()
        self.assertLessEqual(save.call_count, 4)        # ten minutes of reading

    def test_a_clock_that_was_turned_back(self):
        self.badges()
        self.desk.round._wait(cr.LIMIT, 7200)
        self.desk.round._look_at = self.now + 60
        self.now -= 30 * 86400
        self.assertEqual(self.go()["done"], 25)


class SeatTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        self.s = cfg.Settings(free_sessionid="a", free_steam_login_secure="b")
        self.steam = Many(3)
        self.seat = cb.Seat(lambda: self.s, tuple, lambda: Path(tmp.name) / cb.DOC_FILE, lambda _s: self.steam if self.s.free_sessionid else None)
        self.addCleanup(self.seat.close)

    def tick(self, block: str = "") -> None:
        self.seat.tick(block)
        if self.seat._opening is not None:
            self.seat._opening.join()

    def test_the_program_reads_without_anybody_opening_the_page(self):
        first = self.seat.get()
        first.load()
        first.join()
        first.round.close()
        self.seat.desk = None
        self.tick()
        self.assertIsNot(self.seat.desk, None)
        self.seat.desk.round._pause = lambda *_a: None
        self.tick()
        self.seat.desk.round.join()
        self.assertEqual(self.seat.answer({})["round"]["done"], 3)
        self.assertFalse(self.seat.reading or self.seat.resting or self.seat.running)

    def test_nothing_without_a_login_or_with_the_option_off(self):
        self.s.buy_all = False
        self.tick()
        self.assertIsNone(self.seat.desk)
        self.s.buy_all, self.s.free_steam_login_secure = True, ""
        self.tick()
        self.assertIsNone(self.seat.desk)
        self.assertEqual(set(cb.NO_LOGIN["round"]), set(cr.Round(SimpleNamespace(options=cb.DEFAULTS, _clock=lambda: 0)).info([])))

    def test_new_cookies_wake_it(self):
        desk = self.seat.get()
        desk.round._wait(cr.LOGIN, 1800)
        self.s.free_sessionid = "new"
        self.tick()
        self.assertEqual((self.seat.desk, desk.round.until), (desk, 0.0))

    def test_closed_is_closed(self):
        self.seat.get()
        self.seat.close()
        self.tick()
        self.assertFalse(self.seat.reading)


if __name__ == "__main__":
    unittest.main()
