"""Tests for the virtualized table widget and pure scroll math."""

from __future__ import annotations

import sys
import time
import tkinter as tk
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.virtual_table import (  # noqa: E402
    MIN_THUMB_FRACTION,
    VirtualTable,
    clamp_offset,
    offset_from_moveto,
    scrollbar_fractions,
)


class VirtualScrollMathTests(unittest.TestCase):
    def test_clamp_offset_bounds(self) -> None:
        self.assertEqual(clamp_offset(-10, 100, 20), 0)
        self.assertEqual(clamp_offset(0, 100, 20), 0)
        self.assertEqual(clamp_offset(42, 100, 20), 42)
        self.assertEqual(clamp_offset(999, 100, 20), 80)
        self.assertEqual(clamp_offset(5, 10, 20), 0)
        self.assertEqual(clamp_offset(5, 0, 20), 0)

    def test_scrollbar_fractions_and_moveto_roundtrip_66k_rows(self) -> None:
        total, vis = 66_122, 18
        # Empty / smaller than viewport -> full thumb
        self.assertEqual(scrollbar_fractions(0, 0, vis), (0.0, 1.0))
        self.assertEqual(scrollbar_fractions(0, 10, vis), (0.0, 1.0))

        # Top, middle, and exact very bottom — thumb MUST stay >= MIN_THUMB_FRACTION even on 66k rows!
        for target in (0, 1, 500, 10_160, 33_000, total - vis):
            first, last = scrollbar_fractions(target, total, vis)
            self.assertGreaterEqual(first, 0.0)
            self.assertLessEqual(last, 1.0)
            self.assertGreaterEqual(last - first, MIN_THUMB_FRACTION - 1e-9)
            back = offset_from_moveto(first, total, vis)
            self.assertEqual(back, target)

        # Dragging to the exact bottom edge (1.0 - MIN_THUMB_FRACTION) or past 1.0 clamps cleanly to the very last page
        self.assertEqual(offset_from_moveto(1.0 - MIN_THUMB_FRACTION, total, vis), total - vis)
        self.assertEqual(offset_from_moveto(1.0, total, vis), total - vis)
        self.assertEqual(offset_from_moveto(-0.2, total, vis), 0)


class VirtualTableWidgetTests(unittest.TestCase):
    def setUp(self) -> None:
        try:
            self.root = tk.Tk()
            self.root.withdraw()
        except tk.TclError as exc:
            self.skipTest(f"Tk display unavailable: {exc}")

    def tearDown(self) -> None:
        if hasattr(self, "root"):
            self.root.destroy()

    def test_66k_items_all_scrollable_and_fast(self) -> None:
        ranges: list[tuple[int, int, int]] = []
        vt: VirtualTable[tuple[str, str]] = VirtualTable(
            self.root,
            columns=(
                ("rank", "#", 50, "e", False),
                ("name", "Name", 200, "w", True),
            ),
            height=12,
            row_height=26,
            on_viewport_change=lambda s, e, tot: ranges.append((s, e, tot)),
        )
        total = 66_122
        items = [(f"k{i}", f"Free Game #{i + 1}") for i in range(total)]

        def fmt(idx: int, row: tuple[str, str]) -> tuple[tuple[str, str], tuple[str, ...]]:
            return (f"{idx + 1:,}", row[1]), ()

        t0 = time.perf_counter()
        vt.set_data(items, fmt, key_fn=lambda r: r[0])
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

        self.assertEqual(vt.total_rows, total)
        # Only visible slots are materialized in the underlying Treeview!
        self.assertEqual(len(vt.tree.get_children()), 12)
        self.assertEqual(vt.viewport_range(), (1, 12, total))
        self.assertEqual(vt.tree.item(vt.tree.get_children()[0], "values"), ("1", "Free Game #1"))
        self.assertLess(elapsed_ms, 200.0)

        # Scroll to the middle via scrollbar moveto (using actual thumb top fraction with min thumb height)
        mid_first, mid_last = scrollbar_fractions(33_000, total, 12)
        self.assertGreaterEqual(mid_last - mid_first, MIN_THUMB_FRACTION - 1e-9)
        vt._on_vscroll("moveto", str(mid_first))
        self.assertEqual(vt.offset, 33_000)
        self.assertEqual(vt.viewport_range(), (33_001, 33_012, total))
        self.assertEqual(vt.tree.item(vt.tree.get_children()[0], "values"), ("33,001", "Free Game #33001"))

        # Scroll all the way to the very last item (#66,122)
        vt._on_vscroll("moveto", "1.0")
        self.assertEqual(vt.offset, total - 12)
        self.assertEqual(vt.viewport_range(), (total - 11, total, total))
        self.assertEqual(vt.tree.item(vt.tree.get_children()[-1], "values"), ("66,122", "Free Game #66122"))

        # Page up & scroll units
        vt._on_vscroll("scroll", "-1", "pages")
        self.assertEqual(vt.offset, total - 12 - 11)
        vt._on_vscroll("scroll", "2", "units")
        self.assertEqual(vt.offset, total - 12 - 9)

        # Upsert at top does NOT yank user's scroll position when deep in the list
        saved_offset = vt.offset
        vt.upsert_by_key("k5", ("k5", "Active Claiming"), move_to_top=True, scroll_if_at_top=True)
        self.assertEqual(vt.offset, saved_offset)
        vt.scroll_to(0)
        self.assertEqual(vt.tree.item(vt.tree.get_children()[0], "values"), ("1", "Active Claiming"))

        # Clear empties all slots and reports (0, 0, 0)
        vt.clear()
        self.assertEqual(vt.total_rows, 0)
        self.assertEqual(len(vt.tree.get_children()), 0)
        self.assertEqual(vt.viewport_range(), (0, 0, 0))
        self.assertEqual(ranges[-1], (0, 0, 0))

    def test_selection_tracks_key_across_scroll_and_activate(self) -> None:
        activated: list[tuple[int, tuple[str, str]]] = []
        vt: VirtualTable[tuple[str, str]] = VirtualTable(
            self.root,
            columns=(("rank", "#", 40, "e", False), ("name", "Name", 180, "w", True)),
            height=5,
            row_height=26,
            on_activate=lambda idx, item: activated.append((idx, item)),
        )
        items = [(f"k{i}", f"Game {i}") for i in range(20)]
        vt.set_data(items, lambda idx, it: ((str(idx + 1), it[1]), ()), key_fn=lambda it: it[0])

        # Select row 2 ("k2") -> slot vslot_2 highlighted
        vt.select_index(2)
        self.assertEqual(vt.selected_item(), (2, ("k2", "Game 2")))
        self.assertEqual(vt.tree.selection(), ("vslot_2",))

        # Scroll past row 2 -> no wrong slot remains highlighted
        vt.scroll_to(10)
        self.assertEqual(vt.tree.selection(), ())
        self.assertEqual(vt.selected_item(), (2, ("k2", "Game 2")))

        # Scroll back so row 2 sits in vslot_1 -> highlight follows the logical item!
        vt.scroll_to(1)
        self.assertEqual(vt.tree.selection(), ("vslot_1",))

        # Pressing Enter activates the selected item
        vt._on_return(None)  # type: ignore[arg-type]
        self.assertEqual(activated, [(2, ("k2", "Game 2"))])


if __name__ == "__main__":
    unittest.main()
