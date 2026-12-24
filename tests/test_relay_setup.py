"""Setting up the letter box in the user's Cloudflare account, against a stand-in; and the Tailscale check."""
from __future__ import annotations

import contextlib
import email
import email.policy
import io
import json
import re
import shutil
import sys
import tempfile
import time
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from unittest import mock

from steam_idle import relay_setup as rs, remote_relay as rr

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "packaging"))
import relay_l10n  # noqa: E402

TOKEN = "cfut_" + "a1B2" * 12


def tr(key: str, **values) -> str:
    return " ".join([key, *(str(v) for v in values.values() if v != "")])


class FakeCloudflare(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.accounts = [{"id": "acc1", "name": "me"}]
        self.scripts: dict[str, dict] = {}
        self.subdomain, self.taken = "", 0
        self.uploads: list[tuple[dict, str]] = []
        self.calls: list[str] = []
        self.refuse: tuple[int, int, str] | None = None
        self.base = f"http://127.0.0.1:{self.server_port}/client/v4"
        Thread(target=self.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()


class _Handler(BaseHTTPRequestHandler):
    server: FakeCloudflare

    def log_message(self, *_args) -> None:
        pass

    def _say(self, result, status=200, code=0, message="") -> None:
        data = json.dumps({"success": status < 300, "result": result,
                           "errors": [{"code": code, "message": message}] if code else []}).encode()
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _any(self) -> None:
        cf = self.server
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        path = self.path.removeprefix("/client/v4").split("?")[0]
        cf.calls.append(f"{self.command} {path}")
        if self.headers["Authorization"] != "Bearer " + TOKEN:
            return self._say(None, 401, 1000, "Invalid API Token")
        if cf.refuse:
            status, code, message = cf.refuse
            return self._say(None, status, code, message)
        if path == "/accounts":
            return self._say(cf.accounts)
        rest = path.split("/workers", 1)[1]
        if rest == "/scripts":
            return self._say(list(cf.scripts.values()))
        if rest == "/subdomain":
            if self.command == "PUT":
                if cf.taken:
                    cf.taken -= 1
                    return self._say(None, 409, 10036, "Subdomain is unavailable")
                cf.subdomain = json.loads(body)["subdomain"]
            return self._say({"subdomain": cf.subdomain}) if cf.subdomain else self._say(None, 404, 10007, "none")
        name = rest.split("/")[2]
        if rest.endswith("/subdomain"):
            cf.scripts[name]["open"] = json.loads(body)["enabled"]
            return self._say({})
        mail = email.message_from_bytes(b"Content-Type: " + self.headers["Content-Type"].encode() + b"\r\n\r\n" + body,
                                        policy=email.policy.HTTP)
        parts = {p.get_param("name", header="content-disposition"): p for p in mail.iter_parts()}
        meta = json.loads(parts["metadata"].get_payload(decode=True))
        cf.uploads.append((meta, parts[meta["main_module"]].get_payload(decode=True).decode("utf-8")))
        cf.scripts[name] = {"id": name, "migration_tag": "v1"}
        return self._say({"id": name})

    do_GET = do_PUT = do_POST = _any


class SetupTest(unittest.TestCase):
    def setUp(self):
        self.cf = FakeCloudflare()
        self.addCleanup(self.cf.server_close)
        self.addCleanup(self.cf.shutdown)

    def set_up(self, token=TOKEN, old="", keep=("", ""), ready=lambda _u, _a: True, **kw):
        return rs.set_up(token, old, keep, base=self.cf.base, ready=ready, sleep=lambda _s: None, **kw)

    def failed(self, *args, **kw) -> str:
        with self.assertRaises(rs.SetupError) as caught:
            self.set_up(*args, **kw)
        return caught.exception.code

    def test_first_time(self):
        self.cf.taken = 1
        steps = []
        got = self.set_up(f"  Bearer {TOKEN}\n", step=steps.append)
        self.assertEqual(steps, [1, 2, 3])
        self.assertEqual(rr.options_from(got) | got, rr.options_from(got))      # everything is usable as it is
        self.assertRegex(got["remote_relay_url"], r"^https://steam-idle-relay-[a-z0-9]{5}\.sia-[a-z0-9]{8}\.workers\.dev$")
        meta, source = self.cf.uploads[0]
        self.assertEqual(source, rs.worker_source())
        self.assertEqual(meta["migrations"], {"new_tag": "v1", "new_sqlite_classes": ["RelayBox"]})
        self.assertIn("export class RelayBox", source)
        secrets = {b["name"]: b["text"] for b in meta["bindings"] if b["type"] == "secret_text"}
        self.assertEqual(secrets, {"ACCESS_PC": got["remote_relay_access"], "ACCESS": rr.phone_access(got["remote_relay_access"])})
        self.assertNotIn(got["remote_relay_key"], json.dumps(meta) + source)    # Cloudflare never gets it
        self.assertTrue(next(iter(self.cf.scripts.values()))["open"])

    def test_again_replaces_the_same_box(self):
        first = self.set_up()
        self.cf.accounts.insert(0, {"id": "acc0"})
        second = self.set_up(old=first["remote_relay_url"])
        self.assertEqual(second["remote_relay_url"], first["remote_relay_url"])
        self.assertNotEqual(second["remote_relay_access"], first["remote_relay_access"])
        self.assertNotIn("migrations", self.cf.uploads[1][0])
        self.assertEqual([m.get("keep_bindings") for m, _ in self.cf.uploads], [None, ["secret_text"]])
        self.assertEqual(len(self.cf.scripts), 1)
        keys = second["remote_relay_access"], second["remote_relay_key"]        # only a new program: phones stay
        self.assertEqual(self.set_up(old=first["remote_relay_url"], keep=keys), second)
        self.assertNotEqual(self.set_up(keep=keys)["remote_relay_key"], keys[1])  # another box, other keys

    def test_what_can_go_wrong(self):
        self.assertEqual(self.failed("short"), "token")
        self.assertEqual(self.cf.calls, [])
        self.assertEqual(self.failed("x" * 40), "token")
        self.cf.refuse = (403, 10000, "Authentication error")
        self.assertEqual(self.failed(), "rights")
        self.cf.refuse = (500, 1, "oops")
        self.assertEqual(self.failed(), "net")
        self.cf.refuse, accounts, self.cf.accounts = None, self.cf.accounts, []
        self.assertEqual(self.failed(), "account")
        self.cf.accounts = accounts
        self.assertEqual(self.failed(ready=lambda _u, _a: False), "slow")

    def test_page_of_the_token(self):
        ask = urllib.parse.parse_qs(urllib.parse.urlsplit(rs.token_url()).query)
        self.assertEqual([r["key"] for r in json.loads(ask["permissionGroupKeys"][0])], ["workers_scripts", "account_settings"])

    def test_thread_never_shows_the_token(self):
        stored = []
        setup = rs.Setup(lambda: tr, stored.append, lambda *a, **k: self.set_up(*a, **k))
        for token, text in ((TOKEN, "rl_done"), ("y" * 40, "rl_setup_token")):
            setup.start(token, "")
            end = time.monotonic() + 5
            while setup.running and time.monotonic() < end:
                time.sleep(0.01)
            self.assertTrue(setup.text.startswith(text), setup.text)
            self.assertNotIn(token, setup.text)
        self.assertEqual((len(stored), setup.failed), (1, True))
        self.assertNotIn(TOKEN, json.dumps(stored))

    def test_worker_travels_with_the_program(self):
        root = Path(rs.__file__).resolve().parents[2]
        self.assertIn("relay_worker.js", (root / "packaging" / "build.py").read_text(encoding="utf-8"))
        version = re.search(r"const VERSION = (\d+);", rs.worker_source())
        self.assertEqual(int(version[1]), rr.RELAY_VERSION)


class TailscaleTest(unittest.TestCase):
    ME = {"BackendState": "Running", "Self": {"TailscaleIPs": ["100.87.1.2", "fd7a::1"]}}

    def check(self, status, *, program="ts", home=rr.Home(8765, "s", Path("x")), reach=True):
        return rs.check_tailscale(tr, home, program=lambda: program, status=lambda _p: status, reach=lambda _i, _h: reach)

    def test_every_answer(self):
        self.assertEqual(self.check({}, program=""), [(False, "rl_ts_missing")])
        self.assertEqual(self.check({"BackendState": "NeedsLogin"}), [(False, "rl_ts_off")])
        self.assertEqual([k.split()[0] for _ok, k in self.check(self.ME, reach=False)], ["rl_ts_on", "rl_ts_no_server", "rl_ts_no_phone"])
        self.assertIn((False, "rl_state_home"), self.check(self.ME, home=None))
        phone = {"HostName": "iPhone", "OS": "iOS", "Online": False, "LastSeen": "2026-12-21T12:00:00.5Z"}
        peers = {"a": phone, "b": {"HostName": "nas", "OS": "linux"}}
        rows = self.check(self.ME | {"Peer": peers})
        self.assertEqual((rows[-1][0], rows[-1][1][:33]), (False, "rl_ts_phone_off iPhone 2026-12-21"))
        phone["Online"] = True
        rows = self.check(self.ME | {"Peer": peers})
        self.assertTrue(all(ok for ok, _ in rows))
        self.assertEqual(rows[-1][1], "rl_ts_scan 100.87.1.2")

    def test_a_program_that_answers_nonsense(self):
        with mock.patch.object(rs.subprocess, "run", return_value=mock.Mock(stdout=b"no json")):
            self.assertEqual(rs.check_tailscale(tr, None, program=lambda: "ts"), [(False, "rl_ts_off")])


class GeneratedFilesTest(unittest.TestCase):
    """The Flutter program and the phone apps carry the same letter box and the same texts."""

    def test_they_are_current(self):
        with tempfile.TemporaryDirectory() as tmp:
            core, phone = Path(tmp, "core"), Path(tmp, "strings")
            shutil.copytree(relay_l10n.PHONE, phone)
            core.mkdir()
            for path in relay_l10n.CORE.glob("l10n_*.dart"):
                shutil.copy(path, core)
            with mock.patch.multiple(relay_l10n, CORE=core, PHONE=phone, WORKER=core / "relay_worker.dart"), \
                    contextlib.redirect_stdout(io.StringIO()):
                relay_l10n.desktop()
                relay_l10n.phone()
            for made, there in ((core, relay_l10n.CORE), (phone, relay_l10n.PHONE)):
                for path in made.iterdir():
                    self.assertEqual(path.read_text(encoding="utf-8"), (there / path.name).read_text(encoding="utf-8"),
                                     f"{path.name}: run python packaging/relay_l10n.py")


if __name__ == "__main__":
    unittest.main()
