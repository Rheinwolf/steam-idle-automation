"""Tests for installation and disk space (checklist item H)."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import storage as st  # noqa: E402

MANIFEST = '''"AppState"
{
\t"appid"\t\t"620"
\t"name"\t\t"Portal 2"
\t"StateFlags"\t\t"4"
\t"installdir"\t\t"Portal 2"
\t"LastUpdated"\t\t"1700000000"
\t"LastPlayed"\t\t"1710000000"
\t"SizeOnDisk"\t\t"13000000000"
}
'''


def make_library(root: Path, second: Path) -> None:
    sa = root / "steamapps"
    (sa / "common" / "Portal 2").mkdir(parents=True)
    (sa / "appmanifest_620.acf").write_text(MANIFEST, encoding="utf-8")
    (sa / "appmanifest_10.acf").write_text(MANIFEST.replace('"620"', '"10"').replace("Portal 2", "CS")
                                            .replace('"4"', '"6"'), encoding="utf-8")
    for rel, size in (("shadercache/620/a.bin", 100), ("shadercache/999/b.bin", 300),
                      ("workshop/content/888/x.vpk", 50), ("downloading/10/part", 70),
                      ("downloading/777/part", 20), ("temp/555/t", 5)):
        p = sa / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"x" * size)
    (sa / "libraryfolders.vdf").write_text(f'"libraryfolders"\n{{\n "1"\n {{\n  "path" "{second.as_posix()}"\n }}\n}}\n',
                                           encoding="utf-8")
    (second / "steamapps").mkdir(parents=True)


class StorageTests(unittest.TestCase):
    def test_parse_manifest(self):
        app = st.parse_manifest(MANIFEST, Path("/lib"))
        self.assertEqual((app.appid, app.name, app.size, app.last_played), (620, "Portal 2", 13_000_000_000, 1710000000))
        self.assertFalse(app.updating)
        self.assertIsNone(st.parse_manifest('"AppState" {}', Path("/lib")))

    def test_scan_finds_apps_and_orphans_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            steam, second = Path(tmp) / "Steam", Path(tmp) / "Lib2"
            steam.mkdir()
            second.mkdir()
            make_library(steam, second)
            rep = st.scan(steam, disk_usage=lambda p: (1000, 400, 600))
            self.assertEqual(len(rep.folders), 2)
            self.assertEqual(rep.folders[0].free, 600)
            self.assertEqual({a.appid for a in rep.apps}, {620, 10})
            found = {(l.kind, l.appid, l.size) for l in rep.leftovers}
            # shadercache of the installed 620 stays, the download of the updating app 10 stays
            self.assertEqual(found, {("shadercache", 999, 300), ("workshop", 888, 50),
                                     ("downloading", 777, 20), ("temp", 555, 5)})
            self.assertEqual(rep.leftovers[0].appid, 999)  # biggest first
            self.assertEqual(rep.leftover_size, 375)

    def test_safe_leftover_paths(self):
        lib = Path("/games/Steam")
        self.assertTrue(st.is_safe_leftover(lib / "steamapps" / "shadercache" / "1", lib))
        self.assertTrue(st.is_safe_leftover(lib / "steamapps" / "workshop" / "content" / "2", lib))
        self.assertFalse(st.is_safe_leftover(lib / "steamapps" / "common" / "Portal 2", lib))
        self.assertFalse(st.is_safe_leftover(lib / "steamapps" / "shadercache", lib))
        self.assertFalse(st.is_safe_leftover(Path("/etc/1"), lib))

    def test_windows_trash_uses_recycle_bin(self):
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            return subprocess.CompletedProcess(cmd, 0, "", "")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "it's"
            target.mkdir()
            ok, _ = st.move_to_trash(target, platform="win32", run=run)
        self.assertTrue(ok)
        self.assertIn("SendToRecycleBin", calls[0][-1])
        self.assertIn("it''s", calls[0][-1])        # quote escaped for PowerShell

    def test_linux_trash_moves_with_info(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "shadercache" / "999"
            target.mkdir(parents=True)
            (target / "f").write_text("x")
            with mock.patch.dict(os.environ, {"XDG_DATA_HOME": str(Path(tmp) / "share")}):
                ok, where = st.move_to_trash(target, platform="linux")
            self.assertTrue(ok)
            self.assertFalse(target.exists())
            self.assertTrue((Path(where) / "f").exists())
            self.assertTrue((Path(tmp) / "share" / "Trash" / "info" / "999.trashinfo").exists())

    def test_human_size(self):
        self.assertEqual(st.human_size(512), "512 B")
        self.assertEqual(st.human_size(13_000_000_000), "12.1 GB")


class StorageWindowTests(unittest.TestCase):
    def test_window_lists_apps_and_leftovers(self):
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
                steam, second = Path(tmp) / "Steam", Path(tmp) / "Lib2"
                steam.mkdir()
                second.mkdir()
                make_library(steam, second)
                (steam / "steam.sh").write_text("")
                cfg.set_data_dir(Path(tmp) / "data")
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.withdraw()
                apply_theme(root)
                app = App(root)
                try:
                    with mock.patch("steam_idle.library.find_steam_folder", lambda *a, **k: steam), \
                            mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None):
                        app._open_storage()
                        win = [w for w in root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
                        trees = []

                        def walk(w):
                            for c in w.winfo_children():
                                if c.winfo_class() == "Treeview":
                                    trees.append(c)
                                walk(c)
                        walk(win)
                        end = time.monotonic() + 5
                        while time.monotonic() < end and not trees[1].get_children():
                            root.update()
                            time.sleep(0.02)
                        root.update()
                        self.assertEqual(len(trees[0].get_children()), 2)
                        self.assertEqual(len(trees[1].get_children()), 4)
                        win.destroy()
                finally:
                    app._dlog.remove_listener(app._on_dlog_entry)
                    root.destroy()
        finally:
            cfg.set_data_dir(orig_data_dir)
            dlog.configure(path=orig_path, level=orig_level)


if __name__ == "__main__":
    unittest.main()
