"""The phone remote on the road: sealed letters, the line to the box and what the phone may do there.

With ``SIA_RELAY_URL`` and ``SIA_RELAY_ACCESS`` the same tests run against the real ``relay_worker.js``
(``wrangler dev`` with ACCESS_PC and ACCESS set).
"""
from __future__ import annotations

import json
import os
import socket
import sys
import tempfile
import threading
import time
import types
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src")]

from steam_idle import remote_relay as rr, remote_server as rs, remote_tls  # noqa: E402
from steam_idle.log_feed import LogFeed  # noqa: E402
from fake_relay import FakeRelay  # noqa: E402
from test_remote_server import FakeBridge, free_port  # noqa: E402

VECTORS = HERE / "fixtures" / "shared" / "relay_vectors.json"
REAL = os.environ.get("SIA_RELAY_URL", "")
SECRET = "a secret of the pairing"


def tr(key: str, **values) -> str:
    return " ".join([key, *(str(v) for v in values.values() if v != "")])


def until(check, seconds: float = 8.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if check():
            return True
        time.sleep(0.02)
    return bool(check())


class LetterTest(unittest.TestCase):
    def test_shared_vectors(self):
        v = json.loads(VECTORS.read_text(encoding="utf-8"))
        keys = rr.make_keys(v["key"], v["pair_secret"])
        self.assertEqual((keys.up.hex(), keys.down.hex()), (v["up"], v["down"]))
        self.assertEqual(rr.phone_access(v["access_pc"]), v["access"])
        letter = rr.seal(keys.up, v["ask"], rr.ASK, bytes.fromhex(v["ask_nonce"]))
        self.assertEqual(letter.hex(), v["ask_letter"])
        self.assertEqual(rr.unseal(keys.down, bytes.fromhex(v["answer_letter"]), rr._reply_to(letter)), v["answer"])

    def test_wrong_key_changed_letter_and_wrong_answer(self):
        key = rr.new_key()
        keys = rr.make_keys(key, SECRET)
        letter = rr.seal(keys.up, {"m": "GET"}, rr.ASK)
        self.assertEqual(rr.unseal(keys.up, letter, rr.ASK), {"m": "GET"})
        for wrong_key, wrong_letter, bound in (
                (rr.make_keys(key, "a new pairing").up, letter, rr.ASK), (keys.down, letter, rr.ASK),
                (keys.up, letter[:-1] + bytes([letter[-1] ^ 1]), rr.ASK), (keys.up, b"\x02" + letter[1:], rr.ASK),
                (keys.up, letter, rr._reply_to(letter)), (keys.up, b"", rr.ASK)):
            with self.assertRaises(rr.LetterError):
                rr.unseal(wrong_key, wrong_letter, bound)
        with self.assertRaises(rr.LetterError):
            rr.make_keys(key, "")

    def test_options(self):
        o = rr.options_from({"remote_relay": "yes", "remote_relay_url": " Box.Example.workers.dev/ ",
                             "remote_relay_access": "short", "remote_relay_key": rr.new_key(), "remote_relay_log": False})
        self.assertEqual((o["remote_relay"], o["remote_relay_url"], o["remote_relay_access"], o["remote_relay_log"]),
                         (False, "https://box.example.workers.dev", "", False))
        self.assertFalse(rr.is_set_up(o))
        for bad in ("http://box.example", "https://a@b.c", "https://a.b/path", "ftp://a.b", "https://", "https://a.b:x"):
            self.assertEqual(rr.clean_url(bad), "", bad)

    def test_postman(self):
        now = [1_800_000_000.0]
        asked = []
        man = rr.Postman(lambda: tr, clock=lambda: now[0], ask=lambda *a: asked.append(a[1:]) or (200, {"ok": True}))
        o = rr.options_from({"remote_relay_key": rr.new_key(), "remote_relay_actions": False, "remote_relay_login": False,
                             "remote_relay_log": False})
        home = rr.Home(1, SECRET, Path("x"))
        keys = rr.make_keys(o["remote_relay_key"], SECRET)

        def send(method="GET", path="/api/v1/status", body=None, late=0, letter=b""):
            letter = letter or rr.seal(keys.up, {"v": 1, "t": now[0] - late, "m": method, "p": path, "b": body}, rr.ASK)
            got = rr.unseal(keys.down, man.answer(letter, o, home), rr._reply_to(letter))
            return got["s"], got["b"], letter

        status, _body, letter = send()
        self.assertEqual(status, 200)
        self.assertEqual(send(letter=letter)[:2], (409, {"error": "seen"}))
        self.assertEqual(send(late=121)[0], 408)
        self.assertEqual(send(late=-121)[0], 408)
        for path in ("/", "/api/v1/../x", "/api/v1/a b", "http://x/api/v1/", 5):
            self.assertEqual(send(path=path)[0], 400, path)
        self.assertEqual(send("DELETE")[0], 400)
        self.assertEqual(send("POST", "/api/v1/action", {"action": "idle_start"})[1]["error"], "rl_held_actions")
        self.assertEqual(send("POST", "/api/v1/action", {"action": "steam_login_start"})[1]["error"], "rl_held_login")
        self.assertEqual(send(path="/api/v1/steam_login")[1]["error"], "rl_held_login")
        self.assertEqual(send(path="/api/v1/log?n=5")[1]["error"], "rl_held_log")
        self.assertEqual(len(asked), 1)
        self.assertIsNone(man.answer(letter, o, None))
        self.assertIsNone(man.answer(b"rubbish" * 9, o, home))
        now[0] += 1000                      # forgotten, but far too old by now
        self.assertEqual(send(letter=letter)[0], 408)


class Ear(rr.WebSocketLine):
    def __init__(self, url, access):
        way = rr.urlsplit(url)
        super().__init__(way.hostname, way.port or 443, 10.0, path="/phone", tls=way.scheme == "https",
                         headers=f"Authorization: Bearer {access}\r\n")


class LineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.bridge = FakeBridge()
        self.server = rs.RemoteServer(self.bridge, version="2.1.6")
        info = remote_tls.CertStore(Path(tmp.name)).ensure("never", 30, "days", starting=False)
        self.server.start(free_port(), "ABCD2345", host="127.0.0.1", tls=info, pair_secret=SECRET)
        self.addCleanup(self.server.stop)
        access = os.environ.get("SIA_RELAY_ACCESS") or rr.new_key()
        self.box = None if REAL else FakeRelay(access)
        if self.box:
            self.addCleanup(self.box.stop)
        self.s = types.SimpleNamespace(remote_relay=True, remote_relay_url=REAL or self.box.url, remote_relay_access=access,
                                       remote_relay_key=rr.new_key(), remote_relay_actions=True, remote_relay_login=True,
                                       remote_relay_log=True)
        self.bridge.remote_relay = lambda encrypted, phone="": self.relay.answer(encrypted, phone)
        self.lines: list[str] = []
        self.relay = self.new_relay(self.lines)

    def new_relay(self, lines):
        relay = rr.Relay(lambda: self.s, lambda: tr, lambda: self.server, lines.append)
        self.addCleanup(relay.close)
        return relay

    def on(self, relay=None):
        relay = relay or self.relay
        relay.tick()
        self.assertTrue(until(lambda: relay.state()["state"] == "on"), relay.line())

    def call(self, method, path, body=None, **changed):
        way = self.relay.answer(True)
        args = {"access": way["access"], "key": way["key"], "pair_secret": SECRET} | changed
        return rr.call_as_phone(way["url"], args["access"], args["key"], args["pair_secret"], method, path, body)

    def test_there_and_back(self):
        self.on()
        self.assertGreater(self.relay.check(), 0)
        self.assertEqual(self.call("GET", "/api/v1/status")[1]["playtime"]["slots"], 29)
        status, got = self.call("POST", "/api/v1/action", {"action": "idle_start"})
        self.assertEqual((status, got["ok"], self.bridge.actions), (200, True, ["idle_start"]))
        self.assertEqual(self.call("GET", "/api/v1/nothing")[0], 404)
        many = self.call("GET", "/api/v1/log?n=300")       # an answer in the longer frames
        self.assertEqual(len(many[1]["lines"]), 300)
        self.s.remote_relay_actions = False
        self.relay.tick()
        self.assertEqual(self.call("POST", "/api/v1/action", {"action": "idle_stop"})[0], 403)
        self.assertEqual(self.bridge.actions, ["idle_start"])
        self.relay.tick()
        self.assertIn("rl_log_on", self.lines)
        self.assertIn("rl_state_phone", self.relay.line())
        if self.box:
            seen = b"".join(self.box.letters)
            for word in (b"idle_start", b"status", b"action", SECRET.encode()):
                self.assertNotIn(word, seen)

    def test_a_long_note_in_any_letters(self):
        """v3.5.7: 2000 emojis are 8 KB on the road, and were 24 KB for the server behind it."""
        self.on()
        for letter in ("Ж", "🎮"):
            status, got = self.call("POST", "/api/v1/action", {"action": "idle_start", "text": letter * 2000})
            self.assertEqual((status, got.get("ok")), (200, True), got)

    def test_the_log_is_live_on_the_road(self):
        feed = LogFeed()
        self.bridge.remote_log_page = lambda n, after=None, src="": {**feed.page(n, after), "src": "app"}
        self.bridge.remote_log_wait = lambda after, src, seconds, alive: feed.wait(after, seconds, alive)
        feed.append("one")
        self.on()
        threading.Timer(0.5, feed.append, ["two"]).start()
        begin = time.monotonic()
        got = self.call("GET", "/api/v1/log?page=1&n=5&after=1&wait=4&src=file")[1]
        self.assertEqual(got["lines"], ["two"])
        self.assertTrue(0.3 < time.monotonic() - begin < 3)
        # while one phone waits for a line, the box serves the next question
        slow = threading.Thread(target=self.call, args=("GET", "/api/v1/log?page=1&n=5&after=2&wait=3"))
        slow.start()
        begin = time.monotonic()
        self.assertEqual(self.call("GET", "/api/v1/status")[0], 200)
        self.assertLess(time.monotonic() - begin, 2)
        slow.join()

    def listen(self):
        """What a phone hears at the box, from the first word on."""
        way, words = self.relay.answer(True), []
        line = Ear(way["url"], way["access"])
        self.addCleanup(line.close)

        def work():
            try:
                while True:
                    words.append(line._frame(0)[1].decode())
            except Exception:  # noqa: BLE001 - closed
                pass
        threading.Thread(target=work, daemon=True).start()
        return words

    def test_the_bell(self):
        words = self.listen()
        self.assertTrue(until(lambda: words == ["pc:0"]), words)
        self.on()
        self.assertTrue(until(lambda: words == ["pc:0", "pc:1"]), words)
        self.server.feed.emit("notice", title="secret title", text="secret text")
        self.server.feed.emit("notice", title="another", text="one")
        self.relay.tick()
        self.assertTrue(until(lambda: words[2:] == ["ring"]), words)     # one ring, and nothing about the content
        if not REAL:
            self.assertEqual(self.box.rings, ["ring notice"])            # the box knows the kind, for an iPhone
        self.relay.tick()
        self.assertGreater(self.relay.check(), 0)                       # the phone's line is not taken for the PC's
        self.assertEqual(len(self.call("GET", "/api/v1/events?since=0")[1]["events"]), 2)
        self.relay.close()
        self.assertTrue(until(lambda: words[2:] == ["ring", "pc:0"]), words)

    def test_nobody_is_woken_for_what_was_told_already(self):
        """v4.0.2: after a restart the list names the last new version once more, for phones that were asleep."""
        words = self.listen()
        self.on()
        self.assertTrue(until(lambda: words == ["pc:0", "pc:1"]), words)
        self.server.feed.emit("version", count=1, names=["4.0.1"], again=True)
        self.relay.tick()
        self.assertGreater(self.relay.check(), 0)
        self.assertEqual(words, ["pc:0", "pc:1"])
        self.server.feed.emit("version", count=1, names=["4.0.2"])
        self.relay.tick()
        self.assertTrue(until(lambda: words[2:] == ["ring"]), words)

    @unittest.skipIf(REAL, "only with the stand-in")
    def test_an_old_box(self):
        self.box.version = 1
        with mock.patch.object(rr, "OLD_BOX_SECONDS", 0.0):
            self.on()
            self.assertTrue(until(lambda: self.relay.state()["old_box"]))
            self.assertIn("rl_box_old", self.relay.line())
            self.assertTrue(self.relay.needs_setup())
            self.assertEqual(self.relay.keys_to_keep(), (self.s.remote_relay_access, self.s.remote_relay_key))
            self.server.feed.emit("notice", title="", text="x")
            self.relay.tick()                                           # the old box ignores the bell
            self.assertGreater(self.relay.check(), 0)
            self.relay.close()
            self.box.version = rr.RELAY_VERSION
            self.on()
            self.assertTrue(until(lambda: not self.relay.state()["old_box"]))
        self.assertEqual(self.relay.keys_to_keep(), ("", ""))
        self.assertFalse(self.relay.needs_setup())

    def test_wrong_keys(self):
        self.on()
        for changed, code in (({"key": rr.new_key()}, "key"), ({"pair_secret": "an old pairing"}, "key"),
                              ({"access": rr.new_key()}, "gone")):
            with self.assertRaises(rr.RelayError) as caught:
                self.call("GET", "/api/v1/status", **changed)
            self.assertEqual(caught.exception.code, code)
        with self.assertRaises(rr.RelayError) as caught:    # a phone cannot take the PC's place
            rr.RelayLine(self.s.remote_relay_url, rr.phone_access(self.s.remote_relay_access))
        self.assertEqual(caught.exception.code, "gone")

    def test_replaced_and_offline(self):
        self.on()
        other = self.new_relay([])
        self.on(other)
        self.assertTrue(until(lambda: self.relay.state()["error"] == "replaced"), self.relay.line())
        other.close()
        self.relay.close()

        def offline():
            try:
                self.relay.check()
            except rr.RelayError as exc:
                return exc.code == "offline"
        self.assertTrue(until(offline))
        self.on()                                          # and again
        self.assertGreater(self.relay.check(), 0)

    def test_what_a_phone_learns_at_home(self):
        self.assertTrue(self.relay.answer(True)["enabled"])
        self.assertNotEqual(self.relay.answer(True)["access"], self.s.remote_relay_access)
        for way in (self.relay.answer(False), self.off()):
            self.assertEqual((way["enabled"], way["url"], way["access"], way["key"]), (False, "", "", ""))

    def off(self):
        self.s.remote_relay = False
        return self.relay.answer(True)

    def test_states_without_a_line(self):
        self.server.stop()
        self.relay.tick()
        self.assertEqual(self.relay.state()["state"], "home")
        self.off()
        self.assertEqual(self.relay.line(), "rl_state_off")
        self.s.remote_relay_key = ""
        self.assertEqual(self.relay.line(), "rl_state_setup")

    @unittest.skipIf(REAL, "only with the stand-in")
    def test_box_gone_and_net_away(self):
        self.box.pc_key = "another"
        self.relay.tick()
        self.assertTrue(until(lambda: self.relay.state()["error"] == "gone"))
        with socket.socket() as closed:
            closed.bind(("127.0.0.1", 0))
            self.s.remote_relay_url = f"http://127.0.0.1:{closed.getsockname()[1]}"
        self.relay.tick()
        self.assertTrue(until(lambda: self.relay.state()["error"] == "net"))
        self.relay.test()
        self.assertTrue(until(lambda: self.relay.state()["tested"].startswith("rl_err_net")))


if __name__ == "__main__":
    unittest.main()
