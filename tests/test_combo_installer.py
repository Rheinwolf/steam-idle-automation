"""Checks the Windows Setup (packaging/installer_combo.iss) against the program's
own Setup: it must update exactly the program that one installs."""

import locale
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packaging"
sys.path[:0] = [str(PACK), str(ROOT / "src")]

import languages  # noqa: E402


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
# v0.5.2 (#51, Python) and v0.5.8 (#57, combo). {7E84A2F3-…} belonged to the
# Flutter program for the PC (v0.4.9 to v2.2.8) and must never be used again.
PUBLISHED_APP_IDS = {
    "installer.iss": "{3B6F0C52-9D7E-4A61-B8F4-5C2E7A9D1E42}",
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

    def test_app_ids_match_the_single_setups(self):
        self.assertEqual(define(self.combo, "PyAppId"), app_id(self.py))

    def test_combo_has_its_own_app_id(self):
        self.assertNotIn(app_id(self.combo), {app_id(self.py), "{7E84A2F3-4C19-4C87-A923-9E2E5F3D7A01}"})

    def test_exe_names_match(self):
        self.assertEqual(define(self.combo, "PyExe"), define(self.py, "AppExeName"))

    def test_sub_setup_names_match_release_assets(self):
        self.assertIn("-Setup.exe", self.combo)
        self.assertIn("-windows-arm64-Setup.exe", self.combo)
        self.assertIn("OutputBaseFilename={#Base}-Windows-Setup", self.combo)

    def test_combo_installs_nothing_itself(self):
        self.assertIn("CreateAppDir=no", self.combo)
        self.assertIn("Uninstallable=no", self.combo)

    def test_sub_setups_accept_install_mode_on_command_line(self):
        for iss in (self.py,):
            self.assertIn("PrivilegesRequiredOverridesAllowed=dialog commandline", iss)
        # v1.2.4: no install-mode or language question before the Setup window
        self.assertIn("PrivilegesRequiredOverridesAllowed=commandline", self.combo)
        self.assertIn("ShowLanguageDialog=no", self.combo)

    def test_single_setups_are_updaters_too(self):
        for iss in (self.py,):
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


class SetupLanguagesTest(unittest.TestCase):
    """v3.6.0: one file per language; both Setups ask with the same page, the window only shows the list."""

    @classmethod
    def setUpClass(cls):
        cls.combo, cls.py, cls.update = ((PACK / name).read_text(encoding="utf-8") for name in ("installer_combo.iss", "installer.iss", "update_mode.isi"))
        cls.rows = (PACK / "languages.isi").read_text(encoding="utf-8-sig")
        cls.page = (PACK / "language_page.isi").read_text(encoding="utf-8-sig")

    def test_every_language_is_copied_only_when_wanted(self):
        codes = languages.setup_codes()
        self.assertEqual(re.findall(r"^Source: .*\\([\w-]+)\.json\".*Check: LanguageWanted\('\1'\)$", self.rows, re.M), codes)
        self.assertEqual(re.findall(r"Check: LanguageUnwanted\('([\w-]+)'\)", self.rows), [c for c in codes if c != "en"])
        self.assertEqual(re.findall(r"^Type: files; Name: \"\{app\}\\languages\\([\w-]+)\.json\"$", self.rows, re.M), codes + languages.dialects())
        self.assertNotIn("filesandordirs; Name: \"{app}\\languages\"", self.rows + self.py)      # a file of one's own stays
        self.assertIn('Excludes: "\\languages\\*"', self.py)       # else the big entry would bring them all

    def test_dialects_come_along_without_a_question(self):
        """v3.6.9: Windows cannot say that somebody speaks Bavarian, and the Setup stays short."""
        self.assertEqual(re.findall(r"^Source: .*\\([\w-]+)\.json\".*Check: DialectWanted\('\1'\)$", self.rows, re.M), languages.dialects())
        shown = self.rows[self.rows.index("function LanguageRow"):]
        window = languages.WINDOW.read_text(encoding="utf-8")
        for code in languages.dialects():
            self.assertNotIn(f"'{code}|", shown)
            self.assertNotIn(f"'{code}'", window)
        self.assertIn(f"Dialects = '{','.join(languages.dialects())},'", self.rows)

    def test_both_setups_ask(self):
        for text in (self.update, self.combo):
            self.assertLess(text.index('#include "close_running.isi"'), text.index('#include "languages.isi"'))
            self.assertLess(text.index('#include "languages.isi"'), text.index('#include "language_page.isi"'))
            self.assertIn("LanguageMemo()", text)
        for text in (self.py, self.combo):
            self.assertIn("#define LanguageKey", text)
        self.assertIn("#define LanguageFiles", self.py)
        self.assertNotIn("#define LanguageFiles", self.combo)

    def test_no_comment_is_read_as_code(self):
        """Both files are included right after a [Code] section: a comment line there stops the compiler."""
        self.assertEqual((self.rows.split("\n")[0], self.page.split("\n")[0]), ("[Setup]", "[Setup]"))

    def test_the_list_is_the_same_with_every_python(self):
        more = {**locale.windows_locale, 0x7804: "zh_CN", 0x7C04: "zh_CHT", 0x20804: "zh_CN", 0x21404: "zh_MO", 0x10407: "de_DE"}
        more |= {0x000A: "es", 0x0016: "pt", 0x380A: "es_UR"}        # Python up to 3.12 and from 3.13 on differ here
        less = {number: name for number, name in locale.windows_locale.items() if 0x400 <= number < 0x7800}
        for table in (more, less):
            with mock.patch.object(locale, "windows_locale", table):
                self.assertEqual(languages.setup_text(), self.rows)

    def test_the_choice_gets_through(self):
        ui = ROOT / "packaging" / "installer_ui" / "lib"
        self.assertIn("' --languages \"' + LanguageList()", self.combo)
        self.assertIn("argValue(args, 'languages')", (ui / "platform_io.dart").read_text(encoding="utf-8"))
        self.assertIn("'/SIALANGS=${languages.join(',')}'", (ui / "backend_io.dart").read_text(encoding="utf-8"))
        self.assertIn("' /SIALANGS=' + LanguageList()", self.combo)
        self.assertIn("Pos('/SIALANGS=',", self.page)


class RiskPageTest(unittest.TestCase):
    """v4.1.9: what Steam thinks of the program is said before anything is installed."""

    def test_both_setups_have_the_page_and_the_right_licence(self):
        page = (PACK / "risk_page.isi").read_text(encoding="utf-8")
        self.assertEqual(page.split("\n")[0], "[Setup]")           # included after [Code], see test_no_comment_is_read_as_code
        self.assertLess(page.index("SiaInstallDir"), page.index("CreateOutputMsgPage"))    # an update does not ask
        for name in ("update_mode.isi", "installer_combo.iss"):
            text = (PACK / name).read_text(encoding="utf-8")
            self.assertLess(text.index('#include "language_page.isi"'), text.index('#include "risk_page.isi"'))
        for name in ("installer.iss", "installer_combo.iss"):
            self.assertIn("\nLicenseFile=setup_license.txt\n", (PACK / name).read_text(encoding="utf-8"))
        shown = (PACK / "setup_license.txt").read_text(encoding="utf-8")
        self.assertIn("GPLv3", shown)
        self.assertTrue(shown.endswith((ROOT / "LICENSE").read_text(encoding="utf-8").partition("\n\n")[2]))

    def test_the_words_are_those_of_the_program(self):
        texts = (PACK / "setup_texts.isi").read_text(encoding="utf-8-sig")
        for code in languages.setup_codes():
            risk = languages.load(code)["risk"]
            for name, key in (("RiskTitle", "risk_title"), ("RiskText", "risk_text"), ("RiskNotValve", "risk_not_valve")):
                self.assertNotIn("\n", risk[key])
                self.assertIn(f"\n{languages.inno_name(code)}.{name}={risk[key].replace('%', '%%')}\n", texts)


class SetupTextsTest(unittest.TestCase):
    """v3.6.3: both Setups speak every language of the program, not only offer it."""

    def test_the_wizard_has_every_language(self):
        texts = (PACK / "setup_texts.isi").read_text(encoding="utf-8-sig")
        for script in ("installer.iss", "installer_combo.iss"):
            self.assertIn('#include "setup_texts.isi"', (PACK / script).read_text(encoding="utf-8"))
        names = re.findall(r'^Name: "(\w+)"; MessagesFile: "compiler:Default\.isl(.*)"$', texts, re.M)
        self.assertEqual([name for name, _ in names], [languages.inno_name(code) for code in languages.setup_codes()])
        self.assertEqual([name for name, more in names if not more], ["english"])
        asked = set()
        for name in ("installer.iss", "installer_combo.iss", "update_mode.isi", "design.isi", "close_running.isi", "language_page.isi", "languages.isi", "risk_page.isi"):
            script = (PACK / name).read_text(encoding="utf-8-sig")
            self.assertNotRegex(script, r"(?m)^(english|german)\.", name)
            asked |= set(re.findall(r"CustomMessage\('(\w+)'\)|\{cm:(\w+)", script))
        asked = {a or b for a, b in asked}
        known = {"CreateDesktopIcon", "AdditionalIcons", "LaunchProgram", "UninstallProgram"}   # Inno Setup's own
        for name, _ in names:
            there = dict(re.findall(rf"^{name}\.(\w+)=(.+)$", texts, re.M))
            self.assertEqual(asked - known - set(there), set(), name)

    def test_our_own_wizard_languages_are_complete(self):
        """A sentence missing here would come in English in the middle of the wizard."""
        keys = {}
        for file in sorted((PACK / "setup_languages").glob("*.isl")):
            raw = file.read_bytes()
            self.assertTrue(raw.startswith(b"\xef\xbb\xbf"), f"{file.name}: Inno Setup only sees UTF-8 with a mark")
            sections = re.split(r"^\[(\w+)\]\s*$", raw.decode("utf-8-sig").replace("\r", ""), flags=re.M)
            parts = dict(zip(sections[1::2], sections[2::2]))
            keys[file.stem] = {part: set(re.findall(r"^(\w+)=.", parts[part], re.M)) - {"TranslatorNote"} for part in ("Messages", "CustomMessages")}
            self.assertEqual("RightToLeft=yes" in parts["LangOptions"],
                             next(row for row in languages.catalog() if row["code"] == file.stem).get("right_to_left", False), file.name)
        self.assertGreater(len(keys["hi"]["Messages"]), 250)
        for code, found in keys.items():
            self.assertEqual(found, keys["hi"], code)


class SetupSmartsTest(unittest.TestCase):
    """v0.9.9: running program is closed first, desktop shortcut is kept or
    removed on update, optional "Design Alpha" look."""

    @classmethod
    def setUpClass(cls):
        cls.combo = (PACK / "installer_combo.iss").read_text(encoding="utf-8")
        cls.py = (PACK / "installer.iss").read_text(encoding="utf-8")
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
        self.assertIn("steam_worker_x64.exe", py)  # x64 Steam helper of the ARM64 build (v1.1.8)
        self.assertIn("SiaSplit('{#PyExe},steam_worker_x64.exe')", self.combo)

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
        for iss in (self.py,):
            self.assertIn("#define ShortName", iss)

    def test_design_alpha_is_optional_and_complete(self):
        for iss in (self.py,):
            self.assertIn('#include "design.isi"', iss)
            self.assertIn("{#DesignSuffix}", iss)
            self.assertNotIn("\nWizardStyle=", iss)
        self.assertIn("#ifdef DesignAlpha", self.design)
        self.assertIn("WizardStyle=modern\n", self.design)
        for name in re.findall(r"installer_art\\([\w@]+\.png)", self.design):
            self.assertTrue((PACK / "installer_art" / name).is_file(), name)
        # v1.0.1: live list of copied files instead of the spinner
        self.assertIn("procedure DesignFileCopied", self.design)
        self.assertNotIn("spin", self.design.lower())
        for iss in (self.py,):
            self.assertIn('#define DesignFileHook "; AfterInstall: DesignFileCopied"', iss)
            self.assertIn("{#DesignFileHook}", iss)


class WindowsSetupTest(unittest.TestCase):
    """v1.2.4: one Windows Setup for both architectures,
    with the animated Setup window (installer_ui/) and the classic wizard as
    fallback."""

    @classmethod
    def setUpClass(cls):
        cls.combo = (PACK / "installer_combo.iss").read_text(encoding="utf-8")
        cls.ui = (ROOT / "packaging" / "installer_ui" / "lib" / "backend_io.dart").read_text(encoding="utf-8")

    def test_picks_the_architecture_itself(self):
        self.assertIn("ArchitecturesAllowed=x64compatible or arm64", self.combo)
        self.assertIn("if IsArm64 then", self.combo)
        for name in ("python-x64-setup.exe", "python-arm64-setup.exe"):
            self.assertIn(name, self.combo)

    def test_setup_window_knows_the_same_program(self):
        self.assertIn(f"pythonAppId = '{define(self.combo, 'PyAppId')}'", self.ui)
        self.assertIn("'python-setup.exe'", self.ui)
        self.assertIn("python-setup.exe", self.combo)

    def test_classic_wizard_stays_as_fallback(self):
        # silent runs never start the window; a window that fails falls back
        self.assertIn("if not WizardSilent then", self.combo)
        self.assertIn("Result := (Code = UiDone) or (Code = UiCancelled) or (Code = UiFailed);", self.combo)
        self.assertIn("UiCancelled = 10;", self.combo)
        self.assertIn("quit(10)", (ROOT / "packaging" / "installer_ui" / "lib" / "app.dart").read_text(encoding="utf-8"))

    def test_a_silent_update_looks_at_the_desktop(self):
        """v3.6.8: nobody can tick the box in a silent run; tests.yml tries it on a real Windows."""
        wanted = re.search(r"function WantsDesktopIcon.*?\nend;", self.combo, re.S).group()
        self.assertIn("if (not WizardSilent) or TasksGiven() then", wanted)
        update = (PACK / "installer.iss").read_text(encoding="utf-8")
        for name in (define(self.combo, "AppName"), define(update, "OldName")):
            self.assertIn(f"Desktop + '{name}.lnk'", wanted)
        self.assertIn("if WantsDesktopIcon(Mode) then", self.combo)
        self.assertIn("ci_silent_setup.ps1", (ROOT / ".github/workflows/tests.yml").read_text(encoding="utf-8"))

    def test_a_failure_reaches_the_exit_code(self):
        self.assertRegex(self.combo, r"function GetCustomSetupExitCode: Integer;\nbegin\n  Result := InstallCode;")
        app = (ROOT / "packaging" / "installer_ui" / "lib" / "app.dart").read_text(encoding="utf-8")
        self.assertIn("UiFailed = 3;", self.combo)
        self.assertIn("(r) => r.phase != Phase.done) ? 3 : 0", app)

    def test_window_files_are_not_installed(self):
        for line in self.combo.splitlines():
            if line.startswith("Source:"):
                self.assertIn("dontcopy", line)


if __name__ == "__main__":
    unittest.main()
