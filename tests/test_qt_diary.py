"""The play diary in the window: the dialog and the settings (v3.4.1). Every game and every hour is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import cache_store, config as cfg, diary_desk as dd, play_diary as pd, play_history
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID, HOUR = str(STEAMID64_BASE + 7), 3600


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtDiaryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import diary_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        noon = int(pd.day_start(pd.day_of(time.time(), 0), 0)) + 12 * HOUR
        self.now = noon + 8 * HOUR
        runs = {f"{noon}-10": noon + 2 * HOUR, f"{noon + 3 * HOUR}-20": noon + 4 * HOUR, f"{noon - 48 * HOUR}-10": noon - 45 * HOUR, f"{noon - 20 * 24 * HOUR}-30": noon - 20 * 24 * HOUR + HOUR}
        pd.save(cfg.DATA_DIR / pd.FILE_NAME, {"accounts": {SID: {"since": noon - 90 * 24 * HOUR, "runs": runs, "told": {}}}, "names": {"30": "Gamma"}}, 0, self.now)
        self.asked, self.said, self.shown, self.answer = [], [], [], True
        history = SimpleNamespace(runs={"idle": {10: [(0, 90 * HOUR)]}, "ach": {}}, since=0, log_from=0)
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None), (play_history, "load", lambda *_a: history),
                                   (dd, "can_watch", lambda: True), (diary_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (diary_dialog, "ask", lambda _w, text, *_a: self.asked.append(text) or self.answer),
                                   (diary_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (diary_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, hidden_games=[]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60)]
        self.desk, self.jobs = engine.diary, []
        self.desk.post, self.desk._clock = self.jobs.append, lambda: self.now
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import diary_dialog
        with mock.patch.object(diary_dialog, "show", lambda _d: None):
            d = diary_dialog.open_diary(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        table = d.tables[d.show_key]
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def test_the_periods(self):
        d = self.dialog()
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Beta"])
        self.assertEqual(self.rows(d)[0][5], "10.0")        # 100 hours at Steam, 90 of them idled
        self.assertIn("Played yourself: 6 h", d.sums.text())
        self.assertIn("days with playing: 2", d.sums.text())
        self.assertFalse(d.chart.isHidden())
        d.open_period("today")
        self.assertIn("Played yourself: 3 h", d.sums.text())
        self.assertTrue(d.chart.isHidden())
        d.open_period("month")
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Beta", "Gamma"])
        self.assertIn("Your whole library: Steam says 101.0 h, 90.0 h of that were idled, 11.0 h are left", d.status.text())
        for period in pd.PERIODS:
            d.open_period(period)
            d.grab()

    def test_the_four_lists(self):
        d = self.dialog()
        d.open_period("all")
        for index, want in enumerate((3, 3, 4, 2)):
            d.shown.setCurrentIndex(index)
            self.assertEqual(len(self.rows(d)), want, d.show_key)
            self.assertEqual(d.forget_btn.isHidden(), d.show_key != "sessions")
            self.assertEqual(d.tabs.isHidden(), d.show_key == "library")
            d.grab()
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Beta"])
        d.search.setText("bet")
        self.assertEqual([r[0] for r in self.rows(d)], ["Beta"])

    def test_a_hidden_game_is_not_named(self):
        self.win.settings.hidden_games = [10]
        d = self.dialog()
        d.open_period("all")
        self.assertNotIn("Alpha", str(self.rows(d)) + d.sums.text())

    def test_deleting_sessions(self):
        d = self.dialog()
        d.shown.setCurrentIndex(2)
        d.forget()
        self.assertEqual(self.said, ["Select a session in the list first."])
        d.tables["sessions"].select(lambda s: s.appid == 20)
        self.answer = False
        d.forget_btn.click()
        self.assertEqual((len(self.asked), len(self.rows(d))), (1, 3))
        self.answer = True
        d.forget_btn.click()
        self.app.processEvents()
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Alpha"])
        self.assertIn(0, pd.load(cfg.DATA_DIR / pd.FILE_NAME)["accounts"][SID]["runs"].values())

    def test_export(self):
        from steam_idle.qt_ui import diary_dialog
        d, target = self.dialog(), self.root / "out.csv"
        with mock.patch.object(diary_dialog.QFileDialog, "getSaveFileName", lambda *_a: (str(target), "")):
            d.export_btn.click()
        self.assertEqual(self.shown, [target])
        self.assertIn("Alpha", target.read_text(encoding="utf-8-sig"))
        with mock.patch.object(diary_dialog, "in_background", lambda _w, _work, done: done(OSError("full"))), \
             mock.patch.object(diary_dialog.QFileDialog, "getSaveFileName", lambda *_a: (str(target), "")):
            d.export_btn.click()
        self.assertEqual((self.said, len(self.shown)), (["full"], 1))

    def test_closing_leaves_nothing_behind(self):
        d = self.dialog()
        d.done(0)
        self.app.processEvents()
        self.desk.start()
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_the_settings(self):
        from steam_idle.qt_ui.diary_dialog import Diary
        self.win.open_settings("diary")
        self.desk.wake()
        self.run_jobs()
        part = self.win.settings_page.findChildren(Diary)[0]
        self.assertIn("Today: Played yourself: 3 h", part.state.text())
        self.assertIn("11.0 h are left", part.state.text())
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())


if __name__ == "__main__":
    unittest.main()
