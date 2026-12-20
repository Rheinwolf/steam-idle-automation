"""v3.5.5: window memory (monitor, spot, size, maximized/fullscreen), close action and
the notification-area icon with its small overview."""

from __future__ import annotations

import ctypes
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import tray, tray_panel, window_memory as wm
from steam_idle.config import CLOSE_ACTIONS, Settings, load_settings
from steam_idle.i18n import TEXTS

PRIMARY = wm.Monitor(0, 0, 1920, 1080, work=(0, 0, 1920, 1040), primary=True, name=r"\\.\DISPLAY1")
LEFT = wm.Monitor(-2560, -200, 2560, 1440, name=r"\\.\DISPLAY2")


class GeometryTests(unittest.TestCase):
    def test_parse_and_format_round_trip_with_negative_positions(self) -> None:
        self.assertEqual(wm.parse_geometry("1200x800+-1900+40"), (-1900, 40, 1200, 800))
        self.assertEqual(wm.parse_geometry("1200x800+10+-5"), (10, -5, 1200, 800))
        self.assertEqual(wm.parse_geometry("1x1-5-6"), (-5, -6, 1, 1))
        self.assertIsNone(wm.parse_geometry("garbage"))
        self.assertEqual(wm.parse_geometry(wm.format_geometry(-1900, 40, 1200, 800)), (-1900, 40, 1200, 800))

    def test_same_spot_on_second_monitor_is_kept(self) -> None:
        saved = wm.WindowState(-2000, 100, 1200, 800, "zoomed", LEFT.name, [LEFT.x, LEFT.y, LEFT.w, LEFT.h])
        rect, mon, how = wm.restore_rect(saved, [PRIMARY, LEFT])
        self.assertEqual((rect, mon.name, how), ((-2000, 100, 1200, 800), LEFT.name, "same"))

    def test_missing_monitor_falls_back_to_primary_centered(self) -> None:
        saved = wm.WindowState(-2000, 100, 1200, 800, "normal", LEFT.name, [LEFT.x, LEFT.y, LEFT.w, LEFT.h])
        (x, y, w, h), mon, how = wm.restore_rect(saved, [PRIMARY])
        self.assertEqual((mon.name, how, w, h), (PRIMARY.name, "fallback", 1200, 800))
        self.assertTrue(0 <= x and x + w <= 1920 and 0 <= y and y + h <= 1040)

    def test_rearranged_monitor_keeps_relative_spot(self) -> None:
        moved = wm.Monitor(1920, 0, 2560, 1440, name=LEFT.name)
        saved = wm.WindowState(-2000, 100, 1200, 800, "normal", LEFT.name, [LEFT.x, LEFT.y, LEFT.w, LEFT.h])
        rect, mon, how = wm.restore_rect(saved, [PRIMARY, moved])
        self.assertEqual(how, "moved")
        self.assertEqual(rect[:2], (1920 + 560, 300))

    def test_too_big_window_shrinks_into_the_work_area(self) -> None:
        saved = wm.WindowState(100, 50, 4000, 3000, "normal")
        (x, y, w, h), _mon, _how = wm.restore_rect(saved, [PRIMARY])
        self.assertLessEqual(w, 1920)
        self.assertLessEqual(h, 1040)
        self.assertGreaterEqual(x, 0)

    def test_title_bar_must_stay_grabbable(self) -> None:
        # only the bottom edge would be visible -> not "same"
        saved = wm.WindowState(200, -780, 1200, 800, "normal")
        _rect, _mon, how = wm.restore_rect(saved, [PRIMARY])
        self.assertEqual(how, "fallback")

    def test_state_file_round_trip_and_bad_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "window_python.json"
            self.assertIsNone(wm.load(path))
            st = wm.WindowState(-1900, 40, 1200, 800, "fullscreen", "D2", [-2560, 0, 2560, 1440])
            self.assertTrue(wm.save(path, st))
            self.assertEqual(wm.load(path), st)
            self.assertFalse(wm.save(path, wm.WindowState(0, 0, 10, 10)))
            path.write_text('{"x": "a"}', encoding="utf-8")
            self.assertIsNone(wm.load(path))
        self.assertEqual(wm.WindowState.from_dict({"x": 1, "y": 2, "w": 900, "h": 700, "state": "weird"}).state,
                         "normal")

    def test_list_monitors_has_a_fallback(self) -> None:
        mons = wm.list_monitors(1600, 900)
        self.assertTrue(mons)
        if sys.platform != "win32":
            self.assertEqual((mons[0].w, mons[0].h, mons[0].primary), (1600, 900, True))


