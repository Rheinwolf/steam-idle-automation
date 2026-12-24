"""Crash-safe storage + three-way merge (v3.4.5). Only artificial data in temporary folders."""

from __future__ import annotations

import json
import multiprocessing
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg  # noqa: E402
from steam_idle import safe_store  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "shared"


def _merge_cases() -> dict:
    return json.loads((FIXTURES / "merge_cases.json").read_text(encoding="utf-8"))


def _worker_save_key(args) -> None:
    folder, key, rounds = args
    sys.path.insert(0, str(ROOT / "src"))
    from steam_idle import safe_store as ss
    path = Path(folder) / "config.json"
    for i in range(rounds):
        ss.forget(path)
        current = ss.read_json(path, default={}, expect=dict) or {}
        ss.remember(path, current)
        ours = dict(current)
        ours[key] = i
        ss.save_json_merged(path, ours)


def _worker_add_done(args) -> None:
    folder, start, count = args
    sys.path.insert(0, str(ROOT / "src"))
    from steam_idle import safe_store as ss
    path = Path(folder) / "done.json"
    for appid in range(start, start + count):
        ss.forget(path)
        current = ss.read_json(path, default=[], expect=list) or []
        ss.remember(path, sorted(current))
        ss.save_id_set_merged(path, set(current) | {appid})


class SharedMergeFixtureTest(unittest.TestCase):
    """The same JSON fixture runs in flutter_preview/test/safe_store_test.dart."""

    def test_dict_cases(self) -> None:
        for case in _merge_cases()["dict_cases"]:
            with self.subTest(case["name"]):
                got = safe_store.merge_dict(case["base"], case["ours"], case["disk"])
                self.assertTrue(safe_store.values_equal(got, case["expected"]), f"{got} != {case['expected']}")

    def test_id_set_cases(self) -> None:
        for case in _merge_cases()["id_set_cases"]:
            with self.subTest(case["name"]):
                self.assertEqual(safe_store.merge_id_set(case["base"], case["ours"], case["disk"]), case["expected"])


class AtomicWriteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.path = self.dir / "config.json"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def leftovers(self) -> list[str]:
        return sorted(p.name for p in self.dir.iterdir() if p.name.endswith(".tmp") or p.name.endswith(".lock"))

    def test_write_creates_file_and_backup_of_previous_valid_version(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        self.assertFalse((self.dir / "config.json.bak").exists())
        safe_store.atomic_write_json(self.path, {"v": 2})
        self.assertEqual(json.loads(self.path.read_text("utf-8")), {"v": 2})
        self.assertEqual(json.loads((self.dir / "config.json.bak").read_text("utf-8")), {"v": 1})
        self.assertEqual(self.leftovers(), [])

    def test_damaged_file_never_overwrites_good_backup(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        safe_store.atomic_write_json(self.path, {"v": 2})  # .bak = v1
        self.path.write_text("{ broken", encoding="utf-8")
        safe_store.atomic_write_json(self.path, {"v": 3})
        self.assertEqual(json.loads((self.dir / "config.json.bak").read_text("utf-8")), {"v": 1})

    def test_only_one_backup_file_exists(self) -> None:
        for i in range(20):
            safe_store.atomic_write_json(self.path, {"v": i})
        names = sorted(p.name for p in self.dir.iterdir())
        self.assertEqual(names, ["config.json", "config.json.bak"])

    def test_interrupted_replace_keeps_old_file(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        with mock.patch("steam_idle.safe_store.os.replace", side_effect=OSError("simulated crash")):
            with self.assertRaises(safe_store.StoreError):
                safe_store.atomic_write_json(self.path, {"v": 2}, keep_backup=False)
        self.assertEqual(json.loads(self.path.read_text("utf-8")), {"v": 1})
        self.assertEqual(self.leftovers(), [])

    def test_disk_full_during_flush_keeps_old_file(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        with mock.patch("steam_idle.safe_store.os.fsync", side_effect=OSError(28, "No space left on device")):
            with self.assertRaises(safe_store.StoreError):
                safe_store.atomic_write_json(self.path, {"v": 2})
        self.assertEqual(json.loads(self.path.read_text("utf-8")), {"v": 1})
        self.assertEqual(self.leftovers(), [])

    def test_locked_target_is_retried(self) -> None:
        real = os.replace
        calls = {"n": 0}

        def flaky(src, dst):
            calls["n"] += 1
            if calls["n"] < 3:
                raise PermissionError("held by a sync client")
            return real(src, dst)

        with mock.patch("steam_idle.safe_store.os.replace", side_effect=flaky), \
                mock.patch("steam_idle.safe_store.time.sleep"):
            safe_store.atomic_write_json(self.path, {"v": 7}, keep_backup=False)
        self.assertEqual(json.loads(self.path.read_text("utf-8")), {"v": 7})
        self.assertEqual(calls["n"], 3)

    @unittest.skipIf(os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0),
                     "permission bits not enforced here")
    def test_read_only_folder_raises_and_keeps_data(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        os.chmod(self.dir, 0o500)
        try:
            with self.assertRaises(safe_store.StoreError):
                safe_store.atomic_write_json(self.path, {"v": 2})
        finally:
            os.chmod(self.dir, 0o700)
        self.assertEqual(json.loads(self.path.read_text("utf-8")), {"v": 1})

    def test_unique_temp_names(self) -> None:
        names = set()
        real_open = open

        def spy(file, *a, **kw):
            if str(file).endswith(".tmp"):
                names.add(Path(file).name)
            return real_open(file, *a, **kw)

        with mock.patch("builtins.open", side_effect=spy):
            for i in range(5):
                safe_store.atomic_write_json(self.path, {"v": i}, keep_backup=False)
        self.assertEqual(len(names), 5)
        for n in names:
            self.assertRegex(n, r"^config\.json\.\d+\.[0-9a-f]{8}\.tmp$")

    def test_stray_temp_cleanup_only_removes_old_own_files(self) -> None:
        old = self.dir / "config.json.1234.deadbeef.tmp"
        old.write_text("x")
        os.utime(old, (time.time() - 7200, time.time() - 7200))
        fresh = self.dir / "config.json.1234.cafebabe.tmp"
        fresh.write_text("x")
        foreign = self.dir / "someone-else.tmp"
        foreign.write_text("x")
        os.utime(foreign, (time.time() - 7200, time.time() - 7200))
        self.assertEqual(safe_store.cleanup_stray_temp_files(self.dir), 1)
        self.assertFalse(old.exists())
        self.assertTrue(fresh.exists() and foreign.exists())


class RecoveryTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.path = self.dir / "config.json"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def held(self, times: int):
        """Another program (virus scanner, cloud sync) holds the file open for the first ``times`` reads."""
        real, left = Path.read_text, {"n": times}

        def read(path, *args, **kw):
            if path == self.path and left["n"] > 0:
                left["n"] -= 1
                raise PermissionError(13, "in use")
            return real(path, *args, **kw)
        waits = mock.patch("steam_idle.safe_store.time.sleep")
        self.addCleanup(waits.stop)
        waits.start()
        return mock.patch.object(Path, "read_text", read)

    def test_a_file_in_use_for_a_moment_is_not_damaged(self) -> None:
        """v4.7.6, seen on a real PC: a good file was called damaged and older values were used."""
        safe_store.atomic_write_json(self.path, {"v": 1})
        safe_store.atomic_write_json(self.path, {"v": 2})
        with self.held(3):
            self.assertEqual(safe_store.read_json(self.path, expect=dict), {"v": 2})
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_OK)
        self.assertFalse((self.dir / "config.json.corrupt").exists())

    def test_a_file_that_stays_in_use_is_left_alone(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1, "other": "old"})
        safe_store.atomic_write_json(self.path, {"v": 2, "other": "new"})
        safe_store.remember(self.path, {"v": 2, "other": "new"})
        with self.held(999):
            self.assertEqual(safe_store.read_json(self.path, expect=dict), {"v": 1, "other": "old"})   # the backup
            self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_LOCKED)
            with self.assertRaises(safe_store.StoreError):      # merging with the backup would lose "new"
                safe_store.save_json_merged(self.path, {"v": 3})
        self.assertFalse((self.dir / "config.json.corrupt").exists())
        self.assertEqual(safe_store.save_json_merged(self.path, {"v": 3}), {"v": 3, "other": "new"})
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_OK)

    def test_an_id_list_in_use_is_not_shortened(self) -> None:
        safe_store.save_id_set_merged(self.path, [1])
        safe_store.save_id_set_merged(self.path, [1, 2])
        with self.held(999), self.assertRaises(safe_store.StoreError):
            safe_store.save_id_set_merged(self.path, [1, 2, 3])
        self.assertEqual(safe_store.save_id_set_merged(self.path, [1, 2, 3]), [1, 2, 3])

    def test_empty_file_recovers_from_backup(self) -> None:
        safe_store.atomic_write_json(self.path, {"v": 1})
        safe_store.atomic_write_json(self.path, {"v": 2})
        self.path.write_text("", encoding="utf-8")
        self.assertEqual(safe_store.read_json(self.path, expect=dict), {"v": 1})
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_RECOVERED)
        self.assertTrue((self.dir / "config.json.corrupt").exists())

    def test_invalid_json_without_backup_gives_default(self) -> None:
        self.path.write_text("[1, 2", encoding="utf-8")
        self.assertEqual(safe_store.read_json(self.path, default={"d": 1}, expect=dict), {"d": 1})
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_CORRUPT)
        self.assertEqual((self.dir / "config.json.corrupt").read_text("utf-8"), "[1, 2")

    def test_wrong_structure_counts_as_damaged(self) -> None:
        self.path.write_text("[1, 2]", encoding="utf-8")
        self.assertIsNone(safe_store.read_json(self.path, expect=dict))
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_CORRUPT)

    def test_missing_file_with_backup_recovers(self) -> None:
        (self.dir / "config.json.bak").write_text('{"v": 5}', encoding="utf-8")
        self.assertEqual(safe_store.read_json(self.path, expect=dict), {"v": 5})
        self.assertEqual(safe_store.last_status(self.path), safe_store.STATUS_RECOVERED)

    def test_settings_load_corrupt_then_save_keeps_corrupt_copy(self) -> None:
        self.path.write_text("{ not json", encoding="utf-8")
        s = cfg.load_settings(self.path)
        self.assertEqual(cfg.settings_load_status(self.path), safe_store.STATUS_CORRUPT)
        s.max_parallel = 7
        cfg.save_settings(s, self.path)
        self.assertEqual(json.loads(self.path.read_text("utf-8"))["max_parallel"], 7)
        self.assertEqual((self.dir / "config.json.corrupt").read_text("utf-8"), "{ not json")


class LockTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "config.json"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_lock_file_removed_after_use_and_reentrant(self) -> None:
        with safe_store.FileLock(self.path):
            self.assertTrue(self.path.with_name("config.json.lock").exists())
            with safe_store.FileLock(self.path):
                pass
            self.assertTrue(self.path.with_name("config.json.lock").exists())
        self.assertFalse(self.path.with_name("config.json.lock").exists())

    def test_stale_lock_is_taken_over(self) -> None:
        lock = self.path.with_name("config.json.lock")
        lock.write_text("dart 999999 0\n")
        os.utime(lock, (time.time() - 120, time.time() - 120))
        start = time.monotonic()
        safe_store.save_json_merged(self.path, {"a": 1})
        self.assertLess(time.monotonic() - start, 2.0)
        self.assertFalse(lock.exists())

    def test_held_lock_times_out_but_still_saves(self) -> None:
        lock = self.path.with_name("config.json.lock")
        lock.write_text("dart 1 0\n")  # fresh, never released
        with mock.patch.object(safe_store, "LOCK_WAIT_SECONDS", 0.2):
            lk = safe_store.FileLock(self.path, wait=0.2)
            with lk:
                pass
        self.assertTrue(lock.exists(), "a lock owned by someone else must not be deleted")


class ConcurrentProcessesTest(unittest.TestCase):
    """Several processes save different keys / add different games at the same time."""

    def test_parallel_settings_saves_keep_every_key(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            ctx = multiprocessing.get_context("spawn")
            with ctx.Pool(4) as pool:
                pool.map(_worker_save_key, [(folder, f"k{i}", 15) for i in range(4)])
            data = json.loads((Path(folder) / "config.json").read_text("utf-8"))
            self.assertEqual({k: data[k] for k in ("k0", "k1", "k2", "k3")}, {f"k{i}": 14 for i in range(4)})
            self.assertEqual([p.name for p in Path(folder).iterdir() if p.suffix in (".tmp", ".lock")], [])

    def test_parallel_done_lists_merge(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            ctx = multiprocessing.get_context("spawn")
            with ctx.Pool(3) as pool:
                pool.map(_worker_add_done, [(folder, 100, 10), (folder, 200, 10), (folder, 300, 10)])
            data = json.loads((Path(folder) / "done.json").read_text("utf-8"))
            self.assertEqual(sorted(data), list(range(100, 110)) + list(range(200, 210)) + list(range(300, 310)))


class SettingsCompatibilityTest(unittest.TestCase):
    """Python <-> Flutter: shared fixtures, unknown keys, interleaved saves."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.path = self.dir / "config.json"
        patcher = mock.patch.object(cfg.credstore, "available", return_value=False)
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def copy_fixture(self, name: str) -> None:
        self.path.write_text((FIXTURES / name).read_text(encoding="utf-8"), encoding="utf-8")
        safe_store.forget(self.path)

    def test_flutter_file_loads_and_flutter_keys_survive_python_save(self) -> None:
        self.copy_fixture("config_flutter_written.json")
        s = cfg.load_settings(self.path)
        self.assertEqual(s.max_parallel, 12)
        self.assertEqual(s.name_filter, "Ünïcødé 日本語")
        s.hours_per_game = 3.0
        cfg.save_settings(s, self.path)
        data = json.loads(self.path.read_text("utf-8"))
        for key in ("ui_theme", "ui_osd_safe", "pipeline_claim", "cover_cache_mode"):
            self.assertIn(key, data)
        self.assertEqual(data["hours_per_game"], 3.0)
        self.assertEqual(data["name_filter"], "Ünïcødé 日本語")

    def test_python_saves_flutter_changes_other_key_python_saves_again(self) -> None:
        self.copy_fixture("config_python_written.json")
        py = cfg.load_settings(self.path)
        py.language = "en"
        cfg.save_settings(py, self.path)
        # The Flutter app (other process) changes a different key in between.
        raw = json.loads(self.path.read_text("utf-8"))
        raw["max_parallel"] = 5
        raw["ui_theme"] = "midnight"
        safe_store.atomic_write_json(self.path, raw)
        # Python changes yet another key with its stale in-memory max_parallel=29.
        py.skip_above_hours = 40
        cfg.save_settings(py, self.path)
        data = json.loads(self.path.read_text("utf-8"))
        self.assertEqual(data["max_parallel"], 5, "Flutter's change must survive")
        self.assertEqual(data["language"], "en")
        self.assertEqual(data["skip_above_hours"], 40)
        self.assertEqual(data["ui_theme"], "midnight")
        self.assertEqual(data["python_only_future_key"], {"kept": [1, 2, 3]})

    def test_same_key_changed_in_both_later_save_wins(self) -> None:
        self.copy_fixture("config_python_written.json")
        py = cfg.load_settings(self.path)
        raw = json.loads(self.path.read_text("utf-8"))
        raw["max_parallel"] = 5
        safe_store.atomic_write_json(self.path, raw)
        py.max_parallel = 20
        cfg.save_settings(py, self.path)
        self.assertEqual(json.loads(self.path.read_text("utf-8"))["max_parallel"], 20)

    def test_legacy_config_loads_with_migrations(self) -> None:
        self.copy_fixture("config_legacy_v1.json")
        s = cfg.load_settings(self.path)
        self.assertEqual(s.excluded, [730, 570, 440])
        self.assertEqual(s.free_store_sort_by, "Released_DESC")
        self.assertEqual(s.free_sort_by, "status")
        self.assertEqual((s.free_window_limit, s.free_window_minutes), (50, 60))
        cfg.save_settings(s, self.path)
        self.assertIn("unlock_achievements", json.loads(self.path.read_text("utf-8")))

    def test_invalid_values_are_normalized_not_crashing(self) -> None:
        self.copy_fixture("invalid_values.json")
        s = cfg.load_settings(self.path)
        self.assertEqual(s.max_parallel, cfg.STEAM_PARALLEL_LIMIT)
        self.assertEqual(s.hours_per_game, 0.0)
        self.assertEqual(s.remote_port, 8765)
        self.assertFalse(s.remote_enabled)
        self.assertEqual(s.free_window_limit, cfg.FREE_WINDOW_LIMIT_MAX)

    def test_cookies_never_written_when_not_saved(self) -> None:
        self.copy_fixture("config_python_written.json")
        raw = json.loads(self.path.read_text("utf-8"))
        raw["free_sessionid"] = "SHOULD_VANISH"
        safe_store.atomic_write_json(self.path, raw)
        s = cfg.load_settings(self.path)
        s.free_save_cookies = False
        s.free_sessionid = "IN_RAM_ONLY"
        cfg.save_settings(s, self.path)
        data = json.loads(self.path.read_text("utf-8"))
        self.assertEqual(data["free_sessionid"], "")

    def test_done_list_merges_with_other_app(self) -> None:
        done_path = self.dir / "done.json"
        done_path.write_text("[1, 2]", encoding="utf-8")
        safe_store.forget(done_path)
        done = cfg.load_done(done_path)
        done_path.write_text("[1, 2, 50]", encoding="utf-8")  # Flutter finished game 50
        done.add(3)
        cfg.save_done(done, done_path)
        self.assertEqual(json.loads(done_path.read_text("utf-8")), [1, 2, 3, 50])
        self.assertEqual(done, {1, 2, 3, 50})
        done.clear()  # "Reset done list" in this app
        cfg.save_done(done, done_path)
        self.assertEqual(json.loads(done_path.read_text("utf-8")), [])

    def test_save_failure_raises_and_leaves_file(self) -> None:
        self.copy_fixture("config_python_written.json")
        s = cfg.load_settings(self.path)
        # Read after loading: on Windows the first load seals plain secrets (v3.6.5).
        before = self.path.read_text("utf-8")
        s.max_parallel = 3
        with mock.patch("steam_idle.safe_store.os.replace", side_effect=OSError("disk gone")):
            with self.assertRaises(OSError):
                cfg.save_settings(s, self.path)
        self.assertEqual(self.path.read_text("utf-8"), before)


class InsideTest(unittest.TestCase):
    """``safe_store.inside``: nothing leads out of the folder, not even a link."""

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.home, self.away = Path(tmp.name).resolve() / "home", Path(tmp.name).resolve() / "away"
        self.home.mkdir()
        self.away.mkdir()

    def link(self, name: str) -> None:
        try:
            (self.home / name).symlink_to(self.away, target_is_directory=True)
        except OSError:
            self.skipTest("this account may not create links")

    def test_names_below_the_folder_are_fine(self) -> None:
        self.assertEqual(Path(safe_store.inside(self.home, "a/b")), self.home / "a" / "b")

    def test_ways_out_are_refused(self) -> None:
        for name in ("..", "../away", str(self.away), "../home-2", "."):
            with self.subTest(name), self.assertRaises(OSError):
                safe_store.inside(self.home, name)

    def test_a_link_out_is_refused(self) -> None:
        self.link("profile")
        with self.assertRaises(OSError):
            safe_store.inside(self.home, "profile")

    def test_a_linked_sign_in_folder_does_not_count_as_saved_login(self) -> None:
        from unittest import mock
        from steam_idle import config as cfg
        from steam_idle.free_engine import FreeEngine
        with mock.patch.object(cfg, "DATA_DIR", self.home), \
                mock.patch.object(cfg, "LOGIN_PROFILE_DIR", self.home / "profile"):
            self.assertFalse(FreeEngine.saved_login())
            (self.home / "profile").mkdir()
            self.assertTrue(FreeEngine.saved_login())
            (self.home / "profile").rmdir()
            self.link("profile")
            self.assertFalse(FreeEngine.saved_login())


if __name__ == "__main__":
    unittest.main()
