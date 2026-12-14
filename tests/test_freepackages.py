"""Unit tests for Free Packages search, SteamDB SubID parsing, claiming, and cookie privacy."""

from __future__ import annotations

import http.client
import json
import struct
import sys
import tempfile
import threading
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.freepackages import (
    CLAIM_AUTH_ERROR,
    CLAIM_CHECKING,
    CLAIM_CLAIMING,
    CLAIM_ERROR,
    CLAIM_OK,
    CLAIM_OWNED,
    CLAIM_RATE_LIMITED,
    CLAIM_SKIPPED,
    SORT_MOST_ACHIEVEMENTS,
    ClaimedHistory,
    FreeItem,
    FreePackageCache,
    FreePackagesError,
    FreeSearchFilter,
    SteamWebSession,
    _interpret_claim_response,
    claim_free_batch,
    collect_store_candidates,
    extract_free_subid_from_store_html,
    filter_cache_key,
    load_claimed,
    load_free_cache,
    parse_search_results_html,
    parse_subid_import,
    preset_filter,
    probe_cooldown_ready,
    save_claimed,
    save_free_cache,
    search_free_store_page,
    stream_all_store_packages,
    verify_session,
)
from steam_idle.library import read_owned_package_ids


class FreePackagesTests(unittest.TestCase):
    def test_presets_and_query_params(self) -> None:
        all_p = preset_filter("all").to_query_params(start=0, count=50)
        self.assertEqual(all_p["maxprice"], "free")
        self.assertNotIn("category1", all_p)
        self.assertNotIn("category2", all_p)

        no_demos = preset_filter("no_demos").to_query_params()
        cats = no_demos["category1"].split(",")
        self.assertIn("998", cats)
        self.assertIn("21", cats)
        self.assertNotIn("10", cats)
        self.assertNotIn("category2", no_demos)

        no_demos_ach = preset_filter("no_demos_ach").to_query_params()
        self.assertNotIn("10", no_demos_ach["category1"].split(","))
        self.assertEqual(no_demos_ach["category2"], "22")

        games_ach = preset_filter("games_ach")
        games_ach.term = "puzzle"
        games_ach.sort_by = "Released_DESC"
        games_ach.only_trading_cards = True
        qp = games_ach.to_query_params(start=50, count=25)
        self.assertEqual(qp["category1"], "998")
        self.assertEqual(qp["category2"], "22,29")
        self.assertEqual(qp["term"], "puzzle")
        self.assertEqual(qp["sort_by"], "Released_DESC")
        self.assertEqual(qp["start"], "50")

    def test_parse_search_results_html(self) -> None:
        html = """
        <a href="https://store.steampowered.com/app/230410/" data-ds-appid="230410" class="search_result_row ds_collapse_flag">
            <span class="title">Warframe &amp; Friends</span>
        </a>
        <a href="https://store.steampowered.com/sub/199291/" data-ds-appid="230410" class="search_result_row">
            <span class="title">Duplicate App</span>
        </a>
        <a href="https://store.steampowered.com/app/2767030/" data-ds-appid="2767030" data-ds-packageid="555001" class="search_result_row">
            <span class="title">Marvel Rivals</span>
        </a>
        """
        items = parse_search_results_html(html)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0].appid, 230410)
        self.assertIsNone(items[0].subid)
        self.assertEqual(items[0].name, "Warframe & Friends")
        self.assertEqual(items[1].appid, 2767030)
        self.assertEqual(items[1].subid, 555001)
        self.assertEqual(items[1].name, "Marvel Rivals")

    def test_parse_subid_import_steamdb_script_and_plain(self) -> None:
        js_snippet = """
        (function() {
            var freePackages = [12345, 67890, 12345, 999999];
            var limit = 50;
            var delay = 3600;
            for (var i = 0; i < limit; i++) {}
        })();
        """
        self.assertEqual(parse_subid_import(js_snippet), [12345, 67890, 999999])

        urls = "https://steamdb.info/sub/11111/\nAddFreeLicense(22222)\ns/33333"
        self.assertEqual(parse_subid_import(urls), [11111, 22222, 33333])

        plain = "44444, 55555\n66666; 44444"
        self.assertEqual(parse_subid_import(plain), [44444, 55555, 66666])

    def test_extract_free_subid_from_store_html(self) -> None:
        self.assertEqual(
            extract_free_subid_from_store_html('<div class="game_area_already_owned">Owned</div>'),
            (None, CLAIM_OWNED),
        )
        self.assertEqual(
            extract_free_subid_from_store_html('<a href="javascript:AddFreeLicense( 777123, \'Test\' )">Add</a>'),
            (777123, "ok"),
        )
        self.assertEqual(
            extract_free_subid_from_store_html('<a href="/freelicense/addfreelicense/888456">Add</a>'),
            (888456, "ok"),
        )
        self.assertEqual(
            extract_free_subid_from_store_html("<html>no button</html>"),
            (None, "no_free_sub"),
        )

    def test_interpret_claim_response(self) -> None:
        self.assertEqual(_interpret_claim_response("[]", 200)[0], CLAIM_OK)
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 9}]', 200)[0], CLAIM_OWNED)
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 53}]', 200)[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response('{"success": 84}', 200)[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response('{"success": 2, "purchase_result_detail": 53}', 200)[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response('{"success": 2, "purchase_result_detail": 24}', 200)[0], CLAIM_SKIPPED)
        self.assertEqual(_interpret_claim_response("{}", 429)[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response("Server error", 500)[0], CLAIM_ERROR)
        self.assertEqual(_interpret_claim_response("Zu viele Anfragen, bitte versuchen Sie es später erneut.", 200)[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response("<html>login</html>", 200, "https://store.steampowered.com/login/")[0], CLAIM_AUTH_ERROR)
        self.assertEqual(_interpret_claim_response('{"success": 1}', 200)[0], CLAIM_OK)
        self.assertEqual(_interpret_claim_response('{"error": "You already own this item"}', 200)[0], CLAIM_OWNED)

    def test_consecutive_errors_trigger_cooldown_and_do_not_bury_subids(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        queue = [
            FreeItem(appid=1, subid=101, name="A"),
            FreeItem(appid=2, subid=102, name="B"),
            FreeItem(appid=3, subid=103, name="C"),
            FreeItem(appid=4, subid=104, name="D"),
        ]
        events: list[tuple[str, str]] = []
        stats = claim_free_batch(
            preset_filter("all"),
            session,
            set(),
            set(),
            history,
            preloaded_items=queue,
            use_store_search=False,
            request_delay=0.0,
            on_item_event=lambda it, st, _d: events.append((it.name, st)),
            claim_fn=lambda *_: (CLAIM_ERROR, "HTTP 500"),
        )
        self.assertTrue(stats.rate_limited)
        self.assertEqual(stats.errors, 3)
        self.assertEqual(history.subids, set())  # NEVER buried in history!
        self.assertIn(("C", CLAIM_RATE_LIMITED), events)
        # ALL rejected items (A, B, C) plus D stay at the front of the queue to retry from the start after cooldown
        self.assertEqual([it.subid for it in queue], [101, 102, 103, 104])

    def test_collect_store_candidates_sorts_by_most_achievements_desc(self) -> None:
        flt = preset_filter("no_demos_ach")
        self.assertEqual(flt.sort_by, SORT_MOST_ACHIEVEMENTS)
        self.assertNotIn("sort_by", flt.to_query_params())

        def fake_search(_flt, start, _count):
            all_items = [
                FreeItem(appid=10, name="Low"),
                FreeItem(appid=20, name="Huge"),
                FreeItem(appid=30, name="Medium"),
                FreeItem(appid=40, name="Owned"),
            ]
            return len(all_items), all_items[start:]

        total, items, _off, exhausted = collect_store_candidates(
            flt,
            pool_size=10,
            owned_appids={40},
            search_fn=fake_search,
            ach_fn=lambda ids: {10: 5, 20: 512, 30: 88},
        )
        self.assertEqual(total, 4)
        self.assertTrue(exhausted)
        self.assertEqual([(it.appid, it.achievements) for it in items], [(20, 512), (30, 88), (10, 5)])

    def test_verify_session_and_cookie_jar(self) -> None:
        sess = SteamWebSession("old_sess", "fake_login")
        sess.build_opener()
        self.assertEqual(sess.current_sessionid(), "old_sess")

        class FakeResp:
            def __init__(self, html: str, url: str = "https://store.steampowered.com/account/licenses/") -> None:
                self._html = html
                self._url = url
            def read(self) -> bytes:
                return self._html.encode("utf-8")
            def geturl(self) -> str:
                return self._url
            def __enter__(self):
                return self
            def __exit__(self, *a):
                return False

        ok, name = verify_session(
            sess,
            opener=lambda req, timeout=20: FakeResp(
                '<span id="account_pulldown">Rheinwolf</span><script>g_sessionID = "abcdef123456";</script>'
            ),
        )
        self.assertTrue(ok)
        self.assertEqual(name, "Rheinwolf")
        self.assertEqual(sess.sessionid, "abcdef123456")

        ok2, _reason = verify_session(
            sess,
            opener=lambda req, timeout=20: FakeResp("<html>login</html>", "https://store.steampowered.com/login/"),
        )
        self.assertFalse(ok2)

    def test_claim_free_batch_import_store_rate_limit_and_history(self) -> None:
        session = SteamWebSession("sess123", "login456")
        history = ClaimedHistory(subids={1001})
        owned_apps = {20}
        owned_subs = {1002}
        claimed_calls: list[int] = []

        def fake_search(_flt, start, _count):
            all_items = [
                FreeItem(appid=20, name="Already Owned"),
                FreeItem(appid=21, name="Game A"),
                FreeItem(appid=22, name="Game B"),
                FreeItem(appid=23, name="Game C"),
            ]
            return len(all_items), all_items[start:]

        def fake_resolve(appid, _sess):
            return {21: (2021, "ok"), 22: (2022, "ok"), 23: (2023, "ok")}[appid]

        def fake_claim(subid, _sess):
            claimed_calls.append(subid)
            if subid == 2022:
                return CLAIM_RATE_LIMITED, "HTTP 429"
            return CLAIM_OK, "added"

        stats = claim_free_batch(
            preset_filter("games_ach"),
            session,
            owned_apps,
            owned_subs,
            history,
            imported_subids=[1001, 1002, 1003],
            use_store_search=True,
            batch_size=10,
            request_delay=0.0,
            search_fn=fake_search,
            resolve_fn=fake_resolve,
            claim_fn=fake_claim,
        )
        # 1001 (history) + 1002 (owned) skipped; 1003 claimed; app 20 owned; 2021 claimed; 2022 hit rate limit!
        self.assertEqual(claimed_calls, [1003, 2021, 2022])
        self.assertEqual(stats.claimed, 2)
        self.assertEqual(stats.already_owned, 3)
        self.assertTrue(stats.rate_limited)
        self.assertFalse(stats.auth_error)
        self.assertIn(1003, history.subids)
        self.assertIn(2021, history.subids)
        self.assertNotIn(2022, history.subids)  # rate-limited subid must be retried next cycle

    def test_claim_free_batch_respects_stop_event(self) -> None:
        stop = threading.Event()
        stop.set()
        stats = claim_free_batch(
            preset_filter("all"),
            SteamWebSession("s", "l"),
            set(),
            set(),
            ClaimedHistory(),
            imported_subids=[111, 222],
            use_store_search=False,
            stop_event=stop,
            claim_fn=lambda *_: (CLAIM_OK, "ok"),
        )
        self.assertEqual(stats.claimed, 0)

    def test_save_settings_hides_cookies_unless_opted_in(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "config.json"
            s = Settings(
                free_save_cookies=False,
                free_sessionid="secret_sess",
                free_steam_login_secure="secret_login",
            )
            save_settings(s, cfg_path)
            raw = json.loads(cfg_path.read_text(encoding="utf-8"))
            self.assertEqual(raw["free_sessionid"], "")
            self.assertEqual(raw["free_steam_login_secure"], "")

            s.free_save_cookies = True
            save_settings(s, cfg_path)
            reloaded = load_settings(cfg_path)
            self.assertEqual(reloaded.free_sessionid, "secret_sess")
            self.assertEqual(reloaded.free_steam_login_secure, "secret_login")

    def test_claimed_history_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "claimed_free.json"
            save_claimed(ClaimedHistory(subids={5, 10}, appids={440, 730}), p)
            loaded = load_claimed(p)
            self.assertEqual(loaded.subids, {5, 10})
            self.assertEqual(loaded.appids, {440, 730})

    def test_read_owned_package_ids_v28(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp)
            (steam / "appcache").mkdir(parents=True)
            # Minimal valid packageinfo.vdf v28 with package 0 (ignored) and packages 42 & 999
            buf = bytearray(struct.pack("<II", 0x06565528, 1))
            for pkgid in (0, 42, 999):
                buf += struct.pack("<I", pkgid)
                buf += b"\x00" * 32  # sha1(20) + change_number(4) + pics_token(8)
                # Empty binary VDF root table terminated by 0x08
                buf += b"\x08"
            buf += struct.pack("<I", 0xFFFFFFFF)
            (steam / "appcache" / "packageinfo.vdf").write_bytes(bytes(buf))
            self.assertEqual(read_owned_package_ids(steam), {42, 999})

    def test_cooldown_restores_all_rejected_items_to_front_for_retry(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        owned_apps: set[int] = set()
        owned_subs: set[int] = set()
        # A & B succeed; C, D, E fail with HTTP 500 triggering 3-consecutive-error cooldown; F untouched
        queue = [
            FreeItem(appid=1, subid=101, name="Game A", achievements=500),
            FreeItem(appid=2, subid=102, name="Game B", achievements=400),
            FreeItem(appid=3, subid=103, name="Game C", achievements=300),
            FreeItem(appid=4, subid=104, name="Game D", achievements=200),
            FreeItem(appid=5, subid=105, name="Game E", achievements=100),
            FreeItem(appid=6, subid=106, name="Game F", achievements=50),
        ]
        events: list[tuple[int, str]] = []

        def fake_claim_cd(subid, _sess):
            if subid in (101, 102):
                return CLAIM_OK, "added"
            return CLAIM_ERROR, "HTTP 500 (Steam rejected)"

        stats = claim_free_batch(
            preset_filter("games_ach"),
            session,
            owned_apps,
            owned_subs,
            history,
            preloaded_items=queue,
            use_store_search=False,
            batch_size=10,
            request_delay=0.0,
            claim_fn=fake_claim_cd,
            on_item_event=lambda it, st, _d: events.append((it.subid or 0, st)),
        )
        self.assertTrue(stats.rate_limited)
        self.assertEqual(stats.claimed, 2)
        self.assertEqual([it.subid for it in stats.rejected_items], [103, 104, 105])
        # ALL 3 rejected items must be restored to the VERY FRONT in original order!
        self.assertEqual([it.subid for it in queue], [103, 104, 105, 106])
        self.assertEqual(history.subids, {101, 102})
        # All 3 consecutive rejected items should also have been marked rate_limited in UI events
        cd_subids = {sid for sid, st in events if st == CLAIM_RATE_LIMITED}
        self.assertEqual(cd_subids, {103, 104, 105})

        # After cooldown ends, next batch retries right from C (103) through F (106)!
        retry_calls: list[int] = []

        def fake_claim_ok(subid, _sess):
            retry_calls.append(subid)
            return CLAIM_OK, "added"

        stats2 = claim_free_batch(
            preset_filter("games_ach"),
            session,
            owned_apps,
            owned_subs,
            history,
            preloaded_items=queue,
            use_store_search=False,
            batch_size=10,
            request_delay=0.0,
            claim_fn=fake_claim_ok,
        )
        self.assertEqual(retry_calls, [103, 104, 105, 106])
        self.assertEqual(stats2.claimed, 4)
        self.assertTrue(stats2.exhausted)
        self.assertEqual(history.subids, {101, 102, 103, 104, 105, 106})

    def test_probe_cooldown_ready_behavior(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        owned_apps: set[int] = set()
        owned_subs: set[int] = set()
        candidates = [
            FreeItem(appid=10, subid=210, name="First Rejected", achievements=300),
            FreeItem(appid=11, subid=211, name="Second Rejected", achievements=200),
        ]

        # 1. Still in cooldown -> sends exactly 1 claim call, does NOT mutate history
        calls1: list[int] = []
        outcome, item, _det = probe_cooldown_ready(
            candidates, session, owned_apps, owned_subs, history,
            claim_fn=lambda sid, _s: (calls1.append(sid) or (CLAIM_RATE_LIMITED, "code 53")),
        )
        self.assertEqual(outcome, "still_cooldown")
        self.assertEqual(calls1, [210])
        self.assertEqual(item.subid if item else None, 210)
        self.assertEqual(history.subids, set())

        # 2. First candidate was claimed manually elsewhere -> skips owned and unlocks on 2nd!
        calls2: list[int] = []

        def claim_owned_then_ok(sid, _s):
            calls2.append(sid)
            if sid == 210:
                return CLAIM_OWNED, "already owned (code 9)"
            return CLAIM_OK, "added"

        outcome2, item2, _det2 = probe_cooldown_ready(
            candidates, session, owned_apps, owned_subs, history,
            claim_fn=claim_owned_then_ok,
        )
        self.assertEqual(outcome2, "ready_claimed")
        self.assertEqual(calls2, [210, 211])
        self.assertEqual(item2.subid if item2 else None, 211)
        self.assertEqual(history.subids, {210, 211})

        # 3. Auth error stops cleanly
        outcome3, _item3, _det3 = probe_cooldown_ready(
            [FreeItem(appid=12, subid=212, name="Third")], session, owned_apps, owned_subs, history,
            claim_fn=lambda _sid, _s: (CLAIM_AUTH_ERROR, "session expired"),
        )
        self.assertEqual(outcome3, "auth_error")

    def test_cooldown_probe_settings_roundtrip_and_clamp(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "config.json"
            s = Settings(free_cooldown_probe_enabled=False, free_cooldown_probe_seconds=5)
            save_settings(s, cfg_path)
            reloaded = load_settings(cfg_path)
            self.assertFalse(reloaded.free_cooldown_probe_enabled)
            self.assertEqual(reloaded.free_cooldown_probe_seconds, 15)  # clamped to minimum 15s

            s2 = Settings(free_cooldown_probe_enabled=True, free_cooldown_probe_seconds=90)
            save_settings(s2, cfg_path)
            reloaded2 = load_settings(cfg_path)
            self.assertTrue(reloaded2.free_cooldown_probe_enabled)
            self.assertEqual(reloaded2.free_cooldown_probe_seconds, 90)

    def test_stream_all_store_packages_caches_resumes_and_sorts_live(self) -> None:
        flt = preset_filter("no_demos_ach")
        all_items = [
            FreeItem(appid=100 + i, name=f"Free Game {i}")
            for i in range(1, 26)
        ]
        ach_counts = {100 + i: i * 10 for i in range(1, 26)}  # later pages have HIGHER achievements!
        pages_seen: list[tuple[int, int, int]] = []
        stop = threading.Event()

        def fake_search(_f, start, count):
            return len(all_items), [FreeItem(appid=it.appid, name=it.name) for it in all_items[start:start + count]]

        with tempfile.TemporaryDirectory() as tmp:
            cache_file = Path(tmp) / "free_cache.json"
            cache = FreePackageCache()

            # Pause right after page 1 (first 10 items)
            def on_page_stop(loaded, total, _new, sorted_all, complete):
                pages_seen.append((loaded, total, sorted_all[0].achievements or 0))
                if loaded >= 10:
                    stop.set()

            entry1 = stream_all_store_packages(
                flt, cache, cache_path=cache_file, page_size=10, page_delay=0.0,
                stop_event=stop, on_page=on_page_stop, search_fn=fake_search,
                ach_fn=lambda ids: {a: ach_counts[a] for a in ids},
            )
            self.assertFalse(entry1.complete)
            self.assertEqual(len(entry1.items), 10)
            self.assertEqual(entry1.next_offset, 10)
            self.assertTrue(cache_file.is_file())

            # Reload from disk and resume streaming from offset=10 -> 25!
            cache2 = load_free_cache(cache_file)
            self.assertEqual(len(cache2.searches[filter_cache_key(flt)].items), 10)
            entry2 = stream_all_store_packages(
                flt, cache2, cache_path=cache_file, page_size=10, page_delay=0.0,
                search_fn=fake_search,
                ach_fn=lambda ids: {a: ach_counts[a] for a in ids},
            )
            self.assertTrue(entry2.complete)
            self.assertEqual(len(entry2.items), 25)
            # Item 125 (250 achievements) from page 3 must now rank #1!
            self.assertEqual((entry2.items[0].appid, entry2.items[0].achievements), (125, 250))
            self.assertEqual((entry2.items[-1].appid, entry2.items[-1].achievements), (101, 10))

    def test_claim_free_batch_nonstop_and_dynamic_item_provider(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        owned_apps: set[int] = set()
        owned_subs: set[int] = set()
        # Simulate live streaming: starts with 2 items, and a 999-achievement item arrives mid-run!
        live_pool = [
            FreeItem(appid=1, subid=1001, name="Game 1", achievements=50),
            FreeItem(appid=2, subid=1002, name="Game 2", achievements=20),
        ]
        claimed_order: list[int] = []

        def provider(attempted: set[str]):
            for it in live_pool:
                if it.key not in attempted and it.subid not in history.subids:
                    return it
            return None

        def fake_claim(subid, _s):
            claimed_order.append(subid)
            if subid == 1001:
                # Streamer just found a 999-achievement game and sorted it to #1!
                live_pool.insert(0, FreeItem(appid=99, subid=1099, name="Mega Ach", achievements=999))
            return CLAIM_OK, "added"

        stats = claim_free_batch(
            preset_filter("games_ach"),
            session, owned_apps, owned_subs, history,
            item_provider=provider,
            use_store_search=False,
            batch_size=0,  # 0 = nonstop (no artificial X/50 cap!)
            request_delay=0.0,
            claim_fn=fake_claim,
        )
        # Picked up 1001, then immediately grabbed the newly streamed #1 (1099), then 1002!
        self.assertEqual(claimed_order, [1001, 1099, 1002])
        self.assertEqual(stats.claimed, 3)
        self.assertTrue(stats.exhausted)

    def test_search_free_store_page_retryable_errors(self) -> None:
        flt = preset_filter("no_demos_ach")

        def raise_429(_req, timeout=20):
            raise urllib.error.HTTPError(
                "https://store.steampowered.com/search/results/",
                429, "Too Many Requests", {"Retry-After": "45"}, None,
            )

        with self.assertRaises(FreePackagesError) as ctx429:
            search_free_store_page(flt, opener=raise_429)
        self.assertEqual(ctx429.exception.status_code, 429)
        self.assertEqual(ctx429.exception.retry_after, 45.0)
        self.assertTrue(ctx429.exception.retryable)

        def raise_incomplete(_req, timeout=20):
            raise http.client.IncompleteRead(b"partial")

        with self.assertRaises(FreePackagesError) as ctx_inc:
            search_free_store_page(flt, opener=raise_incomplete)
        self.assertTrue(ctx_inc.exception.retryable)

    def test_stream_all_store_packages_survives_429_transient_and_empty_pages(self) -> None:
        flt = preset_filter("no_demos_ach")
        all_items = [FreeItem(appid=500 + i, name=f"Game {i}") for i in range(1, 31)]
        state = {"rl_left": 6, "err_left": 2, "empty_left": 2}
        waits: list[tuple[str, int, int]] = []

        def flaky_search(_f, start, count):
            # Hit 6 consecutive HTTP 429s mid-scan (would have aborted after 4 under old 30s cap!)
            if start == 10 and state["rl_left"] > 0:
                state["rl_left"] -= 1
                raise FreePackagesError("HTTP Error 429: Too Many Requests", status_code=429, retryable=True)
            # Hit 2 transient 503 errors at offset 20
            if start == 20 and state["err_left"] > 0:
                state["err_left"] -= 1
                raise FreePackagesError("HTTP Error 503: Service Unavailable", status_code=503, retryable=True)
            # Hit 2 transient empty pages mid-catalog at offset 10 (total=30)
            if start == 10 and state["empty_left"] > 0:
                state["empty_left"] -= 1
                return len(all_items), []
            return len(all_items), [FreeItem(appid=it.appid, name=it.name) for it in all_items[start:start + count]]

        with tempfile.TemporaryDirectory() as tmp:
            cache_file = Path(tmp) / "free_cache.json"
            cache = FreePackageCache()
            entry = stream_all_store_packages(
                flt,
                cache,
                cache_path=cache_file,
                page_size=10,
                page_delay=0.0,
                rate_limit_backoff_base=0.0,
                transient_backoff_base=0.0,
                fetch_achievements=False,
                search_fn=flaky_search,
                on_wait=lambda kind, _rem, att, loaded, _tot: waits.append((kind, att, loaded)),
            )
            self.assertTrue(entry.complete)
            self.assertEqual(len(entry.items), 30)
            self.assertEqual(sum(1 for k, _, _ in waits if k == "rate_limit"), 6)
            self.assertEqual(sum(1 for k, _, _ in waits if k == "retry"), 4)
            # Cache persisted safely across rate-limit waits
            reloaded = load_free_cache(cache_file)
            self.assertEqual(len(reloaded.searches[filter_cache_key(flt)].items), 30)

    def test_stream_all_uses_deterministic_sort_and_upgrades_legacy_cache(self) -> None:
        from steam_idle.freepackages import CachedSearch

        flt = preset_filter("no_demos")  # sort_by == "" (Relevance)
        self.assertEqual(flt.sort_by, "")
        all_items = [FreeItem(appid=700 + i, name=f"Title {i}") for i in range(1, 21)]
        seen_sort_keys: list[str] = []

        def fake_search(qflt, start, count):
            seen_sort_keys.append(qflt.sort_by)
            return len(all_items), [FreeItem(appid=it.appid, name=it.name) for it in all_items[start:start + count]]

        with tempfile.TemporaryDirectory() as tmp:
            cache_file = Path(tmp) / "free_cache.json"
            # Legacy non-deterministic cache that stopped with 10/20 items marked complete=True
            cache = FreePackageCache(
                achievements={701: 99},
                searches={
                    filter_cache_key(flt): CachedSearch(
                        total=20, next_offset=20, complete=True, deterministic=False,
                        items=[FreeItem(appid=700 + i, name=f"Title {i}") for i in range(1, 11)],
                    )
                },
            )
            entry = stream_all_store_packages(
                flt, cache, cache_path=cache_file, page_size=10, page_delay=0.0,
                fetch_achievements=False, search_fn=fake_search,
            )
            # Automatically switched to deterministic Released_DESC and filled all 20 unique items!
            self.assertTrue(entry.complete)
            self.assertTrue(entry.deterministic)
            self.assertEqual(len(entry.items), 20)
            self.assertEqual(seen_sort_keys, ["Released_DESC", "Released_DESC"])
            self.assertEqual(cache.achievements[701], 99)

    def test_single_unclaimable_item_auto_skipped_after_three_confirmed_rejections(self) -> None:
        """Exact Easy Quiz scenario: 1 broken/region-locked game fails 3x while working games succeed."""
        from steam_idle.freepackages import SKIP_CAT_REJECTED

        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        catalog = [
            FreeItem(appid=100, subid=650847, name="Easy Quiz - This One Is Free"),
            FreeItem(appid=101, subid=1001, name="EAT THE RICH"),
            FreeItem(appid=102, subid=1002, name="Endless Furry Ping-Pong"),
            FreeItem(appid=103, subid=1003, name="Geobeast"),
            FreeItem(appid=104, subid=1004, name="God of Fortune"),
        ]
        calls: list[int] = []

        def provider(attempted: set[str]):
            for it in catalog:
                if it.subid in history.subids or it.appid in history.appids or it.key in attempted:
                    continue
                return it
            return None

        def fake_claim(subid: int, _sess):
            calls.append(subid)
            if subid == 650847:
                return CLAIM_ERROR, "HTTP 500 (Steam rejected – possible cooldown)"
            return CLAIM_OK, "added"

        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            item_provider=provider, use_store_search=False,
            batch_size=0, request_delay=0.0, max_item_rejections=3,
            claim_fn=fake_claim,
        )
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.claimed, 4)
        self.assertEqual(stats.skipped, 1)
        # Easy Quiz tried 3 times interleaved with working games, then auto-skipped!
        self.assertEqual(calls.count(650847), 3)
        self.assertIn(650847, history.subids)
        self.assertIn("app:100", history.skipped)
        entry = history.skipped["app:100"]
        self.assertEqual(entry.category, SKIP_CAT_REJECTED)
        self.assertEqual(entry.attempts, 3)
        self.assertIn("HTTP 500", entry.reason)
        self.assertEqual(stats.rejected_items, [])
        self.assertNotIn("app:100", history.fail_counts)

    def test_transient_single_error_succeeds_on_retry_and_clears_fail_count(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        queue = [
            FreeItem(appid=10, subid=5010, name="Flaky Once"),
            FreeItem(appid=11, subid=5011, name="Steady A"),
            FreeItem(appid=12, subid=5012, name="Steady B"),
        ]
        flaky_attempts = [0]

        def fake_claim(subid: int, _sess):
            if subid == 5010:
                flaky_attempts[0] += 1
                if flaky_attempts[0] == 1:
                    return CLAIM_ERROR, "HTTP 500"
            return CLAIM_OK, "added"

        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            preloaded_items=queue, use_store_search=False,
            batch_size=10, request_delay=0.0, max_item_rejections=3,
            claim_fn=fake_claim,
        )
        self.assertEqual(flaky_attempts[0], 2)
        self.assertEqual(stats.claimed, 3)
        self.assertEqual(stats.skipped, 0)
        self.assertEqual(history.skipped, {})
        self.assertEqual(history.fail_counts, {})
        self.assertEqual(history.subids, {5010, 5011, 5012})

    def test_real_cooldown_never_increments_fail_counts_or_falsely_skips(self) -> None:
        """Repeated 3-error cooldown passes (e.g. 1-min cooldown) must NEVER falsely skip valid games."""
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        queue = [
            FreeItem(appid=1, subid=101, name="Kicking Upwards"),
            FreeItem(appid=2, subid=102, name="Koruxa- IDLE RPG"),
            FreeItem(appid=3, subid=103, name="LaVonne's Bouncing Idle"),
            FreeItem(appid=4, subid=104, name="Valid Next"),
        ]
        for _ in range(5):
            stats = claim_free_batch(
                preset_filter("all"), session, set(), set(), history,
                preloaded_items=queue, use_store_search=False,
                batch_size=0, request_delay=0.0, max_item_rejections=3,
                claim_fn=lambda *_: (CLAIM_ERROR, "HTTP 500"),
            )
            self.assertTrue(stats.rate_limited)
            self.assertEqual(stats.skipped, 0)
            self.assertEqual(history.skipped, {})
            self.assertEqual(history.fail_counts, {})
            self.assertEqual(history.subids, set())
            self.assertEqual([it.subid for it in queue], [101, 102, 103, 104])

    def test_cross_batch_rolling_slot_skips_after_three_passes(self) -> None:
        """If only 1 rolling slot opens per pass after Easy Quiz fails, fail_counts persists across passes."""
        from steam_idle.freepackages import SKIP_CAT_REJECTED

        session = SteamWebSession("s", "l")
        with tempfile.TemporaryDirectory() as tmp:
            hist_path = Path(tmp) / "claimed_free.json"
            catalog = [
                FreeItem(appid=200, subid=650847, name="Easy Quiz"),
                FreeItem(appid=201, subid=2001, name="Slot 1 Game"),
                FreeItem(appid=202, subid=2002, name="Slot 2 Game"),
                FreeItem(appid=203, subid=2003, name="Slot 3 Game"),
                FreeItem(appid=204, subid=2004, name="Cooldown A"),
                FreeItem(appid=205, subid=2005, name="Cooldown B"),
                FreeItem(appid=206, subid=2006, name="Cooldown C"),
            ]
            for pass_idx, allowed_sub in enumerate((2001, 2002, 2003), start=1):
                history = load_claimed(hist_path)

                def provider(attempted: set[str], h=history):
                    for it in catalog:
                        if it.subid in h.subids or it.appid in h.appids or it.key in attempted:
                            continue
                        return it
                    return None

                def claim_one(subid: int, _sess, ok_sub=allowed_sub):
                    if subid == ok_sub:
                        return CLAIM_OK, "added"
                    return CLAIM_ERROR, "HTTP 500"

                stats = claim_free_batch(
                    preset_filter("all"), session, set(), set(), history,
                    item_provider=provider, use_store_search=False,
                    batch_size=0, request_delay=0.0, max_item_rejections=3,
                    save_history=lambda h: save_claimed(h, hist_path),
                    claim_fn=claim_one,
                )
                self.assertEqual(stats.claimed, 1)
                reloaded = load_claimed(hist_path)
                if pass_idx < 3:
                    self.assertEqual(reloaded.fail_counts.get("app:200"), pass_idx)
                    self.assertNotIn("app:200", reloaded.skipped)
                else:
                    self.assertIn("app:200", reloaded.skipped)
                    self.assertEqual(reloaded.skipped["app:200"].category, SKIP_CAT_REJECTED)
                    self.assertNotIn("app:200", reloaded.fail_counts)

    def test_claimed_history_skipped_roundtrip_legacy_compat_and_unskip(self) -> None:
        from steam_idle.freepackages import SKIP_CAT_BASE_GAME, SKIP_CAT_REJECTED

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "claimed_free.json"
            # Legacy v0.24 file (no 'skipped' or 'fail_counts' keys)
            p.write_text('{"subids": [10], "appids": [20]}\n', encoding="utf-8")
            legacy = load_claimed(p)
            self.assertEqual(legacy.subids, {10})
            self.assertEqual(legacy.appids, {20})
            self.assertEqual(legacy.skipped, {})
            self.assertEqual(legacy.fail_counts, {})

            # Record skipped entries & fail_counts, roundtrip, then unskip
            it_rej = FreeItem(appid=301, subid=401, name="Region Locked")
            it_dlc = FreeItem(appid=302, subid=402, name="Free DLC")
            legacy.record_skipped(it_rej, "3× rejected (HTTP 500)", category=SKIP_CAT_REJECTED, attempts=3)
            legacy.record_skipped(it_dlc, "base game required (code 24)")
            legacy.fail_counts["app:999"] = 2
            save_claimed(legacy, p)

            loaded = load_claimed(p)
            self.assertEqual(len(loaded.skipped), 2)
            self.assertEqual(loaded.skipped["app:301"].category, SKIP_CAT_REJECTED)
            self.assertEqual(loaded.skipped["app:301"].attempts, 3)
            self.assertEqual(loaded.skipped["app:302"].category, SKIP_CAT_BASE_GAME)
            self.assertEqual(loaded.fail_counts, {"app:999": 2})

            # Unskip only rejected items -> DLC stays skipped, rejected item re-enabled!
            n = loaded.unskip_category(SKIP_CAT_REJECTED)
            self.assertEqual(n, 1)
            self.assertNotIn("app:301", loaded.skipped)
            self.assertNotIn(401, loaded.subids)
            self.assertNotIn(301, loaded.appids)
            self.assertIn("app:302", loaded.skipped)

            # Settings free_max_item_rejections roundtrip & clamping
            cfg_path = Path(tmp) / "config.json"
            save_settings(Settings(free_max_item_rejections=99), cfg_path)
            self.assertEqual(load_settings(cfg_path).free_max_item_rejections, 20)
            save_settings(Settings(free_max_item_rejections=0), cfg_path)
            self.assertEqual(load_settings(cfg_path).free_max_item_rejections, 0)

    def test_gui_clickable_skipped_dialog_isolated(self) -> None:
        import os
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger
        from steam_idle.freepackages import SKIP_CAT_BASE_GAME, SKIP_CAT_REJECTED

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                hist = ClaimedHistory()
                hist.record_skipped(
                    FreeItem(appid=501, subid=650847, name="Easy Quiz - This One Is Free"),
                    "3× rejected by Steam (HTTP 500)", category=SKIP_CAT_REJECTED, attempts=3,
                )
                hist.record_skipped(
                    FreeItem(appid=502, subid=650848, name="Some Free DLC"),
                    "base game required (code 24)", category=SKIP_CAT_BASE_GAME,
                )
                save_claimed(hist, cfg.CLAIMED_FREE_FILE)

                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    self.assertIn("2", app.free_card_vars["free_card_skipped"].get())
                    win = app.on_show_skipped_free_dialog()
                    tree = win._skipped_tree
                    self.assertEqual(len(tree.get_children()), 2)
                    # Re-enable all rejected items -> Easy Quiz removed, DLC stays!
                    win._retry_all_rejected()
                    self.assertEqual(len(tree.get_children()), 1)
                    self.assertIn("1", app.free_card_vars["free_card_skipped"].get())
                    self.assertNotIn("app:501", load_claimed(cfg.CLAIMED_FREE_FILE).skipped)
                    self.assertIn("app:502", load_claimed(cfg.CLAIMED_FREE_FILE).skipped)
                    win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)

    def test_gui_manual_skip_and_unskip_live_overlay_isolated(self) -> None:
        import os
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger
        from steam_idle.freepackages import SKIP_CAT_MANUAL

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    easy = FreeItem(appid=777, subid=650847, name="Easy Quiz - This One Is Free")
                    with app._free_lock:
                        app._free_catalog_items = [easy]

                    # Manually skip item -> saved as SKIP_CAT_MANUAL and visible in Skipped dialog
                    entry = app._manual_skip_free_item(easy)
                    self.assertEqual(entry.category, SKIP_CAT_MANUAL)
                    persisted = load_claimed(cfg.CLAIMED_FREE_FILE)
                    self.assertIn("app:777", persisted.skipped)
                    self.assertEqual(persisted.skipped["app:777"].category, SKIP_CAT_MANUAL)
                    self.assertIn(650847, persisted.subids)

                    # Live overlay immediately updates an already-running pipeline's in-memory history!
                    live_hist = ClaimedHistory()
                    app._apply_manual_skip_overlay(live_hist)
                    self.assertIn("app:777", live_hist.skipped)
                    self.assertIn(650847, live_hist.subids)

                    win = app.on_show_skipped_free_dialog()
                    self.assertEqual(len(win._skipped_tree.get_children()), 1)
                    first_iid = win._skipped_tree.get_children()[0]
                    vals = win._skipped_tree.item(first_iid, "values")
                    self.assertEqual(vals[1], "Easy Quiz - This One Is Free")

                    # Undo manual skip -> removed from disk, live overlay, and open dialog!
                    removed = app._unskip_free_item("app:777")
                    self.assertIsNotNone(removed)
                    self.assertEqual(len(win._skipped_tree.get_children()), 0)
                    self.assertNotIn("app:777", load_claimed(cfg.CLAIMED_FREE_FILE).skipped)
                    app._apply_manual_skip_overlay(live_hist)
                    self.assertNotIn("app:777", live_hist.skipped)
                    self.assertNotIn(650847, live_hist.subids)
                    win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)

    def test_cluster_of_ten_broken_packages_at_top_auto_skips_without_cooldown(self) -> None:
        """Even 10 back-to-back geo-blocked packages at the top must auto-skip cleanly without deadlocking."""
        from steam_idle.freepackages import SKIP_CAT_REJECTED

        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        broken = [FreeItem(appid=100 + i, subid=9000 + i, name=f"Blocked #{i}") for i in range(1, 11)]
        good = [FreeItem(appid=200 + i, subid=8000 + i, name=f"Good #{i}") for i in range(1, 25)]
        catalog = broken + good
        broken_subs = {it.subid for it in broken}

        def provider(attempted: set[str]):
            for it in catalog:
                if it.subid in history.subids or it.appid in history.appids or it.key in attempted:
                    continue
                return it
            return None

        def deep_probe(exclude: set[str]):
            pool = [
                it for it in catalog
                if it.subid not in history.subids and it.appid not in history.appids and it.key not in exclude
            ]
            if not pool:
                return None
            fresh = [c for c in pool if history.fail_counts.get(c.key, 0) == 0]
            src = fresh if fresh else pool
            return src[min(15, len(src) - 1)]

        def fake_claim(subid: int, _sess):
            if subid in broken_subs:
                return CLAIM_ERROR, "HTTP 500 (Steam rejected – possible cooldown)"
            return CLAIM_OK, "added"

        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            item_provider=provider, deep_probe_provider=deep_probe,
            use_store_search=False, batch_size=0, request_delay=0.0,
            max_item_rejections=3, claim_fn=fake_claim,
        )
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.claimed, 24)
        self.assertEqual(stats.skipped, 10)
        self.assertEqual(len(history.skipped), 10)
        for b in broken:
            self.assertIn(b.key, history.skipped)
            self.assertEqual(history.skipped[b.key].category, SKIP_CAT_REJECTED)
            self.assertEqual(history.skipped[b.key].attempts, 3)
        self.assertEqual(history.fail_counts, {})
        self.assertEqual(stats.rejected_items, [])

    def test_deep_sanity_probe_confirms_real_cooldown_with_zero_false_skips(self) -> None:
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        catalog = [FreeItem(appid=300 + i, subid=7000 + i, name=f"Game #{i}") for i in range(1, 26)]

        def provider(attempted: set[str]):
            for it in catalog:
                if it.subid in history.subids or it.key in attempted:
                    continue
                return it
            return None

        def deep_probe(exclude: set[str]):
            pool = [it for it in catalog if it.subid not in history.subids and it.key not in exclude]
            return pool[min(15, len(pool) - 1)] if pool else None

        last_event_by_key: dict[str, str] = {}
        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            item_provider=provider, deep_probe_provider=deep_probe,
            use_store_search=False, batch_size=0, request_delay=0.0,
            max_item_rejections=3,
            on_item_event=lambda it, st, _d: last_event_by_key.__setitem__(it.key, st),
            claim_fn=lambda *_: (CLAIM_ERROR, "HTTP 500"),
        )
        self.assertTrue(stats.rate_limited)
        self.assertEqual(stats.claimed, 0)
        self.assertEqual(stats.skipped, 0)
        self.assertEqual(history.skipped, {})
        self.assertEqual(history.fail_counts, {})
        self.assertEqual(history.subids, set())
        # Failed random sanity probes MUST reset to "waiting" (NEVER stay stuck in CLAIM_CLAIMING!)
        for k, final_st in last_event_by_key.items():
            self.assertNotEqual(final_st, CLAIM_CLAIMING, f"Probe {k} left stuck in CLAIM_CLAIMING!")
        self.assertIn("waiting", last_event_by_key.values())

    def test_random_sanity_probe_recovers_when_first_random_pick_is_also_blocked(self) -> None:
        """Even if random probe #1 unluckily picks ANOTHER blocked package, probe #2 picks a fresh one and succeeds."""
        from steam_idle.freepackages import SKIP_CAT_REJECTED

        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        broken_top = [FreeItem(appid=10 + i, subid=910 + i, name=f"TopBlocked #{i}") for i in range(1, 4)]
        unlucky_random = FreeItem(appid=50, subid=950, name="Unlucky Random Blocked")
        good = [FreeItem(appid=100 + i, subid=800 + i, name=f"Working #{i}") for i in range(1, 12)]
        catalog = broken_top + [unlucky_random] + good
        broken_subs = {911, 912, 913, 950}
        probe_picks: list[int] = []

        def provider(attempted: set[str]):
            for it in catalog:
                if it.subid in history.subids or it.key in attempted:
                    continue
                return it
            return None

        def scripted_random_probe(exclude: set[str]):
            # First probe deliberately hits the unlucky blocked package; subsequent picks choose fresh working ones!
            ordered = [unlucky_random] + list(reversed(good))
            for cand in ordered:
                if cand.subid not in history.subids and cand.key not in exclude:
                    probe_picks.append(cand.subid or 0)
                    return cand
            return None

        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            item_provider=provider, deep_probe_provider=scripted_random_probe,
            use_store_search=False, batch_size=0, request_delay=0.0,
            max_item_rejections=3,
            claim_fn=lambda sid, _s: (CLAIM_ERROR, "HTTP 500") if sid in broken_subs else (CLAIM_OK, "added"),
        )
        # First probe hit 950 (unlucky blocked), 2nd probe hit a fresh working game and broke the cluster!
        self.assertEqual(probe_picks[0], 950)
        self.assertNotEqual(probe_picks[1], 950)
        self.assertFalse(stats.rate_limited)
        self.assertEqual(stats.claimed, len(good))
        for b in broken_top:
            self.assertIn(b.key, history.skipped)
            self.assertEqual(history.skipped[b.key].category, SKIP_CAT_REJECTED)

    def test_failed_random_probe_on_explicit_rate_limit_resets_to_waiting(self) -> None:
        """If a random sanity probe gets CLAIM_RATE_LIMITED (HTTP 429), it MUST emit 'waiting' so it returns to rank."""
        session = SteamWebSession("s", "l")
        history = ClaimedHistory()
        catalog = [FreeItem(appid=400 + i, subid=8000 + i, name=f"Pkg #{i}") for i in range(1, 15)]

        def provider(attempted: set[str]):
            for it in catalog:
                if it.subid in history.subids or it.key in attempted:
                    continue
                return it
            return None

        picked: list[str] = []

        def deep_probe(exclude: set[str]):
            for it in reversed(catalog):
                if it.subid not in history.subids and it.key not in exclude:
                    picked.append(it.key)
                    return it
            return None

        events_by_key: dict[str, list[str]] = {}

        def on_ev(it: FreeItem, st: str, _d: str) -> None:
            events_by_key.setdefault(it.key, []).append(st)

        def fake_claim(sid: int, _s: SteamWebSession) -> tuple[str, str]:
            # Top 3 items fail with HTTP 500 -> triggers random probe -> probe returns explicit HTTP 429
            if sid >= 8010:
                return CLAIM_RATE_LIMITED, "HTTP 429"
            return CLAIM_ERROR, "HTTP 500"

        stats = claim_free_batch(
            preset_filter("all"), session, set(), set(), history,
            item_provider=provider, deep_probe_provider=deep_probe,
            use_store_search=False, batch_size=0, request_delay=0.0,
            max_item_rejections=3, on_item_event=on_ev, claim_fn=fake_claim,
        )
        self.assertTrue(stats.rate_limited)
        self.assertEqual(len(picked), 1)
        self.assertEqual(events_by_key[picked[0]][-1], "waiting")
        self.assertNotIn(CLAIM_CLAIMING, [evs[-1] for evs in events_by_key.values()])



if __name__ == "__main__":
    unittest.main()
