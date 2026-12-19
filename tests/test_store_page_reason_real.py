"""v3.4.3: reasons read from real store page layouts (CSS trap, playtest, delisted app)."""
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from steam_idle import freepackages as fp  # noqa: E402
from steam_idle import store_userdata as su  # noqa: E402

# Shape of Idle Medieval Tavern's page (app 2404800): Early Access banner, an empty
# purchase area whose inline CSS names ".game_area_purchase_game_dropdown_right_panel".
EARLY_ACCESS_REAL = """<div class="early_access_header"><div class="heading"><h1>Early Access Game</h1></div></div>
<div id="game_area_purchase" class="game_area_purchase">
<!--[if lte IE 7]>
<style type="text/css">
.game_area_purchase_game_dropdown_right_panel .btn_addtocart { float: none; }
</style>
<![endif]-->
</div>"""

# Shape of Gridiron / NightSpawn: a closed playtest box.
PLAYTEST_REAL = """<div class="game_area_purchase_game"><h1>Join the GridIron Playtest</h1>
<p class="game_pt_note">Request access and you'll get notified when the developer is ready for more participants.</p>
<div class="game_purchase_action"><div class="btn_addtocart"><a class="btn_green_steamui btn_medium"><span>Request Access</span></a></div></div></div>"""


class RealLayoutTests(unittest.TestCase):
    def test_css_mention_is_not_a_buy_box(self):
        cat, text = fp.describe_store_page_without_free_sub(EARLY_ACCESS_REAL)
        self.assertEqual(cat, fp.SKIP_CAT_NO_FREE_SUB)
        self.assertIn("Early Access without a buy option", text)

    def test_closed_playtest(self):
        _, text = fp.describe_store_page_without_free_sub(PLAYTEST_REAL)
        self.assertIn("closed playtest", text)
        self.assertIn("Request access", text)
        self.assertEqual(fp._classify_skip_category(text), fp.SKIP_CAT_NO_FREE_SUB)


class _Resp(io.BytesIO):
    def __init__(self, data: bytes, url: str):
        super().__init__(data)
        self._url = url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class StorePageReasonTests(unittest.TestCase):
    def test_reads_the_page(self):
        opener = lambda req, timeout=20: _Resp(EARLY_ACCESS_REAL.encode(), "https://store.steampowered.com/app/2404800/")
        self.assertIn("Early Access", fp.store_page_reason(2404800, opener))

    def test_redirect_to_front_page_means_gone(self):
        opener = lambda req, timeout=20: _Resp(b"<html>front</html>", "https://store.steampowered.com/")
        self.assertIsNone(fp.store_page_reason(5, opener))

    def test_network_error_is_unknown(self):
        def opener(req, timeout=20):
            raise OSError("down")
        self.assertIsNone(fp.store_page_reason(5, opener))


class PrecheckUsesPageTests(unittest.TestCase):
    def _cache(self):
        import tempfile
        from pathlib import Path
        d = tempfile.mkdtemp()
        return su.AppDetailsCache(Path(d) / "c.json")

    def test_appdetails_unknown_but_page_explains(self):
        cache = self._cache()
        hit = su.precheck_reason(2404800, set(), cache, lambda aid: su.AppInfo(ok=False),
                                 fetch_page_reason=lambda aid: "Early Access without a buy option – no longer sold to new players (no free SubID)")
        self.assertEqual(hit[0], su.PRE_UNAVAILABLE)
        self.assertIn("Early Access", hit[1])
        self.assertIn("checked before claiming", hit[1])

    def test_without_page_keeps_old_text(self):
        cache = self._cache()
        hit = su.precheck_reason(7, set(), cache, lambda aid: su.AppInfo(ok=False),
                                 fetch_page_reason=lambda aid: None)
        self.assertIn("no store page", hit[1])


if __name__ == "__main__":
    unittest.main()
