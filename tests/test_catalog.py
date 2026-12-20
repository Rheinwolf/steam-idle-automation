"""v3.6.2: whole Steam catalog cache + caches in a folder of their own."""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import catalog, config as cfg  # noqa: E402

KEY = "A" * 32
SID = "76561198000000000"


class FakeSteam:
    """Answers GetAppList (two pages) and GetTopAchievementsForGames from dicts."""

    def __init__(self, apps: list[dict], counts: dict[int, int], page: int = 2) -> None:
        self.apps, self.counts, self.page = apps, counts, page
        self.calls: list[str] = []

    def __call__(self, req, timeout=0):
        url = req.full_url
        self.calls.append(url)
        query = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        if url.startswith(catalog.APP_LIST_URL):
            last = int(query.get("last_appid") or 0)
            since = int(query.get("if_modified_since") or 0)
            rows = [a for a in self.apps if a["appid"] > last and a["last_modified"] >= since][:self.page]
            more = bool(rows) and any(a["appid"] > rows[-1]["appid"] and a["last_modified"] >= since
                                      for a in self.apps)
            body = {"response": {"apps": rows, "have_more_results": more,
                                 "last_appid": rows[-1]["appid"] if rows else last}}
        else:
            ids = [int(v) for k, v in query.items() if k.startswith("appids[")]
            body = {"response": {"games": [{"appid": a, "total_achievements": self.counts[a]}
                                           for a in ids if self.counts.get(a)]}}
        return _Resp(json.dumps(body).encode())


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


APPS = [{"appid": 10, "name": "Counter-Strike", "last_modified": 100},
        {"appid": 20, "name": "Team Fortress Classic", "last_modified": 100},
        {"appid": 620, "name": "Portal 2", "last_modified": 200},
        {"appid": 877360, "name": "18+", "last_modified": 300}]
COUNTS = {620: 51, 877360: 5000}


