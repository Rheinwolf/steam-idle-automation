"""v2.7.0: Free Packages list order, status tabs and the shared sort keys (parity with Flutter)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle.config import Settings, load_settings, save_settings  # noqa: E402
from steam_idle.freepackages import (  # noqa: E402
    CLAIM_CLAIMING, CLAIM_OK, CLAIM_OWNED, CLAIM_SKIPPED, SORT_MOST_ACHIEVEMENTS,
    STATUS_TAB_ALL, STATUS_TAB_CLAIMED, STATUS_TAB_OPEN, STATUS_TAB_SKIPPED, VIEW_SORTS,
    FreeItem, count_status_tabs, filter_status_tab, normalize_view_sort, scan_sort_for,
    sort_view_entries,
)


def _rows() -> list[tuple]:
    return [
        (FreeItem(appid=30, name="Charlie", achievements=5), CLAIM_CLAIMING, ""),
        (FreeItem(appid=10, name="alpha", achievements=None), "waiting", ""),
        (FreeItem(appid=20, name="Bravo", achievements=50), "waiting", ""),
        (FreeItem(appid=40, name="Delta", achievements=0), CLAIM_OK, ""),
        (FreeItem(subid=99, name="Echo"), CLAIM_SKIPPED, "Manuell übersprungen"),
        (FreeItem(appid=50, name="Foxtrot", achievements=12), CLAIM_OWNED, "already in library"),
    ]


def _names(rows: list[tuple]) -> list[str]:
    return [r[0].display_name for r in rows]


class ViewSortTests(unittest.TestCase):
    def test_same_eight_choices_as_flutter(self) -> None:
        self.assertEqual(
            set(VIEW_SORTS),
            {"achievements_desc", "achievements_asc", "name_asc", "name_desc",
             "appid_desc", "appid_asc", "status", "random"},
        )
        self.assertEqual(normalize_view_sort("Released_DESC"), "achievements_desc")

    def test_orders(self) -> None:
        rows = _rows()
        self.assertEqual(_names(sort_view_entries(rows, "status")), _names(rows))
        self.assertEqual(_names(sort_view_entries(rows, "achievements_desc"))[:3], ["Bravo", "Foxtrot", "Charlie"])
        # Unknown counts always go last
        self.assertEqual(_names(sort_view_entries(rows, "achievements_desc"))[-2:], ["alpha", "Echo"])
        self.assertEqual(_names(sort_view_entries(rows, "achievements_asc"))[0], "Delta")
        self.assertEqual(_names(sort_view_entries(rows, "name_asc")),
                         ["alpha", "Bravo", "Charlie", "Delta", "Echo", "Foxtrot"])
        self.assertEqual(_names(sort_view_entries(rows, "name_desc"))[0], "Foxtrot")
        self.assertEqual(_names(sort_view_entries(rows, "appid_desc"))[:2], ["Foxtrot", "Delta"])
        # SubID-only packages (no AppID) go last in both AppID orders
        self.assertEqual(_names(sort_view_entries(rows, "appid_asc"))[-1], "Echo")
        self.assertEqual(_names(sort_view_entries(rows, "appid_desc"))[-1], "Echo")

    def test_random_is_stable_per_seed(self) -> None:
        rows = _rows()
        a = _names(sort_view_entries(rows, "random", seed=7))
        self.assertEqual(a, _names(sort_view_entries(rows, "random", seed=7)))
        self.assertEqual(sorted(a), sorted(_names(rows)))


class StatusTabTests(unittest.TestCase):
    def test_counts_and_filter(self) -> None:
        rows = _rows()
        counts = count_status_tabs(rows)
        self.assertEqual(counts, {STATUS_TAB_ALL: 6, STATUS_TAB_OPEN: 3, STATUS_TAB_CLAIMED: 2, STATUS_TAB_SKIPPED: 1})
        self.assertEqual(_names(filter_status_tab(rows, STATUS_TAB_OPEN)), ["Charlie", "alpha", "Bravo"])
        self.assertEqual(_names(filter_status_tab(rows, STATUS_TAB_CLAIMED)), ["Delta", "Foxtrot"])
        self.assertEqual(_names(filter_status_tab(rows, STATUS_TAB_SKIPPED)), ["Echo"])
        self.assertEqual(len(filter_status_tab(rows, "nonsense")), 6)


class ScanOrderTests(unittest.TestCase):
    def test_scan_sort_keeps_old_default(self) -> None:
        # Default (most achievements, relevance) behaves exactly like before v2.7.0
        self.assertEqual(scan_sort_for("achievements_desc", ""), SORT_MOST_ACHIEVEMENTS)
        self.assertEqual(scan_sort_for("name_asc", ""), "")
        self.assertEqual(scan_sort_for("achievements_desc", "Released_DESC"), "Released_DESC")
        self.assertEqual(scan_sort_for("status", "Reviews_DESC"), "Reviews_DESC")
        self.assertEqual(scan_sort_for("status", "bogus"), "")


class ConfigMigrationTests(unittest.TestCase):
    def _load(self, data: dict) -> Settings:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "config.json"
            p.write_text(json.dumps(data), encoding="utf-8")
            return load_settings(p)

    def test_old_store_order_moves_to_its_own_key(self) -> None:
        s = self._load({"free_sort_by": "Released_DESC"})
        self.assertEqual((s.free_sort_by, s.free_store_sort_by), ("status", "Released_DESC"))
        s = self._load({"free_sort_by": ""})
        self.assertEqual((s.free_sort_by, s.free_store_sort_by), ("status", ""))
        s = self._load({"free_sort_by": "achievements_desc"})
        self.assertEqual((s.free_sort_by, s.free_store_sort_by), ("achievements_desc", ""))

    def test_values_written_by_flutter_are_kept(self) -> None:
        s = self._load({"free_sort_by": "name_desc", "free_store_sort_by": "Reviews_DESC"})
        self.assertEqual((s.free_sort_by, s.free_store_sort_by), ("name_desc", "Reviews_DESC"))
        s = self._load({"free_sort_by": "???", "free_store_sort_by": "???"})
        self.assertEqual((s.free_sort_by, s.free_store_sort_by), ("achievements_desc", ""))

    def test_save_keeps_keys_of_the_flutter_app(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "config.json"
            p.write_text(json.dumps({"ui_theme": "neon", "language": "de", "max_parallel": 3}), encoding="utf-8")
            s = load_settings(p)
            s.max_parallel = 7
            save_settings(s, p)
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(data["ui_theme"], "neon")
            self.assertEqual(data["max_parallel"], 7)
            self.assertEqual(data["free_sessionid"], "")


if __name__ == "__main__":
    unittest.main()
