"""Status tabs of the Achievements table (All / Open / Done / Checked / Skipped)."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle.progress import (ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_DONE, ACH_TAB_OPEN,  # noqa: E402
                                 ACH_TAB_SKIPPED, ACH_TABS, ROW_CHECKED, ROW_DONE, ROW_EXCLUDED,
                                 ROW_FILTERED, ROW_NO_ACHIEVEMENTS, ROW_OPEN, ROW_RUNNING, ROW_WAITING,
                                 Row, achievement_tab_of, count_achievement_tabs, filter_achievement_tab)


def row(appid, state):
    return Row(appid, f"g{appid}", "game", state, 0.0, 0.0)


class AchievementTabTests(unittest.TestCase):
    def test_tab_of_each_state(self):
        self.assertEqual(ACH_TABS, (ACH_TAB_ALL, ACH_TAB_OPEN, ACH_TAB_DONE, ACH_TAB_CHECKED, ACH_TAB_SKIPPED))
        for st in (ROW_RUNNING, ROW_WAITING, ROW_OPEN):
            self.assertEqual(achievement_tab_of(st), ACH_TAB_OPEN)
        self.assertEqual(achievement_tab_of(ROW_DONE), ACH_TAB_DONE)
        self.assertEqual(achievement_tab_of(ROW_CHECKED), ACH_TAB_CHECKED)
        for st in (ROW_NO_ACHIEVEMENTS, ROW_EXCLUDED, ROW_FILTERED):
            self.assertEqual(achievement_tab_of(st), ACH_TAB_SKIPPED)

    def test_count_and_filter_keep_order(self):
        rows = [row(1, ROW_RUNNING), row(2, ROW_CHECKED), row(3, ROW_OPEN), row(4, ROW_NO_ACHIEVEMENTS),
                row(5, ROW_DONE)]
        counts = count_achievement_tabs(rows)
        self.assertEqual(counts, {ACH_TAB_ALL: 5, ACH_TAB_OPEN: 2, ACH_TAB_DONE: 1,
                                  ACH_TAB_CHECKED: 1, ACH_TAB_SKIPPED: 1})
        self.assertEqual([r.appid for r in filter_achievement_tab(rows, ACH_TAB_OPEN)], [1, 3])
        self.assertEqual(len(filter_achievement_tab(rows, ACH_TAB_ALL)), 5)
        self.assertEqual(len(filter_achievement_tab(rows, "nonsense")), 5)


if __name__ == "__main__":
    unittest.main()
