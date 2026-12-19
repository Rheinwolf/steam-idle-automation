"""v3.3.5: DLC, soundtracks and community mods without their base game.

Steam answers a claim for such a package with a bare HTTP 500. Before v3.3.5 that showed up
as "possible cooldown" and the package stayed in the Open list forever.
"""

import io
import sys
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.freepackages import (CLAIM_ERROR, CLAIM_OK, CLAIM_SKIPPED, ClaimedHistory,  # noqa: E402
                                     FreeItem, SKIP_CAT_BASE_GAME, SteamWebSession,
                                     _claim_free_license_once, _interpret_claim_response,
                                     claim_free_batch, preset_filter)
from steam_idle.store_userdata import (PARENT_NONE, PRE_BASE_GAME, AppDetailsCache, AppInfo,  # noqa: E402
                                       parse_store_parent, precheck_reason)

DLC_PAGE = ('<div class="game_area_bubble game_area_dlc_bubble "><div class="content"><h1>Downloadable Content</h1>'
            '<p>This content requires the base game <a href="https://store.steampowered.com/app/201310/">'
            'X3: Albion Prelude</a> on Steam in order to play.</p></div></div>')
MOD_PAGE = ('<div class="game_area_mod_bubble game_area_bubble">\n\t<div class="content">\n\t\t'
            '<h1>Community-Made Mod</h1>\n\t\t<p>This community-made mod requires that you own '
            '<a href="https://steamcommunity.com/linkfilter/?u=https%3A%2F%2Fstore.steampowered.com%2Fapp%2F405830%20%2F" '
            'target="_blank" rel=" noopener"  >Turok 2: Seeds of Evil</a>.</p></div></div>')


class StorePageTests(unittest.TestCase):
    def test_dlc_box(self) -> None:
        self.assertEqual(parse_store_parent(DLC_PAGE), (201310, "X3: Albion Prelude"))

    def test_mod_box_with_linkfilter(self) -> None:
        self.assertEqual(parse_store_parent(MOD_PAGE), (405830, "Turok 2: Seeds of Evil"))

    def test_normal_game(self) -> None:
        self.assertEqual(parse_store_parent("<html><h1>Portal</h1></html>"), (0, ""))
        self.assertEqual(parse_store_parent(""), (0, ""))


class PrecheckTests(unittest.TestCase):
    def test_mod_parent_from_store_page_is_cached(self) -> None:
        cache = AppDetailsCache(None)
        pages: list[int] = []
        fetch = lambda a: AppInfo(ok=True, type="mod", checked_at=9e12)
        parent = lambda a: (pages.append(a), (405830, "Turok 2: Seeds of Evil"))[1]
        hit = precheck_reason(3753120, set(), cache, fetch, parent)
        self.assertEqual(hit[0], PRE_BASE_GAME)
        self.assertIn("Turok 2: Seeds of Evil", hit[1])
        self.assertIsNone(precheck_reason(3753120, {405830}, cache, fetch, parent))
        self.assertEqual(pages, [3753120])  # asked once

    def test_page_without_base_game_is_remembered(self) -> None:
        cache = AppDetailsCache(None)
        pages: list[int] = []
        fetch = lambda a: AppInfo(ok=True, type="mod", checked_at=9e12)
        parent = lambda a: (pages.append(a), (0, ""))[1]
        self.assertIsNone(precheck_reason(5, set(), cache, fetch, parent))
        self.assertIsNone(precheck_reason(5, set(), cache, fetch, parent))
        self.assertEqual(pages, [5])
        self.assertEqual(cache.get(5).parent, PARENT_NONE)

    def test_store_page_when_appdetails_is_rate_limited(self) -> None:
        cache = AppDetailsCache(None)
        hit = precheck_reason(483330, set(), cache, lambda a: None, lambda a: (201310, "X3: Albion Prelude"))
        self.assertEqual(hit[0], PRE_BASE_GAME)
        self.assertIsNone(precheck_reason(483330, {201310}, cache, lambda a: None,
                                          lambda a: (201310, "X3: Albion Prelude")))
        self.assertIsNone(precheck_reason(483330, set(), cache, lambda a: None, lambda a: None))

    def test_after_wording(self) -> None:
        cache = AppDetailsCache(None)
        fetch = lambda a: AppInfo(ok=True, type="dlc", parent=1564590, parent_name="Easy Quiz", checked_at=9e12)
        hit = precheck_reason(1810120, set(), cache, fetch, when="after")
        self.assertIn("Steam refused the claim", hit[1])


