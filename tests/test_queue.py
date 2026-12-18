"""Tests for settings, library parsing, game selection and the scheduler."""

import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.config import (ACH_ORDER_LEAST, ACH_ORDER_MODES, ACH_ORDER_MOST, ACH_ORDER_MOST_OPEN,  # noqa: E402
                               ACH_ORDER_NAME_ASC, ACH_ORDER_NAME_DESC, ACH_ORDER_PROGRESS, ACH_ORDER_RANDOM,
                               APP_NAME, ROOT as CFG_ROOT, STORAGE_APPDATA, STORAGE_CUSTOM,
                               STORAGE_DOCUMENTS, STORAGE_LOCAL, Settings, appdata_dir, load_done,
                               load_settings, load_storage_choice, location_pointer_file, migrate_data_files,
                               normalize_achievements_order, parse_excluded, resolve_data_dir,
                               save_done, save_settings, save_storage_choice)
from steam_idle.library import Game, LibraryError, parse_owned_games  # noqa: E402
from steam_idle.scheduler import (SKIP_DONE, SKIP_EXCLUDED, SKIP_PLAYTIME, Scheduler,  # noqa: E402
                                  MODE_ACHIEVEMENTS, MODE_IDLE, SKIP_NO_STATS, SteamSlotPool,
                                  estimate_remaining, is_endless_mode, reaches_target,
                                  run_seconds, select_achievement_games, select_games, worker_command)
from steam_idle.worker import parse_args as parse_worker_args  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


