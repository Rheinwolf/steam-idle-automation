"""Mouse-wheel scrolling only where the pointer is.

The settings tab is a ``Canvas`` that scrolls with the mouse wheel. Tk only
delivers wheel events to the widget that receives them, so the canvas used
``bind_all`` and then scrolled on *every* wheel event of the whole program
while the settings tab was selected. When a second window (a dialog with its
own list or text) was open, one turn of the wheel scrolled both: the dialog
and the settings page behind it.

``owns_wheel`` decides whether a scroll container may react to one event:

* the widget under the mouse pointer must be inside the container (a dialog,
  another tab or the tray panel are never inside it);
* a widget that scrolls by itself (text box, list, table) keeps the wheel for
  itself as long as it still has something to scroll; a spin box or drop-down
  list keeps it always, because Tk changes its value with the wheel.
"""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import ttk
from typing import Callable, Optional

# Tk widget classes that already scroll (or change their value) on the wheel themselves.
SELF_SCROLLING_CLASSES = frozenset({
    "Text", "Listbox", "Treeview", "Spinbox", "TSpinbox", "TCombobox", "Canvas",
})


def is_inside(widget_path: str, container_path: str) -> bool:
    """True if the Tk path ``widget_path`` is ``container_path`` or a child of it."""
    if not widget_path or not container_path:
        return False
    if container_path == ".":
        return widget_path.startswith(".")
    return widget_path == container_path or widget_path.startswith(container_path + ".")


def can_scroll(view: Optional[tuple]) -> bool:
    """True if a ``yview()`` result shows content outside the visible part."""
    try:
        first, last = float(view[0]), float(view[1])  # type: ignore[index]
    except (TypeError, ValueError, IndexError):
        return True  # unknown: let the widget keep its own wheel
    return first > 0.0 or last < 1.0


def widget_under_pointer(event: tk.Event) -> Optional[tk.Misc]:
    """The widget the mouse is over (not the one that has the focus)."""
    widget = getattr(event, "widget", None)
    try:
        found = widget.winfo_containing(event.x_root, event.y_root)  # type: ignore[union-attr]
    except (AttributeError, tk.TclError, KeyError, TypeError):
        found = None
    if found is None and isinstance(widget, tk.Misc):
        return widget
    return found


def owns_wheel(container: tk.Misc, event: tk.Event) -> bool:
    """True if ``container`` (a scrollable canvas) should scroll for this wheel event."""
    widget = widget_under_pointer(event)
    if widget is None:
        return False
    try:
        if not is_inside(str(widget), str(container)):
            return False
        # walk from the widget up to the container: an inner scroll area wins
        node: Optional[tk.Misc] = widget
        while node is not None and node is not container:
            if node.winfo_class() in SELF_SCROLLING_CLASSES and _node_can_scroll(node):
                return False
            node = node.master  # type: ignore[assignment]
    except (tk.TclError, AttributeError):
        return False
    return True


def _node_can_scroll(node: tk.Misc) -> bool:
    if node.winfo_class() in ("Spinbox", "TSpinbox", "TCombobox"):
        return True  # Tk turns the wheel into a value change there; the page must not move as well
    yview = getattr(node, "yview", None)
    if not callable(yview):
        return False
    try:
        return can_scroll(yview())
    except tk.TclError:
        return False


def wheel_steps(delta: int, darwin: bool) -> int:
    """Turn a ``<MouseWheel>`` delta into scroll units (negative = up)."""
    if not delta:
        return 0
    if darwin:
        return -int(delta)
    return int(-delta / 120) if abs(delta) >= 120 else (-1 if delta > 0 else 1)


def bind_page(canvas: tk.Canvas, shown: Callable[[], bool]) -> None:
    """Scroll ``canvas`` with the wheel, but only while ``shown()`` and with the mouse over it."""
    def scroll(event: tk.Event, step: int) -> None:
        if step and shown() and owns_wheel(canvas, event) and can_scroll(canvas.yview()):
            canvas.yview_scroll(step, "units")

    canvas.bind_all("<MouseWheel>", lambda e: scroll(e, wheel_steps(getattr(e, "delta", 0), sys.platform == "darwin")),
                    add="+")
    canvas.bind_all("<Button-4>", lambda e: scroll(e, -3), add="+")
    canvas.bind_all("<Button-5>", lambda e: scroll(e, 3), add="+")


def scroll_page(tab: ttk.Frame, background: str, shown: Callable[[], bool]) -> tuple[ttk.Frame, Callable[[], None]]:
    """A page that fills the tab and scrolls once it needs more height than there is.

    Returns the frame for the content and ``fit``, to be called when the content grew or shrank."""
    canvas = tk.Canvas(tab, bg=background, highlightthickness=0, bd=0)
    bar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
    inner = ttk.Frame(canvas)
    item = canvas.create_window((0, 0), window=inner, anchor="nw")
    canvas.configure(yscrollcommand=bar.set)

    def fit() -> None:
        try:
            canvas.update_idletasks()
            width, need = canvas.winfo_width(), inner.winfo_reqheight()
            height = max(canvas.winfo_height(), need)
            canvas.itemconfigure(item, width=width, height=height)
            canvas.configure(scrollregion=(0, 0, width, height))
            if height <= canvas.winfo_height():
                canvas.yview_moveto(0)
        except tk.TclError:     # the window is being closed or built again
            pass

    waiting = [False]

    def later(_e: object = None) -> None:
        if not waiting[0]:
            waiting[0] = True
            canvas.after_idle(run)

    def run() -> None:
        waiting[0] = False
        fit()

    canvas.bind("<Configure>", later)
    bar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True, padx=(0, 8))
    bind_page(canvas, shown)
    return inner, later
