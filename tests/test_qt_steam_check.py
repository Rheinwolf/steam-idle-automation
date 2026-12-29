"""The Steam check in the window: the list, the explanation, the buttons, the settings (v3.3.7)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, config as cfg, steam_check as sc
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, Translator

ME = "76561198000000001"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtCheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import steam_check_dialog, window as qw
        self.mod = steam_check_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None)):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        self.win = qw.MainWindow(Settings(language="en", steam_id=ME, sc_probes=[i for i in sc.IDS if i != "servers"]), Translator("en"))
        self.win.resize(1300, 900)
        self.addCleanup(self.win.deleteLater)
        self.win.live.post = lambda fn: fn()
        self.desk = self.win.live.engine.steam_check
        self.jobs, self.asked = [], []
        self.desk.post = self.jobs.append
        self.found = {"price": sc.Found(sc.OK, 2, 200, "json", 14_000, 320), "page": sc.Found(sc.OK, 1, 200, "page", 90_000, 12_000),
                      "market": sc.Found(sc.CHANGED, 0, 200, "page", 500, 90), "tags": sc.Found(sc.DOWN, 0, 503), "library": sc.Found(sc.NO_KEY)}

        def look(_access, wanted, **_kw):
            self.asked.append(list(wanted))
            return {i: f for i, f in self.found.items() if i in wanted}
        self.desk._look = look

    def work(self):
        while self.desk._thread is not None:
            self.desk._thread.join(5)
            while self.jobs:
                self.jobs.pop(0)()
        self.app.processEvents()

    def dialog(self):
        dialog = self.mod.CheckDialog(self.win)
        self.addCleanup(lambda: dialog.closed or dialog.on_close())
        return dialog

    def cells(self, dialog):
        return {r[0].id: [c.text(r) for c in dialog.table.model.columns] for r in dialog.table.model.rows()}

    def test_before_the_first_look(self):
        d = self.dialog()
        self.assertEqual(d.head.text(), "Not asked yet")
        self.assertEqual(len(self.cells(d)), 31)
        self.assertFalse(d.copy_btn.isEnabled())
        self.assertFalse(d.one_btn.isEnabled())

    def test_a_look(self):
        d = self.dialog()
        d.look_btn.click()
        self.assertFalse(d.look_btn.isEnabled())
        self.assertTrue(d.stop_btn.isEnabled())
        self.work()
        self.assertEqual(len(self.asked[0]), 30)
        self.assertEqual(d.head.text(), "2 of 4 answers are as expected · different: 1 · without a usable answer: 1 · not asked: 27")
        got = self.cells(d)
        self.assertEqual(got["price"][:3], ["Prices in the shop", "As expected", Translator("en")("wish_title") + ", " + Translator("en")("catalog_title") + ", " + Translator("en")("gone_title") + ", " + Translator("en")("addon_title") + ", Price goal"])
        self.assertEqual(got["page"][1], "As expected (slow)")
        self.assertEqual((got["market"][1], got["market"][3]), ("Steam answers differently", ""))
        self.assertEqual(got["servers"][1], "Switched off")
        self.assertIn(time.strftime("%Y-%m-%d"), got["price"][3])
        self.assertTrue(d.look_btn.isEnabled())

    def test_the_marked_line_is_explained_and_asked_again(self):
        d = self.dialog()
        self.desk.start()
        self.work()
        d.table.select(lambda r: r[0].id == "market")
        self.assertIn("Steam has probably rebuilt something", d.why.text())
        self.assertIn("HTTP 200 · page · 500 B · 90 ms", d.why.text())
        self.found["market"] = sc.Found(sc.OK, 1, 200)
        d.one_btn.click()
        self.work()
        self.assertEqual(self.asked[-1], ["market"])
        self.assertEqual(self.cells(d)["market"][1], "As expected")

    def test_the_report_is_copied(self):
        from PySide6.QtWidgets import QApplication
        d = self.dialog()
        self.desk.start()
        self.work()
        d.copy_btn.click()
        text = QApplication.clipboard().text()
        self.assertIn("✗ Prices on the market [market]: Steam answers differently (HTTP 200", text)
        self.assertNotIn(ME, text)

    def test_the_lines_in_the_settings(self):
        self.win.open_settings("steam_check")
        self.app.processEvents()
        parts = self.win.findChildren(self.mod.SteamCheck)
        self.assertEqual(len(parts), 1)
        parts[0].look.click()
        self.work()
        self.assertIn("2 of 4 answers are as expected", parts[0].state.text())

    def test_the_menu_opens_it(self):
        from steam_idle.qt_ui.free_page import FreePage
        with mock.patch.object(self.mod, "show") as shown:
            self.addCleanup(lambda: shown.call_args[0][0].on_close())
            menu = FreePage(self.win)._more_menu()
            action = next(a for a in menu.actions() if a.text() == "Steam check …")
            action.trigger()
        shown.assert_called_once()

    def test_every_language_opens(self):
        for lang in LANGUAGE_NAMES:
            self.win.t = Translator(lang)
            d = self.mod.CheckDialog(self.win)
            d.refresh()
            d.on_close()


if __name__ == "__main__":
    unittest.main()
