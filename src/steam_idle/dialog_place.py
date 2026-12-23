"""Keep extra windows on the same monitor as the main window.

Without a parent, Windows opens a new Toplevel or a message box on the primary
monitor (top left). With the app maximised on a second screen that looks like a
crash. ``install(root)`` fixes both kinds:

* every new ``Toplevel`` (except tooltips and other borderless pop-ups) is
  centred over the main window when it first appears;
* ``messagebox``, ``filedialog`` and ``simpledialog`` calls without ``parent=``
  get the main window as parent, so Tk places them over it.

v4.5.6: while the main window is minimized, next to the clock or not built yet, the
place where it was last counts (:func:`last_seen`, :func:`place_first`).
"""

from __future__ import annotations

import functools
import weakref
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

from . import config as cfg, window_memory

Rect = tuple[int, int, int, int]

_SPOT_ATTR = "_sia_spot"
_HOOK_ATTR = "_sia_place_hook"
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
    y = parent_y + max(0, (parent_h - win_h) // 2)
    return x, y


def _monitors(widget: tk.Misc) -> list[window_memory.Monitor]:
    return window_memory.list_monitors(widget.winfo_screenwidth(), widget.winfo_screenheight())


def _on_screen(root: tk.Misc) -> bool:
    return bool(root.winfo_viewable()) and root.state() in ("normal", "zoomed")


def last_seen(root: tk.Misc) -> Rect:
    """The rectangle of the main window, or where it was when it was last on the screen."""
    if _on_screen(root):
        spot = (root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height())
        setattr(root, _SPOT_ATTR, spot)
        return spot
    spot = getattr(root, _SPOT_ATTR, None)
    if spot is None:
        spot = window_memory.last_place(window_memory.load(cfg.WINDOW_FILE), _monitors(root))
        setattr(root, _SPOT_ATTR, spot)
    return spot


def _spot_for(widget: tk.Misc, over: Rect, w: int, h: int) -> tuple[int, int]:
    return window_memory.keep_inside(*centered_position(*over, w, h), w, h, over, _monitors(widget))


def place_first(win: tk.Tk, over: Rect) -> None:
    """A window that comes before the main window (folders are moving): centred over ``over``."""
    win.update_idletasks()
    x, y = _spot_for(win, over, win.winfo_reqwidth(), win.winfo_reqheight())
    win.wm_geometry(f"+{x}+{y}")


def before_the_window(root: tk.Tk) -> Rect:
    """Where the main window was when the program ended. Read it before the data folder moves."""
    return window_memory.last_place(window_memory.load(cfg.WINDOW_FILE), _monitors(root))


def place_over(win: tk.Misc, root: tk.Misc) -> bool:
    """Centre ``win`` over ``root``. Returns False when it was left alone."""
    try:
        if getattr(win, _PLACED_ATTR, False) or win is root:
            return False
        setattr(win, _PLACED_ATTR, True)
        if win.wm_overrideredirect():          # tooltips, drop-downs: they place themselves
            return False
        win.update_idletasks()
        w, h = win.winfo_width(), win.winfo_height()      # a size given with geometry() counts, not the wished one
        if w <= 1 or h <= 1:
            w, h = win.winfo_reqwidth(), win.winfo_reqheight()
        x, y = _spot_for(root, last_seen(root), w, h)
        win.wm_geometry(f"+{x}+{y}")
        return True
    except tk.TclError:
        return False


def _with_parent(func, root):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        seat = None
        try:
            if kwargs.get("parent") is None and root.winfo_exists():
                kwargs["parent"] = root
            if kwargs.get("parent") is root and not _on_screen(root):
                seat = kwargs["parent"] = _seat(root)
        except tk.TclError:
            pass
        try:
            return func(*args, **kwargs)
        finally:
            if seat is not None:
                try:
                    seat.destroy()
                except tk.TclError:
                    pass
    setattr(wrapper, _WRAPPED_ATTR, True)
    return wrapper


def _seat(root: tk.Misc) -> tk.Toplevel:
    """An invisible point where the main window was: Windows opens a message box on the monitor of its parent."""
    x, y, w, h = last_seen(root)
    seat = tk.Toplevel(root)
    seat.wm_overrideredirect(True)
    try:
        seat.wm_attributes("-alpha", 0.0)
    except tk.TclError:
        pass
    seat.wm_geometry(f"1x1+{x + w // 2}+{y + h // 2}")
    seat.update_idletasks()
    return seat


def _start_there(root: tk.Tk) -> None:
    """A new window is created on the right monitor already, or it flashes up on the main monitor first."""
    known = weakref.ref(root)
    create = getattr(tk.Toplevel.__init__, _HOOK_ATTR, tk.Toplevel.__init__)

    @functools.wraps(create)
    def init(self, *args, **kwargs) -> None:
        create(self, *args, **kwargs)
        main = known()
        try:
            if main is not None and self._root() is main:
                x, y, w, h = last_seen(main)
                self.wm_geometry(f"+{x + w // 4}+{y + h // 4}")
        except (tk.TclError, AttributeError):
            pass
    setattr(init, _HOOK_ATTR, create)
    tk.Toplevel.__init__ = init  # type: ignore[method-assign]


def install(root: tk.Tk) -> None:
    """Centre new windows over ``root`` and give parentless dialogs ``root`` as parent."""
    _start_there(root)
    if _on_screen(root):
        last_seen(root)

    def on_configure(event: tk.Event) -> None:
        if event.widget is root:
            try:
                last_seen(root)
            except tk.TclError:
                pass

    root.bind("<Configure>", on_configure, add="+")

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
