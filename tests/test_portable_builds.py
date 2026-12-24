"""Portable editions for Linux (AppImage) and macOS (zipped .app)."""

from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config  # noqa: E402

RELEASE = (ROOT / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")


def _load_build():
    spec = importlib.util.spec_from_file_location("sia_build", ROOT / "packaging" / "build.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class OldEnoughLinuxTest(unittest.TestCase):
    """v4.7.0 was built on a newer Ubuntu and did not start on Ubuntu 24.04."""

    def setUp(self):
        self.build = _load_build()
        self.folder = Path(tempfile.mkdtemp())

    def put(self, name, *versions):
        (self.folder / name).write_bytes(b"\x7fELF\0" + b"\0".join(v.encode() for v in versions) + b"\0")

    def test_a_library_from_a_newer_system_stops_the_build(self):
        self.put("program", "GLIBC_2.2.5", "GLIBC_2.34")
        self.put("libglib.so", "GLIBC_2.9", "GLIBC_2.43")
        with self.assertRaisesRegex(RuntimeError, r"libglib\.so needs 2\.43"):
            self.build.check_glibc(self.folder)

    def test_the_promised_system_is_fine_and_other_files_do_not_count(self):
        self.put("program", "GLIBC_2.9", "GLIBC_2.39")
        (self.folder / "readme.txt").write_text("GLIBC_2.99", encoding="utf-8")
        self.build.check_glibc(self.folder)

    def test_an_empty_folder_is_not_taken_for_a_good_one(self):
        with self.assertRaises(RuntimeError):
            self.build.check_glibc(self.folder)

    def test_the_release_is_not_built_on_whatever_is_newest(self):
        job = RELEASE.split("  build-linux:\n", 1)[1].split("\n  build-linux-setup:", 1)[0]
        self.assertNotIn("os: ubuntu-latest", job)
        self.assertIn("os: ubuntu-24.04\n", job)


class AppImageFolderTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def _frozen(self, exe: Path, appimage: str):
        return [
            mock.patch.object(sys, "frozen", True, create=True),
            mock.patch.object(sys, "executable", str(exe)),
            mock.patch.object(sys, "platform", "linux"),
            mock.patch.dict(os.environ, {"APPIMAGE": appimage}),
        ]

    def _run(self, patches):
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        return config.app_dir()

    def test_app_dir_is_the_folder_of_the_appimage(self):
        image = self.tmp / "usb" / "SteamIdleAutomation.AppImage"
        image.parent.mkdir()
        image.write_bytes(b"")
        mount = self.tmp / ".mount_abc" / "usr" / "lib" / "steam-idle-automation"
        mount.mkdir(parents=True)
        got = self._run(self._frozen(mount / "SteamIdleAutomation", str(image)))
        self.assertEqual(got, image.parent.resolve())

    def test_stale_appimage_variable_is_ignored(self):
        exe_dir = self.tmp / "onedir"
        exe_dir.mkdir()
        got = self._run(self._frozen(exe_dir / "SteamIdleAutomation", str(self.tmp / "gone.AppImage")))
        self.assertEqual(got, exe_dir.resolve())


class PortableBuildTest(unittest.TestCase):
    def test_build_script_has_portable_builders(self):
        build = _load_build()
        self.assertTrue(callable(build.build_linux_appimage))
        self.assertTrue(callable(build.build_macos_portable_zip))
        self.assertIn('exec "$HERE/usr/lib/steam-idle-automation/SteamIdleAutomation"', build.APPRUN)

    def test_release_uploads_and_links_portable_files(self):
        self.assertIn("-Python-Tkinter-linux-${{ matrix.tar_arch }}-Portable.AppImage", RELEASE)
        mac = (ROOT / ".github/workflows/mac-files.yml").read_text(encoding="utf-8")  # v3.9.4: added after the release
        self.assertIn("-Python-Tkinter-macos-arm64-Portable.zip", mac)
        # since v3.6.7 every single file is in the All-Files ZIP
        self.assertIn("pack_all_files.sh", RELEASE)
        self.assertIn("appimagetool", RELEASE)


if __name__ == "__main__":
    unittest.main()
