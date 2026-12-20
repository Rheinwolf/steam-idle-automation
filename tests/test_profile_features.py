"""v3.5.2: counting achievements like the Steam profile (profile_features.py)."""

import io
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path

from steam_idle import profile_features as pf
from steam_idle.config import Settings, load_settings, save_settings


class _Resp(io.BytesIO):
    def __init__(self, body: str, url: str = "") -> None:
        super().__init__(body.encode("utf-8"))
        self._url = url

    def geturl(self) -> str:
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


LIMITED_PAGE = ('<div id="category_block"><img class="category_icon" src="x/ico_learning_about_game.png">'
                '<div class="label">Steam is learning about this game</div></div>')
FULL_PAGE = '<div class="apphub_AppName">X</div><div id="category_block">Single-player</div>'


class StatusRules(unittest.TestCase):
    def test_more_than_100_counts(self):
        self.assertEqual(pf.status_from_total(5000), pf.FULL)
        self.assertIsNone(pf.status_from_total(100))
        self.assertIsNone(pf.status_from_total(None))

    def test_store_item(self):
        self.assertEqual(pf.status_from_store_item({"success": 1, "visible": True,
                                                    "categories": {"feature_categoryids": [22, 29]}}), pf.FULL)
        self.assertIsNone(pf.status_from_store_item({"success": 1, "visible": True,
                                                     "categories": {"feature_categoryids": [22]}}))
        self.assertEqual(pf.status_from_store_item({"success": 2}), pf.UNKNOWN)
        self.assertEqual(pf.status_from_store_item({}), pf.UNKNOWN)

    def test_store_page(self):
        self.assertEqual(pf.parse_store_page(LIMITED_PAGE, "https://store.steampowered.com/app/5/x", 5), pf.LIMITED)
        self.assertEqual(pf.parse_store_page(FULL_PAGE, "https://store.steampowered.com/app/5/x", 5), pf.FULL)
        self.assertEqual(pf.parse_store_page(FULL_PAGE, "https://store.steampowered.com/", 5), pf.UNKNOWN)
        self.assertEqual(pf.parse_store_page("", "", 5), pf.UNKNOWN)


class Counting(unittest.TestCase):
    def test_limited_games_left_out(self):
        rows = [(1, 10, 10), (2, 5, 20), (3, 50, 50), (4, 0, None), (5, 3, 3)]
        statuses = {1: pf.FULL, 2: pf.FULL, 3: pf.LIMITED, 5: pf.UNKNOWN}
        c = pf.steam_counts(rows, statuses)
        self.assertEqual((c.unlocked, c.total, c.perfect, c.games), (18, 33, 2, 3))
        self.assertEqual((c.limited, c.unknown, c.unchecked), (1, 1, 0))

    def test_unchecked_counted_and_over_100_known(self):
        c = pf.steam_counts([(1, 4, 8), (2, 5000, 5000)], {})
        self.assertEqual(c.unchecked, 1)
        self.assertEqual((c.unlocked, c.perfect), (5004, 1))


class Scan(unittest.TestCase):
    def test_scan_uses_cheapest_source_and_caches(self):
        pages = []

        def opener(req, timeout=0):
            url = req.full_url
            if "GetItems" in url:
                return _Resp(json.dumps({"response": {"store_items": [
                    {"appid": 10, "id": 10, "success": 1, "visible": True,
                     "categories": {"feature_categoryids": [29]}},
                    {"appid": 11, "id": 11, "success": 1, "visible": True,
                     "categories": {"feature_categoryids": [22]}},
                    {"appid": 12, "id": 12, "success": 1, "visible": True},
                ]}}))
            pages.append(url)
            if "/app/11/" in url:
                return _Resp(LIMITED_PAGE, "https://store.steampowered.com/app/11/a")
            return _Resp(FULL_PAGE, "https://store.steampowered.com/app/12/b")

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            cache = pf.ProfileFeaturesCache(path)
            totals = {9: 500, 10: 20, 11: 30, 12: 40, 13: None}
            prog = pf.scan(totals, cache, opener=opener, sleep=lambda s: None)
            self.assertEqual((prog.checked, prog.total, prog.running), (4, 4, False))
            self.assertEqual(cache.statuses(), {9: pf.FULL, 10: pf.FULL, 11: pf.LIMITED, 12: pf.FULL})
            self.assertEqual(len(pages), 2)  # only 11 and 12 needed their store page
            again = pf.ProfileFeaturesCache(path)
            self.assertEqual(again.statuses(), cache.statuses())
            todo, needed = pf.plan(totals, again)
            self.assertEqual((todo, needed), ([], 4))

    def test_throttle_waits_and_retries(self):
        calls = {"n": 0}
        waits = []

        def opener(req, timeout=0):
            if "GetItems" in req.full_url:
                raise urllib.error.URLError("offline")
            calls["n"] += 1
            if calls["n"] == 1:
                raise urllib.error.HTTPError(req.full_url, 429, "busy", {}, None)
            return _Resp(LIMITED_PAGE, "https://store.steampowered.com/app/7/x")

        cache = pf.ProfileFeaturesCache(None)
        pf.scan({7: 12}, cache, opener=opener, sleep=waits.append)
        self.assertEqual(cache.peek(7), pf.LIMITED)
        self.assertIn(pf.THROTTLE_PAUSE_SECONDS, waits)

    def test_expired_entries_asked_again(self):
        cache = pf.ProfileFeaturesCache(None)
        cache.put(1, pf.LIMITED, now=0)
        cache.put(2, pf.FULL, now=0)
        now = 8 * 24 * 3600
        self.assertFalse(cache.is_fresh(1, now))
        self.assertTrue(cache.is_fresh(2, now))


class SettingsKeys(unittest.TestCase):
    def test_defaults_and_round_trip(self):
        s = Settings()
        self.assertTrue(s.ach_count_library)
        self.assertTrue(s.ach_count_steam)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(ach_count_library=False, ach_count_steam=True), path)
            loaded = load_settings(path)
            self.assertFalse(loaded.ach_count_library)
            self.assertTrue(loaded.ach_count_steam)


if __name__ == "__main__":
    unittest.main()
