"""v4.7.9: only two names, "desktop app" and "phone app"; the phone learns which system the PC runs."""
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "packaging"), str(ROOT / "tests")]

import release_notes  # noqa: E402
from test_remote_server import FakeBridge, call, free_port  # noqa: E402
from steam_idle import changelog, engine_market, market_catalog, os_name, remote_server, self_update, updater  # noqa: E402
from steam_idle.i18n import LANGUAGE_NAMES, Translator  # noqa: E402

OUTDATED = "Python/Tkinter"


class SystemNameTests(unittest.TestCase):
    def setUp(self):
        os_name.os_name.cache_clear()
        self.addCleanup(os_name.os_name.cache_clear)

    def test_windows_11_calls_itself_10_and_is_known_by_its_build(self):
        for build, name in ((19045, "Windows 10"), (21999, "Windows 10"), (22000, "Windows 11"), (26200, "Windows 11")):
            self.assertEqual(os_name.windows(build), name)
        self.assertEqual(os_name.windows(20348, 3), "Windows Server")
        info = SimpleNamespace(build=9200, platform_version=(10, 0, 26100), product_type=1)
        with mock.patch.object(sys, "platform", "win32"), mock.patch.object(sys, "getwindowsversion", lambda: info, create=True):
            self.assertEqual(os_name.os_name(), "Windows 11")

    def test_linux_and_mac(self):
        self.assertEqual(os_name.linux({"NAME": "Ubuntu", "VERSION_ID": "24.04"}), "Ubuntu 24.04")
        self.assertEqual(os_name.linux({"NAME": "Arch Linux"}), "Arch Linux")
        self.assertEqual(os_name.linux({}), "Linux")
        with mock.patch.object(sys, "platform", "darwin"), mock.patch("platform.mac_ver", return_value=("15.2", ("", "", ""), "arm64")):
            self.assertEqual(os_name.os_name(), "macOS 15.2")

    def test_never_fails_and_stays_short(self):
        with mock.patch.object(os_name, "_find", side_effect=OSError), mock.patch("platform.system", return_value="Linux"):
            self.assertEqual(os_name.os_name(), "Linux")
        os_name.os_name.cache_clear()
        with mock.patch.object(os_name, "_find", return_value="A\n\x1b" + "b" * 90):
            self.assertEqual(os_name.os_name(), "A" + "b" * 39)


