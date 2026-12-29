"""The browser extension's door into the program and the folder with its files (v2.7.8)."""
from __future__ import annotations

import http.client
import json
import tempfile
import threading
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import browser_link as bl, key_vault, secret_box
from steam_idle.config import Settings

KEY = "siab_abcdefghijklmnopqrstuvwx"
EXTENSION = "chrome-extension://abcdefghijklmnopabcdefghijklmnop"


class Bridge:
    """Three games of the library and two free packages."""

    def __init__(self):
        self.games = {10: "running", 20: "queued", 30: "excluded"}
        self.actions = []
        self.lists = 0

    def row(self, appid):
        return {"appid": appid, "name": f"Game {appid}", "state": self.games[appid], "hours": 4.5, "target_hours": 100.0,
                "progress": 0.045, "ach_unlocked": 1, "ach_total": 9, "ach_tab": "open"}

    def remote_status(self):
        return {"library": {"total": 3, "loading": False, "source": "secret source"},
                "playtime": {"running": True, "active": 1, "done": 0, "total": 2, "progress": 0.1, "eta": "3 h", "eta_sub": "x"},
                "achievements": {"running": False}, "free": {"running": False, "login": "somebody"},
                "active": [{**self.row(10), "mode": "playtime"}], "server": {"steam": "C:/Steam"}, "net": {}}

    def remote_list(self, name, _flt, _query, _offset, _limit):
        self.lists += 1
        items = ([{"appid": 40, "state": "waiting"}, {"appid": 10, "state": "claimed"}] if name == "free"
                 else [self.row(a) for a in self.games])
        return {"items": items, "total": len(items)}

    def remote_action(self, action, body):
        self.actions.append((action, body.get("appid")))
        if action == "game_toggle":
            self.games[body["appid"]] = "queued" if self.games[body["appid"]] == "running" else "running"
        return {"ok": True, "message": "done"}


