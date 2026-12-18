"""Checks the combo Setup (packaging/installer_combo.iss) against the two
normal Setups: it must update exactly the programs they install."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packaging"


def app_id(iss: str) -> str:
    match = re.search(r"^AppId=\{(\{[0-9A-F-]+\})", iss, re.M)
    assert match, "AppId missing"
    return match.group(1)


def define(iss: str, name: str) -> str:
    match = re.search(rf'^#define {name} "([^"]+)"', iss, re.M)
    assert match, f"#define {name} missing"
    return match.group(1)


class ComboInstallerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.combo = (PACK / "installer_combo.iss").read_text(encoding="utf-8")
        cls.py = (PACK / "installer.iss").read_text(encoding="utf-8")
        cls.fl = (PACK / "installer_flutter.iss").read_text(encoding="utf-8")

    def test_app_ids_match_the_single_setups(self):
        self.assertEqual(define(self.combo, "PyAppId"), app_id(self.py))
        self.assertEqual(define(self.combo, "FlutterAppId"), app_id(self.fl))

    def test_combo_has_its_own_app_id(self):
        self.assertNotIn(app_id(self.combo), {app_id(self.py), app_id(self.fl)})

    def test_exe_names_match(self):
        self.assertEqual(define(self.combo, "PyExe"), define(self.py, "AppExeName"))
        self.assertEqual(define(self.combo, "FlutterExe"), define(self.fl, "AppExeName"))

    def test_sub_setup_names_match_release_assets(self):
        self.assertIn("-Python-Tkinter-Setup.exe", self.combo)
        self.assertIn("-Flutter-Dart-Setup.exe", self.combo)
        self.assertIn("OutputBaseFilename=SteamIdleAutomation-v{#AppVersion}-Combo-Setup", self.combo)

    def test_combo_installs_nothing_itself(self):
        self.assertIn("CreateAppDir=no", self.combo)
        self.assertIn("Uninstallable=no", self.combo)

    def test_sub_setups_accept_install_mode_on_command_line(self):
        for iss in (self.py, self.fl, self.combo):
            self.assertIn("PrivilegesRequiredOverridesAllowed=dialog commandline", iss)

    def test_single_setups_are_updaters_too(self):
        for iss in (self.py, self.fl):
            self.assertIn('#include "update_mode.isi"', iss)
            key = re.search(r'^#define UninstallKey "(\{[0-9A-F-]+\})_is1"', iss, re.M)
            self.assertIsNotNone(key)
            self.assertEqual(key.group(1), app_id(iss))
        mode = (PACK / "update_mode.isi").read_text(encoding="utf-8")
        for page in ("wpLicense", "wpSelectDir", "wpSelectProgramGroup", "wpSelectTasks"):
            self.assertIn(page, mode)

    def test_updaters_do_not_pick_the_combo_setup(self):
        name = "SteamIdleAutomation-v9.9.9-Combo-Setup.exe".lower()
        self.assertNotIn("python-tkinter", name)
        self.assertNotIn("flutter-dart", name)


if __name__ == "__main__":
    unittest.main()