class StatusTests(unittest.TestCase):
    def test_the_status_names_the_system_the_open_ping_does_not(self):
        server, port = remote_server.RemoteServer(FakeBridge(), version="4.7.9"), free_port()
        server.start(port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(server.stop)
        with mock.patch.object(os_name, "os_name", return_value="Windows 11"):
            _, status = call(port, "GET", "/api/v1/status", token="ABCD2345")
            _, ping = call(port, "GET", "/api/v1/ping")
        self.assertEqual((status["app"], status["os"]), ("Desktop app (Windows 11)", "Windows 11"))
        self.assertEqual(ping["app"], "python")     # the Steam Deck plugin and older phones look for this word
        self.assertNotIn("Windows", str(ping))


class NameTests(unittest.TestCase):
    def test_the_outdated_name_is_shown_nowhere(self):
        shown = [*(ROOT / "src/steam_idle/locales").glob("*.py"), *(ROOT / "src/steam_idle").glob("i18n*.py"),
                 *(ROOT / "src/steam_idle/qt_ui").glob("*.py"), *(ROOT / "mobile/shared/strings").glob("*.tsv"),
                 *(ROOT / "mobile/android-native/app/src/main").rglob("*.kt"), *(ROOT / "mobile/ios-native/SIARemote").rglob("*.swift"),
                 ROOT / "src/steam_idle/remote_web/index.html", ROOT / "src/steam_idle/updater.py", ROOT / "packaging/release_notes.py"]
        self.assertGreater(len(shown), 80)
        self.assertEqual([str(p) for p in shown if OUTDATED in p.read_text(encoding="utf-8")], [])

    def test_windows_linux_and_mac_show_the_short_name(self):
        """v5.0.8: Start menu, desktop and "Installed apps"; v5.0.9: a new program folder too."""
        iss, build = ((ROOT / "packaging" / f).read_text(encoding="utf-8") for f in ("installer.iss", "build.py"))
        self.assertIn('#define AppName "Steam Idle Automation"\n', iss)
        self.assertIn("DefaultDirName={code:NewProgramDir}\n", iss)
        self.assertIn("UsePreviousAppDir=yes\n", iss)      # an update stays where it is
        self.assertIn("Result := ExpandConstant('{autopf}\\{#ShortName}');", iss)
        self.assertNotIn("Python", self_update.FOLDER_NAME)
        icons = iss.partition("[Icons]\n")[2].partition("\n\n")[0].splitlines()
        self.assertEqual([line.partition(";")[0] for line in icons],
                         ['Name: "{autoprograms}\\{#ShortName}"', 'Name: "{autodesktop}\\{#ShortName}"'])
        self.assertIn('"Name=Steam Idle Automation\\n"', build)
        self.assertNotIn("Automation (Python", build)

    def test_both_names_in_every_language(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            self.assertNotIn(t("app_desktop"), ("app_desktop", t("app_phone")), lang)
            self.assertNotEqual(t("app_phone"), "app_phone", lang)
            strings = dict(line.split("\t")[:2] for line in (ROOT / f"mobile/shared/strings/{lang}.tsv").read_text(
                encoding="utf-8").splitlines() if "\t" in line)
            self.assertEqual((strings["app_desktop"], strings["app_phone"]), (t("app_desktop"), t("app_phone")), lang)

    def test_the_market_card_says_update_and_counts_one_game(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            one = engine_market.stock_text(t, market_catalog.Status(things=3200, games=1))
            self.assertNotEqual(one, engine_market.stock_text(t, market_catalog.Status(things=3200, games=2)), lang)
            self.assertIn("200", one, lang)
        t = Translator("de")
        self.assertEqual((t("mkt_auto"), t("mkt_days")), ("Automatisch aktualisieren", "Aktualisieren alle (Tage):"))
        self.assertIn("aus 1 Spiel\n", engine_market.stock_text(t, market_catalog.Status(things=3200, games=1)))

    def test_titles_of_the_change_log(self):
        t = Translator("de")
        self.assertEqual(changelog.title("shared", "4.7.9", t), "✨ Desktop-App + Handy-App")
        self.assertEqual(changelog.title("shared", "4.7.0", t), "")     # there it meant the two PC programs
        self.assertEqual(changelog.title("flutter", "4.7.0", t), "🎯 Desktop-App (Flutter)")
        entries = [changelog.Entry("4.7.9", "", [("shared", "- a"), ("mobile", "- b")]),
                   changelog.Entry("4.7.8", "", [("shared", "## ✨ X\n\n- c")])]
        text = changelog.markdown(entries, "-", t)
        self.assertIn("### ✨ Desktop-App + Handy-App\n\n- a\n\n### 📱 Handy-App\n\n- b", text)
        self.assertIn("## v4.7.8\n\n#### ✨ X", text)


class ReleasePageTests(unittest.TestCase):
    def test_only_desktop_app_and_phone_app(self):
        text = release_notes.build("4.7.9", "o/r")
        seen = [h.partition("<!--")[0].rstrip() for h in re.findall(r"^## (.*)$", text, re.M)]
        self.assertEqual(seen, ["⬇️ Downloads", "✨ Desktop app + phone app", "🖥️ Desktop app", "📱 Phone app"])
        self.assertEqual(text.count("both programs"), 1)      # only the hidden word for older updaters
        self.assertIn("**desktop app** (Windows, Linux, macOS)", text)

    def test_installed_updaters_still_find_their_parts(self):
        body = release_notes.build("4.7.9", "o/r")
        self.assertIn("- **", updater._section(body, "in both programs")[1])      # words of every version since v3.6.4
        self.assertIn("test_app_names", updater.edition_notes(body, "python"))
        notes = updater.release_notes(body)
        self.assertTrue(notes.startswith("## ✨ Desktop app + phone app\n"))
        self.assertIn("## 🖥️ Desktop app\n", notes)
        self.assertNotIn("<!--", notes)


if __name__ == "__main__":
    unittest.main()
