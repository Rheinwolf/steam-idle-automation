"""Tests the steamclient (Steam's own library) session against a fake library with vtables."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import steamclient  # noqa: E402
from steam_idle.steamclient import SteamClientSession, find_steamclient, is_steamclient  # noqa: E402
from steam_idle.steamworks import SteamworksError, find_dll  # noqa: E402

SOURCE = ROOT / "tests" / "fake_steam" / "fake_steamclient.c"
CC = shutil.which("gcc") or shutil.which("cc")


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class SteamClientSessionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        # A fresh copy per test keeps the static fake state clean
        self.lib = self.tmp / "steamclient.so"
        subprocess.run([CC, "-shared", "-fPIC", "-o", str(self.lib), str(SOURCE)], check=True)
        os.environ["SteamAppId"] = "480"
        os.environ.pop("FAKE_NOT_LOGGED_IN", None)

    def tearDown(self):
        os.environ.pop("FAKE_NOT_LOGGED_IN", None)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_connects_reads_and_unlocks_through_vtables(self):
        steam = SteamClientSession(self.lib, log=lambda m: None)
        self.assertEqual(steam.init(), "steamclient")
        self.assertEqual(steam.lib.fake_state(0), 1)  # one pipe
        self.assertEqual(steam.lib.fake_state(1), 1)  # one user
        self.assertEqual(steam.unlock_all_achievements(), (2, 3))
        self.assertGreaterEqual(steam.lib.fake_state(5), 1)  # RequestCurrentStats (slot 0)
        self.assertEqual(steam.lib.fake_state(4), 1)  # StoreStats (slot 10)
        self.assertEqual(steam.lib.fake_state(6), 3)  # callback queue drained
        steam.shutdown()
        self.assertEqual(steam.lib.fake_state(2), 1)  # pipe released
        self.assertEqual(steam.lib.fake_state(3), 1)  # user released
        self.assertFalse(steam.initialized)

    def test_list_and_lock_use_the_right_slots(self):
        steam = SteamClientSession(self.lib, log=lambda m: None)
        steam.init()
        rows = steam.list_achievements()
        self.assertEqual(len(rows), 3)
        self.assertEqual(sum(1 for r in rows if r.get("achieved")), 1)
        steam.set_achievements(lock=["ACH_TWO"])
        self.assertEqual(steam.lib.fake_state(7), 0)
        steam.shutdown()

    def test_not_logged_in_raises_and_releases_the_pipe(self):
        os.environ["FAKE_NOT_LOGGED_IN"] = "1"
        steam = SteamClientSession(self.lib, log=lambda m: None)
        with self.assertRaises(SteamworksError):
            steam.init()
        self.assertEqual(steam.lib.fake_state(2), 1)
        self.assertFalse(steam.initialized)

    def test_wrong_library_is_rejected(self):
        bad = self.tmp / "libnothing.so"
        subprocess.run([CC, "-shared", "-fPIC", "-o", str(bad), "-x", "c", "-"], input=b"int x;", check=True)
        with self.assertRaises(SteamworksError):
            SteamClientSession(bad, log=lambda m: None).init()


class SteamClientDiscoveryTests(unittest.TestCase):
    def test_recognises_steamclient_names(self):
        self.assertTrue(is_steamclient(r"C:\Program Files (x86)\Steam\steamclient64.dll"))
        self.assertTrue(is_steamclient("/home/x/.steam/sdk64/steamclient.so"))
        self.assertFalse(is_steamclient("steam_api64.dll"))

    def test_normalize_mode(self):
        self.assertEqual(steamclient.normalize_mode("SteamClient"), "steamclient")
        self.assertEqual(steamclient.normalize_mode("Game"), "game")
        # Steam's own library is the default; the old default "auto" now means it too.
        self.assertEqual(steamclient.DEFAULT_MODE, "steamclient")
        self.assertEqual(steamclient.normalize_mode("auto"), "steamclient")
        self.assertEqual(steamclient.normalize_mode("weird"), "steamclient")
        self.assertEqual(steamclient.normalize_mode(None), "steamclient")

    def test_finds_windows_and_linux_locations(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            steam = root / "Steam"
            steam.mkdir()
            self.assertIsNone(find_steamclient(plat="win32", home=root, steam_folder=steam))
            (steam / "steamclient64.dll").write_bytes(b"MZ")
            self.assertEqual(find_steamclient(plat="win32", home=root, steam_folder=steam),
                             steam / "steamclient64.dll")
            sdk = root / ".steam" / "sdk64"
            sdk.mkdir(parents=True)
            (sdk / "steamclient.so").write_bytes(b"\x7fELF")
            self.assertEqual(find_steamclient(plat="linux", home=root, steam_folder=None), sdk / "steamclient.so")

    def test_find_dll_steamclient_mode_and_fallback(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            fake = root / "steamclient.so"
            fake.write_bytes(b"\x7fELF")
            orig = steamclient.find_steamclient
            try:
                steamclient.find_steamclient = lambda *a, **k: fake
                self.assertEqual(find_dll(mode="steamclient", platform="linux"), fake)
                # Default (no mode) = Steam's own library.
                self.assertEqual(find_dll(platform="linux"), fake)
                # Debug option "game": no game ships libsteam_api here, so Steam's own is used.
                with mock.patch("steam_idle.steamworks.find_steam_dll", return_value=None), \
                        mock.patch("steam_idle.library.find_steam_folder", return_value=None):
                    self.assertEqual(find_dll(mode="game", platform="linux"), fake)
                steamclient.find_steamclient = lambda *a, **k: None
                with self.assertRaises(SteamworksError):
                    find_dll(mode="steamclient", platform="linux")
            finally:
                steamclient.find_steamclient = orig


class SteamLibrarySettingTest(unittest.TestCase):
    """v3.7.x: Steam's own steamclient64.dll is the default everywhere; the game DLL is a debug option."""

    def test_default_and_migration(self):
        import json
        from steam_idle import config
        self.assertEqual(config.Settings().steam_library, "steamclient")
        with tempfile.TemporaryDirectory() as raw:
            target = Path(raw) / "config.json"
            for stored, expected in (("auto", "steamclient"), ("steamclient", "steamclient"),
                                     ("game", "game"), ("nonsense", "steamclient")):
                target.write_text(json.dumps({"steam_library": stored}), encoding="utf-8")
                self.assertEqual(config.load_settings(target).steam_library, expected, stored)


if __name__ == "__main__":
    unittest.main()
