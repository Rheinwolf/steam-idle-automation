"""v3.4.0: extra windows open over the main window (same monitor), and the Free
Packages counters only call loaded titles "open" while the search still runs.
"""

import importlib.util
import os
import sys
import threading
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import window_memory  # noqa: E402
from steam_idle.dialog_place import centered_position  # noqa: E402

HAS_TK = importlib.util.find_spec("tkinter") is not None


class CenteredPositionTests(unittest.TestCase):
    def test_centres_over_a_window_on_the_right_monitor(self) -> None:
        # main window maximised on a second screen right of a 1920 px primary screen
        x, y = centered_position(1920, 0, 2560, 1392, 600, 300)
        self.assertEqual(x, 1920 + (2560 - 600) // 2)
        self.assertGreaterEqual(x, 1920)
        self.assertEqual(y, (1392 - 300) // 2)

    def test_bigger_window_starts_at_the_parent_corner(self) -> None:
        self.assertEqual(centered_position(100, 50, 400, 300, 800, 600), (100, 50))

    def test_negative_monitor_coordinates(self) -> None:
        x, _ = centered_position(-2560, 0, 2560, 1400, 500, 300)
        self.assertTrue(-2560 <= x < 0)


class LastPlaceTests(unittest.TestCase):
    """v4.5.6: the window that moves the folders, and everything while the program is next to the clock."""
    MAIN = window_memory.Monitor(0, 0, 3840, 2160, (0, 0, 3840, 2112), True, "MAIN")
    RIGHT = window_memory.Monitor(3840, 103, 2560, 1440, (3840, 103, 2560, 1392), False, "RIGHT")

    def saved(self, state="zoomed"):
        return window_memory.WindowState(4000, 200, 1040, 750, state, "RIGHT", [3840, 103, 2560, 1440])

    def test_centre_of_the_monitor_where_it_was_maximized(self) -> None:
        both = [self.MAIN, self.RIGHT]
        self.assertEqual(window_memory.last_place(self.saved(), both), self.RIGHT.work)
        self.assertEqual(window_memory.last_place(self.saved("normal"), both), (4000, 200, 1040, 750))

    def test_main_monitor_when_it_is_gone_or_was_never_saved(self) -> None:
        for state in ("zoomed", "normal"):
            self.assertEqual(window_memory.last_place(self.saved(state), [self.MAIN]), self.MAIN.work)
        self.assertEqual(window_memory.last_place(None, [self.RIGHT, self.MAIN]), self.MAIN.work)

    def test_never_beyond_the_edge(self) -> None:
        both, over = [self.MAIN, self.RIGHT], (6000, 1200, 300, 300)
        self.assertEqual(window_memory.keep_inside(6000, 1200, 800, 600, over, both), (5600, 895))
        self.assertEqual(window_memory.keep_inside(6000, 1200, 9000, 9000, over, both), (3840, 103))


@unittest.skipUnless(HAS_TK, "tkinter not installed")
@unittest.skipUnless(sys.platform == "win32" or os.environ.get("DISPLAY"), "needs a display")
class InstallTests(unittest.TestCase):
    def setUp(self) -> None:
        import tkinter as tk
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        self.root.geometry("800x600+300+200")
        self.root.update()

    def tearDown(self) -> None:
        self.root.destroy()

    def test_toplevel_is_moved_over_the_main_window(self) -> None:
        import tkinter as tk
        from steam_idle import dialog_place
        with mock.patch.object(dialog_place, "messagebox"), mock.patch.object(dialog_place, "filedialog"), \
                mock.patch.object(dialog_place, "simpledialog"):
            dialog_place.install(self.root)
        win = tk.Toplevel(self.root)
        win.geometry("200x100")
        win.update()
        win.update()
        self.assertTrue(getattr(win, "_sia_placed", False))
        x, y = (int(v) for v in win.wm_geometry().split("+")[1:3])
        rx, ry = self.root.winfo_rootx(), self.root.winfo_rooty()
        self.assertTrue(rx <= x < rx + self.root.winfo_width(), win.wm_geometry())
        self.assertTrue(ry <= y < ry + self.root.winfo_height(), win.wm_geometry())

    def test_hidden_main_window_still_shows_the_way(self) -> None:
        import tkinter as tk
        from types import SimpleNamespace
        from steam_idle import dialog_place
        seen = []

        def fake(title, message, parent):
            seen.append((parent, parent.winfo_rootx(), parent.winfo_rooty()))

        box = SimpleNamespace(showinfo=fake)
        with mock.patch.object(dialog_place, "messagebox", box), \
                mock.patch.object(dialog_place, "filedialog", SimpleNamespace()), \
                mock.patch.object(dialog_place, "simpledialog", SimpleNamespace()):
            dialog_place.install(self.root)
            self.root.update()
            left, top = self.root.winfo_rootx(), self.root.winfo_rooty()     # Windows adds a title bar above it
            self.root.withdraw()
            self.root.update()
            box.showinfo("t", "m")
        self.assertIsNot(seen[0][0], self.root)
        self.assertFalse(seen[0][0].winfo_exists())
        self.assertTrue(abs(seen[0][1] - left - 400) < 20 and abs(seen[0][2] - top - 300) < 20, seen)
        win = tk.Toplevel(self.root)
        win.geometry("200x100")
        win.update()
        win.update()
        x, y = (int(v) for v in win.wm_geometry().split("+")[1:3])
        self.assertTrue(abs(x - left - 300) < 20 and abs(y - top - 250) < 20, win.wm_geometry())

    def test_first_window_comes_where_the_program_was(self) -> None:
        from steam_idle import config as cfg, dialog_place
        saved = window_memory.WindowState(1000, 400, 600, 400, "normal", "screen", [0, 0, 1920, 1080])
        with mock.patch.object(window_memory, "load", return_value=saved) as load:
            over = dialog_place.before_the_window(self.root)
            load.assert_called_once_with(cfg.WINDOW_FILE)
        import tkinter as tk
        self.root.geometry("")
        tk.Frame(self.root, width=300, height=100).pack()
        dialog_place.place_first(self.root, over)
        self.root.update()
        self.assertEqual(self.root.wm_geometry(), f"300x100+{over[0] + (over[2] - 300) // 2}+{over[1] + (over[3] - 100) // 2}")

    def test_tooltip_keeps_its_own_place(self) -> None:
        import tkinter as tk
        from steam_idle.dialog_place import place_over
        tip = tk.Toplevel(self.root)
        tip.wm_overrideredirect(True)
        self.assertFalse(place_over(tip, self.root))

    def test_parentless_messagebox_gets_the_main_window(self) -> None:
        from types import SimpleNamespace
        from steam_idle import dialog_place
        seen = {}

        def fake_askyesno(title, message, **kw):
            seen.update(kw)
            return True

        fake_mb = SimpleNamespace(askyesno=fake_askyesno)
        with mock.patch.object(dialog_place, "messagebox", fake_mb), \
                mock.patch.object(dialog_place, "filedialog", SimpleNamespace()), \
                mock.patch.object(dialog_place, "simpledialog", SimpleNamespace()):
            dialog_place.install(self.root)
            self.assertTrue(fake_mb.askyesno("t", "m"))
            self.assertIs(seen["parent"], self.root)
            other = object()
            fake_mb.askyesno("t", "m", parent=other)
            self.assertIs(seen["parent"], other)


@unittest.skipUnless(HAS_TK, "tkinter not installed")
class FreeCounterTests(unittest.TestCase):
    def _app(self, loaded: int, total: int):
        from steam_idle.app import App
        app = App.__new__(App)
        app._free_imported_subids = set()
        app._free_lock = threading.Lock()
        app._free_catalog_items = [object()] * loaded
        app._free_total_matches = total
        var = mock.Mock()
        app.free_card_vars = {"free_card_matches": var}
        return app, var

    def test_total_is_marked_as_steams_estimate_while_loading(self) -> None:
        app, var = self._app(11600, 24704)
        app._update_free_matches_card()
        var.set.assert_called_with("11,600 / ~24,704")

    def test_total_is_plain_once_everything_is_loaded(self) -> None:
        app, var = self._app(24704, 24704)
        app._update_free_matches_card()
        var.set.assert_called_with("24,704 / 24,704")


if __name__ == "__main__":
    unittest.main()
