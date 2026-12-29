"""Card farming, wishlist check, schedule and tag names of the windowed engine (no window)."""
from __future__ import annotations

import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import card_farming as cf, card_log, config as cfg, engine_extras as ee, wishlist
from steam_idle.headless import Engine
from steam_idle.i18n import Translator
from steam_idle.scheduler import SteamSlotPool


class FakeJob:
    def __init__(self, game, *_a, **_kw) -> None:
        self.game, self.alive = game, True

    def running(self) -> bool:
        return self.alive

    def request_stop(self) -> None:
        self.alive = False


class FakeFree:
    claiming = False
    calls: list

    def __init__(self) -> None:
        self.calls = []

    def start_claiming(self) -> str:
        self.calls.append("start")
        return ""

    def stop_claiming(self) -> None:
        self.calls.append("stop")


class FakeEngine(ee.ExtrasMixin):
    """Only what the mixin expects; jobs run when the test says so."""

    by_hand = staticmethod(lambda _part: None)
    _holds = staticmethod(lambda _part: False)       # "Stop everything" was not pressed

    def __init__(self, settings: cfg.Settings) -> None:
        self.settings, self.t, self.runners, self.free = settings, Translator("en"), {}, FakeFree()
        self.slot_pool, self.power = SteamSlotPool(32), mock.Mock()
        self.jobs, self.lines, self.events, self.notes, self.pause = [], [], [], [], False
        self.invisible = mock.Mock(wait=mock.Mock(return_value=True))                 # friends see nothing or do not matter
        self._extras_init()

    log = _show = lambda self, text: self.lines.append(text)

    def post(self, fn) -> None:
        self.jobs.append(fn)

    def _emit(self, kind, data) -> None:
        self.events.append((kind, data))

    def _release_phone(self, title, text, plain) -> None:
        self.notes.append((text, plain))

    def _cards_held(self) -> set:
        run = self.runners.get(ee.CARDS)
        return {"playtime"} if run is not None and self.settings.cards_hold_others and run.farmer.alone else set()

    def _library_file(self):
        return Path("steam_api")

    def _apply_pauses(self) -> None:
        for run in self.runners.values():
            run.pause() if self.pause else run.resume()

    def until(self, check, seconds: float = 8.0) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            while self.jobs:
                self.jobs.pop(0)()
            self._reap_cards()
            if check():
                return True
            time.sleep(0.01)
        return False


class ExtrasTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.settings = cfg.Settings(language="en", free_sessionid="sid", cards_parallel=2, cards_mode="own",
                                     free_steam_login_secure="76561198000000001%7C%7Ctoken", steam_id="76561198000000001",
                                     wishlist_check_hours=0, wishlist_min_discount=50)
        self.cards = [cf.CardGame(10, "Ten", 3, 1.0), cf.CardGame(20, "Twenty", 1, 0.0), cf.CardGame(30, "Thirty", 2, 0.0)]
        for where, name, value in ((cfg, "DATA_DIR", root), (cfg, "CACHE_DIR", root), (ee, "Job", FakeJob),
                                   (cf, "fetch_card_games", lambda *_a: self.cards),
                                   (cf, "fetch_game", lambda *_a: None),
                                   (ee, "find_steam_folder", lambda _p: None)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.engine = FakeEngine(self.settings)

    def test_cards_run_pause_and_stop(self) -> None:
        e = self.engine
        self.assertEqual(e.start_cards(), "")
        self.assertTrue(e.until(lambda: len(e.card_status().running) == 2))
        status = e.card_status()
        self.assertEqual((status.on, status.drops, len(status.games)), (True, 6, 3))
        e.pause = True                                   # you play something yourself
        e._apply_pauses()
        self.assertTrue(e.until(lambda: not e.card_status().running))
        self.assertTrue(e.card_status().paused)
        e.pause = False
        e._apply_pauses()
        self.assertTrue(e.until(lambda: len(e.card_status().running) == 2))
        e.stop_cards()
        self.assertTrue(e.until(lambda: ee.CARDS not in e.runners))
        self.assertFalse(e.card_status().on)
        self.assertEqual(len(e.card_status().games), 3, "the list stays after the end")
        self.assertIn(("run", (ee.CARDS, "ended")), e.events)
        self.assertEqual(set(e.slot_pool.active_appids()), set())

    def test_sweep_reports_cards_and_goes_on(self) -> None:
        """v3.0.4: one game at a time, every card is written down, the last one closes the game."""
        e, s = self.engine, self.settings
        s.cards_mode, s.cards_order = "sweep", "fewest_drops"
        self.cards = [cf.CardGame(10, "Ten", 2, 9.0), cf.CardGame(20, "Twenty", 1, 9.0)]
        left, sets = {10: 2, 20: 1}, {10: [0, 0], 20: [0]}

        def look(_session, _steamid, appid):
            return cf.Look(left[appid], 9.0, tuple(cf.SetCard(f"Card {appid}-{i}", n) for i, n in enumerate(sets[appid])))

        def drop(appid):
            sets[appid][left[appid] - 1] += 1
            left[appid] -= 1
            self.cards = [cf.CardGame(a, n, left[a], 9.0) for a, n in ((10, "Ten"), (20, "Twenty"))]
            e.runners[ee.CARDS].farmer.new_round()

        with mock.patch.object(cf, "fetch_game", look):
            self.assertEqual(e.start_cards(), "")
            self.assertTrue(e.until(lambda: e.card_status().running == {20} and e.runners[ee.CARDS].farmer._sets))
            block = e.card_block()
            self.assertEqual((block["on"], block["held"], block["drops"], block["count"]), (True, True, 3, 2))
            self.assertEqual([(g["appid"], g["state"]) for g in block["games"]], [(20, "running"), (10, "waiting")])
            self.assertTrue(29 <= block["games"][0]["next"] <= 30)
            drop(20)
            self.assertTrue(e.until(lambda: e.card_status().running == {10} and 10 in e.runners[ee.CARDS].farmer._sets))
            self.assertEqual([(r["name"], r["card"], r["left"]) for r in e.card_status().came], [("Twenty", "Card 20-0", 0)])
            self.assertIn("Card 20-0", e.notes[0][0])
            self.assertNotIn("Twenty", e.notes[0][1], "a foreign push server gets no names")
            drop(10)
            self.assertTrue(e.until(lambda: e.card_status().now == 2))
            drop(10)
            self.assertTrue(e.until(lambda: ee.CARDS not in e.runners))
        self.assertEqual(len(card_log.load(cfg.DATA_DIR / card_log.FILE_NAME)), 3)
        self.assertEqual(set(e.slot_pool.active_appids()), set())
        self.assertEqual(e.card_block()["today"], 3)

    def test_cards_wait_until_the_others_have_made_room(self) -> None:
        e = self.engine
        self.settings.cards_mode, self.cards = "sweep", [cf.CardGame(10, "Ten", 1, 9.0)]
        self.assertTrue(e.slot_pool.try_acquire(10, "idle"))         # the very game collects playtime
        e.start_cards()
        self.assertTrue(e.until(lambda: e._cards_held()))
        self.assertFalse(e.card_status().running)
        e.slot_pool.release(10)
        self.assertTrue(e.until(lambda: e.card_status().running == {10}))
        e.stop_cards()
        self.assertTrue(e.until(lambda: not e.runners))

    def test_playtime_waits_while_one_game_collects_alone(self) -> None:
        def run(**more) -> SimpleNamespace:
            r = SimpleNamespace(is_paused=False, **more)
            r.pause, r.resume = (lambda: setattr(r, "is_paused", True)), (lambda: setattr(r, "is_paused", False))
            return r

        cards, play, free = run(farmer=SimpleNamespace(alone=True)), run(), run()
        e = SimpleNamespace(settings=cfg.Settings(), runners={"playtime": play, "cards": cards, "free": free}, boom=None,
                            _steam_down=False, _detector=SimpleNamespace(paused=False), _schedule_paused=set(), _other_paused=set)
        e._cards_held = lambda: Engine._cards_held(e)

        def waits() -> tuple[bool, bool, bool]:
            Engine._apply_pauses(e)
            return play.is_paused, cards.is_paused, free.is_paused
        self.assertEqual(waits(), (True, False, False))
        self.assertEqual(Engine._pause_reason(e, "playtime"), "cards")
        e._schedule_paused = {"cards"}                      # the cards wait themselves, so the hours go on
        self.assertEqual(waits(), (False, True, False))
        e._schedule_paused, cards.farmer.alone = set(), False
        self.assertEqual(waits(), (False, False, False), "warming up counts for everybody")
        cards.farmer.alone, e.settings.cards_hold_others = True, False
        self.assertEqual(waits(), (False, False, False))
        e.settings.cards_hold_others = True
        self.assertEqual(waits(), (True, False, False))
        del e.runners["cards"]
        self.assertEqual(waits(), (False, False, False))

    def test_cards_without_login_and_list_only(self) -> None:
        self.engine.load_cards()
        self.assertTrue(self.engine.until(lambda: self.engine.card_status().drops == 6))
        self.assertFalse(self.engine.runners)
        self.settings.free_steam_login_secure = ""
        self.assertEqual(self.engine.start_cards(), Translator("en")("free_need_cookies"))
        self.assertFalse(self.engine.runners)

    def test_running_cards_follow_the_options(self) -> None:
        e = self.engine
        e.start_cards()
        self.assertTrue(e.until(lambda: e.card_status().running))
        self.settings.cards_parallel, self.settings.excluded = 1, [30]
        e._extras_options({"cards_parallel", "excluded"})
        self.assertEqual(e.runners[ee.CARDS].farmer.max_parallel, 1)
        self.assertEqual({g.appid for g in e.card_status().games}, {10, 20})
        e.stop_cards()
        self.assertTrue(e.until(lambda: not e.runners))

    def test_schedule_starts_and_stops(self) -> None:
        e = self.engine
        modes = {"auto_start": True, "outside": "stop"}
        self.settings.schedule_modes = {ee.CARDS: dict(modes), ee.FREE: dict(modes)}
        e._watcher.last = [(ee.CARDS, "allowed"), (ee.FREE, "allowed"), ("playtime", "allowed")]
        e._extras_schedule()
        self.assertIn(ee.CARDS, e.runners)
        self.assertEqual(e.free.calls, ["start"])
        e._extras_schedule()                             # nothing new: nothing happens
        self.assertEqual(e.free.calls, ["start"])
        e.free.claiming = True
        e._watcher.last = [(ee.CARDS, "blocked"), (ee.FREE, "blocked")]
        e._extras_schedule()
        self.assertEqual(e.free.calls, ["start", "stop"])
        self.assertTrue(e.until(lambda: not e.runners))

    def test_wishlist_reports_each_deal_once(self) -> None:
        e = self.engine
        item = wishlist.WishItem(appid=5, name="Bargain", discount_pct=75, final_cents=250, original_cents=1000)
        with mock.patch.object(wishlist, "fetch_wishlist", lambda *_a, **_k: [wishlist.WishItem(appid=5)]), \
                mock.patch.object(wishlist, "fetch_prices", lambda *_a, **_k: {5: item}):
            for deals in (1, 0):
                e.events.clear()
                e.check_wishlist(manual=True)
                self.assertTrue(e.until(lambda: e.events))
                kind, res = e.events[0]
                self.assertEqual((kind, len(res.items), len(res.deals), res.error), ("wishlist", 1, deals, ""))
        self.assertTrue(any("Bargain" in line for line in e.lines))
        with mock.patch.object(wishlist, "fetch_wishlist", side_effect=OSError("no net")):
            e.events.clear()
            e.check_wishlist()
            self.assertTrue(e.until(lambda: e.events))
            self.assertTrue(e.events[0][1].error)

    def test_tag_names(self) -> None:
        e = self.engine
        with mock.patch.object(e.tags, "refresh") as refresh:
            e.refresh_tags()
            self.assertTrue(e.until(lambda: e.events == [("tags", None)]))
            refresh.assert_called_once_with("english")
            refresh.side_effect = OSError("offline")
            e.refresh_tags(force=True)
            self.assertTrue(e.until(lambda: any("offline" in line for line in e.lines)))


if __name__ == "__main__":
    unittest.main()
