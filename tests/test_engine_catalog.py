"""Steam catalog, profile check, cache rules and statistics of the windowed engine (no window, no network)."""
from __future__ import annotations

import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_manager as cm, cache_store, catalog, config as cfg, engine_catalog as ec
from steam_idle import profile_features as pf
from steam_idle.i18n import TEXTS, Translator
from steam_idle.library import Game


class FakeFree:
    scanning = claiming = False

    def __init__(self) -> None:
        self.calls: list[str] = []

    def __getattr__(self, name):
        def call(*args):
            self.calls.append(name)
            return [] if name == "known_apps" else True
        return call


class FakeEngine(ec.CatalogMixin):
    packages = SimpleNamespace(running=False, forget=lambda: None)
    market = SimpleNamespace(running=False, forget=lambda: None)
    market_history = SimpleNamespace(running=False)
    refresh_market_history = staticmethod(lambda _manual: "")
    by_hand = staticmethod(lambda _part: None)
    _holds = staticmethod(lambda _part: False)       # "Stop everything" was not pressed

    def __init__(self, settings: cfg.Settings) -> None:
        self.settings, self.t, self.free = settings, Translator("en"), FakeFree()
        self.games = [Game(10, "Own", 0, achievements_total=5), Game(11, "Plain", 0, achievements_total=0)]
        self.jobs, self.lines, self.events, self.tags = [], [], [], None
        self.reloaded = 0
        self._catalog_init()

    def log(self, text) -> None:
        self.lines.append(text)

    def post(self, fn) -> None:
        self.jobs.append(fn)

    def _emit(self, kind, data) -> None:
        self.events.append((kind, data))

    def reload_prices(self) -> None:
        self.reloaded += 1

    def until(self, check, seconds: float = 8.0) -> bool:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            while self.jobs:
                self.jobs.pop(0)()
            if check():
                return True
            time.sleep(0.01)
        return False


def fake_update(cat, _key, _sid, *, on_progress, should_stop, **_kw):
    for appid in (10, 20, 30):
        cat.merge_app(appid, f"App {appid}", 1)
        cat.set_count(appid, 3)
        app = cat.apps[appid]
        app.details_at, app.kind, app.dv, app.coming_soon = time.time(), 0, catalog.DETAILS_VERSION, False
        cat._touch(appid, app)
    cat.complete, cat.synced_at = True, time.time()
    on_progress(catalog.CatalogProgress(phase=catalog.PHASE_COUNTS, done=1, total=3))
    on_progress(catalog.CatalogProgress(phase=catalog.PHASE_DETAILS, done=1, total=3))
    cat.save()
    return catalog.CatalogProgress(phase=catalog.PHASE_DONE, apps=3, with_achievements=3, new_or_changed=3)


class CatalogTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        for name, value in (("CACHE_DIR", Path(tmp.name)), ("save_settings", mock.Mock())):
            patch = mock.patch.object(cfg, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        self.scanned: list[set[int]] = []

        def scan(totals, cache, *, on_progress, should_stop, page_delay):
            self.scanned.append(set(totals))
            for appid in totals:
                if not cache.is_fresh(appid):
                    cache.put(appid, pf.LIMITED if appid == 20 else pf.FULL)
            cache.save()
            return pf.ScanProgress(len(totals), len(totals), False)

        for target, value in ((catalog, ("update", fake_update)), (pf, ("scan", scan))):
            patch = mock.patch.object(target, *value)
            patch.start()
            self.addCleanup(patch.stop)
        self.s = cfg.Settings(api_key="A" * 32, steam_id="76561198000000001", catalog_cache=True)
        self.e = FakeEngine(self.s)
        self.addCleanup(self.e._catalog_shutdown)

    def idle(self) -> bool:
        e = self.e
        return self.e.until(lambda: not (e._cat_running or e._cat_loading or e._prof_running or e.jobs)
                            and not any(th.name in ("catalog", "profile-scan") for th in threading.enumerate()))

    def test_library_starts_catalog_and_check(self) -> None:
        e = self.e
        e._catalog_library()
        self.assertTrue(e.until(lambda: e.catalog is not None and e.catalog.complete and len(self.scanned) >= 2))
        self.assertTrue(self.idle())
        self.assertEqual(self.scanned[0], {10, 11})              # own games first …
        self.assertEqual(self.scanned[-1], {10, 11, 20, 30})     # … then the rest of Steam
        self.assertEqual(e.profile_statuses[20], pf.LIMITED)
        status = e.catalog_status()
        self.assertTrue(status.ready)
        self.assertIn("3", status.line)
        self.assertIn("catalog_changed", e.free.calls)
        self.assertTrue(any(kind == "catalog" for kind, _d in e.events))
        rows = dict(e.catalog_stats())
        self.assertEqual(rows[e.t("catalog_stats_apps")], "3")
        self.assertIn("(100.0 %)", rows[e.t("catalog_stats_with_ach")])
        self.scanned.clear()                                 # up to date: the next library asks nothing
        e._catalog_library()
        self.assertTrue(self.idle())
        self.assertEqual(len(self.scanned), 1)

    def test_scope_and_switches(self) -> None:
        e = self.e
        self.s.profile_scan_scope = "library"
        self.assertEqual(e.update_catalog(), "")
        self.assertTrue(e.until(lambda: self.scanned != []) and self.idle())
        self.assertEqual(self.scanned[-1], {10, 11})        # 11 has no achievements, its hours need the answer too
        self.assertEqual(e.catalog_status().rest_line, e.t("profile_catalog_off_scope"))
        self.s.profile_scan_scope = "catalog"
        e._catalog_options({"profile_scan_scope"})
        self.assertTrue(self.idle())
        self.assertEqual(self.scanned[-1], {10, 11, 20, 30})
        self.s.ach_count_steam = self.s.catalog_cache = False
        e._catalog_options({"ach_count_steam", "catalog_cache"})
        status = e.catalog_status()
        self.assertEqual((status.line, status.library_line, status.rest_line),
                         (e.t("catalog_status_off"), e.t("ach_scan_status_off"), ""))

    def test_needs_a_key(self) -> None:
        self.s.api_key = ""
        self.assertEqual(self.e.update_catalog(), self.e.t("catalog_need_key"))
        self.assertFalse(self.e._cat_running)

    def test_rebuild_while_running(self) -> None:
        e, go, started = self.e, threading.Event(), []

        def slow(cat, *args, **kw):
            started.append(cat)
            if len(started) == 1:
                go.wait(5)
            return fake_update(cat, *args, **kw)

        with mock.patch.object(catalog, "update", slow):
            e.update_catalog()
            self.assertTrue(e.until(lambda: started != []))
            e.update_catalog(rebuild=True)
            self.assertIsNone(started[0].path)            # the old run cannot write its state back
            go.set()
            self.assertTrue(e.until(lambda: len(started) == 2) and self.idle())
        self.assertIs(e.catalog, started[1])
        self.assertTrue((catalog.SteamCatalog(e.catalog_path())).complete)

    def test_live_changes_are_written(self) -> None:
        e = self.e
        path = e.catalog_path()
        cat = catalog.SteamCatalog(path)
        for appid in range(1, 60):
            cat.apps[appid] = catalog.CatalogApp(f"App {appid}", 1, 0, details_at=5.0, kind=0)
        cat.save(force=True)
        e.catalog = cat
        free = {"success": 1, "type": 0, "name": "New name", "is_free": True, "related_items": {"demo_appid": [900]}}
        e.take_live_apps({3: free, 4: {"success": 0}, 800: free, 801: {"success": 0}})
        self.assertIn("catalog_touched", e.free.calls)
        self.assertNotIn(801, cat.apps)                      # a tool the Store does not know
        self.assertTrue(e.until(lambda: not any(t.name == "catalog-live" for t in threading.enumerate())))
        cache_store.close_all()
        read = catalog.SteamCatalog(path)
        self.assertEqual((read.apps[3].name, read.apps[3].free, read.apps[4].kind, read.apps[5].name),
                         ("New name", True, catalog.KIND_NO_STORE, "App 5"))
        self.assertTrue({800, 900} <= set(read.apps))
        e._cat_running = True                                # an update is under way: wait for its end
        e.take_live_apps({5: {**free, "name": "Later"}})
        self.assertEqual(cat.apps[5].name, "App 5")
        e._cat_running = False
        e.catalog = cat
        e._catalog_done(e._cat_gen, catalog.CatalogProgress(phase=catalog.PHASE_DONE))
        self.assertEqual(cat.apps[5].name, "Later")
        self.s.catalog_cache = False
        e.take_live_apps({6: free})
        self.assertEqual(cat.apps[6].name, "App 6")

    def test_delete(self) -> None:
        e = self.e
        e.update_catalog()
        self.assertTrue(e.until(lambda: e.catalog is not None and e.catalog.complete) and self.idle())
        self.assertGreater(e.delete_caches(cm.CACHES), 0)
        self.assertEqual((e.catalog, e.profile_statuses), (None, {}))
        self.assertEqual(cache_store.info(cfg.CACHE_DIR), {})
        self.assertIn("cache_wiped", e.free.calls)

    def test_rules(self) -> None:
        e = self.e
        self.s.cache_refresh = {"prices_cache": {"unit": "hours", "every": 1}, "free_cache": {"unit": "days", "every": 1}}
        e._catalog_options({"cache_refresh"})
        self.assertGreater(e._refreshed_at("prices_cache"), 0)     # counted from now
        with mock.patch.object(e, "refresh_cache") as refresh:
            e._catalog_tick(100.0)       # the first look only starts the clock
            e._catalog_tick(161.0)
            refresh.assert_not_called()
            cache_store.set_meta(cfg.CACHE_DIR, cm.META_REFRESHED + "prices_cache", str(time.time() - 4000))
            e._catalog_tick(170.0)
            refresh.assert_not_called()  # once a minute
            e._catalog_tick(222.0)
            refresh.assert_called_once_with("prices_cache", manual=False)
        self.assertEqual(e.refresh_cache("prices_cache"), "")
        self.assertEqual(e.reloaded, 1)
        self.assertEqual(e.refresh_cache("free_cache"), "")
        self.assertIn("rewalk", e.free.calls)
        e.free.scanning = True
        self.assertEqual(e.refresh_cache("free_cache"), e.t("busy_free"))

    def test_texts_in_every_language(self) -> None:
        e = self.e
        view = SimpleNamespace(rows=[SimpleNamespace(appid=10, unlocked=2, total_achievements=5)], fraction=0.4,
                               done=0, counted=1, unlocked_total=2, achievements_total=5)
        e.catalog = catalog.SteamCatalog(None)
        fake_update(e.catalog, "", "", on_progress=lambda _p: None, should_stop=lambda: False)
        for lang in TEXTS:
            e.t = Translator(lang)
            for running in (False, True):
                e._cat_running = e._prof_running = running
                e._cat_prog = catalog.CatalogProgress(phase=catalog.PHASE_COUNTS, done=1, total=3)
                for line in (*vars(e.catalog_status()).values(), e.achievement_line(view)):
                    self.assertNotIn("{", str(line), lang)
            pot = e.achievement_potential(view.rows)
            self.assertGreater(len(e.potential_rows(pot)), 7)
        e._cat_running = e._prof_running = False
        self.assertEqual(ec.num(Translator("de"), 12345), "12.345")
        self.assertEqual(ec.num(Translator("en"), 12345), "12,345")


if __name__ == "__main__":
    unittest.main()
