"""The Steam sign-in with the phone in both Python windows, with a made-up Steam."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, phone_login as pl, qr_login as qr

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))
SECURE = "76561198000000001%7C%7Cx"


def steam(_name, *, on_event, **_kw):
    on_event(qr.QrEvent(qr.PHASE_CODE, "https://s.team/q/1/2"))
    return qr.QrLoginResult(ok=True, sessionid="sid", steam_login_secure=SECURE, account_name="Tester")


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))

    def until(self, done, step) -> None:
        end = time.monotonic() + 8
        while not done() and time.monotonic() < end:
            step()
            time.sleep(0.01)
        self.assertTrue(done())


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicTest(Base):
    def test_options_and_sign_in(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        error = mock.patch("tkinter.messagebox.showerror")
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._finish_destroy)
        root.update()
        app.vars["phone_login_minutes"].set("99")
        app.vars["phone_login_name"].set("  My\tPC ")
        app._phone_login_save()
        s = app.settings
        self.assertEqual((s.phone_login_minutes, s.phone_login_name), (30, "My PC"))
        self.assertEqual(cfg.load_settings().phone_login_name, "My PC")
        self.assertEqual(app.remote_status()["free"]["login"], "none")
        app._free_login_wait = True
        self.assertEqual(app.remote_status()["free"]["login"], "needed")
        app.phone_login._login = steam
        self.assertFalse(app.remote_action(pl.START, {})["ok"])
        self.assertTrue(app.remote_action(pl.START, {"encrypted": True})["ok"])
        self.until(lambda: app.remote_steam_login(True)["state"] == "done", root.update)
        self.assertEqual((s.free_sessionid, s.free_steam_login_secure), ("sid", SECURE))
        self.assertEqual(app.vars["free_steam_login_secure"].get(), SECURE)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class QtTest(Base):
    def test_options_and_sign_in(self):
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
        s = cfg.Settings(language="en")
        win = window.MainWindow(s, Translator(s.language))

        def end_window() -> None:
            win._leaving = True
            win.close()
            win.deleteLater()
            qapp.processEvents()
        self.addCleanup(end_window)
        win.show()
        win.switchTo(win.settings_page)
        win.settings_page.open("phone_login")
        qapp.processEvents()
        self.assertTrue(win.settings_page.pages["phone_login"].rows()["phone_login"].control.isChecked())
        engine = win.live.engine
        self.assertEqual(engine.free.remote_status()["running"], False)
        engine.phone_login._login = steam
        told: list = []
        engine.phone_login._tell = lambda *note: told.append(note)
        engine.phone_login._waiting = lambda: True
        self.assertEqual(engine.phone_login.state(), "needed")
        engine.free._login_needed()
        engine.phone_login._waiting = lambda: False

        def step() -> None:
            while not engine.events.empty():        # the engine's own thread does not run in this test
                engine.events.get()()
            qapp.processEvents()
        self.until(lambda: told, step)
        self.assertTrue(engine.remote_action(pl.START, {"encrypted": True})["ok"])
        self.until(lambda: engine.remote_steam_login(True)["state"] == "done" and s.free_sessionid, step)
        self.assertEqual(s.free_steam_login_secure, SECURE)


if __name__ == "__main__":
    unittest.main()
