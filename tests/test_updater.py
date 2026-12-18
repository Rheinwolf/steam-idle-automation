"""Tests for the Python/Tkinter edition's own update check."""

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import updater  # noqa: E402

BODY = """Both editions in one release.

## 🐍 Python/Tkinter

- Python change one
- Python change two

## 🎯 Flutter/Dart

- Flutter change
"""

RELEASE = {
    "tag_name": "v2.9.1",
    "html_url": "https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.9.1",
    "body": BODY,
    "assets": [
        {"name": "SteamIdleAutomation-v2.9.1-Flutter-Dart-Setup.exe", "browser_download_url": "https://x/fd-setup"},
        {"name": "SteamIdleAutomation-v2.9.1-Flutter-Dart-Portable.zip", "browser_download_url": "https://x/fd-port"},
        {"name": "SteamIdleAutomation-v2.9.1-Python-Tkinter-Portable.exe", "browser_download_url": "https://x/py-port"},
        {"name": "SteamIdleAutomation-v2.9.1-Python-Tkinter-Setup.exe", "browser_download_url": "https://x/py-setup"},
    ],
}


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class UpdaterTests(unittest.TestCase):
    def test_version_compare(self):
        self.assertEqual(updater.parse_version("v2.10.3"), (2, 10, 3))
        self.assertEqual(updater.parse_version("2.8"), (2, 8, 0))
        self.assertEqual(updater.parse_version("nonsense"), (0, 0, 0))
        self.assertTrue(updater.is_newer("v2.10.0", "2.9.9"))
        self.assertFalse(updater.is_newer("v2.8.0", "2.8.0"))
        self.assertFalse(updater.is_newer("v2.7.9", "2.8.0"))

    def test_only_own_notes(self):
        notes = updater.edition_notes(BODY)
        self.assertIn("Python change one", notes)
        self.assertIn("Python change two", notes)
        self.assertNotIn("Flutter change", notes)

    def test_notes_without_sections_fall_back_to_whole_body(self):
        self.assertEqual(updater.edition_notes("just text"), "just text")

    def test_plain_text(self):
        self.assertEqual(updater.plain_text("### Fixed\n- **Bold** `code` [link](https://x)"),
                         "Fixed\n• Bold code link")

    def test_picks_own_files_only(self):
        info = updater.parse_release(RELEASE)
        self.assertEqual(info.version, "2.9.1")
        self.assertEqual(info.asset_for("Setup"), ("SteamIdleAutomation-v2.9.1-Python-Tkinter-Setup.exe", "https://x/py-setup"))
        self.assertEqual(info.asset_for("Portable")[1], "https://x/py-port")

    def test_check_for_update(self):
        opener = lambda req, timeout: _Resp(json.dumps(RELEASE).encode())  # noqa: E731
        self.assertIsNotNone(updater.check_for_update("2.8.0", opener=opener))
        self.assertIsNone(updater.check_for_update("2.9.1", opener=opener))

    def test_installed_copy_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(updater.is_installed_copy(Path(tmp)))
            (Path(tmp) / "installed.flag").write_text("")
            self.assertTrue(updater.is_installed_copy(Path(tmp)))


if __name__ == "__main__":
    unittest.main()
