"""Phone remote: web server, pairing code, lockout, UI-thread bridge and the App's answers."""

import json
import socket
import sys
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "packaging"))

from steam_idle import remote_server as rs  # noqa: E402


class FakeBridge:
    def __init__(self):
        self.actions = []

    def remote_status(self):
        return {"playtime": {"running": True, "slots": 29}}

    def remote_list(self, list_name, flt, query, offset, limit):
        rows = [{"appid": i, "list": list_name, "filter": flt, "q": query} for i in range(120)]
        return rs.page(rows, offset, limit)

    def remote_log(self, n):
        return [f"line {i}" for i in range(n)]

    def remote_action(self, action, body):
        self.actions.append(action)
        if action == "boom":
            return {"ok": False, "error": "nope"}
        return {"ok": True, "message": f"done {action}"}


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def call(port, method, path, token=None, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=data, method=method)
    if token is not None:
        req.add_header("Authorization", f"Bearer {token}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=10) as res:
            raw, status, ctype = res.read(), res.status, res.headers.get("Content-Type", "")
    except urllib.error.HTTPError as err:
        raw, status, ctype = err.read(), err.code, err.headers.get("Content-Type", "")
    if "json" in ctype:
        return status, json.loads(raw.decode())
    return status, raw


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.bridge = FakeBridge()
        self.server = rs.RemoteServer(self.bridge, version="0.5.7", max_failures=3)
        self.port = free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1")

    def tearDown(self):
        self.server.stop()

    def test_page_icon_manifest_ping_without_code(self):
        status, page = call(self.port, "GET", "/")
        self.assertEqual(status, 200)
        self.assertIn(b"Steam Idle Remote", page)
        status, icon = call(self.port, "GET", "/icon.png")
        self.assertEqual(status, 200)
        self.assertTrue(icon.startswith(b"\x89PNG"))
        status, man = call(self.port, "GET", "/manifest.webmanifest")
        self.assertEqual(status, 200)
        self.assertEqual(man["display"], "standalone")
        status, ping = call(self.port, "GET", "/api/v1/ping")
        self.assertEqual((status, ping["app"], ping["version"]), (200, "python", "0.5.7"))

    def test_api_needs_code_typed_any_way(self):
        self.assertEqual(call(self.port, "GET", "/api/v1/status")[0], 401)
        status, st = call(self.port, "GET", "/api/v1/status", token="abcd-2345")
        self.assertEqual(status, 200)
        self.assertEqual(st["playtime"]["slots"], 29)
        self.assertTrue(st["app"].startswith("Desktop app"))
        self.assertEqual(st["api"], 1)

    def test_push_channel_only_over_an_encrypted_line(self):
        self.assertEqual(call(self.port, "GET", "/api/v1/push", "ABCD2345")[0], 404)     # a program without push
        self.bridge.remote_push = lambda encrypted: {"topic": "sia-x" if encrypted else ""}
        self.assertEqual(call(self.port, "GET", "/api/v1/push")[0], 401)
        self.assertEqual(call(self.port, "GET", "/api/v1/push", "ABCD2345"), (200, {"topic": ""}))

    def test_lockout_after_wrong_codes(self):
        for _ in range(3):
            self.assertEqual(call(self.port, "GET", "/api/v1/status", token="WRONG")[0], 401)
        self.assertEqual(call(self.port, "GET", "/api/v1/status", token="ABCD2345")[0], 429)

    def test_lists_actions_and_log(self):
        status, page = call(self.port, "GET", "/api/v1/games?list=free&filter=waiting&q=x&offset=100&limit=50",
                            token="ABCD2345")
        self.assertEqual(status, 200)
        self.assertEqual((page["total"], len(page["items"])), (120, 20))
        self.assertEqual(page["items"][0]["filter"], "waiting")
        self.assertEqual(call(self.port, "GET", "/api/v1/games?list=evil", token="ABCD2345")[0], 400)
        status, res = call(self.port, "POST", "/api/v1/action", token="ABCD2345", body={"action": "playtime_start"})
        self.assertEqual((status, res["message"]), (200, "done playtime_start"))
        self.assertEqual(call(self.port, "POST", "/api/v1/action", token="ABCD2345", body={"action": "boom"})[0], 400)
        self.assertEqual(call(self.port, "POST", "/api/v1/action", token="ABCD2345", body={})[0], 400)
        self.assertEqual(self.bridge.actions, ["playtime_start", "boom"])
        status, log = call(self.port, "GET", "/api/v1/log?n=5", token="ABCD2345")
        self.assertEqual(len(log["lines"]), 5)
        status, ev = call(self.port, "GET", "/api/v1/events?since=0", token="ABCD2345")
        self.assertEqual((status, ev["seq"], ev["wait"]), (200, 0, 0))
        threading.Timer(0.2, lambda: self.server.feed.emit("notice", text="now")).start()
        begin = time.monotonic()
        status, ev = call(self.port, "GET", "/api/v1/events?since=0&wait=30", token="ABCD2345")
        self.assertEqual((status, ev["events"][0]["text"], ev["wait"]), (200, "now", 30))
        self.assertLess(time.monotonic() - begin, 10)
        self.assertEqual(call(self.port, "GET", "/api/v1/events")[0], 401)
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/v1/status", method="OPTIONS")
        with urllib.request.urlopen(req, timeout=5) as res:
            self.assertEqual(res.status, 204)
            self.assertEqual(res.headers["Access-Control-Allow-Origin"], "*")

    def test_port_in_use_raises(self):
        other = rs.RemoteServer(self.bridge, version="x")
        with self.assertRaises(OSError):
            other.start(self.port, "ABCD2345", host="127.0.0.1")


class HelperTests(unittest.TestCase):
    def test_tokens(self):
        t = rs.generate_token()
        self.assertEqual(len(t), 8)
        self.assertFalse(set(t) & set("01ILO"))
        self.assertEqual(rs.pretty_token("abcdefgh"), "ABCD-EFGH")
        self.assertTrue(rs.token_matches(" abcd efgh", "ABCDEFGH"))
        self.assertFalse(rs.token_matches("", ""))
        self.assertEqual(rs.remote_url("192.168.1.5", 8765, "abcd-efgh"), "http://192.168.1.5:8765/?t=ABCDEFGH")

    def test_address_kinds(self):
        self.assertEqual(rs.address_kind("100.101.2.3"), "tailscale")
        self.assertEqual(rs.address_kind("192.168.178.20"), "home")
        self.assertEqual(rs.address_kind("10.0.0.4"), "home")
        self.assertEqual(rs.address_kind("8.8.8.8"), "other")
        for ip, _kind in rs.local_addresses():
            self.assertFalse(ip.startswith("127."))

    def test_a_slow_name_lookup_does_not_hold_up_a_phone(self):
        """v2.7.3: a Mac took five seconds for its own name."""
        free = threading.Event()

        def slow(*_a, **_k):
            free.wait(10)
            return [(None, None, None, "", ("192.168.7.7", 0))]
        with mock.patch.object(rs.socket, "getaddrinfo", slow), mock.patch.object(rs, "_named", ["192.168.9.9"]):
            start = time.monotonic()
            self.assertIn(("192.168.9.9", "home"), rs.local_addresses(patience=0.05))
            self.assertLess(time.monotonic() - start, 3)
            free.set()
            self.assertIn(("192.168.7.7", "home"), rs.local_addresses())

    def test_ui_thread_bridge_runs_scheduled_and_reports_errors(self):
        jobs = []
        bridge = rs.UiThreadBridge(FakeBridge(), jobs.append, timeout=5)
        out = {}
        th = threading.Thread(target=lambda: out.setdefault("v", bridge.remote_status()))
        th.start()
        for _ in range(100):
            if jobs:
                break
            time.sleep(0.01)
        jobs.pop()()
        th.join(5)
        self.assertEqual(out["v"]["playtime"]["slots"], 29)
        slow = rs.UiThreadBridge(FakeBridge(), lambda fn: None, timeout=0.05)
        with self.assertRaises(TimeoutError):
            slow.remote_log(1)

    def test_qr_code_encodes(self):
        from steam_idle import qr
        rows = qr.matrix(rs.remote_url("192.168.178.20", 8765, "ABCD2345"))
        self.assertGreaterEqual(len(rows), 21)
        self.assertEqual({len(row) for row in rows}, {len(rows)})
        self.assertEqual(rows[0][:8], [True] * 7 + [False])      # the corner mark every reader looks for

    def test_without_the_package_there_is_no_code_but_no_crash(self):
        from unittest import mock
        from steam_idle import qr
        with mock.patch.dict(sys.modules, {"qrcodegen": None}):
            self.assertIsNone(qr.matrix("https://example.invalid"))


class PauseReasonTests(unittest.TestCase):
    """``paused`` in the status (v1.9.2): the Steam Deck says why the games wait."""

    def reason(self, mode="playtime", **over):
        return rs.pause_reason(mode, **{"own_play": False, "other": set(), "schedule": set(), **over})

    def test_nothing_waits(self):
        self.assertEqual(self.reason(), "")

    def test_only_the_mode_that_waits(self):
        self.assertEqual(self.reason(other={"playtime"}), "other_device")
        self.assertEqual(self.reason("achievements", other={"playtime"}), "")
        self.assertEqual(self.reason(schedule={"playtime"}), "schedule")
        self.assertEqual(self.reason("achievements", schedule={"playtime"}), "")

    def test_the_strongest_reason_wins(self):
        every = {"own_play": True, "other": {"playtime"}, "schedule": {"playtime"}}
        self.assertEqual(self.reason(**every, steam_down=True), "steam")
        self.assertEqual(self.reason(**every), "own_play")
        self.assertEqual(self.reason(other={"playtime"}, schedule={"playtime"}), "other_device")
        self.assertEqual(self.reason(schedule={"playtime"}, cards={"playtime"}), "schedule")
        self.assertEqual(self.reason(cards={"playtime"}), "cards")
        self.assertEqual(self.reason("achievements", cards={"playtime"}), "")


class EventFeedTests(unittest.TestCase):
    def test_waiting_for_news(self):
        feed = rs.EventFeed()
        self.assertTrue(feed.wait(5, 9.0))                  # another number than ours: the PC program was restarted
        begin = time.monotonic()
        self.assertTrue(feed.wait(0, 0.05))
        self.assertLess(time.monotonic() - begin, 5)
        for wake in (lambda: feed.emit("notice", text="x"), feed.release):
            seq, seen = feed.seq, []
            timer = threading.Timer(0.1, wake)
            timer.start()
            begin = time.monotonic()
            self.assertTrue(feed.wait(seq, 30.0, lambda: seen.append(1)))
            self.assertLess(time.monotonic() - begin, 10)
            self.assertTrue(seen)
        with mock.patch.object(rs, "EVENT_WAITERS", 0):
            self.assertFalse(feed.wait(feed.seq, 30.0))
        self.assertEqual(feed._waiting, 0)

    def test_runs_games_and_claims_become_events(self):
        feed = rs.EventFeed(maxlen=50)
        idle = {"playtime": {"running": False, "open": 5}, "achievements": {"running": False, "open_games": 3},
                "free": {"running": False, "waiting": 9, "claimed_session": 0}, "active": []}
        self.assertEqual(feed.observe(idle), [])  # first snapshot: nothing to compare
        running = {"playtime": {"running": True, "open": 5}, "achievements": {"running": False, "open_games": 3},
                   "free": {"running": True, "waiting": 9, "claimed_session": 2},
                   "active": [{"mode": "playtime", "appid": 10, "name": "Alpha", "progress": 0.99}]}
        kinds = [e["kind"] for e in feed.observe(running)]
        self.assertEqual(kinds, ["playtime_started", "free_started", "free_claimed"])
        done = {"playtime": {"running": False, "open": 0}, "achievements": {"running": False, "open_games": 3},
                "free": {"running": False, "waiting": 4, "claimed_session": 2}, "active": []}
        evs = feed.observe(done)
        self.assertEqual([e["kind"] for e in evs], ["playtime_finished", "free_stopped", "game_finished"])
        self.assertEqual(evs[-1]["name"], "Alpha")
        self.assertEqual(feed.since(4)["events"][0]["kind"], "free_stopped")
        self.assertEqual(feed.since(0)["seq"], 6)

    def test_ping_lists_capabilities(self):
        info = rs.ping_info("python", "0.5.7")
        self.assertEqual(info["api"], 1)
        self.assertIn("action:playtime_start", info["capabilities"])
        self.assertIn("events", info["capabilities"])


if __name__ == "__main__":
    unittest.main()
