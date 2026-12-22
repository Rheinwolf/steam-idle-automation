"""The "Steam events" settings in both Python windows, without asking Steam."""
from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, event_helper as eh

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_SCREEN = os.name == "nt" or sys.platform == "darwin" or bool(os.environ.get("DISPLAY"))
SAVED = {"checked": 1, "reward": {"id": 11, "start": 0, "end": 4_000_000_000, "total": 3, "names": ["Long Scarf"]},
         "accounts": {"-": {"def": 11, "earned": 1}}}


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        old = cfg.DATA_DIR
        self.addCleanup(cfg.set_data_dir, old)
        cfg.set_data_dir(Path(tmp.name))
        eh.Store(cfg.DATA_DIR / eh.STATE_FILE).change(**SAVED)


@unittest.skipUnless(HAVE_SCREEN, "needs a screen")
class ClassicTest(Base):
    def test_form_and_state(self):
        import tkinter as tk
        from steam_idle.app import App, apply_theme
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here: the library cannot load
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        with mock.patch.object(eh.Helper, "due", return_value=False), mock.patch.object(eh.Helper, "round") as asked:
            app = App(root)
            self.addCleanup(app._finish_destroy)
            root.update()
            self.assertIn("1", app._ev_state.get())
            self.assertIn("Long Scarf", app._ev_state.get())
            self.assertIn("Spring Sale 2027", app._ev_dates.get())
            app.vars["event_mode"].set(app._ev_labels["event_mode"]["auto"])
            app.vars["event_queues_max"].set("99")
            app.vars["event_tell_sale"].set(False)
            app._events_save()
            s = app.settings
            self.assertEqual((s.event_mode, s.event_queues_max, app.vars["event_queues_max"].get()), ("auto", 10, "10"))
            self.assertNotIn("sale", s.event_notify)
            self.assertEqual(cfg.load_settings().event_mode, "auto")
            with mock.patch("steam_idle.events_ui.messagebox") as box:
                app._events_run()       # no login: says so and starts nothing
                box.showinfo.assert_called_once()
            self.assertEqual(app.remote_status()["steam_events"]["items_total"], 3)
            asked.assert_not_called()


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class NewWindowTest(Base):
    def test_part(self):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication, QWidget
        from PySide6.QtCore import QObject, Signal
        from steam_idle.config import Settings
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_events import SteamEvents
        app = QApplication.instance() or QApplication([])

        class Live(QObject):
            events = Signal(object)

        s = Settings(language="de")
        live = Live()
        notes = []
        live.engine = QtEngine(s, lambda kind, data: notes.append((kind, data)))
        live.post = lambda fn: fn()

        class Win(QWidget):
            pass
        win = Win()
        win.settings, win.live, win.t = s, live, Translator("de")
        page = mock.Mock(win=win, t=win.t)
        part = SteamEvents(page)
        part.sync()
        self.assertIn("1 von 3", part.state.text())
        self.assertIn("Spring Sale 2027", part.dates.text())
        with mock.patch("steam_idle.qt_ui.part_events.tell") as told:
            part._run()
            told.assert_called_once()
        s.free_steam_login_secure = "x"
        gate = __import__("threading").Event()

        def fake(*_a, **_kw):
            gate.wait(5)
            return eh.Outcome(eh.Overview(), (eh.Notice("k", eh.SALE, "Sale", 5),), eh.Report(1, 12, 1))
        with mock.patch.object(eh.Helper, "round", side_effect=fake), \
                mock.patch("steam_idle.qt_ui.part_events.ask", return_value=True):
            part._run()
            part.sync()
            self.assertFalse(part.run.isEnabled())
            self.assertTrue(part.halt.isEnabled())
            gate.set()
            end = time.monotonic() + 5
            while live.engine.steam_events.running and time.monotonic() < end:
                while not live.engine.events.empty():
                    live.engine.events.get()()
                time.sleep(0.01)
        self.assertIn("event_note", [k for k, _d in notes])
        self.assertEqual(live.engine.remote_status()["steam_events"]["mode"], "remind")
        app.processEvents()


if __name__ == "__main__":
    unittest.main()
