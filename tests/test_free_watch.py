import io
import json
import tempfile
import unittest
import urllib.parse
from pathlib import Path

from steam_idle import free_watch
from steam_idle.freepackages import ClaimedHistory, FreeItem, SkippedEntry


def _row(appid: int, name: str) -> str:
    return (f'<a href="https://store.steampowered.com/app/{appid}/" class="search_result_row ds_collapse_flag" data-ds-appid="{appid}">'
            f'<span class="title">{name}</span></a>')


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class FreeWatchTests(unittest.TestCase):
    def test_search_params_only_discounted_free_items(self):
        p = free_watch.giveaway_search_params()
        self.assertEqual(p["maxprice"], "free")
        self.assertEqual(p["specials"], "1")
        self.assertNotIn("category1", p)

    def test_find_giveaways_parses_and_stops(self):
        urls = []

        def opener(req, timeout=20):
            urls.append(req.full_url)
            html = _row(10, "Alpha") + _row(20, "Beta")
            return _Resp(json.dumps({"total_count": 2, "results_html": html}).encode())

        items = free_watch.find_giveaways(opener)
        self.assertEqual([i.appid for i in items], [10, 20])
        self.assertEqual(len(urls), 1)
        q = urllib.parse.parse_qs(urllib.parse.urlparse(urls[0]).query)
        self.assertEqual(q["specials"], ["1"])

    def test_select_new_skips_owned_claimed_and_skipped(self):
        hist = ClaimedHistory()
        hist.appids.add(2)
        hist.subids.add(33)
        skipped = FreeItem(appid=4, name="D")
        hist.skipped[skipped.key] = SkippedEntry(key=skipped.key, name="D", appid=4)
        items = [FreeItem(appid=1, name="A"), FreeItem(appid=2, name="B"),
                 FreeItem(appid=3, subid=33, name="C"), skipped, FreeItem(appid=5, name="E")]
        new = free_watch.select_new_giveaways(items, hist, owned_appids={5})
        self.assertEqual([i.appid for i in new], [1])

    def test_due_and_remember(self):
        st = free_watch.WatchState()
        self.assertFalse(st.is_due(0, now=1000.0))
        self.assertTrue(st.is_due(6, now=100_000.0))
        a, b = FreeItem(appid=1, name="A"), FreeItem(appid=2, name="B")
        fresh = st.remember([a, b], {a.key: "claimed"}, now=50_000.0)
        self.assertEqual(len(fresh), 2)
        self.assertFalse(st.is_due(6, now=50_000.0 + 3600))
        self.assertTrue(st.is_due(6, now=50_000.0 + 6 * 3600))
        self.assertEqual(st.next_check_at(6), 50_000.0 + 6 * 3600)
        self.assertEqual(st.remember([a], {}, now=60_000.0), [])
        self.assertEqual(st.history[-1]["result"], "claimed")

    def test_state_round_trip_and_bad_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "free_watch.json"
            self.assertEqual(free_watch.load_watch_state(path).last_check, 0.0)
            st = free_watch.WatchState(last_check=123.0, seen=["app:1"])
            free_watch.save_watch_state(st, path)
            back = free_watch.load_watch_state(path)
            self.assertEqual((back.last_check, back.seen), (123.0, ["app:1"]))
            path.write_text("{broken", encoding="utf-8")
            self.assertEqual(free_watch.load_watch_state(path).seen, [])

    def test_normalize_hours(self):
        self.assertEqual(free_watch.normalize_watch_hours("6"), 6)
        self.assertEqual(free_watch.normalize_watch_hours("-3"), 0)
        self.assertEqual(free_watch.normalize_watch_hours("999"), free_watch.WATCH_HOURS_MAX)
        self.assertEqual(free_watch.normalize_watch_hours("abc"), 0)


class FreeWatchAppTests(unittest.TestCase):
    def test_app_check_reports_without_login(self):
        import os
        import sys
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import tkinter as tk
        import time
        from unittest import mock
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       free_watch_hours=6), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                logged: list[str] = []
                try:
                    giveaways = [FreeItem(appid=7, name="Gift Game")]
                    with mock.patch.object(app_mod.free_watch, "find_giveaways", lambda *a, **k: giveaways), \
                            mock.patch.object(app, "_append", lambda m: logged.append(m)), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._run_free_watch(manual=True)
                        end = time.monotonic() + 5
                        while time.monotonic() < end and app._free_watch_busy:
                            root.update()
                            time.sleep(0.02)
                    self.assertFalse(app._free_watch_busy)
                    self.assertTrue(any("Gift Game" in m for m in logged), logged)
                    state = free_watch.load_watch_state(cfg.FREE_WATCH_FILE)
                    self.assertGreater(state.last_check, 0)
                    self.assertIn("app:7", state.seen)
                    self.assertFalse(state.is_due(6))
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
