"""Free Packages without a window (v1.5.8): list, scan, claiming, skips."""
from __future__ import annotations

import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

import test_000_key_isolation  # noqa: F401
from test_login_pause import cookie
from steam_idle import config as cfg, free_claimer as fc, free_engine as fe, free_live as fl
from steam_idle.eta import EtaStats
from steam_idle.freepackages import (CLAIM_AUTH_ERROR, CLAIM_ERROR, CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED,
                                     CLAIM_SKIPPED, SKIP_CAT_BASE_GAME, SKIP_CAT_MANUAL, BatchClaimStats, FreeItem)
from steam_idle.i18n import Translator


def wait_for(check, seconds: float = 8.0) -> bool:
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        if check():
            return True
        time.sleep(0.01)
    return False


def game(appid: int, ach: int = 0) -> FreeItem:
    return FreeItem(appid=appid, subid=appid + 1000, name=f"Game {appid}", achievements=ach)


class FreeEngineCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        paths = {"CLAIMED_FREE_FILE": root / "claimed.json", "FREE_CACHE_FILE": root / "free_cache.json",
                 "FREE_WATCH_FILE": root / "watch.json", "ETA_STATS_FILE": root / "eta.json",
                 "CACHE_DIR": root / "cache", "LOGIN_PROFILE_DIR": root / "profile"}
        (root / "cache").mkdir()
        self.root = root
        self.patch(cfg, "DATA_DIR", root)
        for name, value in paths.items():
            self.patch(cfg, name, value)
        self.patch(fe, "owned_packages", lambda _steam: (frozenset(), frozenset()))
        self.patch(fc, "fetch_userdata", lambda _open: None)
        self.settings = cfg.Settings(free_sessionid="sid", free_steam_login_secure="secure", free_precheck=False,
                                     free_owned_from_steam=False, free_request_delay=0.0, free_watch_hours=0,
                                     free_pause_when_playing=False, language="en")
        self.events: list[tuple] = []
        self.logged: list[str] = []
        self.handed: list[FreeItem] = []
        self.stats = EtaStats()
        self.engine = fe.FreeEngine(
            self.settings, tr=lambda: Translator("en"), log=self.logged.append,
            emit=lambda kind, data: self.events.append((kind, data)), claimed=self.handed.append,
            new_login=lambda *pair: self.events.append(("login", pair)), eta_stats=lambda: self.stats)
        self.addCleanup(lambda: self.engine.close(5))

    def patch(self, where, name, value) -> None:
        patcher = mock.patch.object(where, name, value)
        patcher.start()
        self.addCleanup(patcher.stop)

    def fill(self, *items: FreeItem, complete: bool = True) -> None:
        self.engine.items, self.engine.total, self.engine.complete = list(items), len(items), complete

    def codes(self) -> dict[int, str]:
        return {item.appid: code for item, code, _d in self.engine._build_view().entries}

    def run_claimer(self) -> None:
        self.assertEqual(self.engine.start_claiming(), "")
        self.assertTrue(wait_for(lambda: not self.engine.claiming), "claimer does not end")


