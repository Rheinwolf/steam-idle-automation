"""The good-morning report in both Python windows and in the server mode (v4.3.9)."""
from __future__ import annotations

import datetime as dt
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import config as cfg, morning_report as mr, problems
from steam_idle.config import Settings
from steam_idle.headless import Engine, Options
from steam_idle.i18n import Translator
from steam_idle.library import Game

try:
    import tkinter as tk
    from steam_idle.app import App, apply_theme
    _root = tk.Tk()
    _root.destroy()
    HAVE_TK = True
except Exception:  # noqa: BLE001 - no Tk or no screen
    HAVE_TK = False
try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False


class Base(unittest.TestCase):
    def setUp(self):
        problems.take()
        box = tempfile.TemporaryDirectory()
        self.addCleanup(box.cleanup)
        self.box = Path(box.name)
        for key in ("DATA_DIR", "CONFIG_FILE", "DONE_FILE", "ACHIEVEMENTS_DONE_FILE", "CLAIMED_FREE_FILE", "CACHE_DIR",
                    "ETA_STATS_FILE", "LOG_FILE"):
            value = self.box if key == "DATA_DIR" else self.box / Path(getattr(cfg, key)).name
            p = mock.patch.object(cfg, key, value)
            p.start()
            self.addCleanup(p.stop)

    def a_night(self, desk, change) -> None:
        clock = [dt.datetime(2026, 12, 21, 22)]
        desk.diary.clock = lambda: clock[0]
        desk._next = desk._follow_at = 0.0
        desk.tick(1.0)
        change()
        clock[0] = dt.datetime(2026, 12, 22, 8, 1)
        desk.tick(40000.0)


class ServerTest(Base):
    def test_numbers_of_the_engine(self):
        engine = Engine(Options(modes=()), echo=lambda _line: None)
        engine.settings.language, engine.t = "en", Translator("en")
        engine.games = [Game(1, "Portal", 600, achievements_unlocked=3, achievements_total=10), Game(2, "Doom", 60)]
        self.assertIsNone(engine._morning_now().games[2].unlocked)
        engine._remote = mock.Mock()
        engine.settings.push_enabled, engine.settings.push_tell = True, []      # the report has a switch of its own

        def night():
            engine.games = [Game(1, "Portal", 1080, achievements_unlocked=5, achievements_total=10), Game(2, "Doom", 60)]
            engine._load_failed("offline")
        with mock.patch.object(engine.phone_push, "_put") as put:
            self.a_night(engine.morning, night)
        message = put.call_args[0][0]                       # this one passes the ntfy server
        self.assertEqual(message.kind, "morning")
        self.assertIn("+8 h (games: 1)", message.text)
        self.assertNotIn("Portal", message.text)
        kind, note = engine._remote.feed.emit.call_args[0][0], engine._remote.feed.emit.call_args[1]
        self.assertEqual(kind, "notice")
        for part in ("+8 h (games: 1)", "Portal (+8 h)", "New achievements: 2", "could not be loaded: 1×", "Nothing is running"):
            self.assertIn(part, note["text"])


@unittest.skipUnless(HAVE_TK, "no Tk screen")
class ClassicWindowTest(Base):
    def test_group(self):
        cfg.save_settings(Settings(language="de", steam_id="76561190000000001"))
        error = mock.patch("tkinter.messagebox.showerror")      # no Steam here: the library cannot load
        error.start()
        self.addCleanup(error.stop)
        root = tk.Tk()
        apply_theme(root)
        app = App(root)
        self.addCleanup(app._finish_destroy)
        root.update()
        self.assertIn("morning_group", app._settings_groups)
        app.vars["morning_hour"].set("99")
        app.vars["morning_part_joke"].set(False)
        app.vars["morning_day_6"].set(False)
        app._morning_save()
        s = cfg.load_settings()
        self.assertEqual((s.morning_hour, s.morning_days), (23, [0, 1, 2, 3, 4, 5]))
        self.assertNotIn(mr.JOKE, s.morning_parts)
        self.assertEqual(app.vars["morning_hour"].get(), "23")
        self.assertIn("Nächster Bericht", app._mr_state.get())
        app.games = [Game(1, "Portal", 600)]
        app._morning_preview()
        self.assertIn("Spielzeit: +0 h", app._mr_sample.get())


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class NewWindowTest(Base):
    def test_part(self):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QWidget
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_morning import MorningReport
        app = QApplication.instance() or QApplication([])
        notes = []

        class Live(QObject):
            morning = Signal(object)

        class Win(QWidget):
            pass
        live, win, s = Live(), Win(), Settings(language="de", morning_desktop=True)
        live.engine = QtEngine(s, lambda kind, data: (notes.append((kind, data)),
                                                      live.morning.emit(data) if kind == "morning" else None))
        live.post = lambda fn: fn()
        live.engine.games = [Game(1, "Portal", 600)]
        win.settings, win.live, win.t = s, live, Translator("de")
        part = MorningReport(mock.Mock(win=win, t=win.t))
        part.sync()
        self.assertIn("Nächster Bericht", part.state.text())
        part._preview()
        self.assertIn("+0 h", part.sample.text())
        self.a_night(live.engine.morning, lambda: setattr(live.engine, "games", [Game(1, "Portal", 720)]))
        self.assertIn("Letzter Bericht", part.state.text())
        self.assertIn("Portal (+2 h)", dict(notes)["event_note"][1])
        app.processEvents()


if __name__ == "__main__":
    unittest.main()
