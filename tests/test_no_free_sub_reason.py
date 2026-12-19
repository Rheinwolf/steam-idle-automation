"""v3.4.1: a store page without a free licence names its real reason (price, Early Access …)."""
import io
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from steam_idle import freepackages as fp  # noqa: E402

PAID_PAGE = """<div class="game_area_purchase_game_wrapper"><div class="game_area_purchase_game">
<h1>Buy Battlefield 6</h1><div class="discount_block"><div class="discount_pct">-75%</div>
<div class="discount_prices"><div class="discount_original_price">69,99€</div>
<div class="discount_final_price">17,49€</div></div></div></div></div>
<div class="game_area_dlc_row"><div class="game_area_dlc_price">4,99€</div></div>"""

EARLY_NO_BUY = """<div class="early_access_header"><h1>Early Access Game</h1></div>
<div class="glance_ctn">Idle Medieval Tavern</div>"""

NO_BUY = """<div class="apphub_AppName">Some delisted game</div>"""

COMING_SOON = """<div class="game_area_comingsoon game_area_bubble"><h1>Coming soon</h1></div>"""

PLAY_GAME = """<div class="game_area_purchase_game"><h1>Play Simutrans</h1>
<div class="game_purchase_price price">Free to Play</div>
<a class="btn_green_steamui btn_medium"><span>Play Game</span></a></div>"""

DELISTED = """<div class="game_area_purchase_game"><p>This item is no longer available on the Steam store.</p></div>"""


class DescribeStorePageTests(unittest.TestCase):
    def test_price_in_buy_box_is_paid_with_discount(self):
        cat, text = fp.describe_store_page_without_free_sub(PAID_PAGE)
        self.assertEqual(cat, fp.SKIP_CAT_PAID)
        self.assertIn("17,49€", text)
        self.assertIn("-75%", text)
        self.assertNotIn("4,99", text)  # a DLC row's price is not the game's
        self.assertEqual(fp._classify_skip_category(text), fp.SKIP_CAT_PAID)

    def test_early_access_without_buy_option(self):
        cat, text = fp.describe_store_page_without_free_sub(EARLY_NO_BUY)
        self.assertEqual(cat, fp.SKIP_CAT_NO_FREE_SUB)
        self.assertIn("Early Access", text)
        self.assertIn("no longer sold", text)
        self.assertEqual(fp._classify_skip_category(text), fp.SKIP_CAT_NO_FREE_SUB)

    def test_no_buy_box_at_all(self):
        cat, text = fp.describe_store_page_without_free_sub(NO_BUY)
        self.assertEqual(cat, fp.SKIP_CAT_NO_FREE_SUB)
        self.assertIn("no buy option", text)

    def test_coming_soon(self):
        _, text = fp.describe_store_page_without_free_sub(COMING_SOON)
        self.assertIn("coming soon", text)
        self.assertEqual(fp._classify_skip_category(text), fp.SKIP_CAT_NO_FREE_SUB)

    def test_free_to_play_only_in_client(self):
        cat, text = fp.describe_store_page_without_free_sub(PLAY_GAME)
        self.assertEqual(cat, fp.SKIP_CAT_NO_FREE_SUB)
        self.assertIn("Steam client", text)

    def test_delisted_notice(self):
        _, text = fp.describe_store_page_without_free_sub(DELISTED)
        self.assertIn("removed from sale", text)

    def test_empty_page_keeps_old_text(self):
        self.assertEqual(fp.describe_store_page_without_free_sub(""),
                         (fp.SKIP_CAT_NO_FREE_SUB, fp.NO_FREE_SUB_TEXT))


class _Resp(io.BytesIO):
    def __init__(self, data: bytes, url: str = "https://store.steampowered.com/app/1/"):
        super().__init__(data)
        self._url = url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class ResolveRemembersReasonTests(unittest.TestCase):
    def _opener(self, html: str, details: dict):
        def opener(req, timeout=20):
            url = req.full_url if hasattr(req, "full_url") else str(req)
            if "appdetails" in url:
                return _Resp(json.dumps(details).encode())
            return _Resp(("<div id=\"account_pulldown\">me</div>" + html).encode())
        return opener

    def test_paid_page_reason_survives_resolve(self):
        sess = fp.SteamWebSession(sessionid="a", steam_login_secure="b")
        subid, status = fp.resolve_free_subid(2807960, sess, opener=self._opener(PAID_PAGE, {"2807960": {"success": True, "data": {}}}))
        self.assertIsNone(subid)
        self.assertEqual(status, "no_free_sub")
        cat, text = fp.no_free_sub_detail(2807960)
        self.assertEqual(cat, fp.SKIP_CAT_PAID)
        self.assertIn("17,49€", text)
        # read once: a later lookup without news falls back to the plain text
        self.assertEqual(fp.no_free_sub_detail(2807960)[1], fp.NO_FREE_SUB_TEXT)

    def test_appdetails_price_fills_in_when_page_said_nothing(self):
        sess = fp.SteamWebSession(sessionid="a", steam_login_secure="b")
        details = {"55": {"success": True, "data": {"price_overview": {"final": 999, "discount_percent": 50, "final_formatted": "9,99€"}}}}
        page = '<div class="game_area_purchase_game"><h1>Buy</h1></div>'
        fp.resolve_free_subid(55, sess, opener=self._opener(page, details))
        cat, text = fp.no_free_sub_detail(55)
        self.assertEqual(cat, fp.SKIP_CAT_PAID)
        self.assertIn("9,99€", text)
        self.assertIn("-50 %", text)

    def test_unknown_app_gives_plain_text(self):
        self.assertEqual(fp.no_free_sub_detail(None), (fp.SKIP_CAT_NO_FREE_SUB, fp.NO_FREE_SUB_TEXT))
        self.assertEqual(fp.no_free_sub_detail(123456789)[1], fp.NO_FREE_SUB_TEXT)


if __name__ == "__main__":
    unittest.main()
