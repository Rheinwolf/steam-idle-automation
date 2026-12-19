import unittest

from steam_idle import price_target, stats_dashboard
from steam_idle.library import KIND_APP, KIND_FREE, KIND_GAME, Game
from steam_idle.price_target import StorePrice


def g(appid, minutes, kind=KIND_GAME, unlocked=0, total=None, name=None):
    return Game(appid=appid, name=name or f"Game {appid}", playtime_minutes=minutes, kind=kind,
                achievements_unlocked=unlocked, achievements_total=total)


class StatsDashboardTest(unittest.TestCase):
    def setUp(self):
        self.games = [
            g(1, 0, total=10),                      # never played, 0/10
            g(2, 30, unlocked=5, total=10),         # 0.5 h
            g(3, 600, unlocked=20, total=20),       # 10 h, perfect
            g(4, 7200),                             # 120 h
            g(5, 120, kind=KIND_FREE),              # free license, 2 h
            g(6, 0, kind=KIND_APP),
        ]
        self.store = {
            1: StorePrice(final=999, regular=1999),
            2: StorePrice(final=499, regular=499, lowest=199),
            3: StorePrice(final=1000, regular=1000),
            4: StorePrice(final=50, regular=50),
            5: StorePrice(free=True),
        }

    def test_counts_hours_and_buckets(self):
        st = stats_dashboard.compute(self.games, {}, {})
        self.assertEqual(st.total, 6)
        self.assertEqual(st.played, 4)
        self.assertEqual(st.unplayed, 2)
        self.assertAlmostEqual(st.total_hours, 0.5 + 10 + 120 + 2)
        self.assertEqual(dict(st.buckets), {"never": 2, "lt1": 1, "h1_5": 1, "h5_20": 1, "h20_100": 0, "h100": 1})
        self.assertEqual(st.top_played[0][0], 4)
        self.assertEqual(len(st.top_played), 4)  # never played games are not listed
        self.assertAlmostEqual(st.median_hours, (2 + 10) / 2)
        self.assertEqual(st.by_kind, {KIND_GAME: 4, KIND_FREE: 1, KIND_APP: 1})

    def test_achievements(self):
        st = stats_dashboard.compute(self.games, {}, {})
        self.assertEqual(st.ach_games, 3)
        self.assertEqual((st.ach_unlocked, st.ach_total), (25, 40))
        self.assertEqual(st.ach_perfect, 1)
        self.assertEqual(st.ach_started, 2)
        self.assertAlmostEqual(st.ach_avg_percent, (0 + 50 + 100) / 3)

    def test_account_value_regular(self):
        st = stats_dashboard.compute(self.games, self.store, {}, price_target.SOURCE_REGULAR)
        self.assertEqual(st.priced, 4)  # free license and the tool without a price do not count
        self.assertAlmostEqual(st.value_regular, 19.99 + 4.99 + 10.0 + 0.5)
        self.assertAlmostEqual(st.value_current, 9.99 + 4.99 + 10.0 + 0.5)
        self.assertAlmostEqual(st.saved, 10.0)
        self.assertEqual(st.lowest_known, 1)
        self.assertAlmostEqual(st.value_lowest, 19.99 + 1.99 + 10.0 + 0.5)
        self.assertAlmostEqual(st.value_chosen, st.value_regular)
        self.assertAlmostEqual(st.value_unplayed, 19.99)
        # played value / played hours: (4.99 + 10 + 0.5) / (0.5 + 10 + 120)
        self.assertAlmostEqual(st.per_hour, 15.49 / 130.5)
        self.assertEqual(st.at_goal, 1)  # 0.50 € over 120 h = 0.004 €/h
        self.assertEqual(st.worst_value[0].appid, 2)  # 4.99 € for half an hour
        self.assertEqual([v.appid for v in st.closest], [3, 2])  # game 4 is already at 0.00

    def test_own_price_wins_and_lowest_source(self):
        st = stats_dashboard.compute(self.games, self.store, {3: 2.0}, price_target.SOURCE_LOWEST)
        self.assertAlmostEqual(st.value_chosen, 19.99 + 1.99 + 2.0 + 0.5)

    def test_formatting(self):
        self.assertEqual(stats_dashboard.money(1234.5), "1.234,50 €")
        self.assertEqual(stats_dashboard.money(1234.5, "EUR", german=False), "1,234.50 €")
        self.assertEqual(stats_dashboard.money(3, "USD", german=False), "3.00 USD")
        self.assertEqual(stats_dashboard.hours_text(2.25), "2,2 h")
        self.assertEqual(stats_dashboard.hours_text(1234.0, german=False), "1,234 h")
        self.assertEqual(stats_dashboard.bucket_key(0), "never")
        self.assertEqual(stats_dashboard.bucket_key(100), "h100")

    def test_empty_library(self):
        st = stats_dashboard.compute([], {}, {})
        self.assertEqual(st.total, 0)
        self.assertIsNone(st.per_hour)
        self.assertEqual(st.top_played, [])


if __name__ == "__main__":
    unittest.main()
