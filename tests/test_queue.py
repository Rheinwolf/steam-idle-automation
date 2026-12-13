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

from steam_idle.config import Settings, load_done, load_settings, parse_excluded, save_done, save_settings  # noqa: E402
from steam_idle.library import Game, LibraryError, parse_owned_games  # noqa: E402
from steam_idle.scheduler import SKIP_DONE, SKIP_EXCLUDED, SKIP_PLAYTIME, Scheduler, select_games  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


class ConfigTests(unittest.TestCase):
    def test_roundtrip_and_clamp(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(api_key="k" * 32, max_parallel=99), path)
            loaded = load_settings(path)
            self.assertEqual(loaded.api_key, "k" * 32)
            self.assertEqual(loaded.max_parallel, 32)

    def test_missing_file_gives_defaults(self):
        s = load_settings(Path("/nonexistent/config.json"))
        self.assertEqual(s.hours_per_game, 12.0)
        self.assertFalse(s.unlock_achievements)
        self.assertIn(730, s.excluded)

    def test_validate(self):
        self.assertEqual(Settings(api_key="a" * 32, steam_id="7" * 17).validate(), [])
        self.assertIn("steam_id", Settings(api_key="a" * 32, steam_id="123").validate())

    def test_parse_excluded(self):
        self.assertEqual(parse_excluded("730, 570\n440;730 abc"), [730, 570, 440])

    def test_done_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "done.json"
            save_done({3, 1}, path)
            self.assertEqual(load_done(path), {1, 3})


class LibraryTests(unittest.TestCase):
    def test_parse(self):
        games = parse_owned_games({"response": {"game_count": 2, "games": [
            {"appid": 20, "name": "zeta", "playtime_forever": 120},
            {"appid": 10, "name": "Alpha", "playtime_forever": 0}]}})
        self.assertEqual([g.appid for g in games], [10, 20])
        self.assertEqual(games[1].playtime_hours, 2)

    def test_private_profile(self):
        with self.assertRaisesRegex(LibraryError, "Public"):
            parse_owned_games({"response": {}})


class SelectionTests(unittest.TestCase):
    def test_select_and_estimate(self):
        games = [Game(1, "a"), Game(2, "b", 600 * 60), Game(730, "cs"), Game(4, "d"), Game(5, "e")]
        s = Settings(max_parallel=2, hours_per_game=12, skip_above_hours=100)
        sel = select_games(games, {4}, s)
        self.assertEqual([g.appid for g in sel.todo], [1, 5])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_DONE]], [4])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_EXCLUDED]], [730])
        self.assertEqual([g.appid for g in sel.skipped[SKIP_PLAYTIME]], [2])
        self.assertEqual(sel.estimated_hours(s), 12)

    def test_playtime_limit_off(self):
        sel = select_games([Game(2, "b", 10**6)], set(), Settings(skip_above_hours=0))
        self.assertEqual(len(sel.todo), 1)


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
        self.assertEqual(load_done(self.tmp / "done.json"), {1, 2, 3, 4, 5})

    def test_stop_does_not_mark_done(self):
        sched, lines, changes, done = self._run([Game(11, "x"), Game(12, "y")], parallel=2,
                                                seconds=120, stop_after=3)
        self.assertEqual(done, set())
        self.assertFalse(any(j.running() for j in sched.jobs))
        self.assertTrue(any("STATUS stopped" in line for line in lines))


if __name__ == "__main__":
    unittest.main()
