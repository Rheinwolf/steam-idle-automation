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
        for name in ("-Python-Tkinter-linux-${{ matrix.tar_arch }}-Portable.AppImage",
                     "-Python-Tkinter-macos-arm64-Portable.zip"):
            self.assertIn(name, RELEASE)
        for link in ("-Python-Tkinter-linux-x86_64-Portable.AppImage",
                     "-Python-Tkinter-linux-arm64-Portable.AppImage",
                     "-Python-Tkinter-macos-arm64-Portable.zip"):
            self.assertIn("${dl}" + link, RELEASE)
        self.assertIn("appimagetool", RELEASE)


if __name__ == "__main__":
    unittest.main()
