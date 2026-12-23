"""Virtualized ttk.Treeview capable of rendering 100,000+ rows smoothly at 60 FPS.

Tkinter's native ``ttk.Treeview`` slows down sharply when inserting or reordering
tens of thousands of items (``tree.move`` degrades quadratically on flat lists).
``VirtualTable`` keeps the full dataset in Python and renders only the currently
visible rows inside a fixed pool of Treeview slots driven by a custom scrollbar,
mouse-wheel and keyboard bindings.
"""

from __future__ import annotations

import sys
import tkinter as tk
import weakref
from tkinter import ttk
from typing import Any, Callable, Generic, Optional, Sequence, TypeVar

from .column_filter import active as filters_active, row_matches

T = TypeVar("T")
RowFormatter = Callable[[int, T], tuple[tuple[Any, ...], tuple[str, ...]]]
ViewportCallback = Callable[[int, int, int], None]
ActivateCallback = Callable[[int, T], None]
ContextMenuCallback = Callable[[int, T, tk.Event], None]

# Guarantee the draggable scrollbar thumb stays at least 10 % of track height (~35–45 px)
# even when browsing 25,000–100,000+ rows so it never shrinks to an invisible sliver.
MIN_THUMB_FRACTION = 0.10

# Every live table, so one app-wide click handler can drop a row highlight when the
# user clicks anywhere outside that table (Tobias: a lingering highlight is irritating).
_LIVE_TABLES: "weakref.WeakSet[VirtualTable[Any]]" = weakref.WeakSet()
_GLOBAL_CLICK_BOUND: set[str] = set()


def widget_inside(widget: Any, container: Any) -> bool:
    """True when ``widget`` is ``container`` or sits somewhere below it in the widget tree."""
    current = widget
    while current is not None:
        if current is container:
            return True
        current = getattr(current, "master", None)
    return False


def _on_global_click(event: tk.Event) -> None:
    """Clear the highlight of every table the click did not land in.

    Menus are ignored: picking a context-menu entry must still see the row it was opened on.
    """
    widget = getattr(event, "widget", None)
    if widget is None or isinstance(widget, str):
        return
    try:
        if widget.winfo_class() == "Menu":
            return
    except tk.TclError:
        return
    for table in list(_LIVE_TABLES):
        if not widget_inside(widget, table.frame):
            table.clear_selection()


def clamp_offset(offset: int, total: int, visible: int) -> int:
    """Clamp a 0-based scroll offset to ``[0, max(0, total - visible)]``."""
    max_off = max(0, total - max(1, visible))
    return max(0, min(int(offset), max_off))


def scrollbar_fractions(
    offset: int,
    total: int,
    visible: int,
    *,
    min_thumb: float = MIN_THUMB_FRACTION,
) -> tuple[float, float]:
    """Return ``(first, last)`` fractions in ``[0.0, 1.0]`` for ``ttk.Scrollbar.set``.

    Enforces a minimum draggable thumb fraction (``min_thumb``) while mapping the
    scroll range ``[0, total - visible]`` linearly across ``[0.0, 1.0 - thumb]``.
    """
    vis = max(1, visible)
    if total <= 0 or total <= vis:
        return 0.0, 1.0
    max_off = total - vis
    off = clamp_offset(offset, total, vis)
    floor = max(0.0, min(0.5, float(min_thumb)))
    thumb = min(1.0, max(vis / total, floor))
    travel = max(0.0, 1.0 - thumb)
    progress = off / max_off
    first = progress * travel
    last = min(1.0, first + thumb)
    return first, last


def offset_from_moveto(
    fraction: float,
    total: int,
    visible: int,
    *,
    min_thumb: float = MIN_THUMB_FRACTION,
) -> int:
    """Convert a Tk scrollbar ``moveto`` fraction back to a 0-based row offset."""
    vis = max(1, visible)
    if total <= vis:
        return 0
    max_off = total - vis
    floor = max(0.0, min(0.5, float(min_thumb)))
    thumb = min(1.0, max(vis / total, floor))
    travel = 1.0 - thumb
    if travel <= 0.0:
        return 0
    # Tk sends moveto in [0, 1 - thumb] as the thumb travels from top to bottom.
    progress = max(0.0, min(1.0, float(fraction) / travel))
    return clamp_offset(int(round(progress * max_off)), total, vis)


