"""v3.5.2: counting achievements like the Steam profile (profile_features.py)."""

import io
import json
import tempfile
import unittest
import urllib.error
from pathlib import Path

from steam_idle import cache_store  # noqa: E402
from steam_idle import profile_features as pf
from steam_idle.config import Settings, load_settings, save_settings


class _Resp(io.BytesIO):
    def __init__(self, body: str, url: str = "") -> None:
        super().__init__(body.encode("utf-8"))
        self._url = url

    def geturl(self) -> str:
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


LIMITED_PAGE = ('<div id="category_block"><img class="category_icon" src="x/ico_learning_about_game.png">'
                '<div class="label">Steam is learning about this game</div></div>')
FULL_PAGE = '<div class="apphub_AppName">X</div><div id="category_block">Single-player</div>'


class StatusRules(unittest.TestCase):
    def test_store_item(self):
        # v3.5.6: trading cards do not mean "counts" (Deuterium Wars has cards and is limited)
        self.assertIsNone(pf.status_from_store_item({"success": 1, "visible": True,
                                                     "categories": {"feature_categoryids": [22, 29]}}))
        self.assertIsNone(pf.status_from_store_item({"success": 1, "visible": True,
                                                     "categories": {"feature_categoryids": [22]}}))
        self.assertEqual(pf.status_from_store_item({"success": 2}), pf.UNKNOWN)
        self.assertEqual(pf.status_from_store_item({}), pf.UNKNOWN)

    def test_store_page_old_label(self):
        page = '<div class="label">Steam Trading Cards</div><div class="label">Profile Features Limited&nbsp;</div>'
        self.assertEqual(pf.parse_store_page(page, "https://store.steampowered.com/app/5/x", 5), pf.LIMITED)

    def test_store_page(self):
        self.assertEqual(pf.parse_store_page(LIMITED_PAGE, "https://store.steampowered.com/app/5/x", 5), pf.LIMITED)
        self.assertEqual(pf.parse_store_page(FULL_PAGE, "https://store.steampowered.com/app/5/x", 5), pf.FULL)
        self.assertEqual(pf.parse_store_page(FULL_PAGE, "https://store.steampowered.com/", 5), pf.UNKNOWN)
        self.assertEqual(pf.parse_store_page("", "", 5), pf.UNKNOWN)


class Counting(unittest.TestCase):
    def test_limited_games_left_out(self):
        rows = [(1, 10, 10), (2, 5, 20), (3, 50, 50), (4, 0, None), (5, 3, 3)]
        statuses = {1: pf.FULL, 2: pf.FULL, 3: pf.LIMITED, 5: pf.UNKNOWN}
        c = pf.steam_counts(rows, statuses)
        self.assertEqual((c.unlocked, c.total, c.perfect, c.games), (18, 33, 2, 3))
        self.assertEqual((c.limited, c.unknown, c.unchecked), (1, 1, 0))

    def test_unchecked_counted_even_over_100(self):
        # v3.5.6: "18+" has 5,000 achievements and is limited, so >100 decides nothing
        c = pf.steam_counts([(1, 4, 8), (2, 5000, 5000)], {})
        self.assertEqual(c.unchecked, 2)
        self.assertEqual((c.unlocked, c.perfect), (5004, 1))
        c = pf.steam_counts([(1, 4, 8), (2, 5000, 5000)], {1: pf.FULL, 2: pf.LIMITED})
        self.assertEqual((c.unlocked, c.limited, c.unchecked), (4, 1, 0))


