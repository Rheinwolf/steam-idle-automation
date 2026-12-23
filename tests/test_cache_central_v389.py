"""v3.8.9: caches + Steam catalog in ONE settings group, and the profile check that never
reached the rest of Steam (a 6-hour rule made every answer old before a ~2-day run was through)."""

import gc
import math
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_manager as cm
from steam_idle import config as cfg
from steam_idle import profile_features as pf
from steam_idle.config import Settings, load_settings, save_settings


class ProfileAgeFloor(unittest.TestCase):
    def test_short_rule_keeps_answers_a_week(self):
        week = 7 * 86400
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6), "profile_features_cache"), week)
        self.assertEqual(cm.max_age_for(cm.Rule("minutes", 5), "profile_features_cache"), week)
        self.assertEqual(cm.max_age_for(cm.Rule("days", 30), "profile_features_cache"), 30 * 86400)
        self.assertIsNone(cm.max_age_for(cm.Rule("auto"), "profile_features_cache"))
        self.assertEqual(cm.max_age_for(cm.Rule("never"), "profile_features_cache"), math.inf)
        self.assertEqual(cm.PROFILE_MIN_AGE_SECONDS, week)

    def test_other_caches_unchanged(self):
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6)), 6 * 3600)
        self.assertEqual(cm.max_age_for(cm.Rule("hours", 6), "prices_cache"), 6 * 3600)
        self.assertEqual(cm.interval_seconds("profile_features_cache", cm.Rule("hours", 6)), 7 * 86400)

    def test_six_hour_rule_no_longer_restarts_the_library(self):
        """Tobias' DB: 8,768 answers, none older than 12 h – the check kept starting over."""
        cache = pf.ProfileFeaturesCache(None)
        now = time.time()
        for appid in range(1, 101):
            cache.put(appid, pf.FULL, now=now - 8 * 3600)   # checked 8 hours ago
        cache.max_age = cm.max_age_for(cm.Rule("hours", 6), "profile_features_cache")
        todo, needed = pf.plan({a: 10 for a in range(1, 201)}, cache, now=now)
        self.assertEqual(needed, 200)
        self.assertEqual(todo, list(range(101, 201)))    # only the new ones, not the library again

    def test_on_demand_caches(self):
        self.assertIn("appdetails_cache", cm.ON_DEMAND)
        self.assertNotIn("steam_catalog", cm.ON_DEMAND)


class ScopeSettings(unittest.TestCase):
    def test_defaults_and_normalize(self):
        s = Settings()
        self.assertEqual(s.profile_scan_scope, "catalog")
        self.assertEqual(s.profile_page_delay, 2.0)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(profile_scan_scope="LIBRARY", profile_page_delay=0.1), path)
            back = load_settings(path)
            self.assertEqual(back.profile_scan_scope, "library")
            self.assertEqual(back.profile_page_delay, cfg.PROFILE_PAGE_DELAY_MIN)
            save_settings(Settings(profile_scan_scope="nonsense", profile_page_delay=999), path)
            back = load_settings(path)
            self.assertEqual(back.profile_scan_scope, "catalog")
            self.assertEqual(back.profile_page_delay, cfg.PROFILE_PAGE_DELAY_MAX)
            for raw, want in (("2,5", 2.5), ("abc", 2.0), (float("nan"), 2.0)):
                save_settings(Settings(profile_page_delay=raw), path)
                self.assertEqual(load_settings(path).profile_page_delay, want, raw)

    def test_page_delay_changes_estimate(self):
        self.assertLess(pf.remaining_seconds(100, 1.0), pf.remaining_seconds(100, 5.0))


