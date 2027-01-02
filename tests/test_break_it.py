"""What people do to a program to see it break: odd names, an assistant left halfway, a small window."""
import importlib.util
import os
import sys
import time
import unittest
from unittest import mock

from steam_idle import phones
from steam_idle.config import Settings
from steam_idle.i18n import Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
FAMILY = "👨\u200d👩\u200d👧"


class NameTest(unittest.TestCase):
    def test_emojis_stay_whole(self):
        for name in (f"Toasts {FAMILY}", "🏴\u200d☠\ufe0f", "می\u200cخواهم", "👾"):
            self.assertEqual(phones.clean_name(name), name)

    def test_nothing_invisible_is_a_name(self):
        for name in ("\u200d", " \u200c ", "\u202e", "\n\t"):
            self.assertEqual(phones.clean_name(name), "")
        self.assertEqual(phones.clean_name("a" * 39 + "\u200d" * 3 + "b"), "a" * 39)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class WindowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import guide_dialog as gd, window as qw
        self.gd, self.accounts = gd, []
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(gd.account_switch, "read_accounts", lambda _steam: self.accounts)):
            p.start()
            self.addCleanup(p.stop)
        self.s = Settings(language="de")
        self.win = qw.MainWindow(self.s, Translator("de"))
        self.win.show()
        self.pump()

    def tearDown(self):
        if getattr(self.win, "guide", None) is not None:
            self.win.guide.done(0)
            self.pump(0.3)
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.pump(0.05)

    def pump(self, seconds=0.0):
        end = time.monotonic() + seconds
        while True:
            self.app.processEvents()
            if time.monotonic() >= end:
                return
            time.sleep(0.005)

    def account_line(self):
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index("end"))
        self.pump()
        return guide.pages["end"].findChildren(self.gd.HyperlinkButton)[1].text()

    def test_without_an_account_the_last_page_has_no_hole(self):
        self.assertTrue(self.account_line().endswith(": –"))

    def test_a_name_of_emojis_is_a_name(self):
        self.accounts.append(self.gd.account_switch.Account("76561198000000001", persona="👾👾"))
        self.s.steam_id = "76561198000000001"
        self.assertTrue(self.account_line().endswith(": 👾👾"))

    def test_the_settings_fit_into_a_window_with_the_wide_menu(self):
        """1100 pixels, the narrowest window with the names in the menu: 581 of them are left for the options."""
        page = self.win.settings_page
        wide = {}
        for key in page.keys:
            if key != page.LOOK:
                group = page.group_page(key)
                group.finish()
                group.widget().layout().activate()
                if (width := group.widget().minimumSizeHint().width()) > 581:
                    wide[key] = width
        self.assertEqual(wide, {})


if __name__ == "__main__":
    unittest.main()
