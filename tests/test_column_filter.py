"""Column search boxes: matching rules and the VirtualTable filter."""

import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle.column_filter import cell_matches, first_number, row_matches  # noqa: E402


class CellMatchTest(unittest.TestCase):
    def test_text_ignores_case_and_word_order(self):
        self.assertTrue(cell_matches("portal", "Portal 2"))
        self.assertTrue(cell_matches("life half", "Half-Life 2"))
        self.assertFalse(cell_matches("portal 3", "Portal 2"))

    def test_not(self):
        self.assertFalse(cell_matches("!demo", "Cool Game Demo"))
        self.assertTrue(cell_matches("!demo", "Cool Game"))

    def test_numbers(self):
        self.assertTrue(cell_matches(">20", "21.5 h / 26 h"))
        self.assertFalse(cell_matches(">20", "19.9 h / 26 h"))
        self.assertTrue(cell_matches("<=45", "45 %"))
        self.assertTrue(cell_matches("=1234", "1,234"))
        self.assertTrue(cell_matches("5..10", "7/12"))
        self.assertTrue(cell_matches("10..5", "7/12"))
        self.assertFalse(cell_matches(">5", "—"))
        self.assertTrue(cell_matches(">1,5", "2,0 h"))

    def test_or(self):
        self.assertTrue(cell_matches("läuft | wartet", "⏳ Wartet"))
        self.assertFalse(cell_matches("läuft | fertig", "⏳ Wartet"))

    def test_first_number(self):
        self.assertEqual(first_number("🏆 12/50"), 12)
        self.assertIsNone(first_number("none"))

    def test_row_needs_every_box(self):
        row = {"name": "Portal 2", "played": "3.5 h"}
        self.assertTrue(row_matches({"name": "portal", "played": ">3"}, row))
        self.assertFalse(row_matches({"name": "portal", "played": ">4"}, row))
        self.assertTrue(row_matches({"name": "", "played": ""}, row))


@unittest.skipUnless(sys.platform == "win32" or os.environ.get("DISPLAY"), "needs a display")
class VirtualTableFilterTest(unittest.TestCase):
    def setUp(self):
        import tkinter as tk

        from steam_idle.virtual_table import VirtualTable

        self.root = tk.Tk()
        self.root.withdraw()
        self.table = VirtualTable(
            self.root,
            columns=(("rank", "#", 40, "e", False), ("name", "Name", 200, "w", True),
                     ("hours", "Hours", 80, "e", False)),
            height=5,
            column_filters=True,
        )
        self.table.frame.pack()
        self.items = [("a", "Portal 2", 3.5), ("b", "Half-Life", 12.0), ("c", "Portal Demo", 0.2)]
        self.seen = []

        def fmt(idx, it):
            self.seen.append(idx)
            return (idx + 1, it[1], f"{it[2]:.1f} h"), ()

        self.table.set_data(self.items, fmt, key_fn=lambda it: it[0])

    def tearDown(self):
        self.root.destroy()

    def test_filter_and_original_rank(self):
        self.table.set_filter("name", "portal !demo")
        self.assertEqual(self.table.total_rows, 1)
        self.assertEqual(self.table.unfiltered_rows, 3)
        self.assertTrue(self.table.filtered)
        values = self.table.tree.item(self.table._slot_iids[0], "values")
        self.assertEqual(str(values[0]), "1")  # rank of the full list, not of the filtered one

    def test_numbers_and_clear(self):
        self.table.set_filter("hours", ">1")
        self.assertEqual(self.table.total_rows, 2)
        self.table.clear_filters()
        self.assertEqual(self.table.total_rows, 3)
        self.assertFalse(self.table.filtered)

    def test_upsert_while_filtered(self):
        self.table.set_filter("name", "portal")
        self.table.upsert_by_key("d", ("d", "Portal 3", 1.0))
        self.assertEqual(self.table.total_rows, 3)
        self.assertEqual(self.table.unfiltered_rows, 4)
        self.table.upsert_by_key("a", ("a", "Something else", 1.0))
        self.assertEqual(self.table.total_rows, 2)

    def test_placeholder_is_not_a_filter(self):
        self.assertEqual(self.table._filter_vars["name"].get(), "🔍")
        self.assertFalse(self.table.filtered)


if __name__ == "__main__":
    unittest.main()
