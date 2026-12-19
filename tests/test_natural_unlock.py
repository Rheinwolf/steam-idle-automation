"""Natural unlocking (#12): most common achievements first, random pauses."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import worker
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.scheduler import worker_command
from steam_idle.steamworks import natural_order, pause_seconds


class NaturalUnlockTests(unittest.TestCase):
    def test_natural_order(self) -> None:
        names = [b"RARE", b"UNKNOWN", b"COMMON", b"MID", b"UNKNOWN2"]
        rates = {"RARE": 0.4, "COMMON": 87.5, "MID": 20.0}
        self.assertEqual(natural_order(names, rates), [b"COMMON", b"MID", b"RARE", b"UNKNOWN", b"UNKNOWN2"])
        self.assertEqual(natural_order(names, {}), names)
        # ties keep the game's order
        self.assertEqual(natural_order([b"B", b"A"], {"A": 5.0, "B": 5.0}), [b"B", b"A"])

    def test_pause_seconds(self) -> None:
        self.assertEqual(pause_seconds(30, 0), 30)
        self.assertEqual(pause_seconds(30, 20), 30)  # max below min = fixed pause
        self.assertEqual(pause_seconds(30, 90, rng=lambda lo, hi: (lo, hi)), (30, 90))
        for _ in range(50):
            self.assertTrue(30 <= pause_seconds(30, 90) <= 90)

    def test_worker_command_and_args(self) -> None:
        cmd = worker_command(480, 60, False, None, None, achievements_only=True, frozen=True,
                             achievements_delay=30, achievements_delay_max=90, achievements_natural=True)
        self.assertIn("--achievements-natural", cmd)
        self.assertEqual(cmd[cmd.index("--achievements-delay-max") + 1], "90")
        plain = worker_command(480, 60, False, None, None, achievements_only=True, frozen=True,
                               achievements_delay=30, achievements_delay_max=10)
        self.assertNotIn("--achievements-delay-max", plain)
        self.assertNotIn("--achievements-natural", plain)
        args = worker.parse_args(["--appid", "480", "--achievements-only", "--achievements-delay", "30",
                                  "--achievements-delay-max", "90", "--achievements-natural"])
        self.assertTrue(args.achievements_natural)
        self.assertEqual(args.achievements_delay_max, 90.0)
        with mock.patch("sys.stderr"), self.assertRaises(SystemExit):
            worker.parse_args(["--appid", "480", "--achievements-delay-max", "-1"])

    def test_settings_roundtrip_and_defaults(self) -> None:
        self.assertFalse(Settings().achievements_natural)
        self.assertEqual(Settings().achievements_delay_max_seconds, 0.0)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(achievements_natural=True, achievements_delay_seconds=30,
                                   achievements_delay_max_seconds=120), path)
            loaded = load_settings(path)
            self.assertTrue(loaded.achievements_natural)
            self.assertEqual(loaded.achievements_delay_max_seconds, 120.0)


if __name__ == "__main__":
    unittest.main()