class ConfigTests(unittest.TestCase):
    def test_roundtrip_and_clamp(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(api_key="k" * 32, max_parallel=99, achievements_max_parallel=50), path)
            loaded = load_settings(path)
            self.assertEqual(loaded.api_key, "k" * 32)
            self.assertEqual(loaded.max_parallel, 32)
            self.assertEqual(loaded.achievements_max_parallel, 32)

    def test_missing_file_gives_defaults(self):
        s = load_settings(Path("/nonexistent/config.json"))
        self.assertEqual(s.hours_per_game, 12.0)
        self.assertEqual(s.achievements_max_parallel, 1)
        self.assertFalse(s.unlock_achievements)
        self.assertIn(730, s.excluded)

    def test_validate(self):
        self.assertEqual(Settings().validate(), [])  # keyless local mode is valid
        self.assertFalse(Settings().has_web_api)
        self.assertEqual(Settings(api_key="a" * 32, steam_id="7" * 17).validate(), [])
        self.assertTrue(Settings(api_key="a" * 32, steam_id="7" * 17).has_web_api)
        self.assertIn("api_key", Settings(api_key="short").validate())
        self.assertIn("steam_id", Settings(api_key="a" * 32, steam_id="123").validate())

    def test_parse_excluded(self):
        self.assertEqual(parse_excluded("730, 570\n440;730 abc"), [730, 570, 440])

    def test_done_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "done.json"
            save_done({3, 1}, path)
            self.assertEqual(load_done(path), {1, 3})

    def test_resolve_data_dir_modes(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe_dir = Path(tmp) / "app"
            exe_dir.mkdir()
            appdata = Path(tmp) / "Roaming"
            home = Path(tmp) / "Home"
            custom = Path(tmp) / "CustomData"
            ptr = Path(tmp) / "location.json"

            # Default mode is shared Documents\Steam Idle Automation
            self.assertEqual(load_storage_choice(pointer_file=ptr, executable_dir=exe_dir), (STORAGE_DOCUMENTS, ""))
            self.assertEqual(resolve_data_dir(frozen=False, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr),
                             home / "Documents" / APP_NAME)
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr),
                             home / "Documents" / APP_NAME)

            # Selecting local mode stores next to the executable / start.bat
            save_storage_choice(STORAGE_LOCAL, "", pointer_file=ptr)
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr), exe_dir)
            # installed.flag prevents writing into Program Files even if local was selected
            (exe_dir / "installed.flag").write_text("", encoding="utf-8")
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr),
                             home / "Documents" / APP_NAME)

            # AppData and Custom modes
            save_storage_choice(STORAGE_APPDATA, "", pointer_file=ptr)
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, appdata=str(appdata),
                                              home=home, platform="win32", pointer_file=ptr), appdata / APP_NAME)
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, appdata="",
                                              home=home, platform="linux", pointer_file=ptr),
                             home / ".config" / "steam-idle-automation")
            save_storage_choice(STORAGE_CUSTOM, str(custom), pointer_file=ptr)
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr), custom)

            # portable.flag next to executable always forces local portable mode
            (exe_dir / "portable.flag").write_text("", encoding="utf-8")
            self.assertEqual(load_storage_choice(pointer_file=ptr, executable_dir=exe_dir), (STORAGE_LOCAL, ""))
            self.assertEqual(resolve_data_dir(frozen=True, executable_dir=exe_dir, home=home,
                                              platform="win32", pointer_file=ptr), exe_dir)

    def test_migrate_data_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_dir = Path(tmp) / "old"
            new_dir = Path(tmp) / "docs" / APP_NAME
            old_dir.mkdir()
            save_settings(Settings(api_key="a" * 32, achievements_max=5, achievements_delay_seconds=12.5),
                          old_dir / "config.json")
            save_done({10, 20}, old_dir / "done.json")
            copied = migrate_data_files(new_dir, [old_dir])
            self.assertEqual(sorted(copied), ["config.json", "done.json"])
            loaded = load_settings(new_dir / "config.json")
            self.assertEqual((loaded.achievements_max, loaded.achievements_delay_seconds), (5, 12.5))
            self.assertEqual(load_done(new_dir / "done.json"), {10, 20})
            # Original files stay intact as backup
            self.assertTrue((old_dir / "config.json").is_file())

    def test_scheduler_parallel_limit_by_mode(self):
        s = Settings(max_parallel=30, achievements_max_parallel=1)
        idle_sched = Scheduler([], s, set(), log=lambda m: None, on_change=lambda *a: None)
        ach_sched = Scheduler([], s, set(), log=lambda m: None, on_change=lambda *a: None, mode=MODE_ACHIEVEMENTS)
        self.assertEqual(idle_sched.parallel_limit, 30)
        self.assertEqual(ach_sched.parallel_limit, 1)

    def test_worker_command_frozen_vs_source_and_pacing(self):
        src_cmd = worker_command(480, 120, False, None, None, frozen=False,
                                 achievements_max=5, achievements_delay=10)
        self.assertEqual(src_cmd[:3], [sys.executable, "-m", "steam_idle.worker"])
        self.assertNotIn("--achievements-max", src_cmd)
        exe_cmd = worker_command(480, 120, True, "foo.dll", "stop", frozen=True,
                                 achievements_max=5, achievements_delay=10.5)
        self.assertEqual(exe_cmd[:2], [sys.executable, "--worker"])
        self.assertIn("--achievements", exe_cmd)
        self.assertIn("--achievements-max", exe_cmd)
        self.assertIn("5", exe_cmd)
        self.assertIn("--achievements-delay", exe_cmd)
        self.assertIn("10.5", exe_cmd)
        self.assertIn("foo.dll", exe_cmd)


class LibraryTests(unittest.TestCase):
    def test_parse(self):
        games = parse_owned_games({"response": {"game_count": 2, "games": [
            {"appid": 20, "name": "zeta", "playtime_forever": 120},
            {"appid": 10, "name": "Alpha", "playtime_forever": 0}]}})
        self.assertEqual([g.appid for g in games], [10, 20])
        self.assertEqual(games[1].playtime_hours, 2)

    def test_has_stats(self):
        games = parse_owned_games({"response": {"games": [
            {"appid": 1, "name": "a", "has_community_visible_stats": True}, {"appid": 2, "name": "b"}]}})
        self.assertEqual([g.has_stats for g in games], [True, False])

    def test_private_profile(self):
        with self.assertRaisesRegex(LibraryError, "Public"):
            parse_owned_games({"response": {}})


