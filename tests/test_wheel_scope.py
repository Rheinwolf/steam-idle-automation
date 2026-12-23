"""v3.9.1: the mouse wheel only scrolls what is under the pointer.

Before, the settings page listened to every wheel event of the program
(``bind_all``). With the settings tab selected, scrolling in a second window
also scrolled the settings page behind it.
"""

import os
import sys
import time
import tkinter as tk
import unittest
from pathlib import Path
from tkinter import ttk

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import wheel_scope as ws  # noqa: E402


class PureTests(unittest.TestCase):
    def test_is_inside(self) -> None:
        self.assertTrue(ws.is_inside(".!frame.!canvas", ".!frame.!canvas"))
        self.assertTrue(ws.is_inside(".!frame.!canvas.!frame.!entry", ".!frame.!canvas"))
        self.assertFalse(ws.is_inside(".!frame.!canvas2.!entry", ".!frame.!canvas"))
        self.assertFalse(ws.is_inside(".!toplevel.!text", ".!frame.!canvas"))
        self.assertFalse(ws.is_inside("", ".!frame"))
        self.assertTrue(ws.is_inside(".!toplevel", "."))

    def test_can_scroll(self) -> None:
        self.assertFalse(ws.can_scroll((0.0, 1.0)))
        self.assertTrue(ws.can_scroll((0.0, 0.5)))
        self.assertTrue(ws.can_scroll((0.4, 1.0)))
        self.assertTrue(ws.can_scroll(None))

    def test_wheel_steps(self) -> None:
        self.assertEqual(ws.wheel_steps(120, False), -1)
        self.assertEqual(ws.wheel_steps(-240, False), 2)
        self.assertEqual(ws.wheel_steps(30, False), -1)
        self.assertEqual(ws.wheel_steps(-30, False), 1)
        self.assertEqual(ws.wheel_steps(0, False), 0)
        self.assertEqual(ws.wheel_steps(3, True), -3)

    def test_app_no_longer_scrolls_on_every_wheel_event(self) -> None:
        src = (Path(__file__).resolve().parents[1] / "src" / "steam_idle" / "app.py").read_text(encoding="utf-8")
        self.assertIn("wheel_scope.bind_page(canvas,", src)
        self.assertNotIn("bind_all(\"<MouseWheel>", src)      # only through wheel_scope, which asks owns_wheel first


class _Ev:
    def __init__(self, widget, x_root, y_root):
        self.widget, self.x_root, self.y_root = widget, x_root, y_root


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "no display for Tk")
class TkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = tk.Tk()
        self.root.geometry("400x300+0+0")
        self.canvas = tk.Canvas(self.root)
        self.canvas.pack(fill="both", expand=True)
        self.inner = ttk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.entry = ttk.Entry(self.inner)
        self.entry.pack()
        self.small_text = tk.Text(self.inner, height=5)
        self.small_text.insert("end", "one line")
        self.small_text.pack()
        self.long_text = tk.Text(self.inner, height=2)
        self.long_text.insert("end", "\n".join(str(i) for i in range(50)))
        self.long_text.pack()
        self.combo = ttk.Combobox(self.inner, values=["a", "b"])
        self.combo.pack()
        self.dialog = tk.Toplevel(self.root)
        self.dialog.geometry("200x150+500+0")
        self.dialog_text = tk.Text(self.dialog)
        self.dialog_text.pack(fill="both", expand=True)
        self.dialog.attributes("-topmost", True)
        self.root.update()
        # a busy Windows shows a new window a moment later; until then nothing is under the pointer there
        end = time.monotonic() + 5
        while time.monotonic() < end:
            ev = self._ev_on(self.dialog_text)
            if self.root.winfo_containing(ev.x_root, ev.y_root) is self.dialog_text:
                break
            time.sleep(0.02)

    def tearDown(self) -> None:
        self.root.destroy()

    def _ev_on(self, widget):
        widget.update()
        x = widget.winfo_rootx() + max(1, widget.winfo_width() // 2)
        y = widget.winfo_rooty() + max(1, widget.winfo_height() // 2)
        return _Ev(widget, x, y)

    def test_page_scrolls_over_plain_widgets(self) -> None:
        self.assertTrue(ws.owns_wheel(self.canvas, self._ev_on(self.entry)))

    def test_short_text_box_lets_the_page_scroll(self) -> None:
        self.assertTrue(ws.owns_wheel(self.canvas, self._ev_on(self.small_text)))

    def test_long_text_box_keeps_the_wheel(self) -> None:
        self.assertFalse(ws.owns_wheel(self.canvas, self._ev_on(self.long_text)))

    def test_drop_down_keeps_the_wheel(self) -> None:
        self.assertFalse(ws.owns_wheel(self.canvas, self._ev_on(self.combo)))

    def test_dialog_never_scrolls_the_page_behind_it(self) -> None:
        # the event arrives with the dialog's text box as widget (Windows/Tk 8.6 sends it
        # to the window under the pointer) - the page behind must stay where it is
        self.assertFalse(ws.owns_wheel(self.canvas, self._ev_on(self.dialog_text)))

    def test_dialog_over_the_page_wins_even_with_a_stale_event_widget(self) -> None:
        # event reported for a page widget, but the pointer is over the dialog
        ev = self._ev_on(self.dialog_text)
        ev.widget = self.entry
        self.assertFalse(ws.owns_wheel(self.canvas, ev))


@unittest.skipIf(sys.platform != "win32" and not os.environ.get("DISPLAY"), "no display for Tk")
class AppSettingsPageTests(unittest.TestCase):
    """The real settings page: wheel in a second window leaves it where it is."""

    def test_dialog_wheel_leaves_settings_page_alone(self) -> None:
        import tempfile
        from unittest import mock
        from steam_idle import app as app_mod
        from steam_idle import config as cfg
        from steam_idle.app import App, apply_theme
        from steam_idle.config import Settings, save_settings

        orig_data_dir = cfg.DATA_DIR
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(app_mod.messagebox, "showerror", lambda *a, **k: None), \
                mock.patch.object(app_mod.messagebox, "showwarning", lambda *a, **k: None):
            cfg.set_data_dir(Path(tmp))
            try:
                save_settings(Settings(debug_log_level="off", steam_path="__nonexistent__"), cfg.CONFIG_FILE)
                root = tk.Tk()
                root.geometry("900x500+0+0")
                apply_theme(root)
                app = App(root)
                try:
                    canvas = app._settings_canvas
                    app.tabs.select(str(canvas.master))
                    root.update()
                    canvas.yview_moveto(0.3)
                    root.update()
                    before = canvas.yview()
                    dlg = tk.Toplevel(root)
                    dlg.geometry("300x200+950+0")
                    txt = tk.Text(dlg)
                    txt.insert("end", "\n".join(str(i) for i in range(200)))
                    txt.pack(fill="both", expand=True)
                    root.update()
                    if sys.platform.startswith("linux"):
                        txt.event_generate("<Button-5>", x=50, y=50)
                    else:
                        txt.event_generate("<MouseWheel>", x=50, y=50, delta=-120)
                    root.update()
                    self.assertGreater(txt.yview()[0], 0.0)  # the dialog scrolled ...
                    self.assertEqual(canvas.yview(), before)  # ... the page behind it did not
                finally:
                    root.destroy()
            finally:
                cfg.set_data_dir(orig_data_dir)


if __name__ == "__main__":
    unittest.main()
