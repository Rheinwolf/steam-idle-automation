"""v4.4.7: window and overview first, the rest one by one; a start before a restart is not lost."""

import struct
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import community_login, family, library, start_order
from steam_idle.start_order import StartOrder, Step


def settings(**kw):
    return SimpleNamespace(**{"start_order": "staged", "start_wait_seconds": 3, "start_pause_seconds": 2,
                              "start_limit_seconds": 90, **kw})


class OrderTests(unittest.TestCase):
    def order(self, s, busy=()):
        self.now, self.ran, self.busy = 100.0, [], set(busy)

        def step(name):
            return Step(name, lambda: self.ran.append(name), lambda: name in self.busy)
        return StartOrder(s, [step("login"), step("catalog"), step("profile")], clock=lambda: self.now)

    def at(self, order, second, ready=True):
        self.now = 100.0 + second
        order.tick(ready)
        return list(self.ran)

    def test_one_after_the_other_with_pauses(self):
        o = self.order(settings(), busy={"login"})
        self.assertEqual(self.at(o, 10, ready=False), [])
        self.assertEqual(self.at(o, 20), [])                       # overview is there: 3 s pause
        self.assertEqual(self.at(o, 23), ["login"])
        self.assertTrue(o.holds("catalog"))
        self.assertFalse(o.holds("login"))
        self.assertEqual(self.at(o, 40), ["login"])                 # still busy
        self.busy.clear()
        self.assertEqual(self.at(o, 41), ["login"])
        self.assertEqual(self.at(o, 43), ["login", "catalog"])
        self.at(o, 44)
        self.assertEqual(self.at(o, 46), ["login", "catalog", "profile"])
        self.at(o, 47)
        self.assertTrue(o.done)

    def test_goes_on_without_the_overview_and_past_a_hanging_part(self):
        o = self.order(settings(start_wait_seconds=0, start_pause_seconds=0), busy={"login"})
        self.assertEqual(self.at(o, 89, ready=False), [])
        self.assertEqual(self.at(o, 90, ready=False), ["login"])
        self.assertEqual(self.at(o, 149, ready=False), ["login"])
        self.assertEqual(self.at(o, 151, ready=False), ["login", "catalog"])

    def test_everything_at_once(self):
        o = self.order(settings(start_order="together"))
        self.assertEqual(self.at(o, 0, ready=False), ["login", "catalog", "profile"])
        self.assertTrue(o.done)

    def test_a_broken_part_does_not_stop_the_next(self):
        ran = []
        o = StartOrder(settings(start_order="together"), [Step("a", lambda: 1 / 0), Step("b", lambda: ran.append(1))])
        o.tick(True)
        self.assertEqual(ran, [1])

    def test_settings_are_checked(self):
        import json
        from steam_idle.config import load_settings
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "config.json"
            path.write_text(json.dumps({"start_order": "x", "start_wait_seconds": 999, "start_pause_seconds": "y",
                                        "start_limit_seconds": 1}), encoding="utf-8")
            got = load_settings(path)
        self.assertEqual((got.start_order, got.start_wait_seconds, got.start_pause_seconds, got.start_limit_seconds),
                         ("staged", 120, 2, 10))
        self.assertEqual(start_order.clamp("start_wait_seconds", "7,5"), 7)


class LoginTests(unittest.TestCase):
    STORE = "76561190000000001||" + ".".join(("e30", "eyJhdWQiOlsid2ViOnN0b3JlIl19", "x"))   # aud: web:store

    def setUp(self):
        community_login.forget()
        self.addCleanup(community_login.forget)

    def test_nobody_waits_for_the_invisible_browser(self):
        fetch = mock.Mock(return_value="")
        with community_login.without_browser() as skipped:
            self.assertEqual(community_login.secure_for(self.STORE, fetch), self.STORE)
            self.assertTrue(skipped())
        fetch.assert_not_called()
        community_login.secure_for(self.STORE, fetch)
        fetch.assert_called_once()
        with community_login.without_browser() as skipped:       # tried a moment ago: no need to ask again
            community_login.secure_for(self.STORE, fetch)
            self.assertFalse(skipped())

    def test_the_library_keeps_the_known_family_and_asks_later(self):
        later, share = mock.Mock(), mock.Mock()

        def refresh(*_a, **_k):
            community_login.secure_for(self.STORE, mock.Mock(side_effect=AssertionError("browser")))
            return family.DENIED, share
        s = SimpleNamespace()
        with mock.patch.object(family, "refresh", refresh), mock.patch.object(family, "options_from", lambda _s: {}), \
                mock.patch.object(family, "apply_to_library", lambda games, sh, *_a: [games, sh]), \
                mock.patch.object(family, "set_current") as current:
            self.assertEqual(family.library_hook(s, Path("."), None, later=later)("7", [], set()), [[], share])
        later.assert_called_once()
        current.assert_called_once_with(family.MEMBER, share)


class ProtectedTests(unittest.TestCase):
    @staticmethod
    def schema(appid, field):
        def sub(name, body):
            return b"\x00" + name + b"\x00" + body + b"\x08"
        bit = b"\x01name\x00ACH\x00" + field
        return sub(str(appid).encode(), sub(b"stats", sub(b"1", sub(b"bits", sub(b"0", bit))))) + b"\x08"

    def test_quick_look_finds_the_same_as_the_parser(self):
        fields = [b"", *(b"\x02permission\x00" + struct.pack("<i", n) for n in (0, 1, 2, 3, 4, 5, 8, 32, 33, 256, 258)),
                  *(b"\x01permission\x00" + n + b"\x00" for n in (b"0", b"1", b"2", b"12", b"30"))]
        with tempfile.TemporaryDirectory() as d:
            stats = Path(d) / "appcache" / "stats"
            stats.mkdir(parents=True)
            want = {}
            for appid, field in enumerate(fields, 10):
                blob = self.schema(appid, field)
                (stats / f"UserGameStatsSchema_{appid}.bin").write_bytes(blob)
                names, total = library.parse_protected_achievements(blob, appid)
                self.assertEqual(total, 1)
                if names:
                    want[appid] = 1
            self.assertEqual(library.read_protected_counts(Path(d)), want)
            self.assertGreater(len(want), 5)


if __name__ == "__main__":
    unittest.main()
