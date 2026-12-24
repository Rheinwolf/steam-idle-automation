"""What the setup assistant leaves to the main window (v4.7.4), without a real main window."""
import importlib.util
import os
import unittest
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None

from steam_idle import config as cfg, setup_guide as sg  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class SetupRestTest(unittest.TestCase):
    def setUp(self):
        from PySide6.QtWidgets import QApplication, QWidget
        self.app = QApplication.instance() or QApplication(["test"])
        from steam_idle.qt_ui import setup_rest
        self.sr = setup_rest

        class Window(QWidget):
            settings, t = cfg.Settings(), Translator("en")
            opened: list = []
            settings_page = mock.Mock()

            def set_option(self, key, value):
                setattr(self.settings, key, value)

            def open_settings(self, group):
                self.opened.append(group)

        Window.opened, Window.settings = [], cfg.Settings()
        self.win = Window()
        self.win.resize(900, 600)
        self.win.show()
        self.addCleanup(self.win.close)
        self.rest = setup_rest.SetupRest(self.win)

    def test_one_after_the_other(self):
        self.win.settings.setup_todo = ["phone", "ai"]
        self.rest.show()
        self.assertIn("1/2", self.rest.bar.title)
        self.assertEqual(self.rest.bar.content, self.win.t("sg_todo_phone"))
        self.rest.open("phone")
        self.assertEqual((self.win.opened, self.win.settings.setup_todo), (["remote"], ["ai"]))
        self.rest.show()
        self.assertEqual(self.rest.bar.content, self.win.t("sg_todo_ai"))

    def test_closing_it_means_no(self):
        self.win.settings.setup_todo, self.win.settings.setup_folder = ["move_cache", "ai"], "/x"
        self.rest.show()
        self.rest.bar.close()
        self.assertEqual((self.win.settings.setup_todo, self.win.settings.setup_folder), ([], ""))
        self.rest.show()
        self.assertIsNone(self.rest.bar)

    def test_changes_from_the_assistant(self):
        with mock.patch.object(self.sr.autostart, "set_enabled") as start, \
                mock.patch.object(cfg, "check_cache_dir", lambda f: f):
            self.rest.take({"ai_enabled": True, "autostart": True, "cache_dir": "/new", "setup_todo": ["ai"], "api_key": "x"})
        s = self.win.settings
        start.assert_called_once_with(True)
        self.assertEqual((s.ai_enabled, s.autostart, s.api_key), (True, True, ""))
        self.assertEqual((s.cache_dir, s.setup_folder, s.setup_todo), ("", "/new", ["move_cache", "ai"]),
                         "a running program moves its caches, it never just looks elsewhere")

    def test_every_point_has_its_place(self):
        self.assertEqual(set(self.sr.PLACES), set(sg.TODO))
        from steam_idle.qt_ui import settings_fields as sf
        for key in self.sr.PLACES.values():
            self.assertIsNotNone(sf.group(key))


if __name__ == "__main__":
    unittest.main()