class SelectionTests(unittest.TestCase):
    def test_select_and_estimate(self):
        games = [Game(1, "a"), Game(2, "b", 600 * 60), Game(730, "cs"), Game(4, "d"), Game(5, "e")]
        s = Settings(max_parallel=2, hours_per_game=12, skip_above_hours=100)
        sel = select_games(games, {4}, s)
        # with a target, Steam's hours decide: 4 is in done.json but has 0 h, so it still runs
        self.assertEqual([g.appid for g in sel.todo], [1, 4, 5])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_DONE]], [])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_EXCLUDED]], [730])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_PLAYTIME]], [2])
        # target 100 h: all three need 100.1 h, capped at 12 h per run, 2 at a time
        self.assertEqual(sel.estimated_hours(s), 24)

    def test_playtime_limit_off(self):
        sel = select_games([Game(2, "b", 10**6)], set(), Settings(skip_above_hours=0))
        self.assertEqual(len(sel.todo), 1)


class AchievementSelectionTests(unittest.TestCase):
    def test_select(self):
        games = [Game(1, "b"), Game(2, "a", 10**6), Game(3, "none", 0, False), Game(730, "cs"), Game(5, "done")]
        sel = select_achievement_games(games, {5}, Settings(skip_above_hours=13))
        # playtime and target do not matter in this mode
        self.assertEqual([g.appid for g in sel.todo], [2, 1])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_NO_STATS]], [3])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_EXCLUDED]], [730])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_DONE]], [5])

    def test_select_skips_100_percent_and_zero_total(self):
        games = [
            Game(1, "far", achievements_unlocked=1, achievements_total=10),
            Game(2, "close", achievements_unlocked=9, achievements_total=10),
            Game(3, "complete", achievements_unlocked=5, achievements_total=5),
            Game(4, "empty", achievements_unlocked=0, achievements_total=0),
        ]
        sel = select_achievement_games(games, set(), Settings(excluded=[]))
        self.assertEqual([g.appid for g in sel.todo], [2, 1])  # closest to 100% first
        self.assertEqual([g.appid for g in sel.skipped[SKIP_DONE]], [3])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_NO_STATS]], [4])

    def test_achievements_order_all_modes(self):
        games = [
            Game(10, "Zelda-like", achievements_unlocked=1, achievements_total=50),     # 2%, 50 total, 49 open
            Game(20, "Alpha", achievements_unlocked=8, achievements_total=10),          # 80%, 10 total, 2 open
            Game(30, "Middle", achievements_unlocked=100, achievements_total=500),      # 20%, 500 total, 400 open
            Game(40, "Tiny", achievements_unlocked=0, achievements_total=3),            # 0%, 3 total, 3 open
            Game(50, "Unknown Count", achievements_unlocked=0, achievements_total=None),
        ]

        def order_ids(mode: str, seed=None):
            s = Settings(excluded=[], achievements_order=mode)
            return [g.appid for g in select_achievement_games(games, set(), s, random_seed=seed).todo]

        # Progress (default): highest % first, then 0%/unknown A-Z
        self.assertEqual(order_ids(ACH_ORDER_PROGRESS), [20, 30, 10, 40, 50])
        # Most achievements total first (high -> low), unknown at end
        self.assertEqual(order_ids(ACH_ORDER_MOST), [30, 10, 20, 40, 50])
        # Fewest achievements total first (low -> high), unknown at end
        self.assertEqual(order_ids(ACH_ORDER_LEAST), [40, 20, 10, 30, 50])
        # Most open achievements first (400, 49, 3, 2, unknown)
        self.assertEqual(order_ids(ACH_ORDER_MOST_OPEN), [30, 10, 40, 20, 50])
        # Name A -> Z
        self.assertEqual(order_ids(ACH_ORDER_NAME_ASC), [20, 30, 40, 50, 10])
        # Name Z -> A
        self.assertEqual(order_ids(ACH_ORDER_NAME_DESC), [10, 50, 40, 30, 20])
        # Random: deterministic for the same seed, changes across seeds, preserves all games
        r1 = order_ids(ACH_ORDER_RANDOM, seed=12345)
        r1_again = order_ids(ACH_ORDER_RANDOM, seed=12345)
        self.assertEqual(r1, r1_again)
        self.assertEqual(set(r1), {10, 20, 30, 40, 50})
        other_orders = {tuple(order_ids(ACH_ORDER_RANDOM, seed=s)) for s in (1, 2, 3, 4, 5, 999)}
        self.assertGreater(len(other_orders), 1)

    def test_achievements_order_settings_roundtrip_and_normalize(self):
        self.assertEqual(normalize_achievements_order("MOST_ACHIEVEMENTS"), ACH_ORDER_MOST)
        self.assertEqual(normalize_achievements_order("bogus"), ACH_ORDER_PROGRESS)
        self.assertEqual(normalize_achievements_order(None), ACH_ORDER_PROGRESS)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            s = Settings(achievements_order=ACH_ORDER_MOST)
            self.assertEqual(s.validate(), [])
            save_settings(s, path)
            loaded = load_settings(path)
            self.assertEqual(loaded.achievements_order, ACH_ORDER_MOST)

            # Invalid value in config.json falls back cleanly to progress
            path.write_text('{"achievements_order": "invalid_mode"}', encoding="utf-8")
            self.assertEqual(load_settings(path).achievements_order, ACH_ORDER_PROGRESS)

        bad = Settings(achievements_order="invalid_mode")
        self.assertIn("achievements_order", bad.validate())

    def test_scheduler_reorder_pending_and_sorted_enqueue(self):
        g1 = Game(1, "Alpha", achievements_unlocked=0, achievements_total=10)
        g2 = Game(2, "Zeta", achievements_unlocked=0, achievements_total=200)
        g3 = Game(3, "Beta", achievements_unlocked=0, achievements_total=50)
        s = Settings(excluded=[], achievements_order=ACH_ORDER_NAME_ASC)
        sched = Scheduler([g1, g3, g2], s, set(), log=lambda _m: None, on_change=lambda *_: None,
                          mode=MODE_ACHIEVEMENTS)

        # Live reorder to most_achievements -> 200, 50, 10
        sched.reorder_pending(ACH_ORDER_MOST)
        self.assertEqual([g.appid for g in sched.snapshot().pending], [2, 3, 1])

        # Live reorder with updated achievement metadata (e.g. background load finished)
        g1_updated = Game(1, "Alpha", achievements_unlocked=0, achievements_total=1000)
        sched.reorder_pending(ACH_ORDER_MOST, games_by_id={1: g1_updated})
        self.assertEqual([g.appid for g in sched.snapshot().pending], [1, 2, 3])

        # Live reorder to random with seed -> deterministic & reshuffles with new seed
        sched.reorder_pending(ACH_ORDER_RANDOM, random_seed=42)
        rand_first = [g.appid for g in sched.snapshot().pending]
        self.assertEqual(set(rand_first), {1, 2, 3})

        # Enqueue a newly claimed 500-achievement game under most_achievements -> slots between 1000 and 200
        sched.reorder_pending(ACH_ORDER_MOST)
        g4 = Game(4, "Fresh Free Game", achievements_unlocked=0, achievements_total=500)
        added = sched.enqueue_games([g4], sort_order=ACH_ORDER_MOST)
        self.assertEqual([g.appid for g in added], [4])
        self.assertEqual([g.appid for g in sched.snapshot().pending], [1, 4, 2, 3])

        # Explicit user re-queue (force_requeue=True) re-inserts a previously seen game in sorted order
        g5 = Game(5, "Requeued Giant", achievements_unlocked=0, achievements_total=750)
        sched._seen_appids.add(5)
        self.assertEqual(sched.enqueue_games([g5], sort_order=ACH_ORDER_MOST), [])
        readded = sched.enqueue_games([g5], sort_order=ACH_ORDER_MOST, force_requeue=True)
        self.assertEqual([g.appid for g in readded], [5])
        self.assertEqual([g.appid for g in sched.snapshot().pending], [1, 5, 4, 2, 3])

        # Single-item priority start (front=True) promotes an existing queued game to index 0
        promoted = sched.enqueue_games([g3], force_requeue=True, front=True)
        self.assertEqual([g.appid for g in promoted], [3])
        self.assertEqual([g.appid for g in sched.snapshot().pending], [3, 1, 5, 4, 2])

        # front=True also prepends a brand-new single game ahead of everything else
        g6 = Game(6, "Urgent Single", achievements_unlocked=0, achievements_total=5)
        urgent = sched.enqueue_games([g6], sort_order=ACH_ORDER_MOST, force_requeue=True, front=True)
        self.assertEqual([g.appid for g in urgent], [6])
        self.assertEqual([g.appid for g in sched.snapshot().pending], [6, 3, 1, 5, 4, 2])

    def test_macos_and_linux_config_paths_and_icon_generator(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            self.assertEqual(
                appdata_dir(home=home, platform="darwin"),
                home / "Library" / "Application Support" / APP_NAME,
            )
            self.assertEqual(
                location_pointer_file(home=home, platform="darwin"),
                home / "Library" / "Application Support" / APP_NAME / "location.json",
            )
            self.assertEqual(
                appdata_dir(home=home, platform="linux"),
                home / ".config" / "steam-idle-automation",
            )

            # Verify stdlib icon generator produces valid ICO, PNG, and Apple ICNS files
            sys.path.insert(0, str(ROOT / "packaging"))
            import make_icon  # noqa: E402
            ico = make_icon.build_ico(home / "icon.ico")
            png = make_icon.build_png(home / "icon.png", size=64)
            icns = make_icon.build_icns(home / "icon.icns")
            self.assertEqual(ico.read_bytes()[:4], b"\x00\x00\x01\x00")
            self.assertEqual(png.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")
            icns_bytes = icns.read_bytes()
            self.assertEqual(icns_bytes[:4], b"icns")
            for tag in (b"icp4", b"icp5", b"icp6", b"ic07", b"ic08", b"ic09"):
                self.assertIn(tag, icns_bytes)


class EstimateTests(unittest.TestCase):
    def test_nothing_left(self):
        self.assertEqual(estimate_remaining([], [], 2), 0)

    def test_running_only(self):
        self.assertEqual(estimate_remaining([30, 80], [], 2), 80)

    def test_pending_fill_the_first_free_slot(self):
        # slot A free after 30 s, slot B after 80 s; 3 games of 100 s wait
        # A: 30 -> 130 -> 230, B: 80 -> 180  => everything done after 230 s
        self.assertEqual(estimate_remaining([30, 80], [100, 100, 100], 2), 230)

    def test_idle_slots_start_immediately(self):
        self.assertEqual(estimate_remaining([], [100] * 4, 2), 200)

    def test_different_lengths(self):
        self.assertEqual(estimate_remaining([], [10, 20, 30], 2), 40)


class TargetTests(unittest.TestCase):
    def test_runs_only_until_just_past_the_target(self):
        s = Settings(skip_above_hours=13, hours_per_game=12)
        self.assertAlmostEqual(run_seconds(Game(1, "a", int(12.5 * 60)), s), 0.6 * 3600)
        self.assertTrue(reaches_target(Game(1, "a", int(12.5 * 60)), s))

    def test_capped_by_hours_per_game(self):
        s = Settings(skip_above_hours=100, hours_per_game=12)
        self.assertEqual(run_seconds(Game(1, "a", 0), s), 12 * 3600)
        self.assertFalse(reaches_target(Game(1, "a", 0), s))

    def test_without_target(self):
        s = Settings(skip_above_hours=0, hours_per_game=5)
        self.assertEqual(run_seconds(Game(1, "a", 999 * 60), s), 5 * 3600)
        self.assertTrue(reaches_target(Game(1, "a", 0), s))

    def test_closest_to_target_first(self):
        s = Settings(skip_above_hours=13, hours_per_game=24, excluded=[])
        games = [Game(1, "far", 60), Game(2, "close", 12 * 60 + 50), Game(3, "middle", 6 * 60), Game(4, "over", 14 * 60)]
        sel = select_games(games, set(), s)
        self.assertEqual([g.name for g in sel.todo], ["close", "middle", "far"])
        self.assertEqual([g.name for g in sel.skipped[SKIP_PLAYTIME]], ["over"])

    def test_hours_per_game_zero_and_endless_mode(self):
        # hours_per_game = 0 with target -> only target playtime applies (no per-pass cap)
        s_target = Settings(hours_per_game=0, skip_above_hours=100)
        self.assertEqual(s_target.validate(), [])
        self.assertFalse(is_endless_mode(s_target))
        self.assertAlmostEqual(run_seconds(Game(1, "a", 0), s_target), 100.1 * 3600)
        self.assertTrue(reaches_target(Game(1, "a", 0), s_target))

        # Both 0 -> endless mode (0.0 sentinel)
        s_endless = Settings(hours_per_game=0, skip_above_hours=0)
        self.assertEqual(s_endless.validate(), [])
        self.assertTrue(is_endless_mode(s_endless))
        self.assertEqual(run_seconds(Game(1, "a", 500), s_endless), 0.0)
        self.assertFalse(reaches_target(Game(1, "a", 0), s_endless))

        # Negative hours_per_game is still invalid
        self.assertIn("hours_per_game", Settings(hours_per_game=-1).validate())

        # Worker CLI accepts --minutes 0 for endless mode
        args = parse_worker_args(["--appid", "480", "--minutes", "0"])
        self.assertEqual(args.seconds, 0.0)

    def test_shared_steam_slot_pool(self):
        pool = SteamSlotPool(max_slots=32)
        for appid in range(1, 32):  # 31 playtime slots
            self.assertTrue(pool.try_acquire(appid, MODE_IDLE))
        # Duplicate AppID across achievements runner is blocked
        self.assertFalse(pool.try_acquire(1, MODE_ACHIEVEMENTS))
        # 1 achievement slot fills the shared 32-slot pool (31 + 1 = 32)
        self.assertTrue(pool.try_acquire(999, MODE_ACHIEVEMENTS))
        total, by_owner = pool.counts()
        self.assertEqual(total, 32)
        self.assertEqual(by_owner, {MODE_IDLE: 31, MODE_ACHIEVEMENTS: 1})
        # 33rd slot is rejected until a slot is freed
        self.assertFalse(pool.try_acquire(1000, MODE_IDLE))
        pool.release(999)
        self.assertTrue(pool.try_acquire(1000, MODE_IDLE))

    def test_auto_refresh_and_watch_settings(self):
        s = Settings()
        self.assertEqual(s.auto_refresh_minutes, 3)
        self.assertTrue(s.watch_for_new_games)
        self.assertEqual(s.validate(), [])
        self.assertEqual(Settings(auto_refresh_minutes=0).validate(), [])
        self.assertEqual(Settings(auto_refresh_minutes=1440).validate(), [])
        self.assertIn("auto_refresh_minutes", Settings(auto_refresh_minutes=-1).validate())
        self.assertIn("auto_refresh_minutes", Settings(auto_refresh_minutes=9999).validate())
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(auto_refresh_minutes=9999, watch_for_new_games=False), path)
            loaded = load_settings(path)
            self.assertEqual(loaded.auto_refresh_minutes, 1440)
            self.assertFalse(loaded.watch_for_new_games)

    def test_scheduler_watch_mode_standby_enqueue_and_stop(self):
        # watch_mode=False exits immediately when empty
        s_off = Scheduler([], Settings(), set(), log=lambda m: None, on_change=lambda *a: None, watch_mode=False)
        s_off.start()
        s_off._thread.join(timeout=2.0)
        self.assertFalse(s_off.is_alive())

        # watch_mode=True enters Standby and waits until stop() is called
        s_on = Scheduler([], Settings(skip_above_hours=0, hours_per_game=1), {50}, log=lambda m: None, on_change=lambda *a: None, watch_mode=True)
        s_on.completed[7] = 120.0
        s_on.completed_unlocked[7] = 3
        comp_s, comp_u = s_on.flush_completed_deltas()
        self.assertEqual(comp_s, {7: 120.0})
        self.assertEqual(comp_u, {7: 3})
        self.assertEqual(s_on.flush_completed_deltas(), ({}, {}))

        # Test enqueue_games filtering (skips done, duplicates, and previously seen AppIDs) before start
        added1 = s_on.enqueue_games([Game(50, "done"), Game(101, "new A"), Game(101, "dup A")])
        self.assertEqual([g.appid for g in added1], [101])
        self.assertEqual(s_on.total, 1)
        # Re-enqueueing same AppID is ignored even if pending is emptied (prevents rotation/crash loops)
        s_on.pending.clear()
        added2 = s_on.enqueue_games([Game(101, "seen A"), Game(102, "new B")])
        self.assertEqual([g.appid for g in added2], [102])
        s_on.pending.clear()

        s_on.start()
        deadline = time.monotonic() + 2.0
        while not s_on.is_waiting_for_games and time.monotonic() < deadline:
            time.sleep(0.05)
        self.assertTrue(s_on.is_alive())
        self.assertTrue(s_on.is_waiting_for_games)
        self.assertTrue(s_on.snapshot().waiting_for_games)

        t0 = time.monotonic()
        s_on.stop()
        self.assertFalse(s_on.is_alive())
        self.assertFalse(s_on.is_waiting_for_games)
        self.assertLess(time.monotonic() - t0, 2.0)

    def test_worker_say_handles_unicode_on_cp1252_stdout(self):
        import io
        from unittest import mock
        from steam_idle.worker import say

        raw = io.BytesIO()
        cp1252_stream = io.TextIOWrapper(raw, encoding="cp1252", errors="strict")
        with mock.patch("sys.stdout", cp1252_stream):
            say(480, "Achievement 1/10: 日本語テスト 中文 🎮")
        cp1252_stream.flush()
        output = raw.getvalue().decode("utf-8", errors="replace")
        self.assertIn("[480]", output)
        self.assertIn("日本語テスト", output)


class FormatTests(unittest.TestCase):
    def test_formatting(self):
        from steam_idle.app import format_clock, format_long, progress_bar
        from steam_idle.i18n import Translator
        self.assertEqual(format_clock(3 * 3600 + 5 * 60 + 7), "3:05:07")
        self.assertEqual(format_long(Translator("en"), 26 * 3600 + 60), "1 d 2 h")
        self.assertEqual(format_long(Translator("de"), 4 * 3600 + 12 * 60), "4 Std. 12 Min.")
        self.assertTrue(progress_bar(0.5, 10).startswith("█████░░░░░"))


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class SchedulerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.dll = cls.tmp / "fake_legacy.so"
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", str(cls.dll),
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _run(self, games, parallel, seconds, stop_after=None):
        lines, changes, done = [], [], set()
        lock = threading.Lock()

        def log(m):
            with lock:
                lines.append(m)

        s = Settings(max_parallel=parallel)
        sched = Scheduler(games, s, done, log=log, on_change=lambda *a: changes.append(a),
                          dll=str(self.dll), seconds=seconds, done_file=self.tmp / "done.json")
        sched.start()
        if stop_after is not None:
            time.sleep(stop_after)
            sched.stop(wait=10)
        deadline = time.monotonic() + 60
        while sched.is_alive() and time.monotonic() < deadline:
            time.sleep(0.2)
        return sched, lines, changes, done

    def test_runs_all_games_respecting_parallel_limit(self):
        games = [Game(i, f"g{i}") for i in range(1, 6)]
        sched, lines, changes, done = self._run(games, parallel=2, seconds=2)
        self.assertEqual(done, {1, 2, 3, 4, 5})
        self.assertTrue(all(running <= 2 for running, _, _ in changes))
        self.assertEqual(changes[-1], (0, 5, 5))
        self.assertTrue(any("STATUS finished" in line for line in lines))
        snap = sched.snapshot()
        self.assertEqual((snap.finished, snap.total, snap.running, snap.pending), (5, 5, [], []))
        self.assertEqual(sorted(name for name, _, _ in snap.history), [f"g{i}" for i in range(1, 6)])
        self.assertTrue(all(status == "finished" for _, status, _ in snap.history))
        self.assertEqual(snap.fraction, 1.0)
        self.assertEqual(load_done(self.tmp / "done.json"), {1, 2, 3, 4, 5})

    def test_snapshot_while_running(self):
        games = [Game(21, "a"), Game(22, "b"), Game(23, "c")]
        s = Settings(max_parallel=2)
        sched = Scheduler(games, s, set(), log=lambda m: None, on_change=lambda *a: None,
                          dll=str(self.dll), seconds=120, remember=False)
        sched.start()
        try:
            deadline = time.monotonic() + 20
            while time.monotonic() < deadline:
                snap = sched.snapshot()
                if len(snap.running) == 2 and all(j.state == "running" for j in snap.running):
                    break
                time.sleep(0.2)
            self.assertEqual([j.appid for j in snap.running], [21, 22])
            self.assertEqual([g.appid for g in snap.pending], [23])
            for job in snap.running:
                self.assertAlmostEqual(job.elapsed + job.remaining, 120, delta=0.01)
                self.assertLess(job.elapsed, 20)
            # third game starts when a slot frees up, so the queue is done after ~240 s
            self.assertGreater(snap.remaining_seconds, 200)
            self.assertLessEqual(snap.remaining_seconds, 240)
        finally:
            sched.stop(wait=10)

    def test_achievements_mode(self):
        done, changes = set(), []
        s = Settings(max_parallel=30, achievements_max_parallel=1)
        sched = Scheduler([Game(31, "a"), Game(32, "b")], s, done,
                          log=lambda m: None, on_change=lambda *a: changes.append(a), dll=str(self.dll),
                          done_file=self.tmp / "ach.json", mode=MODE_ACHIEVEMENTS)
        sched.start()
        deadline = time.monotonic() + 60
        while sched.is_alive() and time.monotonic() < deadline:
            time.sleep(0.2)
        self.assertEqual(done, {31, 32})
        self.assertEqual(load_done(self.tmp / "ach.json"), {31, 32})
        # Respects achievements_max_parallel=1 even though playtime max_parallel=30
        self.assertTrue(all(running <= 1 for running, _, _ in changes))
        snap = sched.snapshot()
        self.assertEqual(snap.finished, 2)
        self.assertTrue(all(status == "finished" and detail.endswith("/3") for _, status, detail in snap.history))
        self.assertGreaterEqual(sched.unlocked, 2)

    def test_achievements_mode_partial_batch_not_marked_done(self):
        done = set()
        s = Settings(max_parallel=2, achievements_max=1, achievements_delay_seconds=0.1)
        sched = Scheduler([Game(31, "a")], s, done, log=lambda m: None, on_change=lambda *a: None,
                          dll=str(self.dll), done_file=self.tmp / "ach_partial.json", mode=MODE_ACHIEVEMENTS)
        sched.start()
        deadline = time.monotonic() + 60
        while sched.is_alive() and time.monotonic() < deadline:
            time.sleep(0.2)
        # fake_steam has 2 locked achievements, max=1 leaves 1 remaining -> must NOT be marked done
        self.assertEqual(done, set())
        self.assertEqual(sched.unlocked, 1)

    def test_stop_does_not_mark_done(self):
        sched, lines, changes, done = self._run([Game(11, "x"), Game(12, "y")], parallel=2,
                                                seconds=120, stop_after=3)
        self.assertEqual(done, set())
        self.assertFalse(any(j.running() for j in sched.jobs))
        self.assertTrue(any("STATUS stopped" in line for line in lines))


if __name__ == "__main__":
    unittest.main()
