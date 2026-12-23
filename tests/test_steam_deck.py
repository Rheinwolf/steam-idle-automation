"""Steam Deck plugin (integrations/steam-deck): its backend talks to the REAL remote server of the PC program."""
import ast
import asyncio
import json
import logging
import re
import socket
import stat
import sys
import tempfile
import time
import types
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "integrations" / "steam-deck"
for folder in (ROOT / "src", ROOT / "packaging", PLUGIN / "py_modules"):
    sys.path.insert(0, str(folder))

import steam_deck  # noqa: E402
from sia_deck import remote, service, store  # noqa: E402
from sia_deck.remote import Link, RemoteError  # noqa: E402
from steam_idle import remote_server as rs  # noqa: E402
from steam_idle import remote_tls  # noqa: E402

CODE = "ABCD2345"
SECRET = "test-secret-only-for-this-file-0123456789"
VECTORS = json.loads((ROOT / "tests/fixtures/shared/otp_vectors.json").read_text(encoding="utf-8"))
TEXTS = json.loads((PLUGIN / "src/texts.json").read_text(encoding="utf-8"))


class FakeBridge:
    def __init__(self):
        self.actions = []
        self.paused = ""
        self.running = True

    def remote_status(self):
        return {"playtime": {"running": self.running, "active": 4, "slots": 4, "paused": self.paused},
                "achievements": {"running": False, "paused": ""}}

    def remote_list(self, list_name, flt, query, offset, limit):
        return rs.page([{"appid": i, "list": list_name, "q": query} for i in range(30)], offset, limit)

    def remote_log(self, n):
        return []

    def remote_action(self, action, body):
        self.actions.append((action, body))
        return {"ok": False, "error": "nope"} if action == "free_start" else {"ok": True, "message": "done"}


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class WithServer(unittest.TestCase):
    tls = True

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.bridge = FakeBridge()
        self.server = rs.RemoteServer(self.bridge, version="4.3.5", max_failures=5)
        self.addCleanup(self.server.stop)
        self.certs = remote_tls.CertStore(self.folder / "certs")
        self.cert = self.certs.create() if self.tls else None
        self.port = free_port()
        self.start(self.port)

    def start(self, port, code=CODE, secret=SECRET):
        self.server.start(port, code, host="127.0.0.1", tls=self.cert, pair_secret=secret)

    def pair(self):
        return remote.pair("127.0.0.1", self.port, self.tls, self.cert.fingerprint if self.cert else "", "abcd-2345")

    def fails(self, code, work, *args, **kw):
        with self.assertRaises(RemoteError) as caught:
            work(*args, **kw)
        self.assertEqual(caught.exception.code, code)


class PairingTests(WithServer):
    def test_look_shows_the_fingerprint_the_pc_shows(self):
        info = remote.look("127.0.0.1", self.port)
        self.assertTrue(info["tls"])
        self.assertEqual(info["fp"], self.cert.fingerprint)
        self.assertEqual(info["fp_pretty"], remote_tls.pretty_fingerprint(self.cert.fingerprint))

    def test_pairing_fetches_the_secret_and_uses_one_time_codes(self):
        pc = self.pair()
        self.assertEqual((pc["secret"], pc["code"]), (SECRET, CODE))
        self.server.token = "OTHER234"      # the typed code is not needed any more
        self.assertEqual(Link(pc).status()["playtime"]["slots"], 4)

    def test_wrong_code_and_lockout(self):
        self.fails("wrong_code", remote.pair, "127.0.0.1", self.port, True, self.cert.fingerprint, "WRONG234")
        self.fails("wrong_code", remote.pair, "127.0.0.1", self.port, True, self.cert.fingerprint, "short")
        for _ in range(4):
            self.fails("wrong_code", remote.pair, "127.0.0.1", self.port, True, self.cert.fingerprint, "WRONG234")
        self.fails("locked", self.pair)

    def test_another_fingerprint_gets_no_code(self):
        with mock.patch.object(self.server, "check_auth", side_effect=AssertionError("a code was sent")) as auth:
            self.fails("cert_changed", remote.pair, "127.0.0.1", self.port, True, "00" * 32, CODE)
            auth.assert_not_called()

    def test_a_code_is_never_sent_encrypted_but_unchecked(self):
        self.fails("cert_changed", remote.request, "127.0.0.1", self.port, True, "GET", "/api/v1/status", auth="Bearer x")

    def test_nobody_there_or_somebody_else(self):
        self.fails("offline", remote.look, "127.0.0.1", free_port())
        with mock.patch.object(rs, "ping_info", return_value={"app": "printer"}):
            self.fails("not_sia", remote.look, "127.0.0.1", self.port)
        with mock.patch.object(rs, "ping_info", return_value={"app": "python", "api": 2}):
            self.fails("api_new", remote.look, "127.0.0.1", self.port)


