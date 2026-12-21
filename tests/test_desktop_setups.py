"""Linux and macOS combo Setups (v3.6.9): packaging/linux_setup.py builds a
self-extracting ``…-Linux-<arch>-Setup.run``, packaging/macos_setup.py a
``…-macOS-Setup.dmg``. The .run is built and run here for real (into a
temporary HOME); the .dmg needs macOS and is checked by the workflows."""

import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))

import linux_setup  # noqa: E402
import macos_setup  # noqa: E402

ARCH = "arm64" if platform.machine().lower() in ("aarch64", "arm64") else "x86_64"


def _fake_python_tar(tmp: Path, version: str) -> Path:
    name = f"SteamIdleAutomation-v{version}-Python-Tkinter-linux-{ARCH}"
    pkg = tmp / "py" / name
    pkg.mkdir(parents=True)
    (pkg / "install.sh").write_text(
        "#!/usr/bin/env bash\nset -e\n"
        'D="$HOME/.local/share/steam-idle-automation"\n'
        'mkdir -p "$D"\ncp "$(dirname "$0")/SteamIdleAutomation" "$D/"\n',
        encoding="utf-8",
    )
    (pkg / "SteamIdleAutomation").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    for f in pkg.iterdir():
        f.chmod(0o755)
    out = tmp / f"{name}.tar.gz"
    with tarfile.open(out, "w:gz") as tf:
        tf.add(pkg, arcname=name)
    return out


def _fake_flutter_bundle(tmp: Path) -> Path:
    bundle = tmp / "bundle"
    (bundle / "lib").mkdir(parents=True)
    (bundle / "data").mkdir()
    for exe in (linux_setup.FLUTTER_BIN, "steam_worker"):
        (bundle / exe).write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        (bundle / exe).chmod(0o755)
    return bundle


@unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("bash"), "needs Linux + bash")
class LinuxRunSetupTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        out = self.tmp / "out"
        py = _fake_python_tar(self.tmp, "9.9.9")
        fl = linux_setup.build_flutter_tar("9.9.9", ARCH, _fake_flutter_bundle(self.tmp), out)
        self.assertEqual(fl.name, f"SteamIdleAutomation-v9.9.9-Flutter-Dart-linux-{ARCH}.tar.gz")
        self.run_file = linux_setup.build_setup("9.9.9", ARCH, py, fl, out)
        self.home = self.tmp / "home"
        self.home.mkdir()

    def _run(self, *args, stdin=""):
        env = {**os.environ, "HOME": str(self.home), "DISPLAY": "", "WAYLAND_DISPLAY": ""}
        res = subprocess.run(["sh", str(self.run_file), *args], input=stdin, env=env,
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        return res.stdout

    def test_name_and_header(self):
        self.assertEqual(self.run_file.name, f"SteamIdleAutomation-v9.9.9-Linux-{ARCH}-Setup.run")
        head = self.run_file.read_bytes()[:2000]
        self.assertTrue(head.startswith(b"#!/bin/sh"))
        self.assertIn(b"__SIA_PAYLOAD_BELOW__", head)
        self.assertTrue(os.access(self.run_file, os.X_OK))

    def test_menu_install_then_update(self):
        first = self._run(stdin="2\n")
        self.assertIn("Flutter-Dart: new install (9.9.9)", first)
        flutter_dir = self.home / ".local/share/steam-idle-automation-flutter"
        self.assertTrue((flutter_dir / "steam_worker").is_file())
        self.assertFalse((self.home / ".local/share/steam-idle-automation").exists())
        self.assertEqual((flutter_dir / ".sia-version").read_text().strip(), "9.9.9")
        (flutter_dir / ".sia-version").write_text("9.9.8\n")
        second = self._run("--yes", "--all")
        self.assertIn("Flutter-Dart: update 9.9.8 → 9.9.9", second)
        self.assertIn("Python-Tkinter: new install (9.9.9)", second)
        self.assertTrue((self.home / ".local/share/applications/steam-idle-automation-flutter.desktop").is_file())


class MacSetupNamesTest(unittest.TestCase):
    def test_app_names_match_xcode_project(self):
        cfg = (ROOT / "flutter_preview/macos/Runner/Configs/AppInfo.xcconfig").read_text(encoding="utf-8")
        self.assertIn("PRODUCT_NAME = " + macos_setup.FLUTTER_APP.removesuffix(".app"), cfg)
        self.assertIn("PRODUCT_BUNDLE_IDENTIFIER = io.github.rheinwolf.steamidle.flutter", cfg)

    def test_release_ships_desktop_setups(self):
        wf = ((ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
              + (ROOT / ".github/workflows/mac-files.yml").read_text(encoding="utf-8")  # v3.9.4: Macs come later
              + (ROOT / "packaging/release_notes.py").read_text(encoding="utf-8"))  # v3.9.4: the links
        for needle in ("macos_setup.py setup", "linux_setup.py setup", "macOS-Setup.dmg",
                       "Linux-x86_64-Setup.run", "Linux-arm64-Setup.run"):
            with self.subTest(needle=needle):
                self.assertIn(needle, wf)


if __name__ == "__main__":
    unittest.main()
