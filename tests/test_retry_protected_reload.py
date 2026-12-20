"""v3.3.7: "Retry protected" for achievements, a real "Reload" for Free Packages (caches and
automatic skips go, added titles and manual skips stay), and row
highlights that go away when you click somewhere else.
"""

import importlib.util
import os
import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.config import Settings  # noqa: E402
from steam_idle.freepackages import (SKIP_CAT_BASE_GAME, SKIP_CAT_MANUAL, SKIP_CAT_PAID,  # noqa: E402
                                     ClaimedHistory, SkippedEntry, load_claimed, save_claimed)
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import (ROW_CHECKED, ROW_OPEN, build_achievement_view,  # noqa: E402
                                 checked_appids, count_achievement_tabs, without_protected)
from steam_idle.scheduler import select_achievement_games  # noqa: E402

HAS_TK = importlib.util.find_spec("tkinter") is not None

# 10 achievements: 7 unlocked + 3 protected = everything a client can reach is done.
PROTECTED = Game(appid=10, name="Protected Game", has_stats=True,
                 achievements_unlocked=7, achievements_total=10, achievements_protected=3)
OPEN = Game(appid=20, name="Open Game", has_stats=True, achievements_unlocked=1, achievements_total=10)


class RetryProtectedTests(unittest.TestCase):
    def test_protected_title_sits_in_checked_tab(self) -> None:
        view = build_achievement_view([PROTECTED, OPEN], Settings(), set())
        states = {r.appid: r.state for r in view.rows}
        self.assertEqual(states[10], ROW_CHECKED)
        self.assertEqual(checked_appids(view.rows), [10])
        self.assertEqual(count_achievement_tabs(view.rows)["checked"], 1)

    def test_without_protected_sends_title_back_to_open(self) -> None:
        games = without_protected([PROTECTED, OPEN], [10])
        view = build_achievement_view(games, Settings(), set())
        self.assertEqual({r.appid: r.state for r in view.rows}[10], ROW_OPEN)
        self.assertEqual(checked_appids(view.rows), [])

    def test_retried_title_is_picked_by_the_run(self) -> None:
        sel = select_achievement_games([PROTECTED, OPEN], set(), Settings())
        self.assertNotIn(10, [g.appid for g in sel.todo])
        sel = select_achievement_games(without_protected([PROTECTED, OPEN], {10}), set(), Settings())
        self.assertIn(10, [g.appid for g in sel.todo])

    def test_checked_by_done_list_also_counts(self) -> None:
        # Run finished, nothing protected reported, achievements still open -> "checked" via done list.
        view = build_achievement_view([OPEN], Settings(), {20})
        self.assertEqual(checked_appids(view.rows), [20])

    def test_without_protected_keeps_others_and_none(self) -> None:
        self.assertIsNone(without_protected(None, [10]))
        games = [PROTECTED, OPEN]
        self.assertIs(without_protected(games, []), games)
        out = without_protected(games, [20])
        self.assertIs(out[0], PROTECTED)          # untouched: not asked for
        self.assertEqual(out[0].achievements_protected, 3)


@unittest.skipUnless(HAS_TK, "tkinter not installed")
class GamesPropertyTests(unittest.TestCase):
    def test_library_reload_keeps_the_retry(self) -> None:
        from steam_idle.app import App
        app = App.__new__(App)
        app._ach_protected_retry = frozenset({10})
        app.games = [PROTECTED, OPEN]          # e.g. a fresh library load with protected counts
        self.assertEqual(app.games[0].achievements_protected, 0)
        self.assertEqual(app.games[1], OPEN)


@unittest.skipUnless(HAS_TK, "tkinter not installed")
class FreeReloadTests(unittest.TestCase):
    def test_reload_wipes_caches_but_keeps_history(self) -> None:
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            free_cache = data / "free_cache.json"
            details = data / "appdetails_cache.json"
            history = data / "claimed_free.json"
            for p in (free_cache, details):
                p.write_text(json.dumps({"x": 1}), encoding="utf-8")
            hist = ClaimedHistory(appids={1})
            hist.skipped["paid"] = SkippedEntry(key="paid", name="BF6", appid=5, category=SKIP_CAT_PAID)
            hist.skipped["base"] = SkippedEntry(key="base", name="DLC", appid=6, category=SKIP_CAT_BASE_GAME)
            hist.skipped["mine"] = SkippedEntry(key="mine", name="Meh", appid=7, category=SKIP_CAT_MANUAL)
            save_claimed(hist, history)
            old = (cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg.CLAIMED_FREE_FILE)
            cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg.CLAIMED_FREE_FILE = data, data, free_cache, history
            try:
                fake = SimpleNamespace(
                    _free_cache=object(), _appdetails_cache=object(), _store_userdata=object(),
                    _free_lock=threading.Lock(), _free_catalog_items=[1, 2, 3],
                    _free_item_states={"a": "error"}, _free_total_matches=67081,
                    _free_scan_complete=True, _free_last_open_count=12,
                    _claimed_lock=threading.Lock(),
                )
                calls = []
                fake._invalidate_owned_cache = lambda include_steam=True: calls.append("owned")
                removed = app_mod.App._wipe_free_caches(fake)
            finally:
                cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg.CLAIMED_FREE_FILE = old
            self.assertEqual(removed, 2)
            self.assertFalse(free_cache.exists())
            self.assertFalse(details.exists())
            after = load_claimed(history)
            self.assertEqual(after.appids, {1})            # added titles stay
            self.assertEqual(set(after.skipped), {"mine"})  # only your own manual skip stays
            self.assertEqual(fake._free_skips_dropped, 2)
            self.assertEqual(fake._free_total_matches, 0)   # counter starts at 0 again
            self.assertEqual(fake._free_catalog_items, [])
            self.assertEqual(fake._free_item_states, {})
            self.assertFalse(fake._free_scan_complete)
            self.assertIsNone(fake._appdetails_cache)
            self.assertIsNone(fake._store_userdata)
            self.assertEqual(fake._free_cache.searches, {})
            self.assertEqual(calls, ["owned"])


