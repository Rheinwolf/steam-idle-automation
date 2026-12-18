"""v3.0.3: Steam result codes, HTTP 403 handling, own activation window, legacy config, log rotation."""

from __future__ import annotations

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import debug_log, freepackages as fp, purchase_result as pr  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.freepackages import (  # noqa: E402
    CLAIM_AUTH_ERROR, CLAIM_ERROR, CLAIM_OK, CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_SKIPPED,
    SKIP_CAT_BASE_GAME, SKIP_CAT_OWNED, SKIP_CAT_REJECTED, ClaimedHistory, FreeItem, SteamWebSession,
    _classify_skip_category, _interpret_claim_response, claim_free_batch, load_claimed, preset_filter,
    save_claimed,
)


class PurchaseResultTableTests(unittest.TestCase):
    def tearDown(self) -> None:
        pr.set_message_language("en")

    def test_all_84_codes_have_group_and_both_languages(self) -> None:
        codes = pr.all_codes()
        self.assertEqual([c.code for c in codes], list(range(84)))
        groups = {pr.GROUP_OWNED, pr.GROUP_RATE_LIMIT, pr.GROUP_BASE_GAME, pr.GROUP_UNAVAILABLE,
                  pr.GROUP_TEMPORARY, pr.GROUP_ACCOUNT, pr.GROUP_OTHER}
        for c in codes:
            self.assertIn(c.group, groups)
            self.assertTrue(c.en and c.de)

    def test_describe_roundtrip_and_language(self) -> None:
        pr.set_message_language("de")
        text = pr.describe(24)
        self.assertIn("Basisspiel", text)
        self.assertEqual(pr.code_from_detail(text), 24)
        self.assertEqual(pr.steam_language_param(), "german")
        pr.set_message_language("en")
        self.assertIn("base game", pr.describe(24))
        self.assertEqual(pr.steam_language_param(), "english")

    def test_extract_page_error(self) -> None:
        page = '<html><body><h2>Fehler</h2><p>Für dieses Produkt wird &quot;X&quot; benötigt.</p></body></html>'
        self.assertEqual(pr.extract_page_error(page), 'Für dieses Produkt wird "X" benötigt.')
        self.assertEqual(pr.extract_page_error("[]"), "")


class InterpretTests(unittest.TestCase):
    def test_numeric_codes_win_over_text(self) -> None:
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 24}]')[0], CLAIM_SKIPPED)
        self.assertEqual(_interpret_claim_response('{"purchaseresultdetail": 53}')[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response('{"purchaseresultdetail": 46}')[0], CLAIM_RATE_LIMITED)
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 9}]')[0], CLAIM_OWNED)
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 13}]')[0], CLAIM_SKIPPED)
        self.assertEqual(_interpret_claim_response('[{"purchaseresultdetail": 4}]')[0], CLAIM_ERROR)
        self.assertEqual(_interpret_claim_response('[]')[0], CLAIM_OK)
        # Even with HTTP 403 a numeric code is the better source.
        self.assertEqual(_interpret_claim_response('{"purchaseresultdetail": 5}', 403)[0], CLAIM_SKIPPED)

    def test_skip_categories_from_codes(self) -> None:
        self.assertEqual(_classify_skip_category(pr.describe(24)), SKIP_CAT_BASE_GAME)
        self.assertEqual(_classify_skip_category(pr.describe(19)), SKIP_CAT_REJECTED)
        self.assertEqual(_classify_skip_category(pr.describe(70)), SKIP_CAT_OWNED)
        self.assertEqual(_classify_skip_category(fp.FORBIDDEN_DETAIL), SKIP_CAT_REJECTED)

    def test_http_403_without_body_is_reported_for_session_check(self) -> None:
        status, detail = _interpret_claim_response("", 403)
        self.assertEqual(status, CLAIM_AUTH_ERROR)
        self.assertTrue(detail.startswith("HTTP 403"))

    def test_html_error_page_text_is_shown(self) -> None:
        page = ('<div id="error_box">Dieses Produkt erfordert das Basisspiel. '
                'Es gab ein Problem beim Hinzufügen.</div>')
        status, detail = _interpret_claim_response(page, 200)
        self.assertEqual(status, CLAIM_SKIPPED)
        self.assertIn("Dieses Produkt erfordert das Basisspiel", detail)
        self.assertEqual(pr.code_from_detail(detail), 24)

    def test_403_with_valid_session_skips_package_instead_of_relogin(self) -> None:
        session = SteamWebSession("s", "l")
        with mock.patch.object(fp, "_claim_free_license_once", return_value=(CLAIM_AUTH_ERROR, "HTTP 403 (login required?)")), \
                mock.patch.object(fp, "verify_session", return_value=(True, "ok")):
            status, detail = fp.claim_free_license(105502, session)
        self.assertEqual(status, CLAIM_SKIPPED)
        self.assertEqual(detail, fp.FORBIDDEN_DETAIL)