class PlainTests(WithServer):
    tls = False

    def test_without_encryption_the_code_is_used(self):
        info = remote.look("127.0.0.1", self.port)
        self.assertEqual((info["tls"], info["fp"]), (False, ""))
        pc = self.pair()
        self.assertEqual(pc["secret"], "")
        self.assertTrue(Link(pc).status()["playtime"]["running"])


class LinkTests(WithServer):
    def setUp(self):
        super().setUp()
        self.pc = self.pair()
        self.changes = []
        self.found = []
        self.link = Link(self.pc, lambda: self.changes.append(dict(self.pc)), lambda _port: self.found)

    def test_wrong_clock_is_corrected_once(self):
        real = time.time
        with mock.patch.object(remote.time, "time", lambda: real() - 7200):
            # the same clock object serves the PC here, so its code check gets the real time
            with mock.patch.object(remote_tls, "otp_matches",
                                   lambda given, secret, at=None, **k: given in {remote.otp_code(secret, real() + d)
                                                                                for d in (-30, 0, 30)}), \
                    mock.patch.object(rs, "time", types.SimpleNamespace(time=real, monotonic=time.monotonic)):
                self.assertTrue(self.link.status()["playtime"]["running"])
                self.assertAlmostEqual(self.pc["offset"], 7200, delta=2)
                self.link.status()
        self.assertEqual(len(self.changes), 1)

    def test_changed_secret_means_pair_again(self):
        self.server.pair_secret = "x" * 40
        self.fails("wrong_code", self.link.status)

    def test_renewed_certificate_needs_the_proof(self):
        self.cert = self.certs.create()
        self.server.reload_tls(self.cert)
        self.link.status()
        self.assertEqual(self.pc["fp"], self.cert.fingerprint)
        self.assertEqual(len(self.changes), 1)

    def test_foreign_certificate_is_refused(self):
        other = remote_tls.CertStore(self.folder / "other").create()
        self.server.reload_tls(other)
        self.server.pair_secret = "y" * 40      # the stranger does not know the secret
        before = self.pc["fp"]
        with mock.patch.object(self.server, "check_auth", side_effect=AssertionError("a code was sent")) as auth:
            self.fails("cert_changed", self.link.status)
            auth.assert_not_called()
        self.assertEqual(self.pc["fp"], before)

    def test_moved_pc_is_found_again_only_with_the_same_id_and_encryption(self):
        new = free_port()
        self.start(new)
        good = {"host": "127.0.0.1", "port": new, "id": remote_tls.pc_id(SECRET), "tls": True}
        self.found = [{**good, "id": "0" * 16}, {**good, "tls": False}]
        self.fails("offline", self.link.status)
        self.assertEqual(self.pc["port"], self.port)
        self.found = [good]
        self.fails("offline", self.link.status)     # searched a moment ago
        self.link._next_search = 0
        self.assertTrue(self.link.status()["playtime"]["running"])
        self.assertEqual(self.pc["port"], new)

    def test_broadcast_finds_the_pc(self):
        hits = remote.broadcast(self.port, 1.0, ("127.0.0.1",))
        self.assertEqual(hits, [{"host": "127.0.0.1", "port": self.port, "id": remote_tls.pc_id(SECRET), "tls": True}])

    def test_action_is_not_sent_twice(self):
        self.found = [{"host": "127.0.0.1", "port": self.port + 0, "id": remote_tls.pc_id(SECRET), "tls": True}]
        sent = []

        def lost(*args, **kw):
            sent.append(args)
            raise ConnectionResetError
        with mock.patch.object(remote, "request", lost):
            self.fails("offline", self.link.action, "playtime_start")
        self.assertEqual(len(sent), 1)

    def test_games_and_actions(self):
        self.assertEqual(len(self.link.games("playtime", "all", "a&b=c", 20, 50)["items"]), 10)
        self.assertEqual(self.link.games("playtime", "all", "a&b=c", 0, 1)["items"][0]["q"], "a&b=c")
        self.link.action("set_playtime_slots", {"value": 3, "action": "evil"})
        self.assertEqual(self.bridge.actions[0], ("set_playtime_slots", {"value": 3, "action": "set_playtime_slots"}))
        self.fails("refused", self.link.action, "free_start")


