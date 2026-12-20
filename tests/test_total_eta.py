"""Total ETA: Free Packages + Achievements + Playtime running side by side (v3.4.9)."""

from __future__ import annotations

import json
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.config import Settings
from steam_idle.eta import (
    CONF_EXACT,
    CONF_ROUGH,
    EtaStats,
    FreeInflow,
    FreeLoad,
    ModeLoad,
    achievements_load,
    estimate_free_eta,
    estimate_total_eta,
    free_load,
    playtime_load,
    simulate_total,
)
from steam_idle.library import Game

H = 3600.0
CASES = Path(__file__).resolve().parent / "fixtures" / "shared" / "total_eta_cases.json"


def _ml(d):
    if d is None:
        return None
    return ModeLoad(running=list(d["running"]), pending=list(d["pending"]), slots=d["slots"],
                    per_new=d["per_new"], share=d["share"])


class SharedCasesTests(unittest.TestCase):
    """The Flutter app runs the very same cases (flutter_preview/test/total_eta_test.dart)."""

    def test_shared_cases_match(self) -> None:
        data = json.loads(CASES.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["cases"]), 5)
        for case in data["cases"]:
            with self.subTest(case=case["name"]):
                fr = None if case["free"] is None else FreeLoad(claims=case["free"]["claims"],
                                                                 work=case["free"]["work"])
                r = simulate_total(fr, _ml(case["ach"]), _ml(case["pt"]), case["pool"])
                for k, v in case["expected_end"].items():
                    self.assertAlmostEqual(r["end"][k], v, delta=0.01)
                self.assertAlmostEqual(r["new_ach"], case["expected_new_ach"], delta=0.01)
                self.assertAlmostEqual(r["new_pt"], case["expected_new_pt"], delta=0.01)


