"""v3.3.8: Free Packages cache files are readable – one entry per line, not one endless line."""

import json
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store  # noqa: E402
from steam_idle.freepackages import (CachedSearch, FreeItem, FreePackageCache,  # noqa: E402
                                     load_free_cache, save_free_cache)
from steam_idle import safe_store  # noqa: E402
from steam_idle.profile_features import ProfileFeaturesCache  # noqa: E402
from steam_idle.readable_json import dumps_readable, natural_key  # noqa: E402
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
            # v3.7.3: the cache lives in steam_cache.db; its JSON export stays readable
            self.assertTrue(cache_store.export_json(path, Path(tmp) / "export.json"))
            text = (Path(tmp) / "export.json").read_text(encoding="utf-8")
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
            self.assertTrue(cache_store.export_json(path, Path(tmp) / "export.json"))
            text = (Path(tmp) / "export.json").read_text(encoding="utf-8")
            self.assertEqual(len([ln for ln in text.splitlines() if '"type"' in ln]), 2)
            again = AppDetailsCache(path)
            self.assertEqual(again.get(5).price_text, "17,49€")



SHARED = Path(__file__).resolve().parent / "fixtures" / "shared"


class SortedJsonTests(unittest.TestCase):
    """v3.6.0: every JSON file is written A to Z / 0 to infinity, the same way in both apps."""

    def test_shared_fixture_matches_flutter(self) -> None:
        data = json.loads((SHARED / "sorted_json_input.json").read_text(encoding="utf-8"))
        expected = (SHARED / "sorted_json_expected.json").read_text(encoding="utf-8")
        self.assertEqual(dumps_readable(data), expected)

    def test_natural_order(self) -> None:
        keys = ["100", "9", "app:1691280", "Zebra", "10", "app:372000", "alpha", "file10", "file2"]
        self.assertEqual(sorted(keys, key=natural_key),
                         ["9", "10", "100", "alpha", "app:372000", "app:1691280", "file2", "file10", "Zebra"])

    def test_lists_keep_their_order(self) -> None:
        text = dumps_readable({"rules": ["tag", "playtime"], "fit": [3.5, 1.0, 2.0]})
        self.assertIn('"rules": ["tag", "playtime"]', text)
        self.assertIn('"fit": [3.5, 1.0, 2.0]', text)

    def test_every_safe_store_write_is_sorted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "any.json"
            safe_store.atomic_write_json(path, {"b": 1, "a": {"20": 1, "3": 2}}, indent=None)
            text = path.read_text(encoding="utf-8")
        self.assertEqual(text, '{\n  "a": {"3": 2, "20": 1},\n  "b": 1\n}\n')

    def test_new_checked_game_lands_in_its_place(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            cache = ProfileFeaturesCache(path)
            for appid in (730, 10, 1691280):
                cache.put(appid, "full", 100.0)
            cache.save()
            cache.put(440, "none", 200.0)  # checked later, AppID in the middle
            cache.save()
            apps = list(cache_store.load(path)["apps"])
        self.assertEqual(apps, ["10", "440", "730", "1691280"])

    def test_config_id_lists_are_sorted(self) -> None:
        from steam_idle import config as cfg
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            cfg.save_settings(cfg.Settings(excluded=[730, 10, 440], extra_appids=[5, 3]), path)
            data = json.loads(path.read_text(encoding="utf-8"))
            safe_store.forget(path)
        self.assertEqual(data["excluded"], [10, 440, 730])
        self.assertEqual(data["extra_appids"], [3, 5])
        self.assertEqual(list(data), sorted(data, key=natural_key))


if __name__ == "__main__":
    unittest.main()