@unittest.skipUnless(HAS_TK, "tkinter not installed")
@unittest.skipUnless(HAS_TK, "tkinter not installed")
class FreeReloadOptionTests(unittest.TestCase):
    """The reload dialog's choices: keep the search cache, or also reset your own skips."""

    def _run(self, **choice):
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        data = Path(tmp.name)
        free_cache, details, history = data / "free_cache.json", data / "appdetails_cache.json", data / "claimed_free.json"
        for p in (free_cache, details):
            p.write_text("{}", encoding="utf-8")
        hist = ClaimedHistory()
        hist.skipped["paid"] = SkippedEntry(key="paid", name="BF6", appid=5, category=SKIP_CAT_PAID)
        hist.skipped["mine"] = SkippedEntry(key="mine", name="Meh", appid=7, category=SKIP_CAT_MANUAL)
        save_claimed(hist, history)
        old = (cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg.CLAIMED_FREE_FILE)
        cfg.DATA_DIR, cfg.CACHE_DIR, cfg.FREE_CACHE_FILE, cfg.CLAIMED_FREE_FILE = data, data, free_cache, history
        self.addCleanup(lambda: setattr(cfg, "DATA_DIR", old[0]) or setattr(cfg, "FREE_CACHE_FILE", old[1])
                        or setattr(cfg, "CLAIMED_FREE_FILE", old[2]))
        fake = SimpleNamespace(_free_cache="keep", _appdetails_cache="keep", _store_userdata=None,
                               _free_lock=threading.Lock(), _claimed_lock=threading.Lock(),
                               _free_catalog_items=[], _free_item_states={}, _free_total_matches=0,
                               _free_scan_complete=True, _free_last_open_count=0,
                               _manual_skip_overlay={"mine": None},
                               _invalidate_owned_cache=lambda include_steam=True: None)
        removed = app_mod.App._wipe_free_caches(fake, **choice)
        return fake, removed, free_cache, details, set(load_claimed(history).skipped)

    def test_only_skips_keeps_both_caches(self) -> None:
        fake, removed, free_cache, details, skipped = self._run(search=False, details=False)
        self.assertEqual(removed, 0)
        self.assertTrue(free_cache.exists() and details.exists())
        self.assertEqual(fake._free_cache, "keep")
        self.assertEqual(skipped, {"mine"})

    def test_manual_skips_too(self) -> None:
        fake, _removed, _f, _d, skipped = self._run(manual_skips=True)
        self.assertEqual(skipped, set())
        self.assertEqual(fake._free_skips_dropped, 2)
        self.assertEqual(fake._manual_skip_overlay, {})

    def test_nothing_about_skips(self) -> None:
        fake, removed, _f, _d, skipped = self._run(auto_skips=False)
        self.assertEqual(removed, 2)
        self.assertEqual(skipped, {"paid", "mine"})
        self.assertEqual(fake._free_skips_dropped, 0)


@unittest.skipUnless(sys.platform == "win32" or os.environ.get("DISPLAY"), "needs a display")
class OutsideClickTests(unittest.TestCase):
    def test_widget_inside_walks_the_master_chain(self) -> None:
        from steam_idle.virtual_table import widget_inside
        frame = SimpleNamespace(master=None)
        tree = SimpleNamespace(master=frame)
        other = SimpleNamespace(master=None)
        self.assertTrue(widget_inside(tree, frame))
        self.assertTrue(widget_inside(frame, frame))
        self.assertFalse(widget_inside(other, frame))

    def test_click_outside_clears_highlight(self) -> None:
        import tkinter as tk
        from steam_idle import virtual_table as vt
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        try:
            table = vt.VirtualTable(root, [("name", "Name", 100, "w", True)])
            table.frame.pack()
            table.set_data(["a", "b"], lambda i, x: ((x,), ()), key_fn=lambda x: x)
            button = tk.Button(root, text="above")
            button.pack()
            root.update()
            table.select_index(1)
            self.assertIsNotNone(table.selected_item())
            vt._on_global_click(SimpleNamespace(widget=table.tree))   # click inside: stays
            self.assertIsNotNone(table.selected_item())
            menu = tk.Menu(root, tearoff=0)
            vt._on_global_click(SimpleNamespace(widget=menu))         # context menu entry: stays
            self.assertIsNotNone(table.selected_item())
            vt._on_global_click(SimpleNamespace(widget=button))       # click elsewhere: gone
            self.assertIsNone(table.selected_item())
            self.assertEqual(table.tree.selection(), ())
        finally:
            root.destroy()


if __name__ == "__main__":
    unittest.main()
