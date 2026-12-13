"""Tests for safe Steam leftover cleanup and environment setup."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.cleanup import cleanup_steam_leftovers, installed_appids, is_empty_dir_tree
from steam_idle.config import Settings
from steam_idle.library import Game
from steam_idle.scheduler import Scheduler
from steam_idle.steamworks import environment_for


class FakeRegistry:
    """In-memory stand-in for HKCU\\Software\\Valve\\Steam\\Apps."""

    def __init__(self, entries: dict[int, tuple[dict, int]]) -> None:
        self.entries = {k: (dict(v), sub) for k, (v, sub) in entries.items()}
        self.deleted: list[int] = []

    def list_appids(self) -> list[int]:
        return sorted(self.entries)

    def inspect_app(self, appid: int):
        return self.entries.get(appid)

    def delete_app(self, appid: int) -> bool:
        if appid in self.entries:
            del self.entries[appid]
            self.deleted.append(appid)
            return True
        return False


def _make_empty_shadercache(root: Path, appid: int) -> Path:
    base = root / "steamapps" / "shadercache" / str(appid)
    for sub in ("DXVK_state_cache", "fozmediav1", "fozpipelinesv6", "nvidiav1"):
        (base / sub).mkdir(parents=True, exist_ok=True)
    return base


class CleanupTests(unittest.TestCase):
    def test_environment_omits_overlay_game_id(self) -> None:
        env = environment_for(12345, base={"PATH": "/usr/bin", "SteamOverlayGameId": "999"})
        self.assertEqual(env["SteamAppId"], "12345")
        self.assertEqual(env["SteamGameId"], "12345")
        self.assertNotIn("SteamOverlayGameId", env)

    def test_is_empty_dir_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            empty = _make_empty_shadercache(root, 100)
            self.assertTrue(is_empty_dir_tree(empty))
            (empty / "nvidiav1" / "cache.bin").write_bytes(b"x")
            self.assertFalse(is_empty_dir_tree(empty))

    def test_cleanup_removes_only_empty_uninstalled_leftovers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            extra_lib = Path(tmp) / "GamesLib"
            (steam / "steamapps").mkdir(parents=True)
            (extra_lib / "steamapps").mkdir(parents=True)
            lib_vdf = (
                '"libraryfolders"\n{\n'
                f'  "0" {{ "path" "{steam.as_posix()}" }}\n'
                f'  "1" {{ "path" "{extra_lib.as_posix()}" }}\n'
                '}\n'
            )
            (steam / "steamapps" / "libraryfolders.vdf").write_text(lib_vdf, encoding="utf-8")

            # Installed games: 10 (primary), 20 (secondary library)
            (steam / "steamapps" / "appmanifest_10.acf").write_text('"AppState" { "appid" "10" }', encoding="utf-8")
            (extra_lib / "steamapps" / "appmanifest_20.acf").write_text('"AppState" { "appid" "20" }', encoding="utf-8")
            self.assertEqual(installed_appids(steam), {10, 20})

            sc_installed_10 = _make_empty_shadercache(steam, 10)
            sc_installed_20 = _make_empty_shadercache(extra_lib, 20)
            sc_orphan_30 = _make_empty_shadercache(steam, 30)
            sc_nonempty_40 = _make_empty_shadercache(steam, 40)
            (sc_nonempty_40 / "fozpipelinesv6" / "data.foz").write_bytes(b"real shader")

            reg = FakeRegistry({
                10: ({"Name": "Installed A", "Installed": 1}, 0),
                20: ({"Name": "Installed B"}, 0),                 # manifest exists -> must stay!
                30: ({"Name": "Idled Uninstalled"}, 0),           # orphan -> remove
                40: ({"Name": "Has Shader Data"}, 0),             # orphan registry -> remove
                50: ({"Installed": 1}, 0),                        # DLC -> must stay!
                60: ({"Name": "Running Now", "Running": 1}, 0),   # running -> must stay!
                70: ({"Name": "Updating", "Updating": 1}, 0),     # updating -> must stay!
                80: ({"Name": "Has Extra", "FmSysInfo": 1}, 0),   # extra value -> must stay!
                90: ({"Name": "Has Subkey"}, 1),                  # subkey -> must stay!
            })

            res = cleanup_steam_leftovers(steam, registry_backend=reg)
            self.assertEqual(res.shadercache_removed, 1)
            self.assertEqual(res.registry_removed, 2)
            self.assertTrue(sc_installed_10.exists())
            self.assertTrue(sc_installed_20.exists())
            self.assertFalse(sc_orphan_30.exists())
            self.assertTrue(sc_nonempty_40.exists())
            self.assertEqual(sorted(reg.deleted), [30, 40])
            for keep in (10, 20, 50, 60, 70, 80, 90):
                self.assertIn(keep, reg.entries)

    def test_targeted_cleanup_only_touches_requested_appids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp) / "Steam"
            (steam / "steamapps").mkdir(parents=True)
            sc_30 = _make_empty_shadercache(steam, 30)
            sc_31 = _make_empty_shadercache(steam, 31)
            reg = FakeRegistry({
                30: ({"Name": "Target"}, 0),
                31: ({"Name": "Other"}, 0),
            })

            res = cleanup_steam_leftovers(steam, appids={30}, registry_backend=reg)
            self.assertEqual(res.shadercache_removed, 1)
            self.assertEqual(res.registry_removed, 1)
            self.assertFalse(sc_30.exists())
            self.assertTrue(sc_31.exists())
            self.assertEqual(reg.deleted, [30])
            self.assertIn(31, reg.entries)

    def test_scheduler_cleanup_queue_waits_for_due_and_skips_active(self) -> None:
        cleaned: list[set[int]] = []
        sched = Scheduler([], Settings(), set(), log=lambda _: None, on_change=lambda *_: None,
                          on_cleanup=lambda ids: cleaned.append(set(ids)), cleanup_delay=5.0)
        sched._cleanup_queue[100] = 0.0        # already due
        sched._cleanup_queue[200] = 10**12     # not due yet

        class FakeJob:
            def __init__(self, appid: int) -> None:
                self.game = Game(appid, f"G{appid}")

        sched.jobs = [FakeJob(100)]            # still active -> must not be cleaned yet
        sched._flush_cleanup(force=False)
        self.assertEqual(cleaned, [])

        sched.jobs = []
        sched._flush_cleanup(force=False)      # 100 is due, 200 not yet
        self.assertEqual(cleaned, [{100}])

        sched._flush_cleanup(force=True)       # forced flush cleans remaining 200
        self.assertEqual(cleaned, [{100}, {200}])


if __name__ == "__main__":
    unittest.main()
