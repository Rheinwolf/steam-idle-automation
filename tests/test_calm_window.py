"""v4.6.1: the classic window redraws without being held up, and its status line belongs to the open view."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, give_way, unlock_pacing  # noqa: E402
from steam_idle.config import Settings, save_settings  # noqa: E402
from steam_idle.eta import achievements_load, estimate_achievements_eta  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import MODE_ACHIEVEMENTS, MODE_IDLE, Scheduler  # noqa: E402

HAVE_SCREEN = sys.platform in ("win32", "darwin") or bool(os.environ.get("DISPLAY"))


class PaceTests(unittest.TestCase):
    def test_the_pace_is_read_once_for_a_whole_library(self) -> None:
        """It was read again for every game: most of the time of a redraw with 3,000 games."""
        games = [Game(n, str(n), achievements_unlocked=1, achievements_total=9) for n in range(1, 200)]
        sched = Scheduler(games, Settings(), set(), log=lambda _m: None, on_change=lambda *_a: None,
                          mode=MODE_ACHIEVEMENTS)
        for work in (sched.snapshot, lambda: estimate_achievements_eta(games, set(), Settings()),
                     lambda: achievements_load(games, set(), Settings())):
            with mock.patch.object(unlock_pacing, "options_from", wraps=unlock_pacing.options_from) as read:
                work()
            self.assertLessEqual(read.call_count, 2)


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicWindowTests(unittest.TestCase):
    def setUp(self) -> None:
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(Settings(language="en", debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        root.withdraw()
        apply_theme(root)
        self.app = App(root)
        self.addCleanup(give_way.window_rests)
        self.addCleanup(self.app._finish_destroy)
        self.app.games = [Game(10, "One", 60, achievements_total=5)]
        self.app._set_view_mode("playtime")

    def test_background_work_waits_during_the_tick(self) -> None:
        seen = []
        with mock.patch.object(self.app, "_tick_now", side_effect=lambda: seen.append(give_way._working)):
            self.app._tick()
        self.assertEqual(seen, [True])
        self.app.root.update_idletasks()
        self.assertFalse(give_way._working)

    def test_background_goes_on_after_a_failed_tick(self) -> None:
        with mock.patch.object(self.app, "_tick_now", side_effect=ValueError), self.assertRaises(ValueError):
            self.app._tick()
        self.app.root.update_idletasks()
        self.assertFalse(give_way._working)

    def test_the_list_is_drawn_only_where_it_can_be_seen(self) -> None:
        app = self.app
        with mock.patch.object(app, "_render") as render, mock.patch.object(app, "_overview_open", return_value=False):
            app._tick_now()
            render.assert_not_called()
        app.tabs.select(app.log_tab)
        app.root.update()
        with mock.patch.object(app, "_render") as render:
            app.tabs.select(app.dashboard_tab)
            app._on_tab_changed()
            render.assert_called()

    def test_status_line_belongs_to_the_open_view(self) -> None:
        app = self.app
        app.playtime_scheduler, app.ach_scheduler = (
            Scheduler([], app.settings, set(), log=lambda _m: None, on_change=lambda *_a: None, mode=m, watch_mode=True)
            for m in (MODE_IDLE, MODE_ACHIEVEMENTS))
        for sched in (app.playtime_scheduler, app.ach_scheduler):
            sched.is_alive = lambda: True
        app._status_of(MODE_IDLE)(20, 3, 50)
        app._status_of(MODE_ACHIEVEMENTS)(12, 7, 90)
        app._handle_events()
        text = {mode: app.t("status", running=r, done=d, total=n)
                for mode, r, d, n in (("playtime", 20, 3, 50), ("achievements", 12, 7, 90))}
        self.assertEqual(app.status.get(), text["playtime"])
        app._set_view_mode("achievements")
        self.assertEqual(app.status.get(), text["achievements"])
        app._set_view_mode("playtime")
        self.assertEqual(app.status.get(), text["playtime"])
        app.playtime_scheduler = app.ach_scheduler = None


if __name__ == "__main__":
    unittest.main()