class ListTests(FreeEngineCase):
    def test_view_reaches_the_page(self) -> None:
        self.engine.start()
        self.assertTrue(wait_for(lambda: any(k == "view" for k, _d in self.events)))
        self.fill(game(1, 5), game(2))
        self.engine._changed()
        self.assertTrue(wait_for(lambda: any(k == "view" and d.loaded == 2 for k, d in self.events)))
        self.assertEqual(self.engine.view.open, 2)

    def test_owned_by_library(self) -> None:
        self.engine._games = lambda: [mock.Mock(appid=2)]
        self.fill(game(1), game(2))
        self.assertEqual(self.codes(), {1: fe.WAITING, 2: CLAIM_OWNED})

    def test_skip_and_back(self) -> None:
        item = game(1)
        self.fill(item)
        self.engine.skip(item)
        self.assertEqual(self.codes(), {1: CLAIM_SKIPPED})
        self.assertEqual(self.engine.skipped_kinds(), {SKIP_CAT_MANUAL: 1})
        self.engine.unskip(item.key)
        self.assertEqual(self.codes(), {1: fe.WAITING})
        self.assertEqual(self.engine.status.skipped, 0)

    def test_retry_only_the_chosen_kinds(self) -> None:
        self.fill(game(1), game(2))
        self.engine.skip(game(1))
        self.engine.edit_history(lambda h: h.record_skipped(game(2), "x", category=SKIP_CAT_BASE_GAME))
        self.assertEqual(self.engine.retry_skipped([SKIP_CAT_BASE_GAME]), 1)
        self.assertEqual(self.codes(), {1: CLAIM_SKIPPED, 2: fe.WAITING})

    def test_scan_streams_and_finishes(self) -> None:
        def stream(_flt, _cache, *, on_page, **_kw):
            on_page(1, 2, [], [game(1)], False)
            return mock.Mock(items=[game(1), game(2)], complete=True, total=2)

        self.patch(fe, "stream_all_kinds", stream)
        self.assertTrue(self.engine.scan())
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual(sorted(self.codes()), [1, 2])
        self.assertTrue(self.engine.complete)

    def test_finds_outside_the_store_search_are_not_missing(self) -> None:
        """v2.4.7: 19 finds of the listener stood there as "19 not loaded yet", and no click could load them."""
        self.fill(game(1), game(2))
        self.engine.imported = [77]
        with mock.patch.object(self.engine, "live_items", lambda: [game(3), game(2)]):
            view = self.engine._build_view()
        self.assertEqual((len(view.entries), view.loaded, view.total, view.open), (4, 4, 4, 4))

    def test_only_an_unfinished_search_has_something_left(self) -> None:
        self.fill(game(1), game(2), complete=False)
        self.engine.total = 10
        with mock.patch.object(self.engine, "live_items", lambda: [game(3)]):
            view = self.engine._build_view()
            self.assertEqual((view.loaded, view.total), (3, 11))
            self.engine.complete = True        # Steam's own number counts some titles twice
            view = self.engine._build_view()
        self.assertEqual((view.loaded, view.total), (3, 3))

    def test_a_click_is_answered_while_packages_are_being_added(self) -> None:
        self.patch(fe, "stream_all_kinds", lambda *_a, **_kw: mock.Mock(items=[game(1), game(2)], complete=True, total=2))
        self.patch(self.engine, "live_items", lambda: [game(3)])
        notices = lambda: [d for k, d in self.events if k == "notice"]  # noqa: E731
        self.engine._set(claiming=True, line="Steam limit")
        self.engine.scan()                     # started by the program itself: only the log
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual(notices(), [])
        self.engine.toggle_scan()
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual([(text.count("3 / 3"), bad) for text, bad in notices()], [(1, False)])
        self.assertEqual(self.engine.status.line, "Steam limit")
        self.patch(fe, "stream_all_kinds", mock.Mock(side_effect=ValueError("boom")))
        self.engine.toggle_scan()
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual(notices()[-1], ("boom", True))
        self.engine._set(claiming=False)

    def test_scan_error_is_told_and_ends(self) -> None:
        self.patch(fe, "stream_all_kinds", mock.Mock(side_effect=ValueError("boom")))
        self.engine.scan()
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual(self.engine.status.line, "boom")

    def test_changed_filter_drops_answers_of_the_old_scan(self) -> None:
        go, inside = threading.Event(), threading.Event()

        def stream(_flt, _cache, **_kw):
            inside.set()
            go.wait(5)
            return mock.Mock(items=[game(1)], complete=True, total=1)

        self.patch(fe, "stream_all_kinds", stream)
        self.engine.scan()
        inside.wait(5)
        self.engine.options_changed({"free_include_demos"})
        go.set()
        self.assertTrue(wait_for(lambda: not self.engine.scanning))
        self.assertEqual(self.engine.items, [])


