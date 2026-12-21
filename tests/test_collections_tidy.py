"""Tests for the optional library tidy-up with Steam collections (checklist item D)."""

import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import cache_store  # noqa: E402
from steam_idle import collections_tidy as ct  # noqa: E402
from steam_idle.library import KIND_APP, KIND_FREE, Game  # noqa: E402

ACC = 12345678
STEAMID64_BASE = 76561197960265728


def user_entry(cid, name, added, ts=1700000000):
    key = ct.KEY_PREFIX + cid
    return [key, {"key": key, "timestamp": ts,
                  "value": json.dumps({"id": cid, "name": name, "added": added, "removed": []}),
                  "version": "12", "conflictResolutionMethod": "custom", "strMethodId": "union-collections"}]


def make_steam(root: Path) -> Path:
    steam = root / "Steam"
    folder = ct.cloud_dir(steam, ACC)
    folder.mkdir(parents=True)
    data = [
        ["user-collections.favorite", {"key": "user-collections.favorite", "timestamp": 1,
                                       "value": json.dumps({"id": "favorite", "added": [620]}), "version": "3"}],
        user_entry("uc-abcdefabcdef", "My RPGs", [440, 620]),
        ["user-collections.uc-gone", {"key": "user-collections.uc-gone", "timestamp": 2, "is_deleted": True,
                                      "version": "4"}],
        ["showcases-ish", {"key": "showcases-ish", "timestamp": 3, "value": "{}", "version": "1"}],
    ]
    (folder / ct.NS_FILE).write_text(json.dumps(data), encoding="utf-8")
    (folder / ct.NAMESPACES_FILE).write_text(json.dumps([[3, "0"], [1, "2779"], [4, "0"]]), encoding="utf-8")
    (folder / ct.MODIFIED_FILE).write_text("[]", encoding="utf-8")
    return steam


GAMES = [
    Game(10, "Never", 0),
    Game(20, "Short", 30),
    Game(30, "Mid", 300, achievements_total=5, achievements_unlocked=5),
    Game(40, "Long", 900, achievements_total=10, achievements_unlocked=8, achievements_protected=2),
    Game(50, "Free one", 0, kind=KIND_FREE),
    Game(60, "Free two", 0, kind=KIND_FREE),
    Game(70, "Tool", 0, kind=KIND_APP),
    Game(80, "Tool 2", 0, kind=KIND_APP),
]


class BuildTests(unittest.TestCase):
    def test_rules(self):
        cols = ct.build(GAMES, ["playtime", "kind", "done", "installed", "tag"], prefix="P ",
                        installed={10, 20, 999}, tags={10: "Action", 20: "Action", 30: "Puzzle"})
        by = {c.name: c.added for c in cols}
        self.assertEqual(by["P Action"], [10, 20])
        self.assertNotIn("P Puzzle", by)                    # single game: below min_size
        self.assertEqual(by["P pt_never"], [10, 50, 60])     # apps are left out of playtime
        self.assertNotIn("P pt_under1", by)
        self.assertEqual(by["P installed"], [10, 20])
        self.assertEqual(by["P kind_free"], [50, 60])
        self.assertEqual(by["P kind_app"], [70, 80])
        self.assertEqual(by["P done"], [30, 40])             # protected achievements count as done
        self.assertTrue(all(c.own and ct.is_own(c.cid) for c in cols))
        self.assertEqual(ct.own_id("abc"), "uc-siaa9993e3647")  # same id as the Flutter app

    def test_labels_and_stable_ids(self):
        a = ct.build(GAMES, ["kind"], labels=lambda k: {"kind_free": "Gratis", "kind_app": "Tools"}[k])
        b = ct.build(GAMES, ["kind"], labels=lambda k: {"kind_free": "Gratis", "kind_app": "Tools"}[k])
        self.assertEqual([c.name for c in a], ["SIA · Gratis", "SIA · Tools"])
        self.assertEqual([c.cid for c in a], [c.cid for c in b])

    def test_normalize(self):
        self.assertEqual(ct.normalize_rules(["done", "x", "tag"]), ["tag", "done"])
        self.assertEqual(ct.normalize_rules("tag"), [])
        self.assertEqual(ct.normalize_prefix(None), ct.DEFAULT_PREFIX)
        self.assertEqual(len(ct.normalize_prefix("x" * 99)), 40)


