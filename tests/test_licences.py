"""v4.1.9: every PC package carries the licences of what is in it (packaging/licences.py, steam_idle.licences)."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock

from steam_idle import licences as inside

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))
import licences  # noqa: E402

HAVE_PARTS = all(importlib.util.find_spec(name) for name in ("PySide6", "qfluentwidgets", "cryptography", "qrcodegen"))


class FolderTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    @unittest.skipUnless(HAVE_PARTS, "needs the packages of the finished program")
    def test_every_part_is_there(self):
        folder = licences.write(self.tmp / "licenses", "1.2.3")
        start = {"LICENSE.txt": "MIT License", "GPL-3.0.txt": "GNU GENERAL PUBLIC LICENSE", "LGPL-3.0.txt": "GNU LESSER GENERAL PUBLIC LICENSE",
                 "python/LICENSE.txt": "PYTHON SOFTWARE FOUNDATION LICENSE", "qrcodegen/LICENSE.md": "Nayuki", "openssl/LICENSE.txt": "Apache License"}
        for name, words in start.items():
            self.assertIn(words, (folder / name).read_text(encoding="utf-8", errors="replace"), name)
        overview = (folder / inside.OVERVIEW).read_text(encoding="utf-8")
        self.assertIn("/tree/v1.2.3", overview)
        for part in ("PySide6 ", "shiboken6 ", "PySide6-Fluent-Widgets ", "PySideSix-Frameless-Window ", "cryptography ", "Python ", "OpenSSL", "SQLite", "qrcodegen"):
            self.assertIn("\n" + part, overview)
        for line in overview.splitlines():
            if ', folder "' in line:
                self.assertTrue(any((folder / line.split(', folder "')[1].rstrip('"')).iterdir()), line)

    def test_the_paid_licence_of_qt_stays_out(self):
        """PySide6 for Windows brings nothing else, and the program is not under it."""
        names = [PurePosixPath("x-1.dist-info/licenses") / name for name in ("LicenseRef-Qt-Commercial.txt", "LICENSE")]
        dist = mock.Mock(files=names, locate_file=lambda f: self.tmp / f)
        self.assertEqual([p.name for p in licences.licence_files(dist)], ["LICENSE"])

    def test_without_the_gpl_nothing_is_built(self):
        with mock.patch.object(licences, "parts", return_value={}), self.assertRaises(SystemExit):
            licences.write(self.tmp / "licenses", "1.2.3")

    def test_lines_that_do_not_count(self):
        for line in ("", "# PySide6", 'pytest ; extra == "test"', "no-such-package-here==1"):
            self.assertEqual(licences.wanted_here(line), "")

    def test_the_program_finds_the_folder(self):
        self.assertIsNone(inside.folder())          # started from the source
        for place in ("program", "inside"):
            (self.tmp / place / inside.FOLDER).mkdir(parents=True)
        with mock.patch.object(sys, "frozen", True, create=True), mock.patch.object(sys, "executable", str(self.tmp / "program" / "x.exe")), \
                mock.patch.object(sys, "_MEIPASS", str(self.tmp / "inside"), create=True):
            self.assertIsNone(inside.folder())      # an empty folder is none
            for place in ("inside", "program"):
                (self.tmp / place / inside.FOLDER / inside.OVERVIEW).write_text("x")
                self.assertEqual(inside.folder().resolve(), (self.tmp / place / inside.FOLDER).resolve())


if __name__ == "__main__":
    unittest.main()
