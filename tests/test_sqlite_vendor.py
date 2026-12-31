"""v1.3.3: the SQLite the Windows program ships is pinned in third_party/sqlite (offline checks)."""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "packaging"))

import sqlite_latest  # noqa: E402


class SqliteVendorTests(unittest.TestCase):
    def test_pinned_version(self) -> None:
        pinned = json.loads((ROOT / "packaging" / "third_party" / "sqlite" / "VERSION.json").read_text(encoding="utf-8"))
        self.assertRegex(pinned["version"], r"^3\.\d+\.\d+$")
        self.assertEqual(sorted(pinned["files"]), ["dll-arm64", "dll-x64"])
        for entry in pinned["files"].values():
            self.assertRegex(entry["sha3"], r"^[0-9a-f]{64}$")
            self.assertIn(pinned["version"].replace(".", "")[:3], entry["url"])

    def test_download_page_parser(self) -> None:
        html = "\n".join([
            "PRODUCT,VERSION,RELATIVE-URL,SIZE-IN-BYTES,SHA3-HASH",
            "PRODUCT,3.99.1,2030/sqlite-amalgamation-3990100.zip,1," + "a" * 64,  # not used
            "PRODUCT,3.99.1,2030/sqlite-dll-win-x64-3990100.zip,1," + "b" * 64,
            "PRODUCT,3.99.1,2030/sqlite-dll-win-arm64-3990100.zip,1," + "c" * 64,
        ])
        info = sqlite_latest.parse_downloads(html)
        self.assertEqual(info["version"], "3.99.1")
        self.assertEqual(info["files"]["dll-arm64"]["url"], "2030/sqlite-dll-win-arm64-3990100.zip")
        with self.assertRaises(ValueError):
            sqlite_latest.parse_downloads("<html></html>")
        self.assertLess(sqlite_latest._vtuple("3.9.0"), sqlite_latest._vtuple("3.10.0"))


if __name__ == "__main__":
    unittest.main()
