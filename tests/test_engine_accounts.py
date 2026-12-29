"""Changing the Steam account behind the Qt window: order, locks, following another app."""
import dataclasses
import json
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

from steam_idle import account_switch as acc, config as cfg, engine_accounts as ea, plans, playtime_dice, safe_store
from steam_idle.engine_extras import CARDS, ExtrasMixin
from steam_idle.engine_lifecycle import LifecycleMixin
from steam_idle.free_engine import FreeEngine
from steam_idle.headless import Engine, Options
from test_account_switch import A, B, C, Base as Files  # noqa: E402


class PlainEngine(ea.AccountsMixin, LifecycleMixin, ExtrasMixin, Engine):
    """The engine of the window without Qt; the library never really loads."""

    stops = 0

    def __init__(self, settings):
        super().__init__(Options(modes=(), wait_minutes=0, status_minutes=0), echo=lambda _l: None,
                         probe=lambda *_a: "ready")
        self.settings = settings
        self._protected_retry, self._new_games, self.news, self.loads = set(), {}, [], []
        self.listeners.append(lambda kind, data: self.news.append(data) if kind == "account" else None)
        self._accounts_init()
        self._lifecycle_init()
        self.free = FreeEngine(settings, tr=lambda: self.t, log=lambda _t: None, emit=lambda *_a: None)
        self._extras_init()

    def _load_library(self, then=None, **_kw):
        self.loads.append(then)

    def step(self):
        while not self.events.empty():
            self.events.get()()
        self._reap()
        self._reap_cards()
        self._accounts_tick()

    def until_free(self, seconds=15.0):
        end = time.monotonic() + seconds
        while self.account_busy and time.monotonic() < end:
            self.step()
            time.sleep(0.01)


class Run:
    """A run of games that needs a moment to stop."""
    jobs = ()
    fixed_seconds = None
    unlocked = 0
    is_paused = False

    def __init__(self):
        self._stop = threading.Event()
        self.alive = True

    def stop(self):
        self._stop.set()

    def is_alive(self):
        return self.alive

    def snapshot(self):
        return mock.Mock(completed={}, completed_unlocked={}, known_totals={})


class Base(Files):
    def setUp(self):
        super().setUp()
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(self.data)
        for p in (mock.patch.object(ea, "find_steam_folder", lambda *_a: self.steam),
                  mock.patch.object(acc, "SteamClient", lambda *_a: self.client)):
            p.start()
            self.addCleanup(p.stop)
        self.settings = cfg.load_settings()

    def make(self):
        engine = PlainEngine(self.settings)
        self.addCleanup(engine.free.close)
        return engine