class ClaimTests(FreeEngineCase):
    def setUp(self) -> None:
        super().setUp()
        self.patch(fc, "verify_session", lambda _session: (True, "tobi"))
        self.settings.free_window_limit = 0
        self.asked: list[int] = []

    def answers(self, table: dict[int, tuple[str, str]]) -> None:
        """Replace the one call that would add something to an account."""
        def batch(*args, **kw):
            def claim(subid, _session):
                self.asked.append(subid)
                return table.get(subid, (CLAIM_OK, "added"))
            return self.real_batch(*args, claim_fn=claim, **kw)

        self.real_batch = fc.claim_free_batch
        self.patch(fc, "claim_free_batch", batch)

    def test_adds_in_list_order_and_hands_over(self) -> None:
        self.settings.free_sort_by = "achievements"
        self.answers({})
        self.fill(game(1, 1), game(2, 50), game(3, 10))
        self.run_claimer()
        self.assertEqual(self.asked, [1002, 1003, 1001])
        self.assertEqual([i.appid for i in self.handed], [2, 3, 1])
        self.assertEqual(self.engine.status.claimed, 3)
        self.assertEqual(self.engine.history().appids, {1, 2, 3})
        self.assertEqual(self.engine.status.phase, self.engine.t("free_phase_done"))

    def test_skipping_while_it_runs_counts_and_is_kept(self) -> None:
        self.settings.free_sort_by = "achievements"
        self.fill(game(1, 9), game(2, 5), game(3, 1))

        def claim_first(subid, _session):
            self.asked.append(subid)
            if subid == 1001:
                self.engine.skip(game(2))
            return CLAIM_OK, "added"

        real = fc.claim_free_batch
        self.patch(fc, "claim_free_batch", lambda *a, **kw: real(*a, claim_fn=claim_first, **kw))
        self.run_claimer()
        self.assertEqual(self.asked, [1001, 1003])
        hist = self.engine.history()
        self.assertEqual([e.appid for e in hist.skipped.values()], [2])
        self.assertTrue({1, 3} <= hist.appids)

    def test_no_login_and_no_source(self) -> None:
        self.settings.free_sessionid = ""
        self.assertEqual(self.engine.start_claiming(), "login")
        self.settings.free_sessionid = "sid"
        for key in fe.SCAN_KEYS:
            if key.startswith("free_include_"):
                setattr(self.settings, key, False)
        self.assertEqual(self.engine.start_claiming(), "source")

    def dead_until(self, secure: str) -> None:
        self.patch(fc, "verify_session", lambda s: (s.steam_login_secure == secure, "tobi"))
        self.patch(fc, "internet_available", lambda: True)
        self.patch(fc.login_pause, "LOOK_SECONDS", 0.02)

    def test_dead_login_only_pauses(self) -> None:
        """v2.0.0: the run waits for the new sign-in and goes on by itself."""
        self.dead_until("fresh")
        self.answers({})
        self.fill(game(1))
        self.assertEqual(self.engine.start_claiming(), "")
        self.assertTrue(wait_for(lambda: self.engine.status.waits_for_login))
        self.assertTrue(wait_for(lambda: self.engine.status.phase == self.engine.t("free_login_phase")))
        self.assertTrue(self.engine.claiming)
        self.assertEqual(self.engine.remote_status()["pause_reason"], self.engine.t("free_login_paused"))
        self.assertEqual(self.asked, [])
        self.settings.free_sessionid, self.settings.free_steam_login_secure = "new", "fresh"
        self.assertTrue(wait_for(lambda: not self.engine.claiming))
        self.assertEqual(self.asked, [1001])
        self.assertFalse(self.engine.status.waits_for_login)
        self.assertEqual(self.engine.remote_status()["pause_reason"], "")
        self.assertIn(self.engine.t("free_login_back"), self.logged)

    def test_it_goes_on_where_it_stopped(self) -> None:
        self.dead_until("fresh")
        self.settings.free_steam_login_secure = "first"
        self.patch(fc, "verify_session", lambda s: (s.steam_login_secure in ("first", "fresh"), "tobi"))
        self.patch(fc.login_pause, "wait_for_login", self.sign_in_again)
        table = {1002: (CLAIM_AUTH_ERROR, "HTTP 401")}
        self.table = table
        self.answers(table)
        self.fill(game(1), game(2), game(3))
        self.run_claimer()
        self.assertEqual(self.asked, [1001, 1002, 1002, 1003])      # the first one is not asked again
        self.assertEqual(self.engine.status.claimed, 3)

    def sign_in_again(self, _stop, _dead, *, accept, **_kw) -> bool:
        self.table.clear()
        return accept("new", "fresh")

    def test_early_renewal_while_it_runs(self) -> None:
        (self.root / "profile").mkdir()
        old = cookie(3600)
        self.settings.free_steam_login_secure = old
        self.patch(fc, "refresh_steam_cookies_headless", lambda *_a, **_kw: mock.Mock(
            ok=True, sessionid="new", steam_login_secure="fresh", account_name="tobi"))
        self.engine._run = mock.Mock(session=self.engine.session())
        self.engine._set(claiming=True)
        self.engine.rests = lambda: True        # after "Stop everything" nothing starts by itself
        self.engine._renew_login_early()
        self.assertFalse(self.engine._early_renewal._tried)
        self.engine.rests = lambda: False
        self.engine._renew_login_early()
        self.assertTrue(wait_for(lambda: ("login", ("new", "fresh")) in self.events))
        self.assertEqual(self.engine._run.session.steam_login_secure, "fresh")
        self.engine._set(claiming=False)

    def test_stop_while_it_waits_for_the_login(self) -> None:
        self.dead_until("never")
        self.fill(game(1))
        self.assertEqual(self.engine.start_claiming(), "")
        self.assertTrue(wait_for(lambda: self.engine.status.waits_for_login))
        self.engine.stop_claiming()
        self.assertTrue(wait_for(lambda: not self.engine.claiming))
        self.assertEqual(self.engine.status.phase, self.engine.t("free_phase_stopped"))
        self.assertFalse(self.engine.status.waits_for_login)

    def test_the_emergency_brake_still_ends_it(self) -> None:
        """Steam takes the login but refuses the packages: a new sign-in would not help."""
        (self.root / "profile").mkdir()
        self.patch(fc, "refresh_steam_cookies_headless", lambda *_a, **_kw: mock.Mock(
            ok=True, sessionid="new", steam_login_secure="fresh", account_name="tobi"))
        self.patch(fc, "claim_free_batch", lambda *_a, **_kw: BatchClaimStats(auth_error=True))
        self.fill(game(1))
        self.run_claimer()
        self.assertIn("⛔", self.engine.status.line)
        self.assertEqual(self.engine.status.phase, self.engine.t("free_phase_stopped"))

    def test_login_is_renewed_from_the_saved_sign_in(self) -> None:
        (self.root / "profile").mkdir()
        self.patch(fc, "internet_available", lambda: True)
        self.patch(fc, "verify_session", lambda session: (session.sessionid == "new", "tobi"))
        self.patch(fc, "refresh_steam_cookies_headless", lambda *_a, **_kw: mock.Mock(
            ok=True, sessionid="new", steam_login_secure="fresh", account_name="tobi"))
        self.answers({})
        self.fill(game(1))
        self.run_claimer()
        self.assertIn(("login", ("new", "fresh")), self.events)
        self.assertEqual(self.asked, [1001])

    def test_a_crash_never_leaves_it_running(self) -> None:
        self.patch(fc, "claim_free_batch", mock.Mock(side_effect=RuntimeError("bang")))
        self.fill(game(1))
        self.run_claimer()
        self.assertIn("bang", self.engine.status.line)

    def test_stop_during_the_wait(self) -> None:
        self.patch(fc, "claim_free_batch", lambda *_a, **_kw: BatchClaimStats(
            rate_limited=True, rate_limit_reason="limit", rejected_items=[game(1)]))
        self.fill(game(1))
        self.assertEqual(self.engine.start_claiming(), "")
        self.assertTrue(wait_for(lambda: "limit" in self.engine.status.line))
        self.engine.stop_claiming()
        self.assertTrue(self.engine.status.stopping)
        self.assertTrue(wait_for(lambda: not self.engine.claiming))
        self.assertEqual(self.engine.status.phase, self.engine.t("free_phase_stopped"))