class TrayTests(unittest.TestCase):
    def test_notifyicondata_has_the_windows_x64_layout(self) -> None:
        size = ctypes.sizeof(tray.NOTIFYICONDATAW)
        if ctypes.sizeof(ctypes.c_wchar) == 2 and ctypes.sizeof(ctypes.c_void_p) == 8:
            self.assertEqual(size, 976)
        else:  # Linux: wchar_t is 4 bytes; the same layout with 2-byte chars is 976 bytes
            self.assertEqual(size - (128 + 256 + 64) * (ctypes.sizeof(ctypes.c_wchar) - 2), 976
                             if ctypes.sizeof(ctypes.c_void_p) == 8 else size)

    def test_texts_are_clipped_to_windows_limits(self) -> None:
        self.assertEqual(tray.clip("abc", 10), "abc")
        long = tray.clip("x" * 300, tray.TIP_MAX)
        self.assertEqual(len(long), tray.TIP_MAX)
        self.assertTrue(long.endswith("…"))
        self.assertEqual(tray.clip("a\x00b", 10), "ab")

    def test_menu_items(self) -> None:
        self.assertTrue(tray.MenuItem.sep().separator)
        info = tray.MenuItem.info("Playtime: running")
        self.assertFalse(info.enabled)
        self.assertEqual(info.action, "")

    def test_start_without_windows_reports_why(self) -> None:
        if tray.is_supported():
            self.skipTest("real Windows: covered by the smoke test below")
        icon = tray.TrayIcon("tip", None, lambda *a: None, lambda a: None)
        self.assertFalse(icon.start())
        self.assertIn("Windows", icon.error)
        icon.stop()

    @unittest.skipUnless(sys.platform == "win32", "Windows only")
    def test_windows_icon_starts_and_stops(self) -> None:  # pragma: no cover - Windows CI
        icon = tray.TrayIcon("Steam Idle Automation test", None, lambda *a: None, lambda a: None)
        icon.set_menu([tray.MenuItem("Open", "open", default=True)])
        icon.start()          # may fail on a desktop-less CI session, but must not hang or raise
        icon.set_tooltip("still here")
        icon.stop()
        self.assertFalse(icon.running)


STATUS = {
    "playtime": {"running": True, "standby": False, "done": 40, "total": 100, "progress": 0.4,
                 "active": 12, "slots": 30, "eta": "3 h 10 min"},
    "achievements": {"running": True, "standby": True, "unlocked": 250, "total": 1000,
                     "active": 0, "slots": 5, "eta": "–"},
    "free": {"running": False, "claimed": 3, "total": 12, "waiting": 9},
}


def t_en(key: str, **kw) -> str:
    return TEXTS["en"][key].format(**kw)


class PanelLogicTests(unittest.TestCase):
    def test_flyout_sits_above_the_mouse_inside_the_work_area(self) -> None:
        x, y = tray_panel.panel_position(1900, 1060, 380, 400, (0, 0, 1920, 1040))
        self.assertEqual((x, y), (1920 - 380 - tray_panel.MARGIN, 1040 - 400 - tray_panel.MARGIN))
        # taskbar at the top -> below the mouse
        x, y = tray_panel.panel_position(1900, 10, 380, 400, (0, 40, 1920, 1040))
        self.assertEqual(y, 24 if 24 >= 40 + tray_panel.MARGIN else 40 + tray_panel.MARGIN)
        # second monitor left of the primary one
        x, _y = tray_panel.panel_position(-10, 1400, 380, 400, (-2560, 0, 2560, 1400))
        self.assertLessEqual(x + 380, -tray_panel.MARGIN)

    def test_mode_cards_and_tooltip(self) -> None:
        cards = tray_panel.mode_lines(STATUS, t_en)
        self.assertEqual([c["state"] for c in cards], ["running", "standby", "off"])
        self.assertAlmostEqual(cards[0]["fraction"], 0.4)
        self.assertIn("40 / 100", cards[0]["detail"])
        self.assertIn("3 h 10 min", cards[0]["detail"])
        self.assertNotIn("left", cards[1]["detail"])       # no ETA "–"
        self.assertAlmostEqual(cards[1]["fraction"], 0.25)
        self.assertAlmostEqual(cards[2]["fraction"], 0.25)
        line = tray_panel.summary_line(STATUS, t_en)
        self.assertIn("40 %", line)
        self.assertIn("standby", line)
        self.assertEqual(tray_panel.summary_line({}, t_en), TEXTS["en"]["tray_all_off"])