class SwitchTest(Base):
    def test_waits_for_the_games_then_changes_everything(self):
        e = self.make()
        run = e.runners["playtime"] = Run()
        self.settings.max_parallel = 7
        e.switch_account(B)
        self.assertTrue(e.account_busy and e.free.held and run._stop.wait(5))
        e.step()
        self.assertEqual(self.client.calls, [], "Steam stays open while a game still runs")
        self.assertEqual(e.start_cards(), e.t("acc_busy"))
        self.assertEqual(e.free.start_claiming(), "busy")
        self.assertFalse(e.free.scan())
        run.alive = False
        e.until_free()
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.assertEqual((e.settings.steam_id, e.settings.api_key, e.done), (B, "", set()))
        self.assertIs(e.settings, self.settings)
        self.assertFalse(e.free.held)
        last = e.news[-1]
        self.assertTrue(last.done and last.good and last.changed)
        self.assertEqual(e.steam, "unknown", "Steam is asked again before anything starts")
        e.loads[-1]([])
        self.assertEqual(e._want, [], "nothing starts by itself")
        e.done.add(730)
        e.switch_account(A, lists_only=True)
        e.until_free()
        self.assertEqual((e.done, e.settings.api_key, e.settings.max_parallel), ({1, 2}, "KEY-A", 7))
        self.assertEqual(self.client.calls, ["close", "start silent"])
        self.assertFalse(e.account_moved())

    def test_the_plan_the_finished_games_and_the_dice_belong_to_the_account(self):
        e = self.make()
        self.addCleanup(plans.other_account, frozenset())
        plans.adopt(self.settings)
        mine, place = self.settings.plan_active, playtime_dice.dice().of(730)
        e.switch_account(B, lists_only=True)
        e.until_free()
        self.assertEqual(set(plans._done), set())
        self.assertNotEqual(playtime_dice.dice().of(730), place, "another account looks like another person")
        path = acc.ProfileStore(self.data).file(A, "settings.json")
        old = json.loads(path.read_text(encoding="utf-8"))       # as v3.1.6 put it away: no plan yet
        for key in plans.KEYS:
            old["settings"].pop(key)
        old["settings"]["skip_above_hours"] = 77
        path.write_text(json.dumps(old), encoding="utf-8")
        self.settings.plans[0]["blocks"][0]["hours"] = 5
        e.switch_account(A, lists_only=True)
        e.until_free()
        self.assertEqual((set(plans._done), playtime_dice.dice().of(730)[0]), ({1, 2}, round(place[0], 9)))
        self.assertEqual((e.settings.plan_active, e.settings.plans[0]["blocks"][0]["hours"]), (mine, 77))

    def test_carries_on_when_wanted(self):
        self.settings.account_after = "same"
        e = self.make()
        run = e.runners["playtime"] = Run()
        test = e.runners["achievements"] = Run()
        test.fixed_seconds = 120
        run.alive = test.alive = False
        e.switch_account(B)
        e.until_free()
        e.loads[-1]([])
        self.assertEqual(e._want, ["playtime"], "a two-minute test is not carried on")

    def test_a_run_of_the_card_watch_is_not_carried_on(self):
        """v3.3.2: it would come back as one the person has started, and play games that can still be refunded."""
        self.settings.account_after = "same"
        e = self.make()
        for watch, wanted in ((True, []), (False, [CARDS])):
            e.runners[CARDS] = Run()
            e.runners[CARDS].watch = watch
            self.assertEqual(e._account_running(), wanted)

    def test_the_lists_of_the_other_account_are_gone(self):
        """v3.3.2: the purchases and the measured line of the account before."""
        e = self.make()
        e.paid.view = dataclasses.replace(e.paid.view, good=5.0, lines=("a purchase",))
        e.paid._last_try, e.net.report = time.time(), mock.Mock()
        e.switch_account(B, lists_only=True)
        e.until_free()
        self.assertEqual((e.paid.view.lines, e.paid._last_try, e.net.report), ((), 0.0, None))

    def test_steam_stays_open_until_the_friends_status_is_back(self):
        e, waits = self.make(), [True]
        with mock.patch.object(e.invisible, "returning", lambda: waits[0]), mock.patch.object(ea, "STOP_SECONDS", 0.0):
            e.switch_account(B)
            e.step()
            self.assertEqual((e.account_busy, self.client.calls), (True, []), "and it is no reason to call the switch off")
            waits[0] = False
            e.until_free()
        self.assertEqual(e.settings.steam_id, B)

    def test_nothing_changes_when_something_hangs(self):
        e = self.make()
        e.runners[CARDS] = mock.Mock(is_alive=lambda: True)
        with mock.patch.object(ea, "STOP_SECONDS", 0.0):
            e.switch_account(B)
        e.step()
        self.assertFalse(e.account_busy or e.free.held or e.news[-1].good or e.news[-1].changed)
        self.assertEqual(e.settings.steam_id, A)
        self.assert_untouched()

    def test_waits_for_the_window_too(self):
        e, busy = self.make(), [True]
        e.switch_account(B, True, lambda: busy[0])
        e.step()
        self.assertEqual(e.settings.steam_id, A)
        busy[0] = False
        e.until_free()
        self.assertEqual(e.settings.steam_id, B)

    def test_failures(self):
        e = self.make()
        e.switch_account("76561190000000000")
        self.assertFalse(e.account_busy or e.news[-1].good)
        e.switch_account(C)         # its login is not remembered
        e.until_free()
        self.assertFalse(e.account_busy or e.free.held or e.news[-1].good or e.news[-1].changed)
        self.assertEqual((e.settings.steam_id, e.done), (A, {1, 2}))
        self.assert_untouched()

    def test_follows_another_app(self):
        self.store.set_active(A)
        e = self.make()
        run = e.runners["playtime"] = Run()
        e._check_account(100.0)
        self.assertFalse(run._stop.is_set())
        self.store.swap(A, B)
        self.assertTrue(e.account_moved(), "the window must not write the old settings now")
        e._check_account(111.0)
        self.assertTrue(run._stop.wait(5) and e.free.held)
        self.assertEqual(e.settings.steam_id, A)
        e.runners.clear()
        e._check_account(122.0)
        self.assertEqual((e.settings.steam_id, e.done, len(e.loads)), (B, set(), 1))
        self.assertFalse(e.account_moved() or e.free.held)
        self.assertTrue(e.news[-1].changed)

    def test_other_app_changes_its_mind(self):
        self.store.set_active(A)
        e = self.make()
        e.runners["playtime"] = Run()
        self.store.swap(A, B)
        e._check_account(100.0)
        self.assertTrue(e.free.held)
        self.store.swap(B, A)
        e._check_account(111.0)
        self.assertFalse(e.free.held)


if __name__ == "__main__":
    unittest.main()
