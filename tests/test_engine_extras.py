"""Card farming, wishlist check, schedule and tag names of the windowed engine (no window)."""
from __future__ import annotations

import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import card_farming as cf, config as cfg, engine_extras as ee, wishlist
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
        self.jobs, self.lines, self.events, self.pause = [], [], [], False
        self._extras_init()

    log = _show = lambda self, text: self.lines.append(text)

    def post(self, fn) -> None:
        self.jobs.append(fn)

    def _emit(self, kind, data) -> None:
        self.events.append((kind, data))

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
        self.settings = cfg.Settings(language="en", free_sessionid="sid", cards_parallel=2,
                                     free_steam_login_secure="76561198000000001%7C%7Ctoken", steam_id="76561198000000001",
                                     wishlist_check_hours=0, wishlist_min_discount=50)
        self.cards = [cf.CardGame(10, "Ten", 3, 1.0), cf.CardGame(20, "Twenty", 1, 0.0), cf.CardGame(30, "Thirty", 2, 0.0)]
        for where, name, value in ((cfg, "DATA_DIR", root), (cfg, "CACHE_DIR", root), (ee, "Job", FakeJob),
                                   (cf, "fetch_card_games", lambda *_a: self.cards),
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