class TotalEtaTests(unittest.TestCase):
    def test_not_the_sum_but_the_slowest_stage(self) -> None:
        # 10 one-hour Playtime games on 5 places = 2 h; 4 achievement games of 60 s on 2 places = 2 min
        pt = ModeLoad(pending=[H] * 10, slots=5)
        ach = ModeLoad(pending=[60.0] * 4, slots=2)
        est = estimate_total_eta(None, ach, pt, now_ts=1_000_000.0)
        self.assertAlmostEqual(est.work_seconds, 2 * H, delta=1)
        self.assertEqual(est.bottleneck, "playtime")
        self.assertEqual(est.modes, ["achievements", "playtime"])
        self.assertEqual(est.confidence, CONF_EXACT)

    def test_claimed_games_are_unlocked_then_idled(self) -> None:
        # Free Packages hands over 10 games in 10 h; each needs 1 h of Achievements then 2 h of Playtime.
        free = FreeLoad(claims=10, work=10 * H)
        ach = ModeLoad(slots=1, per_new=H, share=1.0)
        pt = ModeLoad(slots=32, per_new=2 * H)
        r = simulate_total(free, ach, pt)
        # the last claim arrives at 10 h -> unlocked at 11 h -> idled until 13 h
        self.assertAlmostEqual(r["end"]["free"], 10 * H, delta=1)
        self.assertAlmostEqual(r["end"]["achievements"], 11 * H, delta=1)
        self.assertAlmostEqual(r["end"]["playtime"], 13 * H, delta=1)
        self.assertAlmostEqual(r["new_pt"], 10, delta=0.01)

    def test_games_without_achievements_skip_straight_to_playtime(self) -> None:
        free = FreeLoad(claims=10, work=10 * H)
        ach = ModeLoad(slots=1, per_new=H, share=0.0)
        pt = ModeLoad(slots=32, per_new=2 * H)
        r = simulate_total(free, ach, pt)
        self.assertAlmostEqual(r["end"]["playtime"], 12 * H, delta=1)
        self.assertAlmostEqual(r["new_ach"], 0, delta=0.01)

    def test_shared_steam_pool(self) -> None:
        # 3 long Playtime games hold 3 of 4 places -> Achievements gets only 1 place
        ach = ModeLoad(pending=[100.0] * 6, slots=4)
        pt = ModeLoad(running=[1000.0] * 3, slots=4)
        r = simulate_total(None, ach, pt, pool=4)
        self.assertAlmostEqual(r["end"]["achievements"], 600.0, delta=0.1)
        r_big = simulate_total(None, ach, pt, pool=32)
        self.assertAlmostEqual(r_big["end"]["achievements"], 200.0, delta=0.1)

    def test_endless_playtime(self) -> None:
        free = FreeLoad(claims=30, work=2 * H)
        pt = ModeLoad(pending=[H], slots=4, endless=True)
        est = estimate_total_eta(free, None, pt, now_ts=1_000_000.0)
        self.assertTrue(est.endless)
        self.assertNotIn("playtime", est.stage_end)
        self.assertAlmostEqual(est.stage_end["free"], 2 * H, delta=1)

    def test_nothing_planned_and_nothing_left(self) -> None:
        self.assertTrue(estimate_total_eta(None, None, None).done)
        est = estimate_total_eta(FreeLoad(claims=0.2, work=10), ModeLoad(), ModeLoad())
        self.assertTrue(est.done)

    def test_huge_backlog_stays_fast(self) -> None:
        free = FreeLoad(claims=150_000, work=150_000 / 18 * H, work_low=150_000 / 20 * H,
                        work_high=150_000 / 15 * H)
        ach = ModeLoad(pending=[60.0] * 3000, slots=3, per_new=40.0, share=0.4)
        pt = ModeLoad(running=[5 * H] * 29, pending=[26 * H] * 800, slots=29, per_new=26 * H)
        started = time.perf_counter()
        est = estimate_total_eta(free, ach, pt, now_ts=1_000_000.0)
        self.assertLess(time.perf_counter() - started, 3.0)
        expected = (800 + 150_000) * 26 * H / 29
        self.assertAlmostEqual(est.work_seconds / expected, 1.0, delta=0.02)
        self.assertLessEqual(est.low_seconds, est.remaining_seconds + 1)
        self.assertGreaterEqual(est.high_seconds, est.remaining_seconds - 1)

    def test_daily_rhythm_stretches_wall_clock(self) -> None:
        stats = EtaStats()
        now = 1_800_000_000.0
        base = int(now // 3600) * 3600
        for h in range(72):  # the PC ran only half of every hour for three days
            stats.activity[base - h * 3600] = 1800.0
        pt = ModeLoad(pending=[10 * H], slots=1)
        est = estimate_total_eta(None, None, pt, stats, now_ts=now)
        self.assertGreater(est.remaining_seconds, 15 * H)
        self.assertIsNotNone(est.uptime)

    def test_confidence_is_the_weakest_part(self) -> None:
        free = FreeLoad(claims=30, work=2 * H)
        est = estimate_total_eta(free, None, ModeLoad(pending=[H]), free_confidence=CONF_ROUGH,
                                 now_ts=1_000_000.0)
        self.assertEqual(est.confidence, CONF_ROUGH)


class LoadHelperTests(unittest.TestCase):
    def test_playtime_load_from_library(self) -> None:
        s = Settings(max_parallel=3, hours_per_game=0, skip_above_hours=5, excluded=[])
        games = [Game(1, "A", 0), Game(2, "B", 120), Game(3, "C", 600)]
        load = playtime_load(games, set(), s)
        self.assertEqual(load.slots, 3)
        self.assertEqual(len(load.pending), 2)  # C already has 10 h > 5 h target
        self.assertAlmostEqual(load.per_new, 5.1 * H, delta=1)
        self.assertFalse(load.endless)
        endless = playtime_load(games, set(), Settings(hours_per_game=0, skip_above_hours=0, excluded=[]))
        self.assertTrue(endless.endless)

    def test_achievements_load_uses_free_share(self) -> None:
        s = Settings(achievements_max_parallel=2, achievements_delay_seconds=1.0, excluded=[])
        games = [Game(1, "A", 0, achievements_total=10, achievements_unlocked=2)]
        inflow = FreeInflow(count=100, rate_per_hour=18, ach_share=0.25, avg_achievements=20)
        load = achievements_load(games, set(), s, inflow=inflow)
        self.assertEqual(load.slots, 2)
        self.assertEqual(len(load.pending), 1)
        self.assertAlmostEqual(load.share, 0.25)
        self.assertGreater(load.per_new, 20 * 1.0)

    def test_free_load_from_card_estimate(self) -> None:
        s = Settings(excluded=[])
        est = estimate_free_eta(500, s, EtaStats(), now_ts=1_000_000.0)
        load = free_load(est)
        self.assertIsNotNone(load)
        self.assertGreater(load.claims, 400)
        self.assertLess(load.work_low, load.work)
        self.assertGreater(load.work_high, load.work)
        self.assertIsNone(free_load(estimate_free_eta(0, s)))


if __name__ == "__main__":
    unittest.main()
