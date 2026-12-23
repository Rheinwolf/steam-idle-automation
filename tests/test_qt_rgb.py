"""PC lighting in the new window and the way through Windows (v4.5.3). On its own, so that the Qt job on GitHub runs it."""
from __future__ import annotations

import importlib.util
import os
import sys
import unittest
from unittest import mock

from steam_idle.config import Settings
from steam_idle.i18n import Translator
from test_morning_windows import Base
from test_rgb_sync import Box, Server, until

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
HAVE_WINRT = sys.platform == "win32" and importlib.util.find_spec("winrt") is not None


@unittest.skipUnless(HAVE_WINRT, "only on Windows with the winrt packages")
class WindowsLightsTest(unittest.TestCase):
    def test_windows_answers(self):
        """Without any lamps too: the question itself has to work."""
        from steam_idle.rgb_windows import WindowsLights
        lights = WindowsLights()
        for _ in range(2):
            lights.open()
            self.assertEqual(len(lights.usable()), len(lights._lamps))
            lights.close()

    def test_colours_for_windows(self):
        from steam_idle.rgb_windows import lamp_colors
        colors, numbers = lamp_colors(bytes((1, 2, 3, 0, 4, 5, 6, 0)))
        self.assertEqual([(c.a, c.r, c.g, c.b) for c in colors], [(255, 1, 2, 3), (255, 4, 5, 6)])
        self.assertEqual(list(numbers), [0, 1])


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class NewWindowTest(Base):
    def test_part(self):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import QObject, Signal
        from PySide6.QtWidgets import QApplication, QWidget
        from steam_idle.qt_ui.live import QtEngine
        from steam_idle.qt_ui.part_rgb import RgbDevices
        app = QApplication.instance() or QApplication([])
        server = Server(Box("Keyboard & Co", 4), Box("Fan", 3))
        self.addCleanup(server.close)

        class Live(QObject):
            rgb = Signal(object)

        class Win(QWidget):
            pass
        live, win = Live(), Win()
        s = Settings(language="en", rgb_sync=True, rgb_port=server.port, rgb_source="openrgb", rgb_skip=["Unplugged"])
        live.engine = QtEngine(s, lambda kind, data: live.rgb.emit(data) if kind == "rgb" else None)
        live.post = lambda fn: fn()
        win.settings, win.live, win.t = s, live, Translator("en")

        def set_option(key, value):
            setattr(s, key, value)
            live.engine.options_changed({key})
        win.set_option = set_option
        part = RgbDevices(mock.Mock(win=win, t=win.t))
        part.sync()
        live.engine.rgb.options_changed()
        self.assertTrue(until(lambda: (app.processEvents(), len(part.boxes) == 2)[1]))
        self.assertIn("Devices: 2", part.state.text())
        part.boxes["Fan"].click()
        self.assertEqual(s.rgb_skip, ["Fan", "Unplugged"])
        self.assertTrue(until(lambda: server.boxes[1].active == 1))
        live.engine.rgb.close()
        self.assertEqual(server.boxes[0].active, 1)


if __name__ == "__main__":
    unittest.main()
