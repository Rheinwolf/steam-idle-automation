"""v4.7.2: the pings between phone and PC are kept on the PC, in both directions."""
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

from steam_idle import cache_manager as cm, cache_store, config as cfg, ping_history as ph, remote_relay, remote_server as rs  # noqa: E402
from test_remote_server import FakeBridge, call, free_port  # noqa: E402

NOW = 1_800_000_000


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cache_store.close_all)
        patch = mock.patch.object(cfg, "CACHE_DIR", Path(tmp.name))
        patch.start()
        self.addCleanup(patch.stop)
        self.options = {"ping_keep": True, "ping_keep_days": 365}
        self.now, self.watch = float(NOW), 5.0
        self.log = self.open()

    def open(self):
        return ph.PingHistory(lambda: self.options, clock=lambda: self.now, watch=lambda: self.watch)

    def shots(self, *times, phone="abcd1234", way="home", ago=0):
        return self.log.post({"phone": phone, "name": "iPhone", "way": way,
                              "shots": [{"t": (NOW - ago) * 1000 + i, "ms": ms} for i, ms in enumerate(times)]})


class HistoryTest(Base):
    def test_both_directions_and_after_a_restart(self):
        first = self.log.post({"phone": "abcd1234", "name": " iPhone\n 17 ", "way": "cloudflare", "next": True,
                               "shots": [{"t": NOW * 1000 - 5, "ms": 184.26}]})
        self.assertNotIn("ms", first)
        self.watch += 0.2
        back = self.log.post({"phone": "abcd1234", "name": "iPhone", "way": "cloudflare", "mark": first["mark"]})
        self.assertEqual(back, {"ok": True, "ms": 200.0})
        got = self.open().read()
        self.assertEqual([(p["dir"], p["ms"], p["way"], p["name"]) for p in got["pings"]],
                         [("up", 184.3, "cloudflare", "iPhone 17"), ("down", 200.0, "cloudflare", "iPhone")])
        self.assertEqual((got["total"], got["up"]["count"], got["down"]["mean"], got["keep"]), (2, 1, 200.0, True))

    def test_a_mark_counts_once_for_its_own_phone_and_not_for_long(self):
        def mark():
            return self.log.post({"phone": "abcd1234", "next": True})["mark"]
        m = mark()
        self.assertNotIn("ms", self.log.post({"phone": "other123", "mark": m}))
        self.assertNotIn("ms", self.log.post({"phone": "abcd1234", "mark": m}))     # used up
        m = mark()
        self.watch += ph.MARK_SECONDS + 1
        self.assertNotIn("ms", self.log.post({"phone": "abcd1234", "mark": m}))
        for _ in range(ph.MARKS_MAX + 20):
            mark()
        self.assertEqual(len(self.log._marks), ph.MARKS_MAX)
        self.assertEqual(self.log.read()["total"], 0)

    def test_the_same_measurement_twice_counts_once(self):
        self.shots(10, 20)
        self.shots(10, 20)
        self.assertEqual(self.log.read()["up"], {"count": 2, "best": 10.0, "mean": 15.0, "slowest": 20.0})

    def test_nonsense_is_left_out(self):
        self.assertFalse(self.log.post({"phone": "../x"})["ok"])
        self.assertFalse(self.log.post({})["ok"])
        t = NOW * 1000
        self.log.post({"phone": "abcd1234", "way": "pigeon", "mark": ["x"], "shots": [
            None, 5, {"t": t}, {"t": t, "ms": -1}, {"t": t, "ms": True}, {"t": t, "ms": float("nan")}, {"t": "1", "ms": 5},
            {"t": t + ph.FUTURE_MS + 1, "ms": 5}, {"t": 3, "ms": 5}, {"t": t, "ms": 61_000}, {"t": t, "ms": 7}]})
        self.log.post({"phone": "abcd1234", "shots": "many"})
        self.assertEqual([(p["ms"], p["way"]) for p in self.log.read()["pings"]], [(7.0, "")])

    def test_filter_limit_and_period(self):
        self.shots(1, 2, 3, ago=86400 * 3)
        self.shots(4, 5)
        self.shots(6, phone="zzzz9999")
        self.assertEqual(self.log.read(phone="zzzz9999")["total"], 1)
        day = self.log.read(since=(NOW - 86400) * 1000)
        self.assertEqual((day["total"], day["up"]["slowest"]), (3, 6.0))
        some = self.log.read(limit=2)
        self.assertEqual((some["total"], len(some["pings"]), some["up"]["count"]), (6, 2, 6))
        self.assertEqual(len(self.log.read(limit=-5)["pings"]), 1)

    def test_old_ones_go_and_the_number_is_limited(self):
        self.shots(1, ago=86400 * 400)
        self.shots(2, ago=86400 * 10)
        self.assertEqual(self.log.read()["total"], 1)
        self.options["ping_keep_days"] = 0
        self.shots(3, ago=86400 * 800)
        self.assertEqual(self.log.read()["total"], 2)
        with mock.patch.object(ph, "KEEP_MAX", 2):
            self.shots(4)
        self.assertEqual([p["ms"] for p in self.log.read()["pings"]], [2.0, 4.0])

    def test_switched_off_it_measures_but_writes_nothing(self):
        self.options["ping_keep"] = False
        mark = self.log.post({"phone": "abcd1234", "next": True, "shots": [{"t": NOW * 1000, "ms": 5}]})["mark"]
        self.watch += 0.05
        self.assertEqual(self.log.post({"phone": "abcd1234", "mark": mark})["ms"], 50.0)
        got = self.log.read()
        self.assertEqual((got["total"], got["keep"]), (0, False))

    def test_options(self):
        self.assertEqual(ph.options_from({}), {"ping_keep": True, "ping_keep_days": 365})
        self.assertEqual(ph.options_from({"ping_keep": False, "ping_keep_days": -3}), {"ping_keep": False, "ping_keep_days": 0})
        self.assertEqual(ph.options_from({"ping_keep": 1, "ping_keep_days": "x"}), {"ping_keep": True, "ping_keep_days": 365})
        self.assertEqual(ph.options_from(cfg.Settings()), {"ping_keep": True, "ping_keep_days": 365})

    def test_it_is_a_cache_like_the_others(self):
        self.assertIn(ph.DOC, cm.CACHES)
        self.assertEqual(cm.ACTION[ph.DOC], cm.ACTION_NONE)
        self.shots(5)
        self.assertTrue(cache_store.delete(cfg.CACHE_DIR / f"{ph.DOC}.json"))
        self.assertEqual(self.log.read()["total"], 0)