class SettingsAndTextsTests(unittest.TestCase):
    def test_close_settings_are_normalized(self) -> None:
        import json
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"close_action": "explode", "minimize_to_tray": "yes",
                                        "remember_window": None}), encoding="utf-8")
            s = load_settings(path)
            self.assertEqual(s.close_action, "ask")
            self.assertFalse(s.minimize_to_tray)
            self.assertTrue(s.remember_window)
            for key in CLOSE_ACTIONS:
                path.write_text(json.dumps({"close_action": key}), encoding="utf-8")
                self.assertEqual(load_settings(path).close_action, key)

    def test_all_texts_exist_in_both_languages(self) -> None:
        keys = ["close_action_" + k for k in CLOSE_ACTIONS] + ["tray_state_running", "tray_state_standby",
                                                                "tray_state_off", "tray_hint_bubble"]
        for lang in ("en", "de"):
            for key in keys:
                self.assertIn(key, TEXTS[lang], f"{lang}:{key}")


class TrayGuiTests(unittest.TestCase):
    def setUp(self) -> None:
        if sys.platform != "win32" and not os.environ.get("DISPLAY"):
            self.skipTest("No display available for Tk smoke test")

    def test_flyout_shows_numbers_and_hides(self) -> None:
        import tkinter as tk
        root = tk.Tk()
        try:
            opened = []
            panel = tray_panel.TrayPanel(root, t_en, "Steam Idle Automation", lambda: STATUS,
                                         on_open=lambda: opened.append(1), on_quit=lambda: None)
            panel.show(1900, 1060, (0, 0, 1920, 1040))
            root.update()
            self.assertTrue(panel.visible)
            self.assertIn("40 / 100", panel._cards["playtime"]["detail"].cget("text"))
            self.assertEqual(panel._cards["free"]["state"].cget("text"), "off")
            panel._open()
            self.assertEqual(opened, [1])
            self.assertFalse(panel.visible)
            panel.destroy()
        finally:
            root.destroy()

    def test_app_restores_and_saves_its_window(self) -> None:
        import tkinter as tk
        import tkinter.messagebox as mb
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import save_settings

        orig = cfg.DATA_DIR
        quiet = [mock.patch.object(mb, name, lambda *a, **k: None)
                 for name in ("showerror", "showwarning", "showinfo", "askyesno", "askokcancel")]
        for p in quiet:
            p.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                cfg.set_data_dir(Path(tmp))
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__",
                                       close_action="quit"), cfg.CONFIG_FILE)
                wm.save(cfg.WINDOW_FILE, wm.WindowState(10, 10, 980, 660, "normal"))
                root = tk.Tk()
                apply_theme(root)
                app = App(root)
                for _ in range(20):
                    root.update()
                # Sizes sit between the app minimum (960x620) and the 1024x768 screen of the Windows CI runner,
                # where bigger windows are (correctly) clamped to the monitor.
                self.assertEqual(wm.parse_geometry(root.wm_geometry())[2:], (980, 660))
                root.geometry("970x640+20+20")
                for _ in range(20):
                    root.update()
                app.on_close(defer_destroy_ms=0)
                saved = wm.load(cfg.WINDOW_FILE)
                self.assertEqual((saved.w, saved.h), (970, 640))
                self.assertEqual(saved.state, "normal")
        finally:
            for p in quiet:
                p.stop()
            cfg.set_data_dir(orig)


if __name__ == "__main__":
    unittest.main()
