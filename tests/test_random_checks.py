"""How many random packages decide after a refusal: 1, 2, 3, 5, 10 or "until one works" (v3.8.4)."""

from __future__ import annotations

import random
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import free_claimer as fc  # noqa: E402
from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.freepackages import (  # noqa: E402
    CLAIM_ERROR, CLAIM_OK, ClaimedHistory, FreeItem, SteamWebSession, claim_free_batch, preset_filter,
)


class RandomChecksTests(unittest.TestCase):
    def round(self, checks: int, accept=lambda _s: False) -> list[int]:
        history, asked = ClaimedHistory(), []
        items = [FreeItem(appid=10_000 + s, subid=s, name=f"Game {s}") for s in range(1, 41)]

        def still_open(without):
            return [it for it in items if it.key not in without and it.key not in history.skipped
                    and it.subid not in history.subids]

        def claim(subid, _session):
            asked.append(subid)
            return (CLAIM_OK, "added") if accept(subid) else (CLAIM_ERROR, "HTTP 500")

        self.stats = claim_free_batch(
            preset_filter("all"), SteamWebSession("s", "l"), set(), set(), history, random_checks=checks,
            item_provider=lambda without: next(iter(still_open(without)), None),
            deep_probe_provider=lambda without: random.choice(still_open(without) or [None]),
            use_store_search=False, batch_size=1, request_delay=0, claim_fn=claim)
        return asked

    def test_as_many_random_ones_as_you_set(self) -> None:
        for checks in (1, 2, 3, 5, 10):
            asked = self.round(checks)
            self.assertTrue(self.stats.rate_limited)
            self.assertEqual((len(asked), len(set(asked)), asked[0]), (checks + 1, checks + 1, 1))

    def test_until_one_works_asks_three_at_once_then_the_pause_takes_over(self) -> None:
        self.assertEqual(len(self.round(0)), 4)
        self.assertTrue(self.stats.rate_limited)

    def test_the_first_accepted_one_ends_the_check(self) -> None:
        asked = self.round(10, lambda s: s != 1)
        self.assertFalse(self.stats.rate_limited)
        self.assertEqual(len(asked), 2)

    def test_the_gaps_grow_to_ten_minutes_and_only_until_one_works_tries_in_the_pause(self) -> None:
        for checks, expected in ((0, [60, 120, 240, 480, 600, 600]), (2, [])):
            now, tried = [0.0], []
            run = mock.Mock()
            run.s.free_random_checks, run.e.gate.blocked = checks, False
            run.stop.is_set.return_value = False
            run.stop.wait.side_effect = lambda s: now.__setitem__(0, now[0] + s)
            run.t = lambda key, **_kw: key
            run.use_store, run.imported = False, [5]
            run.history = ClaimedHistory()
            with mock.patch.object(fc, "time", mock.Mock(monotonic=lambda: now[0], time=time.time)):
                wait = fc.Cooldown(run, 2200.0, "limit", [], probing=True)

                def trial(_clock):
                    wait.attempt += 1
                    tried.append(now[0])

                wait.trial = trial
                self.assertTrue(wait.wait())
            gaps = [b - a for a, b in zip([0.0, *tried], tried)]
            self.assertEqual(len(gaps), len(expected))
            for gap, want in zip(gaps, expected):
                self.assertAlmostEqual(gap, want, delta=2)

    def test_two_from_the_start_and_odd_values_are_put_right(self) -> None:
        self.assertEqual(Settings().free_random_checks, 2)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            for value, kept in ((99, 20), (-3, 0), (0, 0), (5, 5)):
                save_settings(Settings(free_random_checks=value), path)
                self.assertEqual(load_settings(path).free_random_checks, kept)


if __name__ == "__main__":
    unittest.main()
