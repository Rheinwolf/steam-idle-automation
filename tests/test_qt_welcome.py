"""Welcome screen (v4.7.9) as a real Qt window: the questions, introduction, handover, drawing."""
import importlib.util
import json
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
        self.autostart = []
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
                      mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name) / "cache"),
                      mock.patch.object(welcome_window.autostart, "is_enabled", lambda: False),
                      mock.patch.object(welcome_window.autostart, "set_enabled", lambda on: self.autostart.append(on)),
                      mock.patch.object(cfg, "save_settings", self.saved)):
            patch.start()
            self.addCleanup(patch.stop)

    saved = mock.Mock()

    def window(self, replaying=False, again=False, **options):
        self.saved.reset_mock()
        s = cfg.Settings(language="en")
        for key, value in options.items():
            setattr(s, key, value)
        win = self.ww.WelcomeWindow(s, replaying, again)
        self.addCleanup(win.deleteLater)
        self.addCleanup(win._mouse.stop)
        self.addCleanup(win.film.stop)
        self.said = []
        win.answered.connect(self.said.append)
        win.show()
        if not replaying:
            win.film.skip()
            self.until(lambda: win.film.over)
        return win

    def until(self, ready, seconds=10):
        end = time.monotonic() + seconds
        while not ready() and time.monotonic() < end:
            self.app.processEvents()
            time.sleep(.005)
        self.assertTrue(ready())

    def pick(self, win, question, answer):
        next(b for b in win.card.buttons[question] if b.answer == answer).click()

    def settings(self):
        return self.saved.call_args.args[0]

    def test_all_the_way_through(self):
        win = self.window()
        win.choose_language("de")
        self.assertEqual(win.card.title.text(), "Willkommen")
        win.card.account_buttons[1].click()
        win.forward()
        win.choose_design("ember")
        self.assertEqual(win.film.stop_name, "monitor")
        win.forward()
        self.pick(win, "phone", "home")
        win.forward()
        self.pick(win, "ai", "read")
        win.forward()
        self.pick(win, "pictures", "store")
        win.forward()
        self.pick(win, "program", "always")
        win.forward()
        self.assertEqual(win.page, win.last)
        self.assertIn(win.t("sg_todo_store_pictures"), win.card.then.text())
        self.assertIn("Zu Hause im WLAN", win.card.lines["phone"].text())
        self.assertEqual(self.said, [])
        win.forward()
        self.assertEqual(self.said, [welcome.GO])
        s = self.settings()
        self.assertEqual((s.language, s.qt_design, s.steam_id, s.welcome_seen), ("de", "ember", TWO, welcome.EDITION))
        self.assertEqual((s.remote_enabled, s.ai_enabled, s.ai_control, s.autostart), (True, True, False, True))
        self.assertEqual(s.setup_todo, ["store_pictures", "phone", "ai"])
        self.assertEqual(self.autostart, [True])
        win.forward()
        self.assertEqual(self.said, [welcome.GO], "a second click changes nothing")
        self.assertTrue(win.isVisible(), "it stays until the main window is there")

    def test_a_question_put_off_changes_nothing(self):
        win = self.window()
        before = {k: v for k, v in vars(win.settings).items() if k not in ("welcome_seen", "steam_id")}
        win.forward()
        win.forward()
        for question in ("phone", "ai", "pictures", "program"):
            self.pick(win, question, "off" if question == "pictures" else "home" if question == "phone" else
                      "control" if question == "ai" else "always")
            win.other_way()
            self.assertEqual(win.card.answer(question), win.before[question])
        win.forward()
        self.assertEqual({k: v for k, v in vars(self.settings()).items() if k in before}, before)
        self.assertEqual(self.autostart, [])

    def test_autostart_the_system_refuses_is_not_noted(self):
        win = self.window()
        win.go_to(5)
        self.pick(win, "program", "always")
        win.forward()
        with mock.patch.object(self.ww.autostart, "set_enabled", side_effect=OSError("no")):
            win.forward()
        self.assertFalse(self.settings().autostart)
        self.assertEqual(self.said, [welcome.GO])

    def test_the_folder_for_the_pictures(self):
        home = Path(os.path.realpath(self.file.parent))      # Windows may name it "RUNNER~1", the card shows the full name
        win = self.window()
        win.go_to(4)
        good = home / "big drive"
        good.mkdir()
        win.card.choose_folder(str(good))
        self.assertTrue(win.card.pick.isChecked())
        self.assertIn(str(good), win.card.place_text.text().replace("\u200b", ""))
        win.card.choose_folder(str(home / "nowhere"))
        self.assertEqual(win.card.place_problem.text(), win.t("sg_bad"))
        self.assertTrue(win.card.folder.startswith(str(good)), "the good one stays")
        deep = good / ("a_very_long_folder_name_without_a_break" * 3) / "one more"
        deep.mkdir(parents=True)
        win.card.choose_folder(str(deep))
        self.app.processEvents()
        area = win.card.stack.currentWidget()
        self.assertLessEqual(area.widget().minimumSizeHint().width(), area.viewport().width(), "a long path breaks")
        win.card.choose_folder(str(good))
        self.pick(win, "pictures", "off")
        self.assertTrue(win.card.where_box.isHidden())
        self.pick(win, "pictures", "mine")
        win.forward()
        win.forward()
        win.forward()
        s = self.settings()
        self.assertTrue((s.cache_dir or s.setup_folder).startswith(str(good)))

    def test_beside_the_running_program_it_saves_nothing(self):
        win = self.window(again=True, ai_enabled=False)
        self.assertTrue(win.card.account_box.isHidden(), "no secret goes through the pipe")
        self.assertIn(win.t("sg_ai_off"), win.card.now["ai"].text())
        win.card.now["ai"].click()
        self.assertEqual(win.page, 3)
        self.pick(win, "ai", "control")
        for _ in range(4):
            win.forward()
        self.saved.assert_not_called()
        self.assertEqual(self.autostart, [])
        said = json.loads(self.said[0])
        self.assertEqual((said["ai_enabled"], said["ai_control"], said["setup_todo"]), (True, True, ["ai"]))
        self.assertNotIn("api_key", said)

    def test_an_account_nobody_saw_is_not_taken_over(self):
        win = self.window()
        win.other_way()
        self.assertEqual(self.said, [welcome.GO])
        self.assertEqual(self.settings().steam_id, "")

    def test_known_account_and_key_stay(self):
        win = self.window(steam_id=TWO, api_key="A" * 32)
        self.assertEqual([b.property("steam_id") for b in win.card.account_buttons], [TWO])
        win.other_way()
        self.assertEqual((self.settings().steam_id, self.settings().api_key), (TWO, "A" * 32))

    def test_wrong_entries_are_explained(self):
        self.accounts = []
        win = self.window()
        win.card.by_hand.setText("123")
        win.forward()
        self.assertEqual(win.page, 0)
        self.assertEqual(win.card.problem.text(), win.t("wel_id_bad"))
        win.card.by_hand.setText(ONE)
        win.card.key.setText("short")
        win.other_way()
        self.assertEqual((win.card.problem.text(), self.said), (win.t("wel_key_bad"), []))
        win.card.key.setText("")
        win.forward()
        self.assertEqual(win.page, 1)

    def test_closing_means_no_program(self):
        win = self.window()
        win.close()
        self.assertEqual(self.said, [welcome.STOP])
        self.saved.assert_not_called()

    def test_later_one_click_is_enough_and_it_can_go_by_itself(self):
        win = self.window(welcome_seen=1, welcome_auto_seconds=2)
        self.assertTrue(win._countdown.isActive())
        win._count()
        self.assertIn("(1)", win.card.main.text())
        win._count()
        self.assertEqual(self.said, [welcome.GO])
        win = self.window(welcome_seen=1, welcome_auto_seconds=2)
        win.other_way()
        self.assertFalse(win._countdown.isActive(), "whoever looks around is not thrown out")
        self.assertEqual(win.page, 1)

    def test_watching_it_again_changes_nothing(self):
        win = self.window(replaying=True, welcome_tour=False, welcome_speed=300)
        self.until(lambda: win.film.scene == 1, 15)
        self.assertTrue(win.card.isHidden())
        win.film.skip()
        self.until(lambda: win.over)
        self.saved.assert_not_called()
        self.assertEqual(self.said, [])

    def test_every_page_is_drawn_in_every_way(self):
        for options in ({}, {"language": "ar", "qt_design": "sand"}, {"welcome_animation": False},
                        {"welcome_pictures": 0}, {"welcome_camera": False}):
            win = self.window(**options)
            win.load_pictures()
            for page in range(win.last + 1):
                win.go_to(page)
                self.assertFalse(win.grab().isNull())
            win.close()

    def test_without_its_pictures_the_questions_are_still_there(self):
        with mock.patch("steam_idle.qt_ui.welcome_film.find_pack", lambda: None):
            win = self.window()
        self.assertTrue(win.film.calm)
        self.assertFalse(win.grab().isNull())
        win.go_to(4)
        self.assertFalse(win.grab().isNull())

    def test_nothing_is_cut_off_in_any_language(self):
        from PySide6.QtWidgets import QWidget
        from steam_idle.i18n_welcome import TEXTS
        win = self.window()
        from PySide6.QtGui import QFontInfo
        print("screen", win.screen().availableGeometry().getRect(), "scale", win.devicePixelRatioF(), "window", win.size().toTuple(),
              "card", win.card.size().toTuple(), "letters", QFontInfo(win.card.title.font()).family(), file=sys.stderr)
        for lang in TEXTS:
            win.choose_language(lang)
            for page in range(win.last + 1):
                win.go_to(page)
                self.app.processEvents()
                buttons = [win.card.main, win.card.back, win.card.later, win.card.standard, win.card.pick]
                for b in buttons:
                    if b.isVisible():
                        self.assertGreaterEqual(b.width(), b.fontMetrics().horizontalAdvance(b.text()) + 12,
                                                f"{lang} {page}: {b.text()} {win.card.size().toTuple()}")
                area = win.card.stack.currentWidget()
                needs = sorted(((w.minimumSizeHint().width(), type(w).__name__, w.objectName(), w.font().family())
                                for w in area.widget().findChildren(QWidget) if w.isVisible()), reverse=True)[:8]
                self.assertLessEqual(area.widget().minimumSizeHint().width(), area.viewport().width(), (lang, page, needs))
                lay = area.widget().layout()
                wide = area.viewport().width()
                high = lay.totalHeightForWidth(wide) if lay.hasHeightForWidth() else lay.totalSizeHint().height()
                self.assertLessEqual(high, area.viewport().height() + 40, (lang, page, win.size(), win.card.size(), needs))

    def test_wide_letters_on_a_small_screen(self):
        """On Windows the same words were up to 1.8 times as wide as on Linux; the card grows with them."""
        font = self.app.font()
        self.addCleanup(self.app.setFont, type(font)(font))
        font.setStretch(100 if sys.platform == "win32" else 185)          # there the letters are that wide already
        self.app.setFont(font)
        win = self.window()
        for lang in ("en", "nl", "pl", "ru"):
            win.choose_language(lang)
            for page in range(win.last + 1):
                win.go_to(page)
                self.app.processEvents()
                area = win.card.stack.currentWidget()
                self.assertLessEqual(area.widget().minimumSizeHint().width(), area.viewport().width(),
                                     (lang, page, win.size().toTuple(), win.card.size().toTuple()))
                self.assertLessEqual(win.card.geometry().bottom(), win.height())
            if lang == "en":
                self.assertEqual([i for i in range(win.last + 1) if win.card.stack.widget(i).verticalScrollBar().maximum()], [])

    def test_calm_mode_needs_no_timer(self):
        win = self.window(welcome_animation=False)
        self.assertFalse(win.film._timer.isActive() or win._mouse.isActive())
        win.go_to(3)
        self.assertFalse(win.film._timer.isActive())