class FileTests(unittest.TestCase):
    def test_read_plan_apply_keeps_user_collections(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            folder = ct.cloud_dir(steam, ACC)
            existing = ct.read_collections(folder)
            self.assertEqual(sorted(c.cid for c in existing), ["favorite", "uc-abcdefabcdef"])
            self.assertFalse(any(c.own for c in existing))
            wanted = ct.build(GAMES, ["kind"])
            p = ct.plan(existing, wanted)
            self.assertEqual(p.delete, [])
            self.assertEqual(ct.apply(folder, p, now=1800000000), (2, 0))
            after = ct.read_collections(folder)
            mine = {c.cid: c for c in after if not c.own}
            self.assertEqual(mine["uc-abcdefabcdef"].added, [440, 620])
            own = [c for c in after if c.own]
            self.assertEqual(sorted(c.name for c in own), ["SIA · kind_app", "SIA · kind_free"])
            raw = json.loads((folder / ct.NS_FILE).read_text(encoding="utf-8"))
            entry = dict(raw)[ct.KEY_PREFIX + own[0].cid]
            self.assertEqual(entry["version"], "2779")
            self.assertEqual(entry["timestamp"], 1800000000)
            self.assertEqual(entry["strMethodId"], "union-collections")
            modified = json.loads((folder / ct.MODIFIED_FILE).read_text())
            self.assertEqual(sorted(modified), sorted(ct.KEY_PREFIX + c.cid for c in own))
            # untouched entries stay byte-for-byte the same objects
            self.assertIn(["showcases-ish", {"key": "showcases-ish", "timestamp": 3, "value": "{}", "version": "1"}],
                          raw)

            # a second run without "kind" removes only the app's own collections
            p2 = ct.plan(after, ct.build(GAMES, ["playtime"]))
            self.assertEqual(sorted(p2.delete), sorted(c.cid for c in own))
            ct.apply(folder, p2)
            again = ct.read_collections(folder)
            self.assertIn("uc-abcdefabcdef", {c.cid for c in again})
            self.assertNotIn(own[0].cid, {c.cid for c in again})

    def test_apply_never_deletes_foreign_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = ct.cloud_dir(make_steam(Path(tmp)), ACC)
            self.assertEqual(ct.apply(folder, ct.Plan([], ["uc-abcdefabcdef", "favorite"])), (0, 2))
            self.assertEqual(sorted(c.cid for c in ct.read_collections(folder)), ["favorite", "uc-abcdefabcdef"])

    def test_apply_refuses_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                ct.apply(Path(tmp), ct.Plan([], []))

    def test_backup_and_restore(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = ct.cloud_dir(make_steam(Path(tmp)), ACC)
            data = Path(tmp) / "data"
            original = (folder / ct.NS_FILE).read_bytes()
            b1 = ct.backup(folder, data, now=1800000000)
            b2 = ct.backup(folder, data, now=1800000000)
            self.assertNotEqual(b1, b2)
            self.assertEqual(len(ct.list_backups(data)), 2)
            ct.apply(folder, ct.plan([], ct.build(GAMES, ["kind"])))
            self.assertNotEqual((folder / ct.NS_FILE).read_bytes(), original)
            self.assertEqual(ct.restore(b1, folder), 3)
            self.assertEqual((folder / ct.NS_FILE).read_bytes(), original)


class FakeResp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class TagTests(unittest.TestCase):
    def test_main_tags_with_cache(self):
        calls = []

        def opener(req, timeout=0):
            url = req.full_url
            calls.append(url)
            if "GetTagList" in url:
                return FakeResp(json.dumps({"response": {"tags": [{"tagid": 19, "name": "Action"},
                                                                  {"tagid": 9, "name": "Strategie"}]}}).encode())
            return FakeResp(json.dumps({"response": {"store_items": [
                {"appid": 10, "tagids": [19, 9]}, {"appid": 20, "tagids": [9]}, {"appid": 30}]}}).encode())

        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            got = ct.main_tags([10, 20, 30], data, "german", opener=opener, sleep=lambda s: None, now=1000)
            self.assertEqual(got, {10: "Action", 20: "Strategie"})
            n = len(calls)
            again = ct.main_tags([10, 20, 30], data, "german", opener=opener, sleep=lambda s: None, now=2000)
            self.assertEqual(again, got)
            self.assertEqual(len(calls), n)                    # all cached, incl. "no tag" for 30

    def test_network_error_is_not_cached(self):
        def broken(req, timeout=0):
            raise OSError("offline")

        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(ct.main_tags([10], Path(tmp), "english", opener=broken, sleep=lambda s: None), {})
            cache = cache_store.load(Path(tmp) / ct.TAGS_CACHE)
            self.assertEqual(cache["apps"], {})


class CollectionsWindowTests(unittest.TestCase):
    def test_window_previews_and_writes(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import time
        import tkinter as tk
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, load_settings, save_settings
        from steam_idle.debug_log import get_logger

        orig_data_dir = cfg.DATA_DIR
        dlog = get_logger()
        orig_level, orig_path = dlog.level, dlog.path
        try:
            with tempfile.TemporaryDirectory() as tmp:
                steam = make_steam(Path(tmp))
                folder = ct.cloud_dir(steam, ACC)
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       steam_id=str(STEAMID64_BASE + ACC), collections_rules=["kind"]),
                              cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                app.games = list(GAMES)
                try:
                    with mock.patch("steam_idle.library.find_steam_folder", lambda *a, **k: steam), \
                            mock.patch("steam_idle.cleanup.steam_is_running", lambda: False), \
                            mock.patch("steam_idle.cleanup.installed_appids", lambda s: set()), \
                            mock.patch.object(app_mod.messagebox, "askyesno", lambda *a, **k: True), \
                            mock.patch.object(app_mod.messagebox, "showinfo", lambda *a, **k: None), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_collections()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        root.update()
                        tree = win._sia["tree"]
                        rows = [tree.item(i, "values") for i in tree.get_children()]
                        states = sorted(r[2] for r in rows)
                        self.assertEqual(states.count(app.t("coll_state_new")), 2)
                        self.assertEqual(states.count(app.t("coll_state_user")), 2)
                        win._sia["write"]()
                        own = [c for c in ct.read_collections(folder) if c.own]
                        self.assertEqual(sorted(c.name for c in own),
                                         sorted("SIA · " + app.t(k) for k in ("coll_kind_free", "coll_kind_app")))
                        self.assertEqual(len(ct.list_backups(cfg.DATA_DIR)), 1)
                        self.assertEqual(load_settings(cfg.CONFIG_FILE).collections_rules, ["kind"])
                        win._sia["remove"]()
                        self.assertFalse(any(c.own for c in ct.read_collections(folder)))
                        self.assertIn("uc-abcdefabcdef", {c.cid for c in ct.read_collections(folder)})
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)
        _ = time


if __name__ == "__main__":
    unittest.main()
