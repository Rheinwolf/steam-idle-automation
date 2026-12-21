"""v3.7.4: the cache overview's rules (refresh never / every N minutes, hours, days)."""

import math
import unittest
from types import SimpleNamespace

from steam_idle import cache_manager as cm


class RuleTests(unittest.TestCase):
    def test_normalize(self) -> None:
        self.assertEqual(cm.normalize_rule(None), cm.Rule())
        self.assertEqual(cm.normalize_rule({"unit": "HOURS", "every": "3"}), cm.Rule("hours", 3))
        self.assertEqual(cm.normalize_rule({"unit": "weeks", "every": 2}), cm.Rule("auto", 2))
        self.assertEqual(cm.normalize_rule({"unit": "days", "every": 0}).every, 1)
        self.assertEqual(cm.normalize_rule({"unit": "days", "every": 5000}).every, cm.EVERY_MAX)
        rules = cm.normalize_rules({"steam_catalog": {"unit": "never"}, "free_cache": {"unit": "auto"},
                                    "unknown": {"unit": "days", "every": 1}})
        self.assertEqual(rules, {"steam_catalog": {"unit": "never", "every": 1}})
        self.assertEqual(cm.normalize_rules("x"), {})
        self.assertEqual(cm.normalize_storage("MEMORY"), "memory")
        self.assertEqual(cm.normalize_storage("cloud"), "file")

    def test_interval_has_a_floor(self) -> None:
        self.assertIsNone(cm.interval_seconds("steam_catalog", cm.Rule("auto")))
        self.assertIsNone(cm.interval_seconds("steam_catalog", cm.Rule("never")))
        self.assertEqual(cm.interval_seconds("steam_catalog", cm.Rule("minutes", 1)), 3600)    # Steam-friendly
        self.assertEqual(cm.interval_seconds("prices_cache", cm.Rule("minutes", 1)), 15 * 60)
        self.assertEqual(cm.interval_seconds("prices_cache", cm.Rule("days", 2)), 2 * 86400)

    def test_due_only_when_complete_and_idle(self) -> None:
        rule = cm.Rule("hours", 2)
        self.assertFalse(cm.is_due("free_cache", rule, 0, now=10**6))             # never started: no burst
        self.assertTrue(cm.is_due("free_cache", rule, 10**6 - 7300, now=10**6))
        self.assertFalse(cm.is_due("free_cache", rule, 10**6 - 7000, now=10**6))
        self.assertFalse(cm.is_due("free_cache", rule, 1, busy=True, now=10**6))
        self.assertFalse(cm.is_due("free_cache", rule, 1, complete=False, now=10**6))
        self.assertFalse(cm.is_due("free_cache", cm.Rule("never"), 1, now=10**6))
        due = cm.due_caches({"free_cache": {"unit": "hours", "every": 1}, "prices_cache": {"unit": "minutes", "every": 20}},
                            {"free_cache": 1, "prices_cache": 1}, complete={}, busy={"free_cache": True}, now=10**6)
        self.assertEqual(due, ["prices_cache"])

    def test_ages_and_catalog_rule(self) -> None:
        self.assertIsNone(cm.max_age_for(cm.Rule("auto")))
        self.assertEqual(cm.max_age_for(cm.Rule("never")), math.inf)
        self.assertEqual(cm.max_age_for(cm.Rule("days", 3)), 3 * 86400)
        self.assertEqual(cm.catalog_refresh_after(cm.Rule("auto")), 86400)
        self.assertIsNone(cm.catalog_refresh_after(cm.Rule("never")))
        self.assertEqual(cm.catalog_refresh_after(cm.Rule("hours", 6)), 6 * 3600)

    def test_texts(self) -> None:
        self.assertEqual(cm.describe_bytes(512), "512 B")
        self.assertEqual(cm.describe_bytes(5 * 1024 * 1024), "5.0 MB")
        self.assertEqual(cm.describe_bytes(300 * 1024 * 1024), "300 MB")
        self.assertEqual(cm.age_text(0), "")
        self.assertEqual(cm.age_text(100, now=130), "30 s")
        self.assertEqual(cm.age_text(0.5, now=0.5 + 3 * 86400), "3 d")

    def test_catalog_price_apps(self) -> None:
        apps = {5: SimpleNamespace(kind=0, free=False, price=999), 3: SimpleNamespace(kind=4, free=False, price=199),
                7: SimpleNamespace(kind=0, free=True, price=0), 9: SimpleNamespace(kind=-1, free=False, price=500)}
        self.assertEqual(cm.catalog_price_apps(apps), [3, 5])
        self.assertEqual(cm.catalog_price_apps(apps, have=[3]), [5, 3])   # unknown prices first


if __name__ == "__main__":
    unittest.main()
