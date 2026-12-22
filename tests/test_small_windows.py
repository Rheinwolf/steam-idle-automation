"""v4.1.3: in the smallest window every button, the status line and the list stay visible (classic window)."""
from __future__ import annotations

import os
import sys
import tempfile
import time
import tkinter.messagebox as mb
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg
from steam_idle.config import Settings, save_settings


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "no display")
class SmallWindowTest(unittest.TestCase):
    def setUp(self) -> None:
        for name in ("showerror", "showwarning", "showinfo", "askyesno", "askokcancel"):
            patch = mock.patch.object(mb, name, lambda *a, **k: None)
            patch.start()
            self.addCleanup(patch.stop)
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", language="fr"), cfg.CONFIG_FILE)
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        self.root = tk.Tk()
        self.addCleanup(self.root.destroy)
        apply_theme(self.root)
        self.app = App(self.root)
        self.size(1040, 750)

    def size(self, w: int, h: int) -> None:
        self.root.geometry(f"{w}x{h}+0+0")
        self.pump(0.6)

    def pump(self, seconds: float) -> None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.root.update()
            time.sleep(0.01)

    def buttons(self, frame) -> list:
        out = []
        for child in frame.winfo_children():
            if child.winfo_class() == "TButton" and child.winfo_manager():
                out.append(child)
            out += self.buttons(child)
        return out

    def assert_whole(self, frame) -> None:
        found = self.buttons(frame)
        self.assertTrue(found)
        for b in found:
            self.assertTrue(b.winfo_viewable(), f"hidden: {b.cget('text')}")
            self.assertGreaterEqual(b.winfo_width() + 2, b.winfo_reqwidth(), f"cut: {b.cget('text')}")

    def test_overview_and_status_line(self) -> None:
        self.assert_whole(self.app.lib_actions)
        lines = [w for w in self.root.winfo_children() if w.winfo_class() == "TLabel"]
        self.assertTrue(any(w.winfo_viewable() for w in lines), "the status line is outside the window")

    def test_filter_folds_so_that_the_list_stays(self) -> None:
        app = self.app
        app._set_view_mode("free")
        self.pump(0.8)
        self.assertIsNotNone(app._free_filter_hidden)
        self.assertTrue(app.free_table.winfo_viewable())
        self.assertGreater(app.free_table.winfo_height(), 60)
        self.assert_whole(app.free_actions)
        app._fold_free_filter(False, by_hand=True)      # the user wants to see it: it stays open
        self.size(1040, 740)
        self.assertIsNone(app._free_filter_hidden)

    def test_buttons_of_the_import_window(self) -> None:
        self.app.on_free_import_dialog()
        self.pump(0.5)
        win = [w for w in self.root.winfo_children() if w.winfo_class() == "Toplevel"][-1]
        self.assertGreaterEqual(len(self.buttons(win)), 3)
        self.assert_whole(win)


if __name__ == "__main__":
    unittest.main()
