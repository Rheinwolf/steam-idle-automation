"""v3.1.8: folders from environment variables, and the search for a left-over sign-in browser."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from steam_idle import cli, config, env_paths, key_vault, library, ludusavi, steam_login, steamworks  # noqa: E402

ABSOLUTE = os.path.abspath(os.sep + "somewhere")


class AbsoluteTests(unittest.TestCase):
    def test_full_paths_are_tidied_up_and_everything_else_is_refused(self):
        up = os.path.join(ABSOLUTE, "a", "..", "b")
        for value, wanted in ((ABSOLUTE, ABSOLUTE), (ABSOLUTE + os.sep, ABSOLUTE), (f" {up} ", os.path.join(ABSOLUTE, "b")),
                              ("here", ""), (os.path.join("..", "up"), ""), ("", ""), (None, ""), (ABSOLUTE + "\0", "")):
            with self.subTest(value):
                self.assertEqual(env_paths.absolute(value), wanted)

    @unittest.skipUnless(os.name == "nt", "Windows paths")
    def test_windows_drives_and_network_shares(self):
        for value, wanted in (("C:/Steam", "C:\\Steam"), ("d:\\Steam", "d:\\Steam"), (r"\\nas\home\me", r"\\nas\home\me"),
                              ("C:Steam", ""), ("C:", "")):
            with self.subTest(value):
                self.assertEqual(env_paths.absolute(value), wanted)

    def test_windows_data_folders_stay_where_they_are(self):
        env = {"APPDATA": os.path.join(ABSOLUTE, "Roaming"), "LOCALAPPDATA": os.path.join(ABSOLUTE, "Local")}
        with mock.patch.dict(os.environ, env):
            self.assertEqual(config.appdata_dir(platform="win32").parent, Path(env["APPDATA"]))
            self.assertEqual(config.location_pointer_file(platform="win32").parent.parent, Path(env["LOCALAPPDATA"]))
            os.environ["LOCALAPPDATA"] = "here"
            self.assertEqual(config.location_pointer_file(platform="win32").parent.parent, Path(env["APPDATA"]))
            os.environ["APPDATA"] = "here"
            self.assertTrue(config.appdata_dir(platform="win32").is_relative_to(Path.home()))

    def test_steam_folder_and_library_need_a_full_path(self):
        before = os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            steam = Path(tmp).resolve() / "Steam"
            (steam / "steamapps").mkdir(parents=True)
            lib = steam / "steam_api.so"
            lib.touch()
            self.assertEqual(library.find_steam_folder(str(steam), platform="linux", home=Path(tmp)), steam)
            self.assertEqual(steamworks.find_dll(str(lib)), lib)
            os.chdir(tmp)
            try:
                self.assertIsNone(library.find_steam_folder("Steam", platform="linux", home=Path(tmp)))
                with self.assertRaises(steamworks.SteamworksError):
                    steamworks.find_dll(os.path.join("Steam", "steam_api.so"))
            finally:
                os.chdir(before)


class XdgTests(unittest.TestCase):
    def test_absolute_counts_relative_and_empty_do_not(self):
        home = Path.home()
        for value, wanted in ((ABSOLUTE, Path(ABSOLUTE)), ("here", home / ".config"), ("../up", home / ".config"),
                              ("  ", home / ".config"), ("", home / ".config")):
            with self.subTest(value), mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": value}):
                self.assertEqual(env_paths.xdg_dir("XDG_CONFIG_HOME", ".config"), wanted)

    def test_settings_and_key_never_land_in_the_current_folder(self):
        with mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": "here"}), mock.patch.object(sys, "platform", "linux"):
            for path in (config.appdata_dir(), config.location_pointer_file(), key_vault.default_dir()):
                self.assertEqual(path.relative_to(Path.home() / ".config").parts[0][:5].lower(), "steam")

    def test_ludusavi_uses_its_own_home_and_environment(self):
        v = ludusavi.system_context(platform="linux", env={"XDG_DATA_HOME": "x", "XDG_CONFIG_HOME": ABSOLUTE},
                                    home=ABSOLUTE).values
        self.assertEqual(v["<xdgData>"], os.path.join(ABSOLUTE, ".local", "share"))
        self.assertEqual(v["<xdgConfig>"], ABSOLUTE)


class AppImageTests(unittest.TestCase):
    def test_only_a_real_appimage_is_started_again(self):
        with tempfile.TemporaryDirectory() as tmp:
            good, other = Path(tmp) / "Sia.AppImage", Path(tmp) / "evil.sh"
            good.touch()
            other.touch()
            with mock.patch.object(sys, "frozen", True, create=True):
                for value, wanted in ((str(good), str(good)), (str(other), sys.executable),
                                      ("Sia.AppImage", sys.executable), (str(good) + "x", sys.executable)):
                    with self.subTest(value), mock.patch.dict(os.environ, {"APPIMAGE": value}):
                        self.assertEqual(cli.self_command(), [wanted, "--cli"])


class LeftOverBrowserTests(unittest.TestCase):
    def test_pattern_names_the_browser_profile_literally(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(sys, "platform", "linux"), \
                mock.patch.object(shutil, "which", return_value="/usr/bin/pkill"), \
                mock.patch.object(subprocess, "run") as run:
            folder = Path(tmp) / "a.b (1)+" / "steam_login_profile"
            steam_login._cleanup_stale_profile_processes(folder)
        args = run.call_args[0][0]
        self.assertEqual(args[:3], ["/usr/bin/pkill", "-f", "--"])
        self.assertTrue(args[3].startswith("--user-data-dir="))
        self.assertIn(r"a\.b \(1\)\+", args[3])

    @unittest.skipUnless(sys.platform.startswith("linux") and shutil.which("pgrep"), "needs pgrep")
    def test_real_pgrep_finds_the_browser_and_not_the_neighbour(self):
        def stand_in(folder):
            return subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)", f"--user-data-dir={folder}"])
        browser, neighbour = stand_in("/x/a.b (1)+/steam_login_profile"), stand_in("/x/aXb (1)+/steam_login_profile")
        try:
            pattern = "--user-data-dir=" + env_paths.ere_escape("/x/a.b (1)+/steam_login_profile")
            found = subprocess.run(["pgrep", "-f", "--", pattern], capture_output=True, text=True).stdout.split()
        finally:
            for proc in (browser, neighbour):
                proc.kill()
                proc.wait()
        self.assertIn(str(browser.pid), found)
        self.assertNotIn(str(neighbour.pid), found)


if __name__ == "__main__":
    unittest.main()