class CooldownTests(FreeEngineCase):
    def cooldown(self, answers: list[tuple]) -> tuple[fc.ClaimRun, fc.Cooldown]:
        self.fill(game(1), game(2))
        run = fc.ClaimRun(self.engine, self.engine.current_filter(), self.engine.session(), [], True)
        wait = fc.Cooldown(run, time.monotonic() + 3600, "limit", [game(2)], probing=True)
        self.tried: list[list] = []

        def probe(todo, *_a, **_kw):
            self.tried.append([it.appid for it in todo])
            return answers.pop(0)

        self.patch(fc, "probe_cooldown_ready", probe)
        return run, wait

    def test_every_trial_starts_with_another_random_package(self) -> None:
        _run, wait = self.cooldown([("still_cooldown", None, "x")] * 3)
        self.fill(*(game(i) for i in range(1, 30)))
        for _ in range(3):
            self.assertIsNone(wait.trial("1"))
        first = [todo[0] for todo in self.tried]
        self.assertEqual(len(set(first)), 3)
        self.assertNotIn(2, first)          # the refused one is no answer to "is the limit over?"
        self.assertTrue(all(2 in todo for todo in self.tried))      # but it is there when nothing else is

    def test_early_claim_counts(self) -> None:
        run, wait = self.cooldown([("ready_claimed", game(2), "")])
        self.assertTrue(wait.trial("1"))
        self.assertEqual((run.claimed, run.early), (1, 1))

    def test_nothing_left(self) -> None:
        _run, wait = self.cooldown([("exhausted", None, "")])
        self.assertIs(wait.trial("1"), False)

    def test_dead_login_in_a_trial(self) -> None:
        run, wait = self.cooldown([("auth_error", None, "")] * 2)
        self.patch(run, "renew_login", lambda: False)
        self.patch(run, "wait_for_login", lambda: True)
        self.assertIsNone(wait.trial("1"))          # signed in again: the wait for the limit goes on
        self.patch(run, "wait_for_login", lambda: False)
        self.assertIs(wait.trial("1"), False)       # stopped


