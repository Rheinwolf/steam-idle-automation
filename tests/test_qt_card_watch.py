"""The card watch in the window: the switch of the cards window and its block in the settings (v3.3.1)."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import cache_store, card_farming as cf, card_watch as cw, config as cfg
from steam_idle.config import Settings
from steam_idle.i18n import LANGUAGE_NAMES, TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class QtCardWatchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import cards_dialog, window as qw
        self.cd = cards_dialog
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        cfg.set_data_dir(Path(tmp.name))
        self.addCleanup(cfg.set_data_dir, old)
        self.addCleanup(cache_store.close_all)
        for patch in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                      mock.patch.object(qw, "save_settings", lambda _s: None),
                      mock.patch.object(cf, "fetch_card_games", lambda *_a: [cf.CardGame(1, "Alpha", 3, 0.5)])):
            patch.start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", steam_id="76561198000000001", free_sessionid="sid", free_steam_login_secure="76561198000000001%7C%7Cx")
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1300, 900)
        self.engine = self.win.live.engine
        self.win.live.post = lambda fn: fn()
        self.engine.post = lambda fn: self.later.append(fn)
        self.later = []
        self.addCleanup(self.win.deleteLater)
        self.app.processEvents()

    def wait(self, ready):
        end = time.monotonic() + 8
        while time.monotonic() < end and not ready():
            while self.later:
                self.later.pop(0)()
            self.app.processEvents()
            time.sleep(0.01)
        self.assertTrue(ready())

    def test_switch_in_the_cards_window(self):
        dialog = self.cd.CardsDialog(self.win)
        self.addCleanup(dialog.on_close)
        dialog.show()
        self.assertFalse(dialog.boxes["cw_on"].box.isChecked())
        self.assertTrue(dialog.watch_tip.isHidden())
        dialog.boxes["cw_on"].box.click()
        self.assertTrue(self.s.cw_on)
        dialog.show_status(self.engine.card_status())
        self.assertEqual(dialog.watch_tip.text(), TEXTS["en"]["cards_loading"], "the window has just asked for the list")
        self.assertFalse(dialog.watch_tip.isHidden())
        self.wait(lambda: "Last looked" in dialog.watch_tip.text())
        self.assertIn("Next look", dialog.watch_tip.text())
        self.assertEqual(dialog.table.model.rowCount(), 1)

    def test_block_in_the_settings(self):
        from steam_idle.qt_ui import settings_fields as sf, settings_parts
        self.assertIn("card_watch", settings_parts.PARTS)
        group = next(g for g in sf.GROUPS if g.key == "cards")
        fields = {i.key for sec in group.sections for i in sec.items if isinstance(i, sf.Field)}
        self.assertLessEqual({k for k in cw.options_from({})}, fields, "every option can be set")
        self.win.open_settings("cards")
        self.app.processEvents()
        part = next(p for p in self.win.findChildren(settings_parts.PARTS["card_watch"]))
        self.s.cw_on = True
        part.look.click()
        self.wait(lambda: "Last looked" in part.state.text())
        self.assertIn("cards still to come: 3", part.state.text())

    def test_every_language_fits(self):
        for lang in LANGUAGE_NAMES:
            t = Translator(lang)
            for why in cw.WHY:
                self.assertTrue(t("cw_why_" + why, n=5))
            self.assertIn("12:00", t("cw_next", date="12:00"))


if __name__ == "__main__":
    unittest.main()