#: rows with this tag are a hint instead of an entry and get no number
NOTE_TAG = "muted_note"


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
        selectmode: str = "browse",
        on_viewport_change: Optional[ViewportCallback] = None,
        on_activate: Optional[ActivateCallback[T]] = None,
        on_context_menu: Optional[ContextMenuCallback[T]] = None,
        column_filters: bool = False,
        filter_placeholder: str = "🔍",
        on_filter_change: Optional[Callable[[], None]] = None,
        counter: str = "",
        mark_column: str = "",
        on_mark: Optional[Callable[[list[T], bool], Any]] = None,
    ) -> None:
        """``counter``: a first column of this name shows the place in the list as it is shown right now.

        The table fills it by itself; the formatter does not know it and it cannot be filtered.

        ``mark_column`` (v4.5.4): a click into it, or the space bar, calls ``on_mark(rows, extend)``.
        With Shift ``rows`` are all from the last click to this one, the clicked one last.
        """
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
        self._on_activate = on_activate
        self._on_context_menu = on_context_menu
        self._mark_column, self._on_mark = mark_column, on_mark
        self._mark_anchor: Optional[str] = None      # the row clicked last, by its key
        self._selected_key: Optional[str] = None
        self._selected_index: Optional[int] = None
        self._measured_bbox = False
        # Column search boxes: the full list stays in _all_items, _items holds
        # the rows that match; _orig maps a shown row to its index in the full
        # list (None = no filter, both lists are the same object).
        self._all_items: list[T] = self._items
        self._orig: Optional[list[int]] = None
        self._filters: dict[str, str] = {}
        self._filter_vars: dict[str, tk.StringVar] = {}
        self._filter_entries: dict[str, ttk.Entry] = {}
        self._filter_job: Optional[str] = None
        self._filter_placeholder = filter_placeholder
        self._on_filter_change = on_filter_change
        self.filter_bar: Optional[ttk.Frame] = None

        col_ids = tuple(c[0] for c in columns)
        if counter:
            columns = ((counter, "#", 60, "e", False), *columns)
            col_ids = (counter, *col_ids)
        self._counter = bool(counter)
        self._data_ids = col_ids[1:] if counter else col_ids    # what the formatter fills
        self._col_ids = col_ids
        self._hidden: frozenset[str] = frozenset()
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

        if column_filters:
            self._build_filter_bar([c for c in self._data_ids if c != mark_column])

        # Pack the vertical scrollbar FIRST so wide columns or small window sizes
        # can NEVER push or clip the scrollbar off the right edge!
        self.vscroll = ttk.Scrollbar(self.frame, orient="vertical", command=self._on_vscroll)
        self.vscroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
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
        self.tree.bind("<Button-3>", self._on_right_click)
        if sys.platform == "darwin":
            # On macOS Tk, right-click is Button-2 (and Ctrl+Click is Control-Button-1)
            self.tree.bind("<Button-2>", self._on_right_click)
            self.tree.bind("<Control-Button-1>", self._on_right_click)
        self.tree.bind("<Double-1>", self._on_double_click)
        self.tree.bind("<Return>", self._on_return)
        if on_mark is not None:
            self.tree.bind("<space>", self._on_space)
        self.tree.bind("<Up>", lambda _e: self._key_scroll(-1))
        self.tree.bind("<Down>", lambda _e: self._key_scroll(1))
        self.tree.bind("<Prior>", lambda _e: self._key_scroll(-max(1, self._visible_rows - 1)))
        self.tree.bind("<Next>", lambda _e: self._key_scroll(max(1, self._visible_rows - 1)))
        self.tree.bind("<Home>", lambda _e: self._key_jump(0))
        self.tree.bind("<End>", lambda _e: self._key_jump(self.max_offset))

        _LIVE_TABLES.add(self)
        try:
            interp = str(self.frame.tk.interpaddr())
        except (AttributeError, tk.TclError):
            interp = str(id(self.frame.tk))
        if interp not in _GLOBAL_CLICK_BOUND:
            _GLOBAL_CLICK_BOUND.add(interp)
            self.frame.bind_all("<Button-1>", _on_global_click, add="+")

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

    def set_hidden(self, columns: Sequence[str]) -> None:
        """Show every column except these; a hidden column does not filter."""
        hidden = frozenset(columns)
        if hidden == self._hidden:
            return
        self._hidden = hidden
        self.tree.configure(displaycolumns=[c for c in self._col_ids if c not in hidden])
        for col in hidden:
            if self._filters.get(col):
                self._filter_vars[col].set("")
        if self.filter_bar is not None:
            self.frame.after_idle(self._layout_filter_bar)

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
        self._all_items = items
        self._formatter = formatter
        self._key_fn = key_fn
        self._apply_filters()
        if reset_scroll:
            self._offset = 0
        else:
            self._offset = clamp_offset(self._offset, len(items), self._visible_rows)
        self._refresh()

    def clear(self) -> None:
        self._items = []
        self._all_items = self._items
        self._orig = None
        self._key_index = None
        self._selected_key = None
        self._selected_index = None
        self._offset = 0
        self._refresh()

    def clear_selection(self) -> None:
        """Drop the row highlight (no row selected)."""
        if self._selected_key is None and self._selected_index is None and not self._tree_has_selection():
            return
        self._selected_key = None
        self._selected_index = None
        self._sync_selection()

    def _tree_has_selection(self) -> bool:
        try:
            return bool(self.tree.selection())
        except tk.TclError:
            return False

    def select_index(self, index: int) -> None:
        """Highlight a specific 0-based data row (tracks by key across scrolls & re-sorts)."""
        if not (0 <= index < len(self._items)):
            self._selected_key = None
            self._selected_index = None
            self._sync_selection()
            return
        self._selected_index = index
        self._selected_key = self._key_fn(self._items[index]) if self._key_fn is not None else None
        self._sync_selection()

    def selected_item(self) -> Optional[tuple[int, T]]:
        """Return ``(index, item)`` for the currently highlighted row, or ``None``."""
        if not self._items:
            return None
        if self._selected_key is not None and self._key_fn is not None:
            if self._key_index is None:
                self._key_index = {self._key_fn(it): idx for idx, it in enumerate(self._items)}
            idx = self._key_index.get(self._selected_key)
            if idx is not None and 0 <= idx < len(self._items):
                self._selected_index = idx
                return idx, self._items[idx]
            return None
        if self._selected_index is not None and 0 <= self._selected_index < len(self._items):
            return self._selected_index, self._items[self._selected_index]
        return None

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
        if self._orig is not None:
            # A column filter is active: change the full list, then filter again.
            full = self._all_items
            idx = next((i for i, it in enumerate(full) if self._key_fn(it) == key), None)
            if idx is not None and move_to_top and idx != 0:
                full.pop(idx)
                full.insert(0, item)
            elif idx is not None:
                full[idx] = item
            elif move_to_top:
                full.insert(0, item)
            else:
                full.append(item)
            self._apply_filters()
            if scroll_if_at_top and self._offset <= 1:
                self._offset = 0
            self._refresh()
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

    # -- column search boxes -------------------------------------------------

    @property
    def filtered(self) -> bool:
        return self._orig is not None

    @property
    def unfiltered_rows(self) -> int:
        return len(self._all_items)

    def set_filter(self, column: str, query: str) -> None:
        """Set one column's search text (also used by tests) and filter now."""
        entry = self._filter_entries.get(column)
        var = self._filter_vars.get(column)
        if entry is not None and var is not None:
            entry._ph = False  # type: ignore[attr-defined]
            if var.get() != query:
                var.set(query)
            if not query:
                self._placeholder(column, focus=False)
        self._filters[column] = query
        if self._filter_job is not None:
            try:
                self.frame.after_cancel(self._filter_job)
            except tk.TclError:
                pass
        self._run_filter()

    def clear_filters(self) -> None:
        for col in list(self._filters):
            self._filters[col] = ""
            entry = self._filter_entries.get(col)
            if entry is not None and not getattr(entry, "_ph", False):
                self._filter_vars[col].set("")
                self._placeholder(col, focus=False)
        self._run_filter()

    def _apply_filters(self) -> None:
        self._key_index = None
        fmt = self._formatter
        if fmt is None or not filters_active(self._filters):
            self._items = self._all_items
            self._orig = None
            self._offset = clamp_offset(self._offset, len(self._items), self._visible_rows)
            return
        items: list[T] = []
        orig: list[int] = []
        cols = self._data_ids
        for idx, item in enumerate(self._all_items):
            vals = fmt(idx, item)[0]
            values = {cols[c]: vals[c] for c in range(min(len(cols), len(vals)))}
            if row_matches(self._filters, values):
                items.append(item)
                orig.append(idx)
        self._items = items
        self._orig = orig
        self._offset = clamp_offset(self._offset, len(items), self._visible_rows)

    def _build_filter_bar(self, col_ids: Sequence[str]) -> None:
        bar = ttk.Frame(self.frame, height=28)
        bar.pack(side="top", fill="x")
        bar.pack_propagate(False)
        self.filter_bar = bar
        for col in col_ids:
            var = tk.StringVar(master=bar, value="")
            entry = ttk.Entry(bar, textvariable=var, style="ColumnFilter.TEntry")
            entry.bind("<Escape>", lambda _e, v=var: (v.set(""), "break")[1])
            entry.bind("<FocusIn>", lambda _e, c=col: self._placeholder(c, focus=True))
            entry.bind("<FocusOut>", lambda _e, c=col: self._placeholder(c, focus=False))
            var.trace_add("write", lambda *_a, c=col: self._on_filter_typed(c))
            self._filter_vars[col] = var
            self._filter_entries[col] = entry
            self._filters[col] = ""
            self._placeholder(col, focus=False)
        self.tree.bind("<Configure>", self._layout_filter_bar, add="+")
        self.tree.bind("<ButtonRelease-1>", self._layout_filter_bar, add="+")
        self.tree.bind("<B1-Motion>", self._layout_filter_bar, add="+")
        bar.bind("<Configure>", self._layout_filter_bar)

    def _placeholder(self, col: str, *, focus: bool) -> None:
        """Grey "🔍" in an empty, unfocused box; removed while typing."""
        entry = self._filter_entries.get(col)
        var = self._filter_vars.get(col)
        if entry is None or var is None:
            return
        showing = bool(getattr(entry, "_ph", False))
        if focus and showing:
            entry._ph = False  # type: ignore[attr-defined]
            var.set("")
        elif not focus and not var.get() and self._filter_placeholder:
            entry._ph = True  # type: ignore[attr-defined]
            var.set(self._filter_placeholder)
        self._update_filter_styles()

    def _on_filter_typed(self, col: str) -> None:
        entry = self._filter_entries.get(col)
        var = self._filter_vars.get(col)
        if entry is None or var is None:
            return
        text = "" if getattr(entry, "_ph", False) else var.get()
        if self._filters.get(col, "") == text:
            return
        self._filters[col] = text
        if self._filter_job is not None:
            try:
                self.frame.after_cancel(self._filter_job)
            except tk.TclError:
                pass
        try:
            self._filter_job = self.frame.after(160, self._run_filter)
        except tk.TclError:
            self._run_filter()

    def _run_filter(self) -> None:
        self._filter_job = None
        self._apply_filters()
        self._offset = 0
        self._refresh()
        self._update_filter_styles()
        if self._on_filter_change is not None:
            self._on_filter_change()

    def _update_filter_styles(self) -> None:
        for col, entry in self._filter_entries.items():
            if getattr(entry, "_ph", False):
                style = "ColumnFilterHint.TEntry"
            elif self._filters.get(col):
                style = "ColumnFilterActive.TEntry"
            else:
                style = "ColumnFilter.TEntry"
            try:
                entry.configure(style=style)
            except tk.TclError:
                pass

    def _layout_filter_bar(self, _event: Optional[tk.Event] = None) -> None:
        """Line the search boxes up under their column headings."""
        if self.filter_bar is None:
            return
        x = 0
        try:
            for col in self._col_ids:
                entry = self._filter_entries.get(col)
                if col in self._hidden:
                    if entry is not None:
                        entry.place_forget()
                    continue
                width = int(self.tree.column(col, "width"))
                if entry is not None:
                    entry.place(x=x + 1, y=2, width=max(10, width - 2), height=24)
                x += width
        except tk.TclError:
            pass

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
        if sys.platform == "darwin":
            # macOS sends fine-grained ±1..N trackpad/wheel deltas directly
            self.scroll_by(-int(delta))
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

    def _data_index_for_event(self, event: tk.Event) -> Optional[int]:
        try:
            region = self.tree.identify_region(event.x, event.y)
            if region not in ("cell", "tree"):
                return None
            row_iid = self.tree.identify_row(event.y)
        except tk.TclError:
            return None
        if not row_iid or not row_iid.startswith("vslot_"):
            return None
        try:
            slot_idx = int(row_iid.split("_", 1)[1])
        except ValueError:
            return None
        data_idx = self._offset + slot_idx
        return data_idx if 0 <= data_idx < len(self._items) else None

    def _on_click(self, event: tk.Event) -> None:
        try:
            self.tree.focus_set()
        except tk.TclError:
            pass
        data_idx = self._data_index_for_event(event)
        if data_idx is not None:
            self.select_index(data_idx)
            if self._in_mark_column(event):
                self._mark(data_idx, bool(int(event.state) & 0x0001))
            return
        try:
            region = self.tree.identify_region(event.x, event.y)
        except tk.TclError:
            region = ""
        if region != "separator":  # dragging a column border keeps the highlight
            self.clear_selection()

    def _in_mark_column(self, event: tk.Event) -> bool:
        if self._on_mark is None:
            return False
        try:
            return self.tree.column(self.tree.identify_column(event.x), "id") == self._mark_column
        except tk.TclError:
            return False

    def _mark(self, index: int, extend: bool) -> None:
        if self._on_mark is None:
            return
        rows, key = [self._items[index]], self._key_fn
        if extend and key is not None and self._mark_anchor is not None:
            start = next((i for i, item in enumerate(self._items) if key(item) == self._mark_anchor), index)
            low, high = min(start, index), max(start, index)
            rows = self._items[low:high + 1]
            if start > index:
                rows = rows[::-1]
        self._mark_anchor = key(self._items[index]) if key is not None else None
        self._on_mark(rows, extend)

    def _on_space(self, _event: tk.Event) -> str:
        sel = self.selected_item()
        if sel is not None:
            self._mark(sel[0], False)
        return "break"

    def shown_items(self) -> list[T]:
        """Every row that passes the search boxes, not only those on the screen."""
        return list(self._items)

    def repaint(self) -> None:
        """The rows are the same, what the formatter says about them has changed."""
        self._refresh()

    def _on_right_click(self, event: tk.Event) -> Optional[str]:
        try:
            self.tree.focus_set()
        except tk.TclError:
            pass
        data_idx = self._data_index_for_event(event)
        if data_idx is None:
            return None
        self.select_index(data_idx)
        if self._on_context_menu is not None:
            self._on_context_menu(data_idx, self._items[data_idx], event)
            return "break"
        return None

    def _on_double_click(self, event: tk.Event) -> Optional[str]:
        data_idx = self._data_index_for_event(event)
        if data_idx is None:
            return None
        self.select_index(data_idx)
        if self._in_mark_column(event):     # two quick clicks on the box are two clicks, not "open"
            self._mark(data_idx, False)
            return "break"
        if self._on_activate is not None:
            self._on_activate(data_idx, self._items[data_idx])
        return "break"

    def _on_return(self, _event: tk.Event) -> Optional[str]:
        sel = self.selected_item()
        if sel is not None and self._on_activate is not None:
            self._on_activate(sel[0], sel[1])
            return "break"
        return None

    def _sync_selection(self) -> None:
        """Keep the Tk Treeview highlight glued to the selected logical item across scroll & re-sort."""
        target_slot: Optional[str] = None
        total = len(self._items)
        end = min(total, self._offset + len(self._slot_iids))
        if self._selected_key is not None and self._key_fn is not None:
            for slot_idx, data_idx in enumerate(range(self._offset, end)):
                if self._key_fn(self._items[data_idx]) == self._selected_key:
                    target_slot = self._slot_iids[slot_idx]
                    self._selected_index = data_idx
                    break
        elif self._selected_index is not None and self._offset <= self._selected_index < end:
            target_slot = self._slot_iids[self._selected_index - self._offset]
        try:
            current = self.tree.selection()
            if target_slot is not None:
                if current != (target_slot,):
                    self.tree.selection_set(target_slot)
            elif current:
                self.tree.selection_remove(current)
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
                orig_idx = self._orig[data_idx] if self._orig is not None else data_idx
                vals, tags = fmt(orig_idx, self._items[data_idx])
                if self._counter:
                    # a lone hint ("not loaded yet") stands on no place
                    vals = ("" if NOTE_TAG in tags else f"{data_idx + 1:,}", *vals)
                cached = self._slot_cache.get(iid)
                if cached != (vals, tags):
                    self.tree.item(iid, values=vals, tags=tags)
                    self._slot_cache[iid] = (vals, tags)

        # Keep native Treeview viewport pinned at 0 so only our virtual offset scrolls
        try:
            self.tree.yview_moveto(0.0)
        except tk.TclError:
            pass
        self._sync_selection()
        if needed > 0 and not self._measured_bbox:
            try:
                self.tree.after_idle(self._sync_height)
            except tk.TclError:
                pass
        self._sync_scrollbar()
