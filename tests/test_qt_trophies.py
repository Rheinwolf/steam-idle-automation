"""The trophy cabinet in the window: the dialog and the settings (v3.4.3). Every achievement is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, trophies as tr
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

from test_trophies import answer, raw

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtTrophiesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import trophies_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.shown = [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (trophies_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (trophies_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (trophies_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, api_key="x" * 32), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000, achievements_unlocked=2), Game(20, "Beta", 60, achievements_unlocked=1)]
        engine.ach_done = {20}
        self.desk, self.jobs, self.code = engine.trophies, [], ""
        self.steam = {10: raw(10, 5, 60), 20: raw(20, 0.4)}
        self.desk.post, self.desk._fetch, self.desk._unlocks = self.jobs.append, self.fetch, lambda _a: ()
        self.win.live.post = lambda fn: fn()

    def fetch(self, _key, _account, appids, _language):
        if self.code:
            raise tr.TrophyError(self.code)
        return tr.parse(answer(*(self.steam[a] for a in appids)))

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import trophies_dialog
        with mock.patch.object(trophies_dialog, "show", lambda _d: None):
            d = trophies_dialog.open_trophies(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        table = d.tables[d.show_key]
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def test_the_lists(self):
        d = self.dialog()                   # opening it asks Steam
        self.assertEqual(self.rows(d), [("T20-0", "0.4 %", "Beta", "Do 0"), ("T10-0", "5.0 %", "Alpha", "Do 0"), ("T10-1", "60.0 %", "Alpha", "Do 1")])
        self.assertIn("Achievements: 3 · points: 272 · games: 2", d.sums.text())
        self.assertIn("up to 1 %: 1 · 1 % to 5 %: 1", d.steps.text())
        d.search.setText("alpha t10-0")
        self.assertEqual([r[0] for r in self.rows(d)], ["T10-0"])
        d.search.setText("")
        d.shown.setCurrentIndex(1)
        self.assertEqual(self.rows(d), [("Beta", "250", "1/6", "1", "0.4 %"), ("Alpha", "22", "2/7", "1", "5.0 %")])
        d.shown.setCurrentIndex(2)
        self.assertEqual((self.rows(d), d.status.text()), ([], "Nothing in here yet."))
        self.steam[10] = raw(10, 5, 60, 2)
        self.win.live.engine.games = [Game(10, "Alpha", 6000, achievements_unlocked=3), Game(20, "Beta", 60, achievements_unlocked=1)]
        d.look()
        self.run_jobs()
        self.assertEqual([r[:3] for r in self.rows(d)], [("T10-2", "2.0 %", "Alpha")])

    def test_without_help(self):
        d = self.dialog()
        d.own.setChecked(True)
        self.assertTrue(self.win.settings.trophy_own)
        self.assertEqual([r[2] for r in self.rows(d)], ["Alpha", "Alpha"])
        self.assertEqual(d.status.text(), "Games left out by the options: 1")

    def test_the_buttons(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.trophies_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("T20-0", target.read_text(encoding="utf-8-sig"))
        self.code = tr.LIMIT
        self.win.live.engine.games = [Game(10, "Alpha", 6000, achievements_unlocked=9)]
        d.look()
        self.run_jobs()
        self.assertIn("15 minutes", d.state.text())
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.trophies_dialog import Trophies
        self.win.open_settings("trophies")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Trophies)[0]
        self.assertEqual(part.state.text(), "Steam has not been asked yet.")
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("points: 272", part.state.text())


if __name__ == "__main__":
    unittest.main()
