"""v4.6.1: the classic window redraws without being held up, and its status line belongs to the open view."""

import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import unlock_pacing  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.eta import achievements_load, estimate_achievements_eta  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import MODE_ACHIEVEMENTS, Scheduler  # noqa: E402

HAVE_SCREEN = sys.platform in ("win32", "darwin") or bool(os.environ.get("DISPLAY"))


class PaceTests(unittest.TestCase):
    def test_the_pace_is_read_once_for_a_whole_library(self) -> None:
        """It was read again for every game: most of the time of a redraw with 3,000 games."""
        games = [Game(n, str(n), achievements_unlocked=1, achievements_total=9) for n in range(1, 200)]
        sched = Scheduler(games, Settings(), set(), log=lambda _m: None, on_change=lambda *_a: None,
                          mode=MODE_ACHIEVEMENTS)
        for work in (sched.snapshot, lambda: estimate_achievements_eta(games, set(), Settings()),
                     lambda: achievements_load(games, set(), Settings())):
            with mock.patch.object(unlock_pacing, "options_from", wraps=unlock_pacing.options_from) as read:
                work()
            self.assertLessEqual(read.call_count, 2)


if __name__ == "__main__":
    unittest.main()