class DoorTest(unittest.TestCase):
    def setUp(self):
        self.bridge, self.control = Bridge(), True
        self.server = bl.BrowserServer(self.bridge, version="2.7.8", control_allowed=lambda: self.control)
        self.server.start(0, KEY)
        self.addCleanup(self.server.stop)

    def ask(self, what, body=None, *, key=KEY, method="POST", **headers):
        con = http.client.HTTPConnection("127.0.0.1", self.server.port, timeout=10)
        self.addCleanup(con.close)
        head = {"Authorization": f"Bearer {key}", "Origin": EXTENSION, "X-Sia-Client": "chrome/2.7.8"}
        head.update({k.replace("_", "-"): v for k, v in headers.items()})
        raw = body if isinstance(body, bytes) else json.dumps(body or {})
        con.request(method, f"/browser/{what}", raw, {k: v for k, v in head.items() if v is not None})
        answer = con.getresponse()
        self.assertIsNone(answer.getheader("Access-Control-Allow-Origin"), "a web page must never be let in")
        text = answer.read().decode()
        return answer.status, json.loads(text) if text else {}

    def test_hello_and_who_was_here(self):
        self.assertEqual(self.server.last_seen, 0.0)
        self.assertEqual(self.ask("hello"), (200, {"ok": True, "name": "steam-idle-automation", "version": "2.7.8",
                                                   "control": True, "language": "en"}))
        self.assertEqual(self.server.last_client, "chrome/2.7.8")
        self.ask("hello", X_Sia_Client="<b>evil</b>")
        self.assertEqual(self.server.last_client, "chrome/2.7.8")
        self.assertLess(time.time() - self.server.last_seen, 5)

    def test_web_pages_stay_outside(self):
        for origin in ("https://store.steampowered.com", "http://127.0.0.1:8767", "null", "https://chrome-extension.evil",
                       "chrome-extension://", EXTENSION + ".evil.com"):
            self.assertEqual(self.ask("hello", Origin=origin)[0], 403, origin)
        self.assertEqual(self.ask("hello", Host="evil.example:8767")[0], 403)     # DNS rebinding
        self.assertEqual(self.ask("hello", Origin="moz-extension://11111111-2222-4333-8444-555555555555")[0], 200)
        self.assertEqual(self.ask("hello", Origin=None)[0], 200)
        for method in ("GET", "OPTIONS"):
            self.assertEqual(self.ask("hello", method=method)[0], 405)

    def test_wrong_keys_lock_the_door(self):
        self.server.max_failures = 3
        got = [self.ask("hello", key="siab_wrong")[0] for _ in range(4)]
        self.assertEqual(got[:2], [401, 401])
        self.assertEqual(got[-1], 429)
        self.assertEqual(self.ask("hello")[1]["error"], "locked")

    def test_status_says_only_what_is_shown(self):
        _status, answer = self.ask("status")
        self.assertEqual(answer["active"][0]["name"], "Game 10")
        self.assertEqual(answer["playtime"]["total"], 2)
        for secret in ("secret source", "somebody", "C:/Steam"):
            self.assertNotIn(secret, json.dumps(answer))

    def test_games(self):
        _status, answer = self.ask("games", {"appids": [10, 40, 99]})
        self.assertEqual(set(answer["games"]), {"10", "40"})
        self.assertEqual(answer["games"]["10"]["hours"], 4.5)
        self.assertTrue(answer["games"]["10"]["owned"])         # the library wins over the free list
        self.assertEqual(answer["games"]["40"], {"free": "waiting", "owned": False})
        self.ask("games", {"appids": [20]})
        self.assertEqual(self.bridge.lists, 2, "the lists are kept for a few seconds")

    def test_questions_that_make_no_sense(self):
        for what, body in (("games", {}), ("games", {"appids": "10"}), ("games", {"appids": list(range(1, 302))}), ("nonsense", {}),
                           ("action", {"action": "achievements_start"}), ("action", {"action": "game_toggle", "appid": 10}),
                           ("action", {"action": "game_start", "appid": True}), ("action", {"action": "game_start"}),
                           ("games", b"[1]"), ("games", b"{"), ("games", b"x" * (bl.MAX_BODY + 1))):
            self.assertEqual(self.ask(what, body)[0], 400, (what, body))
        self.assertEqual(self.bridge.actions, [])

    def test_price(self):
        self.assertEqual(self.ask("price", {"appid": 620}), (200, {"ok": True, "price": None}))
        self.server.prices = lambda appid: {"current": appid / 100}
        self.assertEqual(self.ask("price", {"appid": 620})[1]["price"], {"current": 6.2})
        for bad in ({}, {"appid": "620"}, {"appid": True}, {"appid": 0}, {"appid": 2 ** 40}):
            self.assertEqual(self.ask("price", bad)[0], 400, bad)

    def test_market_values(self):
        for what, body in (("market", {"things": [[753, "x"]]}), ("thing", {"app": 753, "name": "x"}), ("cards", {"appid": 620})):
            self.assertEqual(self.ask(what, body), (200, {"ok": True, what: None}), "a program without them")
        seen = []
        self.server.market = SimpleNamespace(things=lambda *a: seen.append(a) or {}, thing=lambda *a: seen.append(a) or {}, cards=lambda *a: seen.append(a) or {})
        self.control = False                    # looking is always allowed
        self.ask("market", {"assets": ["753_6_1"], "inventory": True})
        self.ask("thing", {"app": 753, "name": "x"})
        self.ask("cards", {"appid": 620, "foil": 1, "do": "read"})
        self.assertEqual(seen, [([], ["753_6_1"], True), (753, "x"), (620, False, "read")])
        self.assertEqual(self.ask("cards", {"appid": "620"})[0], 400)
        self.assertEqual(self.bridge.actions, [])

    def test_start_and_stop(self):
        ok = {"ok": True, "message": "done"}
        self.assertEqual(self.ask("action", {"action": "game_start", "appid": 20})[1], ok)
        self.assertEqual(self.ask("action", {"action": "game_start", "appid": 20})[1], {"ok": True, "message": ""})
        self.assertEqual(self.ask("action", {"action": "game_stop", "appid": 20})[1], ok)
        self.assertEqual(self.bridge.actions, [("game_toggle", 20)] * 2)
        self.assertEqual(self.ask("action", {"action": "game_start", "appid": 30})[1]["error"], "excluded")
        self.assertEqual(self.ask("action", {"action": "game_start", "appid": 77})[1]["error"], "unknown_game")
        self.assertEqual(self.ask("action", {"action": "playtime_stop"})[1], ok)
        self.control = False
        self.assertEqual(self.ask("action", {"action": "playtime_start"})[1], {"ok": False, "error": "control_off"})
        self.assertEqual(self.bridge.actions[2:], [("playtime_stop", None)])

    def test_trouble_inside_is_not_told(self):
        self.bridge.remote_status = mock.Mock(side_effect=RuntimeError("C:/secret"))
        self.assertEqual(self.ask("status"), (500, {"ok": False, "error": "internal"}))
        self.bridge.remote_status = mock.Mock(side_effect=TimeoutError())
        self.assertEqual(self.ask("status")[0], 503)

    def test_many_at_once(self):
        got = []
        threads = [threading.Thread(target=lambda: got.append(self.ask("games", {"appids": [10]})[0])) for _ in range(12)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(20)
        self.assertEqual(got, [200] * 12)


class SettingsTest(unittest.TestCase):
    def test_off_until_wanted_and_key_encrypted(self):
        s = Settings()
        self.assertFalse(s.browser_enabled)
        self.assertEqual(s.browser_key, "")
        self.assertIn("browser_key", secret_box.SECRET_KEYS)

    def test_code(self):
        key = bl.generate_key()
        self.assertRegex(bl.connection_code(8767, key), r"^8767:siab_[A-Za-z0-9_-]{32}$")
        self.assertNotEqual(key, bl.generate_key())


class FolderTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        p = mock.patch.object(key_vault, "key_dir", lambda: tmp.name)
        p.start()
        self.addCleanup(p.stop)

    def test_written_kept_and_tidied(self):
        bl.refresh_folders("2.7.8")
        self.assertFalse(bl.folder("chrome").exists(), "only who sets it up gets a folder")
        target = bl.write_folder("chrome", "2.7.8")
        wanted = bl.files("chrome", "2.7.8")
        self.assertEqual({p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()}, set(wanted))
        self.assertNotIn("README.md", wanted)
        (target / "old.js").write_text("old")
        before = (target / "background.js").stat().st_mtime_ns
        bl.refresh_folders("2.7.8")
        self.assertTrue((target / "old.js").exists(), "nothing to do")
        bl.refresh_folders("2.7.9")
        self.assertFalse((target / "old.js").exists())
        self.assertEqual(json.loads((target / "manifest.json").read_text(encoding="utf-8"))["version"], "2.7.9")
        self.assertEqual((target / "background.js").stat().st_mtime_ns, before, "same content, not written again")
        self.assertFalse(bl.folder("firefox").exists())

    def test_only_two_kinds(self):
        with self.assertRaises(ValueError):
            bl.folder("../..")

    def test_without_the_files(self):
        with mock.patch.object(bl, "__file__", str(Path(tempfile.gettempdir()) / "a" / "b" / "c.py")), self.assertRaises(OSError):
            bl.source_dir()


if __name__ == "__main__":
    unittest.main()