@unittest.skipUnless(HAVE_QT, "PySide6 is not installed")
class FilmTest(unittest.TestCase):
    """The pictures in ``assets/welcome/room.zip`` and the way between them."""

    def setUp(self):
        from PySide6.QtWidgets import QApplication
        self.app = QApplication.instance() or QApplication(["test"])
        from steam_idle.qt_ui import welcome_film, welcome_window
        self.wf, self.ww = welcome_film, welcome_window
        self.pack = welcome_film.Pack(welcome_film.find_pack())
        self.addCleanup(self.pack.close)

    def test_every_stop_is_there_and_every_picture_can_be_read(self):
        stops = set(self.ww.STOPS.values()) | {s[1] for s in self.wf.SCENES}
        self.assertLessEqual(stops, set(self.pack.looks))
        names = {n for names in (*self.pack.looks.values(), *self.pack.flights.values()) for n in names}
        for name in names:
            self.assertEqual(self.pack.picture(name).size(), self.pack.size, name)
        for name, corners in self.pack.corners.items():
            self.assertIn(name, names)
            self.assertEqual(len(corners), 8)
            self.assertEqual(self.pack.mask(name).size(), self.pack.size, name)

    def test_the_packed_program_is_checked_for_it(self):
        self.assertEqual(self.wf.pack_problem(), "")
        with mock.patch.object(self.wf, "find_pack", lambda: None):
            self.assertEqual(self.wf.pack_problem(), "missing")
        with mock.patch.object(self.wf, "find_pack", lambda: Path(__file__)):
            self.assertIn("broken", self.wf.pack_problem())

    def test_every_stop_can_be_reached_from_every_other(self):
        for a in self.pack.looks:
            for b in self.pack.looks:
                self.assertEqual(bool(self.pack.route(a, b)), a != b, (a, b))
                self.assertEqual(self.pack.route(a, b), self.pack.route(b, a)[::-1], (a, b))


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
