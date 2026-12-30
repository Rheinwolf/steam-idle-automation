"""The Steam Cloud in the window: the dialog with games and files, and the lines in the settings (v3.5.3). Steam is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, cloud_desk as desk_, cloud_saves as cs, config as cfg, remote_cloud
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from tests.test_cloud import ME, Steam

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
EN = Translator("en")


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtCloudTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import cloud_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.shown, self.opened = [], [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None), (desk_, "FILE_SECONDS", 0.0),
                                   (desk_, "find_steam_folder", lambda _p: None), (cloud_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (cloud_dialog, "tell", lambda _w, text, **_k: self.said.append(text)), (cloud_dialog, "show_path", lambda _w, path: self.shown.append(path)),
                                   (cloud_dialog, "open_path", self.opened.append), (cloud_dialog.webbrowser, "open", self.opened.append)):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=ME, api_key="x" * 32, cl_pause=0.5, cl_free_mb=0, cl_dir=str(self.root / "copies")), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        self.steam, self.jobs, self.desk = Steam(), [], self.win.live.engine.cloud
        d = self.desk
        d.post, d._session, d._login, d._owner, d._there, d._opener = self.jobs.append, (lambda _s: self.steam), (lambda _s: ME), (lambda _s: ME), (lambda _s: {10}), lambda url: self.steam.file(url)
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import cloud_dialog
        with mock.patch.object(cloud_dialog, "show", lambda _d: None):
            d = cloud_dialog.open_cloud(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        model = d.current.model
        return [tuple(c.text(r) for c in model.columns) for r in model.rows()]

    def test_the_games(self):
        d = self.dialog()                   # opening it asks Steam
        self.assertEqual(self.rows(d), [("Beta & Söhne", "1", "3 KB", EN("cl_state_none")), ("Alpha", "2", "9 B", EN("cl_state_none"))])
        d.shown.setCurrentIndex(remote_cloud.SHOWN.index("absent"))
        self.assertEqual([r[0] for r in self.rows(d)], ["Beta & Söhne"])
        d.shown.setCurrentIndex(0)
        d.search.setText("alp")
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha"])
        d.search.setText("nothing")
        self.assertEqual(d.status.text(), EN("trophy_empty"))
        d.search.setText("")
        d.copy()
        self.assertFalse(d.stop_btn.isHidden())
        self.run_jobs()
        self.assertTrue(d.stop_btn.isHidden())
        d.shown.setCurrentIndex(remote_cloud.SHOWN.index("open"))
        self.assertEqual(self.rows(d), [])
        self.assertTrue((self.root / "copies/Alpha/save/one.sav").is_file())

    def test_the_files_of_a_game(self):
        d = self.dialog()
        d.open_game(d.table.model.rows()[1])
        self.run_jobs()
        self.assertEqual([(r[0], r[2], r[4]) for r in self.rows(d)], [("save/one.sav", "3 B", ""), ("save/two.sav", "6 B", "")])
        self.assertTrue(d.shown.isHidden() and not d.back_btn.isHidden() and not d.folder_btn.isEnabled())
        d.copy()
        self.run_jobs()
        self.assertEqual(([r[4] for r in self.rows(d)], {a for a, _n in self.steam.fetched}), ([EN("cl_yes")] * 2, {10}))
        d.open_folder()
        self.assertEqual(self.opened, [self.root / "copies" / "Alpha"])
        d.open_game(None)
        self.assertEqual((len(self.rows(d)), d.back_btn.isHidden()), (2, True))

    def test_a_game_opened_while_steam_is_busy(self):
        """v3.5.4: the list stayed empty, without a word."""
        d = self.dialog()
        d.look()                            # the list is being read again
        d.open_game(d.table.model.rows()[1])
        self.assertEqual(self.rows(d), [])
        self.run_jobs()
        self.run_jobs()
        self.assertEqual([r[0] for r in self.rows(d)], ["save/one.sav", "save/two.sav"])
        asked = len(self.steam.asked)
        d._news(None)
        self.run_jobs()
        self.assertEqual(len(self.steam.asked), asked)
        self.steam.code = 500               # an error is not asked again and again
        self.steam.games[10][1]["third"] = b"3"
        d.open_game(None)
        self.desk._files.clear()
        d.open_game(d.table.model.rows()[1])
        for _i in range(4):
            self.run_jobs()
            d._news(None)
        self.assertEqual(len(self.steam.asked), asked + 1)

    def test_the_menu(self):
        d = self.dialog()
        row = d.table.model.rows()[1]
        actions = d.menu(row).menuActions()
        self.assertEqual(len(actions), 3)
        actions[2].trigger()
        self.assertEqual(self.opened, [cs.SHOW_URL.format(10)])
        actions[0].trigger()
        self.run_jobs()
        self.assertEqual({a for a, _n in self.steam.fetched}, {10})
        self.assertEqual(len(d.menu(row).menuActions()), 4)
        del self.steam.games[10]
        self.steam.games[30] = ["Gamma", {"a": b"a"}]
        d.look()
        self.run_jobs()
        d.shown.setCurrentIndex(remote_cloud.SHOWN.index("gone"))
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha"])
        self.assertEqual(len(d.menu(d.table.model.rows()[0]).menuActions()), 1)         # only its folder

    def test_the_buttons(self):
        d = self.dialog()
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.cloud_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("Alpha", target.read_text(encoding="utf-8-sig"))
        self.steam.code = 429
        d.look()
        self.run_jobs()
        self.assertIn("15 minutes", d.state.text())
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.cloud_dialog import Cloud
        self.win.open_settings("cloud")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Cloud)[0]
        self.assertIn(str(self.root / "copies"), part.state.text())
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertEqual(self.steam.asked, [0])
        part.now.click()
        self.run_jobs()
        self.assertEqual(len(self.steam.fetched), 3)
        with mock.patch.object(part, "pick_folder", return_value=str(self.root / "else")):
            part.pick()
        self.assertEqual(self.win.settings.cl_dir, str(self.root / "else"))


if __name__ == "__main__":
    unittest.main()
