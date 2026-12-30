"""The DLCs of the own games in the window: the dialog and the settings (v3.4.9). The shop is made up."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import addons as ad, cache_store, config as cfg, remote_addons
from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from steam_idle.savegames import STEAMID64_BASE

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
SID = str(STEAMID64_BASE + 7)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtAddonsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import addons_dialog, window as qw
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
                                   (addons_dialog, "in_background", lambda _w, work, done: done(work())),
                                   (addons_dialog, "tell", lambda _w, text, **_k: self.said.append(text)),
                                   (addons_dialog, "show_path", lambda _w, path: self.shown.append(path))):
            mock.patch.object(where, name, value).start()
        self.win = qw.MainWindow(Settings(language="en", steam_id=SID, api_key="x" * 32), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.resize(1300, 900)
        engine = self.win.live.engine
        engine.loading = False
        engine.games = [Game(10, "Alpha", 6000), Game(20, "Beta", 60), Game(30, "Gamma"), Game(40, "Delta")]
        self.desk, self.jobs, self.code = engine.addons, [], ""
        self.shop = {11: ad.Offer("paid", 4, "Alpha: One", 400, 400, 0, 0, 1_600_000_000, "EUR"), 12: ad.Offer("paid", 11, "Two", 250, 500, 50, 1_900_000_000, 1_600_000_000, "EUR"), 21: ad.Offer("free", 4, "Three")}
        self.desk.post, self.desk._lists, self.desk._offers = self.jobs.append, self.lists, lambda appids, *_a: {a: self.shop[a] for a in appids}
        self.desk._owned = lambda: self.mine
        self.mine, self.dlcs = {13}, {10: [11, 12, 13], 20: [21]}
        self.shop[13] = ad.Offer("paid", 4, "Mine", 100, 100)
        self.win.settings.addon_pause, self.win.settings.wishlist_country = 0.5, "DE"
        self.win.live.post = lambda fn: fn()
        self.opened = []
        mock.patch.object(addons_dialog.webbrowser, "open", self.opened.append).start()

    def lists(self, appids, _country):
        if self.code:
            raise ad.ShopError(self.code)
        return {a: self.dlcs[a] for a in appids if a in self.dlcs}

    def run_jobs(self):
        end = time.monotonic() + 20
        while (self.desk._thread is not None or self.jobs) and time.monotonic() < end:
            self.jobs.pop(0)() if self.jobs else time.sleep(0.005)
        self.app.processEvents()

    def dialog(self):
        from steam_idle.qt_ui import addons_dialog
        with mock.patch.object(addons_dialog, "show", lambda _d: None):
            d = addons_dialog.open_addons(self.win)
        self.addCleanup(lambda: d.closed or d.done(0))
        d.show()
        self.run_jobs()
        return d

    def rows(self, d):
        table = d.pages.currentWidget()
        return [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]

    def pick(self, d, key):
        d.shown.setCurrentIndex(remote_addons.SHOWN.index(key))

    def test_the_lists(self):
        d = self.dialog()                   # opening it asks Steam
        self.assertEqual([r[:5] for r in self.rows(d)], [("Two ♫", "Alpha", "2.50 €", "−50 %", "5.00 €"), ("Three", "Beta", "free", "", ""), ("One", "Alpha", "4.00 €", "", "")])
        self.assertIn("3", d.sums.text())
        self.pick(d, "sale")
        self.assertEqual([r[0] for r in self.rows(d)], ["Two ♫"])
        self.pick(d, "games")
        self.assertEqual([r[:6] for r in self.rows(d)], [("Beta", "0 of 1", "0 %", "1", "", ""), ("Alpha", "1 of 3", "33 %", "2", "6.50 €", "9.00 €")])
        self.assertTrue(d.only.isHidden())
        d.open_row(d.current.model.rows()[1])
        self.assertEqual(([r[0] for r in self.rows(d)], d.only.text(), d.only.isHidden()), (["Two ♫", "One"], "Alpha", False))
        d.only.setChecked(False)
        self.assertEqual((len(self.rows(d)), d.only.isHidden()), (3, True))
        d.search.setText("thr")
        self.assertEqual([r[0] for r in self.rows(d)], ["Three"])
        d.open_row(d.current.model.rows()[0])
        self.assertEqual(self.opened, ["https://store.steampowered.com/app/21/"])
        d.search.setText("nothing")
        self.assertEqual(d.status.text(), Translator("en")("trophy_empty"))
        d.search.setText("")
        self.pick(d, "news")
        self.assertEqual(self.rows(d), [])
        self.dlcs[20], self.shop[22] = [21, 22], ad.Offer("paid", 4, "Four", 700, 700)
        d.look()
        self.run_jobs()
        self.assertEqual([r[:3] for r in self.rows(d)], [("Four", "Beta", "7.00 €")])

    def test_nobody_knows_what_is_owned(self):
        self.mine = None
        d = self.dialog()
        self.pick(d, "games")
        self.assertEqual([r[1:3] for r in self.rows(d)], [("? of 1", "?"), ("? of 3", "?")])
        self.assertIn(Translator("en")("addon_unsure"), d.sums.text())

    def test_leaving_something_out(self):
        d = self.dialog()
        menu = d.menu(d.current.model.rows()[0])
        self.assertEqual(len(menu.menuActions()), 3)
        menu.menuActions()[-1].trigger()
        self.assertEqual((self.win.settings.addon_skip, [r[0] for r in self.rows(d)]), ([12], ["Three", "One"]))
        self.pick(d, "games")
        d.menu(d.current.model.rows()[0]).menuActions()[-1].trigger()
        self.assertEqual((self.win.settings.addon_skip, [r[0] for r in self.rows(d)]), ([12, 20], ["Alpha"]))

    def test_the_buttons(self):
        d = self.dialog()
        self.assertTrue(d.stop_btn.isHidden())
        target = self.root / "out.csv"
        with mock.patch("steam_idle.qt_ui.addons_dialog.QFileDialog.getSaveFileName", return_value=(str(target), "")):
            d.export()
        self.assertEqual(self.shown, [target])
        self.assertIn("5.00 €", target.read_text(encoding="utf-8-sig"))
        self.code = ad.LIMIT
        d.look()
        self.run_jobs()
        self.assertIn("15 minutes", d.state.text())
        d.look()
        self.assertEqual(len(self.said), 1)

    def test_the_settings(self):
        from steam_idle.qt_ui.addons_dialog import Addons
        self.win.open_settings("addons")
        self.run_jobs()
        part = self.win.settings_page.findChildren(Addons)[0]
        self.assertEqual(part.state.text(), "Steam has not been asked yet.")
        part.look.click()
        self.assertFalse(part.look.isEnabled())
        self.run_jobs()
        self.assertTrue(part.look.isEnabled())
        self.assertIn("3", part.state.text())


if __name__ == "__main__":
    unittest.main()
