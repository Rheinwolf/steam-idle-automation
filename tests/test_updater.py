"""Tests for the Python/Tkinter edition's own update check."""

import io
import json
import sys
import tempfile
import time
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
        # endless digits (broken file): fast and without an exception
        start = time.perf_counter()
        self.assertEqual(updater.parse_version("0" * 200_000), (0, 0, 0))
        self.assertEqual(updater.parse_version("9" * 5_000 + ".1"), (0, 0, 0))
        self.assertLess(time.perf_counter() - start, 1.0)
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

    def test_window_shows_shared_and_own_changes(self):
        """v3.9.3: the shared section (since v3.6.4) was cut away, the window said "No individual changes"."""
        body = ("## ✨ What's new in both programs\n\n### Fixed\n- Shared change\n\n"
                "## 🐍 Python/Tkinter\n\n**Single files**: in the ZIP\n\n- Own change\n\n"
                "## 🎯 Flutter/Dart\n\n- Flutter change\n")
        notes = updater.parse_release({"tag_name": "v3.9.3", "body": body}).notes
        self.assertLess(notes.index("Shared change"), notes.index("Own change"))
        self.assertNotIn("Flutter change", notes)
        self.assertNotIn("Single files", notes)

    def test_window_notes_without_a_shared_section(self):
        self.assertEqual(updater.release_notes(BODY), updater.edition_notes(BODY))
        self.assertEqual(updater.release_notes("just text"), "just text")

    def test_picks_own_files_only(self):
        info = updater.parse_release(RELEASE)
        self.assertEqual(info.version, "2.9.1")
        self.assertEqual(info.asset_for("Setup", arm64=False), ("SteamIdleAutomation-v2.9.1-Python-Tkinter-Setup.exe", "https://x/py-setup"))
        self.assertEqual(info.asset_for("Portable", arm64=False)[1], "https://x/py-port")

    def test_windows_arm64_build_picks_arm64_files_only(self):
        info = updater.ReleaseInfo(version="3.6.1", page_url="", assets={
            "SteamIdleAutomation-v3.6.1-Python-Tkinter-Setup.exe": "https://x/x64-setup",
            "SteamIdleAutomation-v3.6.1-Python-Tkinter-windows-arm64-Setup.exe": "https://x/arm-setup",
            "SteamIdleAutomation-v3.6.1-Python-Tkinter-Portable.exe": "https://x/x64-port",
            "SteamIdleAutomation-v3.6.1-Python-Tkinter-windows-arm64-Portable.exe": "https://x/arm-port",
        })
        self.assertEqual(info.asset_for("Setup", arm64=True)[1], "https://x/arm-setup")
        self.assertEqual(info.asset_for("Portable", arm64=True)[1], "https://x/arm-port")
        self.assertEqual(info.asset_for("Setup", arm64=False)[1], "https://x/x64-setup")
        self.assertEqual(info.asset_for("Portable", arm64=False)[1], "https://x/x64-port")
        # an older release without ARM64 files offers the ARM64 build nothing
        old = updater.ReleaseInfo(version="3.6.0", page_url="", assets={
            "SteamIdleAutomation-v3.6.0-Python-Tkinter-Setup.exe": "https://x/old"})
        self.assertIsNone(old.asset_for("Setup", arm64=True))

    def test_one_windows_setup_for_both_programs(self):
        """v3.6.7: the release carries ONE Windows Setup (x64 + ARM64, both
        programs); every build updates with it. The single files are in a ZIP."""
        info = updater.ReleaseInfo(version="3.6.7", page_url="", assets={
            "SteamIdleAutomation-v3.6.7-Windows-Setup.exe": "https://x/win",
            "SteamIdleAutomation-v3.6.7-All-Files.zip": "https://x/all",
            "SteamIdleAutomation-v3.6.7-Python-Tkinter-windows-x64-Update.zip": "https://x/upd",
        })
        for arm in (False, True):
            self.assertEqual(info.asset_for("Setup", arm64=arm), ("SteamIdleAutomation-v3.6.7-Windows-Setup.exe", "https://x/win"))
        self.assertIsNone(info.asset_for("Portable", arm64=False))

    def test_update_file_with_the_old_and_the_new_name(self):
        """v5.0.9: once no old version is around any more, "Python-Tkinter" can go from this name too."""
        for middle in ("-Python-Tkinter", ""):
            names = {arch: f"SteamIdleAutomation-v5.0.9{middle}-windows-{arch}-Update.zip" for arch in ("x64", "arm64")}
            info = updater.ReleaseInfo(version="5.0.9", page_url="", assets={
                "SteamIdleAutomation-v5.0.9-Windows-x64-Portable.zip": "https://x/p",
                "SteamIdleAutomation-v5.0.9-Flutter-Dart-windows-x64-Update.zip": "https://x/f",
                **{n: "https://x/u" for n in names.values()}})
            self.assertEqual([info.asset_for("Update", arm64=a)[0] for a in (False, True)], [names["x64"], names["arm64"]])
            self.assertIsNone(info.asset_for("Portable", arm64=False))

    def test_check_for_update(self):
        older = {**RELEASE, "tag_name": "v2.9.0", "prerelease": True}
        answer = [older, RELEASE, {**RELEASE, "tag_name": "v3.0.0", "draft": True}]
        opener = lambda req, timeout: _Resp(json.dumps(answer).encode())  # noqa: E731
        found = updater.look(lambda _r: True, current="2.8.0", opener=opener)
        self.assertEqual([(r.version, r.unfinished) for r in found.releases], [("2.9.1", False), ("2.9.0", True)])
        self.assertEqual(found.offer.version, "2.9.1")
        self.assertIsNone(updater.look(lambda _r: True, current="2.9.1", opener=opener).offer)

    def test_installed_copy_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(updater.is_installed_copy(Path(tmp)))
            (Path(tmp) / "installed.flag").write_text("")
            self.assertTrue(updater.is_installed_copy(Path(tmp)))