class EndpointTest(Base):
    def setUp(self):
        super().setUp()
        self.bridge = FakeBridge()
        self.server = rs.RemoteServer(self.bridge, version="4.7.2")
        self.port = free_port()
        self.server.start(self.port, "ABCD2345", host="127.0.0.1")
        self.addCleanup(self.server.stop)

    def ask(self, method, query="", body=None, token="ABCD2345"):
        return call(self.port, method, "/api/v1/pings" + query, token=token, body=body)

    def test_over_http(self):
        self.assertIn("pings", call(self.port, "GET", "/api/v1/ping")[1]["capabilities"])
        self.assertEqual(self.ask("GET")[0], 404)     # a program without a history
        self.bridge.remote_pings = lambda: self.log
        self.assertEqual(self.ask("GET", token=None)[0], 401)
        self.assertEqual(self.ask("POST", body={}, token=None)[0], 401)
        self.assertEqual(self.ask("POST", body={})[0], 400)
        mark = self.ask("POST", body={"phone": "abcd1234", "way": "home", "next": True,
                                      "shots": [{"t": NOW * 1000, "ms": 12}]})[1]["mark"]
        self.watch += 0.03
        self.assertEqual(self.ask("POST", body={"phone": "abcd1234", "mark": mark})[1]["ms"], 30.0)
        status, got = self.ask("GET", "?phone=abcd1234&limit=1&since=0")
        self.assertEqual((status, got["total"], len(got["pings"])), (200, 2, 1))
        self.assertEqual(self.ask("POST", body={"phone": "abcd1234", "x": "y" * 5000})[0], 413)

    def test_through_the_window_bridge(self):
        bridge = rs.UiThreadBridge(SimpleNamespace(remote_pings=lambda: self.log), lambda fn: self.fail("not the window's thread"))
        self.assertIs(bridge.remote_pings(), self.log)

    def test_on_the_road_also_when_the_phone_may_only_look(self):
        o = remote_relay.options_from({"remote_relay_actions": False})
        self.assertEqual(remote_relay.refused(o, "POST", remote_relay.API + "pings", {}), "")
        self.assertEqual(remote_relay.refused(o, "POST", remote_relay.API + "action", {}), "actions")


if __name__ == "__main__":
    unittest.main()
