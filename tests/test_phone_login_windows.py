"""The Steam sign-in with the phone in both Python windows, with a made-up Steam."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import threading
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

        # v3.7.3: the PC shows the code while the phone waits for the scan
        go = threading.Event()
        self.addCleanup(go.set)

        def slow(name, *, on_event, stop_event, **kw):
            on_event(qr.QrEvent(qr.PHASE_CODE, "https://s.team/q/1/2"))
            self.turn = lambda url: on_event(qr.QrEvent(qr.PHASE_CODE, url))
            self.scan = lambda: on_event(qr.QrEvent(qr.PHASE_SCANNED))
            go.wait(8)
            return qr.QrLoginResult(ok=False, reason="cancelled", cancelled=True)
        engine.phone_login._login = slow
        self.assertTrue(engine.remote_action(pl.START, {"encrypted": True})["ok"])
        self.until(lambda: win.login_code.dialog is not None and not win.login_code.dialog.code.pixmap().isNull(), step)
        dialog = win.login_code.dialog
        self.assertTrue(dialog.isVisible())
        self.assertTrue(dialog.isWindow())
        first = dialog.code.pixmap().toImage()
        if os.environ.get("SIA_SHOT"):
            dialog.grab().save(os.environ["SIA_SHOT"])
        self.turn("https://s.team/q/1/3")
        self.until(lambda: dialog.code.pixmap().toImage() != first, step)
        self.scan()
        self.until(lambda: dialog.code.pixmap().isNull() and bool(dialog.state.text()), step)
        dialog.stop.click()
        self.until(lambda: win.login_code.dialog is None and not engine.phone_login.busy, step)
        go.set()


if __name__ == "__main__":
    unittest.main()
