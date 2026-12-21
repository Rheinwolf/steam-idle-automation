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

import tkinter as tk
from typing import Optional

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
