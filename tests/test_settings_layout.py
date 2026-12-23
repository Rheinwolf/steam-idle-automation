"""v3.4.8: the Settings tab spreads its groups over 1, 2 or 3 columns and wraps long rows."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle.app import SETTINGS_COLUMNS, settings_columns_for

ALL_GROUPS = {"group_account", "accounts_group", "group_run", "stop_group", "other_device_group",
              "schedule_group", "events_group", "tripwire_group", "morning_group", "rgb_group", "rank_group", "group_library", "group_extras", "pace_group", "share_group", "family_group", "editor_group",
              "folders_group", "cache_group", "store_pictures_group", "remote_group", "ai_group", "cli_group", "free_group_session", "free_group_pipeline",
              "security_group", "relay_group", "push_group", "phone_login_group"}


class SettingsColumnsTests(unittest.TestCase):
    def test_column_count_follows_width(self) -> None:
        self.assertEqual(settings_columns_for(1000), 1)
        self.assertEqual(settings_columns_for(1299), 1)
        self.assertEqual(settings_columns_for(1300), 2)
        self.assertEqual(settings_columns_for(1900), 2)
        self.assertEqual(settings_columns_for(2100), 3)
        self.assertEqual(settings_columns_for(2540), 3)  # 32" at 2560x1440, full screen

    def test_every_group_appears_exactly_once_per_layout(self) -> None:
        for n, columns in SETTINGS_COLUMNS.items():
            self.assertEqual(len(columns), n)
            keys = [key for col in columns for key in col]
            self.assertEqual(len(keys), len(set(keys)), f"duplicate group in {n}-column layout")
            self.assertEqual(set(keys), ALL_GROUPS, f"{n}-column layout")


class SettingsTabGuiTests(unittest.TestCase):
    def _run_app(self, width: int):
        import tkinter as tk
        from steam_idle.app import App, apply_theme

        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        root.geometry(f"{width}x1000+0+0")  # after App(): it restores its own window size
        app.tabs.select(app.settings_tab)
        import time
        end = time.monotonic() + 5
        while time.monotonic() < end and app._settings_canvas.winfo_width() < width * 0.8:
            root.update()
            time.sleep(0.02)
        end = time.monotonic() + 0.6
        while time.monotonic() < end:
            root.update()
            time.sleep(0.02)
        return root, app

    def test_wide_window_uses_three_columns_and_rows_fit(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")
        from steam_idle import config as cfg
        from steam_idle.config import Settings, save_settings

        import tkinter.messagebox as mb
        orig = cfg.DATA_DIR
        quiet = [mock.patch.object(mb, name, lambda *a, **k: None)
                 for name in ("showerror", "showwarning", "showinfo", "askyesno", "askokcancel")]
        for p in quiet:
            p.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                for width, want in ((2560, 3), (1600, 2), (1000, 1)):
                    root, app = self._run_app(width)
                    try:
                        scale = max(1.0, root.winfo_fpixels("1i") / 96.0)
                        self.assertEqual(app._settings_ncols, settings_columns_for(app._settings_canvas.winfo_width() / scale))
                        if root.winfo_screenwidth() >= width:
                            self.assertEqual(app._settings_ncols, want)
                        # No wrapped row sticks out of its group.
                        for frame, _items in app._settings_flow_rows():
                            group = frame.master
                            if frame.winfo_ismapped() and group.winfo_width() > 300:
                                self.assertLessEqual(frame.winfo_x() + frame.winfo_reqwidth(),
                                                     group.winfo_width() + 2, str(frame))
                    finally:
                        root.destroy()
        finally:
            for p in quiet:
                p.stop()
            cfg.set_data_dir(orig)


if __name__ == "__main__":
    unittest.main()
