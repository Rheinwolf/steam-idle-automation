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


# AppIds already shipped to users. Inno Setup finds an existing installation
# (update in place, uninstaller, "is it running?") only through this id: a
# changed value would install a second copy next to the old one. Values from
# v2.7.2 (#51, Python), v2.6.0 (#48, Flutter) and v3.0.1 (#57, combo).
PUBLISHED_APP_IDS = {
    "installer.iss": "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}",
    "installer_flutter.iss": "{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}",
    "installer_combo.iss": "{5C1A9E3D-2B47-4F80-9D6A-8E4B3C7F1A25}",
}


class PublishedAppIdTest(unittest.TestCase):
    def test_app_ids_never_change(self):
        for name, expected in PUBLISHED_APP_IDS.items():
            with self.subTest(setup=name):
                iss = (PACK / name).read_text(encoding="utf-8")
                self.assertEqual(app_id(iss), expected)

    def test_app_ids_are_distinct(self):
        self.assertEqual(len(set(PUBLISHED_APP_IDS.values())), len(PUBLISHED_APP_IDS))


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
        self.assertIn("-Python-Tkinter-windows-arm64-Setup.exe", self.combo)
        self.assertIn("-Flutter-Dart-windows-arm64-Setup.exe", self.combo)
        self.assertIn("OutputBaseFilename={#Base}-Windows-Setup", self.combo)

    def test_combo_installs_nothing_itself(self):
        self.assertIn("CreateAppDir=no", self.combo)
        self.assertIn("Uninstallable=no", self.combo)

    def test_sub_setups_accept_install_mode_on_command_line(self):
        for iss in (self.py, self.fl):
            self.assertIn("PrivilegesRequiredOverridesAllowed=dialog commandline", iss)
        # v3.6.7: no install-mode or language question before the Setup window
        self.assertIn("PrivilegesRequiredOverridesAllowed=commandline", self.combo)
        self.assertIn("ShowLanguageDialog=no", self.combo)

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
        name = "SteamIdleAutomation-v9.9.9-Windows-Setup.exe".lower()
        self.assertNotIn("python-tkinter", name)
        self.assertNotIn("flutter-dart", name)


if __name__ == "__main__":
    unittest.main()


class SetupSmartsTest(unittest.TestCase):
    """v3.4.2: running program is closed first, desktop shortcut is kept or
    removed on update, optional "Design Alpha" look."""

    @classmethod
    def setUpClass(cls):
        cls.combo = (PACK / "installer_combo.iss").read_text(encoding="utf-8")
        cls.py = (PACK / "installer.iss").read_text(encoding="utf-8")
        cls.fl = (PACK / "installer_flutter.iss").read_text(encoding="utf-8")
        cls.update = (PACK / "update_mode.isi").read_text(encoding="utf-8")
        cls.close = (PACK / "close_running.isi").read_text(encoding="utf-8")
        cls.design = (PACK / "design.isi").read_text(encoding="utf-8")

    def test_every_setup_checks_for_a_running_program(self):
        self.assertIn('#include "close_running.isi"', self.update)
        self.assertIn('#include "close_running.isi"', self.combo)
        self.assertIn("<event('InitializeSetup')>", self.update)
        self.assertIn("<event('PrepareToInstall')>", self.update)
        self.assertIn("<event('InitializeSetup')>", self.combo)

    def test_close_lists_cover_gui_and_workers(self):
        py = define(self.py, "CloseExes").split(",")
        self.assertEqual(py[0], define(self.py, "AppExeName"))
        self.assertIn("steam_worker_x64.exe", py)  # x64 Steam helper of the ARM64 build (v3.6.1)
        fl = define(self.fl, "CloseExes").split(",")
        self.assertEqual(fl[0], define(self.fl, "AppExeName"))
        self.assertIn("steam_worker.exe", fl)
        for exe in ("{#PyExe}", "{#FlutterExe}", "steam_worker.exe"):
            self.assertIn(exe, self.combo)

    def test_close_is_polite_first_then_firm(self):
        self.assertIn("SiaPoliteWaitMs", self.close)
        self.assertIn("'/F '", self.close)
        # only copies from the installed folder are closed
        self.assertIn("ExecutablePath", self.close)

    def test_desktop_shortcut_kept_or_removed_on_update(self):
        self.assertIn('Name: "{autodesktop}\\{#ShortName}.lnk"; Tasks: not desktopicon', self.update)
        self.assertNotIn("(PageID = wpSelectTasks)", self.update)
        self.assertIn("KeepDesktopIcon", self.update)
        self.assertIn('/MERGETASKS="!desktopicon"', self.combo)
        for iss in (self.py, self.fl):
            self.assertIn("#define ShortName", iss)

    def test_design_alpha_is_optional_and_complete(self):
        for iss in (self.py, self.fl):
            self.assertIn('#include "design.isi"', iss)
            self.assertIn("{#DesignSuffix}", iss)
            self.assertNotIn("\nWizardStyle=", iss)
        self.assertIn("#ifdef DesignAlpha", self.design)
        self.assertIn("WizardStyle=modern\n", self.design)
        for name in re.findall(r"installer_art\\([\w@]+\.png)", self.design):
            self.assertTrue((PACK / "installer_art" / name).is_file(), name)
        # v3.4.4: live list of copied files instead of the spinner
        self.assertIn("procedure DesignFileCopied", self.design)
        self.assertNotIn("spin", self.design.lower())
        for iss in (self.py, self.fl):
            self.assertIn('#define DesignFileHook "; AfterInstall: DesignFileCopied"', iss)
            self.assertIn("{#DesignFileHook}", iss)


class WindowsSetupTest(unittest.TestCase):
    """v3.6.7: one Windows Setup for both programs and both architectures,
    with the animated Setup window (installer_ui/) and the classic wizard as
    fallback."""

    @classmethod
    def setUpClass(cls):
        cls.combo = (PACK / "installer_combo.iss").read_text(encoding="utf-8")
        cls.ui = (ROOT / "installer_ui" / "lib" / "backend_io.dart").read_text(encoding="utf-8")

    def test_picks_the_architecture_itself(self):
        self.assertIn("ArchitecturesAllowed=x64compatible or arm64", self.combo)
        self.assertIn("if IsArm64 then", self.combo)
        for name in ("python-x64-setup.exe", "flutter-x64-setup.exe",
                     "python-arm64-setup.exe", "flutter-arm64-setup.exe"):
            self.assertIn(name, self.combo)

    def test_setup_window_knows_the_same_programs(self):
        self.assertIn(f"pythonAppId = '{define(self.combo, 'PyAppId')}'", self.ui)
        self.assertIn(f"flutterAppId = '{define(self.combo, 'FlutterAppId')}'", self.ui)
        self.assertIn("'python-setup.exe'", self.ui)
        self.assertIn("'flutter-setup.exe'", self.ui)
        self.assertIn("python-setup.exe", self.combo)
        self.assertIn("flutter-setup.exe", self.combo)

    def test_classic_wizard_stays_as_fallback(self):
        # silent runs never start the window; a window that fails falls back
        self.assertIn("if not WizardSilent then", self.combo)
        self.assertIn("Result := (Code = UiDone) or (Code = UiCancelled);", self.combo)
        self.assertIn("UiCancelled = 10;", self.combo)
        self.assertIn("quit(10)", (ROOT / "installer_ui" / "lib" / "app.dart").read_text(encoding="utf-8"))

    def test_window_files_are_not_installed(self):
        for line in self.combo.splitlines():
            if line.startswith("Source:"):
                self.assertIn("dontcopy", line)
