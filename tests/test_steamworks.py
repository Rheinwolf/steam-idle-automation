"""Tests the Steamworks wrapper and worker against fake Steam libraries.

The fake libraries are compiled with gcc (Linux/macOS CI only); the real tool
runs on Windows with Valve's steam_api64.dll.
"""

import ctypes
import os
import shutil
import subprocess
import sys
import time
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import worker  # noqa: E402
from steam_idle.steamworks import Steamworks, SteamworksError, _is_pe64, find_dll, find_steam_dll  # noqa: E402

SOURCE = ROOT / "tests" / "fake_steam" / "fake_steam_api.c"
CC = shutil.which("gcc") or shutil.which("cc")


def build(variant: str, folder: Path) -> Path:
    out = folder / f"fake_{variant.lower()}.so"
    subprocess.run([CC, "-shared", "-fPIC", f"-D{variant}", "-o", str(out), str(SOURCE)], check=True)
    return out


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class SteamworksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.modern = build("MODERN", cls.tmp)
        cls.legacy = build("LEGACY", cls.tmp)
        cls.client = build("CLIENT", cls.tmp)
        cls.empty = build("NONE", cls.tmp)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def setUp(self):
        os.environ["SteamAppId"] = "480"

    def test_modern_sdk_initflat_and_unlock(self):
        steam = Steamworks(self.modern, log=lambda m: None)
        self.assertEqual(steam.init(), "SteamAPI_InitFlat")
        self.assertEqual(steam.unlock_all_achievements(), (2, 3))
        self.assertEqual(steam.lib.fake_state(3), 1)  # StoreStats called once
        self.assertEqual(steam.lib.fake_state(4), 0)  # RequestCurrentStats not available
        steam.shutdown()
        self.assertEqual(steam.lib.fake_state(1), 1)

    def test_legacy_sdk_init_and_request_stats(self):
        steam = Steamworks(self.legacy, log=lambda m: None)
        self.assertEqual(steam.init(), "SteamAPI_Init")
        self.assertEqual(steam.unlock_all_achievements(), (2, 3))
        self.assertEqual(steam.lib.fake_state(4), 1)  # RequestCurrentStats was used
        steam.shutdown()

    def test_client_sdk_via_isteamclient_v011(self):
        steam = Steamworks(self.client, log=lambda m: None)
        self.assertEqual(steam.init(), "SteamAPI_Init")
        self.assertEqual(steam.unlock_all_achievements(), (2, 3))
        self.assertEqual(steam.lib.fake_state(3), 1)  # StoreStats called once
        self.assertEqual(steam.lib.fake_state(4), 1)  # RequestCurrentStats was used
        steam.shutdown()

    def test_paced_achievements_limit_and_per_unlock_store(self):
        # Run in a fresh subprocess so static achieved[] state starts clean
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        env.pop("SteamAppId", None)
        started = time.monotonic()
        proc = subprocess.run(
            [sys.executable, "-m", "steam_idle.worker", "--appid", "480", "--achievements-only",
             "--achievements-max", "1", "--achievements-delay", "0.2", "--dll", str(self.modern)],
            env=env, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("Achievement 1/1: ACH_ONE", proc.stdout)
        self.assertIn("Achievements: 1 newly unlocked, 3 in total, 1 remaining", proc.stdout)
        self.assertIn("STATUS finished", proc.stdout)
        self.assertLess(time.monotonic() - started, 30)

    def test_initflat_error_message(self):
        os.environ["SteamAppId"] = "1"
        steam = Steamworks(self.modern, log=lambda m: None)
        with self.assertRaisesRegex(SteamworksError, "No appID found"):
            steam.init()

    def test_dll_without_init(self):
        steam = Steamworks(self.empty, log=lambda m: None)
        with self.assertRaises(SteamworksError):
            steam.init()

    def test_find_dll_missing(self):
        with self.assertRaises(SteamworksError):
            find_dll(str(self.tmp / "nope.dll"))

    def test_worker_end_to_end(self):
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        env.pop("SteamAppId", None)  # the worker must set it itself
        proc = subprocess.run(
            [sys.executable, "-m", "steam_idle.worker", "--appid", "480", "--minutes", "0.05",
             "--achievements", "--dll", str(self.modern)],
            env=env, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("STATUS running", proc.stdout)
        self.assertIn("2 newly unlocked, 3 in total", proc.stdout)
        self.assertIn("STATUS finished", proc.stdout)

    def test_worker_achievements_only(self):
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        env.pop("SteamAppId", None)
        started = time.monotonic()
        proc = subprocess.run(
            [sys.executable, "-m", "steam_idle.worker", "--appid", "480", "--achievements-only",
             "--dll", str(self.modern)],
            env=env, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("2 newly unlocked, 3 in total", proc.stdout)
        self.assertIn("STATUS saving", proc.stdout)
        self.assertNotIn("STATUS running", proc.stdout)
        self.assertIn("STATUS finished", proc.stdout)
        self.assertLess(time.monotonic() - started, 30)

    def test_worker_stop_file(self):
        stop = self.tmp / "stop"
        stop.write_text("x")
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        proc = subprocess.run(
            [sys.executable, "-m", "steam_idle.worker", "--appid", "480", "--minutes", "5",
             "--dll", str(self.modern), "--stop-file", str(stop)],
            env=env, capture_output=True, text=True, timeout=60,
        )
        self.assertIn("STATUS stopped", proc.stdout)

    def test_worker_missing_dll_exit_code(self):
        env = dict(os.environ, PYTHONPATH=str(ROOT / "src"))
        proc = subprocess.run(
            [sys.executable, "-m", "steam_idle.worker", "--appid", "480", "--minutes", "1",
             "--dll", str(self.tmp / "missing.dll")],
            env=env, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, worker.EXIT_DLL)


class ArgumentTests(unittest.TestCase):
    def test_default_is_twelve_hours(self):
        self.assertEqual(worker.parse_args(["--appid", "480"]).seconds, 12 * 3600)

    def test_minutes(self):
        self.assertEqual(worker.parse_args(["--appid", "480", "--minutes", "2"]).seconds, 120)

    def test_achievements_only_is_short(self):
        args = worker.parse_args(["--appid", "480", "--achievements-only"])
        self.assertTrue(args.achievements)
        self.assertEqual(args.seconds, worker.ACHIEVEMENT_FLUSH_SECONDS)
        self.assertEqual((args.achievements_max, args.achievements_delay), (0, 0.0))

    def test_achievements_pacing_args(self):
        args = worker.parse_args(["--appid", "480", "--achievements-only",
                                  "--achievements-max", "5", "--achievements-delay", "12.5"])
        self.assertEqual(args.achievements_max, 5)
        self.assertEqual(args.achievements_delay, 12.5)

    def test_format_duration(self):
        self.assertEqual(worker.format_duration(3725), "1:02:05")


class PacingLogicTests(unittest.TestCase):
    """Cross-platform test of unlock_achievements limit, per-achievement StoreStats, and stop."""

    def _make_fake_steamworks(self):
        sw = Steamworks.__new__(Steamworks)
        sw.log = lambda m: None
        sw._stats = 1
        sw.initialized = True
        achieved = {b"A1": False, b"A2": True, b"A3": False, b"A4": False}
        names = [b"A1", b"A2", b"A3", b"A4"]
        stores: list[list[bytes]] = []
        sw.run_callbacks = lambda: None
        sw._user_stats = lambda: 1
        sw.load_stats = lambda timeout=15.0: len(names)

        def get_name(_s, i):
            return names[i]

        def get_state(_s, n, ptr):
            ctypes.cast(ptr, ctypes.POINTER(ctypes.c_bool)).contents.value = achieved[n]
            return True

        def set_ach(_s, n):
            achieved[n] = True
            return True

        def store(_s):
            stores.append([k for k, v in achieved.items() if v])
            return True

        mapping = {
            "GetAchievementName": get_name,
            "GetAchievement": get_state,
            "SetAchievement": set_ach,
            "StoreStats": store,
        }
        sw._stats_fn = lambda method, *_a, **_kw: mapping.get(method)
        return sw, stores

    def test_max_count_and_per_achievement_store(self):
        sw, stores = self._make_fake_steamworks()
        events = []
        t0 = time.monotonic()
        unlocked, total, remaining = sw.unlock_achievements(
            max_count=2, delay_seconds=0.08, on_unlock=lambda n, p, name: events.append((n, p, name))
        )
        elapsed = time.monotonic() - t0
        self.assertEqual((unlocked, total, remaining), (2, 4, 1))
        self.assertEqual(len(stores), 2)  # stored after EACH individual unlock
        self.assertEqual(events, [(1, 2, "A1"), (2, 2, "A3")])
        self.assertGreaterEqual(elapsed, 0.06)

    def test_stop_interrupts_delay_immediately(self):
        sw, stores = self._make_fake_steamworks()
        stop_flag = [False]

        def on_unlock(n, _p, _name):
            if n == 1:
                stop_flag[0] = True

        t0 = time.monotonic()
        unlocked, total, remaining = sw.unlock_achievements(
            max_count=3, delay_seconds=30.0, should_stop=lambda: stop_flag[0], on_unlock=on_unlock
        )
        self.assertEqual((unlocked, total, remaining), (1, 4, 2))
        self.assertEqual(len(stores), 1)
        self.assertLess(time.monotonic() - t0, 2.0)

    def test_server_protected_achievements_do_not_leave_unattempted(self):
        sw, stores = self._make_fake_steamworks()
        orig = sw._stats_fn
        sw._stats_fn = lambda m, *a, **kw: (lambda _s, _n: False) if m == "SetAchievement" else orig(m, *a, **kw)
        unlocked, total, remaining = sw.unlock_achievements(max_count=0, delay_seconds=0.0)
        self.assertEqual((unlocked, total, remaining), (0, 4, 0))
        self.assertEqual(len(stores), 0)


class AutoDllDiscoveryTests(unittest.TestCase):
    @staticmethod
    def _fake_pe(machine: int, payload: bytes = b"") -> bytes:
        header = bytearray(0x40)
        header[:2] = b"MZ"
        header[0x3C:0x40] = (0x40).to_bytes(4, "little")
        pe = b"PE\x00\x00" + machine.to_bytes(2, "little") + b"\x00" * 16
        return bytes(header) + pe + payload

    def test_find_steam_dll_prefers_modern_64bit(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            # 1) 32-bit DLL should be ignored
            g1 = steam / "steamapps" / "common" / "AAA_32bit"
            g1.mkdir(parents=True)
            (g1 / "steam_api64.dll").write_bytes(self._fake_pe(0x014C, b"SteamAPI_InitFlat"))
            # 2) Ancient 64-bit DLL without flat achievement exports should be skipped
            g_old = steam / "steamapps" / "common" / "AAB_Ancient"
            g_old.mkdir(parents=True)
            (g_old / "steam_api64.dll").write_bytes(self._fake_pe(0x8664, b"SteamAPI_Init\x00SteamUserStats"))
            # 3) Legacy 64-bit DLL with flat achievement exports (valid fallback)
            g2 = steam / "steamapps" / "common" / "BBB_Legacy"
            g2.mkdir(parents=True)
            legacy_dll = g2 / "steam_api64.dll"
            legacy_dll.write_bytes(self._fake_pe(
                0x8664, b"SteamAPI_Init\x00SteamAPI_ISteamUserStats_SetAchievement\x00SteamAPI_ISteamUserStats_StoreStats"))
            # 4) Modern 64-bit DLL (preferred)
            g3 = steam / "steamapps" / "common" / "CCC_Modern" / "bin"
            g3.mkdir(parents=True)
            modern_dll = g3 / "steam_api64.dll"
            modern_dll.write_bytes(self._fake_pe(
                0x8664, b"SteamAPI_InitFlat\x00SteamAPI_ISteamUserStats_SetAchievement\x00SteamAPI_ISteamUserStats_StoreStats"))

            self.assertFalse(_is_pe64(g1 / "steam_api64.dll"))
            self.assertTrue(_is_pe64(legacy_dll))
            self.assertEqual(find_steam_dll(steam), modern_dll)

            # Without modern DLL, falls back to valid 64-bit legacy DLL
            modern_dll.unlink()
            self.assertEqual(find_steam_dll(steam), legacy_dll)


if __name__ == "__main__":
    unittest.main()
