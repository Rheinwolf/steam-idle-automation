"""v3.9.9: after an update the window stays usable, shows the running games and opens on its monitor."""

import tempfile
import unittest
from pathlib import Path

from steam_idle import cache_store, price_target


class GentleLoadTests(unittest.TestCase):
    def setUp(self) -> None:
        cache_store.set_memory_only(False)
        cache_store.close_all()
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.path = self.dir / "steam_catalog.json"

    def tearDown(self) -> None:
        cache_store.close_all()
        cache_store.set_memory_only(False)
        self._tmp.cleanup()

    def test_gentle_load_reads_the_same_as_the_normal_one(self) -> None:
        doc = {"v": 2, "name": "Ä", "apps": {str(i): {"n": f"App {i}", "a": i % 7} for i in range(1500, 0, -1)},
               "counts": {str(i): i for i in range(1, 900)}, "odd": {"x": -5, "y": 1.5, "z": None, "10": "٣"}}
        cache_store.save(self.path, doc)
        normal = cache_store.load(self.path)
        gentle = cache_store.load(self.path, gentle=True)
        self.assertEqual(normal, doc)
        self.assertEqual(gentle, normal)
        self.assertEqual([list(v) for v in gentle.values() if isinstance(v, dict)],
                         [list(v) for v in normal.values() if isinstance(v, dict)])
        self.assertEqual(cache_store.load(self.dir / "missing.json", {"d": 1}, gentle=True), {"d": 1})

    def test_gentle_load_works_in_memory_mode(self) -> None:
        cache_store.set_memory_only(True)
        cache_store.save(self.path, {"apps": {"1": 2}})
        self.assertEqual(cache_store.load(self.path, gentle=True), {"apps": {"1": 2}})

    def test_load_entries_reads_only_the_wanted_ones(self) -> None:
        cache_store.save(self.path, {"prices": {str(i): {"p": i} for i in range(3000)}, "other": {"5": 1}})
        self.assertEqual(cache_store.load_entries(self.path, "prices", [5, "2999", 4711]),
                         {"5": {"p": 5}, "2999": {"p": 2999}})
        self.assertEqual(len(cache_store.load_entries(self.path, "prices", range(2500))), 2500)
        self.assertEqual(cache_store.load_entries(self.path, "prices", []), {})
        self.assertEqual(cache_store.load_entries(self.dir / "missing.json", "prices", [1]), {})

    def test_overview_still_lists_the_caches(self) -> None:
        cache_store.save(self.path, {"apps": {"1": 1, "2": 2}})
        self.assertIn("steam_catalog", " ".join(cache_store.info(self.dir)))

    def test_price_cache_for_own_games_only(self) -> None:
        path = self.dir / "price_cache.json"
        price_target.save_cache(path, {i: price_target.StorePrice(final=i, regular=i) for i in range(1, 50)})
        whole = price_target.load_cache(path)
        self.assertEqual(len(whole), 49)
        self.assertEqual(price_target.load_cache(path, [3, 7, 999]), {3: whole[3], 7: whole[7]})


if __name__ == "__main__":
    unittest.main()
