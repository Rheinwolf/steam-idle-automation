"""v3.6.3: achievement potential – library plus every free package redeemed."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from steam_idle.freepackages import achievement_potential  # noqa: E402


class AchievementPotentialTests(unittest.TestCase):
    def test_library_plus_free_without_counting_twice(self):
        owned = {10: (5, 20), 11: (0, None), 12: (30, 30)}
        free = [(11, "Owned already", 40),        # in the library -> left out
                (20, "Free A", 12), (20, "Free A", 12),   # repeat -> once
                (21, "", None), (21, "Free B", 8),        # unknown first, known later -> known wins
                (22, "No ach", 0), (0, "sub only", 5), (23, "Unknown", None)]
        pot = achievement_potential(owned, free)
        self.assertEqual((pot.owned_games, pot.owned_unlocked, pot.owned_total), (2, 35, 50))
        self.assertEqual((pot.free_apps, pot.free_with_ach, pot.free_achievements, pot.free_unknown), (4, 2, 20, 1))
        self.assertEqual(pot.total, 70)
        self.assertEqual(pot.open, 35)
        self.assertAlmostEqual(pot.fraction, 0.5)
        self.assertEqual(pot.top, [(12, 20, "Free A"), (8, 21, "Free B")])

    def test_empty(self):
        pot = achievement_potential({}, [])
        self.assertEqual((pot.total, pot.open, pot.fraction, pot.top), (0, 0, 0.0, []))

    def test_unlocked_never_above_total(self):
        pot = achievement_potential({1: (99, 10)}, [], top_n=1)
        self.assertEqual(pot.owned_unlocked, 10)


if __name__ == "__main__":
    unittest.main()
