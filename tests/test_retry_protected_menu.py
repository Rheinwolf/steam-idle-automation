"""v3.3.9: the "Retry protected" button only shows on the "Checked – protected" tab, has no
count and opens a menu; a single title can be retried with a right-click.
"""

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.progress import ACH_TAB_ALL, ACH_TAB_CHECKED  # noqa: E402

HAS_TK = importlib.util.find_spec("tkinter") is not None

P1 = Game(appid=10, name="Protected One", has_stats=True,
          achievements_unlocked=7, achievements_total=10, achievements_protected=3)
P2 = Game(appid=11, name="Protected Two", has_stats=True,
          achievements_unlocked=2, achievements_total=4, achievements_protected=2)
OPEN = Game(appid=20, name="Open Game", has_stats=True, achievements_unlocked=1, achievements_total=10)


def _bare_app():
    from steam_idle.app import App
    app = App.__new__(App)
    app._ach_protected_retry = frozenset()
    app.games = [P1, P2, OPEN]
    app.settings = Settings()
    app.ach_done = set()
    app.ach_scheduler = None
    app.ach_snapshot = None
    app.session_unlocked = {}
    app.session_ach_totals = {}
    app._ach_random_seed = 1
    app._pipeline_owns_ach = False
    app._ach_status_tab = ACH_TAB_CHECKED
    app.t = lambda key, **kw: key
    app._append = lambda msg: None
    app.status = mock.Mock()
    app._render = mock.Mock()
    app._set_ach_status_tab = mock.Mock()
    app._update_controls = mock.Mock()
    return app


@unittest.skipUnless(HAS_TK, "tkinter not installed")
class RetryOneTitleTests(unittest.TestCase):
    def test_right_click_retries_only_that_title(self) -> None:
        from steam_idle import app as app_mod
        app = _bare_app()
        self.assertEqual(sorted(app._protected_appids_now()), [10, 11])
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(app_mod.cfg, "ACHIEVEMENTS_DONE_FILE", Path(tmp) / "a.json"), \
                mock.patch.object(app_mod.messagebox, "askyesno") as ask:
            app.on_ach_retry_protected(only=(11,))
        ask.assert_not_called()                      # one title: no extra question
        self.assertEqual(app._ach_protected_retry, frozenset({11}))
        self.assertEqual(app._protected_appids_now(), [10])
        app._set_ach_status_tab.assert_not_called()  # stays on the protected tab
        app._render.assert_called_once()

    def test_all_asks_first_and_switches_to_open(self) -> None:
        from steam_idle import app as app_mod
        app = _bare_app()
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(app_mod.cfg, "ACHIEVEMENTS_DONE_FILE", Path(tmp) / "a.json"), \
                mock.patch.object(app_mod.messagebox, "askyesno", return_value=True) as ask:
            app.on_ach_retry_protected()
        ask.assert_called_once()
        self.assertEqual(app._ach_protected_retry, frozenset({10, 11}))
        app._set_ach_status_tab.assert_called_once()

    def test_title_not_protected_is_ignored(self) -> None:
        from steam_idle import app as app_mod
        app = _bare_app()
        with mock.patch.object(app_mod.messagebox, "showinfo") as info:
            app.on_ach_retry_protected(only=(20,))
        info.assert_called_once()
        self.assertEqual(app._ach_protected_retry, frozenset())


@unittest.skipUnless(HAS_TK, "tkinter not installed")
@unittest.skipUnless(sys.platform == "win32" or os.environ.get("DISPLAY"), "needs a display")
class ButtonPlacementTests(unittest.TestCase):
    def test_button_only_on_protected_tab_and_without_count(self) -> None:
        import tkinter as tk
        from tkinter import ttk
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        try:
            app = _bare_app()
            app.root = root
            bar = ttk.Frame(root)
            bar.pack()
            app._ach_tab_buttons = {ACH_TAB_CHECKED: ttk.Button(bar, text="tab")}
            app.btn_ach_retry_protected = ttk.Button(bar, text="🔁 Retry ▾")
            app.ach_order_label = ttk.Label(bar, text="Order:")
            app.ach_order_label.pack(side="left")
            app._update_ach_tab_buttons({"checked": 2})
            self.assertTrue(app.btn_ach_retry_protected.winfo_manager())
            self.assertNotIn("2", app.btn_ach_retry_protected.cget("text"))
            app._ach_status_tab = ACH_TAB_ALL
            app._update_ach_tab_buttons({"checked": 2})
            self.assertFalse(app.btn_ach_retry_protected.winfo_manager())
        finally:
            root.destroy()


if __name__ == "__main__":
    unittest.main()
