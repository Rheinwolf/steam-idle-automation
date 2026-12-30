"""Games that can no longer be bought in the window: the dialog and the settings (v3.4.7). The shop is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, gone_games as gg, remote_gone
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtGoneTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import gone_dialog, window as qw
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
                                   (gone_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (gone_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (gone_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, api_key="x" * 32), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Delta")]
        self.desk, self.jobs, self.code = engine.gone, [], ""
        self.shop = {10: "unsold", 20: "sold", 30: "region", 40: "page"}
        self.desk.post, self.desk._fetch = self.jobs.append, self.fetch
        self.win.settings.gone_sure, self.win.settings.gone_pause = 0, 0.5
        self.win.live.post = lambda fn: fn()

    def fetch(self, appids, _country):
        if self.code:
            raise gg.ShopError(self.code)
        return {a: gg.Offer(self.shop[a], 0) for a in appids}

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import gone_dialog
        with mock.patch.object(gone_dialog, "show", lambda _d: None):
            d = gone_dialog.open_gone(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        table = d.pages.currentWidget()
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def pick(self, d, key):
        d.shown.setCurrentIndex(remote_gone.SHOWN.index(key))

    def test_the_lists(self):
        d = self.dialog()                   # opening it asks Steam
        before = "before " + time.strftime("%Y-%m-%d")
        self.assertEqual(sorted(self.rows(d)), [("Alpha", "No longer sold", before, "100 h"), ("Delta", "Store page gone", before, "0 h"), ("Gamma", "Not in your country", before, "0 h")])
        self.assertEqual(d.sums.text(), "No longer for sale: 3 of 4 games.")
        self.pick(d, "page")
        self.assertEqual([r[0] for r in self.rows(d)], ["Delta"])
        d.search.setText("alp")
        self.assertEqual((self.rows(d), d.status.text()), ([], "Nothing in here yet."))
        d.search.setText("")
        self.pick(d, "news")
        self.assertEqual(self.rows(d), [])
        self.shop |= {20: "page", 40: "sold"}
        d.look()
        self.run_jobs()
        self.assertEqual(sorted(r[:2] for r in self.rows(d)), [("Beta", "Store page gone"), ("Delta", "For sale again")])
        self.pick(d, "all")
        self.assertEqual(self.rows(d)[0][:3], ("Beta", "Store page gone", time.strftime("%Y-%m-%d")))

    def test_the_buttons(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.gone_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("Not in your country", target.read_text(encoding="utf-8-sig"))
        self.code = gg.LIMIT
        d.look()
        self.run_jobs()
        self.assertIn("15 minutes", d.state.text())
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.gone_dialog import Gone
        self.win.open_settings("gone")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Gone)[0]
        self.assertEqual(part.state.text(), "Steam has not been asked yet.")
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("3 of 4 games", part.state.text())


if __name__ == "__main__":
    unittest.main()
