import io
import json
import tempfile
import unittest
import urllib.parse
from pathlib import Path

from steam_idle import license_cleanup as lc
from steam_idle.freepackages import SteamWebSession

PAGE = """
<script>g_sessionID = "abcdef0123456789abcdef01";</script>
<table class="account_table">
<tr><th>Date</th><th>Item</th><th>Acquisition method</th></tr>
<tr>
  <td class="license_date_col">17 Dec, 2026</td>
  <td>
    <div class="free_license_remove_link"><a href="javascript:RemoveFreeLicense( 12345, 'Alpha &amp; Co' );">Remove</a></div>
    Alpha &amp; Co
  </td>
  <td class="license_acquisition_col">Complimentary</td>
</tr>
<tr>
  <td class="license_date_col">1 Jan, 2020</td>
  <td>Paid Game</td>
  <td class="license_acquisition_col">Steam Store</td>
</tr>
<tr>
  <td class="license_date_col">2 Feb, 2021</td>
  <td><div class="free_license_remove_link"><a href="javascript:RemoveFreeLicense( 777, 'It\\'s Free' );">Remove</a></div></td>
  <td class="license_acquisition_col">Complimentary</td>
</tr>
</table>
"""


class _Resp(io.BytesIO):
    def __init__(self, body: bytes, status: int = 200, url: str = lc.LICENSES_URL):
        super().__init__(body)
        self.status = status
        self._url = url

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class LicenseCleanupTests(unittest.TestCase):
    def test_parse_only_removable(self):
        lics = lc.parse_licenses_page(PAGE)
        self.assertEqual([lic.packageid for lic in lics], [12345, 777])
        self.assertEqual(lics[0].name, "Alpha & Co")
        self.assertEqual(lics[0].acquired, "17 Dec, 2026")
        self.assertEqual(lics[1].name, "It's Free")  # name from the link when the cell has none

    def test_mark_and_filter(self):
        lics = lc.mark_claimed(lc.parse_licenses_page(PAGE), {777})
        self.assertEqual([lic.claimed_by_app for lic in lics], [False, True])
        self.assertEqual([l.packageid for l in lc.filter_licenses(lics, only_claimed=True)], [777])
        self.assertEqual([l.packageid for l in lc.filter_licenses(lics, "alpha")], [12345])
        self.assertEqual([l.packageid for l in lc.filter_licenses(lics, "777")], [777])

    def test_fetch_detects_login(self):
        s = SteamWebSession("abc", "def")
        lics = lc.fetch_free_licenses(s, opener=lambda req, timeout=30: _Resp(PAGE.encode()))
        self.assertEqual(len(lics), 2)
        out = lc.fetch_free_licenses(s, opener=lambda req, timeout=30: _Resp(
            b"<html>login</html>", url="https://store.steampowered.com/login/?redir=account"))
        self.assertIsNone(out)

    def test_remove_posts_sessionid_and_packageid(self):
        seen = {}

        def opener(req, timeout=20):
            seen["url"] = req.full_url
            seen["body"] = urllib.parse.parse_qs(req.data.decode())
            return _Resp(b'{"success":true}')

        s = SteamWebSession("sess123", "secure")
        self.assertEqual(lc.remove_free_license(55, s, opener=opener), (lc.REMOVE_OK, ""))
        self.assertEqual(seen["url"], lc.REMOVE_URL)
        self.assertEqual(seen["body"]["packageid"], ["55"])
        self.assertEqual(seen["body"]["sessionid"], ["sess123"])

    def test_interpret_answers(self):
        self.assertEqual(lc.interpret_remove_response(200, '{"success": 1}')[0], lc.REMOVE_OK)
        self.assertEqual(lc.interpret_remove_response(200, '{"success": false}')[0], lc.REMOVE_FAILED)
        self.assertEqual(lc.interpret_remove_response(403, "")[0], lc.REMOVE_AUTH)
        self.assertEqual(lc.interpret_remove_response(500, "")[0], lc.REMOVE_FAILED)
        self.assertEqual(lc.interpret_remove_response(200, "<html>please login</html>")[0], lc.REMOVE_AUTH)
        self.assertEqual(lc.remove_free_license(1, SteamWebSession("", ""))[0], lc.REMOVE_AUTH)


def _fake_kinds(lics, *_a, **_k):
    for lic in lics:
        lic.kind, lic.achievements = (lc.KIND_GAME, True) if lic.packageid == 12345 else (lc.KIND_DEMO, False)
    return lics


class LicenseKindTests(unittest.TestCase):
    GAME = {"id": 1, "success": 1, "included_items": {"included_apps": [
        {"appid": 220, "type": 0, "categories": {"feature_categoryids": [22, 29]}},
        {"appid": 219, "type": 1}]}}
    DEMO = {"id": 2, "success": 1, "included_items": {"included_apps": [
        {"appid": 219, "type": 1, "related_items": {"parent_appid": 220}}]}}
    TOOL = {"id": 3, "success": 1, "included_items": {"included_apps": [
        {"appid": 431960, "type": 6, "categories": {"feature_categoryids": [22]}}]}}
    BARE = {"id": 4, "success": 1, "included_types": [4], "included_appids": [9]}

    def test_classify(self):
        self.assertEqual(lc.classify_item(self.GAME), (lc.KIND_GAME, True, [220, 219]))
        self.assertEqual(lc.classify_item(self.DEMO), (lc.KIND_DEMO, False, [219]))
        self.assertEqual(lc.classify_item(self.TOOL), (lc.KIND_SOFTWARE, True, [431960]))
        self.assertEqual(lc.classify_item(self.BARE), (lc.KIND_DLC, None, [9]))
        self.assertEqual(lc.classify_item({"id": 5}), (lc.KIND_UNKNOWN, None, []))

    def test_apply_kinds_caches_and_filters(self):
        calls = []

        def opener(req, timeout=0):
            calls.append(req.full_url)
            return _Resp(json.dumps({"response": {"store_items": [
                dict(self.GAME, id=12345), dict(self.DEMO, id=777), {"id": 5, "success": 15}]}}).encode())

        with tempfile.TemporaryDirectory() as tmp:
            lics = lc.parse_licenses_page(PAGE)
            lc.apply_kinds(lics, Path(tmp), opener=opener, sleep=lambda s: None, now=1000)
            by = {x.packageid: x for x in lics}
            self.assertEqual((by[12345].kind, by[12345].achievements), (lc.KIND_GAME, True))
            self.assertEqual((by[777].kind, by[777].achievements), (lc.KIND_DEMO, False))
            self.assertEqual([x.packageid for x in lc.filter_licenses(lics, kind=lc.KIND_DEMO)], [777])
            self.assertEqual([x.packageid for x in lc.removable(lics, True)], [777])
            self.assertEqual(len(lc.removable(lics, False)), 2)
            again = lc.parse_licenses_page(PAGE)
            lc.apply_kinds(again, Path(tmp), opener=opener, now=2000)
            self.assertEqual(len(calls), 1)            # answered from the cache
            self.assertEqual(again[0].kind, lc.KIND_GAME)


if __name__ == "__main__":
    unittest.main()
