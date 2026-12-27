"""The messenger in the program (v2.5.8): sealed files, the web server, rights, the mailbox, notifications."""
from __future__ import annotations

import dataclasses
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src")]

from steam_idle import chat_client as cc, chat_desk, chat_options, config as cfg, folder_merge, folder_move, remote_relay as rr  # noqa: E402
from steam_idle.chat_desk import ChatDesk  # noqa: E402
from test_phones import Phone, Program  # noqa: E402

BOMB = "00000000"          # the launch code of the US missiles until 1977, as the story goes


class HttpPost:
    """The way of a phone app to the post office."""

    def __init__(self, phone, ask=None) -> None:
        self.ask = ask or phone.ask
        self.down = False

    def _call(self, method, what, body=None):
        if self.down:
            raise OSError("no line")
        status, got = self.ask(method, "chat/" + what, body)
        if status != 200:
            raise OSError(f"{status} {got}")
        return got

    def hello(self, card):
        return self._call("POST", "hello", {"card": card})

    def people(self):
        return self._call("GET", "people")

    def send(self, to, n, letter, quiet):
        return self._call("POST", "send", {"to": to, "n": n, "l": letter, "quiet": quiet})["refused"]

    def box(self):
        return self._call("GET", "box")["letters"]

    def got(self, numbers):
        self._call("POST", "got", {"q": numbers})


