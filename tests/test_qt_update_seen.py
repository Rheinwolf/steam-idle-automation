"""v4.7.3: updates in plain sight - boxes in the title bar, notifications, the card while the window is away."""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
from xml.dom import minidom

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from steam_idle import config as cfg, update_tools, updater, win_toast  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.i18n import Translator  # noqa: E402

try:
    import PySide6  # noqa: F401
    import qfluentwidgets  # noqa: F401
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

INFO = updater.ReleaseInfo(version="9.9.9", page_url="https://x", notes="# New", assets={}, digests={})


class ToastTextTest(unittest.TestCase):
    def test_xml_is_sound_whatever_the_text(self):
        doc = minidom.parseString(win_toast.toast_xml("A & <B>", "„x“ > y", (("now", 'Say "now" & go'),), "It's on"))
        self.assertEqual([n.firstChild.data for n in doc.getElementsByTagName("text")], ["A & <B>", "„x“ > y"])
        action, bar = doc.getElementsByTagName("action")[0], doc.getElementsByTagName("progress")[0]
        self.assertEqual((action.getAttribute("arguments"), action.getAttribute("content")), ("now", 'Say "now" & go'))
        self.assertEqual((bar.getAttribute("value"), bar.getAttribute("status")), ("{value}", "It's on"))
        self.assertFalse(minidom.parseString(win_toast.toast_xml("a", "b")).getElementsByTagName("progress"))

    def test_bar_stays_between_empty_and_full(self):
        self.assertEqual([win_toast.bar_values(x, "")["value"] for x in (-1, 0.5, 7)], ["0.000", "0.500", "1.000"])

    @unittest.skipIf(sys.platform == "win32", "Windows has them")
    def test_no_notifications_elsewhere(self):
        toasts = win_toast.Toasts("x", "", mock.Mock())
        self.assertFalse(toasts.heard() or toasts.show("t", "a", "b"))


