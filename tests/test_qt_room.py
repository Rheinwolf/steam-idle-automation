"""Room on full drives in the window: the tab in "Disk space" and the settings (v3.4.0). Steam and the drives are made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, room_desk, room_guard as rg
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
GIGA = rg.GIGA


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtRoomTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import room_tab, storage_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.steam = self.root / "steam"
        for appid, name, gb in ((10, "Alpha", 60), (20, "Beta", 50), (30, "Gamma", 3)):
            apps = self.steam / "steamapps"
            (apps / "common" / name).mkdir(parents=True)
            (apps / f"appmanifest_{appid}.acf").write_text(
                f'"AppState"\n{{\n "appid" "{appid}"\n "name" "{name}"\n "StateFlags" "4"\n "installdir" "{name}"\n "SizeOnDisk" "{gb * GIGA}"\n}}\n', encoding="utf-8")
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.asked, self.said, self.links, self.answer = [], [], [], True
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (storage_dialog, "find_steam_folder", lambda _p: self.steam),
                                   (storage_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (room_desk.SaveTools, "steam", lambda _self: self.steam), (room_desk.play_detect, "running_appids", lambda: set()),
                                   (room_desk.rg, "places", lambda libs: (rg.Place("D", "D:", 1000 * GIGA, 10 * GIGA, tuple(map(str, libs))),)),
                                   (room_tab, "ask", lambda _w, text, *_a: self.asked.append(text) or self.answer),
                                   (room_tab, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (room_tab.webbrowser, "open", self.links.append)):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=str(STEAMID64_BASE + 7), hidden_games=[30]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        self.desk, self.guard, self.jobs = engine.room, engine.save_guard, []
        self.desk.post = self.guard.post = self.jobs.append
        self.desk.store = lambda ids: setattr(self.win.settings, "room_never", ids)
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.guard._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import storage_dialog
        opened = []
        with mock.patch.object(storage_dialog, "show", opened.append):
            storage_dialog.open_storage(self.win, room=True)
        d = opened[0]
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    @staticmethod
    def names(d):
        return [g.name for g in d.room.table.model.rows()]

    def test_the_tab_says_what_could_go(self):
        d = self.dialog()
        self.assertEqual(self.names(d), ["Alpha", "Beta"])
        self.assertIn("D: 10.0 GB free of", d.room.text.text())
        self.assertTrue(d.trash_btn.isHidden() and d.folders.isHidden())
        self.assertFalse(d.never_btn.isHidden() or d.save_btn.isHidden() or d.remove_btn.isHidden())
        d.open_tab(1)
        self.assertTrue(d.never_btn.isHidden())
        self.assertFalse(d.trash_btn.isHidden() or d.folders.isHidden())
        d.open_tab(2)
        d.room.shown.setCurrentIndex(2)
        self.assertEqual(sorted(self.names(d)), ["Alpha", "Beta"])      # a hidden game is not named
        d.room.drive.setCurrentIndex(1)
        self.assertEqual(sorted(self.names(d)), ["Alpha", "Beta"])

    def test_never_and_again(self):
        d = self.dialog()
        d.room.never()
        self.assertEqual(self.said, ["Select a game in the list first."])
        d.room.table.select(lambda g: g.appid == 10)
        self.assertEqual(d.never_btn.text(), "Never suggest")
        d.never_btn.click()
        self.assertEqual(self.win.settings.room_never, [10])
        self.assertEqual(self.names(d), ["Beta"])
        d.room.shown.setCurrentIndex(2)
        d.room.table.select(lambda g: g.appid == 10)
        self.assertEqual(d.never_btn.text(), "Suggest again")
        d.never_btn.click()
        self.assertEqual(self.win.settings.room_never, [])

    def test_steam_uninstalls_and_the_list_follows(self):
        d = self.dialog()
        d.room.table.select(lambda g: g.appid == 10)
        self.answer = False
        d.uninstall()
        self.assertEqual((self.links, len(self.asked)), ([], 1))
        self.assertIn("no savegame backup of Alpha", self.asked[0])
        self.answer = True
        d.remove_btn.click()
        self.assertEqual(self.links, ["steam://uninstall/10"])
        d.room.look_for_gone()
        self.assertTrue(d.room.timer.isActive())
        (self.steam / "steamapps/appmanifest_10.acf").unlink()
        d.room.look_for_gone()
        self.run_jobs()
        self.assertFalse(d.room.timer.isActive())
        self.assertEqual((self.names(d), d.apps.model.rowCount()), (["Beta"], 2))

    def test_it_always_asks_and_only_a_whole_backup_counts(self):
        d = self.dialog()
        from steam_idle.qt_ui import room_tab
        d.room.table.select(lambda g: g.appid == 20)
        self.answer = False
        with mock.patch.object(room_tab.savegames, "list_backups", lambda _f: [mock.Mock(appid=20, whole=True)]):
            d.uninstall()
            self.assertEqual((self.links, len(self.asked)), ([], 1))
            self.assertIn("Beta", self.asked[0])
            self.assertNotIn("no savegame backup", self.asked[0])
            self.answer = True
            d.uninstall()
        self.assertEqual((self.links, len(self.asked)), (["steam://uninstall/20"], 2))
        with mock.patch.object(room_tab.savegames, "list_backups", lambda _f: [mock.Mock(appid=20, whole=False)]):
            d.uninstall()
        self.assertIn("no savegame backup of Beta", self.asked[2])
        started = []
        with mock.patch.object(self.guard, "start", lambda ids: started.append(ids) or False):
            d.save_btn.click()
        self.assertEqual((started, len(self.said)), ([[20]], 1))

    def test_the_list_of_installed_games_asks_too(self):
        d = self.dialog()
        d.open_tab(0)
        d.uninstall()
        self.assertEqual((self.links, self.asked), ([], []))            # nothing is marked
        d.apps.select(lambda a: a.appid == 10)
        self.answer = False
        d.remove_btn.click()
        self.assertEqual((self.links, len(self.asked)), ([], 1))
        self.assertIn("Alpha", self.asked[0])
        self.answer = True
        d.remove_btn.click()
        self.assertEqual(self.links, ["steam://uninstall/10"])

    def test_the_file_steam_deletes_is_found_whatever_the_folder_is_called(self):
        from steam_idle.qt_ui import room_tab
        for folder in ("", "Alpha", "a/b"):
            app = room_desk.storage.InstalledApp(10, "Alpha", self.steam, folder)
            self.assertTrue(room_tab.manifest(rg.item_of(app, "D", None, 0, None, False, 1.8e9)).is_file(), folder)

    def test_opening_the_tab_reads_again_after_a_stop(self):
        d = self.dialog()
        self.desk.view = room_desk.View()
        self.desk.stop()
        d.open_tab(2)
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_closing_leaves_nothing_behind(self):
        d = self.dialog()
        d.done(0)
        self.app.processEvents()
        self.desk.start()
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_the_settings(self):
        from steam_idle.qt_ui.room_tab import Room
        self.win.open_settings("room")
        self.app.processEvents()
        part = self.win.settings_page.findChildren(Room)[0]
        self.assertIn("Not looked yet.", part.state.text())
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("marked games: 2", part.state.text())
        self.assertNotIn("Gamma", part.state.text())


if __name__ == "__main__":
    unittest.main()
