"""The setup assistant (v2.9.1) on top of a real main window, and what it leaves for afterwards."""
import importlib.util
import os
import sys
import time
import unittest
from unittest import mock

from steam_idle import account_switch, plans, setup_guide as sg
from steam_idle.config import Settings
from steam_idle.i18n import TEXTS, Translator

HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
ACCOUNTS = [account_switch.Account("76561198000000001", login="secret_login", persona="Gordon"),
            account_switch.Account("76561198000000002", persona="Alyx")]


@unittest.skipUnless(HAVE_QT, "needs PySide6 and PySide6-Fluent-Widgets")
class GuideTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        from steam_idle.qt_ui import guide_dialog as gd, window as qw
        self.gd, self.accounts = gd, list(ACCOUNTS)
        for p in (mock.patch.object(qw.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(qw, "save_settings", lambda _s: None),
                  mock.patch.object(gd.account_switch, "read_accounts", lambda _steam: self.accounts),
                  mock.patch.dict(os.environ)):
            p.start()
            self.addCleanup(p.stop)
        os.environ.pop(sg.OFF_SWITCH, None)
        self.s = Settings(language="en", risk_seen=sg.RISK_EDITION)
        self.win = qw.MainWindow(self.s, Translator("en"))
        self.win.resize(1100, 760)
        self.win.show()
        self.pump()

    def tearDown(self):
        guide = getattr(self.win, "guide", None)
        if guide is not None:
            guide.done(0)
            self.pump(0.3)
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.pump(0.05)

    def pump(self, seconds=0.0, until=None):
        end = time.monotonic() + seconds
        while True:
            self.app.processEvents()
            if time.monotonic() >= end or (until and until()):
                return
            time.sleep(0.005)

    def values(self):
        return {k: v for k, v in vars(self.s).items() if k not in ("steam_id", "setup_seen")}

    def test_the_hours_go_into_the_plan(self):
        """v3.1.7: the hours belong to the first block of the plan, and they count at once."""
        plans.adopt(self.s)
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index("goal"))
        self.pump()
        plan = self.s.plan_active
        row = next(r for r in guide.pages["goal"].findChildren(self.gd.Row) if r.field.key.endswith(".hours"))
        row.control.setValue(42)
        self.assertEqual((self.s.plan_active, self.s.plans[0]["blocks"][0]["hours"]), (plan, 42.0))
        guide.done(0)

    def test_only_next_changes_nothing(self):
        before, guide = dict(self.values()), self.gd.open_guide(self.win)
        self.assertIs(self.gd.open_guide(self.win), guide, "never two of them")
        for i, name in enumerate(self.gd.STEPS):
            self.assertEqual(guide.name, name)
            self.assertIn(str(i + 1), guide.count.text())
            self.assertTrue(guide.title.text())
            self.assertEqual(guide.back.isHidden(), i == 0)
            self.assertEqual(guide.cancelButton.isHidden(), name == "end")
            guide.yesButton.click()
            self.pump()
        self.pump(2, lambda: self.win.guide is None)
        self.assertIsNone(self.win.guide)
        self.assertEqual(self.values(), before)
        self.assertEqual((self.s.steam_id, self.s.setup_seen), (ACCOUNTS[0].steam_id, sg.EDITION))

    def test_skipping_keeps_what_was_chosen_and_says_where_to_find_it(self):
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index(sg.PROGRAM))
        guide.answer(sg.PROGRAM, "tray")
        with mock.patch.object(self.gd, "tell") as tell:
            guide.cancelButton.click()
            self.pump(2, lambda: self.win.guide is None)
        self.assertEqual((self.s.close_action, self.s.setup_seen, self.s.steam_id), ("tray", sg.EDITION, ""))
        self.assertIn("General", tell.call_args.args[1])

    def test_account_and_key_are_checked(self):
        self.accounts.clear()
        guide = self.gd.open_guide(self.win)
        guide.go(1)
        for steam_id, key, good in (("123", "", False), ("", "abc", False), (ACCOUNTS[1].steam_id, "K" * 32, True)):
            guide.id_edit.setText(steam_id)
            guide.key_edit.setText(key)
            guide.yesButton.click()
            self.assertEqual(guide.step, 2 if good else 1)
            self.assertEqual(self.s.steam_id, steam_id if good else "")
        self.assertEqual(self.s.api_key, "K" * 32)

    def test_the_login_name_stays_private(self):
        guide = self.gd.open_guide(self.win)
        guide.go(1)
        self.assertEqual([b.text() for b in guide.account_group.buttons()], ["Gordon", "Alyx"])

    def test_another_language_at_once_and_a_restart_at_the_end(self):
        guide = self.gd.open_guide(self.win)
        guide.change("language", "ar")
        self.pump()
        self.assertEqual(guide.yesButton.text(), TEXTS["ar"]["sg_next"])
        self.assertTrue(guide.isRightToLeft())
        guide.change("language", "de")
        self.pump()
        self.assertFalse(guide.isRightToLeft())
        with mock.patch.object(self.win.updates, "restart") as restart:
            guide.done(1)
            self.pump(2, lambda: self.win.guide is None)
        restart.assert_called_once()
        self.assertIn("--after-update", restart.call_args.args[0])

    def test_the_way_back_to_the_old_language_needs_no_restart(self):
        guide = self.gd.open_guide(self.win)
        for lang in ("de", "en"):
            guide.change("language", lang)
            self.pump()
        with mock.patch.object(self.win.updates, "restart") as restart:
            guide.done(1)
            self.pump(2, lambda: self.win.guide is None)
        restart.assert_not_called()

    def test_the_ai_may_only_control_after_the_usual_question(self):
        from steam_idle.qt_ui import settings_page
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index(sg.AI))
        for yes, now in ((False, "read"), (True, "control")):
            with mock.patch.object(settings_page, "ask", lambda *_a, _y=yes: _y):
                guide.answer(sg.AI, "control")
            self.assertEqual(sg.read(self.s)[sg.AI], now)

    def test_a_refused_autostart_is_not_claimed(self):
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index(sg.PROGRAM))
        with mock.patch.object(self.gd.autostart, "set_enabled", side_effect=OSError("no")), mock.patch.object(self.gd, "tell"):
            guide.answer(sg.PROGRAM, "always")
        self.assertEqual((self.s.autostart, self.s.close_action), (False, "tray"))

    def test_phone_blocks_only_when_it_is_on(self):
        guide = self.gd.open_guide(self.win)
        guide.go(self.gd.STEPS.index("phone"))
        self.assertTrue(guide.relay.isHidden() and guide.pair.isHidden())
        guide.change("remote_enabled", True)
        self.assertFalse(guide.relay.isHidden() or guide.pair.isHidden())
        guide.tick()

    def test_every_language_builds_every_step(self):
        guide = self.gd.open_guide(self.win)
        for lang in TEXTS:
            self.s.language = lang
            guide._speak()
            for i in range(len(self.gd.STEPS)):
                guide.go(i)
                self.assertNotIn("sg_", guide.title.text() + guide.text.text())
                self.assertLessEqual(guide.stack.currentWidget().widget().minimumSizeHint().width(),
                                     guide.stack.currentWidget().viewport().width() + 2, (lang, guide.name))
        self.s.language = "en"
        guide._speak()

    # -- when it opens by itself
    def opened(self, *argv):
        self.gd.begin(self.win, list(argv))
        self.pump(1.2, lambda: self.win.guide is not None)
        return self.win.guide is not None

    def test_it_opens_for_new_users(self):
        self.assertTrue(self.opened())

    def test_never_by_the_autostart_or_after_an_update(self):
        self.assertFalse(self.opened("--autostart"))
        self.assertFalse(self.opened("--after-update", "1"))
        self.s.setup_seen = sg.EDITION
        self.assertFalse(self.opened())

    def test_the_settings_open_it_again(self):
        self.win.open_settings("program")
        self.win.settings_page.group_page("program").parts()["setup_guide"]._open()
        self.assertIsNotNone(self.win.guide)

    # -- v4.1.9: what Steam thinks of the program
    def risk(self, *argv):
        self.gd.begin(self.win, list(argv))
        return self.notice(1.5)

    def notice(self, seconds=0.0):
        from steam_idle.qt_ui.risk_dialog import RiskDialog
        find = lambda: next((d for d in self.win.findChildren(RiskDialog) if d.isVisible()), None)  # noqa: E731
        self.pump(seconds, find)
        return find()

    def test_the_notice_comes_first_and_then_the_assistant(self):
        self.s.risk_seen = 0
        dialog = self.risk()
        self.assertEqual((dialog.title.text(), self.win.guide), (self.win.t("risk_title"), None))
        with mock.patch("webbrowser.open") as browser:
            dialog.cancelButton.click()
        browser.assert_called_once_with(sg.RULES_PAGE)
        self.pump(2)
        self.assertTrue(dialog.isVisible() and self.win.guide is None)      # looking at the rules is not yet an answer
        dialog.yesButton.click()
        self.pump(3, lambda: self.win.guide is not None)
        self.assertEqual(self.s.risk_seen, sg.RISK_EDITION)
        self.assertIsNotNone(self.win.guide)

    def test_esc_is_not_an_answer(self):
        self.s.risk_seen, self.s.setup_seen = 0, sg.EDITION
        dialog = self.risk()
        dialog.reject()
        self.pump(0.5)
        self.assertEqual(self.s.risk_seen, 0)

    def test_people_who_have_the_program_see_it_after_the_update(self):
        self.s.risk_seen, self.s.setup_seen = 0, sg.EDITION
        self.risk("--after-update", "1").yesButton.click()
        self.pump(0.5)
        self.assertEqual((self.s.risk_seen, self.win.guide), (sg.RISK_EDITION, None))
        self.assertIsNone(self.risk())

    def test_next_to_the_clock_it_waits_for_the_window(self):
        self.s.risk_seen = 0
        self.win.hide()
        waiting = self.gd._Waiting(self.win, (self.gd.open_risk,))
        for _ in range(200):
            waiting.look()
        self.assertEqual(len(waiting.steps), 1)
        self.win.show()
        self.pump()
        waiting.look()
        self.assertEqual(waiting.steps, [])
        self.notice().reject()
        self.pump(0.3)

    def test_the_notice_fits_in_every_language(self):
        from steam_idle.qt_ui.risk_dialog import RiskDialog
        self.win.resize(900, 600)
        for lang in TEXTS:
            self.s.language = lang
            dialog = RiskDialog(self.win)
            self.assertNotIn("risk_", dialog.title.text() + dialog.text.text() + dialog.mark.text() + dialog.yesButton.text())
            dialog.show()
            self.pump()
            self.assertLessEqual(dialog.widget.height(), self.win.height(), lang)
            self.assertGreaterEqual(dialog.text.height(), dialog.text.heightForWidth(dialog.text.width()), lang)
            for button in (dialog.yesButton, dialog.cancelButton):
                self.assertGreaterEqual(button.width(), button.fontMetrics().horizontalAdvance(button.text()), (lang, button.text()))
            dialog.close()
            dialog.deleteLater()
        self.s.language = "en"

    def test_the_settings_show_notice_and_licences(self):
        from steam_idle.qt_ui import risk_dialog
        self.win.open_settings("program")
        part = self.win.settings_page.group_page("program").parts()["risk"]
        part._open()
        self.notice().reject()
        with mock.patch("webbrowser.open") as browser, mock.patch.object(risk_dialog, "open_path") as folder:
            part._licences()
            browser.assert_called_once_with(risk_dialog.licences.PAGE)
            with mock.patch.object(risk_dialog.licences, "folder", return_value="here"):
                part._licences()
            folder.assert_called_once_with("here")
        self.pump(0.3)

    # -- afterwards
    def test_leftovers_one_after_the_other(self):
        self.s.setup_todo, self.s.setup_folder = list(sg.TODO), "/x"
        rest = self.gd._rest(self.win)
        rest.show()
        self.assertIn("1/2", rest.bar.title)
        from steam_idle.qt_ui import part_folders, part_store_pictures
        with mock.patch.object(part_folders.FoldersPart, "confirm") as move, \
                mock.patch.object(part_store_pictures.StorePicturesPart, "_measure") as measure:
            rest.open(sg.MOVE_CACHE)
            self.assertEqual((self.s.setup_todo, self.s.setup_folder), ([sg.STORE_PICTURES], ""))
            self.pump(3, lambda: move.called and rest.bar is not None)
            move.assert_called_once()
            part = self.win.settings_page.group_page("folders").findChild(part_folders.FoldersPart)
            self.assertIn("/x", part.desk.targets.values())
            self.assertEqual(rest.bar.content, self.win.t("sg_todo_store_pictures"))
            rest.open(sg.STORE_PICTURES)
            self.pump(3, lambda: measure.called)
            measure.assert_called_once()

    def test_closing_the_message_means_no(self):
        self.s.setup_todo, self.s.setup_folder = list(sg.TODO), "/x"
        rest = self.gd._rest(self.win)
        rest.show()
        rest.bar.close()
        self.assertEqual((self.s.setup_todo, self.s.setup_folder), ([], ""))


if __name__ == "__main__":
    unittest.main()
