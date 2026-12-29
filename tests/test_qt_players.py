"""How many people play the games of the library, in the window: the dialog and the settings (v3.5.2). Steam is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, players_now as pn, remote_players
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
DAY = 86400.0


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtPlayersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import players_dialog, window as qw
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
                                   (players_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (players_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (players_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=str(STEAMID64_BASE + 7), api_key="x" * 32, players_sure=0, players_pause=0.5), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Delta")]
        self.desk, self.jobs, self.now = engine.players, [], time.time()
        self.steam = {10: 12345, 20: 3, 30: 0, 40: None}
        self.desk.post, self.desk._fetch, self.desk._clock = self.jobs.append, self.fetch, lambda: self.now
        mock.patch("steam_idle.players_desk.breathe").start()
        self.win.live.post = lambda fn: fn()

    def fetch(self, appid):
        self.desk._stop.wait = lambda _s=None: self.desk._stop.is_set()
        if isinstance(self.steam, str):
            raise pn.PlayersError(self.steam)
        return self.steam[appid]

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import players_dialog
        with mock.patch.object(players_dialog, "show", lambda _d: None):
            d = players_dialog.open_players(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        table = d.pages.currentWidget()
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def pick(self, d, key):
        d.shown.setCurrentIndex(remote_players.SHOWN.index(key))

    def test_the_lists(self):
        for back in range(5, 0, -1):
            for appid, n in ((10, 1000), (20, 3), (30, 0)):
                self.desk._book().learn(appid, n, self.now - back * DAY, self.desk.options)
        d = self.dialog()                   # opening it asks Steam
        self.assertEqual(self.rows(d), [("Alpha", "Crowded · Waking up", "12,345", "1,000", "+1134 %", "12,345", "100 h"), ("Beta", "Hardly anybody", "3", "3", "±0 %", "3", "1 h"),
                                        ("Gamma", "Nobody", "0", "0", "", "0", "0 h"), ("Delta", "Steam does not count it", "–", "", "", "", "0 h")])
        self.assertEqual(d.sums.text(), "Players right now: 12,348 in 4 of your games. Games without a single soul: 1.")
        self.pick(d, "empty")
        self.assertEqual([r[0] for r in self.rows(d)], ["Gamma"])
        d.search.setText("alp")
        self.assertEqual((self.rows(d), d.status.text()), ([], "Nothing in here yet."))
        self.pick(d, "news")
        self.assertEqual(self.rows(d), [("Alpha", "Waking up", "12,345", "1,000", time.strftime("%Y-%m-%d %H:%M", time.localtime(int(self.now))))])
        d.search.setText("")
        self.steam[10] = 100
        self.now += DAY
        d.look()
        self.run_jobs()
        self.assertEqual([r[1] for r in self.rows(d)], ["Falling asleep", "Waking up"])

    def test_the_buttons(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.players_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("Steam does not count it", target.read_text(encoding="utf-8-sig"))
        self.steam = pn.LIMIT
        self.now += DAY
        d.look()
        self.run_jobs()
        self.assertIn("15 minutes", d.state.text())
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.players_dialog import Players
        self.win.open_settings("players")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Players)[0]
        self.assertEqual(part.state.text(), "Steam has not been asked yet.")
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("in 4 of your games", part.state.text())


if __name__ == "__main__":
    unittest.main()
