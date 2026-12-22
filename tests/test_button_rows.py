"""v4.1.3: buttons that do not fit side by side move to the next line instead of being cut off."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import button_rows  # noqa: E402


class PlanTest(unittest.TestCase):
    def test_words_wrap_like_in_a_sentence(self):
        self.assertEqual(button_rows.plan([100, 100, 100], 300), [0, 0, 0])
        self.assertEqual(button_rows.plan([100, 100, 100], 299), [0, 0, 1])
        self.assertEqual(button_rows.plan([500, 100], 300), [0, 1])  # one too wide gets a line of its own
        self.assertEqual(button_rows.plan([], 300), [])


class WindowTest(unittest.TestCase):
    def setUp(self):
        try:
            import tkinter as tk
            from tkinter import ttk
            self.root = tk.Tk()
        except Exception as exc:  # noqa: BLE001 - no Tk or no screen
            self.skipTest(f"no window: {exc}")
        self.addCleanup(self.root.destroy)
        self.row = ttk.Frame(self.root)
        self.row.pack(fill="x")
        self.buttons = [ttk.Button(self.row, text=f"Schaltfläche {i}") for i in range(5)]
        for b in self.buttons[:4]:
            b.pack(side="left", padx=(6, 0))
        self.buttons[4].pack(side="right")
        button_rows.wrap(self.row)

    def lines(self, width):
        self.root.geometry(f"{width}x300")
        for _ in range(5):
            self.root.update()
        for b in self.buttons:
            self.assertGreaterEqual(b.winfo_width(), b.winfo_reqwidth(), f"cut at {width}")
        return len({b.winfo_rooty() for b in self.buttons})

    def test_every_button_stays_whole(self):
        self.assertEqual(self.lines(1100), 1)
        self.assertGreater(self.lines(300), 1)
        self.assertEqual(self.lines(1100), 1)  # and back again


if __name__ == "__main__":
    unittest.main()
