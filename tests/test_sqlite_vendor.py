"""v3.7.6: the SQLite both apps ship is pinned in third_party/sqlite (offline checks)."""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "packaging"))

import sqlite_latest  # noqa: E402


class SqliteVendorTests(unittest.TestCase):
    def test_amalgamation_matches_pinned_version(self) -> None:
        pinned = json.loads((ROOT / "third_party" / "sqlite" / "VERSION.json").read_text(encoding="utf-8"))
        self.assertRegex(pinned["version"], r"^3\.\d+\.\d+$")
        # sqlite3.c/.h are fetched before Flutter builds, never committed (code scanning)
        ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("third_party/sqlite/sqlite3.c", ignored)
        self.assertIn("third_party/sqlite/sqlite3.h", ignored)
        for name in ("sqlite3.c", "sqlite3.h"):
            path = ROOT / "third_party" / "sqlite" / name
            if path.exists():  # fetched: must be the pinned version
                self.assertTrue(sqlite_latest._has_version(path, pinned["version"]), name)
        for key in ("amalgamation", "dll-x64", "dll-arm64"):
            self.assertRegex(pinned["files"][key]["sha3"], r"^[0-9a-f]{64}$")
            self.assertIn(pinned["version"].replace(".", "")[:3], pinned["files"][key]["url"])

    def test_flutter_compiles_the_vendored_sqlite(self) -> None:
        pubspec = (ROOT / "flutter_preview" / "pubspec.yaml").read_text(encoding="utf-8")
        self.assertRegex(pubspec, r"(?m)^hooks:\n  user_defines:\n    sqlite3:\n      source: source\n"
                                  r"      path: \.\./third_party/sqlite/sqlite3\.c$")

    def test_download_page_parser(self) -> None:
        html = "\n".join([
            "PRODUCT,VERSION,RELATIVE-URL,SIZE-IN-BYTES,SHA3-HASH",
            "PRODUCT,3.99.1,2030/sqlite-amalgamation-3990100.zip,1," + "a" * 64,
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