class Scan(unittest.TestCase):
    def test_scan_uses_cheapest_source_and_caches(self):
        pages = []

        def opener(req, timeout=0):
            url = req.full_url
            if "GetItems" in url:
                return _Resp(json.dumps({"response": {"store_items": [
                    {"appid": 10, "id": 10, "success": 1, "visible": True,
                     "categories": {"feature_categoryids": [29]}},
                    {"appid": 11, "id": 11, "success": 1, "visible": True,
                     "categories": {"feature_categoryids": [22]}},
                    {"appid": 12, "id": 12, "success": 1, "visible": True},
                ]}}))
            pages.append(url)
            if "/app/11/" in url:
                return _Resp(LIMITED_PAGE, "https://store.steampowered.com/app/11/a")
            appid = url.split("/app/")[1].split("/")[0]
            return _Resp(FULL_PAGE, f"https://store.steampowered.com/app/{appid}/b")

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            cache = pf.ProfileFeaturesCache(path)
            totals = {9: 500, 10: 20, 11: 30, 12: 40, 13: None}
            prog = pf.scan(totals, cache, opener=opener, sleep=lambda s: None)
            self.assertEqual((prog.checked, prog.total, prog.running), (4, 4, False))
            # 9 is not in the GetItems answer (not on the store); cards (10) are no shortcut any more
            self.assertEqual(cache.statuses(), {9: pf.UNKNOWN, 10: pf.FULL, 11: pf.LIMITED, 12: pf.FULL})
            self.assertEqual(len(pages), 3)  # 10, 11 and 12 needed their store page
            again = pf.ProfileFeaturesCache(path)
            self.assertEqual(again.statuses(), cache.statuses())
            todo, needed = pf.plan(totals, again)
            self.assertEqual((todo, needed), ([], 4))

    def test_throttle_waits_and_retries(self):
        calls = {"n": 0}
        waits = []

        def opener(req, timeout=0):
            if "GetItems" in req.full_url:
                raise urllib.error.URLError("offline")
            calls["n"] += 1
            if calls["n"] == 1:
                raise urllib.error.HTTPError(req.full_url, 429, "busy", {}, None)
            return _Resp(LIMITED_PAGE, "https://store.steampowered.com/app/7/x")

        cache = pf.ProfileFeaturesCache(None)
        pf.scan({7: 12}, cache, opener=opener, sleep=waits.append)
        self.assertEqual(cache.peek(7), pf.LIMITED)
        self.assertIn(pf.THROTTLE_PAUSE_SECONDS, waits)

    def test_old_cache_forgets_counts_answers_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            path.write_text(json.dumps({"apps": {"1": {"status": "full", "checked_at": 1e12},
                                                 "2": {"status": "limited", "checked_at": 1e12},
                                                 "3": {"status": "unknown", "checked_at": 1e12}}}))
            cache = pf.ProfileFeaturesCache(path)
            self.assertEqual(cache.statuses(), {2: pf.LIMITED, 3: pf.UNKNOWN})
            cache.save()
            self.assertEqual(cache_store.load(path)["version"], pf.CACHE_VERSION)
            cache.put(4, pf.FULL)
            cache.save()
            self.assertEqual(pf.ProfileFeaturesCache(path).peek(4), pf.FULL)  # new answers stay

    def test_expired_entries_asked_again(self):
        cache = pf.ProfileFeaturesCache(None)
        cache.put(1, pf.LIMITED, now=0)
        cache.put(2, pf.FULL, now=0)
        now = 8 * 24 * 3600
        self.assertFalse(cache.is_fresh(1, now))
        self.assertTrue(cache.is_fresh(2, now))


class SettingsKeys(unittest.TestCase):
    def test_defaults_and_round_trip(self):
        s = Settings()
        self.assertTrue(s.ach_count_library)
        self.assertTrue(s.ach_count_steam)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            save_settings(Settings(ach_count_library=False, ach_count_steam=True), path)
            loaded = load_settings(path)
            self.assertFalse(loaded.ach_count_library)
            self.assertTrue(loaded.ach_count_steam)


if __name__ == "__main__":
    unittest.main()


