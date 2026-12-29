"""Games from other shops in the window: the dialog and the settings (v3.5.6). The launchers are made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, kept, other_shops as osh
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE
from steam_idle.wishlist import WishItem

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtShopsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import shops_dialog, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        old = cfg.DATA_DIR
        cfg.set_data_dir(self.root / "data")
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        self.addCleanup(mock.patch.stopall)
        self.said, self.shown, self.opened = [], [], []
        for where, name, value in ((qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                                   (shops_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (shops_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (shops_dialog, "show_path", lambda _w, path: self.shown.append(path)),
                                   (shops_dialog.webbrowser, "open", self.opened.append)):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, api_key="x" * 32), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Delta")]
        self.desk, self.jobs = engine.shops, []
        self.found = {"epic": ("ok", [osh.Found("epic", "Alpha", True), osh.Found("epic", "Omega")]), "galaxy": ("ok", [osh.Found("gog", "Alpha", False, 90), osh.Found("gog", "Beta Deluxe Edition"), osh.Found("gog", "Zork")]), "heroic": ("missing", [])}
        self.desk.post, self.desk._look, self.desk._wishes = self.jobs.append, lambda *_a: self.found, lambda _a: kept.Wishes([WishItem(50, "Omega")], 1.0)
        self.win.live.post = lambda fn: fn()

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import shops_dialog
        with mock.patch.object(shops_dialog, "show", lambda _d: None):
            d = shops_dialog.open_shops(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        return [tuple(c.text(r) for c in d.table.model.columns) for r in d.table.model.rows()]

    def pick(self, d, key):
        d.shown.setCurrentIndex(osh.SHOWN.index(key))

    def test_the_list(self):
        d = self.dialog()                   # opening it reads the files
        self.assertEqual(self.rows(d), [("Alpha", "Epic Games, GOG", "in your library", "✓", "1.5 h"), ("Beta Deluxe Edition", "GOG", "probably in your library", "", ""), ("Omega", "Epic Games", "on your wishlist", "", ""), ("Zork", "GOG", "", "", "")])
        self.assertIn("4 games from other stores", d.sums.text())
        self.assertIn("Heroic", d.state.text())
        for key, names in (("steam", ["Alpha", "Beta Deluxe Edition"]), ("wish", ["Omega"]), ("only", ["Omega", "Zork"]), ("twice", ["Alpha"]), ("here", ["Alpha"])):
            self.pick(d, key)
            self.assertEqual([r[0] for r in self.rows(d)], names)
        self.pick(d, "all")
        d.shop.setCurrentIndex(2)
        self.assertEqual((d.shop_key, len(self.rows(d))), ("gog", 3))
        d.search.setText("zo")
        self.assertEqual([r[0] for r in self.rows(d)], ["Zork"])
        d.search.setText("nothing")
        self.assertTrue(d.status.text())

    def test_not_the_same_game(self):
        d = self.dialog()
        beta = d.table.model.rows()[1]
        actions = d.menu(beta).actions()
        self.assertEqual(len(actions), 2)
        actions[0].trigger()
        self.assertEqual(self.opened, ["https://store.steampowered.com/app/20/"])
        actions[1].trigger()
        self.assertEqual((self.win.settings.shops_apart, self.rows(d)[1][2]), (["Beta Deluxe Edition"], ""))
        d.menu(d.table.model.rows()[1]).actions()[0].trigger()
        self.assertEqual((self.win.settings.shops_apart, self.rows(d)[1][2]), ([], "probably in your library"))
        self.assertEqual(d.menu(d.table.model.rows()[3]).actions(), [])

    def test_the_buttons(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.shops_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("Zork", target.read_text(encoding="utf-8-sig"))
        self.found = {"epic": ("missing", []), "galaxy": ("broken", [])}
        d.look()
        self.assertFalse(d.stop_btn.isHidden())
        self.run_jobs()
        self.assertEqual([r[0] for r in self.rows(d)], ["Alpha", "Beta Deluxe Edition", "Zork"])
        self.desk.blocked = lambda: True
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.shops_dialog import Shops
        self.win.open_settings("shops")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Shops)[0]
        self.assertEqual(part.state.text(), "Nothing has been read yet.")
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("4 games from other stores", part.state.text())


if __name__ == "__main__":
    unittest.main()