class HelperTests(unittest.TestCase):
    def test_shared_vectors(self):
        for one in VECTORS["codes"]:
            self.assertEqual(remote.otp_code(VECTORS["secret"], one["time"]), one["code"])
        self.assertEqual(remote.pc_id(VECTORS["secret"]), VECTORS["pc_id"])
        for one in VECTORS["rfc6238_sha256"]["codes"]:
            self.assertEqual(remote.otp_code(VECTORS["rfc6238_sha256"]["key"], one["time"]), one["code"])
        self.assertEqual(remote.cert_proof(SECRET, "AB" * 32), remote_tls.cert_proof(SECRET, "ab" * 32))

    def test_addresses(self):
        def where(text):
            got = remote.parse_address(text)
            return got["host"], got["port"]
        self.assertEqual(where(" 192.168.1.5 "), ("192.168.1.5", 8765))
        self.assertEqual(where("my-pc:9000"), ("my-pc", 9000))
        self.assertEqual(where("[fe80::1]:9000"), ("fe80::1", 9000))
        link = rs.remote_url("192.168.1.5", 8765, CODE, "ab" * 32, SECRET)
        got = remote.parse_address(link)
        self.assertEqual((got["host"], got["code"], got["fp"]), ("192.168.1.5", CODE, "ab" * 32))
        for bad in ("", "a b", "ftp://pc", "pc:99999", "user@", "http://"):
            with self.assertRaises(RemoteError, msg=bad):
                remote.parse_address(bad)


class StoreTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.pc = {"id": "a", "name": "PC", "host": "h", "port": 1, "tls": True, "fp": "ab", "secret": "s", "code": "c",
                   "app": "python", "offset": 0}

    def test_round_trip_only_for_the_owner(self):
        one = store.Store(self.folder / "new")
        one.pcs = [self.pc]
        one.select("a")
        one.set_prefs({"games_max": 9, "language": "de", "unknown": 1})
        one.save()
        if sys.platform != "win32":
            self.assertEqual(stat.S_IMODE(one.file.stat().st_mode), 0o600)
        two = store.Store(self.folder / "new")
        two.load()
        self.assertEqual((two.pcs, two.current, two.prefs), ([self.pc], "a", one.prefs))
        self.assertEqual([p.name for p in one.file.parent.iterdir()], ["settings.json"])

    def test_nonsense_becomes_the_default_or_the_nearest_number(self):
        for name, value, want in (("games_max", 99, 32), ("games_max", "x", 5), ("games_max", True, 5),
                                  ("language", "xx", "auto"), ("background", 1, True), ("refresh_seconds", 0, 1)):
            self.assertEqual(store.clean_pref(name, value), want, (name, value))
        for name, (default, _allowed) in store.PREFS.items():
            self.assertEqual(store.clean_pref(name, default), default, name)
        self.assertIsNone(store.clean_pc({**self.pc, "fp": ""}))
        self.assertIsNone(store.clean_pc({**self.pc, "port": 0}))

    def test_broken_file_is_kept(self):
        for raw in ("{half", "[]"):
            (self.folder / "settings.json").write_text(raw)
            one = store.Store(self.folder)
            one.load()
            self.assertEqual(one.pcs, [])
            self.assertEqual((self.folder / "settings.broken.json").read_text(), raw)


