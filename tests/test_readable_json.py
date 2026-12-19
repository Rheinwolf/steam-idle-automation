"""v3.3.8: Free Packages cache files are readable – one entry per line, not one endless line."""

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.freepackages import (CachedSearch, FreeItem, FreePackageCache,  # noqa: E402
                                     load_free_cache, save_free_cache)
from steam_idle.readable_json import dumps_readable  # noqa: E402
from steam_idle.store_userdata import AppDetailsCache, AppInfo  # noqa: E402


class ReadableJsonTests(unittest.TestCase):
    def test_round_trip_and_layout(self) -> None:
        data = {"version": 1, "achievements": {"10": 5, "20": 0},
                "searches": {"k": {"total": 2, "items": [[10, 1, "A [Demo], \"x\""], [20, None, "Bäume"]]}},
                "empty": {}, "none": []}
        text = dumps_readable(data)
        self.assertEqual(json.loads(text), data)
        lines = text.splitlines()
        self.assertIn('        [10, 1, "A [Demo], \\"x\\""],', lines)   # one item = one line
        self.assertIn('        [20, null, "Bäume"]', lines)            # umlauts stay readable
        self.assertIn('  "achievements": {"10": 5, "20": 0},', lines)
        self.assertTrue(text.endswith("}\n"))

    def test_free_cache_is_one_item_per_line(self) -> None:
        cache = FreePackageCache(achievements={10: 3})
        items = [FreeItem(appid=i, subid=i + 1000, name=f"Game {i}") for i in range(1, 51)]
        cache.searches["key"] = CachedSearch(total=50, next_offset=50, complete=True, items=items)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "free_cache.json"
            save_free_cache(cache, path)
            text = path.read_text(encoding="utf-8")
            back = load_free_cache(path)
        self.assertGreater(len(text.splitlines()), 50)                 # not one endless line
        self.assertIn('[7, 1007, "Game 7"]', text)
        self.assertEqual([it.appid for it in back.searches["key"].items], list(range(1, 51)))
        self.assertEqual(back.achievements, {10: 3})

    def test_appdetails_cache_is_readable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "appdetails_cache.json"
            cache = AppDetailsCache(path)
            cache.put(5, AppInfo(ok=True, type="game", is_free=False, price_final=1749, price_text="17,49€",
                                  checked_at=time.time()))
            cache.put(6, AppInfo(ok=True, type="dlc", parent=5, checked_at=time.time()))
            cache.save()
            text = path.read_text(encoding="utf-8")
            self.assertEqual(len([ln for ln in text.splitlines() if '"type"' in ln]), 2)
            again = AppDetailsCache(path)
            self.assertEqual(again.get(5).price_text, "17,49€")


if __name__ == "__main__":
    unittest.main()