class Base(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.folder, self.key = Path(tmp.name), os.urandom(32)
        self.p = Program(self, **chat_options.options_from({}))
        self.p.s.remote_sync_phones = False                     # what it does on its own is in SyncFromTheStart
        self.notes, self.changes, self.jobs = [], [], []
        self.desk = self.open()
        self.p.bridge.remote_chat, self.p.bridge.remote_chat_on = self.desk.answer, self.desk.on
        self.p.phones.on_out.append(lambda ids: self.desk.signed_out(ids))

    def open(self) -> ChatDesk:
        return ChatDesk(lambda: self.p.s, lambda: lambda key, **kw: f"{key} {kw}" if kw else key, rows=self.p.phones.rows,
                        feed=lambda: self.p.server.feed, folder=lambda: self.folder, post=self.jobs.append, changed=self.changes.append,
                        desktop=lambda *n: self.notes.append(n), key=lambda: self.key, clock=lambda: self.p.now,
                        store=self.store)

    def store(self, **values) -> None:
        for name, value in values.items():
            setattr(self.p.s, name, value)

    def work(self) -> None:
        while self.jobs:
            self.jobs.pop(0)()

    def join(self, name: str, role: str = ""):
        phone = Phone(self.p, name, role)
        phone.post, phone.chat = HttpPost(phone), cc.Client(clock=lambda: self.p.now)
        phone.chat.sync(phone.post)
        self.work()
        return phone


class DeskTest(Base):
    def test_the_same_settings_on_the_pc_and_a_phone(self) -> None:
        phone, other = self.join("Pixel"), self.join("iPhone")

        def round_(times=3):
            for _ in range(times):
                self.p.now += 6
                for p in (phone, other):
                    p.chat.sync(p.post)
                self.desk.wake()
                self.work()
                self.desk.tick()
        round_()
        self.notes.clear()
        phone.chat.circle.own({"receipts": "0", "keep": "30", "note": "off", "shots": "1"}, set(), True)
        phone.chat.circle.start()
        round_()
        self.assertEqual([n for n in self.notes if "sync" in n[1]], [("ch_title", "ch_sync_ask {'name': 'Pixel'}")])
        self.assertTrue(self.p.s.chat_receipts)                             # nothing happens without a yes
        self.assertFalse(self.desk.client.circle.on)
        self.desk.do(lambda c: c.circle.join(phone.id))
        round_()
        self.assertEqual((self.p.s.chat_receipts, self.p.s.chat_keep_days, self.p.s.chat_note), (False, 30, "off"))
        self.p.s.chat_keep_days = 7                                         # changed in the window of the PC
        round_()
        self.assertEqual(phone.chat.circle.s["v"]["keep"], "7")
        self.assertEqual(phone.chat.circle.s["v"]["shots"], "1")            # only phones know that one: untouched
        self.p.s.chat_sync_what = ["keep"]
        phone.chat.circle.own({"receipts": "1", "keep": "90", "note": "off", "shots": "1"}, set(), True)
        round_()
        self.assertEqual((self.p.s.chat_receipts, self.p.s.chat_keep_days), (False, 90))

    def test_the_other_settings_too(self) -> None:
        phone = self.join("Pixel")

        def round_(times=3):
            for _ in range(times):
                self.p.now += 6
                phone.chat.sync(phone.post)
                self.desk.wake()
                self.work()
                self.desk.tick()
        self.desk.do(lambda c: c.circle.start())
        round_()
        phone.chat.circle.own({"news_tests": "0", "net_ask": "1", "log_lines": "500"}, set(), True)
        phone.chat.circle.join("pc")
        round_()
        self.p.s.update_log_tests, self.p.s.net_public_ip = True, True      # changed in the window of the PC
        round_()
        self.assertEqual(phone.chat.circle.s["v"]["news_tests"], "1")
        self.p.s.chat_sync_more = ["news_tests"]
        phone.chat.circle.own({"news_tests": "1", "net_ask": "1", "log_lines": "500"}, set(), True)     # the phone has followed
        self.p.now += 6
        phone.chat.circle.own({"news_tests": "0", "net_ask": "0", "log_lines": "100"}, set(), True)
        round_()
        self.assertEqual((self.p.s.update_log_tests, self.p.s.net_public_ip), (False, True))
        self.assertEqual(self.desk.client.circle.s["v"]["log_lines"], "100")  # only phones know that one: passed on

    def test_a_flood_makes_one_notification_every_few_seconds(self) -> None:
        phone = self.join("Pixel")
        for i in range(20):
            phone.chat.write("pc", str(i))
            phone.chat.sync(phone.post)
            self.work()
        self.desk.tick()
        self.assertEqual(len(self.notes), 1)
        self.p.now += 6
        self.desk.tick()
        self.assertEqual(self.notes[1:], [("ch_title", "ch_note_many {'count': 19}")])

    def test_there_and_back_and_nothing_readable_on_the_disk(self) -> None:
        phone = self.join("Pixel")
        self.assertIn("chat", self.p.ask("", "GET", "ping")[1]["capabilities"])
        self.desk.do(lambda c: c.write(phone.id, BOMB))
        self.work()
        event, = [e for e in self.p.server.feed.since(0, phone.id)["events"] if e["kind"] == "chat"]
        self.assertEqual(set(event), {"seq", "time", "kind"})               # not a word about what or from whom
        self.assertEqual([m["x"] for m in phone.chat.sync(phone.post)], [BOMB])
        self.assertEqual(self.p.server.feed.since(0, "someone-else")["events"], [])
        phone.chat.write("pc", "the red button is a coffee machine")
        phone.chat.sync(phone.post)
        self.assertEqual(self.notes, [])
        self.work()
        self.assertEqual(self.notes, [("ch_title", "ch_note_from {'name': 'Pixel'}")])
        self.assertEqual((self.desk.unread(), self.changes[-1]), (1, 1))
        for file in self.folder.iterdir():
            text = file.read_text(encoding="utf-8")
            for word in (BOMB, "coffee", "Pixel", phone.id):
                self.assertNotIn(word, text, file.name)
        again = self.open()                                                 # after a restart everything is there
        self.assertEqual(again.problem(), "")
        self.assertEqual(again.client.state, self.desk.client.state)
        self.assertEqual(sorted(f.name for f in self.folder.iterdir() if ".lock" not in f.name), [chat_desk.CLIENT_FILE, chat_desk.OFFICE_FILE])

    def test_the_office_keeps_letters_over_a_restart(self) -> None:
        one, two = self.join("One"), self.join("Two")
        one.chat.sync(one.post)
        one.chat.write(two.id, "are you there?")
        one.chat.sync(one.post)
        self.desk = self.open()
        self.p.bridge.remote_chat = self.desk.answer
        self.assertEqual([m["x"] for m in two.chat.sync(two.post)], ["are you there?"])
        self.assertEqual(self.desk.office.waiting(two.id), 0)

    def test_what_the_notification_says(self) -> None:
        phone = self.join("Pixel")

        def say(note, **how):
            self.notes.clear()
            self.p.now += 10
            self.p.s.chat_note = note
            for text in ("psst",) * how.pop("times", 1):
                phone.chat.write("pc", text, **how)
            phone.chat.sync(phone.post)
            self.work()
            return self.notes
        self.assertEqual(say("off"), [])
        self.assertEqual(say("some"), [("ch_title", "ch_note_one")])
        self.assertEqual(say("full"), [("Pixel", "psst")])
        self.assertNotIn("psst", str(say("full", secret=True)))             # covered means covered
        self.assertEqual(say("full", times=3), [("ch_title", "ch_note_many {'count': 3}")])
        self.desk.watched = phone.id                                        # somebody is looking at this chat
        self.assertEqual(say("full"), [])
        phone.chat.sync(phone.post)
        self.assertEqual(phone.chat.chats["pc"]["msgs"][-1]["read"], ["pc"])

    def test_rights(self) -> None:
        look = self.join("Look", "read")
        look.chat.write("pc", "I may only look, and talk")
        look.chat.sync(look.post)
        self.work()
        self.assertEqual(self.desk.unread(), 1)
        self.p.s.chat_read_only = False
        look.chat.write("pc", "and now?")
        look.chat.sync(look.post)
        self.work()
        self.assertEqual((self.desk.unread(), look.chat.chats["pc"]["msgs"][-1]["to"]), (1, []))
        shared = "Bearer " + self.p.s.remote_token                                      # nobody knows who that is
        for method, what in (("GET", "people"), ("GET", "box"), ("POST", "hello"), ("POST", "send"), ("POST", "got")):
            self.assertEqual(self.p.ask(shared, method, "chat/" + what, {})[0], 403, what)
        self.assertEqual(self.p.ask("Bearer WRONG", "GET", "chat/people")[0], 401)
        self.assertEqual(look.ask("POST", "chat/send", {"l": "x" * 20000})[0], 413)
        self.assertEqual(look.ask("GET", "chat/nothing")[0], 404)
        self.assertEqual(look.ask("POST", "chat/hello", {"card": {"s": 1}})[0], 400)
        self.p.s.chat_on = False
        self.assertEqual((look.ask("GET", "chat/people")[0], self.desk.problem()), (403, "off"))
        self.assertNotIn("chat", self.p.ask("", "GET", "ping")[1]["capabilities"])

    def test_a_signed_out_phone_gets_nothing_more(self) -> None:
        phone, other = self.join("Lost"), self.join("Kept")
        self.desk.do(lambda c: c.write(phone.id, "on its way"))
        self.work()
        self.assertEqual(self.desk.office.waiting(phone.id), 1)
        self.p.phones.sign_off([phone.id])
        self.assertEqual(self.desk.office.waiting(phone.id), 0)
        self.assertNotIn(phone.id, self.desk.office.cards)
        self.work()
        self.assertFalse(self.desk.client.can_write(phone.id))
        self.assertTrue(self.desk.client.can_write(other.id))
        self.assertEqual(phone.ask("GET", "chat/box")[0], 401)

    def test_a_burning_message_goes_from_the_disk(self) -> None:
        phone = self.join("Pixel")
        self.desk.do(lambda c: c.write(phone.id, "gone in ten", burn=10))
        self.work()
        self.desk.tick()
        self.work()
        before = (self.folder / chat_desk.CLIENT_FILE).read_text()
        self.p.now += 11
        self.desk.tick()
        self.assertEqual(self.desk.client.chats[phone.id]["msgs"], [])
        self.assertNotEqual((self.folder / chat_desk.CLIENT_FILE).read_text(), before)
        self.assertEqual(self.open()._mine.read()["chats"][phone.id]["msgs"], [])

    def test_without_its_key_nothing_is_overwritten(self) -> None:
        self.join("Pixel")
        self.desk.tick()
        self.work()
        kept, key = (self.folder / chat_desk.CLIENT_FILE).read_bytes(), self.key
        self.key = None                                                     # the vault is locked
        self.assertEqual(self.open().problem(), "key")
        self.assertEqual((self.folder / chat_desk.CLIENT_FILE).read_bytes(), kept)
        self.key = os.urandom(32)                                           # copied to another PC
        self.assertEqual(self.open().problem(), "")
        self.assertEqual((self.folder / (chat_desk.CLIENT_FILE + ".corrupt")).read_bytes(), kept)
        self.key = key

    def test_settings(self) -> None:
        plain = cfg.Settings()
        self.assertEqual(chat_options.options_from(plain), {k: getattr(plain, k) for k in chat_options.options_from({})})
        self.assertEqual({f.name for f in dataclasses.fields(cfg.Settings) if f.name.startswith("chat_")}, set(chat_options.options_from({})))
        o = chat_options.options_from({"chat_on": "no", "chat_burn": True, "chat_days": 3, "chat_note": "x", "chat_keep_days": 30})
        self.assertEqual((o["chat_on"], o["chat_burn"], o["chat_days"], o["chat_note"], o["chat_keep_days"]), (True, 0, 14, "name", 30))
        self.assertEqual(chat_options.CHOICES["chat_burn"][1], cc.BURN)
        self.assertEqual(chat_options.CHOICES["chat_key_days"][1], cc.KEY_DAYS)

    def test_its_files_move_with_the_folder(self) -> None:
        for name in (chat_desk.CLIENT_FILE, chat_desk.OFFICE_FILE, chat_desk.CLIENT_FILE + ".corrupt"):
            self.assertTrue(folder_move._DATA_FILE.fullmatch(name), name)
        a, b = {"v": 1, "sealed": "sia1:a"}, {"v": 1, "sealed": "sia1:b"}
        self.assertEqual([folder_merge.merge_json(chat_desk.CLIENT_FILE, a, b, n) for n in (True, False)], [b, a])


class SyncFromTheStart(Base):
    """v3.1.5: the PC takes its phones into the sync, and a phone agrees by itself, but only to its own PC."""

    def setUp(self) -> None:
        super().setUp()
        self.p.s.remote_sync_phones, self.trusting = True, []

    def join(self, name: str, role: str = "", trusts: bool = True, **own: str):
        phone = super().join(name, role)
        phone.own = {"receipts": "1", "keep": "30", **own}
        if trusts:
            phone.chat.agree = lambda: phone.chat.circle.trust("pc")
        self.trusting.append(phone)
        return phone

    def rounds(self, times: int = 4) -> None:
        for _ in range(times):
            self.p.now += 6
            for p in self.trusting:
                p.chat.circle.own(p.own, set(), True)
                p.chat.sync(p.post)
                for name, text in p.chat.circle.wanted().items():
                    p.own[name] = text
                    p.chat.circle.took(name, text)
            self.desk.wake()
            self.work()
            self.desk.tick()

    def test_everybody_has_the_same_without_a_question(self) -> None:
        self.p.s.chat_keep_days = 7
        phone, other = self.join("Pixel"), self.join("iPhone", keep="90")
        self.rounds()
        self.assertTrue(self.desk.client.circle.on)
        self.assertEqual([p.own["keep"] for p in (phone, other)], ["7", "7"])      # the PC knows what holds
        self.assertEqual(other.chat.circle.s["was"]["keep"], "90")                 # and a tap brings it back
        phone.own["keep"] = "90"
        self.rounds()
        self.assertEqual((self.p.s.chat_keep_days, other.own["keep"]), (90, "90"))
        other.chat.circle.seen()
        self.assertIsNone(other.chat.circle.s["was"])

    def test_a_phone_that_comes_later_is_asked_too(self) -> None:
        self.join("Pixel")
        self.rounds()
        late = self.join("iPhone")
        self.rounds()
        self.assertTrue(late.chat.circle.on)

    def test_an_older_app_is_asked_and_nothing_happens_without_a_yes(self) -> None:
        old = self.join("Pixel", trusts=False)
        self.rounds()
        self.assertEqual((old.chat.circle.on, old.chat.circle.asking()), (False, ["pc"]))

    def test_who_goes_is_not_asked_again(self) -> None:
        phone = self.join("Pixel")
        self.rounds()
        phone.chat.circle.stop()
        self.rounds()
        self.assertFalse(phone.chat.circle.on)
        self.assertEqual(phone.chat.circle.asking(), [])

    def test_the_switch(self) -> None:
        phone = self.join("Pixel")
        self.rounds()
        self.p.s.remote_sync_phones = False
        self.rounds()
        self.assertFalse(self.desk.client.circle.on)
        phone.own["keep"] = "90"
        self.rounds()
        self.assertNotEqual(self.p.s.chat_keep_days, 90)
        self.assertFalse(self.p.s.remote_sync_phones)
        self.desk.do(lambda c: c.circle.start())                                   # switched on in the messenger: the setting says so
        self.rounds()
        self.assertTrue(self.p.s.remote_sync_phones)

    def test_an_earlier_no_on_the_pc_stays(self) -> None:
        self.p.s.remote_sync_phones = False
        self.join("Pixel")
        self.desk.client.circle.stop()
        self.desk.client.circle.s.pop("pc", None)                                  # said before v3.1.5
        self.p.s.remote_sync_phones = True                                         # what a new setting starts with
        self.rounds()
        self.assertEqual((self.desk.client.circle.on, self.p.s.remote_sync_phones), (False, False))

    def test_a_phone_that_may_only_look_is_left_out(self) -> None:
        phone = self.join("Pixel", "read")
        self.rounds()
        self.assertFalse(phone.chat.circle.on)
        self.p.s.remote_control_settings = False
        control = self.join("iPhone", "control")
        self.rounds()
        self.assertFalse(control.chat.circle.on)


class RoadTest(Base):
    """Over the mailbox: the letter lies in a second envelope there."""

    def test_the_switch(self) -> None:
        o = rr.options_from({}) | {"chat_road": True, "remote_relay_actions": False}
        self.assertEqual(rr.refused(o, "POST", "/api/v1/chat/send", {"to": "pc"}), "")      # writing steers nothing
        self.assertEqual(rr.refused(o | {"chat_road": False}, "GET", "/api/v1/chat/box", None), "chat")

    def test_a_long_message_fits_through(self) -> None:
        from fake_relay import FakeRelay
        from test_remote_relay import until
        access = rr.new_key()
        box = FakeRelay(access)
        self.addCleanup(box.stop)
        vars(self.p.s).update(remote_relay=True, remote_relay_url=box.url, remote_relay_access=access, remote_relay_key=rr.new_key())
        relay = rr.Relay(lambda: self.p.s, lambda: lambda key, **_kw: key, lambda: self.p.server, lambda _line: None)
        self.addCleanup(relay.close)
        self.p.bridge.remote_relay, self.p.bridge.remote_road = relay.answer, relay.road
        relay.tick()
        self.assertTrue(until(lambda: relay.state()["state"] == "on"), relay.line())
        relay.tick()
        phone = self.join("Pixel")
        way = phone.ask("GET", "relay")[1]

        def ask(method, path, body=None):
            return rr.call_as_phone(way["url"], way["access"], way["key"], phone.secret, method, "/api/v1/" + path, body)

        def works() -> bool:
            relay.tick()
            try:
                return ask("GET", "chat/people")[0] == 200
            except rr.RelayError:
                return False
        self.assertTrue(until(works))
        road, long = HttpPost(phone, ask), "☢" * (cc.MAX_TEXT // 3)
        phone.chat.write("pc", long)
        phone.chat.sync(road)
        self.work()
        self.assertEqual(self.desk.client.chats[phone.id]["msgs"][-1]["x"], long)
        self.desk.do(lambda c: [c.write(phone.id, long) for _ in range(45)])
        self.work()
        self.assertEqual(len(phone.chat.sync(road)), 45)
        self.p.s.chat_road = False
        relay.tick()
        self.assertEqual(ask("GET", "chat/box")[1]["error"], "rl_held_chat")


if __name__ == "__main__":
    unittest.main()
