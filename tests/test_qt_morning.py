"""The good-morning report in the new window (v4.3.9). A file of its own, so that the Qt job on GitHub runs it."""
from __future__ import annotations

import os
import unittest
from unittest import mock

from steam_idle.config import Settings
from steam_idle.i18n import Translator
from steam_idle.library import Game
from test_morning_windows import Base

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False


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
