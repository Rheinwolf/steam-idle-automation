"""The settings "Push to the phone" in both Python windows, without the internet."""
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

from steam_idle import config as cfg, phone_push as pp, safe_store

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.sent: list[dict] = []

    def answer(self, request, _timeout) -> bytes:
        self.sent.append(json.loads(request.data) if request.data else {})
        return b'{"id":"x"}'


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicTest(Base):
    def test_form_test_and_phone(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here: the library cannot load
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._finish_destroy)
        app.phone_push._opener = self.answer
        root.update()
        app.vars["push_offline_minutes"].set("5")
        app.vars["push_server"].set("no server")
        app.vars["push_tell_game"].set(False)
        app._push_test()
        s = app.settings
        self.assertEqual((s.push_offline_minutes, app.vars["push_offline_minutes"].get()), (20, "20"))
        self.assertEqual(s.push_server, pp.DEFAULT_SERVER)
        self.assertNotIn("game", s.push_tell)
        end = time.monotonic() + 5
        while not self.sent and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(self.sent[0]["topic"], s.push_topic)
        self.assertEqual(app.vars["push_topic"].get(), s.push_topic)
        self.assertEqual(cfg.load_settings().push_topic, s.push_topic)
        self.assertNotIn(s.push_topic, Path(safe_store.inside(cfg.DATA_DIR, "config.json")).read_text(encoding="utf-8"))
        self.assertTrue(app.remote_action("push_on", {})["ok"])
        self.assertTrue(app.vars["push_enabled"].get())
        self.assertEqual(app.remote_push(True)["topic"], s.push_topic)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class QtTest(Base):
    def test_block_and_engine(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import part_push, window
        qapp = QApplication.instance() or QApplication([])
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(window, "save_settings", cfg.save_settings)):
            p.start()
            self.addCleanup(p.stop)
        s = cfg.Settings(language="en", push_enabled=True, push_topic="sia-abcd")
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
        engine.phone_push._opener = self.answer
        win.settings_page.open("push")
        page = win.settings_page.pages["push"]
        part = page.parts()["push"]
        self.assertEqual(part.topic.text(), "sia-abcd")
        part.copy_button.click()
        self.assertEqual(QApplication.clipboard().text(), "sia-abcd")
        with mock.patch.object(part_push, "ask", return_value=True):
            part.new_button.click()
        self.assertTrue(pp.valid_topic(s.push_topic) and s.push_topic != "sia-abcd")
        self.assertEqual(part.topic.text(), s.push_topic)
        engine.phone_push.test()
        end = time.monotonic() + 5
        while not engine.phone_push.state()["last"] and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(self.sent[0]["topic"], s.push_topic)
        part.tick()
        self.assertIn("Last sent", part.state.text())
        engine._phone_note("Sale", "It begins")
        while len(self.sent) < 2 and time.monotonic() < end:
            time.sleep(0.01)
        self.assertEqual(self.sent[-1]["message"], "It begins")
        self.assertFalse(engine.remote_action("push_off", {})["ok"] is False)
        self.assertFalse(s.push_enabled)
        part.tick()
        self.assertFalse(page.rows()["push_enabled"].control.isChecked())


if __name__ == "__main__":
    unittest.main()
