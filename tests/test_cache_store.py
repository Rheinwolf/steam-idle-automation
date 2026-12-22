"""v3.7.4: every cache lives in one SQLite file (steam_cache.db) – the schema both apps share."""

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from steam_idle import cache_store


class CacheStoreTests(unittest.TestCase):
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

    def _raw_rows(self, doc: str) -> list[tuple[str, str, str]]:
        cache_store.close_all()
        conn = sqlite3.connect(str(self.dir / cache_store.DB_NAME))
        try:
            return conn.execute("SELECT part, key, value FROM docs WHERE doc=? ORDER BY part, key",
                                (doc,)).fetchall()
        finally:
            conn.close()

    def test_sqlite_version_change_checks_and_optimizes_once(self) -> None:
        """v3.7.6: an app update with a newer SQLite checks the file once and remembers it."""
        cache_store.save(self.path, {"a": 1})
        self.assertEqual(cache_store.get_meta(self.dir, "sqlite_version"), sqlite3.sqlite_version)
        self.assertEqual(cache_store.versions(), {"sqlite": sqlite3.sqlite_version, "schema": "1"})
        cache_store.set_meta(self.dir, "sqlite_version", "3.0.0")
        cache_store.set_meta(self.dir, "sqlite_check", "")
        cache_store.close_all()
        self.assertEqual(cache_store.load(self.path), {"a": 1})
        self.assertEqual(cache_store.get_meta(self.dir, "sqlite_version"), sqlite3.sqlite_version)
        self.assertEqual(cache_store.get_meta(self.dir, "sqlite_check"), "ok")

    def test_roundtrip_and_missing(self) -> None:
        self.assertIsNone(cache_store.load(self.path))
        self.assertEqual(cache_store.load(self.path, {"x": 1}), {"x": 1})
        self.assertFalse(cache_store.exists(self.path))
        payload = {"version": 2, "apps": {"10": {"n": "Counter-Strike"}}, "flag": True}
        cache_store.save(self.path, payload)
        self.assertTrue(cache_store.exists(self.path))
        self.assertEqual(cache_store.load(self.path), payload)
        self.assertTrue((self.dir / "steam_cache.db").is_file())

    def test_save_entries_writes_only_those(self) -> None:
        apps = {str(i): {"n": i} for i in range(cache_store.SPLIT_MIN + 5)}
        self.assertFalse(cache_store.save_entries(self.path, "apps", {1: {"n": 0}}))      # nothing there yet
        cache_store.save(self.path, {"version": 2, "apps": apps})
        self.assertTrue(cache_store.save_entries(self.path, "apps", {2: {"n": "new"}, 501: {"n": 501}}))
        apps.update({"2": {"n": "new"}, "501": {"n": 501}})
        self.assertEqual(cache_store.save(self.path, {"version": 2, "apps": apps}), 0)    # a full save knows them
        cache_store.close_all()
        self.assertEqual(cache_store.load(self.path), {"version": 2, "apps": apps})
        small = self.dir / "small.json"
        cache_store.save(small, {"apps": {"1": 1}})
        self.assertFalse(cache_store.save_entries(small, "apps", {1: 2}))

    def test_schema_small_and_big_maps(self) -> None:
        apps = {str(i): {"n": f"App {i}"} for i in range(cache_store.SPLIT_MIN + 1)}
        cache_store.save(self.path, {"version": 2, "apps": apps, "small": {"a": 1}})
        rows = self._raw_rows("steam_catalog")
        top = {k: v for p, k, v in rows if p == ""}
        self.assertEqual(json.loads(top["apps"]), {"__map__": True})   # big map: one row per entry
        self.assertEqual(json.loads(top["small"]), {"a": 1})           # small map: one row
        self.assertEqual(json.loads(top["version"]), 2)
        entries = {k: json.loads(v) for p, k, v in rows if p == "apps"}
        self.assertEqual(entries, apps)
        conn = sqlite3.connect(str(self.dir / cache_store.DB_NAME))
        try:
            self.assertEqual(conn.execute("SELECT value FROM meta WHERE key='schema'").fetchone()[0], "1")
        finally:
            conn.close()

    def test_only_changed_rows_are_written(self) -> None:
        apps = {str(i): i for i in range(100)}
        self.assertEqual(cache_store.save(self.path, {"apps": apps}), 101)
        apps2 = dict(apps)
        apps2["5"] = 500
        del apps2["7"]
        apps2["1000"] = 1
        self.assertEqual(cache_store.save(self.path, {"apps": apps2}), 3)
        self.assertEqual(cache_store.save(self.path, {"apps": apps2}), 0)
        self.assertEqual(cache_store.load(self.path)["apps"], apps2)

    def test_natural_order_on_load(self) -> None:
        apps = {str(i): 1 for i in (1691280, 440, 10, 2, 99999)}
        apps.update({str(i): 0 for i in range(40, 80)})
        cache_store.save(self.path, {"apps": apps, "small": {"b": 1, "10": 1, "9": 1}})
        data = cache_store.load(self.path)
        keys = [int(k) for k in data["apps"]]
        self.assertEqual(keys, sorted(keys))
        self.assertEqual(list(data["small"]), ["9", "10", "b"])

    def test_legacy_json_is_taken_over_once(self) -> None:
        legacy = self.dir / "free_cache.json"
        legacy.write_text(json.dumps({"achievements": {"620": 51}}), encoding="utf-8")
        (self.dir / "free_cache.json.bak").write_text("{}", encoding="utf-8")
        data = cache_store.load(legacy)
        self.assertEqual(data, {"achievements": {"620": 51}})
        self.assertFalse(legacy.exists())
        self.assertFalse((self.dir / "free_cache.json.bak").exists())
        cache_store.close_all()
        self.assertEqual(cache_store.load(legacy), {"achievements": {"620": 51}})

    def test_broken_legacy_json_is_left_alone(self) -> None:
        legacy = self.dir / "free_cache.json"
        legacy.write_text("{broken", encoding="utf-8")
        self.assertEqual(cache_store.load(legacy, {}), {})
        self.assertTrue(legacy.exists())

    def test_memory_only_writes_nothing(self) -> None:
        cache_store.set_memory_only(True)
        self.assertTrue(cache_store.memory_only())
        cache_store.save(self.path, {"apps": {"1": 1}})
        self.assertEqual(cache_store.load(self.path), {"apps": {"1": 1}})
        self.assertFalse((self.dir / "steam_cache.db").exists())
        self.assertEqual(cache_store.file_size(self.dir), 0)
        cache_store.set_memory_only(False)          # a "restart": RAM is gone
        self.assertIsNone(cache_store.load(self.path))

    def test_memory_only_keeps_legacy_files(self) -> None:
        cache_store.set_memory_only(True)
        legacy = self.dir / "free_cache.json"
        legacy.write_text(json.dumps({"a": 1}), encoding="utf-8")
        self.assertEqual(cache_store.load(legacy), {"a": 1})
        self.assertTrue(legacy.exists())

    def test_switch_storage_keeps_the_caches(self) -> None:
        cache_store.save(self.path, {"apps": {"1": 1}})
        cache_store.switch_storage(self.dir, True, delete_file=True)
        self.assertTrue(cache_store.memory_only())
        self.assertFalse((self.dir / "steam_cache.db").exists())
        self.assertEqual(cache_store.load(self.path), {"apps": {"1": 1}})
        cache_store.save(self.path, {"apps": {"1": 2}})
        cache_store.switch_storage(self.dir, False)
        self.assertFalse(cache_store.memory_only())
        self.assertTrue((self.dir / "steam_cache.db").exists())
        cache_store.close_all()
        self.assertEqual(cache_store.load(self.path), {"apps": {"1": 2}})

    def test_meta_notes(self) -> None:
        self.assertEqual(cache_store.get_meta(self.dir, "refreshed:steam_catalog", "0"), "0")
        cache_store.set_meta(self.dir, "refreshed:steam_catalog", "123.5")
        cache_store.close_all()
        self.assertEqual(cache_store.get_meta(self.dir, "refreshed:steam_catalog"), "123.5")

    def test_delete_and_delete_all(self) -> None:
        other = self.dir / "prices_cache.json"
        cache_store.save(self.path, {"apps": {"1": 1}})
        cache_store.save(other, {"1": {"final": 999}})
        self.assertTrue(cache_store.delete(self.path))
        self.assertFalse(cache_store.delete(self.path))
        self.assertIsNone(cache_store.load(self.path))
        self.assertIsNotNone(cache_store.load(other))
        cache_store.save(self.path, {"apps": {"1": 1}})
        self.assertEqual(cache_store.delete_all(self.dir), 2)
        self.assertIsNone(cache_store.load(other))
        self.assertEqual(cache_store.info(self.dir), {})

    def test_delete_removes_legacy_file_too(self) -> None:
        legacy = self.dir / "appdetails_cache.json"
        legacy.write_text("{}", encoding="utf-8")
        self.assertTrue(cache_store.delete(legacy))
        self.assertFalse(legacy.exists())

    def test_info_and_export(self) -> None:
        apps = {str(i): {"n": i} for i in range(50)}
        cache_store.save(self.path, {"version": 2, "apps": apps})
        info = cache_store.info(self.dir)
        self.assertEqual(info["steam_catalog"]["rows"], 50)
        self.assertGreater(info["steam_catalog"]["bytes"], 0)
        self.assertGreater(info["steam_catalog"]["updated_at"], 0)
        target = self.dir / "export" / "steam_catalog.json"
        self.assertTrue(cache_store.export_json(self.path, target))
        self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"version": 2, "apps": apps})
        self.assertFalse(cache_store.export_json(self.dir / "missing.json", target))
        self.assertGreater(cache_store.file_size(self.dir), 0)

    def test_folders_have_their_own_database(self) -> None:
        sub = self.dir / "sub"
        cache_store.save(self.path, {"a": 1})
        cache_store.save(sub / "steam_catalog.json", {"a": 2})
        self.assertEqual(cache_store.load(self.path), {"a": 1})
        self.assertEqual(cache_store.load(sub / "steam_catalog.json"), {"a": 2})

    def test_info_counts_the_main_list_and_every_byte(self) -> None:
        """v3.7.7: entries = the "items" list (not the counts beside it), size = all rows."""
        free = self.dir / "free_cache.json"
        cache_store.save(free, {"version": 1, "searches": {"k": {"items": [[1, 2, "x"]] * 40}},
                                "achievements": {str(i): i for i in range(100)},
                                "items": {f"app:{i}": {"appid": i} for i in range(60)}})
        info = cache_store.info(self.dir)["free_cache"]
        self.assertEqual(info["rows"], 60)
        self.assertGreater(info["bytes"], 40 * len('[1, 2, "x"]'))

    def test_data_reaches_the_db_file_without_the_wal(self) -> None:
        """v3.7.7: other programs (DB Browser) that only see steam_cache.db find the data."""
        cache_store.save(self.path, {"apps": {str(i): i for i in range(50)}})
        copy = self.dir / "copy"
        copy.mkdir()
        (copy / cache_store.DB_NAME).write_bytes((self.dir / cache_store.DB_NAME).read_bytes())
        conn = sqlite3.connect(str(copy / cache_store.DB_NAME))
        try:
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM docs WHERE part='apps'").fetchone()[0], 50)
        finally:
            conn.close()

    def test_expire_keeps_entries_but_makes_them_old(self) -> None:
        """v3.7.7: "Refresh" never deletes – self-filling caches only count as old."""
        prices = self.dir / "prices_cache.json"
        cache_store.save(prices, {"10": {"final": 999, "t": 1797823000.5}, "names_time": 1797823000,
                                  "apps": {"20": [7, 1797823000.0]}})
        self.assertTrue(cache_store.expire(prices))
        self.assertEqual(cache_store.load(prices), {"10": {"final": 999, "t": 0}, "names_time": 0,
                                                    "apps": {"20": [7, 0]}})
        self.assertFalse(cache_store.expire(self.dir / "appdetails_cache.json"))


if __name__ == "__main__":
    unittest.main()