class StartOver(unittest.TestCase):
    """v3.5.6: settings show how far the check is and can start it over (cache deleted)."""

    def test_delete_cache_removes_file_and_side_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            cache = pf.ProfileFeaturesCache(path)
            cache.put(10, pf.LIMITED)
            cache.save()
            (Path(tmp) / "profile_features_cache.json.bak").write_text("{}")
            (Path(tmp) / "profile_features_cache.json.123.abcd.tmp").write_text("{}")
            other = Path(tmp) / "config.json"
            other.write_text("{}")
            self.assertEqual(pf.delete_cache(path), 3)
            self.assertFalse(path.exists())
            self.assertEqual(sorted(p.name for p in Path(tmp).iterdir() if not p.name.startswith("steam_cache.db")),
                             ["config.json"])
            self.assertEqual(pf.ProfileFeaturesCache(path).statuses(), {})
            self.assertEqual(pf.delete_cache(path), 0)  # nothing there: no error

    def test_delete_cache_leaves_symlink_targets_alone(self):
        import os
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as outside:
            victim = Path(outside) / "keep.txt"
            victim.write_text("keep")
            path = Path(tmp) / "profile_features_cache.json"
            try:
                os.symlink(victim, Path(tmp) / "profile_features_cache.json.bak")
            except (OSError, NotImplementedError):
                self.skipTest("symlinks not available")
            pf.delete_cache(path)
            self.assertEqual(victim.read_text(), "keep")

    def test_detached_cache_never_writes_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile_features_cache.json"
            cache = pf.ProfileFeaturesCache(path)
            cache.put(10, pf.FULL)
            cache.detach()
            cache.put(11, pf.FULL)
            cache.save()
            self.assertFalse(path.exists())

    def test_summarize_and_eta(self):
        totals = {1: 500, 2: 20, 3: 20, 4: 20, 5: 0, 6: None}
        summ = pf.summarize(totals, {1: pf.FULL, 2: pf.LIMITED, 3: pf.UNKNOWN})
        self.assertEqual((summ.full, summ.limited, summ.unknown, summ.open), (1, 1, 1, 1))
        self.assertEqual((summ.checked, summ.total), (3, 4))
        self.assertEqual(pf.remaining_seconds(0), 0)
        self.assertAlmostEqual(pf.remaining_seconds(120), 300.0)

    def test_texts_in_both_languages(self):
        from steam_idle.i18n import Translator
        for lang in ("en", "de"):
            tr = Translator(lang)
            for key in ("ach_scan_restart_btn", "ach_scan_hint", "ach_scan_restart_confirm", "ach_scan_restart_title",
                        "ach_scan_status_off", "ach_scan_status_wait", "ach_scan_restart_log"):
                self.assertNotEqual(tr(key), key)
            self.assertIn("7", tr("ach_scan_status_running", done=7, total=9, minutes=1))
            self.assertIn("3", tr("ach_scan_status_done", total=3, full=1, limited=1, unknown=1))

    def test_settings_button_deletes_cache_and_restarts(self):
        import os
        import sys
        from unittest import mock
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.debug_log import get_logger
        from steam_idle.library import Game

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                # v3.6.2: own cache folder. The path is built from the temporary folder (not from
                # the environment the app read at import time) and checked against the app's.
                cache_file = Path(tmp) / cfg.CACHE_SUBDIR / "profile_features_cache.json"
                self.assertEqual(os.path.normcase(os.path.realpath(cfg.CACHE_DIR / "profile_features_cache.json")),
                                 os.path.normcase(os.path.realpath(cache_file)))  # Windows: case, short names
                old = pf.ProfileFeaturesCache(cache_file)
                old.put(1, pf.FULL)
                old.put(2, pf.LIMITED)
                old.put(3, pf.FULL)
                old.save()
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                started: list[int] = []
                try:
                    app.games = [Game(1, "Big", achievements_total=500), Game(2, "Small", achievements_total=20),
                                 Game(3, "Cards", achievements_total=30)]
                    app._profile_cache = pf.ProfileFeaturesCache(cache_file)
                    app._profile_statuses = app._profile_cache.statuses()
                    self.assertIn("3", app._profile_status_text())  # all three checked
                    with mock.patch.object(App, "_start_profile_scan", lambda self: started.append(1)), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: False):
                        app.on_restart_profile_scan()  # "No": nothing happens
                    self.assertTrue(cache_store.exists(cache_file))
                    self.assertEqual(started, [])
                    detached = app._profile_cache
                    gen = app._profile_scan_gen
                    with mock.patch.object(App, "_start_profile_scan", lambda self: started.append(1)), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True):
                        app.on_restart_profile_scan()
                    self.assertFalse(cache_store.exists(cache_file))
                    self.assertEqual(started, [1])
                    self.assertEqual(app._profile_statuses, {})
                    self.assertIsNone(app._profile_cache)
                    self.assertEqual(app._profile_scan_gen, gen + 1)
                    detached.put(9, pf.FULL)
                    detached.save()  # an old scan still running may not bring the file back
                    self.assertFalse(cache_store.exists(cache_file))
                    self.assertIn("0 of 3", app._profile_status_text())  # nothing known any more
                    app._profile_scan_running = True
                    self.assertIn("running", app._profile_status_text())
                    app._profile_scan_running = False
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)
