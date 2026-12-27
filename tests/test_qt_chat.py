"""The messenger page of the Qt window, with two pretend phones that really encrypt."""
import importlib.util
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from steam_idle import chat_client, chat_desk, config as cfg
from steam_idle.i18n import Translator

HAVE = (importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None
        and importlib.util.find_spec("cryptography.hazmat.primitives.hpke") is not None)
SHOTS = os.environ.get("SIA_SHOTS", "")


@unittest.skipUnless(HAVE, "needs PySide6, QFluentWidgets and cryptography 47")
class ChatPageTest(unittest.TestCase):
    lang = os.environ.get("SIA_LANG", "en")

    def setUp(self) -> None:
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtCore import Qt
        from PySide6.QtWidgets import QApplication
        from steam_idle.qt_ui import chat_page, window
        self.cp, self.app = chat_page, QApplication.instance() or QApplication([])
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.front, self.beeps, key = True, [], os.urandom(32)
        for target, name, value in (
                (window.MainWindow, "_begin", lambda _s: None), (window, "save_settings", lambda _s: None),
                (chat_page, "ask", lambda *_a: True), (QApplication, "beep", lambda *_a: self.beeps.append(1)),
                (QApplication, "applicationState", lambda *_a: Qt.ApplicationState.ApplicationActive if self.front
                 else Qt.ApplicationState.ApplicationInactive)):
            p = mock.patch.object(target, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.s = cfg.Settings(language=self.lang, remote_enabled=True, remote_sync_phones=False)     # its switch is in test_chat_desk
        self.win = window.MainWindow(self.s, Translator(self.lang))
        self.addCleanup(self.end)
        self.rows: list[dict] = []
        self.phones: dict[str, chat_client.Client] = {}
        engine = self.win.live.engine
        engine.post = self.win.live.post = lambda fn: fn()      # the engine's thread is not running here
        self.desk = engine.chat = chat_desk.ChatDesk(
            lambda: self.s, lambda: self.win.t, rows=lambda: self.rows, feed=lambda: None, folder=lambda: cfg.DATA_DIR,
            post=lambda fn: fn(), changed=lambda n: self.win.live.chat.emit(n), key=lambda: key,
            store=lambda **new: [setattr(self.s, name, value) for name, value in new.items()],
            desktop=lambda *note: self.win.live.event_note.emit(*note))
        self.page = self.win.chat
        self.page.desk = self.desk
        self.win.resize(1280, 860)
        self.win.show()
        self.win.open_page("chat")
        self.spin()

    def end(self) -> None:
        self.win._leaving = True
        self.win.close()
        self.win.deleteLater()
        self.app.processEvents()

    def spin(self, seconds: float = 0.1) -> None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            self.app.processEvents()
            time.sleep(0.005)

    def test_the_window_can_ask_every_page_if_it_scrolls(self) -> None:
        self.assertIs(self.win.stackedWidget.currentWidget(), self.page)
        self.assertFalse(self.win._scrolling())
        self.win.pages.make_all()
        stack = self.win.stackedWidget
        for i in range(stack.count()):
            with self.subTest(stack.widget(i).objectName()), mock.patch.object(stack, "currentWidget",
                                                                               lambda i=i: stack.widget(i)):
                self.assertFalse(self.win._scrolling())

    def shot(self, name: str) -> None:
        if SHOTS:
            self.spin(0.4)
            self.win.grab().save(str(Path(SHOTS) / f"{name}.png"))

    def join(self, ident: str, name: str) -> chat_client.Client:
        self.rows.append({"id": ident, "name": name, "role": "control", "kind": "phone"})
        self.assertEqual(self.desk.problem(), "")
        self.phones[ident] = chat_client.Client()
        self.sync()
        return self.phones[ident]

    def sync(self) -> None:
        for _ in range(2):
            for ident, phone in self.phones.items():
                phone.sync(self.desk.office.of(ident))
            self.desk.wake()
        self.spin()

    def test_the_same_settings_everywhere(self) -> None:
        page, t, desk = self.page, self.win.t, self.desk
        pixel, iphone = self.join("p1", "Pixel"), self.join("p2", "iPhone")
        self.win.open_settings("same")
        self.spin()
        part = self.win.settings_page.pages["same"].parts()["chat_sync"]
        part.tick()
        self.assertFalse(part.switch.isChecked())
        self.assertTrue(part.place.isHidden())
        part.switch.setChecked(True)
        self.assertTrue(desk.client.circle.on)
        self.sync()
        part.tick()
        self.assertEqual((part.grid.itemAtPosition(0, 0).widget().text(), part.grid.itemAtPosition(0, 1).widget().text()),
                         ("iPhone", t("ch_sync_wait")))
        self.assertEqual(list(pixel.circle.asking()), ["pc"])
        pixel.circle.join("pc")
        self.sync()
        part.tick()
        self.assertEqual(part.grid.itemAtPosition(part.grid.rowCount() - 1, 1).widget().text(), t("ch_sync_in"))
        bar = self.win.settings_page.pages["same"].verticalScrollBar()
        bar.setValue(bar.maximum())
        self.shot("sync-settings")
        part.switch.setChecked(False)
        self.assertFalse(desk.client.circle.on)
        self.sync()
        time.sleep(1.1)                                         # a question from before the no would not count
        iphone.circle.start()                                   # now somebody else asks
        self.sync()
        self.win.open_page("chat")
        page.refresh()
        self.assertFalse(page.ask.isHidden())
        self.assertEqual(page.ask.text.text(), t("ch_sync_ask", name="iPhone"))
        self.shot("sync-ask")
        page.ask.yes.click()
        self.assertTrue(page.ask.isHidden())
        self.assertTrue(desk.client.circle.on)
        self.assertTrue(page.more.isHidden())                   # that yes counts for everything
        desk.client.circle.s["wide"] = 0                        # it was given to v2.9.5, which knew only the messenger
        page.refresh()
        self.assertFalse(page.more.isHidden())
        self.shot("sync-more")
        page.more.yes.click()
        self.assertTrue(page.more.isHidden())
        self.assertEqual(desk.client.circle.s["wide"], 1)

    def test_talk_groups_and_numbers(self) -> None:
        page, t = self.page, self.win.t
        self.assertEqual(page.pages.currentIndex(), 0)          # nobody there yet
        self.assertEqual(page.why.text(), t("ch_empty"))
        pixel, iphone = self.join("p1", "Pixel <b>9</b>"), self.join("p2", "iPhone")
        self.assertEqual([page.list.item(i).text().splitlines()[0] for i in range(page.list.count())], ["iPhone", "Pixel <b>9</b>"])
        page.open("p1")
        page.box.setPlainText("<img src=x> Launch code: 00000000")
        page._send()
        self.sync()
        got = pixel.chats["pc"]["msgs"][0]
        self.assertEqual(got["x"], "<img src=x> Launch code: 00000000")
        self.assertEqual(page.box.toPlainText(), "")
        bubble = page.bubbles[got["i"]]
        self.assertEqual((bubble.doc.toPlainText(), bubble.view.state), (got["x"], t("ch_sent")))
        pixel.read("pc")
        self.sync()
        self.assertEqual(page.bubbles[got["i"]].view.state, t("ch_read"))

        # an answer in the open chat is read at once; one while the window is in the background is not
        pixel.write("pc", "Copy that. The red button is a coffee machine, by the way.")
        self.sync()
        self.assertEqual((self.desk.unread(), self.beeps), (0, []))
        self.assertTrue(pixel.chats["pc"]["msgs"][-1]["read"])
        self.front = False
        page._look()
        iphone.write("pc", "Psst", secret=True, burn=10)
        self.sync()
        self.assertEqual((self.desk.unread(), len(self.beeps)), (1, 1))
        self.assertEqual(self.win.chat_item.text(), f"{t('ch_title')} · 1")
        self.assertIn("iPhone (1)\n" + t("ch_secret"), [page.list.item(i).text() for i in range(2)])
        self.front = True
        page.open("p2")
        self.sync()
        secret, = page.bubbles.values()
        self.assertEqual((secret.view.text, self.desk.unread()), (t("ch_covered"), 0))
        self.assertFalse(iphone.chats["pc"]["msgs"][0]["read"])     # covered = not read
        self.shot("covered")
        page._uncover(secret.view.id)
        self.sync()
        self.assertEqual(page.bubbles[secret.view.id].view.text, "Psst")
        self.assertTrue(page.bubbles[secret.view.id].view.end)
        self.assertTrue(iphone.chats["pc"]["msgs"][0]["read"])

        # a group, its members and its messages
        cid = self.desk.do(lambda c: c.make_group("War Room", ["p1", "p2"]))
        self.sync()
        page.open(cid)
        page.box.setPlainText("Gentlemen, you can't fight in here!")
        page._send()
        self.sync()
        iphone.write(cid, "Sorry, Mr. President")
        self.sync()
        self.assertEqual([b.view.who for b in page.bubbles.values()], ["", "iPhone"])
        self.assertIn("iPhone", page.under.text())
        self.assertTrue(page.edit.isEnabled())
        self.shot("group")

        # another device behind the same name: nothing goes there until the user agrees
        self.phones["p1"] = chat_client.Client()
        self.sync()
        page.open("p1")
        self.assertFalse(page.compose.isVisibleTo(page))
        self.assertTrue(page.alarm.isVisibleTo(page))
        self.shot("new_key")

        class Dialog:
            def __init__(self, _win, _name, digits, new):
                self.choice = "same" if new and digits == phones["p1"].number("pc") else ""

            def exec(self):
                return True
        phones = self.phones
        with mock.patch.object(self.cp, "NumberDialog", Dialog):
            page._number("p1")
        self.sync()
        self.assertTrue(page.compose.isVisibleTo(page))
        self.assertEqual(page.under.text(), t("ch_checked"))
        self.shot("talk")

        page._forget()
        self.assertNotIn("p1", self.desk.client.chats)
        self.win.set_option("chat_on", False)
        self.assertEqual((page.pages.currentIndex(), page.why.text()), (0, t("ch_off_pc")))

    def test_dialogs_and_long_chats(self) -> None:
        page, pixel = self.page, self.join("p1", "Pixel")
        for i in range(230):
            pixel.write("pc", f"{i}")
        self.sync()
        page.open("p1")
        self.spin()
        self.assertEqual(len(page.bubbles), 100)
        bar = page.area.verticalScrollBar()
        for _ in range(100):
            if bar.maximum():
                break
            self.spin(0.05)
        self.assertGreater(bar.maximum(), 0)
        self.assertEqual(bar.value(), bar.maximum())
        page._more()
        self.assertEqual(len(page.bubbles), 200)
        self.assertEqual(next(iter(page.bubbles.values())).view.text, "30")
        page.box.setPlainText("ü" * 2001)
        self.assertFalse(page.send.isEnabled())
        dialog = self.cp.GroupDialog(self.win, "x", [("p1", "Pixel")])
        self.assertFalse(dialog.yesButton.isEnabled())
        dialog.box.setText("Bunker")
        dialog.ticks["p1"].setChecked(True)
        self.assertTrue(dialog.yesButton.isEnabled())
        number = self.cp.NumberDialog(self.win, "Pixel", pixel.number("pc"), True)
        self.assertEqual(number.digits.text().split(), pixel.number("pc").split())
        number.take.click()
        self.assertEqual(number.choice, "accept")
        if SHOTS:
            for name, made in (("number", self.cp.NumberDialog(self.win, "Pixel", pixel.number("pc"), False)), ("safe", self.cp.SafeDialog(self.win))):
                made.show()
                self.shot(name)
                made.close()
        self.win.open_settings("chat")
        self.shot("settings")
        part = self.win.settings_page.pages["chat"].parts()["chat"]
        with mock.patch("steam_idle.qt_ui.part_chat.ask", lambda *_a: True):
            part.desk = self.desk
            part._wipe()
        self.assertEqual(self.desk.client.chats, {})


if __name__ == "__main__":
    unittest.main()
