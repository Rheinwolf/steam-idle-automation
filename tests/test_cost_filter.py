"""v3.0.8: "only giveaways" and "no demos" filters from the store details (#7)."""
import tempfile
import unittest
from pathlib import Path

from steam_idle.store_userdata import (FILTER_DEMO, FILTER_PERMANENT_FREE, AppDetailsCache, cost_filter_reason,
                                       parse_appdetails)


def _details(appid, **data):
    return {str(appid): {"success": True, "data": data}}


class CostFilterTests(unittest.TestCase):
    def test_parse_free_and_discount(self):
        f2p = parse_appdetails(10, _details(10, type="game", is_free=True), now=1.0)
        promo = parse_appdetails(20, _details(20, type="game", is_free=False,
                                              price_overview={"discount_percent": 100, "final": 0}), now=1.0)
        self.assertTrue(f2p.is_free)
        self.assertEqual((promo.is_free, promo.discount), (False, 100))

    def test_only_promos_hides_free_to_play(self):
        f2p = parse_appdetails(10, _details(10, type="game", is_free=True), now=1.0)
        promo = parse_appdetails(20, _details(20, type="game", is_free=False), now=1.0)
        self.assertEqual(cost_filter_reason(f2p, only_promos=True, include_demos=True)[0], FILTER_PERMANENT_FREE)
        self.assertIsNone(cost_filter_reason(promo, only_promos=True, include_demos=True))
        self.assertIsNone(cost_filter_reason(f2p, only_promos=False, include_demos=True))

    def test_demos_off(self):
        demo = parse_appdetails(30, _details(30, type="demo", is_free=True), now=1.0)
        self.assertEqual(cost_filter_reason(demo, only_promos=False, include_demos=False)[0], FILTER_DEMO)
        self.assertIsNone(cost_filter_reason(demo, only_promos=False, include_demos=True))

    def test_unknown_never_filters(self):
        self.assertIsNone(cost_filter_reason(None, only_promos=True, include_demos=False))
        old = parse_appdetails(40, _details(40, type="game"), now=1.0)
        self.assertIsNone(cost_filter_reason(old, only_promos=True, include_demos=False))

    def test_cache_keeps_new_fields(self):
        path = Path(tempfile.mkdtemp()) / "appdetails_cache.json"
        cache = AppDetailsCache(path)
        cache.put(10, parse_appdetails(10, _details(10, type="game", is_free=True), now=1e12))
        cache.save()
        again = AppDetailsCache(path).get(10, now=1e12)
        self.assertTrue(again.is_free)


if __name__ == "__main__":
    unittest.main()
