"""The pile of shame in the window: the dialog and the settings (v3.4.4). Every game and every hour is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import beat_times, cache_store, config as cfg, pile_desk as pk, play_history, shame_pile as sp
from steam_idle.beat_times import BeatTime
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID, DAY = str(STEAMID64_BASE + 7), 86400


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtPileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import pile_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.now = time.time()
        days = {(sp.today(self.now - i * DAY)).isoformat(): [3 + i, 1, 1, 0, 0, 600] for i in range(1, 6)}
        sp.save(cfg.DATA_DIR / sp.FILE_NAME, {"accounts": {SID: {**sp.empty(), "days": days}}}, SID)
        self.said, self.shown = [], []
        history = SimpleNamespace(runs={"idle": {}, "ach": {}}, since=0, log_from=0)
        times = {10: BeatTime(main=10.0, reports=9), 20: BeatTime(main=5.0, reports=9), 30: BeatTime(main=2.0, reports=9), 50: BeatTime(main=1.0, reports=9)}
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None), (play_history, "load", lambda *_a: history),
                                   (pk.PileDesk, "_played", lambda _self: {10: int(self.now - DAY), 20: int(self.now - 400 * DAY)}), (beat_times, "load_cache", lambda _p: times),
                                   (pile_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (pile_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (pile_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, hidden_games=[]), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.games = [Game(10, "Alpha", 540, recent_minutes=120), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Delta & Co"), Game(50, "Epsilon", 90)]
        self.desk, self.jobs = engine.pile, []
        self.desk.post, self.desk._clock = self.jobs.append, lambda: self.now
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import pile_dialog
        with mock.patch.object(pile_dialog, "show", lambda _d: None):
            d = pile_dialog.open_pile(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        return [tuple(c.text(r) for c in d.table.model.columns) for r in d.table.model.rows()]

    def test_what_to_finish_next(self):
        d = self.dialog()
        self.assertEqual([r[:2] for r in self.rows(d)], [("Alpha", "Playing"), ("Beta", "Left lying"), ("Gamma", "Never touched"), ("Delta & Co", "Never touched")])
        self.assertEqual((self.rows(d)[0][3], self.rows(d)[0][5]), ("10.0", "90 %"))
        self.assertIn("Games on the pile: 4, time left: 7.0 h", d.sums.text())
        self.assertIn("without a known time: 1", d.sums.text())
        self.assertIn(": -6 games", d.sums.text())
        self.assertIn("Finished: 20 %", d.counts.text())
        self.assertIn("Furthest on first", d.status.text())
        self.assertFalse(d.chart.isHidden())
        d.grab()

    def test_every_list(self):
        from steam_idle.remote_pile import SHOWN
        d = self.dialog()
        for i, want in enumerate((4, 2, 1, 1, 1, 0, 0, 0, 5)):
            d.shown.setCurrentIndex(i)
            self.assertEqual((len(self.rows(d)), d.shown.itemText(i).endswith(f"({want})")), (want, True), SHOWN[i])
            d.grab()
        d.search.setText("bet")
        self.assertEqual([r[0] for r in self.rows(d)], ["Beta"])

    def test_marks(self):
        d = self.dialog()
        d.open_menu()
        self.assertEqual(self.said, ["Select a game in the list first."])
        row = next(r for r in d.table.model.rows() if r.appid == 20)
        menu = d.menu([row])
        self.assertEqual(len(menu.actions()), len(sp.MARKS) + 2)         # nothing to take back yet
        next(a for a in menu.actions() if a.text() == "Given up").trigger()
        self.app.processEvents()
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Gamma", "Delta & Co"])
        d.shown.setCurrentIndex(6)
        self.assertEqual(self.rows(d)[0][:2], ("Beta", "Given up ✋"))
        next(a for a in d.menu(d.table.model.rows()).actions() if a.text() == "Decide automatically").trigger()
        self.app.processEvents()
        self.assertEqual(self.rows(d), [])

    def test_several_at_once(self):
        d = self.dialog()
        rows = d.table.model.rows()
        d.table.select(lambda r: r.appid in (30, 40))
        self.assertEqual({r.appid for r in d.marked(rows[2])}, {30, 40})
        self.assertEqual([r.appid for r in d.marked(rows[0])], [10])

    def test_own_time(self):
        d = self.dialog()
        row = next(r for r in d.table.model.rows() if r.appid == 40)
        with mock.patch.object(self.win.overview, "ask_own_time", lambda r: beat_times.save_own(cfg.DATA_DIR / beat_times.OWN_FILE_NAME, {r.appid: 3.0})):
            d.own_time(row)
            self.run_jobs()
        self.assertEqual(next(r for r in self.rows(d) if r[0] == "Delta & Co")[3], "3.0")

    def test_a_hidden_game_is_not_named(self):
        self.win.settings.hidden_games = [10]
        d = self.dialog()
        d.shown.setCurrentIndex(8)
        self.assertNotIn("Alpha", str(self.rows(d)))

    def test_export(self):
        from steam_idle.qt_ui import pile_dialog
        d, target = self.dialog(), self.root / "out.csv"
        with mock.patch.object(pile_dialog.QFileDialog, "getSaveFileName", lambda *_a: (str(target), "")):
            d.export()
            self.assertIn("Alpha", target.read_text(encoding="utf-8-sig"))
            with mock.patch.object(pile_dialog, "in_background", lambda _w, _work, done: done(OSError("full"))):
                d.export()
        self.assertEqual((self.said, self.shown), (["full"], [target]))

    def test_closing_leaves_nothing_behind(self):
        d = self.dialog()
        d.done(0)
        self.app.processEvents()
        self.desk.start()
        self.run_jobs()
        self.assertTrue(self.desk.view.loaded)

    def test_the_settings(self):
        from steam_idle.qt_ui.pile_dialog import Pile
        self.win.open_settings("pile")
        self.desk.wake()
        self.run_jobs()
        part = self.win.settings_page.findChildren(Pile)[0]
        self.assertIn("Games on the pile: 4", part.state.text())
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())


if __name__ == "__main__":
    unittest.main()