class CarryOnTests(FreeEngineCase):
    """v1.8.0: an update in the middle of a run, the next version goes on."""

    def setUp(self) -> None:
        super().setUp()
        self.patch(fc, "verify_session", lambda _s: (True, "me"))
        self.batches: list[float] = []
        self.answer = BatchClaimStats(rate_limited=True, rate_limit_reason="limit")

        def batch(*_a, **_kw) -> BatchClaimStats:
            self.batches.append(time.monotonic())
            return self.answer

        self.patch(fc, "claim_free_batch", batch)
        self.fill(game(1), game(2))

    def test_the_break_is_noted(self) -> None:
        self.assertIsNone(self.engine.baton())
        self.engine.imported = [77]
        self.assertEqual(self.engine.start_claiming(), "")
        self.assertTrue(wait_for(lambda: self.engine.rest))
        note = self.engine.baton()
        self.assertAlmostEqual(note["until"], time.time() + self.settings.free_cooldown_minutes * 60, delta=10)
        self.assertEqual((note["reason"], note["window"], note["imported"]), ("limit", False, [77]))
        self.engine.stop_claiming()
        self.assertIsNone(self.engine.baton(), "stopped by hand stays stopped")
        self.assertTrue(wait_for(lambda: not self.engine.claiming))
        self.assertIsNone(self.engine.rest)

    def test_the_rest_of_the_break_is_sat_out(self) -> None:
        note = {"until": time.time() + 0.8, "reason": "limit", "window": True, "claimed": 5, "imported": [77], "store": False}
        begin = time.monotonic()
        self.assertEqual(self.engine.carry_on(note), "")
        self.assertEqual(self.engine.baton(), {**note, "until": round(note["until"], 1)})   # a second update at once
        self.assertEqual(self.engine.status.claimed, 5)
        self.assertFalse(self.engine.store_search)          # v3.8.5: only the pasted list
        self.assertTrue(wait_for(lambda: self.batches))
        self.assertGreaterEqual(self.batches[0] - begin, 0.7)

    def test_without_a_break_it_starts_at_once(self) -> None:
        self.answer = BatchClaimStats(claimed=2, exhausted=True)
        self.settings.pipeline_loop = False
        self.engine.carry_on({"until": 0.0, "reason": "", "window": False, "claimed": 5, "imported": []})
        self.assertTrue(wait_for(lambda: self.batches and not self.engine.claiming))
        self.assertEqual(self.engine.status.claimed, 7)


class SingleTests(FreeEngineCase):
    def single(self, item: FreeItem) -> None:
        self.assertTrue(self.engine.claim_single(item))
        self.assertTrue(wait_for(lambda: not self.engine._single_keys))

    def test_results(self) -> None:
        for status, shown in ((CLAIM_OK, CLAIM_OK), (CLAIM_OWNED, CLAIM_OWNED), (CLAIM_RATE_LIMITED,) * 2,
                              (CLAIM_AUTH_ERROR,) * 2):
            with self.subTest(status):
                item = game(100 + len(status))
                self.patch(fc, "claim_free_license", lambda _sub, _s, st=status: (st, "detail"))
                self.single(item)
                self.assertEqual(self.engine.states[item.key][0], shown)
        self.assertEqual(len(self.handed), 1)

    def test_free_base_game_first(self) -> None:
        base, dlc = FreeItem(appid=7, name="Base", source="base"), game(1)
        self.patch(self.engine, "_base_verdict", lambda *_a: (SKIP_CAT_BASE_GAME, "needs base", True, base))
        self.patch(fc, "resolve_free_subid", lambda _appid, _s: (77, CLAIM_OK))
        asked: list[int] = []

        def claim(subid, _s):
            asked.append(subid)
            return (CLAIM_ERROR, "HTTP 500") if asked == [1001] else (CLAIM_OK, "")

        self.patch(fc, "claim_free_license", claim)
        self.single(dlc)
        self.assertEqual(asked, [1001, 77, 1001])
        self.assertEqual(self.engine.states[dlc.key][0], CLAIM_OK)
        self.assertTrue({1, 7} <= self.engine.history().appids)

    def test_missing_paid_base_game_is_skipped(self) -> None:
        self.settings.free_precheck = True
        self.patch(self.engine, "_base_verdict", lambda *_a: (SKIP_CAT_BASE_GAME, "needs base", True))
        self.patch(fc, "claim_free_license", mock.Mock(side_effect=AssertionError("must not ask")))
        self.single(game(1))
        self.assertEqual(self.engine.skipped_kinds(), {SKIP_CAT_BASE_GAME: 1})

    def test_needs_login(self) -> None:
        self.settings.free_steam_login_secure = ""
        self.assertFalse(self.engine.claim_single(game(1)))