class MessageTests(unittest.TestCase):
    prefs = {**{name: default for name, (default, _a) in store.PREFS.items()}, "notify_paused": True, "notify_offline": True}

    def test_many_games_become_one_message(self):
        games = [{"kind": "game_finished", "name": f"G{i}"} for i in range(3)]
        self.assertEqual(service.messages(games, self.prefs), [{"kind": "games_finished", "count": 3}])
        self.assertEqual([m["name"] for m in service.messages(games[:2], self.prefs)], ["G0", "G1"])
        claimed = [{"kind": "free_claimed", "count": 2}, {"kind": "free_claimed", "count": 3}]
        self.assertEqual(service.messages(claimed, self.prefs), [{"kind": "free_claimed", "count": 5}])

    def test_switched_off_and_unknown(self):
        self.assertEqual(service.messages([{"kind": "playtime_started"}, {"kind": "new_thing"}], self.prefs), [])

    def test_every_event_of_the_pc_has_an_option(self):
        code = (ROOT / "src/steam_idle/remote_server.py").read_text(encoding="utf-8")
        feed = code[code.index("class EventFeed"):code.index("class RemoteBridge")]
        kinds = set(re.findall(r'emit\("(\w+)"', feed))
        self.assertTrue(kinds)
        self.assertLessEqual(kinds, set(service.NOTIFY))
        self.assertLessEqual(set(service.NOTIFY.values()), set(store.PREFS))

    def test_watch(self):
        watch = service.Watch()
        self.assertEqual(watch.feed({"seq": 5, "events": [{"kind": "x"}]}), [])       # old news
        self.assertEqual(watch.feed({"seq": 6, "events": [{"kind": "x"}]}), [{"kind": "x"}])
        on, off = ({"playtime": {"running": r, "paused": p}} for r, p in ((True, ""), (False, "")))
        own = {"playtime": {"running": True, "paused": "own_play"}}
        self.assertEqual(watch.state(on), [])
        self.assertEqual(watch.state(own), [{"kind": "paused", "reason": "own_play"}])
        self.assertEqual(watch.state(own), [])
        self.assertEqual(watch.state(on), [{"kind": "resumed"}])
        watch.state(own)
        self.assertEqual(watch.state(off), [])
        self.assertEqual(watch.reachable(False, 5, 100), [])
        self.assertEqual(watch.reachable(False, 5, 400), [{"kind": "offline"}])
        self.assertEqual(watch.reachable(False, 5, 900), [])
        self.assertEqual(watch.reachable(True, 5, 901), [{"kind": "online"}])


class PluginTests(WithServer):
    """main.py as Decky starts it, with a stand-in for the ``decky`` module."""

    def setUp(self):
        super().setUp()
        self.emitted = []

        async def emit(*args):
            self.emitted.append(args)
        fake = types.SimpleNamespace(DECKY_PLUGIN_SETTINGS_DIR=str(self.folder / "settings"), DECKY_PLUGIN_VERSION="4.3.5",
                                     emit=emit, logger=logging.getLogger("deck-test"))
        module = types.ModuleType("deck_main")
        module.__file__ = str(PLUGIN / "main.py")
        path = list(sys.path)
        self.addCleanup(sys.path.__setitem__, slice(None), path)
        with mock.patch.dict(sys.modules, {"decky": fake}):
            exec(compile((PLUGIN / "main.py").read_text(encoding="utf-8"), "main.py", "exec"), module.__dict__)
        self.plugin = module.Plugin()

    def paired(self):
        return self.plugin.pair("127.0.0.1", self.port, True, self.cert.fingerprint, CODE)

    def test_the_whole_way(self):
        async def way():
            p = self.plugin
            self.assertEqual((await p.get_state())["pcs"], [])
            look = await p.look(f"127.0.0.1:{self.port}")
            self.assertEqual((look["ok"], look["known"]), (True, False))
            state = await self.paired()
            pc = state["current"]
            self.assertTrue(pc)
            text = json.dumps(state)
            for hidden in (SECRET, CODE, self.cert.fingerprint):
                self.assertNotIn(hidden, text)
            self.assertEqual((await p.status(pc))["status"]["playtime"]["active"], 4)
            self.assertEqual((await p.action(pc, "playtime_stop"))["message"], "done")
            self.assertEqual((await p.action(pc, "free_start"))["error"], "refused")
            self.assertEqual((await p.action(pc, "delete_everything"))["error"], "refused")
            self.assertEqual(len((await p.games(pc, "playtime", "all", "", 0, 7))["items"]), 7)
            self.assertEqual((await p.set_prefs({"language": "ja"}))["prefs"]["language"], "ja")
            self.assertEqual((await p.reset_prefs())["prefs"]["language"], "auto")
            again = await self.paired()
            self.assertEqual([one["id"] for one in again["pcs"]], [pc])      # no second entry
            self.assertEqual((await p.remove(pc))["pcs"], [])
            self.assertEqual((await p.status(pc))["error"], "no_pc")
        asyncio.run(way())
        self.assertEqual([a for a, _b in self.bridge.actions], ["playtime_stop", "free_start"])

    def test_a_link_with_another_fingerprint(self):
        link = rs.remote_url("127.0.0.1", self.port, CODE, "ab" * 32, SECRET)
        self.assertEqual(asyncio.run(self.plugin.look(link))["error"], "cert_changed")

    def test_background_messages(self):
        async def way():
            await self.paired()
            svc = self.plugin.service
            svc.store.set_prefs({"notify_paused": True})
            pc = svc.store.pcs[0]
            self.server.feed.emit("game_finished", name="Old")
            self.assertEqual(await svc.check(pc), [])
            self.server.feed.emit("game_finished", name="Portal 2")
            self.bridge.paused = "schedule"
            self.assertEqual(await svc.check(pc), [{"kind": "paused", "reason": "schedule"},
                                                   {"kind": "game_finished", "name": "Portal 2"}])
            self.server.feed = rs.EventFeed()       # the program was restarted: counts from 1 again
            self.server.feed.emit("playtime_finished")
            self.assertEqual(await svc.check(pc), [{"kind": "playtime_finished"}])
            self.server.pair_secret = "z" * 40
            self.assertEqual(await svc.check(pc), [])
        asyncio.run(way())
        self.assertEqual([(e[0], e[3]) for e in self.emitted], [("sia_status", "")] * 3 + [("sia_status", "wrong_code")])

    def test_start_and_unload(self):
        async def way():
            await self.plugin._main()
            await asyncio.sleep(0.05)
            self.assertFalse(self.plugin.task.done())
            await self.plugin._unload()
            self.assertTrue(self.plugin.task.cancelled())
        asyncio.run(way())


