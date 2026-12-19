"""Running games must not count the current run twice after a library refresh (v3.2.3)."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import build_view, live_played_hours  # noqa: E402
from steam_idle.scheduler import JobView, Snapshot  # noqa: E402


def settings():
    s = Settings()
    s.skip_above_hours = 26.0
    s.hours_per_game = 0.0
    return s


class LiveHoursTests(unittest.TestCase):
    def test_refreshed_library_does_not_double_count(self):
        # Tobias' log (Among Us): started at 18.63 h, ran 7.2 h -> 25.85 h for real.
        # Steam's refreshed number already had ~5 h of this run; the window showed 30.8 h.
        run = 7.22 * 3600
        job = JobView(945360, "Among Us", "running", run, 0.25 * 3600, 7.47 * 3600, start_hours=18.63)
        g = Game(945360, "Among Us", int(round(23.6 * 60)))  # library after refresh
        view = build_view([g], settings(), set(), Snapshot([job], [], [], 0, 1, 0), active=True)
        self.assertAlmostEqual(view.rows[0].played_hours, 25.85, places=1)
        self.assertLess(view.rows[0].played_hours, 26.0)

    def test_steam_number_wins_when_higher(self):
        job = JobView(1, "x", "running", 3600, 0, 7200, start_hours=10.0)
        self.assertAlmostEqual(live_played_hours(12.5, job), 12.5)
        self.assertAlmostEqual(live_played_hours(9.0, job), 11.0)

    def test_unknown_start_keeps_old_behaviour(self):
        job = JobView(1, "x", "running", 3600, 0, 7200)
        self.assertAlmostEqual(live_played_hours(5.0, job), 6.0)


if __name__ == "__main__":
    unittest.main()