class CatalogTests(unittest.TestCase):
    def test_full_run_then_only_changes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / catalog.FILE_NAME
            cat = catalog.SteamCatalog(path)
            steam = FakeSteam(APPS, COUNTS)
            prog = catalog.update(cat, KEY, SID, opener=steam, sleep=lambda s: None, now=10000.0)
            self.assertEqual(prog.error, "")
            self.assertEqual(prog.apps, 4)
            self.assertEqual(cat.achievement_totals(), {620: 51, 877360: 5000})
            self.assertEqual(cat.known_counts()[10], 0)       # asked: no achievements
            self.assertTrue(cat.complete)
            # saved, sorted 0 to infinity, and loaded again
            again = catalog.SteamCatalog(path)
            self.assertEqual(again.achievement_totals(), {620: 51, 877360: 5000})
            self.assertEqual(list(json.loads(path.read_text("utf-8"))["apps"]), ["10", "20", "620", "877360"])
            self.assertFalse(again.is_due(now=10000.0 + 3600))
            self.assertTrue(again.is_due(now=10000.0 + catalog.REFRESH_AFTER_SECONDS + 1))
            # update: one changed game, one new game -> only those are counted again
            apps2 = APPS + [{"appid": 3000000, "name": "New Game", "last_modified": 9000}]
            apps2[2] = dict(apps2[2], last_modified=8000)
            steam2 = FakeSteam(apps2, {**COUNTS, 620: 52, 3000000: 7})
            prog2 = catalog.update(again, KEY, SID, opener=steam2, sleep=lambda s: None, now=20000.0)
            self.assertEqual(prog2.new_or_changed, 2)
            self.assertEqual(again.achievement_totals(), {620: 52, 877360: 5000, 3000000: 7})
            self.assertTrue(any("if_modified_since" in u for u in steam2.calls))
            count_calls = [u for u in steam2.calls if u.startswith(catalog.TOP_ACHIEVEMENTS_URL)]
            self.assertEqual(len(count_calls), 1)
            self.assertNotIn("877360", count_calls[0])      # unchanged: not asked again

    def test_interrupted_list_goes_on(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / catalog.FILE_NAME
            cat = catalog.SteamCatalog(path)
            steam = FakeSteam(APPS, COUNTS)
            pages = [0]

            def stop() -> bool:
                return pages[0] >= 1

            catalog.update(cat, KEY, SID, opener=steam, sleep=lambda s: None,
                           on_progress=lambda p: pages.__setitem__(0, p.done // 2), should_stop=stop)
            loaded = catalog.SteamCatalog(path)
            self.assertFalse(loaded.complete)
            self.assertEqual(loaded.resume_appid, 20)
            steam2 = FakeSteam(APPS, COUNTS)
            catalog.update(loaded, KEY, SID, opener=steam2, sleep=lambda s: None)
            self.assertIn("last_appid=20", steam2.calls[0])
            self.assertTrue(loaded.complete)
            self.assertEqual(len(loaded.apps), 4)

    def test_without_key(self) -> None:
        cat = catalog.SteamCatalog(None)
        prog = catalog.update(cat, "", SID, opener=lambda *a, **k: self.fail("no request without key"))
        self.assertEqual(prog.error, catalog.ERR_NO_KEY)

    def test_free_cache_only_gets_missing_counts(self) -> None:
        free = {620: 99}
        added = catalog.merge_into_free_cache({620: 51, 10: 0, 877360: 5000}, free)
        self.assertEqual(added, 2)
        self.assertEqual(free, {620: 99, 10: 0, 877360: 5000})


def _real(path: Path) -> str:
    return os.path.normcase(os.path.realpath(str(path)))


class CacheFolderTests(unittest.TestCase):
    def setUp(self) -> None:
        self._old = (cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg._custom_cache_dir)

    def tearDown(self) -> None:
        cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg._custom_cache_dir = self._old

    def test_default_is_cache_subfolder_and_files_move_once(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            (data / "config.json").write_text("{}", "utf-8")
            (data / "free_cache.json").write_text('{"a": 1}', "utf-8")
            (data / "free_cache.json.bak").write_text('{"a": 0}', "utf-8")
            (data / "profile_features_cache.json").write_text('{"apps": {}}', "utf-8")
            cfg.set_data_dir(data)
            cfg.set_cache_dir("")
            self.assertEqual(_real(cfg.CACHE_DIR), _real(data / "cache"))
            self.assertEqual(_real(cfg.FREE_CACHE_FILE), _real(data / "cache" / "free_cache.json"))
            moved = cfg.move_cache_files(cfg.CACHE_DIR, [data])
            self.assertEqual(sorted(moved), ["free_cache.json", "profile_features_cache.json"])
            self.assertTrue((data / "cache" / "free_cache.json.bak").is_file())
            self.assertTrue((data / "config.json").is_file())     # settings stay where they are
            self.assertFalse((data / "free_cache.json").exists())
            self.assertEqual(cfg.move_cache_files(cfg.CACHE_DIR, [data]), [])

    def test_custom_folder_never_overwrites(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data, own = Path(tmp) / "data", Path(tmp) / "elsewhere"
            (data / "cache").mkdir(parents=True)
            own.mkdir()
            (data / "cache" / "steam_catalog.json").write_text('{"old": 1}', "utf-8")
            (own / "steam_catalog.json").write_text('{"new": 1}', "utf-8")
            (data / "cache" / "prices_cache.json").write_text("{}", "utf-8")
            cfg.set_data_dir(data)
            old = cfg.CACHE_DIR
            cfg.set_cache_dir(str(own))
            self.assertEqual(_real(cfg.CACHE_DIR), _real(own))
            moved = cfg.move_cache_files(cfg.CACHE_DIR, [old])
            self.assertEqual(moved, ["prices_cache.json"])
            self.assertEqual(json.loads((own / "steam_catalog.json").read_text("utf-8")), {"new": 1})
            # a new data folder keeps the custom cache folder
            cfg.set_data_dir(Path(tmp) / "other")
            self.assertEqual(_real(cfg.CACHE_DIR), _real(own))

    def test_system_and_relative_folders_are_refused(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            cfg.set_data_dir(data)
            system = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Temp") if sys.platform == "win32" else "/etc/caches"
            for bad in ("relative/cache", system, "\x00bad"):
                self.assertIsNone(cfg.check_cache_dir(bad), bad)
                cfg.set_cache_dir(bad)
                self.assertEqual(_real(cfg.CACHE_DIR), _real(data / "cache"))
                self.assertEqual(cfg._custom_cache_dir, "")
            home_dir = Path.home() / "SteamIdleCacheTest"
            self.assertEqual(cfg.check_cache_dir(str(home_dir)), Path(os.path.normcase(os.path.realpath(home_dir))))
            self.assertEqual(cfg.check_cache_dir("~/SteamIdleCacheTest"), Path(os.path.normcase(os.path.realpath(home_dir))))


if __name__ == "__main__":
    unittest.main()
