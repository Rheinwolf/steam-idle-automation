import io
import json
import tempfile
import unittest
from pathlib import Path

from steam_idle import price_target as pt
from steam_idle.config import Settings
from steam_idle.library import Game
from steam_idle import scheduler
from steam_idle.progress import ROW_FILTERED, build_view


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _game(appid, name="G", hours=0.0, kind="game"):
    return Game(appid=appid, name=name, playtime_minutes=int(hours * 60), kind=kind)


class TargetMathTests(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(pt.target_hours(0.49), 98.0167, places=3)
        self.assertAlmostEqual(pt.target_hours(1.79), 358.0167, places=3)
        # result rounds to 0.00 per hour
        self.assertLess(0.49 / pt.target_hours(0.49), 0.005)

    def test_goal_and_cap(self):
        self.assertAlmostEqual(pt.target_hours(1.50, 0.01), 100.0167, places=3)
        self.assertEqual(pt.target_hours(59.99, 0.0, 500), 500)
        self.assertIsNone(pt.target_hours(0))

    def test_choose_price(self):
        store = pt.StorePrice(final=179, regular=299, lowest=89)
        self.assertEqual(pt.choose_price(1, store, {}, pt.SOURCE_REGULAR), 2.99)
        self.assertEqual(pt.choose_price(1, store, {}, pt.SOURCE_CURRENT), 1.79)
        self.assertEqual(pt.choose_price(1, store, {}, pt.SOURCE_LOWEST), 0.89)
        self.assertIsNone(pt.choose_price(1, store, {}, pt.SOURCE_OWN))
        self.assertEqual(pt.choose_price(1, store, {1: 0.5}, pt.SOURCE_CURRENT), 0.5)
        self.assertIsNone(pt.choose_price(1, pt.StorePrice(free=True), {}, pt.SOURCE_REGULAR))
        # lowest without ITAD data falls back to the normal price
        self.assertEqual(pt.choose_price(1, pt.StorePrice(final=179, regular=299), {}, pt.SOURCE_LOWEST), 2.99)

    def test_parse_price_and_csv(self):
        self.assertEqual(pt.parse_price("1,79 €"), 1.79)
        self.assertEqual(pt.parse_price("$0.49"), 0.49)
        self.assertEqual(pt.parse_price("1.234,50"), 1234.5)
        self.assertIsNone(pt.parse_price("Free"))
        found, bad = pt.parse_csv("appid;price\n2835570;1,79\nThe Village;0,49\nnonsense\n",
                                  {"The Village": 7})
        self.assertEqual(found, {2835570: 1.79, 7: 0.49})
        self.assertEqual(len(bad), 1)


class FilesAndNetworkTests(unittest.TestCase):
    def test_own_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / pt.OWN_FILE_NAME
            pt.save_own(path, {5: 1.2345, 6: 0})
            self.assertEqual(pt.load_own(path), {5: 1.23})

    def test_refresh_uses_store_and_itad(self):
        calls = []

        def opener(req, timeout=30):
            url = req.full_url
            calls.append(url)
            if "GetItems" in url:
                body = {"response": {"store_items": [
                    {"appid": 10, "best_purchase_option": {"final_price_in_cents": "179",
                                                           "original_price_in_cents": "299",
                                                           "formatted_final_price": "1,79€"}},
                    {"appid": 11, "is_free": True},
                    {"appid": 12, "best_purchase_option": {"final_price_in_cents": "49"}}]}}
            elif "lookup" in url:
                body = {"app/10": "gid-10", "app/12": None}
            else:
                self.assertIn("shops=61", url)
                body = [{"id": "gid-10", "lows": [{"shop": {"id": 61}, "price": {"amountInt": 89}}]}]
            return _Resp(json.dumps(body).encode())

        with tempfile.TemporaryDirectory() as d:
            cache = pt.refresh_prices([10, 11, 12], Path(d), source=pt.SOURCE_LOWEST, itad_key="k",
                                      opener=opener, now=1000.0)
            self.assertEqual((cache[10].final, cache[10].regular, cache[10].lowest), (179, 299, 89))
            self.assertTrue(cache[11].free)
            self.assertEqual(cache[12].regular, 49)
            n = len(calls)
            again = pt.refresh_prices([10, 11, 12], Path(d), source=pt.SOURCE_REGULAR, opener=opener, now=2000.0)
            self.assertEqual(len(calls), n)  # served from the cache
            self.assertEqual(again[10].lowest, 89)


class SchedulerPriceModeTests(unittest.TestCase):
    def tearDown(self):
        pt.clear()

    def test_per_game_target(self):
        s = Settings()
        s.target_mode = pt.TARGET_PRICE
        s.hours_per_game = 0
        s.include_free = True
        pt.set_targets({1: 98.0, 2: 358.0, 3: None})
        g1, g2, g3, g4 = _game(1, "a", 98.5), _game(2, "b", 10), _game(3, "c"), _game(4, "free", kind="free")
        sel = scheduler.select_games([g1, g2, g3, g4], set(), s)
        self.assertEqual([g.appid for g in sel.todo], [2])
        self.assertEqual([g.appid for g in sel.skipped[scheduler.SKIP_PLAYTIME]], [1])
        self.assertEqual({g.appid for g in sel.skipped[scheduler.SKIP_NO_PRICE]}, {3, 4})
        self.assertAlmostEqual(scheduler.run_seconds(g2, s), (358 - 10 + 0.1) * 3600, places=0)
        self.assertFalse(scheduler.is_endless_mode(s))
        view = build_view([g1, g2, g3], s, set(), None)
        rows = {r.appid: r for r in view.rows}
        self.assertEqual(rows[3].state, ROW_FILTERED)
        self.assertEqual(rows[2].target, 358.0)

    def test_hours_mode_unchanged(self):
        s = Settings()
        pt.set_targets({1: 5.0})
        self.assertEqual(scheduler.game_target(1, s), s.skip_above_hours)

    def test_combo_mode(self):
        s = Settings()
        s.target_mode = pt.TARGET_COMBO
        s.hours_per_game = 0
        s.skip_above_hours = 2.0
        s.include_free = True
        s.include_apps = True
        paid, paid_done = _game(1, "paid", 10), _game(2, "paid done", 98.5)
        free, app, free_done = _game(3, "free", 0.5, kind="free"), _game(4, "tool", 0, kind="app"), \
            _game(5, "free done", 3, kind="free")
        games = [paid, paid_done, free, app, free_done]
        # prices not loaded yet: wait instead of idling everything to the fixed target
        sel = scheduler.select_games(games, set(), s)
        self.assertEqual(sel.todo, [])
        pt.set_targets({1: 98.0, 2: 98.0, 3: None, 4: None, 5: None})
        sel = scheduler.select_games(games, set(), s)
        self.assertEqual({g.appid for g in sel.todo}, {1, 3, 4})
        self.assertEqual({g.appid for g in sel.skipped[scheduler.SKIP_PLAYTIME]}, {2, 5})
        self.assertEqual(scheduler.game_target(1, s), 98.0)
        self.assertEqual(scheduler.game_target(3, s), 2.0)
        self.assertAlmostEqual(scheduler.run_seconds(free, s), (2 - 0.5 + 0.1) * 3600, places=0)
        self.assertFalse(scheduler.is_endless_mode(s))
        self.assertTrue(scheduler.playtime_decides(s))
        # fixed target 0: only priced games are idled
        s.skip_above_hours = 0
        sel = scheduler.select_games(games, set(), s)
        self.assertEqual({g.appid for g in sel.todo}, {1})
        self.assertEqual({g.appid for g in sel.skipped[scheduler.SKIP_NO_PRICE]}, {3, 4, 5})

    def test_combo_mode_is_kept_by_config(self):
        self.assertEqual(pt.normalize_mode("combo"), pt.TARGET_COMBO)
        self.assertTrue(pt.uses_prices("combo"))
        self.assertTrue(pt.uses_prices("price"))
        self.assertFalse(pt.uses_prices("hours"))


if __name__ == "__main__":
    unittest.main()
