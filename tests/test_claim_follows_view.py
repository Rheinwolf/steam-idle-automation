"""3.4.5: the claimer takes titles in the order the list shows."""
import unittest

from steam_idle.freepackages import FreeItem, sort_view_items


def _it(appid, name, ach):
    return FreeItem(appid=appid, name=name, achievements=ach)


class ClaimFollowsViewTests(unittest.TestCase):
    def setUp(self):
        # Store scan order "newest first": unknown achievement counts come first here.
        self.catalog = [_it(1, "Bike", None), _it(2, "Noir", None), _it(3, "Big", 120), _it(4, "Small", 5)]

    def test_achievements_desc_puts_visible_top_first(self):
        order = [i.appid for i in sort_view_items(self.catalog, "achievements_desc")]
        self.assertEqual(order, [3, 4, 1, 2])

    def test_status_keeps_catalog_order(self):
        order = [i.appid for i in sort_view_items(self.catalog, "status")]
        self.assertEqual(order, [1, 2, 3, 4])

    def test_random_matches_view_with_same_seed(self):
        a = [i.appid for i in sort_view_items(self.catalog, "random", 7)]
        b = [i.appid for i in sort_view_items(self.catalog, "random", 7)]
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
