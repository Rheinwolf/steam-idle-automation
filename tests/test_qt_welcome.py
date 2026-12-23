"""Welcome screen (v4.4.4) as a real Qt window: choices, account, introduction, handover, drawing."""
import importlib.util
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None

from steam_idle import config as cfg, safe_store, welcome  # noqa: E402
from steam_idle.account_switch import Account  # noqa: E402

ONE, TWO = "76561197960265729", "76561197960265730"


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class WelcomeWindowTest(unittest.TestCase):
    def setUp(self):
        from PySide6.QtWidgets import QApplication
        self.app = QApplication.instance() or QApplication(["test"])
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "config.json"
        from steam_idle.qt_ui import welcome_window
        self.ww = welcome_window
        self.accounts = [mock.Mock(spec=Account, steam_id=ONE), mock.Mock(spec=Account, steam_id=TWO)]
        for acc, name in zip(self.accounts, ("First & Co", "Second")):
            acc.name = name
        for patch in (mock.patch.object(cfg, "CONFIG_FILE", self.file),
                      mock.patch.object(welcome_window, "find_steam_folder", lambda _p: None),
                      mock.patch.object(welcome_window.account_switch, "read_accounts", lambda _s: self.accounts),
                      mock.patch.object(welcome_window.QApplication, "quit", lambda *_a: None),
                      mock.patch.object(welcome, "system_wants_calm", lambda: False),
                      mock.patch.object(cfg, "save_settings", self.saved)):
            patch.start()
            self.addCleanup(patch.stop)

    saved = mock.Mock()

    def window(self, replaying=False, **options):
        self.saved.reset_mock()
        s = cfg.Settings(language="en")
        for key, value in options.items():
            setattr(s, key, value)
        win = self.ww.WelcomeWindow(s, replaying)
        self.addCleanup(win.deleteLater)
        self.addCleanup(win.stage.stop)
        self.said = []
        win.answered.connect(self.said.append)
        win.show()
        win.stage.skip()
        self.until(lambda: win.stage.over)
        return win

    def until(self, ready, seconds=10):
        end = time.monotonic() + seconds
        while not ready() and time.monotonic() < end:
            self.app.processEvents()
            time.sleep(.005)
        self.assertTrue(ready())

    def test_all_the_way_through(self):
        win = self.window()
        win.choose_language("de")
        self.assertEqual(win.panel.title.text(), "Willkommen")
        win.choose_design("ember")
        self.assertEqual((win.settings.qt_design, win.design.key), ("ember", "ember"))
        win.choose_window("classic")
        self.assertFalse(win.panel.design_box.isVisibleTo(win), "the classic window has no designs")
        win.forward()
        win.panel.account_buttons[1].click()
        for page in range(2, 6):
            win.forward()
            self.assertEqual((win.page, win.stage.page), (page, page - 2))
        self.assertEqual(self.said, [])
        win.forward()
        self.assertEqual(self.said, [welcome.GO])
        s = self.saved.call_args.args[0]
        self.assertEqual((s.language, s.ui_window, s.qt_design, s.steam_id, s.welcome_seen),
                         ("de", "classic", "ember", TWO, welcome.EDITION))
        win.forward()
        self.assertEqual(self.said, [welcome.GO], "a second click changes nothing")
        self.assertTrue(win.isVisible(), "it stays until the main window is there")

    def test_an_account_nobody_saw_is_not_taken_over(self):
        win = self.window()
        win.other_way()
        self.assertEqual(self.said, [welcome.GO])
        self.assertEqual(self.saved.call_args.args[0].steam_id, "")

    def test_known_account_and_key_stay(self):
        win = self.window(steam_id=TWO, api_key="A" * 32)
        win.forward()
        self.assertEqual([b.property("steam_id") for b in win.panel.account_buttons], [TWO])
        win.other_way()
        s = self.saved.call_args.args[0]
        self.assertEqual((s.steam_id, s.api_key), (TWO, "A" * 32))

    def test_wrong_entries_are_explained(self):
        self.accounts = []
        win = self.window()
        win.forward()
        win.panel.by_hand.setText("123")
        win.forward()
        self.assertEqual(win.page, 1)
        self.assertEqual(win.panel.problem.text(), win.t("wel_id_bad"))
        win.panel.by_hand.setText(ONE)
        win.panel.key.setText("short")
        win.other_way()
        self.assertEqual((win.panel.problem.text(), self.said), (win.t("wel_key_bad"), []))
        win.panel.key.setText("")
        win.forward()
        self.assertEqual(win.page, 2)

    def test_closing_means_no_program(self):
        win = self.window()
        win.close()
        self.assertEqual(self.said, [welcome.STOP])
        self.saved.assert_not_called()

    def test_later_one_click_is_enough_and_it_can_go_by_itself(self):
        win = self.window(welcome_seen=1, welcome_auto_seconds=2)
        self.assertTrue(win._countdown.isActive())
        win._count()
        self.assertIn("(1)", win.panel.main.text())
        win._count()
        self.assertEqual(self.said, [welcome.GO])
        win = self.window(welcome_seen=1, welcome_auto_seconds=2)
        win.other_way()
        self.assertFalse(win._countdown.isActive(), "whoever looks around is not thrown out")
        self.assertEqual(win.page, 2)

    def test_watching_it_again_changes_nothing(self):
        win = self.window(replaying=True, welcome_tour=False)
        self.assertEqual(win.page, 2)
        for _ in range(4):
            win.forward()
        self.saved.assert_not_called()
        self.assertEqual(self.said, [])

    def test_every_page_is_drawn_in_every_way(self):
        for options in ({}, {"language": "ar", "qt_design": "sand"}, {"welcome_animation": False},
                        {"welcome_pictures": 0, "welcome_cat": "none", "welcome_time": "clock"},
                        {"ui_window": "classic", "welcome_camera": False, "welcome_cat": "black"}):
            win = self.window(**options)
            win.load_pictures()
            for page in range(6):
                win.go_to(page)
                self.assertFalse(win.grab().isNull())
            win.close()

    def test_nothing_is_cut_off_in_any_language(self):
        from PySide6.QtWidgets import QWidget
        from steam_idle.i18n_welcome import TEXTS
        win = self.window()
        for lang in TEXTS:
            win.choose_language(lang)
            for page in range(6):
                win.go_to(page)
                self.app.processEvents()
                for b in (win.panel.main, win.panel.back, win.panel.other):
                    if b.isVisible():
                        self.assertGreaterEqual(b.width(), b.fontMetrics().horizontalAdvance(b.text()) + 12,
                                                f"{lang}: {b.text()}")
                area = win.panel.stack.currentWidget()
                needs = {f"{type(w).__name__} {w.objectName()}": w.minimumSizeHint().width()
                         for w in area.widget().findChildren(QWidget) if w.isVisible()}
                self.assertLessEqual(area.widget().minimumSizeHint().width(), area.viewport().width(),
                                     (lang, page, needs))
                if win.width() >= self.ww.NARROW:
                    self.assertLessEqual(area.widget().sizeHint().height(), area.viewport().height() + 40, (lang, page))

    def test_the_room_follows_the_choices(self):
        from PySide6.QtCore import QPointF
        win = self.window(qt_design="ice")
        stage = win.stage
        win.choose_window("classic")
        self.assertTrue(stage.look.classic, "the monitor shows the chosen window")
        cat = stage._matrix(stage._camera()).map(QPointF(158, 300))
        self.assertTrue(stage.poke(cat), "the cat wakes up")
        self.assertFalse(stage.poke(QPointF(5, 5)))
        win.go_to(3)
        self.assertNotEqual(stage._goal, stage._came_from)
        self.until(lambda: stage._camera() == stage._goal)
        self.assertEqual(stage._night_goal(), .66)
        stage.opts["welcome_time"] = "day"
        self.assertEqual(stage._night_goal(), 0)

    def test_night_comes_in_the_evening(self):
        from steam_idle.qt_ui.welcome_stage import night_now
        self.assertEqual([night_now(h) for h in (0, 5, 12, 16.9, 23)], [1, 1, 0, 0, 1])
        self.assertTrue(0 < night_now(19) < 1)

    def test_calm_mode_needs_no_timer(self):
        win = self.window(welcome_animation=False)
        self.assertFalse(win.stage._timer.isActive())
        win.go_to(3)
        self.assertFalse(win.stage._timer.isActive())


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class RealProgramTest(unittest.TestCase):
    def test_the_real_screen_says_go_and_leaves_when_the_window_is_there(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(welcome._environment(), QT_QPA_PLATFORM="offscreen", HOME=tmp,
                       APPDATA=tmp, LOCALAPPDATA=tmp, XDG_CONFIG_HOME=tmp)
            with mock.patch.dict(os.environ, env):
                code = ("from steam_idle import config as cfg; "
                        "s = cfg.Settings(); s.welcome_seen = 1; s.welcome_auto_seconds = 1; "
                        "s.welcome_animation = False; cfg.load_settings = lambda *a, **k: s; "
                        "cfg.save_settings = lambda *a, **k: None; "
                        "from steam_idle.qt_ui.welcome_window import main; main([])")
                p = subprocess.Popen([sys.executable, "-c", code], env=env, stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                try:
                    lines = [p.stdout.readline().decode().strip()]
                    while lines[-1] not in (welcome.GO, ""):
                        lines.append(p.stdout.readline().decode().strip())
                    self.assertEqual(lines[-1], welcome.GO)
                    self.assertIsNone(p.poll())
                    p.stdin.close()
                    self.assertEqual(p.wait(30), 0)
                finally:
                    if p.poll() is None:
                        p.kill()
                        p.wait()
                    p.stdout.close()


if __name__ == "__main__":
    unittest.main()
