"""Live pages (v3.7.1): a question waits for the next change, only the change travels, and on the road twenty letters
count as one request. With ``SIA_RELAY_URL`` the last part runs against the real ``relay_worker.js``."""
from __future__ import annotations

import json
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src")]

from steam_idle import remote_live as live, remote_relay as rr, remote_server as rs  # noqa: E402
from test_remote_relay import LineTest as Line, REAL, SECRET, until  # noqa: E402
from test_remote_server import FakeBridge, call, free_port  # noqa: E402

VECTORS = HERE / "fixtures" / "shared" / "live_vectors.json"


def put(have: dict, got: dict) -> dict:
    """What a phone does with an answer."""
    out = {} if got["all"] else {k: v for k, v in have.items() if k not in got["drop"]}
    return {**out, **got["part"]}


class ChangeTest(unittest.TestCase):
    def test_only_the_change_travels(self):
        old = {"a": 1, "b": {"x": [1, 2]}, "c": "z", "time": 5}
        first = live.changes(old, "", 1.0)
        self.assertEqual((first["part"], first["all"]), (old, True))
        self.assertIsNone(live.changes({**old, "time": 6}, first["rev"], 1.0))
        new = {"a": 1, "b": {"x": [1, 3]}, "d": None, "time": 7}
        got = live.changes(new, first["rev"], 1.0)
        self.assertEqual((got["part"], got["drop"], got["all"]), ({"b": {"x": [1, 3]}, "d": None, "time": 7}, ["c"], False))
        self.assertEqual(put(old, got), new)

    def test_a_clock_that_runs_is_no_news(self):
        a = {"server": {"steam": True, "uptime": 1}}
        self.assertIsNone(live.changes({"server": {"steam": True, "uptime": 2}}, live.changes(a, "", 1.0)["rev"], 1.0))

    def test_too_many_fields_travel_whole(self):
        many = {f"field_{i}": i for i in range(200)}
        first = live.changes(many, "", 1.0)
        self.assertLess(len(first["rev"]), 40)
        self.assertIsNone(live.changes(many, first["rev"], 1.0))
        got = live.changes({**many, "field_3": 0}, first["rev"], 1.0)
        self.assertEqual((len(got["part"]), got["all"]), (200, True))

    def test_what_a_stranger_sends_as_known(self):
        for known in ("~", "...", "a", "*~", "a~b~c", "\x00"):
            self.assertEqual(live.changes({"a": 1}, known, 1.0)["part"], {"a": 1}, known)

    def test_shared_vectors(self):
        for v in json.loads(VECTORS.read_text(encoding="utf-8")):
            self.assertEqual(put(v["have"], v["answer"]), v["want"], v["name"])

    def test_it_waits_looks_seldom_enough_and_ends(self):
        now, looks = [0.0], []

        def look():
            looks.append(now[0])
            now[0] += 0.5                   # a slow page
            return 200, {"n": 1 if now[0] < 60 else 2}
        rev = live.changes({"n": 1}, "", 1.0)["rev"]
        args = dict(clock=lambda: now[0], sleep=lambda s: now.__setitem__(0, now[0] + s))
        status, got = live.follow(look, rev, 30, 1.0, lambda: True, **args)
        self.assertEqual((status, got["part"], got["rev"]), (200, {}, rev))
        self.assertLessEqual(len(looks), 5)
        self.assertLess(now[0], 33)
        self.assertEqual(live.follow(look, rev, 60, 5.0, lambda: True, **args)[1]["part"], {"n": 2})
        before = now[0]
        self.assertEqual(live.follow(look, live.rev_of(live.marks({"n": 2})), 0, 1.0, lambda: True, **args)[1]["part"], {})
        self.assertEqual(now[0], before + 0.5)  # only the look itself: it wanted to know at once
        self.assertEqual(live.follow(lambda: (403, {"error": "x"}), rev, 60, 1.0, lambda: True, **args), (403, {"error": "x"}))


