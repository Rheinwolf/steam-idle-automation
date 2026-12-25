"""Free games at other stores in the window, the settings and the server mode (v5.0.2), without asking a store."""
from __future__ import annotations

import importlib.util
import json
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, giveaways as gw
from steam_idle.headless import Engine, Options

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


def fill(folder: Path, now: float) -> None:
    """A list as the program saves it."""
    day = 86400
    gifts = {"epic": [{"key": "epic:1:a", "name": "Sea of Stars", "start": now - day, "end": now + 3600, "live": True,
                       "url": "https://store.epicgames.com/p/sea-of-stars"},
                      {"key": "epic:2:b", "name": "Mystery Game", "start": now + day, "end": now + 2 * day, "url": gw.EPIC_PAGE}],
             "gog": [], "prime": [{"key": "prime:2026-12:x", "name": "Bloodshed", "start": now - day, "url": gw.PRIME_PAGE, "via": "GOG Code"}]}
    (folder / gw.STATE_FILE).write_text(json.dumps(
        {"stores": {s: {"checked": now, "error": "busy" if s == "gog" else "", "gifts": g} for s, g in gifts.items()}}), encoding="utf-8")


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        blocked = mock.patch.object(gw, "fetch", side_effect=AssertionError("asked a store"))
        blocked.start()
        self.addCleanup(blocked.stop)
        fill(Path(tmp.name), time.time())


class ServerTests(Folder):
    def test_server_mode_tells(self):
        engine = Engine(Options(modes=()), echo=lambda _line: None)
        engine.giveaways._get = mock.Mock(side_effect=AssertionError)
        engine.outlets.send = mock.Mock()
        engine._phone_note = mock.Mock()
        engine.giveaways.phone = engine._phone_note
        engine.giveaways.tick(0.0)
        self.assertEqual(engine.giveaways.view.open, 2)
        engine.giveaways.tick(100.0)
        engine.giveaways.stop(5.0)
        self.assertEqual(engine._phone_note.call_count, 1)
        self.assertEqual(engine.outlets.send.call_args[0][0], "giveaway")


@unittest.skipUnless(HAVE_QT and HAVE_SCREEN, "needs PySide6 and a screen")
class WindowTests(Folder):
    @classmethod
    def setUpClass(cls) -> None:
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        super().setUp()
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window
        quiet = mock.patch.object(window.MainWindow, "_begin", lambda _self: None)
        quiet.start()
        self.addCleanup(quiet.stop)
        self.win = window.MainWindow(cfg.Settings(language="en"), Translator("en"))
        self.addCleanup(self.win.deleteLater)
        self.win.live.post = lambda fn: fn()
        self.desk = self.win.live.engine.giveaways
        self.desk.tick(0.0)
        self.app.processEvents()

    def test_button_and_list(self):
        from steam_idle.qt_ui import giveaways_dialog as gd
        self.assertEqual(self.win.free.stores_btn.text(), "Epic, GOG, Prime (2)")
        dialog = gd.GiveawaysDialog(self.win)
        self.addCleanup(dialog.deleteLater)
        rows = dialog.table.model.rows()
        self.assertEqual([r.gift.name for r in rows], ["Sea of Stars", "Bloodshed", "Mystery Game"])
        self.assertIn("2 free now, 1 announced", dialog.status.text())
        self.assertIn("GOG: gives no answer", dialog.status.text())
        self.assertEqual(dialog._store_text(rows[1]), "Prime · GOG Code")
        self.assertEqual([gd.state_of(r)[0] for r in rows], ["gw_state_ending", "gw_state_now", "gw_state_soon"])
        with mock.patch.object(gd.webbrowser, "open") as opened:
            dialog.visit([rows[0]])
        opened.assert_called_once_with("https://store.epicgames.com/p/sea-of-stars")
        with mock.patch.object(dialog.table, "selected", return_value=[rows[0]]):
            dialog.mark()
            self.assertEqual(self.win.free.stores_btn.text(), "Epic, GOG, Prime (1)")
            self.assertTrue(self.desk.view.rows[0].done)
        with mock.patch.object(gd, "tell") as told:
            dialog.visit()
        told.assert_called_once()
        dialog.done(0)
        self.desk.mark(["epic:1:a"], False)         # a closed page hears nothing any more

    def test_settings(self):
        from steam_idle.qt_ui import settings_fields as sf
        group = next(g for g in sf.GROUPS if g.key == "giveaways")
        shown = {item.key for _section, item in group.items() if isinstance(item, sf.Field)}
        self.assertEqual(shown, set(gw.options_from({})))
        self.win.settings_page.open("giveaways")
        for _ in range(50):
            self.app.processEvents()
            time.sleep(0.01)
        self.win.set_option("gw_upcoming", False)
        self.win.live.engine.options_changed({"gw_upcoming"})
        self.assertEqual(len(self.desk.view.rows), 2)

    def test_stopping(self):
        engine = self.win.live.engine
        self.assertEqual(engine.stop_counts()["events"], 0)
        with mock.patch.object(type(self.desk), "running", True):
            self.assertEqual(engine.stop_counts()["events"], 1)


if __name__ == "__main__":
    unittest.main()
