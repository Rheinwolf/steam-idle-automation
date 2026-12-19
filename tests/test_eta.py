"""Unit tests for the adaptive ETA engine across Playtime, Achievements, and Free Packages."""

from __future__ import annotations

import sys
import tempfile
import time
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.config import Settings
from steam_idle.eta import (
    CONF_EXACT,
    CONF_LEARNING,
    CONF_PRECISE,
    CONF_ROUGH,
    EtaStats,
    estimate_achievements_eta,
    estimate_free_eta,
    estimate_playtime_eta,
    estimate_scan_eta,
    format_eta_duration,
    format_eta_finish,
    load_eta_stats,
    save_eta_stats,
)
from steam_idle.i18n import Translator
from steam_idle.library import Game


class EtaTests(unittest.TestCase):
    def test_playtime_eta_upfront_endless_and_calibration(self) -> None:
        games = [Game(1, "A", 0), Game(2, "B", 0), Game(3, "C", 0), Game(4, "D", 0)]
        s = Settings(max_parallel=2, hours_per_game=10, skip_above_hours=0, excluded=[])
        now = 1_765_660_000.0
        est = estimate_playtime_eta(games, set(), s, now_ts=now)
        self.assertFalse(est.endless)
        self.assertFalse(est.done)
        self.assertEqual(est.confidence, CONF_EXACT)
        # 4 games * 10 h / 2 parallel = 20 h
        self.assertAlmostEqual(est.remaining_seconds, 20 * 3600, delta=5.0)
        self.assertAlmostEqual(est.finish_ts or 0.0, now + 20 * 3600, delta=5.0)

        # Endless mode
        s_end = Settings(hours_per_game=0, skip_above_hours=0)
        est_end = estimate_playtime_eta(games, set(), s_end, now_ts=now)
        self.assertTrue(est_end.endless)

        # Calibration reflects measured overhead smoothly
        stats = EtaStats()
        stats.record_playtime_sample(3600.0, 3960.0)  # +10 % actual time
        self.assertGreater(stats.playtime_overhead_ratio(), 1.05)

    def test_achievements_eta_adapts_from_rough_to_precise(self) -> None:
        games = [
            Game(1, "G1", achievements_unlocked=0, achievements_total=20),
            Game(2, "G2", achievements_unlocked=10, achievements_total=20),
            Game(3, "G3", achievements_unlocked=0, achievements_total=30),
        ]
        s = Settings(achievements_max_parallel=1, achievements_max=0, achievements_delay_seconds=2.0, excluded=[])
        stats = EtaStats()
        now = 1_765_660_000.0

        est0 = estimate_achievements_eta(games, set(), s, stats=stats, now_ts=now)
        self.assertEqual(est0.confidence, CONF_ROUGH)
        # 60 open achievements * ~2.04 s + 3 * 9 s overhead ≈ 149 s
        self.assertGreater(est0.remaining_seconds, 130.0)
        self.assertLess(est0.remaining_seconds, 175.0)
        self.assertIsNotNone(est0.rate_per_hour)

        # Observe 10 real games taking 20 s overhead each -> shifts ETA & upgrades to precise!
        for _ in range(10):
            stats.record_achievement_game(actual_sec=40.0, unlocked_count=10, delay_seconds=2.0)
        est1 = estimate_achievements_eta(games, set(), s, stats=stats, now_ts=now)
        self.assertEqual(est1.confidence, CONF_PRECISE)
        self.assertGreater(est1.remaining_seconds, est0.remaining_seconds + 15.0)

    def test_free_packages_eta_uses_activation_window(self) -> None:
        s = Settings(pipeline_achievements=False, pipeline_playtime=False)  # new install: 30 per 90 min
        est = estimate_free_eta(300, s, EtaStats(), now_ts=1_765_660_000.0)
        assert est.rate_per_hour is not None
        self.assertAlmostEqual(est.rate_per_hour, 20.0 * 0.92, places=3)

    def test_free_packages_eta_burst_guard_and_two_day_rhythm_convergence(self) -> None:
        # Legacy install (pre-v3.0.3 config): 50 activations per 60 minutes.
        s = Settings(free_cooldown_minutes=61, pipeline_achievements=False, pipeline_playtime=False,
                     free_window_limit=50, free_window_minutes=60)
        now = 1_765_660_000.0
        stats = EtaStats()

        # 1. At t=0 (before running): rough ballpark estimate (~45/h)
        est0 = estimate_free_eta(4500, s, stats, now_ts=now)
        self.assertEqual(est0.confidence, CONF_ROUGH)
        self.assertIsNotNone(est0.rate_per_hour)
        assert est0.rate_per_hour is not None
        self.assertGreater(est0.rate_per_hour, 35.0)
        self.assertLess(est0.rate_per_hour, 50.0)

        # 2. First 90-second burst of 45 claims MUST NOT spike to 1,800/h!
        est_burst = estimate_free_eta(
            4500, s, stats,
            session_active_sec=90.0, session_claimed=45, session_processed=45, now_ts=now,
        )
        assert est_burst.rate_per_hour is not None
        self.assertLessEqual(est_burst.rate_per_hour, 50.0)

        # 3. Simulate 2 full days (48 hours) running steadily at 30 items/hour (1,440 processed)
        for h in range(48):
            stats.record_free_progress(active_sec=3600.0, claimed=28, processed=30, now_ts=now - (47 - h) * 3600)
        est_2d = estimate_free_eta(3000, s, stats, now_ts=now)
        self.assertEqual(est_2d.confidence, CONF_PRECISE)
        assert est_2d.rate_per_hour is not None
        # 97 % observed weight -> converges tightly around 30 items/hour (~100 h remaining)!
        self.assertAlmostEqual(est_2d.rate_per_hour, 30.4, delta=1.0)
        self.assertAlmostEqual(est_2d.remaining_seconds / 3600.0, 98.5, delta=4.0)

        # 4. Done when 0 open remain
        self.assertTrue(estimate_free_eta(0, s, stats, now_ts=now).done)

    def test_eta_stats_persistence_and_pruning(self) -> None:
        now = time.time()
        stats = EtaStats()
        stats.record_playtime_sample(1000.0, 1050.0)
        stats.record_achievement_game(25.0, 10, 1.0)
        stats.record_free_progress(active_sec=3600.0, claimed=40, processed=45, now_ts=now - 10 * 24 * 3600)  # old
        stats.record_free_progress(active_sec=7200.0, claimed=80, processed=90, now_ts=now - 3600)             # recent

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "eta_stats.json"
            save_eta_stats(stats, p)
            loaded = load_eta_stats(p)
            self.assertEqual(loaded.ach_games_done, 1)
            self.assertAlmostEqual(loaded.playtime_actual_sec, 1050.0)
            active, claimed, proc = loaded.free_totals(now)
            self.assertAlmostEqual(active, 7200.0)
            self.assertEqual((claimed, proc), (80, 90))

    def test_scan_eta_and_formatting(self) -> None:
        scan = estimate_scan_eta(2000, 10000, elapsed_sec=20.0, now_ts=1_765_660_000.0)
        self.assertIsNotNone(scan)
        assert scan is not None
        self.assertAlmostEqual(scan.remaining_seconds, 80.0, delta=0.5)
        self.assertEqual(scan.confidence, CONF_LEARNING)

        t_de = Translator("de")
        t_en = Translator("en")
        self.assertEqual(format_eta_duration(t_de, 30), "< 1 Min.")
        self.assertEqual(format_eta_duration(t_de, 18 * 60), "18 Min.")
        self.assertEqual(format_eta_duration(t_de, 4 * 3600 + 12 * 60), "4 Std. 12 Min.")
        self.assertEqual(format_eta_duration(t_de, (8 * 24 + 11) * 3600), "8 T 11 Std.")
        self.assertEqual(format_eta_duration(t_en, (390 * 24) * 3600), "1 y 25 d")

        base = datetime(2026, 12, 13, 12, 0).timestamp()
        self.assertEqual(format_eta_finish(t_de, base + 2 * 3600, now_ts=base), "Heute 14:00")
        self.assertEqual(format_eta_finish(t_en, base + 26 * 3600, now_ts=base), "Tomorrow 14:00")
        self.assertIn("22.12.", format_eta_finish(t_de, base + 9 * 24 * 3600, now_ts=base))


if __name__ == "__main__":
    unittest.main()
