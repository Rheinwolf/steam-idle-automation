"""Keep extra windows on the same monitor as the main window.

Without a parent, Windows opens a new Toplevel or a message box on the primary
monitor (top left). With the app maximised on a second screen that looks like a
crash. ``install(root)`` fixes both kinds:

* every new ``Toplevel`` (except tooltips and other borderless pop-ups) is
  centred over the main window when it first appears;
* ``messagebox``, ``filedialog`` and ``simpledialog`` calls without ``parent=``
  get the main window as parent, so Tk places them over it.
"""

from __future__ import annotations

import functools
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

_PLACED_ATTR = "_sia_placed"
_WRAPPED_ATTR = "_sia_parent_wrapped"

_MESSAGEBOX_FUNCS = ("showinfo", "showwarning", "showerror", "askquestion", "askokcancel",
                     "askyesno", "askyesnocancel", "askretrycancel")
_FILEDIALOG_FUNCS = ("askopenfilename", "askopenfilenames", "asksaveasfilename", "askdirectory",
                     "askopenfile", "asksaveasfile")
_SIMPLEDIALOG_FUNCS = ("askstring", "askinteger", "askfloat")


def centered_position(parent_x: int, parent_y: int, parent_w: int, parent_h: int,
                      win_w: int, win_h: int) -> tuple[int, int]:
    """Top-left corner that centres a window over its parent (never above/left of the parent)."""
    x = parent_x + max(0, (parent_w - win_w) // 2)
    y = parent_y + max(0, (parent_h - win_h) // 3)
    return x, y


def place_over(win: tk.Misc, root: tk.Misc) -> bool:
    """Centre ``win`` over ``root``. Returns False when it was left alone."""
    try:
        if getattr(win, _PLACED_ATTR, False) or win is root:
            return False
        setattr(win, _PLACED_ATTR, True)
        if win.wm_overrideredirect():          # tooltips, drop-downs: they place themselves
            return False
        win.update_idletasks()
        w = max(win.winfo_width(), win.winfo_reqwidth())
        h = max(win.winfo_height(), win.winfo_reqheight())
        x, y = centered_position(root.winfo_rootx(), root.winfo_rooty(),
                                 root.winfo_width(), root.winfo_height(), w, h)
        win.wm_geometry(f"+{x}+{y}")
        return True
    except tk.TclError:
        return False


def _with_parent(func, root):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if kwargs.get("parent") is None:
            try:
                if root.winfo_exists():
                    kwargs["parent"] = root
            except tk.TclError:
                pass
        return func(*args, **kwargs)
    setattr(wrapper, _WRAPPED_ATTR, True)
    return wrapper


def install(root: tk.Tk) -> None:
    """Centre new windows over ``root`` and give parentless dialogs ``root`` as parent."""
    def on_map(event: tk.Event) -> None:
        widget = event.widget
        if isinstance(widget, tk.Toplevel):
            place_over(widget, root)

    root.bind_class("Toplevel", "<Map>", on_map, add="+")
    for module, names in ((messagebox, _MESSAGEBOX_FUNCS), (filedialog, _FILEDIALOG_FUNCS),
                          (simpledialog, _SIMPLEDIALOG_FUNCS)):
        for name in names:
            func = getattr(module, name, None)
            if func is None or getattr(func, _WRAPPED_ATTR, False):
                continue
            setattr(module, name, _with_parent(func, root))
