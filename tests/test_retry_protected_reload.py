"""v3.3.7: "Retry protected" for achievements, a real "Reload" for Free Packages (caches and
automatic skips go, added titles and manual skips stay), and row
highlights that go away when you click somewhere else.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import (ROW_CHECKED, ROW_OPEN, build_achievement_view,  # noqa: E402
                                 checked_appids, count_achievement_tabs, without_protected)
from steam_idle.scheduler import select_achievement_games  # noqa: E402


# 10 achievements: 7 unlocked + 3 protected = everything a client can reach is done.
PROTECTED = Game(appid=10, name="Protected Game", has_stats=True,
                 achievements_unlocked=7, achievements_total=10, achievements_protected=3)
OPEN = Game(appid=20, name="Open Game", has_stats=True, achievements_unlocked=1, achievements_total=10)


class RetryProtectedTests(unittest.TestCase):
    def test_protected_title_sits_in_checked_tab(self) -> None:
        view = build_achievement_view([PROTECTED, OPEN], Settings(), set())
        states = {r.appid: r.state for r in view.rows}
        self.assertEqual(states[10], ROW_CHECKED)
        self.assertEqual(checked_appids(view.rows), [10])
        self.assertEqual(count_achievement_tabs(view.rows)["checked"], 1)

    def test_without_protected_sends_title_back_to_open(self) -> None:
        games = without_protected([PROTECTED, OPEN], [10])
        view = build_achievement_view(games, Settings(), set())
        self.assertEqual({r.appid: r.state for r in view.rows}[10], ROW_OPEN)
        self.assertEqual(checked_appids(view.rows), [])

    def test_retried_title_is_picked_by_the_run(self) -> None:
        sel = select_achievement_games([PROTECTED, OPEN], set(), Settings())
        self.assertNotIn(10, [g.appid for g in sel.todo])
        sel = select_achievement_games(without_protected([PROTECTED, OPEN], {10}), set(), Settings())
        self.assertIn(10, [g.appid for g in sel.todo])

    def test_checked_by_done_list_also_counts(self) -> None:
        # Run finished, nothing protected reported, achievements still open -> "checked" via done list.
        view = build_achievement_view([OPEN], Settings(), {20})
        self.assertEqual(checked_appids(view.rows), [20])

    def test_without_protected_keeps_others_and_none(self) -> None:
        self.assertIsNone(without_protected(None, [10]))
        games = [PROTECTED, OPEN]
        self.assertIs(without_protected(games, []), games)
        out = without_protected(games, [20])
        self.assertIs(out[0], PROTECTED)          # untouched: not asked for
        self.assertEqual(out[0].achievements_protected, 3)


if __name__ == "__main__":
    unittest.main()
