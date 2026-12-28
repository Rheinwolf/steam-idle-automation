"""Screenshots copied by themselves in the window: the settings and the options of the media page (v3.3.8)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, media_tools
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.savegames import STEAMID64_BASE

from test_media_library import make_steam

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtShotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        steam = make_steam(self.root / "steam")
        for p in steam.rglob("*.*"):
            os.utime(p, (5, 5))
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (media_tools, "find_steam_folder", lambda _p: steam)):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", ssg_dir=str(self.root / "out"), ssg_free_mb=0, steam_id=str(STEAMID64_BASE + 7)), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        self.desk = self.win.live.engine.shot_guard
        self.jobs = []
        self.desk.post = self.jobs.append
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def part(self):
        from steam_idle.qt_ui.part_shot_guard import ShotGuard
        self.win.open_settings("shot_guard")
        self.app.processEvents()
        return self.win.settings_page.findChildren(ShotGuard)[0]

    def test_the_settings_copy_and_say_so(self):
        part = self.part()
        part.now.click()
        self.assertFalse(part.now.isEnabled() or part.again.isEnabled())
        self.run_jobs()
        self.assertTrue(part.now.isEnabled())
        self.assertIn("Copied: 4", part.state.text())
        self.assertIn("Screenshots in Steam: 4, copied: 4", part.state.text())
        next((self.root / "out").rglob("*.png")).unlink()
        part.again.click()
        self.run_jobs()
        self.assertIn("Copied: 1", part.state.text())

    def test_hidden_games_do_not_count_in_the_settings(self):
        self.win.settings.hidden_games = [220]
        part = self.part()
        self.desk.wake()
        self.run_jobs()
        self.assertIn("Screenshots in Steam: 1,", part.state.text())

    def test_choose_and_open_the_folder(self):
        from steam_idle.qt_ui import part_shot_guard as psg
        part, opened, new = self.part(), [], str(self.root / "new")
        with mock.patch.object(psg, "open_path", opened.append), mock.patch.object(part, "pick_folder", lambda *_a: new):
            part.pick()
            part.open()
        self.assertEqual((self.win.settings.ssg_dir, opened, Path(new).is_dir()), (new, [Path(new)], True))
        self.assertIn(new, part.state.text())

    def test_the_media_page_has_the_switch_and_the_way_to_all_options(self):
        panel = self.win.media.panel
        panel.change("ssg_on", True)
        self.assertTrue(self.win.settings.ssg_on)
        self.assertEqual(panel.value("ssg_dir"), str(self.root / "out"))
        self.win.settings.ssg_dir = ""
        self.assertTrue(panel.value("ssg_dir").endswith("Steam-Screenshots"))
        panel.change("ssg_dir", panel.value("ssg_dir"))
        self.assertEqual(self.win.settings.ssg_dir, "")


if __name__ == "__main__":
    unittest.main()
