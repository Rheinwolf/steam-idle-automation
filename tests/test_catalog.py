"""v3.6.2: whole Steam catalog cache + caches in a folder of their own."""

from __future__ import annotations

import gc
import io
import json
import os
import sys
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import cache_store, catalog, config as cfg  # noqa: E402

KEY = "A" * 32
SID = "76561198000000000"


class FakeSteam:
    """Answers GetAppList (two pages) and GetTopAchievementsForGames from dicts."""

    def __init__(self, apps: list[dict], counts: dict[int, int], page: int = 2,
                 items: Optional[dict[int, dict]] = None) -> None:
        self.apps, self.counts, self.page = apps, counts, page
        self.items = items or {}
        self.calls: list[str] = []

    def __call__(self, req, timeout=0):
        url = req.full_url
        self.calls.append(url)
        query = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        if url.startswith(catalog.STORE_ITEMS_URL):
            ids = [i["appid"] for i in json.loads(query["input_json"])["ids"]]
            rows = [dict(self.items[a], appid=a, success=1) if a in self.items else {"success": 15} for a in ids]
            return _Resp(json.dumps({"response": {"store_items": rows}}).encode())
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
            self.assertEqual(list(cache_store.load(path)["apps"]), ["10", "20", "620", "877360"])
            calm = catalog.load_gently(path)                  # same content on a background thread
            self.assertEqual((calm.apps, calm.complete), (again.apps, True))
            self.assertTrue(gc.isenabled())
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


ITEMS = {
    10: {"type": 0, "best_purchase_option": {"packageid": 7, "final_price_in_cents": "819", "discount_pct": 0}},
    20: {"type": 0, "is_free": True, "related_items": {"demo_appid": [21]}},
    21: {"type": 1, "is_free": True, "name": "TFC Demo", "related_items": {"parent_appid": 20}},
    620: {"type": 0, "categories": {"feature_categoryids": [22, 29]},
          "best_purchase_option": {"packageid": 7877, "final_price_in_cents": "0", "discount_pct": 100}},
    877360: {"type": 4, "categories": {"feature_categoryids": [22]}, "related_items": {"parent_appid": 620},
             "best_purchase_option": {"packageid": 9, "final_price_in_cents": "0", "discount_pct": 0}},
}


