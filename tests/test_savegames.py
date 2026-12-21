"""Tests for the savegame manager (checklist item A)."""

import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import savegames as sg  # noqa: E402

ACC = 12345678


def make_steam(root: Path) -> Path:
    steam = root / "Steam"
    remote = steam / "userdata" / str(ACC) / "620" / "remote"
    (remote / "sub").mkdir(parents=True)
    (remote / "save1.dat").write_text("level 3")
    (remote / "sub" / "slot.bin").write_bytes(b"\x00\x01")
    # Steam's own folders and empty saves are ignored
    (steam / "userdata" / str(ACC) / "760" / "remote").mkdir(parents=True)
    (steam / "userdata" / str(ACC) / "760" / "remote" / "x.jpg").write_text("x")
    (steam / "userdata" / str(ACC) / "440" / "remote").mkdir(parents=True)
    (steam / "userdata" / str(ACC) / "config").mkdir(parents=True)
    return steam


class SavegameTests(unittest.TestCase):
    def test_account_id(self):
        self.assertEqual(sg.account_id("76561197960265728"), 0)
        self.assertEqual(sg.account_id(str(sg.STEAMID64_BASE + ACC)), ACC)
        self.assertEqual(sg.account_id(str(ACC)), ACC)
        self.assertEqual(sg.account_id("abc"), 0)

    def test_scan_lists_only_games_with_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            saves = sg.scan(steam, names=lambda a: {620: "Portal 2"}.get(a, f"App {a}"))
            self.assertEqual([(s.appid, s.files, s.name) for s in saves], [(620, 2, "Portal 2")])
            self.assertEqual(saves[0].account, ACC)
            self.assertEqual(sg.scan(steam, account=999), [])
            self.assertEqual(sg.scan(None), [])

    def test_backup_and_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            dest = Path(tmp) / "backups"
            save = sg.scan(steam)[0]
            b = sg.backup(save, dest, now=1_700_000_000)
            self.assertTrue(b.path.is_file())
            self.assertEqual(b.path.parent.name, "620")
            with zipfile.ZipFile(b.path) as zf:
                names = set(zf.namelist())
                meta = json.loads(zf.read(sg.MANIFEST))
            self.assertEqual(names, {"remote/save1.dat", "remote/sub/slot.bin", sg.MANIFEST})
            self.assertEqual(meta["appid"], 620)
            listed = sg.list_backups(dest)
            self.assertEqual(len(listed), 1)
            self.assertEqual((listed[0].files, listed[0].tag), (2, sg.TAG_MANUAL))

    def test_prune_keeps_newest_and_safety_backups(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            dest = Path(tmp) / "backups"
            save = sg.scan(steam)[0]
            sg.backup(save, dest, tag=sg.TAG_BEFORE_RESTORE, keep=0, now=1_600_000_000)
            for i in range(4):
                sg.backup(save, dest, keep=2, now=1_700_000_000 + i * 60)
            left = sg.list_backups(dest, 620)
            manual = [b for b in left if b.tag == sg.TAG_MANUAL]
            self.assertEqual(len(manual), 2)
            self.assertEqual(manual[0].created, 1_700_000_180)
            self.assertEqual(sum(b.tag == sg.TAG_BEFORE_RESTORE for b in left), 1)

    def test_restore_makes_safety_backup_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            dest = Path(tmp) / "backups"
            save = sg.scan(steam)[0]
            old = sg.backup(save, dest, now=1_700_000_000)
            (save.path / "save1.dat").write_text("level 9")
            (save.path / "new.dat").write_text("extra")
            res = sg.restore(old, save.path, dest, account=ACC, now=1_700_000_500)
            self.assertTrue(res.ok)
            self.assertEqual(res.files, 2)
            self.assertEqual((save.path / "save1.dat").read_text(), "level 3")
            self.assertTrue((save.path / "new.dat").exists())       # unknown files are left alone
            safety = sg.read_backup(res.safety_backup)
            self.assertEqual(safety.tag, sg.TAG_BEFORE_RESTORE)
            with zipfile.ZipFile(res.safety_backup) as zf:
                self.assertEqual(zf.read("remote/save1.dat"), b"level 9")

    def test_restore_into_new_pc_creates_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam = make_steam(Path(tmp))
            dest = Path(tmp) / "backups"
            b = sg.backup(sg.scan(steam)[0], dest)
            target = sg.target_for(Path(tmp) / "OtherSteam", ACC, 620)
            res = sg.restore(b, target, dest)
            self.assertTrue(res.ok)
            self.assertIsNone(res.safety_backup)
            self.assertEqual((target / "sub" / "slot.bin").read_bytes(), b"\x00\x01")

    def test_restore_refuses_unsafe_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            evil = Path(tmp) / "evil.zip"
            with zipfile.ZipFile(evil, "w") as zf:
                zf.writestr("remote/../../escape.txt", "x")
                zf.writestr(sg.MANIFEST, json.dumps({"appid": 620, "created": 1}))
            item = sg.read_backup(evil)
            target = Path(tmp) / "t" / "remote"
            res = sg.restore(item, target, Path(tmp) / "b")
            self.assertFalse(res.ok)
            self.assertFalse((Path(tmp) / "escape.txt").exists())

    def test_read_backup_rejects_foreign_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            other = Path(tmp) / "other.zip"
            with zipfile.ZipFile(other, "w") as zf:
                zf.writestr("readme.txt", "hi")
            self.assertIsNone(sg.read_backup(other))
            self.assertIsNone(sg.read_backup(Path(tmp) / "missing.zip"))

    def test_i18n_keys_do_not_clash(self):
        from steam_idle import i18n
        for lang in ("en", "de"):
            table = i18n.TEXTS[lang]
            self.assertNotIn("💾", table["storage_open"])      # data-folder "Open" button stays short
            self.assertIn("💾", table["storage_win_open"])
            self.assertIn("save_title", table)

    def test_i18n_has_no_duplicate_keys(self):
        import ast
        tree = ast.parse((ROOT / "src" / "steam_idle" / "i18n.py").read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Dict) and len(node.keys) > 50:
                keys = [k.value for k in node.keys if isinstance(k, ast.Constant)]
                dupes = sorted({k for k in keys if keys.count(k) > 1})
                self.assertEqual(dupes, [], f"duplicate i18n keys: {dupes}")

    def test_find_index_picks_game_with_most_files(self):
        saves = [sg.SaveSet(1, 10, None, files=1), sg.SaveSet(1, 20, None, files=2),
                 sg.SaveSet(2, 20, None, files=5)]
        self.assertEqual(sg.find_index(saves, 20), 2)
        self.assertEqual(sg.find_index(saves, 10), 0)
        self.assertIsNone(sg.find_index(saves, 30))
        self.assertIsNone(sg.find_index([], 10))

    def test_normalize_keep(self):
        self.assertEqual(sg.normalize_keep("3"), 3)
        self.assertEqual(sg.normalize_keep("-1"), 0)
        self.assertEqual(sg.normalize_keep("x"), sg.DEFAULT_KEEP)


class SavegameWindowTests(unittest.TestCase):
    def test_window_lists_saves_and_backs_up(self):
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        import time
        import tkinter as tk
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
                steam = make_steam(Path(tmp))
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       steam_id=str(sg.STEAMID64_BASE + ACC)), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    with mock.patch("steam_idle.library.find_steam_folder", lambda *a, **k: steam), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                            mock.patch.object(app_mod.ludusavi.Manifest, "update", lambda *a, **k: None):
                        # no 18 MB Ludusavi download in a test (it ran into the 5 s wait on Windows CI)
                        app._open_savegames()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        trees, buttons = [], {}

                        def walk(w):
                            for c in w.winfo_children():
                                if c.winfo_class() == "Treeview":
                                    trees.append(c)
                                if c.winfo_class() == "TButton":
                                    buttons[str(c.cget("text"))] = c
                                walk(c)
                        walk(win)

                        def pump(cond):
                            end = time.monotonic() + 5
                            while time.monotonic() < end and not cond():
                                root.update()
                                time.sleep(0.02)
                            root.update()
                        pump(lambda: trees[0].get_children())
                        self.assertEqual(len(trees[0].get_children()), 1)
                        buttons[app.t("save_backup_all")].invoke()
                        pump(lambda: trees[1].get_children())
                        self.assertEqual(len(trees[1].get_children()), 1)
                        self.assertEqual(len(sg.list_backups(cfg.DATA_DIR / "savegames")), 1)
                        win.destroy()
                        # v3.9.0: right-click "Edit save…" in the game list selects the game and opens the editor
                        opened = []
                        with mock.patch.object(app, "_open_save_editor", lambda parent, save=None, **k: opened.append(save)):
                            app._open_savegames(focus_appid=620, edit=True)
                            pump(lambda: opened)
                            self.assertEqual([s.appid for s in opened], [620])
                            app._open_savegames(focus_appid=999999, edit=True)
                            root.update()
                            time.sleep(0.3)
                            pump(lambda: False)
                            self.assertEqual(len(opened), 1)
                        for w in root.winfo_children():
                            if isinstance(w, tk.Toplevel):
                                w.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