class PackageTests(unittest.TestCase):
    def test_dist_was_built_from_these_sources(self):
        self.assertEqual(steam_deck.STAMP.read_text().strip(), steam_deck.source_hash(),
                         "run `npm ci && npm run build` in integrations/steam-deck")

    def test_zip_is_what_decky_expects(self):
        with tempfile.TemporaryDirectory() as folder:
            one = steam_deck.build(Path(folder) / "a", "4.3.5")
            two = steam_deck.build(Path(folder) / "b", "4.3.5")
            self.assertEqual(one.name, "SteamIdleAutomation-v4.3.5-Steam-Deck.zip")
            self.assertEqual(one.read_bytes(), two.read_bytes())
            with zipfile.ZipFile(one) as z:
                names = z.namelist()
                self.assertEqual({n.split("/")[0] for n in names}, {steam_deck.FOLDER})
                self.assertEqual([n for n in names if n.endswith("/plugin.json") and n.count("/") == 1],
                                 [f"{steam_deck.FOLDER}/plugin.json"])
                for need in ("main.py", "dist/index.js", "LICENSE", "README.md", "py_modules/sia_deck/remote.py"):
                    self.assertIn(f"{steam_deck.FOLDER}/{need}", names)
                self.assertEqual(json.loads(z.read(f"{steam_deck.FOLDER}/package.json"))["version"], "4.3.5")
        self.assertNotIn("root", json.loads((PLUGIN / "plugin.json").read_text())["flags"])

    def test_only_modules_that_decky_brings_along(self):
        """Decky Loader is a frozen program: other standard modules may be missing there."""
        allowed = {"__future__", "asyncio", "base64", "decky", "hashlib", "hmac", "http", "json", "os", "pathlib", "re",
                   "sia_deck", "socket", "ssl", "sys", "threading", "time", "typing", "urllib", "uuid"}
        for file in [PLUGIN / "main.py", *(PLUGIN / "py_modules").rglob("*.py")]:
            for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
                names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                    [node.module] if isinstance(node, ast.ImportFrom) and not node.level else []
                for name in names:
                    self.assertIn(name.split(".")[0], allowed, file.name)


class TextTests(unittest.TestCase):
    def test_all_languages_have_all_texts(self):
        self.assertEqual(set(TEXTS), set(store.LANGUAGES) - {"auto"})
        for lang, table in TEXTS.items():
            self.assertEqual(set(table), set(TEXTS["en"]), lang)
            for key, text in table.items():
                self.assertTrue(text.strip(), (lang, key))
                self.assertEqual(sorted(re.findall(r"\{\w+\}", text)), sorted(re.findall(r"\{\w+\}", TEXTS["en"][key])),
                                 (lang, key))

    def test_the_way_on_the_pc_is_named_as_there(self):
        """The welcome text names the group with the same words as the PC program."""
        from steam_idle import i18n
        for lang, table in TEXTS.items():
            title = i18n.TEXTS.get(lang, {}).get("remote_group")
            self.assertTrue(title, lang)
            if title:
                name = re.split(r"[(（]", title.replace("📱", ""))[0].strip()
                self.assertIn(name, table["welcome"], lang)

    def test_options_are_the_same_on_both_sides(self):
        code = (PLUGIN / "src/backend.ts").read_text(encoding="utf-8")
        block = code[code.index("export type Prefs"):code.index("export type Pc ")]
        self.assertEqual(set(re.findall(r"^\s+(\w+):", block, re.M)), set(store.PREFS))


if __name__ == "__main__":
    unittest.main()
