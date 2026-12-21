"""v3.5.8: Windows .exe builds that Microsoft Defender mistakes less often for malware.

- PyInstaller is installed with a bootloader compiled from source (not the stock
  one that thousands of malware samples share), checked by packaging/check_bootloader.py.
- Every Windows .exe carries a version-info block (publisher Rheinwolf, product, version).
"""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "packaging" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


build = _load("build")
check_bootloader = _load("check_bootloader")


class VersionInfoTests(unittest.TestCase):
    def test_version_tuple_has_four_numbers(self):
        self.assertEqual(build.version_tuple("3.5.8"), (3, 5, 8, 0))
        self.assertEqual(build.version_tuple("4.0"), (4, 0, 0, 0))

    def test_text_names_rheinwolf_as_publisher(self):
        text = build.version_info_text("3.5.8", description="Steam Idle Automation (Portable)",
                                       original_filename="X.exe")
        self.assertIn("StringStruct('CompanyName', 'Rheinwolf')", text)
        self.assertIn("StringStruct('ProductName', 'Steam Idle Automation')", text)
        self.assertIn("StringStruct('FileVersion', '3.5.8')", text)
        self.assertIn("StringStruct('OriginalFilename', 'X.exe')", text)
        self.assertIn("filevers=(3, 5, 8, 0)", text)

    def test_text_is_valid_python_for_pyinstaller(self):
        # PyInstaller eval()s the file with its versioninfo classes; mimic that.
        names = ("VSVersionInfo", "FixedFileInfo", "StringFileInfo", "StringTable",
                 "StringStruct", "VarFileInfo", "VarStruct")
        env = {n: (lambda *a, **k: (a, k)) for n in names}
        text = build.version_info_text("3.5.8", description="It's \\ odd", original_filename="a.exe")
        eval(compile(text, "version.txt", "eval"), env)  # noqa: S307 - our own generated text

    def test_write_version_file(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            target = build.write_version_file("3.5.8", Path(tmp) / "sub" / "v.txt",
                                              description="d", original_filename="a.exe")
            self.assertIn("VSVersionInfo(", target.read_text(encoding="utf-8"))

    def test_windows_builds_pass_a_version_file(self):
        src = (ROOT / "packaging" / "build.py").read_text(encoding="utf-8")
        # portable + onedir (Setup) + x64 helper + Qt preview
        self.assertEqual(src.count("*_version_file_args("), 4)


class VersionFilePathTests(unittest.TestCase):
    def test_stays_inside_build_version(self):
        target = build.version_file_path("..\\..\\evil.exe" if sys.platform == "win32" else "../../evil.exe")
        self.assertEqual(target.parent, Path(build.VERSION_DIR))
        self.assertEqual(target.name, "evil.txt")
        self.assertEqual(build.version_file_path("A-Portable.exe").name, "A-Portable.txt")


class BootloaderCheckTests(unittest.TestCase):
    def test_stock_bootloader_is_refused(self):
        stock = {"run.exe": b"A", "runw.exe": b"B"}
        self.assertEqual(check_bootloader.compare(stock, stock), ["run.exe", "runw.exe"])

    def test_own_bootloader_passes(self):
        self.assertEqual(check_bootloader.compare({"run.exe": b"X", "runw.exe": b"Y"},
                                                  {"run.exe": b"A", "runw.exe": b"B"}), [])

    def test_missing_bootloader_is_refused(self):
        self.assertEqual(check_bootloader.compare({"run.exe": b"X"}, {"run.exe": b"A"}),
                         ["runw.exe (missing)"])


class WorkflowTests(unittest.TestCase):
    def _yml(self, name: str) -> str:
        return (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")

    def test_windows_builds_compile_their_own_bootloader(self):
        for name, expected in (("release.yml", 4), ("installer-check.yml", 1)):  # +2 ARM64 jobs (v3.6.1)
            text = self._yml(name)
            self.assertEqual(text.count('PYINSTALLER_COMPILE_BOOTLOADER = "1"'), expected, name)
            self.assertEqual(text.count("--no-binary pyinstaller"), expected, name)
            self.assertEqual(text.count("packaging/check_bootloader.py"), expected, name)
            # The old Windows steps installed the stock wheel; they must stay gone.
            self.assertNotIn("run: python -m pip install --upgrade pip pyinstaller cryptography", text, name)
            self.assertNotIn("python -m pip install --upgrade pip pyinstaller\n", text, name)

    def test_flutter_portable_gets_version_info(self):
        text = self._yml("release.yml")
        self.assertIn("build.py --version-file", text)
        self.assertIn('--version-file "$PWD\\build\\version\\$name.txt"', text)


if __name__ == "__main__":
    unittest.main()
