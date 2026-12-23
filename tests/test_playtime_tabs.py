"""v4.5.4: the Playtime list has the tabs All / Open / Done / Skipped, and they follow the run live."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg  # noqa: E402
from steam_idle.config import Settings, save_settings  # noqa: E402
from steam_idle.library import KIND_GAME, Game  # noqa: E402
from steam_idle.progress import (ACH_TAB_ALL, ACH_TAB_CHECKED, ACH_TAB_DONE, ACH_TAB_OPEN,  # noqa: E402
                                 ACH_TAB_SKIPPED, PT_TABS, Row, achievement_tab_of, build_view,
                                 count_achievement_tabs)

HAVE_SCREEN = sys.platform in ("win32", "darwin") or bool(os.environ.get("DISPLAY"))
try:
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

GAMES = [Game(10, "Almost", playtime_minutes=9 * 60), Game(20, "Fresh", playtime_minutes=60),
         Game(30, "Finished", playtime_minutes=20 * 60), Game(40, "Shut out", playtime_minutes=60)]


def _settings() -> Settings:
    return Settings(skip_above_hours=10, excluded=[40], language="en", debug_log_level="off",
                    steam_path="__nonexistent__")


class TabTests(unittest.TestCase):
    def test_every_playtime_row_has_a_tab(self) -> None:
        rows = build_view(GAMES, _settings(), set(), None).rows
        self.assertTrue(all(achievement_tab_of(r.state) in PT_TABS for r in rows))
        counts = count_achievement_tabs(rows)
        self.assertEqual([counts[t] for t in PT_TABS], [4, 2, 1, 1])


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicWindowTests(unittest.TestCase):
    def setUp(self) -> None:
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(_settings(), cfg.CONFIG_FILE)
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        root.withdraw()
        apply_theme(root)
        self.app = App(root)
        self.addCleanup(self.app._finish_destroy)
        self.app.games = list(GAMES)
        self.app.done = set()
        self.app._set_view_mode("playtime")
        self.app._render()

    def shown(self) -> list[int]:
        return [int(row[0]) for row in self.app.lib_vtable._all_items]

    def label(self, tab: str) -> str:
        return str(self.app._pt_tab_buttons[tab].cget("text"))

    def test_tabs_follow_run_order_and_view(self) -> None:
        app = self.app
        self.assertEqual(self.shown(), [10, 20, 30, 40])
        app._pt_tab_buttons[ACH_TAB_OPEN].invoke()
        self.assertEqual(self.shown(), [10, 20])
        self.assertEqual(self.label(ACH_TAB_OPEN), "● " + app.t("ach_tab_open", n=2))
        app.settings.playtime_order = "most_left"               # another order keeps the tab
        app._render()
        self.assertEqual(self.shown(), [20, 10])
        app.session_hours[10] = 10.2                            # the run finishes a game: it leaves by itself
        app._render()
        self.assertEqual(self.shown(), [20])
        self.assertEqual(self.label(ACH_TAB_DONE), app.t("ach_tab_done", n=2))
        app._set_view_mode("achievements")                      # each view keeps its own tab
        self.assertEqual(app._ach_status_tab, ACH_TAB_ALL)
        app._set_view_mode("playtime")
        self.assertEqual(self.shown(), [20])
        app._pt_tab_buttons[ACH_TAB_SKIPPED].invoke()
        self.assertEqual(self.shown(), [40])


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class QtTests(unittest.TestCase):
    def test_tabs_follow_run_and_view(self) -> None:
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window as qw
        QApplication.instance() or QApplication([])
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda s: None)):
            p.start()
            self.addCleanup(p.stop)
        win = qw.MainWindow(_settings(), Translator("en"))
        page = win.overview
        try:
            def rows(first: str) -> list[Row]:
                return [Row(1, "A", KIND_GAME, first, 9.0, 0.9), Row(2, "B", KIND_GAME, "open", 1.0, 0.1),
                        Row(3, "C", KIND_GAME, "excluded", 1.0, 0.1)]

            def shown() -> list[int]:
                return [r.appid for r in page.model.rows()]
            self.assertFalse(page.tabs.isHidden())
            self.assertTrue(page.tabs.widget(ACH_TAB_CHECKED).isHidden())
            page.model.set_rows(rows("running"))
            page.tabs.widget(ACH_TAB_OPEN).click()
            self.assertEqual(shown(), [1, 2])
            page.model.set_rows(rows("done"))                   # finished while the tab is open
            page._update_numbers()
            self.assertEqual(shown(), [2])
            self.assertEqual(page.tabs.widget(ACH_TAB_DONE).text(), win.t("ach_tab_done", n=1))
            page.set_mode("achievements")
            self.assertEqual((page.model.tab, page.tabs.currentRouteKey()), (ACH_TAB_ALL, ACH_TAB_ALL))
            self.assertFalse(page.tabs.widget(ACH_TAB_CHECKED).isHidden())
            page.tabs.widget(ACH_TAB_CHECKED).click()
            page.set_mode("playtime")
            self.assertEqual((page.model.tab, page.tabs.currentRouteKey()), (ACH_TAB_OPEN, ACH_TAB_OPEN))
        finally:
            win._leaving = True
            win.close()
            win.deleteLater()


if __name__ == "__main__":
    unittest.main()
