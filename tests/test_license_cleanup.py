import io
import json
import os
import sys
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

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


class LicenseCleanupWindowTests(unittest.TestCase):
    def test_window_lists_and_removes_selected(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        removed: list[int] = []
        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       free_sessionid="s", free_steam_login_secure="x"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    with mock.patch.object(app_mod.license_cleanup, "fetch_free_licenses",
                                           lambda *_a, **_k: lc.parse_licenses_page(PAGE)), \
                            mock.patch.object(app_mod.license_cleanup, "remove_free_license",
                                              lambda pid, *_a, **_k: (removed.append(pid), (lc.REMOVE_OK, ""))[1]), \
                            mock.patch.object(app_mod.license_cleanup, "REMOVE_DELAY_SECONDS", 0.0), \
                            mock.patch.object(app_mod.license_cleanup, "apply_kinds", _fake_kinds), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showwarning",
                                              lambda *a, **k: self.fail("no login in test")):
                        for key, val in (("free_sessionid", "s"), ("free_steam_login_secure", "x")):
                            if key in app.vars:
                                app.vars[key].set(val)
                        app.settings.free_sessionid, app.settings.free_steam_login_secure = "s", "x"
                        app._open_license_cleanup()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]

                        def find(widget, cls):
                            for child in widget.winfo_children():
                                if child.winfo_class() == cls:
                                    return child
                                hit = find(child, cls)
                                if hit is not None:
                                    return hit
                            return None

                        def pump(cond):
                            end = time.monotonic() + 5
                            while time.monotonic() < end and not cond():
                                root.update()
                                time.sleep(0.02)

                        tree = find(win, "Treeview")
                        # "only claimed" is on by default and nothing was claimed by the app -> switch it off
                        check = find(win, "TCheckbutton")
                        check.invoke()
                        pump(lambda: len(tree.get_children()) == 2)
                        self.assertEqual(list(tree.get_children()), ["12345", "777"])
                        # the game with achievements is protected: selecting both removes only the demo
                        self.assertEqual(tree.item("12345", "tags"), ("protected",))
                        tree.selection_set(["777", "12345"])
                        btn = [b for b in win.winfo_children()[0].winfo_children()[-1].winfo_children()
                               if "entfernen" in str(b.cget("text")).lower() or "remove" in str(b.cget("text")).lower()][0]
                        btn.invoke()
                        pump(lambda: list(tree.get_children()) == ["12345"])
                        self.assertEqual(removed, [777])
                        self.assertEqual(list(tree.get_children()), ["12345"])
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
