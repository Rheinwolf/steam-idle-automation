"""v3.0.5: owned/wishlist/ignored from the Steam account and the pre-check before claiming."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store  # noqa: E402
from steam_idle.freepackages import (CLAIM_OK, ClaimedHistory, FreeItem, SKIP_CAT_BASE_GAME,  # noqa: E402
                                     SteamWebSession, claim_free_batch, preset_filter)
from steam_idle.store_userdata import (FILTER_IGNORED, FILTER_NOT_WISHLIST, PRE_BASE_GAME,  # noqa: E402
                                       PRE_UNAVAILABLE, AppDetailsCache, AppInfo, list_filter_reason,
                                       parse_appdetails, parse_userdata, precheck_reason)

USERDATA = {
    "rgWishlist": [10, 20],
    "rgOwnedPackages": [500, "501"],
    "rgOwnedApps": [1, 2, 3],
    "rgIgnoredApps": {"30": 0, "31": 0},
    "rgIgnoredPackages": {"777": 0},
}


class UserDataTests(unittest.TestCase):
    def test_parse(self) -> None:
        ud = parse_userdata(USERDATA, now=5.0)
        self.assertEqual(ud.owned_apps, {1, 2, 3})
        self.assertEqual(ud.owned_subs, {500, 501})
        self.assertEqual(ud.wishlist, {10, 20})
        self.assertEqual(ud.ignored_apps, {30, 31})
        self.assertEqual(ud.ignored_subs, {777})

    def test_not_userdata(self) -> None:
        self.assertIsNone(parse_userdata({"success": 1}))
        self.assertIsNone(parse_userdata([]))

    def test_logged_out_answer_is_empty(self) -> None:
        empty = {k: [] for k in ("rgWishlist", "rgOwnedPackages", "rgOwnedApps")}
        self.assertTrue(parse_userdata(empty).is_empty)

    def test_filters(self) -> None:
        ud = parse_userdata(USERDATA)
        self.assertEqual(list_filter_reason(30, None, ud, skip_ignored=True, only_wishlist=False)[0], FILTER_IGNORED)
        self.assertEqual(list_filter_reason(None, 777, ud, skip_ignored=True, only_wishlist=False)[0], FILTER_IGNORED)
        self.assertIsNone(list_filter_reason(30, None, ud, skip_ignored=False, only_wishlist=False))
        self.assertEqual(list_filter_reason(40, None, ud, skip_ignored=True, only_wishlist=True)[0], FILTER_NOT_WISHLIST)
        self.assertIsNone(list_filter_reason(10, None, ud, skip_ignored=True, only_wishlist=True))
        self.assertIsNone(list_filter_reason(30, None, None, skip_ignored=True, only_wishlist=True))


class PrecheckTests(unittest.TestCase):
    def test_parse_appdetails(self) -> None:
        dlc = {"55": {"success": True, "data": {"type": "dlc", "fullgame": {"appid": "50", "name": "Base"}}}}
        info = parse_appdetails(55, dlc)
        self.assertEqual((info.ok, info.type, info.parent, info.parent_name), (True, "dlc", 50, "Base"))
        self.assertFalse(parse_appdetails(56, {"56": {"success": False}}).ok)
        self.assertIsNone(parse_appdetails(57, {"x": 1}))

    def test_base_game_missing_and_owned(self) -> None:
        cache = AppDetailsCache(None)
        fetch = lambda aid: AppInfo(ok=True, type="dlc", parent=50, parent_name="Base", checked_at=9e12)
        self.assertEqual(precheck_reason(55, set(), cache, fetch)[0], PRE_BASE_GAME)
        self.assertIsNone(precheck_reason(55, {50}, cache, fetch))

    def test_unavailable_and_unknown(self) -> None:
        cache = AppDetailsCache(None)
        self.assertEqual(precheck_reason(60, set(), cache, lambda a: AppInfo(ok=False))[0], PRE_UNAVAILABLE)
        self.assertIsNone(precheck_reason(61, set(), cache, lambda a: None))  # network error never blocks
        self.assertIsNone(precheck_reason(None, set(), cache, lambda a: None))

    def test_cache_is_used_and_saved(self) -> None:
        import time
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "appdetails_cache.json"
            cache = AppDetailsCache(path)
            calls: list[int] = []
            fetch = lambda a: (calls.append(a), AppInfo(ok=True, type="game", checked_at=time.time()))[1]
            precheck_reason(70, set(), cache, fetch)
            precheck_reason(70, set(), cache, fetch)
            cache.save()
            self.assertEqual(calls, [70])
            again = AppDetailsCache(path)
            self.assertIsNotNone(again.get(70))
            self.assertIn("70", cache_store.load(path)["apps"])


class BatchPrecheckTests(unittest.TestCase):
    def test_precheck_skips_without_claim(self) -> None:
        h = ClaimedHistory()
        claimed: list[int] = []

        def check(item):
            if item.appid == 1:
                return SKIP_CAT_BASE_GAME, "needs the base game", True
            if item.appid == 2:
                return "skipped", "on your Steam ignore list", False
            return None

        stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), h,
            preloaded_items=[FreeItem(appid=i, subid=100 + i, name=f"G{i}") for i in (1, 2, 3)],
            use_store_search=False, request_delay=0.0, batch_size=0,
            claim_fn=lambda sid, _s: (claimed.append(sid), (CLAIM_OK, "added"))[1],
            precheck=check,
        )
        self.assertEqual(claimed, [103])
        self.assertEqual(stats.skipped, 2)
        self.assertIn("app:1", h.skipped)          # store verdict is remembered
        self.assertNotIn("app:2", h.skipped)       # user filter is not
        self.assertEqual(h.skipped["app:1"].category, SKIP_CAT_BASE_GAME)


if __name__ == "__main__":
    unittest.main()
