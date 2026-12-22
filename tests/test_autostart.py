import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import autostart
from steam_idle import config as cfg


class CommandTests(unittest.TestCase):
    def test_frozen_exe(self):
        self.assertEqual(autostart.command(frozen=True, executable=r"C:\SIA\app.exe", appimage=""),
                         [r"C:\SIA\app.exe", "--autostart"])

    def test_appimage_wins(self):
        self.assertEqual(autostart.command(frozen=True, executable="/tmp/.mount/x", appimage="/home/t/SIA.AppImage")[1:],
                         ["--autostart"])
        if sys.platform != "win32":
            self.assertEqual(autostart.command(frozen=True, executable="/x", appimage="/home/t/SIA.AppImage")[0],
                             "/home/t/SIA.AppImage")
        # a relative or foreign value is ignored
        self.assertEqual(autostart.command(frozen=True, executable="/x", appimage="evil.sh"), ["/x", "--autostart"])

    def test_source_puts_src_on_path(self):
        args = autostart.command(frozen=False, executable="/usr/bin/python3", appimage="", src_dir=Path("/repo/src"))
        self.assertEqual(args[0], "/usr/bin/python3")
        self.assertEqual(args[1], "-c")
        self.assertIn(repr(str(Path("/repo/src"))), args[2])
        self.assertIn("steam_idle.entry import main", args[2])
        self.assertEqual(args[-1], "--autostart")

    def test_windows_quoting(self):
        line = autostart.windows_command_line([r"C:\Program Files\SIA\app.exe", "--autostart"])
        self.assertEqual(line, r'"C:\Program Files\SIA\app.exe" --autostart')

    def test_flag(self):
        self.assertTrue(autostart.started_by_autostart(["app", "--autostart"]))
        self.assertFalse(autostart.started_by_autostart(["app"]))


class EntryFileTests(unittest.TestCase):
    def test_desktop_entry_quotes_spaces(self):
        text = autostart.desktop_entry(["/home/t/My Apps/SIA.AppImage", "--autostart"])
        self.assertIn('Exec="/home/t/My Apps/SIA.AppImage" --autostart', text)
        self.assertIn("X-GNOME-Autostart-enabled=true", text)

    def test_desktop_entry_escapes_dollar(self):
        self.assertIn(r'"a\$b c"', autostart.desktop_entry(["a$b c"]))

    def test_launch_agent(self):
        text = autostart.launch_agent(["/Applications/SIA & Co.app/x", "--autostart"])
        self.assertIn("<key>RunAtLoad</key>", text)
        self.assertIn("SIA &amp; Co.app", text)
        self.assertIn("<string>--autostart</string>", text)

    @unittest.skipIf(sys.platform in ("win32", "darwin"), "XDG autostart is the Linux path")
    def test_linux_enable_disable(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"XDG_CONFIG_HOME": tmp}):
            self.assertFalse(autostart.is_enabled())
            autostart.set_enabled(True, ["/x/sia", "--autostart"])
            path = Path(tmp) / "autostart" / autostart.DESKTOP_FILE
            self.assertTrue(path.is_file())
            self.assertTrue(autostart.is_enabled())
            autostart.set_enabled(False)
            self.assertFalse(path.exists())
            autostart.set_enabled(False)  # already off: no error


class ResumeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.patch = mock.patch.object(cfg, "DATA_DIR", Path(self.tmp.name))
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_mark_and_stop(self):
        self.assertEqual(autostart.resume_modes(), [])
        autostart.mark_running("achievements")
        autostart.mark_running("playtime")
        autostart.mark_running("playtime")
        self.assertEqual(autostart.resume_modes(), ["playtime", "achievements"])
        self.assertEqual((Path(self.tmp.name) / "resume.json").read_text(encoding="utf-8"),
                         '{\n  "modes": ["playtime", "achievements"]\n}\n')  # same text as Flutter
        autostart.mark_stopped("playtime")
        self.assertEqual(autostart.resume_modes(), ["achievements"])

    def test_unknown_mode_and_broken_file(self):
        autostart.mark_running("free")
        self.assertEqual(autostart.resume_modes(), [])
        (Path(self.tmp.name) / "resume.json").write_text("{nope", encoding="utf-8")
        self.assertEqual(autostart.resume_modes(), [])

    def test_ready(self):
        self.assertEqual(autostart.resume_ready(10, 0, None, 60), "wait")
        self.assertEqual(autostart.resume_ready(50, 0, 0, 60), "wait")
        self.assertEqual(autostart.resume_ready(60, 0, 0, 60), "go")
        self.assertEqual(autostart.resume_ready(5, 0, 5, 0), "go")
        self.assertEqual(autostart.resume_ready(autostart.MAX_WAIT, 0, None, 60), "give_up")


class SettingsTests(unittest.TestCase):
    def test_defaults(self):
        s = cfg.Settings()
        self.assertFalse(s.autostart)
        self.assertTrue(s.autostart_resume)
        self.assertTrue(s.autostart_minimized)
        self.assertEqual(s.autostart_delay, 60)


if __name__ == "__main__":
    unittest.main()
