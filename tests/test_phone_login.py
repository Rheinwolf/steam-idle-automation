"""Steam sign-in handed to the phone (v2.0.3): Steam's messages, the kept login, what the phone may see. Never the real Steam."""
from __future__ import annotations

import base64
import json
import re
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from steam_idle import config as cfg, i18n, phone_login as pl, qr_login as qr, remote_server, secret_box
from steam_idle import steam_login

texts = i18n.area("phone_login")

ME, OTHER = 76561198000000001, 76561198000000002
URL, URL2 = "https://s.team/q/1/111", "https://s.team/q/1/222"


def token(steamid: int = ME, exp: float = 4_000_000_000, note: str = "") -> str:
    body = base64.urlsafe_b64encode(json.dumps({"sub": str(steamid), "exp": exp, "n": note}).encode()).decode().rstrip("=")
    return f"h.{body}.sig"


class FakeSteam:
    """Answers like Steam; ``polls`` = what the phone has done by each poll."""

    def __init__(self, polls=(), who: int = ME) -> None:
        self.polls, self.who, self.calls = list(polls), who, []
        self.login_error, self.fresh = 0, ""

    def __call__(self, url: str, form: dict, headers: dict) -> qr.HttpReply:
        self.calls.append((url, form))
        if "BeginAuthSessionViaQR" in url:
            body = (qr.pb_uint(1, 2**63 + 5) + qr.pb_bytes(2, URL.encode()) + qr.pb_bytes(3, b"req")
                    + b"\x25" + b"\x00\x00\x80\x3f")          # field 4, float 1.0
            return qr.HttpReply(200, {"x-eresult": "1"}, [], body)
        if "PollAuthSessionStatus" in url:
            step = self.polls.pop(0) if self.polls else {}
            if isinstance(step, Exception):
                raise step
            if "eresult" in step:
                return qr.HttpReply(200, {"x-eresult": str(step["eresult"])}, [], b"")
            body = b""
            if "url" in step:
                body += qr.pb_uint(1, 77) + qr.pb_bytes(2, step["url"].encode())
            if step.get("token"):
                body += qr.pb_bytes(3, step["token"].encode())
            if step.get("scanned"):
                body += qr.pb_uint(5, 1)
            return qr.HttpReply(200, {"x-eresult": "1"}, [], body)
        if url == qr.FINALIZE_URL:
            if self.login_error:
                return qr.HttpReply(200, {}, [], json.dumps({"error": self.login_error}).encode())
            sites = [{"url": f"https://{h}/login/settoken", "params": {"nonce": "n", "auth": "a"}}
                     for h in ("evil.example", qr.STORE_HOST, qr.COMMUNITY_HOST)]
            cookies = [f"steamRefresh_steam={self.who}%7C%7C{self.fresh}; Path=/"] if self.fresh else []
            return qr.HttpReply(200, {}, cookies, json.dumps({"transfer_info": sites}).encode())
        host = url.split("/")[2]
        return qr.HttpReply(200, {}, [f"steamLoginSecure={self.who}%7C%7C{host}.x.y; Secure"], b"")


def good(_session):
    return True, "Tester"


class Quick(threading.Event):
    """Does not wait between two polls."""

    def wait(self, timeout=None):  # noqa: D102
        return self.is_set()


class SteamTests(unittest.TestCase):
    def run_login(self, polls, **kw):
        steam, events = FakeSteam(polls, kw.pop("who", ME)), []
        res = qr.run_qr_login("PC", stop_event=Quick(), on_event=events.append, post=steam, verify_fn=good, **kw)
        return res, events, steam

    def test_approved(self) -> None:
        res, events, steam = self.run_login([{}, {"url": URL2}, {"scanned": True}, {"token": token()}], steam_id=lambda: str(ME))
        self.assertTrue(res.ok)
        self.assertEqual([(e.phase, e.url) for e in events], [("code", URL), ("code", URL2), ("scanned", ""), ("finishing", "")])
        self.assertIn(qr.STORE_HOST, res.steam_login_secure)
        self.assertIn(qr.COMMUNITY_HOST, res.community_secure)
        self.assertEqual((res.steamid, res.account_name, len(res.sessionid)), (ME, "Tester", 24))
        self.assertFalse([u for u, _f in steam.calls if "evil" in u], "the login went to a foreign address")

    def test_ends(self) -> None:
        for polls, reason in (([{"eresult": 9}], "expired"), ([{"eresult": 84}], "rate_limited"),
                              ([{"url": "https://evil.example/q/1/2"}], "protocol"),
                              ([qr.QrLoginError("network")] * 12, "network"), ([{"token": token(OTHER)}], "account")):
            res, _events, steam = self.run_login(polls, steam_id=lambda: str(ME))
            self.assertEqual((res.ok, res.reason), (False, reason))
            self.assertFalse([u for u, _f in steam.calls if "finalizelogin" in u])

    def test_time_runs_out(self) -> None:
        ticks = iter(range(0, 10_000, 50))
        res, *_ = self.run_login([], clock=lambda: next(ticks), timeout_minutes=2)
        self.assertEqual(res.reason, "timeout")

    def test_short_outage(self) -> None:
        res, events, _ = self.run_login([qr.QrLoginError("network"), {}, {"token": token()}])
        self.assertTrue(res.ok)
        self.assertEqual([e.phase for e in events], ["code", "offline", "code", "finishing"])

    def test_nothing_secret_in_texts(self) -> None:
        res, events, _ = self.run_login([{"token": token(note="topsecret")}])
        for shown in (repr(res), repr(events)):
            for secret in (res.refresh_token, res.steam_login_secure, res.sessionid, URL):
                self.assertNotIn(secret, shown)

    def test_broken_messages(self) -> None:
        for raw in (b"\x08", b"\x12\x7fab", b"\x0b", b"\xff" * 12):
            with self.assertRaises(ValueError):
                qr.pb_decode(raw)
        self.assertEqual(qr.pb_decode(qr.pb_uint(1, 2**64 - 1)), {1: 2**64 - 1})


class KeptLoginTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "steam_login_profile"

    def test_sealed_and_renewed(self) -> None:
        old, new = token(), token(exp=4_100_000_000)
        self.assertTrue(qr.save_token(self.dir, old))
        files = list(self.dir.iterdir())
        self.assertEqual([f.name for f in files], [qr.TOKEN_FILE])
        self.assertNotIn(old.split(".")[1], files[0].read_text())
        self.assertIn(secret_box.PREFIX, files[0].read_text())
        steam = FakeSteam()
        steam.fresh = new
        res = qr.renew_saved(self.dir, f"{ME}%7C%7Cx", post=steam, verify_fn=good)
        self.assertTrue(res.ok)
        self.assertEqual(qr.load_token(self.dir), new)

    def test_other_account_and_dead_login(self) -> None:
        qr.save_token(self.dir, token())
        self.assertIsNone(qr.renew_saved(self.dir, f"{OTHER}%7C%7Cx", post=FakeSteam(), verify_fn=good))
        steam = FakeSteam([qr.QrLoginError("network")])
        with mock.patch.object(qr, "_finish", side_effect=qr.QrLoginError("network")):
            self.assertEqual(qr.renew_saved(self.dir, post=steam, verify_fn=good).reason, "network")
        self.assertTrue(qr.load_token(self.dir), "an outage must not cost the login")
        steam.login_error = 15
        self.assertEqual(qr.renew_saved(self.dir, post=steam, verify_fn=good).reason, "denied")
        self.assertEqual(qr.load_token(self.dir), "")
        self.assertIsNone(qr.renew_saved(self.dir))

    def test_signing_in_by_hand_with_another_account(self) -> None:
        qr.save_token(self.dir, token())
        qr.drop_other_token(self.dir, f"{ME}%7C%7Cx")
        self.assertTrue(qr.load_token(self.dir))
        qr.drop_other_token(self.dir, f"{OTHER}%7C%7Cx")
        self.assertFalse(qr.load_token(self.dir))

    def test_no_key_no_file(self) -> None:
        with mock.patch.object(secret_box, "seal", lambda x: x):
            self.assertFalse(qr.save_token(self.dir, token()))
        self.assertFalse(self.dir.exists())

    def test_quiet_renewal_without_a_browser(self) -> None:
        qr.save_token(self.dir, token())
        fine = qr.QrLoginResult(ok=True, sessionid="s", steam_login_secure=f"{ME}%7C%7Cnew", refresh_token=token())
        with mock.patch.object(qr, "renew_with_refresh_token", return_value=fine), \
                mock.patch.object(steam_login, "capture_steam_login") as browser:
            self.assertTrue(steam_login.refresh_steam_cookies_headless(self.dir).ok)
            browser.assert_not_called()
        dead = qr.QrLoginResult(ok=False, reason="network")
        with mock.patch.object(qr, "renew_with_refresh_token", return_value=dead), \
                mock.patch.object(steam_login, "capture_steam_login") as browser:
            self.assertFalse(steam_login.refresh_steam_cookies_headless(self.dir).ok)
            browser.assert_not_called()


