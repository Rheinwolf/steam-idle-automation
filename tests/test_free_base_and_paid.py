"""v3.3.6: free base games first, "costs money" skips, retry-all and skips that come back.

* Simutrans DLC: the base game is free – the claimer adds it first instead of skipping the
  DLC for good. When Steam only adds the base game in its client (no web licence), the DLC
  says so and comes back by itself once the base game is in the library.
* The "free" store search also lists games in a free weekend (Battlefield 6 for 17,49 €):
  they are skipped as "costs money" before a SubID is even looked for.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.freepackages import (CLAIM_ERROR, CLAIM_OK,  # noqa: E402
                                     PAID_SKIP_RECHECK_SECONDS, RETRY_ALL_CATEGORIES, SKIP_CAT_BASE_GAME,
                                     SKIP_CAT_MANUAL, SKIP_CAT_NO_FREE_SUB, SKIP_CAT_OWNED, SKIP_CAT_PAID,
                                     ClaimedHistory, FreeItem, SteamWebSession, _classify_skip_category,
                                     base_not_added_reason, claim_free_batch, preset_filter)
from steam_idle.store_userdata import (AppDetailsCache, AppInfo, base_appid_from_reason,  # noqa: E402
                                       base_game_is_free, paid_reason, parse_appdetails)

REASON = "needs the base game Simutrans (AppID 434520) – checked before claiming"


class PriceTests(unittest.TestCase):
    def test_free_weekend_game_costs_money(self) -> None:
        info = AppInfo(ok=True, type="game", is_free=False, discount=75, price_final=1749, price_text="17,49€")
        self.assertIn("17,49€", paid_reason(info) or "")

    def test_free_giveaway_and_unknown_are_not_paid(self) -> None:
        self.assertIsNone(paid_reason(AppInfo(ok=True, is_free=True)))
        self.assertIsNone(paid_reason(AppInfo(ok=True, is_free=False, discount=100, price_final=0)))
        self.assertIsNone(paid_reason(AppInfo(ok=True, is_free=False)))            # no price shown
        self.assertIsNone(paid_reason(None))

    def test_parse_and_cache_keep_the_price(self) -> None:
        data = {"5": {"success": True, "data": {"type": "game", "is_free": False, "price_overview": {
            "final": 1749, "final_formatted": "17,49€", "discount_percent": 75}}}}
        info = parse_appdetails(5, data)
        self.assertEqual((info.price_final, info.price_text, info.discount), (1749, "17,49€", 75))
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "c.json"
            cache = AppDetailsCache(path)
            cache.put(5, info)
            cache.save()
            again = AppDetailsCache(path).get(5)
            self.assertEqual((again.price_final, again.price_text), (1749, "17,49€"))

    def test_paid_skip_category(self) -> None:
        self.assertEqual(_classify_skip_category("costs money (17,49€) – not free right now"), SKIP_CAT_PAID)

    def test_base_game_is_free(self) -> None:
        self.assertTrue(base_game_is_free(AppInfo(ok=True, is_free=True)))
        self.assertTrue(base_game_is_free(AppInfo(ok=True, is_free=False, discount=100)))
        self.assertFalse(base_game_is_free(AppInfo(ok=True, is_free=False, price_final=999)))


class ReviveTests(unittest.TestCase):
    def test_base_game_skip_comes_back_once_owned(self) -> None:
        h = ClaimedHistory()
        h.record_skipped(FreeItem(appid=434632, name="Pak192"), REASON, category=SKIP_CAT_BASE_GAME)
        self.assertEqual(h.revive_skips(set()), [])
        self.assertEqual(h.revive_skips({434520}), ["app:434632"])
        self.assertNotIn("app:434632", h.skipped)
        self.assertNotIn(434632, h.appids)

    def test_paid_skip_is_checked_again_after_a_week(self) -> None:
        h = ClaimedHistory()
        e = h.record_skipped(FreeItem(appid=7, name="BF"), "costs money (17,49€)", category=SKIP_CAT_PAID)
        self.assertEqual(h.revive_skips(set(), now=e.timestamp + 60), [])
        self.assertEqual(h.revive_skips(set(), now=e.timestamp + PAID_SKIP_RECHECK_SECONDS + 1), ["app:7"])

    def test_retry_all_leaves_owned_and_manual(self) -> None:
        self.assertNotIn(SKIP_CAT_OWNED, RETRY_ALL_CATEGORIES)
        self.assertNotIn(SKIP_CAT_MANUAL, RETRY_ALL_CATEGORIES)
        self.assertIn(SKIP_CAT_BASE_GAME, RETRY_ALL_CATEGORIES)
        self.assertIn(SKIP_CAT_NO_FREE_SUB, RETRY_ALL_CATEGORIES)

    def test_base_appid_from_reason(self) -> None:
        self.assertEqual(base_appid_from_reason(REASON), 434520)
        self.assertIsNone(base_appid_from_reason("no free SubID on store page"))


def run(items, *, resolve, claim, precheck=None, postcheck=None, history=None):
    h = history or ClaimedHistory()
    events: list[tuple[str, str, str]] = []
    stats = claim_free_batch(
        preset_filter("all"), SteamWebSession("s", "l"), set(), set(), h,
        preloaded_items=items, use_store_search=False, request_delay=0.0, batch_size=0,
        resolve_fn=resolve, claim_fn=claim, precheck=precheck, postcheck=postcheck,
        on_item_event=lambda it, st, d: events.append((it.display_name, st, d)),
    )
    return stats, h, events


class BaseFirstTests(unittest.TestCase):
    BASE = 434520

    def precheck_factory(self, owned: set[int]):
        def pre(item: FreeItem):
            if item.appid in (434630, 434631) and self.BASE not in owned:
                return SKIP_CAT_BASE_GAME, REASON, True, FreeItem(appid=self.BASE, name="Simutrans", source="base")
            return None
        return pre

    def test_free_base_game_is_claimed_first_then_the_dlc(self) -> None:
        claimed: list[int] = []
        owned: set[int] = set()

        def resolve(appid, _s):
            return {self.BASE: 9000, 434630: 9630}[appid], "ok"

        def claim(subid, _s):
            claimed.append(subid)
            if subid == 9000:
                owned.add(self.BASE)
            return CLAIM_OK, "ok"

        stats, h, _ev = run([FreeItem(appid=434630, name="Pak64")], resolve=resolve, claim=claim,
                            precheck=self.precheck_factory(owned))
        self.assertEqual(claimed, [9000, 9630])
        self.assertEqual(stats.claimed, 2)
        self.assertIn(self.BASE, h.appids)
        self.assertNotIn("app:434630", h.skipped)

    def test_base_only_in_steam_client_skips_dlc_with_hint_and_asks_once(self) -> None:
        resolved: list[int] = []

        def resolve(appid, _s):
            resolved.append(appid)
            return None, "no_free_sub"

        stats, h, _ev = run([FreeItem(appid=434630, name="Pak64"), FreeItem(appid=434631, name="Pak128")],
                            resolve=resolve, claim=lambda *_: (CLAIM_OK, "ok"),
                            precheck=self.precheck_factory(set()))
        self.assertEqual(resolved.count(self.BASE), 1)          # the base game page is read once
        self.assertEqual(stats.claimed, 0)
        for key in ("app:434630", "app:434631"):
            self.assertEqual(h.skipped[key].category, SKIP_CAT_BASE_GAME)
            self.assertIn("Steam client", h.skipped[key].reason)
        self.assertEqual(h.skipped[f"app:{self.BASE}"].category, SKIP_CAT_NO_FREE_SUB)

    def test_after_http_500_the_dlc_is_tried_again_once_the_base_is_there(self) -> None:
        owned: set[int] = set()
        calls: list[int] = []

        def resolve(appid, _s):
            return {self.BASE: 9000}[appid], "ok"

        def claim(subid, _s):
            calls.append(subid)
            if subid == 9000:
                owned.add(self.BASE)
                return CLAIM_OK, "ok"
            return (CLAIM_OK, "ok") if self.BASE in owned else (CLAIM_ERROR, "HTTP 500")

        def post(item):
            if self.BASE in owned:
                return None
            return SKIP_CAT_BASE_GAME, REASON, True, FreeItem(appid=self.BASE, name="Simutrans")

        stats, h, _ev = run([FreeItem(appid=434630, subid=9630, name="Pak64")], resolve=resolve,
                            claim=claim, postcheck=post)
        self.assertEqual(calls, [9630, 9000, 9630])
        self.assertEqual(stats.claimed, 2)
        self.assertEqual(stats.errors, 0)
        self.assertNotIn("app:434630", h.skipped)

    def test_reason_text(self) -> None:
        self.assertIn("Steam client", base_not_added_reason(REASON, "no free SubID on store page"))
        self.assertIn("HTTP 403", base_not_added_reason(REASON, "HTTP 403"))


if __name__ == "__main__":
    unittest.main()
