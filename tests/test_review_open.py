"""The year in review from the classic window: its button, its options and the window of its own (v4.4.1)."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, idle_review, review_open, window_choice
from steam_idle.config import Settings, load_settings, save_settings
from steam_idle.library import Game

QT_HERE = not window_choice.problem(window_choice.QT)


class HandOverTest(unittest.TestCase):
    def test_games_arrive_and_the_file_is_gone(self):
        path = review_open.write_games([Game(10, "Ä Game", achievements_unlocked=3, achievements_total=9), Game(20, "B")])
        games = review_open.read_games(path.name)
        self.assertEqual([(g.appid, g.name, g.achievements_unlocked, g.achievements_total) for g in games],
                         [(10, "Ä Game", 3, 9), (20, "B", 0, None)])
        self.assertFalse(path.exists())
        self.assertEqual(review_open.read_games(path.name), [])

    def test_never_opens_or_deletes_another_file(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(tempfile, "tempdir", tmp):
            other = Path(tmp) / "other.json"
            other.write_text("[]", encoding="utf-8")
            for name in ("other.json", str(other), "../sia-review-x.json", "sia-review-x/../other.json"):
                self.assertEqual(review_open.read_games(name), [])
            self.assertTrue(other.exists())

    def test_ends_with_the_program(self):
        sleeper = [sys.executable, "-c", "import time; time.sleep(60)"]
        with mock.patch.object(review_open, "command", return_value=sleeper):
            review_open.show([Game(1, "A")])
            process, listed = review_open._open, review_open._list
            review_open.show([])                    # a second click replaces the first window
            self.assertIsNotNone(process.poll())
            self.assertFalse(listed.exists())
            process, listed = review_open._open, review_open._list
            review_open.close()
        self.assertIsNotNone(process.poll())
        self.assertFalse(listed.exists())


@unittest.skipUnless(QT_HERE, "PySide6 is not installed")
class WindowTest(unittest.TestCase):
    def test_opens_by_itself_and_changes_no_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            env = {**os.environ, "HOME": tmp, "USERPROFILE": tmp, "APPDATA": tmp, "LOCALAPPDATA": tmp,
                   "XDG_CONFIG_HOME": str(home / "xdg"), "QT_QPA_PLATFORM": "offscreen", "SIA_REVIEW_TEST": "1",
                   "TMPDIR": tmp, "TEMP": tmp, "TMP": tmp,
                   "PYTHONPATH": str(Path(review_open.__file__).resolve().parent.parent)}
            games = home / "sia-review-test.json"
            games.write_text(json.dumps([[10, "A", 1, 2]]), encoding="utf-8")
            done = subprocess.run(review_open.command(games), env=env, capture_output=True, text=True, timeout=100)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertNotIn("Traceback", done.stderr)
            self.assertFalse(games.exists())
            self.assertEqual(list(home.rglob("config.json")), [])


class ClassicTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__", language="fr"), cfg.CONFIG_FILE)
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        self.root = tk.Tk()
        self.addCleanup(self.root.destroy)
        apply_theme(self.root)
        errors = mock.patch("steam_idle.app.messagebox.showerror")      # there is no Steam here
        errors.start()
        self.addCleanup(errors.stop)
        with mock.patch.object(idle_review, "season", return_value=2026):
            self.app = App(self.root)
        self.root.geometry("1040x750+0+0")
        self.app.tabs.select(self.app.stats_tab)
        self.pump(0.8)

    def pump(self, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.root.update()
            time.sleep(0.01)

    def widgets(self, frame):
        for child in frame.winfo_children():
            yield child
            yield from self.widgets(child)

    def test_button_reminder_and_options(self):
        app = self.app
        for b in (w for w in self.widgets(app.stats_tab) if w.winfo_class() == "TButton"):
            self.assertTrue(b.winfo_viewable(), b.cget("text"))
            self.assertGreaterEqual(b.winfo_width() + 2, b.winfo_reqwidth(), b.cget("text"))
        self.assertTrue(any("2026" in str(w.cget("text")) for w in self.widgets(app.stats_tab)
                            if w.winfo_class() == "TLabel"))
        app.games = [Game(10, "A")]
        with mock.patch.object(window_choice, "problem", return_value=""), \
                mock.patch.object(review_open, "show") as show:
            app.review_btn.invoke()
        show.assert_called_once_with(app.games)
        with mock.patch.object(window_choice, "problem", return_value="no Qt"), \
                mock.patch("steam_idle.app.messagebox.showwarning") as told, \
                mock.patch.object(review_open, "show") as show:
            app.review_btn.invoke()
        self.assertEqual(told.call_args[0][1], "no Qt")
        show.assert_not_called()
        menus = []
        with mock.patch("tkinter.Menu.tk_popup", lambda menu, *_a: menus.append(menu)):
            app._review_options()
        menus[0].invoke(1)                          # names of games
        menus[0].nametowidget(menus[0].entrycget(5, "menu")).invoke(0)
        saved = load_settings(cfg.CONFIG_FILE)
        self.assertFalse(saved.review_names)
        self.assertEqual(saved.review_top, idle_review.TOP_LIMITS[0])


if __name__ == "__main__":
    unittest.main()