class Rig:
    def __init__(self, folder: Path) -> None:
        self.s = cfg.Settings(phone_login_name="Desk", steam_id=str(ME))
        self.log: list[str] = []
        self.told: list[tuple] = []
        self.taken: list[tuple] = []
        self.warned: list[tuple] = []
        self.shown: list[bool] = []
        self.wait = self.block = False
        self.go = threading.Event()
        self.result = qr.QrLoginResult(ok=True, sessionid="sid", steam_login_secure=f"{ME}%7C%7Cx",
                                       account_name="Tester", refresh_token=token())
        self.login = pl.PhoneLogin(lambda: self.s, lambda: i18n.Translator("en"), lambda *a: self.taken.append(a),
                                   folder=lambda: folder, log=self.log.append, tell=lambda *a: self.told.append(a),
                                   waiting=lambda: self.wait, blocked=lambda: self.block, login=self.steam,
                                   warn=lambda *note: self.warned.append(note), show=self.shown.append)

    def steam(self, name, *, stop_event, on_event, **_kw):
        on_event(qr.QrEvent(qr.PHASE_CODE, URL))
        self.on_event = on_event
        self.go.wait(5)
        return qr.QrLoginResult(ok=False, reason="cancelled", cancelled=True) if stop_event.is_set() else self.result

    def until(self, state: str) -> dict:
        end = time.monotonic() + 5
        while time.monotonic() < end:
            if self.login.answer(True)["state"] == state:
                return self.login.answer(True)
            time.sleep(0.005)
        raise AssertionError(self.login.answer(True))


class PhoneTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name) / "p"
        self.rig = Rig(self.dir)
        self.addCleanup(lambda: self.rig.login.thread and self.rig.login.thread.join(10))     # after go.set, before the folder goes
        self.addCleanup(self.rig.go.set)
        self.addCleanup(steam_login.set_renewable, None)

    def test_one_tap(self) -> None:
        r = self.rig
        self.assertEqual(r.login.state(), "none")
        self.assertTrue(r.login.action(pl.START, True)["ok"])
        got = r.until("code")
        self.assertEqual((got["url"], got["device"], got["login"]), (URL, "Desk", "running"))
        self.assertGreater(got["seconds_left"], 200)
        self.assertEqual(r.login.answer(False)["url"], "", "the address left over an open line")
        thread = r.login.thread
        self.assertTrue(r.login.action(pl.START, True)["ok"])
        self.assertIs(r.login.thread, thread, "a second tap keeps the running sign-in")
        r.on_event(qr.QrEvent(qr.PHASE_SCANNED))
        self.assertEqual(r.login.answer(True)["url"], URL)
        r.go.set()
        got = r.until("done")
        self.assertEqual((got["url"], r.taken), ("", [("sid", f"{ME}%7C%7Cx", "Tester")]))
        self.assertEqual(qr.load_token(self.dir), token())
        self.assertNotIn("s.team", " ".join(r.log))

    def test_refusals(self) -> None:
        r = self.rig
        self.assertFalse(r.login.action(pl.START, False)["ok"])
        r.block = True
        self.assertFalse(r.login.action(pl.START, True)["ok"])
        r.s.phone_login = False
        self.assertFalse(r.login.action(pl.START, True)["ok"])
        self.assertEqual(r.login.state(), "off")
        self.assertIsNone(r.login.thread)
        self.assertIsNone(r.login.action("push_on", True))

    def test_cancel_and_start_again(self) -> None:
        r = self.rig
        r.login.action(pl.START, True)
        r.until("code")
        first = r.login.thread
        r.login.action(pl.CANCEL, True)
        self.assertEqual(r.login.answer(True)["state"], "idle")
        r.login.action(pl.START, True)
        r.until("code")
        r.go.set()
        first.join(5)
        r.until("done")
        self.assertEqual(len(r.taken), 1)

    def test_account_switch_in_between(self) -> None:
        r = self.rig
        r.login.action(pl.START, True)
        r.until("code")
        r.block = True
        r.go.set()
        r.login.thread.join(5)
        self.assertEqual((r.taken, r.login.answer(True)["state"]), ([], "idle"))
        self.assertFalse(self.dir.exists())

    def test_failure_has_a_text(self) -> None:
        r = self.rig
        for reason in ("network", "denied", "expired", "timeout", "rate_limited", "protocol", "verify", "account", "?"):
            r.result = qr.QrLoginResult(ok=False, reason=reason)
            r.go.set()
            r.login.action(pl.START, True)
            r.login.thread.join(5)
            got = r.until("failed")
            self.assertGreater(len(got["text"]), 20)
            self.assertNotIn("pl_", got["text"])

    def test_options(self) -> None:
        r = self.rig
        r.s.phone_login_keep = False
        qr.save_token(self.dir, token())
        r.login.options_changed()
        self.assertEqual(qr.load_token(self.dir), "")
        r.go.set()
        r.login.action(pl.START, True)
        r.until("done")
        self.assertEqual(qr.load_token(self.dir), "")
        r.login.needed()
        self.assertEqual(len(r.told), 1)
        self.assertNotIn("http", " ".join(r.told[0]))
        r.s.phone_login_notify = False
        r.login.needed()
        self.assertEqual(len(r.told), 1)

    def test_code_on_the_screen_of_the_pc(self) -> None:
        """v3.7.3: Steam only takes a code scanned from a screen."""
        r = self.rig
        self.assertIsNone(r.login.view())
        r.login.action(pl.START, True)
        self.assertTrue(r.until("code")["screen"])
        self.assertEqual(r.login.view()[:3], ("code", URL, "Desk"))
        self.assertEqual(r.shown, [True])
        r.s.phone_login_screen = False              # switched off meanwhile: the window goes, the sign-in stays
        r.login.options_changed()
        self.assertEqual((r.shown, r.login.view(), r.login.answer(True)["screen"], r.login.busy), ([True, False], None, False, True))
        r.s.phone_login_screen = True
        r.login.action(pl.CANCEL, True)
        self.assertEqual((r.shown[-1], r.login.view()), (False, None))
        self.assertFalse([x for x in r.shown if not isinstance(x, bool)], "the address must not travel with a signal")

    def test_a_pc_without_a_screen_leaves_it_to_the_phone(self) -> None:
        self.rig.login._show = None
        self.rig.login.action(pl.START, True)
        self.assertFalse(self.rig.until("code")["screen"])
        self.assertIsNone(self.rig.login.view())
        self.rig.login.action(pl.CANCEL, True)

    def test_end_of_a_login_that_cannot_renew_itself(self) -> None:
        r = self.rig
        r.s.free_sessionid, r.s.free_steam_login_secure = "x", f"{ME}%7C%7C{token()}"
        self.assertEqual(r.login.ends(), 0, "nobody has looked yet")
        steam_login.set_renewable(False)
        self.assertEqual(r.login.ends(), 4_000_000_000)
        r.login.ends_soon(5)
        self.assertEqual((len(r.warned), len(r.told)), (1, 1))
        self.assertIn("5", r.warned[0][1])
        r.s.phone_login_notify = False
        r.login.ends_soon(5)
        r.s.phone_login_warn = False
        r.login.ends_soon(5)
        self.assertEqual((len(r.warned), len(r.told)), (2, 1))
        r.go.set()
        r.login.action(pl.START, True)
        r.until("done")
        self.assertIs(steam_login.renewable, True)
        self.assertEqual(r.login.ends(), 0)

    def test_state(self) -> None:
        r = self.rig
        r.s.free_sessionid, r.s.free_steam_login_secure = "x", f"{ME}%7C%7C{token()}"
        self.assertEqual(r.login.state(), "ok")
        r.wait = True
        self.assertEqual(r.login.state(), "needed")
        r.wait, r.s.free_steam_login_secure = False, f"{ME}%7C%7C{token(exp=5)}"
        self.assertEqual(r.login.state(), "none")

    def test_texts(self) -> None:
        for lang in texts.LANGS:
            for key in texts.KEYS:
                self.assertTrue(texts.TEXTS[lang][key].strip())
                self.assertEqual(sorted(re.findall(r"{\w+}", texts.TEXTS[lang][key])), sorted(re.findall(r"{\w+}", texts.TEXTS["en"][key])))


