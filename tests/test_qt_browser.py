"""The browser extension in the settings (v5.1.6). On its own, so that the Qt job on GitHub runs it."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import key_vault
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
KEY = "siab_abcdefghijklmnopqrstuvwx"


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class BrowserSettingsTest(unittest.TestCase):
    def setUp(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.qt_ui import window as qw
        self.app = QApplication.instance() or QApplication([])
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None), mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(key_vault, "key_dir", lambda: self.folder)):
            p.start()
            self.addCleanup(p.stop)

    def window(self, lang="en", **more):
        from steam_idle.qt_ui import window as qw
        win = qw.MainWindow(Settings(language=lang, browser_enabled=True, browser_key=KEY, **more), Translator(lang))
        win.live.engine._browser = SimpleNamespace(running=True, last_client="", last_seen=0.0, stop=lambda: None)
        self.addCleanup(self._close, win)
        return win

    def _close(self, win):
        win.live.engine._browser = None
        win._leaving = True
        win.close()
        win.deleteLater()
        self.app.processEvents()

    def test_block(self):
        from steam_idle.qt_ui.part_browser import Browser
        win = self.window()
        part = Browser(win.settings_page, win)
        part.tick()
        self.assertNotIn(KEY, part.code.text())
        self.assertFalse(part.body.isHidden())
        part._eye()
        self.assertEqual(part.code.text(), f"8767:{KEY}")
        with mock.patch("steam_idle.qt_ui.part_browser.ask", return_value=True):
            part._new_key()
        self.assertNotEqual(win.settings.browser_key, KEY)
        win.live.engine._browser.running = False
        part.tick()
        self.assertTrue(part.body.isHidden())
        part.deleteLater()

    def test_steps_in_every_language(self):
        from steam_idle.qt_ui.part_browser import SetupDialog
        for lang in TEXTS:
            with self.subTest(lang):
                dialog = SetupDialog(self.window(lang))
                self.assertTrue((self.folder / "browser-extension" / "chrome" / "manifest.json").is_file())
                self.assertEqual(dialog.code.text(), f"8767:{KEY}")
                self.assertEqual(dialog.page.text(), "chrome://extensions")
                if lang == "en":
                    dialog.browser.setCurrentIndex(2)
                    self.assertTrue(dialog.page.text().startswith("about:debugging"))
                    self.assertEqual(Path(dialog.path.text()).name, "firefox")
                    dialog.copy("x")
                    dialog.win.live.engine._browser.last_client = "firefox/5.1.6"
                    dialog.win.live.engine._browser.last_seen = 1.0
                    dialog.refresh()
                    self.assertIn("Firefox 5.1.6", dialog.lamp.text())
                dialog.timer.stop()
                dialog.deleteLater()


if __name__ == "__main__":
    unittest.main()