class _DlResp(io.BytesIO):
    def __init__(self, data: bytes, url: str):
        super().__init__(data)
        self._url = url
        self.headers = {"Content-Length": str(len(data))}

    def geturl(self):
        return self._url

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class DownloadSecurityTests(unittest.TestCase):
    URL = "https://github.com/Rheinwolf/steam-idle-automation/releases/download/v9.9.9/x.exe"

    def _opener(self, data: bytes, final_url: str = ""):
        return lambda req, timeout=0: _DlResp(data, final_url or req.full_url)

    def test_digest_is_read_from_release(self):
        import hashlib
        h = hashlib.sha256(b"abc").hexdigest()
        rel = dict(RELEASE)
        rel["assets"] = [dict(RELEASE["assets"][3], digest="sha256:" + h), RELEASE["assets"][2]]
        info = updater.parse_release(rel)
        self.assertEqual(info.digests, {"SteamIdleAutomation-v2.9.1-Python-Tkinter-Setup.exe": h})

    def test_matching_checksum_is_accepted(self):
        import hashlib
        data = b"installer bytes"
        path = updater.download(self.URL, "SIA-Setup.exe", sha256=hashlib.sha256(data).hexdigest(),
                                opener=self._opener(data))
        self.assertEqual(path.read_bytes(), data)
        self.assertEqual(path.name, "SIA-Setup.exe")

    def test_wrong_checksum_is_rejected_and_deleted(self):
        with self.assertRaises(updater.UpdateVerifyError):
            updater.download(self.URL, "SIA-Setup.exe", sha256="0" * 64, opener=self._opener(b"evil"))

    def test_untrusted_hosts_are_refused(self):
        for url in ("http://github.com/x.exe", "https://evil.example/x.exe",
                    "https://github.com.evil.example/x.exe", "file:///C:/x.exe"):
            with self.assertRaises(updater.UpdateVerifyError, msg=url):
                updater.download(url, "x.exe", opener=self._opener(b"x"))

    def test_redirect_to_untrusted_host_is_refused(self):
        with self.assertRaises(updater.UpdateVerifyError):
            updater.download(self.URL, "x.exe", opener=self._opener(b"x", "https://evil.example/x.exe"))

    def test_unsafe_names_are_refused(self):
        for name in ("..", "dir/..", "", ".hidden", "a..exe", "x y.exe"):
            with self.assertRaises(updater.UpdateVerifyError, msg=name):
                updater.safe_file_name(name)
        self.assertEqual(updater.safe_file_name("dir/SIA-v1.2.3-Setup.exe"), "SIA-v1.2.3-Setup.exe")
        # Folders are cut off, so a name can never climb out of the download folder.
        self.assertEqual(updater.safe_file_name("..\\..\\Startup\\x.exe"), "x.exe")


if __name__ == "__main__":
    unittest.main()