class PageTest(unittest.TestCase):
    def setUp(self):
        self.bridge, self.extra = FakeBridge(), {}
        plain = self.bridge.remote_status
        self.bridge.remote_status = lambda: {**plain(), **self.extra}
        self.server = rs.RemoteServer(self.bridge, version="3.7.1")
        self.port = free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(self.server.stop)

    def ask(self, path):
        return call(self.port, "GET", "/api/v1/" + path, token="ABCD2345")

    def test_status_comes_with_the_change(self):
        self.assertIn("live", self.ask("ping")[1]["capabilities"])
        self.assertNotIn("rev", self.ask("status")[1])          # an app that does not ask for it gets what it always got
        first = self.ask("status?known=0&wait=20")[1]
        self.assertEqual((first["part"]["playtime"]["slots"], first["all"]), (29, True))
        threading.Timer(1.5, lambda: self.extra.update(news=1)).start()
        begin = time.monotonic()
        got = self.ask("status?wait=20&known=" + first["rev"])[1]
        self.assertEqual((got["part"]["news"], sorted(got["part"])), (1, ["news", "time"]))
        self.assertTrue(1.0 <= time.monotonic() - begin < 6)
        self.assertEqual(list(self.ask("status?wait=1&known=" + got["rev"])[1]["part"]), ["time"])

    def test_lists_and_questions_that_start_something(self):
        first = self.ask("games?list=free&limit=5&known=0")[1]
        self.assertEqual(len(first["part"]["items"]), 5)
        begin = time.monotonic()
        self.assertTrue(self.ask("games?list=free&limit=5&open=1&wait=20&known=" + first["rev"])[1]["all"])
        self.assertLess(time.monotonic() - begin, 3)
        self.assertEqual(self.ask("games?list=evil&known=x&wait=20")[0], 400)

    def test_full_house_and_stop(self):
        with mock.patch.object(self.server, "live_waiters", threading.BoundedSemaphore(1)):
            self.server.live_waiters.acquire()
            self.assertIn("playtime", self.ask("status?known=x&wait=20")[1])        # as always, without waiting
            self.server.live_waiters.release()
        first, out = self.ask("status?known=0")[1], []
        th = threading.Thread(target=lambda: out.append(self.ask("status?wait=50&known=" + first["rev"])))
        th.start()
        time.sleep(0.3)
        self.server.stop()
        th.join(8)
        self.assertFalse(th.is_alive())


class Tunnel(rr.WebSocketLine):
    """The phone's open line to the box."""

    def __init__(self, url, access):
        way = rr.urlsplit(url)
        super().__init__(way.hostname, way.port or 443, 15.0, path="/live", tls=way.scheme == "https",
                         headers=f"Authorization: Bearer {access}\r\n")

    def send(self, tag: bytes, letter: bytes) -> None:
        self._sock.sendall(rr.encode_ws_frame(tag + letter, opcode=2))

    def next(self):
        first, data = self._frame()
        return first & 0x0F, data


class RoadTest(Line):
    """The same line as in ``test_remote_relay``, looked at from an open page of the phone."""

    def open(self):
        self.on()
        line = Tunnel(REAL or self.box.url, rr.phone_access(self.s.remote_relay_access))
        self.addCleanup(line.close)
        self.assertEqual(line.next(), (1, b"pc:1"))
        return line

    def test_letters_over_the_open_line(self):
        line = self.open()
        keys = rr.make_keys(self.s.remote_relay_key, SECRET)

        def ask(tag, path, t=None):
            letter = rr.seal(keys.up, {"v": 1, "t": t or int(time.time()), "m": "GET", "p": "/api/v1/" + path}, rr.ASK)
            line.send(tag, letter)
            return letter

        def read(letters):
            code, data = line.next()
            self.assertEqual((code, data[8]), (2, 0))
            return data[:8], rr.unseal(keys.down, data[9:], rr._reply_to(letters[data[:8]]))
        a, b, c = b"a" * 8, b"b" * 8, b"c" * 8
        sent = {a: ask(a, "status?known=0&wait=20")}
        first = read(sent)[1]["b"]
        sent = {b: ask(b, "status?wait=2&known=" + first["rev"]), c: ask(c, "games?list=free&limit=3")}
        self.assertEqual(read(sent)[0], c)          # the one that waits does not hold up the other
        tag, got = read(sent)
        self.assertEqual((tag, list(got["b"]["part"]), got["b"]["live"]), (b, ["time"], 1.0))
        line.send(a, b"\x01" + bytes(40))
        self.assertEqual(line.next()[1], a + b"\x01")       # nobody's key
        line._sock.sendall(rr.encode_ws_frame(b"ping"))
        self.assertEqual(line.next(), (1, b"pong"))
        self.relay.close()
        self.assertEqual(line.next(), (1, b"pc:0"))
        line.send(a, bytes(40))
        self.assertEqual(line.next()[1], a + b"\x02")

    def test_the_day_has_a_limit(self):
        self.open()
        self.assertGreaterEqual(self.relay._sent, 0)
        for sent, pace in ((0, 1.0), (49_999, 1.0), (50_000, 5.0), (70_000, 30.0), (10**6, 30.0)):
            self.relay._day, self.relay._sent = int(time.time() // 86400), sent
            self.relay.tick()
            self.assertEqual(self.server.road_pace, pace, sent)
        self.relay._day -= 1                # a new day at Cloudflare
        self.assertEqual(self.relay.pace(), 1.0)
        self.relay._count()
        self.assertEqual(self.relay._sent, 1)


for _name in [n for n in dir(Line) if n.startswith("test_")]:       # those have run where they belong
    setattr(RoadTest, _name, None)
del Line

if __name__ == "__main__":
    unittest.main()
