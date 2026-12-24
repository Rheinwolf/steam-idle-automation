"""v3.4.0: extra windows open over the main window (same monitor), and the Free
Packages counters only call loaded titles "open" while the search still runs.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import window_memory  # noqa: E402


class LastPlaceTests(unittest.TestCase):
    """v4.5.6: the window that moves the folders, and everything while the program is next to the clock."""
    MAIN = window_memory.Monitor(0, 0, 3840, 2160, (0, 0, 3840, 2112), True, "MAIN")
    RIGHT = window_memory.Monitor(3840, 103, 2560, 1440, (3840, 103, 2560, 1392), False, "RIGHT")

    def saved(self, state="zoomed"):
        return window_memory.WindowState(4000, 200, 1040, 750, state, "RIGHT", [3840, 103, 2560, 1440])

    def test_centre_of_the_monitor_where_it_was_maximized(self) -> None:
        both = [self.MAIN, self.RIGHT]
        self.assertEqual(window_memory.last_place(self.saved(), both), self.RIGHT.work)
        self.assertEqual(window_memory.last_place(self.saved("normal"), both), (4000, 200, 1040, 750))

    def test_main_monitor_when_it_is_gone_or_was_never_saved(self) -> None:
        for state in ("zoomed", "normal"):
            self.assertEqual(window_memory.last_place(self.saved(state), [self.MAIN]), self.MAIN.work)
        self.assertEqual(window_memory.last_place(None, [self.RIGHT, self.MAIN]), self.MAIN.work)

    def test_never_beyond_the_edge(self) -> None:
        both, over = [self.MAIN, self.RIGHT], (6000, 1200, 300, 300)
        self.assertEqual(window_memory.keep_inside(6000, 1200, 800, 600, over, both), (5600, 895))
        self.assertEqual(window_memory.keep_inside(6000, 1200, 9000, 9000, over, both), (3840, 103))


if __name__ == "__main__":
    unittest.main()