class FakeToasts:
    """What Windows would show."""
    def __init__(self, heard=True, works=True):
        self.loud, self.works, self.shown, self.values = heard, works, {}, []

    def heard(self): return self.loud
    def update(self, _tag, values): self.values.append(values)
    def hide(self, tag): self.shown.pop(tag, None)

    def show(self, tag, title, text, buttons=(), status=None, values=None):
        if self.works:
            self.shown[tag] = (title, text, [key for key, _label in buttons], status, values)
        return self.works


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class SeenTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import background, updates, window as qw
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for target, name, value in (
                (qw.MainWindow, "_begin", lambda _self: None), (qw, "save_settings", lambda _s: None),
                (cfg, "WINDOW_FILE", self.dir / "window_python.json"), (cfg, "DATA_DIR", self.dir),
                (cfg, "CONFIG_FILE", self.dir / "config.json"),
                (background.Background, "possible", staticmethod(lambda: False)),
                (updates, "tell", lambda *_a, **_k: None), (updater, "fetch_releases", lambda: [])):
            mock.patch.object(target, name, value).start()
        self.addCleanup(mock.patch.stopall)
        self.s = Settings(language="en", tray_hint_shown=True)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.live.post = lambda fn: fn()
        self.win.live.engine.log = lambda *_a: None
        self.win.show()
        self.u, self.b = self.win.updates, self.win.title_buttons
        self.toasts = self.u.notices.toasts = FakeToasts()
        self.spin()

    def tearDown(self):
        self.u.notices.close_all()
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.spin()

    def spin(self, seconds=0.05):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()

    # -- title bar --------------------------------------------------------------------------------
    def shown(self):
        return [self.b.texts[x] for x in (self.b.look, self.b.update, self.b.log) if x.isVisible()]

    def test_box_tells_how_things_stand(self):
        self.assertEqual(self.shown(), ["Check for updates", "Changelog"])
        self.u.checking = True
        self.u.changed.emit()
        self.assertEqual((self.shown()[0], self.b.look.isEnabled()), ("Checking …", False))
        self.u.checking, self.u.found = False, INFO
        self.u.changed.emit()
        self.assertEqual(self.shown(), ["Update to v9.9.9", "Changelog"])
        self.u.busy = True
        self.u.percent = 42
        self.u.changed.emit()
        self.assertEqual((self.shown()[0], self.b.update.isEnabled()), ("Loading v9.9.9: 42 %", False))

    def test_a_click_looks_and_then_updates(self):
        with mock.patch.object(self.u, "check") as check, mock.patch.object(self.u, "show_log") as log:
            self.b.look.click()
            self.b.log.click()
        check.assert_called_once_with(manual=True)
        log.assert_called_once_with()
        self.u.found = INFO
        self.u.changed.emit()
        with mock.patch.object(self.u, "now") as now, mock.patch.object(self.u, "open") as window, \
                mock.patch.object(update_tools, "swap_file", lambda _i: self.file), \
                mock.patch.object(update_tools, "setup_file", lambda _i: None):
            self.file = ("x.zip", "https://x")
            self.b.update.click()
            now.assert_called_once_with(INFO)
            self.file = None                        # this copy cannot change itself: the window has the way
            self.b.update.click()
            window.assert_called_once_with()
            self.file, self.s.qt_title_click = ("x.zip", "https://x"), "window"
            self.b.update.click()
            self.assertEqual((now.call_count, window.call_count), (1, 2))

    def test_boxes_can_be_switched_off(self):
        self.win.set_option("qt_title_log", False)
        self.assertEqual(self.shown(), ["Check for updates"])
        self.win.set_option("qt_title_update", False)
        self.assertEqual(self.shown(), [])

    def test_words_give_way_in_a_narrow_window(self):
        for language in ("en", "fr", "pl", "ru"):
            self.b.t = Translator(language)
            self.b.texts[self.b.log] = self.b.t("tb_log")
            for width in (900, 1500):
                self.win.resize(width, 640)
                self.spin()
                self.b.sync()
                self.spin()
                bar = self.win.titleBar
                self.assertLess(self.b.log.geometry().right(), bar.minBtn.mapTo(bar, bar.minBtn.rect().topLeft()).x())
                self.assertGreater(self.b.look.x(), bar.titleLabel.geometry().right())
                self.assertTrue(self.b.look.toolTip())
        self.assertTrue(self.b.log.text())          # wide again: the words are back

    # -- notices ----------------------------------------------------------------------------------
    def count(self, left):
        self.u.auto = SimpleNamespace(left=left)
        self.u._show_count(INFO)

    def test_countdown_is_a_notification_that_counts(self):
        self.u.found = INFO
        self.count(30)
        title, _text, buttons, status, values = self.toasts.shown["count"]
        self.assertIn("9.9.9", title)
        self.assertEqual((buttons, status, values["value"]), (["now", "later"], "Starts by itself", "0.000"))
        self.assertIsNone(self.u.count_bar)         # not twice
        self.count(15)
        self.assertEqual(self.toasts.values, [{"value": "0.500", "left": "15 s left"}])
        self.assertEqual(self.shown()[0], "Update to v9.9.9 in 15 s")
        self.u._show_count(None)
        self.assertEqual((self.toasts.shown, self.shown()[0]), ({}, "Update to v9.9.9"))

    def test_buttons_of_the_notification(self):
        self.u.found, self.u.ready = INFO, self.dir / "x.zip"
        with mock.patch.object(self.u, "_install_quietly") as install, mock.patch.object(self.u, "later") as later:
            self.count(30)
            self.u.notices.answered.emit("count", "later")
            later.assert_called_once_with()
            self.u._show_count(None)
            self.count(30)
            self.u.notices.answered.emit("count", "now")
            self.u.notices.answered.emit("count", "now")        # a second click on it does nothing
            install.assert_called_once_with()

    def test_window_shows_it_if_windows_stays_silent(self):
        self.u.found = INFO
        for toasts, where in ((FakeToasts(heard=False), "system"), (FakeToasts(works=False), "system"),
                              (FakeToasts(), "window"), (FakeToasts(), "both")):
            self.u.notices.toasts, self.s.qt_update_note = toasts, where
            self.count(20)
            self.assertIn("20 s", self.u.count_bar.contentLabel.text())
            self.assertEqual("count" in toasts.shown, toasts.works and where != "window")
            self.spin(0.3)
            bar = self.u.count_bar
            self.assertLessEqual(bar.y() + bar.height(), self.win.height())       # it was cut off at the bottom
            self.u._show_count(None)
            self.assertIsNone(self.u.count_bar)

    def test_told_afterwards_with_the_way_to_the_changes(self):
        self.u.tell_installed("1.0.0")
        self.assertIn("1.0.0", self.toasts.shown["done"][1])
        with mock.patch.object(self.u, "show_log") as log:
            self.u.notices.answered.emit("done", "log")
        log.assert_called_once_with()

    # -- the card ---------------------------------------------------------------------------------
    def old_card(self, state, version="9.9.9"):
        from steam_idle.qt_ui import update_card
        with mock.patch.object(self.win.background, "state", lambda: state):
            return update_card.OldCard(self.win, version, update_card.UPDATE, True)

    def test_card_only_in_place_of_a_visible_window(self):
        for state, there in (("front", True), ("behind", True), ("tray", False), ("minimized", False)):
            old = self.old_card(state)
            self.assertEqual(old.card is not None, there, state)
            if there:
                self.assertTrue(old.card.isVisible())
                old.card.close()
        self.s.qt_update_card = False
        self.assertIsNone(self.old_card("front").card)

    def test_card_stays_until_the_new_program_has_its_own(self):
        from steam_idle.qt_ui import update_card
        old, seen, made = self.old_card("front"), [], []
        card = old.card

        def start():
            note = update_card.left_behind(dict(os.environ))
            seen.append((note.why, card.isVisible()))
            new = update_card.take_over(note, Translator("de"), True, "#66c0f4")
            seen.append((new.pos() == card.pos(), "Update auf" in new.title))
            update_card.say_up()
            made.append(new)

        old.pass_on(start)
        self.assertEqual(seen, [("update", True), (True, True)])
        self.assertFalse(card.isVisible())
        self.assertNotIn(update_card.MARK, os.environ)
        update_card.put_away(made[0])
        self.assertFalse(update_card.is_up())

    def test_no_waiting_for_a_version_without_a_card(self):
        old, seen = self.old_card("front", "4.7.2"), []
        begin = time.monotonic()
        old.pass_on(lambda: seen.append("SIA_UPDATE_CARD" in os.environ))
        self.assertEqual(seen, [False])
        self.assertLess(time.monotonic() - begin, 5)

    def test_note_survives_nonsense(self):
        from steam_idle.qt_ui import update_card
        note = update_card.Note(-1200, 40, update_card.RESTART, True)
        env = {update_card.MARK: note.pack()}
        self.assertEqual((update_card.left_behind(env), env), (note, {}))
        for bad in (None, "", "1,2", "a,b,update,0", "1,2,3,4,5"):
            self.assertIsNone(update_card.unpack(bad))

    @staticmethod
    def history(app_id):
        from winrt.windows.ui.notifications import ToastNotificationManager
        return list(ToastNotificationManager.history.get_history(app_id))

    @unittest.skipUnless(sys.platform == "win32", "Windows only")
    def test_windows_really_takes_the_notification(self):
        answers = mock.Mock()
        toasts = win_toast.Toasts("Steam Idle Automation (test)", update_tools.icon_file(), answers)
        self.assertTrue(toasts.show("count", "Test", "Text", (("now", "Now"), ("later", "Later")), "Starts",
                                    win_toast.bar_values(0.2, "20 s")))
        self.spin(1)
        toasts.update("count", win_toast.bar_values(0.5, "10 s"))
        state = toasts.state()
        print("notifications of Windows:", *state, "shown:", [t.tag for t in self.history(win_toast.APP_ID)])
        self.assertNotEqual(state[0], "unknown")
        self.assertEqual(toasts.heard(), state[0] == "ENABLED" and state[1] in ("UNRESTRICTED", "unknown"))
        self.spin(1)
        toasts.hide("count")
        self.assertNotIn("count", toasts)


if __name__ == "__main__":
    unittest.main()