class StoreDetailsTests(unittest.TestCase):
    """v3.6.3: kind, price, base game, demos, achievements / cards from GetItems."""

    def _run(self, tmp: str):
        path = Path(tmp) / catalog.FILE_NAME
        cat = catalog.SteamCatalog(path)
        steam = FakeSteam(APPS, COUNTS, items=ITEMS)
        prog = catalog.update(cat, KEY, SID, opener=steam, sleep=lambda s: None, now=10000.0)
        return path, cat, steam, prog

    def test_details_demos_and_fewer_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path, cat, steam, prog = self._run(tmp)
            self.assertEqual(prog.error, "")
            self.assertIn(21, cat.apps)                        # demo found through its game
            self.assertEqual(cat.apps[21].kind_name, "demo")
            self.assertEqual(cat.apps[21].parent, 20)
            self.assertEqual(cat.apps[877360].kind_name, "dlc")
            self.assertTrue(cat.apps[620].cards)
            # v3.7.1: counts come BEFORE the store details; the demo the details found (21)
            # has no achievements in the store and is not counted afterwards
            count_calls = [u for u in steam.calls if u.startswith(catalog.TOP_ACHIEVEMENTS_URL)]
            self.assertEqual(len(count_calls), 1)
            first_details = next(i for i, u in enumerate(steam.calls) if u.startswith(catalog.STORE_ITEMS_URL))
            self.assertLess(steam.calls.index(count_calls[0]), first_details)
            self.assertNotIn("appids%5B4%5D", count_calls[0])
            self.assertEqual(cat.achievement_totals(), {620: 51, 877360: 5000})
            self.assertEqual(cat.profile_candidates(), {620: 51, 877360: 5000})
            again = catalog.SteamCatalog(path)
            self.assertEqual(again.apps[620].package, 7877)
            self.assertEqual(again.apps[21].kind, 1)
            self.assertNotIn("price", cache_store.load(path)["apps"]["20"])
            self.assertFalse(again.needs_details(now=10000.0 + 3600))
            self.assertEqual(len(again.needs_details(now=10000.0 + catalog.DETAILS_TTL_SECONDS + 1)), 5)

    def test_app_info_free_candidates_and_stats(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            _path, cat, _steam, _prog = self._run(tmp)
            info = cat.app_info(877360, now=10000.0)
            self.assertEqual((info.type, info.parent, info.parent_name, info.price_final), ("dlc", 620, "Portal 2", 0))
            self.assertIsNone(cat.app_info(877360, now=10000.0 + catalog.DETAILS_FRESH_FOR_FREE + 1))
            self.assertEqual(cat.app_info(10, now=10000.0).price_final, 819)
            games_dlc = {catalog.FREE_KINDS["games"], catalog.FREE_KINDS["dlc"]}
            found = catalog.free_candidates(cat, games_dlc, now=10000.0)
            self.assertEqual([a for a, _p, _n in found], [20, 620, 877360])
            self.assertEqual(found[1][1], 7877)                # package of the 0 € offer
            self.assertEqual([a for a, _p, _n in catalog.free_candidates(
                cat, games_dlc, only_cards=True, now=10000.0)], [620])
            st = catalog.stats(cat, owned={10, 620})
            self.assertEqual(st.apps, 5)
            self.assertEqual(st.by_kind["game"], 3)
            self.assertEqual(st.giveaways, 1)
            self.assertEqual(st.free_now, 4)
            self.assertEqual(st.achievements_total, 5051)
            self.assertEqual((st.owned, st.owned_with_achievements), (2, 1))

    def test_appdetails_cache_asks_the_catalog(self) -> None:
        from steam_idle.store_userdata import AppDetailsCache, AppInfo
        with tempfile.TemporaryDirectory() as tmp:
            _path, cat, _steam, _prog = self._run(tmp)
            cache = AppDetailsCache(None)
            cache.put(877360, AppInfo(ok=True, type="dlc", parent=0, checked_at=5000.0, price_final=999))
            cache.put(55, AppInfo(ok=True, type="game", checked_at=time.time()))
            cache.fallback = lambda aid: cat.app_info(aid, now=10000.0)
            self.assertEqual(cache.get(877360, now=10000.0).price_final, 0)   # catalog is newer
            self.assertEqual(cache.get(55).type, "game")                      # unknown to the catalog
            cache.fallback = lambda aid: 1 / 0                                  # broken catalog: own answer
            self.assertEqual(cache.get(55).type, "game")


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

    def test_cache_database_moves_with_its_log(self) -> None:
        """v3.7.4: steam_cache.db moves with -wal/-shm; data written before is still there."""
        with tempfile.TemporaryDirectory() as tmp:
            data, own = Path(tmp) / "data", Path(tmp) / "elsewhere"
            (data / "cache").mkdir(parents=True)
            own.mkdir()
            cfg.set_data_dir(data)
            old = cfg.CACHE_DIR
            cache_store.save(old / "steam_catalog.json", {"apps": {"10": {"n": "CS"}}})
            cfg.set_cache_dir(str(own))
            moved = cfg.move_cache_files(cfg.CACHE_DIR, [old])
            self.assertEqual(moved, ["steam_cache.db"])
            self.assertFalse(cache_store.db_path(old).exists())
            self.assertEqual(cache_store.load(own / "steam_catalog.json"), {"apps": {"10": {"n": "CS"}}})
            cache_store.close_all()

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


class CountsFirstTests(unittest.TestCase):
    """v3.7.1: the Steam-profile check no longer waits for the store details of every app."""

    def test_429_on_details_keeps_counts_and_slows_down(self) -> None:
        class Throttling(FakeSteam):
            def __call__(self, req, timeout=0):
                if req.full_url.startswith(catalog.STORE_ITEMS_URL):
                    self.calls.append(req.full_url)
                    import urllib.error
                    raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {}, None)
                return super().__call__(req, timeout)

        with tempfile.TemporaryDirectory() as tmp:
            cat = catalog.SteamCatalog(Path(tmp) / catalog.FILE_NAME)
            steam = Throttling(APPS, COUNTS, items=ITEMS)
            waits: list[float] = []
            prog = catalog.update(cat, KEY, SID, opener=steam, sleep=waits.append, now=10000.0)
            self.assertEqual(cat.achievement_totals(), {620: 51, 877360: 5000})   # counted anyway
            self.assertEqual(prog.error, catalog.ERR_NETWORK)
            details = [u for u in steam.calls if u.startswith(catalog.STORE_ITEMS_URL)]
            self.assertEqual(len(details), catalog.DETAILS_MAX_FAILURES)
            self.assertEqual([w for w in waits if w >= 60][:3], [60.0, 120.0, 180.0])   # slows down minute by minute
            self.assertLessEqual(max(waits), 300.0)

    def test_profile_candidates_take_store_achievements_without_count(self) -> None:
        cat = catalog.SteamCatalog(None)
        cat.apps[1] = catalog.CatalogApp("counted", 1, 12)
        cat.apps[2] = catalog.CatalogApp("store says yes", 1, None, store_ach=True, details_at=5.0, kind=0)
        cat.apps[3] = catalog.CatalogApp("store says no", 1, None, store_ach=False, details_at=5.0, kind=0)
        cat.apps[4] = catalog.CatalogApp("not asked yet", 1, None)
        cat.apps[5] = catalog.CatalogApp("none", 1, 0)
        self.assertEqual(cat.profile_candidates(), {1: 12, 2: 1})

    def test_unreleased_free_apps_stay_out_of_free_packages(self) -> None:
        """v3.8.8: Steam calls thousands of "Coming soon" games free – nothing to add yet.

        Tobias' list grew from ~24,700 to ~29,400: 4,648 catalog apps, all free to play,
        no package, unreleased. Free apps from before v3.8.8 (release unknown) wait too.
        """
        cat = catalog.SteamCatalog(None)
        cat.set_details(1, {"success": 1, "type": 0, "is_free": True,
                            "release": {"is_coming_soon": True}}, 1000.0)
        cat.set_details(2, {"success": 1, "type": 0, "is_free": True,
                            "release": {"is_coming_soon": False, "steam_release_date": 1}}, 1000.0)
        cat.apps[3] = catalog.CatalogApp("pre-3.8.8", kind=0, free=True, details_at=1000.0)
        self.assertTrue(cat.apps[1].coming_soon)
        self.assertFalse(cat.apps[2].coming_soon)
        self.assertIsNone(cat.apps[3].coming_soon)
        found = catalog.free_candidates(cat, {0}, now=1000.0)
        self.assertEqual([a for a, _p, _n in found], [2])
        self.assertEqual(catalog.stats(cat).free_now, 2)       # unreleased is not "free now"
        self.assertEqual(cat.needs_details(now=1000.0), [3])    # unknown release is asked again
        row = catalog._app_to_json(cat.apps[1])
        self.assertIs(row["soon"], True)
        self.assertTrue(catalog._app_from_json(row).coming_soon)
        self.assertNotIn("soon", catalog._app_to_json(cat.apps[3]))
        cat.set_details(1, {"success": 1, "type": 0, "is_free": True,
                            "release": {"is_coming_soon": False}}, 2000.0)   # it came out
        self.assertEqual([a for a, _p, _n in catalog.free_candidates(cat, {0}, now=2000.0)], [1, 2])

    def test_store_details_ask_for_the_release(self) -> None:
        steam = FakeSteam([], {}, items={5: {"type": 0}})
        catalog.fetch_store_items([5], steam)
        query = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(steam.calls[0]).query))
        self.assertTrue(json.loads(query["input_json"])["data_request"]["include_release"])

    def test_needs_details_never_asked_first_then_oldest(self) -> None:
        cat = catalog.SteamCatalog(None)
        cat.apps[9] = catalog.CatalogApp("old", details_at=100.0)
        cat.apps[5] = catalog.CatalogApp("older", details_at=50.0)
        cat.apps[7] = catalog.CatalogApp("never")
        cat.apps[3] = catalog.CatalogApp("fresh", details_at=catalog.DETAILS_TTL_SECONDS + 900.0)
        self.assertEqual(cat.needs_details(now=catalog.DETAILS_TTL_SECONDS + 1000.0), [7, 5, 9])