class ServerTests(unittest.TestCase):
    """Over the real little web server, the open and the encrypted line."""

    def test_answer_and_action(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            rig = Rig(Path(folder))
            bridge = SimpleNamespace(remote_status=lambda: {}, remote_steam_login=rig.login.answer,
                                     remote_action=lambda a, b: rig.login.action(a, b.get("encrypted") is True))
            server = remote_server.RemoteServer(bridge, version="2.0.3")
            server.start(0, "ABCD2345", host="127.0.0.1")
            try:
                def ask(path: str, body=None):
                    req = urllib.request.Request(f"http://127.0.0.1:{server.port}/api/v1/{path}",
                                                 data=json.dumps(body).encode() if body else None,
                                                 headers={"Authorization": "Bearer ABCD2345"})
                    try:
                        with urllib.request.urlopen(req, timeout=5) as answer:
                            return json.loads(answer.read())
                    except urllib.error.HTTPError as exc:
                        with exc:
                            return json.loads(exc.read())

                self.assertIn("steam_login", ask("ping")["capabilities"])
                self.assertEqual(ask("steam_login")["state"], "idle")
                lie = ask("action", {"action": pl.START, "encrypted": True})
                self.assertFalse(lie["ok"], "the phone cannot claim an encrypted line")
                with mock.patch.object(type(server), "encrypted", True):
                    self.assertTrue(ask("action", {"action": pl.START})["ok"])
                    rig.until("code")
                    self.assertEqual(ask("steam_login")["url"], URL)
                self.assertEqual(ask("steam_login")["url"], "")
            finally:
                rig.go.set()
                server.stop()
                rig.login.thread.join(10)       # it still writes into the folder that goes away now


if __name__ == "__main__":
    unittest.main()
