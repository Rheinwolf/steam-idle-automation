"""Steam's downloads in the window: the dialog, the settings and the pause (v3.4.6). Every game and every byte is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, downloads as dl, pc_power, play_detect
from steam_idle.config import Settings
from steam_idle.i18n import Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
GB, DAY = 1024 ** 3, 86400


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtDownloadsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import downloads_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.steam, self.now = self.root / "Steam", time.time()
        (self.steam / "steamapps").mkdir(parents=True)
        dl.save(cfg.DATA_DIR / dl.FILE_NAME, {1: 5}, [dl.Done(50, "Epsilon", int(self.now - 3600), 40 * GB, True, 1000, 40 * GB), dl.Done(60, "Zeta & Co", int(self.now - 3 * DAY), GB)], dl.options_from({}), self.now)
        self.game(10, "Alpha", 4 | 2 | 8, 5 * GB, GB)
        self.game(20, "Beta", 512 | 2, 10 * GB, 5 * GB)
        self.said, self.shown = [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (play_detect, "running_appids", lambda *_a: {999}), (play_detect, "env_disabled", lambda: False),
                                   (downloads_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (downloads_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (downloads_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", hidden_games=[]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        self.engine = self.win.live.engine
        self.desk, self.jobs = self.engine.downloads, []
        self.desk.post, self.desk._clock, self.desk.tools = self.jobs.append, lambda: self.now, SimpleNamespace(steam=lambda: self.steam)
        self.win.live.post = lambda fn: fn()

    def game(self, appid, name, flags, need=0, have=0, updated=0):
        (self.steam / "steamapps" / f"appmanifest_{appid}.acf").write_text(
            f'"AppState"\n{{\n"appid" "{appid}"\n"name" "{name}"\n"StateFlags" "{flags}"\n"BytesToDownload" "{need}"\n"BytesDownloaded" "{have}"\n"LastUpdated" "{updated}"\n}}', encoding="utf-8")

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import downloads_dialog
        with mock.patch.object(downloads_dialog, "show", lambda _d: None):
            d = downloads_dialog.open_downloads(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    @staticmethod
    def rows(table):
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def test_what_is_open_and_what_was_loaded(self):
        d = self.dialog()
        self.assertEqual(self.rows(d.now), [("Alpha", "Held back: something is running", "Update", "1.0 GB", "5.0 GB", "20 %"), ("Beta", "Paused in Steam", "New", "5.0 GB", "10.0 GB", "50 %")])
        self.assertIn("Open: 2 · 6.0 GB of 15.0 GB", d.sums.text())
        self.assertIn("Steam waits", d.state.text())
        self.assertEqual([(r[0], r[2], r[3], r[5]) for r in self.rows(d.done_table)], [("Epsilon", "New", "40.0 GB", "41.0 MB/s"), ("Zeta & Co", "Update", "1.0 GB", "")])
        self.assertIn("Finished: 2 · 41.0 GB in all", d.done_line.text())
        self.assertFalse(d.chart.isHidden())
        d.grab()

    def test_nothing_to_do(self):
        for x in (10, 20):
            self.game(x, "A", 4)
        d = self.dialog()
        self.assertTrue(d.now.isHidden())
        self.assertIn("Everything is up to date", d.sums.text())
        self.assertFalse(d.way_btn.isEnabled())
        d.grab()

    def test_making_way(self):
        d = self.dialog()
        self.assertEqual((d.way_btn.text(), d.way_btn.isEnabled()), ("Make way now", True))
        d.way_btn.click()
        self.app.processEvents()
        self.assertTrue(self.desk.view.way)
        self.assertEqual(d.way_btn.text(), "Go on idling")
        self.assertIn("Idling makes way.", d.state.text())
        d.way_btn.click()
        self.app.processEvents()
        self.assertFalse(self.desk.view.way)

    def test_the_pc_and_the_pause(self):
        self.desk.start()
        self.run_jobs()
        self.game(10, "Alpha", 4 | 2 | 1024, 5 * GB, 2 * GB)
        self.now += 15
        self.desk.start()
        self.run_jobs()
        self.assertEqual(self.desk.view.items[0].state, dl.RUNNING)
        self.assertEqual(self.engine._power_work().get(pc_power.LOADS), pc_power.TEST)
        self.win.settings.dl_power = "off"
        self.assertNotIn(pc_power.LOADS, self.engine._power_work())

    def test_a_hidden_game_is_not_named(self):
        self.win.settings.hidden_games = [10, 50]
        d = self.dialog()
        self.assertEqual(([r[0] for r in self.rows(d.now)], [r[0] for r in self.rows(d.done_table)]), (["Beta"], ["Zeta & Co"]))

    def test_export_and_forget(self):
        from steam_idle.qt_ui import downloads_dialog
        d, target = self.dialog(), self.root / "out.csv"
        with mock.patch.object(downloads_dialog.QFileDialog, "getSaveFileName", lambda *_a: (str(target), "")):
            d.export()
            self.assertIn("Epsilon", target.read_text(encoding="utf-8-sig"))
            with mock.patch.object(downloads_dialog, "in_background", lambda _w, _work, done: done(OSError("full"))):
                d.export()
        self.assertEqual((self.said, self.shown), (["full"], [target]))
        for yes, left in ((False, 2), (True, 0)):
            with mock.patch.object(downloads_dialog, "ask", return_value=yes) as question:
                d.forget()
            self.app.processEvents()
            self.assertEqual(len(self.rows(d.done_table)), left)
            self.assertTrue(question.call_args[0][1].startswith("Remove all"))
        self.assertEqual(dl.load(cfg.DATA_DIR / dl.FILE_NAME)["done"], [])

    def test_closing_leaves_nothing_behind(self):
        d = self.dialog()
        d.done(0)
        self.app.processEvents()
        self.desk.start()
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_the_settings(self):
        from steam_idle.qt_ui.downloads_dialog import Downloads
        self.win.open_settings("downloads")
        self.desk.wake()
        self.run_jobs()
        part = self.win.settings_page.findChildren(Downloads)[0]
        self.assertIn("Open: 2", part.state.text())
        self.win.grab()


if __name__ == "__main__":
    unittest.main()
