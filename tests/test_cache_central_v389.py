"""v3.8.9: caches + Steam catalog in ONE settings group, and the profile check that never
reached the rest of Steam (a 6-hour rule made every answer old before a ~2-day run was through)."""

import math
import tempfile
import time
import unittest
from pathlib import Path

from steam_idle import cache_manager as cm
from steam_idle import config as cfg
from steam_idle import profile_features as pf
from steam_idle.config import Settings, load_settings, save_settings


class ProfileAgeFloor(unittest.TestCase):
    def test_short_rule_keeps_answers_a_week(self):
        week = 7 * 86400
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6), "profile_features_cache"), week)
        self.assertEqual(cm.max_age_for(cm.Rule("minutes", 5), "profile_features_cache"), week)
        self.assertEqual(cm.max_age_for(cm.Rule("days", 30), "profile_features_cache"), 30 * 86400)
        self.assertIsNone(cm.max_age_for(cm.Rule("auto"), "profile_features_cache"))
        self.assertEqual(cm.max_age_for(cm.Rule("never"), "profile_features_cache"), math.inf)
        self.assertEqual(cm.PROFILE_MIN_AGE_SECONDS, week)

    def test_other_caches_unchanged(self):
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6)), 6 * 3600)
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6), "prices_cache"), 6 * 3600)
        self.assertEqual(cm.interval_seconds("profile_features_cache", cm.Rule("hours", 6)), 7 * 86400)

    def test_six_hour_rule_no_longer_restarts_the_library(self):
        """Tobias' DB: 8,768 answers, none older than 12 h – the check kept starting over."""
        cache = pf.ProfileFeaturesCache(None)
        now = time.time()
        for appid in range(1, 101):
            cache.put(appid, pf.FULL, now=now - 8 * 3600)   # checked 8 hours ago
        cache.max_age = cm.max_age_for(cm.Rule("hours", 6), "profile_features_cache")
        todo, needed = pf.plan({a: 10 for a in range(1, 201)}, cache, now=now)
        self.assertEqual(needed, 200)
        self.assertEqual(todo, list(range(101, 201)))    # only the new ones, not the library again

    def test_on_demand_caches(self):
        self.assertIn("appdetails_cache", cm.ON_DEMAND)
        self.assertNotIn("steam_catalog", cm.ON_DEMAND)


class ScopeSettings(unittest.TestCase):
    def test_defaults_and_normalize(self):
        s = Settings()
        self.assertEqual(s.profile_scan_scope, "catalog")
        self.assertEqual(s.profile_page_delay, 2.0)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(profile_scan_scope="LIBRARY", profile_page_delay=0.1), path)
            back = load_settings(path)
            self.assertEqual(back.profile_scan_scope, "library")
            self.assertEqual(back.profile_page_delay, cfg.PROFILE_PAGE_DELAY_MIN)
            save_settings(Settings(profile_scan_scope="nonsense", profile_page_delay=999), path)
            back = load_settings(path)
            self.assertEqual(back.profile_scan_scope, "catalog")
            self.assertEqual(back.profile_page_delay, cfg.PROFILE_PAGE_DELAY_MAX)
            for raw, want in (("2,5", 2.5), ("abc", 2.0), (float("nan"), 2.0)):
                save_settings(Settings(profile_page_delay=raw), path)
                self.assertEqual(load_settings(path).profile_page_delay, want, raw)

    def test_page_delay_changes_estimate(self):
        self.assertLess(pf.remaining_seconds(100, 1.0), pf.remaining_seconds(100, 5.0))


if __name__ == "__main__":
    unittest.main()
