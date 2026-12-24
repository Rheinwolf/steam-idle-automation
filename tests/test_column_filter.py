"""Column search boxes: matching rules and the VirtualTable filter."""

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


if __name__ == "__main__":
    unittest.main()