class PostcheckBatchTests(unittest.TestCase):
    def test_http_500_with_missing_base_game_is_skipped_for_good(self) -> None:
        h = ClaimedHistory()
        events: list[tuple[str, str]] = []

        def claim(sid, _s):
            return (CLAIM_ERROR, "HTTP 500 (Steam rejected – possible cooldown)") if sid < 200 else (CLAIM_OK, "added")

        def post(item):
            return (SKIP_CAT_BASE_GAME, "needs the base game Base (AppID 9)", True) if item.appid in (1, 2, 3) else None

        stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), h,
            preloaded_items=[FreeItem(appid=i, subid=100 + i, name=f"D{i}") for i in (1, 2, 3)]
            + [FreeItem(appid=4, subid=204, name="G4")],
            use_store_search=False, request_delay=0.0, batch_size=0,
            claim_fn=claim, postcheck=post,
            on_item_event=lambda it, st, _d: events.append((it.name, st)),
        )
        self.assertFalse(stats.rate_limited)        # three DLC in a row are no cooldown
        self.assertEqual(stats.errors, 0)
        self.assertEqual(stats.claimed, 1)
        for i in (1, 2, 3):
            self.assertEqual(h.skipped[f"app:{i}"].category, SKIP_CAT_BASE_GAME)
            self.assertIn((f"D{i}", CLAIM_SKIPPED), events)

    def test_postcheck_without_verdict_keeps_old_behaviour(self) -> None:
        stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), ClaimedHistory(),
            preloaded_items=[FreeItem(appid=i, subid=100 + i, name=f"G{i}") for i in (1, 2, 3)],
            use_store_search=False, request_delay=0.0,
            claim_fn=lambda *_: (CLAIM_ERROR, "HTTP 500"), postcheck=lambda _i: None,
        )
        self.assertTrue(stats.rate_limited)


class SteamTextTests(unittest.TestCase):
    def test_5xx_page_with_steam_sentence_is_shown(self) -> None:
        page = '<div id="error_box">This product requires ownership of another product before it can be added.</div>'
        status, detail = _interpret_claim_response(page, 500)
        self.assertEqual(status, CLAIM_SKIPPED)
        self.assertIn("requires ownership", detail)

    def test_bare_500_stays_generic(self) -> None:
        self.assertEqual(_interpret_claim_response("", 500)[0], CLAIM_ERROR)

    def test_bare_500_asks_the_website_form_for_the_reason(self) -> None:
        calls: list[str] = []

        class Resp(io.BytesIO):
            status = 200

            def geturl(self):
                return "https://store.steampowered.com/checkout/addfreelicense"

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def opener(req, timeout=20):
            calls.append(req.full_url)
            if "freelicense/addfreelicense" in req.full_url:
                raise urllib.error.HTTPError(req.full_url, 500, "x", {}, io.BytesIO(b""))
            return Resp('<div id="error_box">Für dieses Produkt wird das Basisspiel benötigt.</div>'.encode())

        status, detail = _claim_free_license_once(42, SteamWebSession("s", "l"), opener=opener)
        self.assertEqual(len(calls), 2)
        self.assertEqual(status, CLAIM_SKIPPED)
        self.assertIn("Basisspiel", detail)

    def test_both_endpoints_silent_keeps_http_500(self) -> None:
        def opener(req, timeout=20):
            raise urllib.error.HTTPError(req.full_url, 500, "x", {}, io.BytesIO(b""))

        status, detail = _claim_free_license_once(42, SteamWebSession("s", "l"), opener=opener)
        self.assertEqual(status, CLAIM_ERROR)
        self.assertTrue(detail.startswith("HTTP 500"))


if __name__ == "__main__":
    unittest.main()