class WindowTests(unittest.TestCase):
    def test_window_count_resume_and_persistence(self) -> None:
        h = ClaimedHistory()
        now = time.time()
        for i in range(30):
            h.record_success(FreeItem(subid=1000 + i), now=now - 3600 + i * 60)
        self.assertEqual(h.window_count(90, now), 30)
        resume = h.window_resume_at(30, 90, now)
        self.assertAlmostEqual(resume, now - 3600 + 90 * 60, delta=1)
        self.assertEqual(h.window_resume_at(31, 90, now), now)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "claimed_free.json"
            save_claimed(h, path)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(len(data["activations"]), 30)
            self.assertEqual(load_claimed(path).window_count(90, now), 30)

    def test_fill_window_after_steam_rate_limit(self) -> None:
        h = ClaimedHistory()
        h.fill_window(30, 90, now=5000.0)
        self.assertEqual(h.window_count(90, 5000.0), 30)

    def test_batch_pauses_itself_when_window_full(self) -> None:
        h = ClaimedHistory()
        now = 2_000_000.0
        for i in range(3):
            h.record_success(FreeItem(subid=900 + i), now=now - 100 + i)
        calls: list[int] = []
        stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), h,
            preloaded_items=[FreeItem(appid=1, subid=101, name="A")],
            use_store_search=False, request_delay=0.0,
            claim_fn=lambda sid, _s: (calls.append(sid), (CLAIM_OK, "added"))[1],
            window_limit=3, window_minutes=90, clock=lambda: now,
        )
        self.assertEqual(calls, [])  # never asked Steam
        self.assertTrue(stats.rate_limited)
        self.assertTrue(stats.window_full)
        self.assertGreater(stats.resume_at, now)

    def test_batch_counts_new_activations(self) -> None:
        h = ClaimedHistory()
        now = 3_000_000.0
        items = [FreeItem(appid=i, subid=100 + i, name=f"G{i}") for i in range(1, 6)]
        stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), h,
            preloaded_items=items, use_store_search=False, request_delay=0.0, batch_size=0,
            claim_fn=lambda *_: (CLAIM_OK, "added"),
            window_limit=2, window_minutes=90, clock=lambda: now,
        )
        self.assertEqual(stats.claimed, 2)
        self.assertTrue(stats.window_full)


class ConfigTests(unittest.TestCase):
    def test_new_install_gets_30_per_90(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            s = load_settings(Path(tmp) / "missing.json")
            self.assertEqual((s.free_window_limit, s.free_window_minutes), (30, 90))
            self.assertEqual(s.free_cooldown_minutes, 91)

    def test_existing_install_keeps_old_behaviour(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"free_cooldown_minutes": 61, "api_key": ""}), encoding="utf-8")
            s = load_settings(path)
            self.assertEqual((s.free_window_limit, s.free_window_minutes), (50, 60))
            self.assertEqual(s.free_cooldown_minutes, 61)

    def test_values_stay_freely_adjustable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            s = Settings(free_window_limit=12, free_window_minutes=45)
            save_settings(s, path)
            back = load_settings(path)
            self.assertEqual((back.free_window_limit, back.free_window_minutes), (12, 45))


class LogRotationTests(unittest.TestCase):
    def test_big_log_is_rotated(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "steam_idle.log"
            path.write_text("x" * 2048, encoding="utf-8")
            with mock.patch.object(debug_log, "LOG_ROTATE_BYTES", 1024):
                logger = debug_log.DebugLogger(path=path, level=debug_log.LOG_ALL)
                logger.info("test", "hello")
            self.assertTrue((Path(tmp) / "steam_idle.log.1").exists())
            self.assertLess(path.stat().st_size, 2048)


if __name__ == "__main__":
    unittest.main()
