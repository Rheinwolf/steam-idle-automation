"""Automatic savegame backups in the window: the settings and the Savegames page (v3.3.4)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, save_tools, savegames
from steam_idle.config import Settings
from steam_idle.i18n import Translator

from test_qt_saves import Manifest, make_steam

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtGuardTest(unittest.TestCase):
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
        root = Path(tmp.name)
        steam = make_steam(root / "steam")
        old = cfg.DATA_DIR
        cfg.set_data_dir(root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (save_tools, "find_steam_folder", lambda _p: steam), (save_tools, "library_folders", lambda _p: [steam])):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", savegame_dir=str(root / "zips"), steam_id=str(savegames.STEAMID64_BASE + 7)), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        self.win.live.engine.ludusavi_manifest = Manifest
        self.desk = self.win.live.engine.save_guard
        self.jobs = []
        self.desk.post = self.jobs.append
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def part(self):
        from steam_idle.qt_ui.part_save_guard import SaveGuard
        self.win.open_settings("save_guard")
        self.app.processEvents()
        return self.win.settings_page.findChildren(SaveGuard)[0]

    def test_the_settings_back_up_and_say_so(self):
        part = self.part()
        part.now.click()
        self.assertFalse(part.now.isEnabled())
        self.run_jobs()
        self.assertTrue(part.now.isEnabled())
        self.assertIn("Backed up: 2", part.state.text())

    def test_a_hidden_game_is_not_named_in_the_settings(self):
        from steam_idle import save_guard_desk
        self.win.settings.asv_on, self.win.settings.hidden_games = True, [100]
        part = self.part()
        with mock.patch.object(save_guard_desk, "can_watch", lambda: True):
            self.desk.watch.playing = {100: 0.0}
            self.desk._show()
            self.app.processEvents()
        self.assertNotIn("100", part.state.text())
        self.assertIn("Waiting", part.state.text())

    def test_the_page_shows_what_the_program_backed_up(self):
        page = self.win.saves
        page.scan()
        end = time.monotonic() + 20
        while (page.found is None or page.busy) and time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.01)
        self.assertEqual(page.found.backups, [])
        self.desk._begin({100}, savegames.TAG_AUTO)
        self.run_jobs()
        self.assertEqual([b.tag for b in page.found.backups], [savegames.TAG_AUTO])
        newer = page.found.backups = page.found.backups * 2
        self.desk.watch.playing = {100: 0.0}
        self.desk._show()                       # a game was started: nothing about the list
        self.app.processEvents()
        self.assertIs(page.found.backups, newer)


if __name__ == "__main__":
    unittest.main()