class CentralGroup(unittest.TestCase):
    def setUp(self):
        # no real background work may outlive a test: a store-page scan or catalog download left
        # running slowed later Tk tests (savegame backups) past their 5-second wait
        from steam_idle.app import App
        for target, attr, value in ((App, "_maybe_start_catalog", lambda self: None),
                                    (pf, "scan", lambda *a, **k: pf.ScanProgress(1, 1, False))):
            patcher = mock.patch.object(target, attr, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_one_group_holds_everything(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import catalog
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger
        from steam_idle.library import Game

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", catalog_cache=True),
                              cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    grp = app._settings_groups["cache_group"]

                    def inside(widget) -> bool:
                        w = widget
                        while w is not None:
                            if w is grp:
                                return True
                            w = w.master
                        return False

                    # folder, catalog switch, profile restart and the stats table all sit in the one group
                    for w in (app.btn_catalog_update, app.btn_catalog_rebuild, app.btn_profile_rescan,
                              app._catalog_stats_tree, app._cache_tree):
                        self.assertTrue(inside(w), w)
                    for key in ("cache_dir", "catalog_cache", "catalog_prices", "profile_scan_scope",
                                "profile_page_delay", "cache_storage"):
                        self.assertIn(key, app.vars)
                    # each cache explains itself when selected
                    app._cache_tree.selection_set("appdetails_cache")
                    app._on_cache_select()
                    self.assertIn(app.t("cache_desc_appdetails_cache"), app._cache_desc_var.get())
                    # the stats are folded in and can be opened right there
                    app._catalog = catalog.SteamCatalog(None)
                    app._cache_stats_toggle()
                    root.update_idletasks()
                    self.assertTrue(app._catalog_stats_tree.get_children())

                    # second status line: the rest of Steam, not the own games
                    app.games = [Game(1, "Mine", achievements_total=10)]
                    cat = app._catalog
                    for appid in (1, 2, 3):
                        cat.apps[appid] = catalog.CatalogApp(name=f"A{appid}", achievements=5)
                    app._profile_statuses = {1: pf.FULL, 2: pf.LIMITED}
                    with mock.patch.object(App, "_start_profile_scan", lambda self: None):
                        text = app._profile_catalog_status_text()
                        self.assertIn("1", text)
                        self.assertIn("2", text)          # 1 of 2 (own game 1 not counted here)
                        app.vars["profile_scan_scope"].set(app._profile_scope_labels["library"])
                        app._on_profile_scan_option()
                    self.assertEqual(app.settings.profile_scan_scope, "library")
                    self.assertEqual(app._profile_catalog_status_text(), app.t("profile_catalog_off_scope"))
                    self.assertEqual(load_settings(cfg.CONFIG_FILE).profile_scan_scope, "library")
                    app.vars["profile_page_delay"].set("3,5")
                    with mock.patch.object(App, "_start_profile_scan", lambda self: None):
                        app._on_profile_scan_option()
                    self.assertEqual(app.settings.profile_page_delay, 3.5)
                finally:
                    app._profile_scan_stop = True
                    app._catalog_stop = True
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
                    # free the App's Tk variables HERE, in the main thread: left to the garbage
                    # collector, their __del__ can run in some later test's worker thread and hang it
                    del app
                    gc.collect()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)

    def test_library_scope_leaves_catalog_out(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import catalog
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger
        from steam_idle.library import Game

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", catalog_cache=True,
                                       profile_scan_scope="library"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                seen: list[dict] = []
                try:
                    app.games = [Game(1, "Mine", achievements_total=10)]
                    app._catalog = catalog.SteamCatalog(None)
                    app._catalog.apps[2] = catalog.CatalogApp(name="Other", achievements=5)
                    app._start_order._left.clear()     # v4.4.7: the start is over

                    def fake_plan(totals, cache, now=None):
                        seen.append(dict(totals))
                        return [], len(totals)

                    with mock.patch.object(pf, "plan", fake_plan), \
                            mock.patch.object(pf, "scan", lambda *a, **k: pf.ScanProgress(1, 1, False)):
                        app._start_profile_scan()
                        for _ in range(50):
                            if seen:
                                break
                            time.sleep(0.05)
                    self.assertEqual(seen, [{1: 10}])
                finally:
                    app._profile_scan_stop = True
                    app._catalog_stop = True
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
                    # free the App's Tk variables HERE, in the main thread: left to the garbage
                    # collector, their __del__ can run in some later test's worker thread and hang it
                    del app
                    gc.collect()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
