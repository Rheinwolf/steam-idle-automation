"""Steam login cookies: v3.0.7 Windows Credential Manager, v3.7.9 sealed as sia1: in config.json."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg
from steam_idle import credstore


class FakeStore:
    def __init__(self):
        self.items = {}

    def read(self, target):
        return self.items.get(target)

    def write(self, target, blob):
        self.items[target] = bytes(blob)
        return True

    def delete(self, target):
        return self.items.pop(target, None) is not None


class CredStoreTests(unittest.TestCase):
    def setUp(self):
        self.fake = FakeStore()
        credstore.set_backend(self.fake)
        self.path = Path(tempfile.mkdtemp()) / "config.json"

    def tearDown(self):
        credstore.set_backend(None)

    def test_encode_decode_roundtrip(self):
        self.assertEqual(credstore.decode(credstore.encode("abc", "765%7C%7Cey.x")), ("abc", "765%7C%7Cey.x"))
        self.assertEqual(credstore.decode(b"garbage"), ("", ""))
        self.assertEqual(credstore.decode(None), ("", ""))

    def _raw(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def test_save_seals_cookies_in_file(self):
        # v3.7.9: the cookies are sia1: values in config.json, the Credential Manager is not used.
        s = cfg.Settings(free_save_cookies=True, free_sessionid="sid1", free_steam_login_secure="sec1")
        cfg.save_settings(s, self.path)
        raw = self._raw()
        self.assertTrue(raw["free_sessionid"].startswith("sia1:"))
        self.assertTrue(raw["free_steam_login_secure"].startswith("sia1:"))
        self.assertNotIn("sid1", self.path.read_text(encoding="utf-8"))
        self.assertEqual(credstore.load_cookies(), ("", ""))
        loaded = cfg.load_settings(self.path)
        self.assertEqual((loaded.free_sessionid, loaded.free_steam_login_secure), ("sid1", "sec1"))

    def test_plaintext_cookies_are_sealed(self):
        self.path.write_text(json.dumps({"free_save_cookies": True, "free_sessionid": "old",
                                         "free_steam_login_secure": "oldsec"}), encoding="utf-8")
        loaded = cfg.load_settings(self.path)
        self.assertEqual(loaded.free_sessionid, "old")
        raw = self._raw()
        self.assertTrue(raw["free_sessionid"].startswith("sia1:"))
        self.assertNotIn("oldsec", self.path.read_text(encoding="utf-8"))

    def test_credential_manager_entry_moves_into_file(self):
        credstore.save_cookies("credsid", "credsec")
        self.path.write_text(json.dumps({"free_save_cookies": True, "free_sessionid": "",
                                         "free_steam_login_secure": ""}), encoding="utf-8")
        loaded = cfg.load_settings(self.path)
        self.assertEqual((loaded.free_sessionid, loaded.free_steam_login_secure), ("credsid", "credsec"))
        self.assertEqual(credstore.load_cookies(), ("", ""))
        raw = self._raw()
        self.assertTrue(raw["free_steam_login_secure"].startswith("sia1:"))
        again = cfg.load_settings(self.path)
        self.assertEqual(again.free_steam_login_secure, "credsec")

    def test_credential_manager_entry_dropped_when_not_remembered(self):
        credstore.save_cookies("credsid", "credsec")
        self.path.write_text(json.dumps({"free_save_cookies": False}), encoding="utf-8")
        loaded = cfg.load_settings(self.path)
        self.assertEqual(loaded.free_sessionid, "")
        self.assertEqual(credstore.load_cookies(), ("", ""))

    def test_opt_out_clears_the_store(self):
        credstore.save_cookies("a", "b")
        cfg.save_settings(cfg.Settings(free_save_cookies=False, free_sessionid="a"), self.path)
        self.assertEqual(credstore.load_cookies(), ("", ""))
        self.assertEqual(self._raw()["free_sessionid"], "")

    def test_oversized_blob_is_refused(self):
        self.assertFalse(credstore.save_cookies("s", "x" * 3000))


@unittest.skipUnless(sys.platform == "win32", "Windows Credential Manager only")
class RealWindowsCredentialManagerTests(unittest.TestCase):
    def test_write_read_delete(self):
        backend = credstore._WinCredBackend()
        target = "SteamIdleAutomation/UnitTest"
        blob = credstore.encode("sid", "sec" * 200)
        try:
            self.assertTrue(backend.write(target, blob))
            self.assertEqual(credstore.decode(backend.read(target)), ("sid", "sec" * 200))
        finally:
            backend.delete(target)
        self.assertIsNone(backend.read(target))


if __name__ == "__main__":
    unittest.main()