class LiveTests(FreeEngineCase):
    """Finds from Steam's list of changes (v1.8.4)."""

    def setUp(self) -> None:
        super().setUp()
        self.settings.free_only_achievements = False
        self.settings.free_sort_by = "name_asc"
        self.finds = [fl.Find(1501, 501, "Zebra", found=5.0, achievements=1),
                      fl.Find(1502, 502, "Limited", ends=2**40, found=1.0, achievements=2)]
        for find in self.finds:
            find.found = time.time()
        self.engine.live._state.finds = {f.subid: f for f in self.finds}
        self.fill(game(1), game(2))
        self.claimed: list[int] = []

        def claim(subid, _session, *_a, **_kw):
            self.claimed.append(subid)
            return CLAIM_OK, ""

        self.patch(fe, "claim_free_license", claim)
        self.patch(fc, "claim_free_license", claim)

    def order(self) -> list[int]:
        return [e[0].appid for e in self.engine._build_view().entries]

    def test_finds_stand_in_front(self) -> None:
        self.assertEqual(self.order(), [502, 501, 1, 2])
        self.settings.free_live_first = "timed"
        self.assertEqual(self.order(), [502, 1, 2, 501])
        self.settings.free_live_first = "off"
        self.assertEqual(self.order(), [1, 2, 502, 501])

    def test_found_twice_is_listed_once(self) -> None:
        self.fill(FreeItem(appid=501, subid=1501, name="Zebra", achievements=1), game(1))
        self.assertEqual(self.order(), [502, 501, 1])

    def test_report(self) -> None:
        self.engine._live_look(fl.Look([self.finds[0]]))
        self.assertTrue(any("Zebra" in line for line in self.logged))
        self.assertTrue(any("Zebra" in str(d) for k, d in self.events if k == "notice"), self.events)
        self.assertEqual(self.claimed, [])
        self.events.clear()
        self.settings.free_live_tell = "timed"
        self.engine._live_look(fl.Look([self.finds[0]]))
        self.assertFalse([k for k, _d in self.events if k == "notice"])

    def test_claimer_takes_finds_first(self) -> None:
        self.patch(fc, "verify_session", lambda _session: (True, "tobi"))
        self.settings.free_window_limit = 0
        asked: list[int] = []
        real = fc.claim_free_batch

        def batch(*args, **kw):
            return real(*args, **{**kw, "claim_fn": lambda subid, _s: asked.append(subid) or (CLAIM_OK, "added")})

        self.patch(fc, "claim_free_batch", batch)
        self.run_claimer()
        self.assertEqual(asked[:2], [1502, 1501])
        self.assertEqual(sorted(asked), [1001, 1002, 1501, 1502])

    def test_added_without_start(self) -> None:
        self.settings.free_live_claim = True
        self.patch(self.engine, "_breathe", lambda: None)
        self.engine._live_look(fl.Look())
        self.assertEqual(self.claimed, [1502, 1501])
        self.assertFalse(self.engine.status.watching)
        self.engine._live_look(fl.Look())
        self.assertEqual(len(self.claimed), 2)

    def test_gives_up_on_a_find_after_three_tries(self) -> None:
        self.settings.free_live_claim = True
        self.patch(self.engine, "_breathe", lambda: None)
        tries = []
        self.patch(self.engine, "_watch_one", lambda item, *_a: tries.append(item.subid) or "")
        for _ in range(5):
            self.engine._live_look(fl.Look())
        self.assertEqual(len(tries), 6)

    def test_text_of_the_page(self) -> None:
        self.assertIn("listening", self.engine.live_text())
        self.engine.live.error = "no answer"
        self.assertIn("no answer", self.engine.live_text())
        self.settings.free_live = False
        self.engine.options_changed(["free_live"])
        self.assertNotIn("no answer", self.engine.live_text())


if __name__ == "__main__":
    unittest.main()
