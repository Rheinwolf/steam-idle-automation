"""Virtualized ttk.Treeview capable of rendering 100,000+ rows smoothly at 60 FPS.

Tkinter's native ``ttk.Treeview`` slows down sharply when inserting or reordering
tens of thousands of items (``tree.move`` degrades quadratically on flat lists).
``VirtualTable`` keeps the full dataset in Python and renders only the currently
visible rows inside a fixed pool of Treeview slots driven by a custom scrollbar,
mouse-wheel and keyboard bindings.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Any, Callable, Generic, Optional, Sequence, TypeVar

T = TypeVar("T")
RowFormatter = Callable[[int, T], tuple[tuple[Any, ...], tuple[str, ...]]]
ViewportCallback = Callable[[int, int, int], None]


def clamp_offset(offset: int, total: int, visible: int) -> int:
    """Clamp a 0-based scroll offset to ``[0, max(0, total - visible)]``."""
    max_off = max(0, total - max(1, visible))
    return max(0, min(int(offset), max_off))


def scrollbar_fractions(offset: int, total: int, visible: int) -> tuple[float, float]:
    """Return ``(first, last)`` fractions in ``[0.0, 1.0]`` for ``ttk.Scrollbar.set``."""
    vis = max(1, visible)
    if total <= 0 or total <= vis:
        return 0.0, 1.0
    off = clamp_offset(offset, total, vis)
    first = off / total
    last = min(1.0, (off + vis) / total)
    return first, last


def offset_from_moveto(fraction: float, total: int, visible: int) -> int:
    """Convert a Tk scrollbar ``moveto`` fraction back to a 0-based row offset."""
    vis = max(1, visible)
    if total <= vis:
        return 0
    frac = max(0.0, min(1.0, float(fraction)))
    # Tk sends moveto in [0, 1 - vis/total] as the thumb travels from top to bottom.
    return clamp_offset(int(round(frac * total)), total, vis)


class VirtualTable(Generic[T]):
    """Drop-in virtualized table built on ``ttk.Treeview`` + ``ttk.Scrollbar``.

    Only the rows visible in the viewport are materialized in Tk, while the
    backing list holds every single item (no artificial 450-row display cap).
    """

    def __init__(
        self,
        parent: tk.Misc,
        columns: Sequence[tuple[str, str, int, str, bool]],
        *,
        height: int = 10,
        row_height: int = 26,
        wheel_step: int = 3,
        selectmode: str = "none",
        on_viewport_change: Optional[ViewportCallback] = None,
    ) -> None:
        self.frame = ttk.Frame(parent)
        self._row_height = max(12, int(row_height))
        self._wheel_step = max(1, int(wheel_step))
        self._visible_rows = max(1, int(height))
        self._offset = 0
        self._items: list[T] = []
        self._formatter: Optional[RowFormatter[T]] = None
        self._key_fn: Optional[Callable[[T], str]] = None
        self._key_index: Optional[dict[str, int]] = None
        self._slot_iids: list[str] = []
        self._slot_cache: dict[str, tuple[tuple[Any, ...], tuple[str, ...]]] = {}
        self._on_viewport_change = on_viewport_change
        self._measured_bbox = False

        col_ids = tuple(c[0] for c in columns)
        self.tree = ttk.Treeview(
            self.frame,
            columns=col_ids,
            show="headings",
            height=height,
            selectmode=selectmode,
        )
        for col_id, heading, width, anchor, stretch in columns:
            self.tree.heading(col_id, text=heading, anchor=anchor)
            self.tree.column(col_id, width=width, anchor=anchor, stretch=stretch)

        self.vscroll = ttk.Scrollbar(self.frame, orient="vertical", command=self._on_vscroll)
        self.tree.pack(side="left", fill="both", expand=True)
        self.vscroll.pack(side="right", fill="y")
        self.vscroll.set(0.0, 1.0)

        # Bind all scrolling inputs directly to our virtual offset so Tk never fights us
        self.tree.bind("<Configure>", self._on_configure)
        self.tree.bind("<MouseWheel>", self._on_mousewheel)
        self.tree.bind("<Button-4>", self._on_wheel_up)
        self.tree.bind("<Button-5>", self._on_wheel_down)
        self.vscroll.bind("<MouseWheel>", self._on_mousewheel)
        self.vscroll.bind("<Button-4>", self._on_wheel_up)
        self.vscroll.bind("<Button-5>", self._on_wheel_down)
        self.tree.bind("<Button-1>", self._on_click, add="+")
        self.tree.bind("<Up>", lambda _e: self._key_scroll(-1))
        self.tree.bind("<Down>", lambda _e: self._key_scroll(1))
        self.tree.bind("<Prior>", lambda _e: self._key_scroll(-max(1, self._visible_rows - 1)))
        self.tree.bind("<Next>", lambda _e: self._key_scroll(max(1, self._visible_rows - 1)))
        self.tree.bind("<Home>", lambda _e: self._key_jump(0))
        self.tree.bind("<End>", lambda _e: self._key_jump(self.max_offset))

    # -- public API ----------------------------------------------------------

    @property
    def total_rows(self) -> int:
        return len(self._items)

    @property
    def visible_rows(self) -> int:
        return self._visible_rows

    @property
    def offset(self) -> int:
        return self._offset

    @property
    def max_offset(self) -> int:
        return max(0, len(self._items) - self._visible_rows)

    def viewport_range(self) -> tuple[int, int, int]:
        """Return ``(start_1based, end_1based, total)`` currently displayed."""
        total = len(self._items)
        if total == 0:
            return 0, 0, 0
        start = self._offset + 1
        end = min(total, self._offset + self._visible_rows)
        return start, end, total

    def tag_configure(self, tag: str, **kw: Any) -> None:
        self.tree.tag_configure(tag, **kw)

    def set_data(
        self,
        items: list[T],
        formatter: RowFormatter[T],
        *,
        key_fn: Optional[Callable[[T], str]] = None,
        reset_scroll: bool = False,
    ) -> None:
        """Replace the full backing list in O(1) and repaint only visible rows."""
        self._items = items
        self._formatter = formatter
        self._key_fn = key_fn
        self._key_index = None
        if reset_scroll:
            self._offset = 0
        else:
            self._offset = clamp_offset(self._offset, len(items), self._visible_rows)
        self._refresh()

    def clear(self) -> None:
        self._items = []
        self._key_index = None
        self._offset = 0
        self._refresh()

    def scroll_to(self, offset: int) -> None:
        new_off = clamp_offset(offset, len(self._items), self._visible_rows)
        if new_off != self._offset:
            self._offset = new_off
            self._refresh()
        else:
            self._sync_scrollbar()

    def scroll_by(self, delta: int) -> None:
        self.scroll_to(self._offset + delta)

    def upsert_by_key(
        self,
        key: str,
        item: T,
        *,
        move_to_top: bool = False,
        scroll_if_at_top: bool = False,
    ) -> None:
        """Update or insert one row by key without rebuilding the full backing list."""
        if self._key_fn is None:
            return
        if self._key_index is None:
            self._key_index = {self._key_fn(it): idx for idx, it in enumerate(self._items)}
        idx = self._key_index.get(key)
        if idx is not None and 0 <= idx < len(self._items):
            if move_to_top and idx != 0:
                self._items.pop(idx)
                self._items.insert(0, item)
                self._key_index = None
                target_idx = 0
            else:
                self._items[idx] = item
                target_idx = idx
        else:
            if move_to_top:
                self._items.insert(0, item)
                self._key_index = None
                target_idx = 0
            else:
                target_idx = len(self._items)
                self._items.append(item)
                self._key_index[key] = target_idx

        if scroll_if_at_top and self._offset <= 1 and target_idx < self._visible_rows:
            self._offset = 0
        else:
            self._offset = clamp_offset(self._offset, len(self._items), self._visible_rows)

        # Repaint when the modified row is inside the viewport or order/count shifted
        if move_to_top or (self._offset <= target_idx < self._offset + self._visible_rows):
            self._refresh()
        else:
            self._sync_scrollbar()

    # -- internal rendering & scrolling --------------------------------------

    def _measure_visible_rows(self, height_px: int) -> int:
        if height_px <= 1:
            return self._visible_rows
        header_px = 26
        row_px = self._row_height
        if self._slot_iids:
            try:
                bbox = self.tree.bbox(self._slot_iids[0])
                if bbox and len(bbox) == 4 and bbox[3] > 0:
                    header_px = max(0, int(bbox[1]))
                    row_px = max(12, int(bbox[3]))
                    self._measured_bbox = True
            except tk.TclError:
                pass
        avail = max(row_px, height_px - header_px)
        return max(1, avail // row_px)

    def _sync_height(self) -> None:
        try:
            height_px = int(self.tree.winfo_height())
        except tk.TclError:
            return
        new_vis = self._measure_visible_rows(height_px)
        if new_vis != self._visible_rows:
            self._visible_rows = new_vis
            self._offset = clamp_offset(self._offset, len(self._items), self._visible_rows)
            self._refresh()

    def _on_configure(self, event: tk.Event) -> None:
        new_vis = self._measure_visible_rows(int(getattr(event, "height", 0)))
        if new_vis != self._visible_rows:
            self._visible_rows = new_vis
            self._offset = clamp_offset(self._offset, len(self._items), self._visible_rows)
            self._refresh()

    def _on_vscroll(self, action: str, *args: str) -> None:
        if action == "moveto" and args:
            try:
                frac = float(args[0])
            except ValueError:
                return
            self.scroll_to(offset_from_moveto(frac, len(self._items), self._visible_rows))
        elif action == "scroll" and len(args) >= 2:
            try:
                amount = int(args[0])
            except ValueError:
                return
            unit = args[1]
            if unit == "pages":
                self.scroll_by(amount * max(1, self._visible_rows - 1))
            else:
                self.scroll_by(amount)

    def _on_mousewheel(self, event: tk.Event) -> str:
        delta = getattr(event, "delta", 0)
        if delta == 0:
            return "break"
        notches = int(-delta / 120) if abs(delta) >= 120 else (-1 if delta > 0 else 1)
        self.scroll_by(notches * self._wheel_step)
        return "break"

    def _on_wheel_up(self, _event: tk.Event) -> str:
        self.scroll_by(-self._wheel_step)
        return "break"

    def _on_wheel_down(self, _event: tk.Event) -> str:
        self.scroll_by(self._wheel_step)
        return "break"

    def _on_click(self, _event: tk.Event) -> None:
        try:
            self.tree.focus_set()
        except tk.TclError:
            pass

    def _key_scroll(self, delta: int) -> str:
        self.scroll_by(delta)
        return "break"

    def _key_jump(self, offset: int) -> str:
        self.scroll_to(offset)
        return "break"

    def _sync_scrollbar(self) -> None:
        first, last = scrollbar_fractions(self._offset, len(self._items), self._visible_rows)
        self.vscroll.set(first, last)
        if self._on_viewport_change is not None:
            start, end, total = self.viewport_range()
            self._on_viewport_change(start, end, total)

    def _refresh(self) -> None:
        total = len(self._items)
        self._offset = clamp_offset(self._offset, total, self._visible_rows)
        end = min(total, self._offset + self._visible_rows)
        needed = max(0, end - self._offset)

        # Grow or shrink the fixed slot pool to match the visible slice (never > visible_rows)
        while len(self._slot_iids) < needed:
            iid = f"vslot_{len(self._slot_iids)}"
            self.tree.insert("", "end", iid=iid, values=())
            self._slot_iids.append(iid)
        while len(self._slot_iids) > needed:
            iid = self._slot_iids.pop()
            self._slot_cache.pop(iid, None)
            if self.tree.exists(iid):
                self.tree.delete(iid)

        fmt = self._formatter
        if fmt is not None:
            for slot_idx in range(needed):
                data_idx = self._offset + slot_idx
                iid = self._slot_iids[slot_idx]
                vals, tags = fmt(data_idx, self._items[data_idx])
                cached = self._slot_cache.get(iid)
                if cached != (vals, tags):
                    self.tree.item(iid, values=vals, tags=tags)
                    self._slot_cache[iid] = (vals, tags)

        # Keep native Treeview viewport pinned at 0 so only our virtual offset scrolls
        try:
            self.tree.yview_moveto(0.0)
        except tk.TclError:
            pass
        if needed > 0 and not self._measured_bbox:
            try:
                self.tree.after_idle(self._sync_height)
            except tk.TclError:
                pass
        self._sync_scrollbar()
