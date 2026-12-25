"""The settings "News to Discord, Telegram and more" in the window, without the internet."""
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

from steam_idle import config as cfg, outlets as out
from test_outlets import BOT, HOOK

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class QtTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.sent: list[tuple[str, dict]] = []

    def answer(self, request, _timeout) -> bytes:
        self.sent.append((request.full_url, json.loads(request.data)))
        return b'{"ok":true,"result":[{"message":{"chat":{"id":4711,"first_name":"Me"}}}]}'

    def test_page_and_engine(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import window
        qapp = QApplication.instance() or QApplication([])
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(window, "save_settings", cfg.save_settings)):
            p.start()
            self.addCleanup(p.stop)
        s = cfg.Settings(language="en", out_telegram_token=BOT)
        win = window.MainWindow(s, Translator(s.language))

        def end_window() -> None:
            win._leaving = True     # no questions
            win.close()
            win.deleteLater()
            qapp.processEvents()
        self.addCleanup(end_window)
        win.show()
        win.switchTo(win.settings_page)
        qapp.processEvents()
        engine = win.live.engine
        engine.outlets.opener = self.answer
        for outlet in engine.outlets.of.values():
            outlet._opener = self.answer
        win.settings_page.open("outlets")
        page = win.settings_page.pages["outlets"]
        parts, rows = page.parts(), page.rows()

        def wait(what) -> None:
            end = time.monotonic() + 5
            while not what() and time.monotonic() < end:
                time.sleep(0.01)
                qapp.processEvents()
            self.assertTrue(what())

        # Telegram: the bot finds the chat, then the test goes out
        telegram = parts["out_telegram"]
        self.assertFalse(telegram.test_button.isEnabled())
        telegram.find_button.click()

        def found() -> bool:
            telegram.tick()
            return bool(s.out_telegram_chat)
        wait(found)
        self.assertEqual(s.out_telegram_chat, "4711")
        self.assertIn("Me", telegram.state.text())
        self.assertTrue(telegram.test_button.isEnabled())
        telegram.test_button.click()
        while not engine.events.empty():     # its own thread does not run here
            engine.events.get()()
        wait(lambda: len(self.sent) == 2 and engine.outlets.of["telegram"].state()["last"])
        self.assertEqual(self.sent[1][1]["chat_id"], 4711)
        telegram.tick()
        self.assertIn("Last sent", telegram.state.text())
        self.assertFalse(parts["out_discord"].test_button.isEnabled())
        self.assertTrue(parts["out_discord"].find_button.isHidden())
        self.assertFalse(s.out_telegram_on)         # a test does not switch anything on

        # news of the other parts reach Discord even though the phone is off
        win.set_option("out_discord_url", HOOK)
        win.set_option("out_discord_on", True)
        page.sync()
        self.assertTrue(rows["out_discord_on"].control.isChecked())
        self.assertFalse(s.push_enabled or s.remote_enabled)
        engine.steam_events.out("Sale", "It begins")
        wait(lambda: len(self.sent) == 3)
        self.assertEqual((self.sent[2][0], "It begins" in json.dumps(self.sent[2][1])), (HOOK, True))

    def test_every_setting_is_on_the_page(self):
        from steam_idle.qt_ui import settings_fields as sf
        group = next(g for g in sf.GROUPS if g.key == "outlets")
        keys = {item.key for section in group.sections for item in section.items if isinstance(item, sf.Field)}
        self.assertEqual(set(out.options_from({})) - keys, set())


if __name__ == "__main__":
    unittest.main()
