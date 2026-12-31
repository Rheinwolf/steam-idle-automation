"""News to Discord, Telegram, Home Assistant and an own address, against a receiver on this computer.

Nothing here reaches the real services: every request is turned round to a small server on 127.0.0.1.
"""
from __future__ import annotations

import contextlib
import io
import json
import ssl
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from unittest import mock
from urllib.parse import urlsplit

from steam_idle import cli, config as cfg, debug_log, outlets as out, secret_box
from steam_idle.i18n import Translator

HOOK = "https://discord.com/api/webhooks/123456789/abcDEF_ghi-jkl"
BOT = "123456789:AAabcdefghijklmnopqrstuvwxyz012345"
CHAT = "-1001234567890"
HA_TOKEN = "ha.long-lived_token.1234567890"
WEB_TOKEN = "web-token-0987654321"
FULL = {"out_discord_url": HOOK, "out_telegram_token": BOT, "out_telegram_chat": CHAT, "out_home_url": "http://homeassistant.local:8123",
        "out_home_token": HA_TOKEN, "out_home_hook": "my_hook-1", "out_web_url": "https://n8n.example.org/hook?key=s3cret",
        "out_web_token": WEB_TOKEN}
TR = Translator("en")
REAL_TEST = out.send_test


class Receiver:
    """Plays all four services and keeps what arrives."""

    def __init__(self, test: unittest.TestCase) -> None:
        self.got: list[SimpleNamespace] = []
        self.answers: dict[str, list[tuple[int, dict, bytes]]] = {}
        self.hold: dict[str, threading.Event] = {}
        receiver = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:
                body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                host = self.headers["X-Was"]
                receiver.got.append(SimpleNamespace(host=host, path=self.path, headers=self.headers, body=body))
                if host in receiver.hold:
                    receiver.hold[host].wait(20)
                waiting = receiver.answers.get(host)
                code, headers, raw = waiting.pop(0) if waiting else (200, {}, b"{}")
                self.send_response(code)
                for key, value in headers.items():
                    self.send_header(key, value)
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                try:
                    self.wfile.write(raw)
                except OSError:
                    pass

            def log_message(self, *_args) -> None:
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.server.daemon_threads = True
        thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        thread.start()

        def stop() -> None:
            for event in self.hold.values():
                event.set()
            self.server.shutdown()
            self.server.server_close()
            thread.join(5)
        test.addCleanup(stop)

    def open(self, request: urllib.request.Request, timeout: float) -> bytes:
        url = urlsplit(request.full_url)
        there = f"http://127.0.0.1:{self.server.server_port}{url.path}" + (f"?{url.query}" if url.query else "")
        turned = urllib.request.Request(there, data=request.data, method=request.get_method(),
                                        headers={**dict(request.header_items()), "X-Was": url.hostname})
        return out._open(turned, timeout)

    def of(self, host: str) -> list[SimpleNamespace]:
        return [x for x in self.got if x.host == host]


def until(what, seconds: float = 30.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if what():
            return True
        time.sleep(0.01)
    return bool(what())


def options(**more) -> dict:
    return out.options_from({**FULL, **more})


def letter(kind: str = "finished", text: str = "Portal 2: done", title: str = "") -> out.Letter:
    return out.Letter(kind, title, text, time.mktime((2026, 12, 25, 12, 0, 0, 0, 0, -1)))


def body(target: str, o: dict, x: out.Letter | None = None) -> dict:
    return json.loads(out.make(target, o, x or letter()).body)


class OptionsTest(unittest.TestCase):
    def test_everything_is_off_at_first(self):
        o = out.options_from(cfg.Settings())
        self.assertFalse(any(o[f"out_{t}_on"] or out.ready(t, o) for t in out.TARGETS))
        self.assertEqual(o, out.options_from({}))
        for key, value in o.items():
            self.assertEqual(getattr(cfg.Settings(), key), value, key)

    def test_nonsense_becomes_the_default(self):
        o = out.options_from({"out_discord_on": "yes", "out_day_max": "x", "out_quiet_from": 99, "out_home_way": "smoke",
                              "out_web_form": None, "out_discord_tell": "game", "out_web_tell": ["game", "nope"],
                              "out_home_alive": float("inf")})
        self.assertEqual((o["out_discord_on"], o["out_day_max"], o["out_quiet_from"], o["out_home_way"], o["out_web_form"],
                          o["out_home_alive"]), (False, 200, 23, "panel", "json", 0))
        self.assertEqual((o["out_discord_tell"], o["out_web_tell"]), (list(out.DEFAULT_KINDS), ["game"]))

    def test_only_a_real_discord_webhook(self):
        self.assertEqual(out.clean_discord(f" {HOOK}/ "), HOOK)
        self.assertEqual(out.clean_discord(HOOK + "?wait=true&thread_id=42"), HOOK + "?thread_id=42")
        for bad in ("", None, HOOK.replace("https", "http"), HOOK.replace("discord.com", "discord.com.evil.example"),
                    HOOK.replace("discord.com", "me@discord.com"), "https://discord.com/channels/1/2", HOOK + "/../../x"):
            self.assertEqual(out.clean_discord(bad), "", bad)

    def test_a_token_leaves_the_house_only_encrypted(self):
        for good, now in (("homeassistant.local:8123", "http://homeassistant.local:8123"), ("192.168.1.5:8123", "http://192.168.1.5:8123"),
                          ("ha.example.org", "https://ha.example.org"), ("https://ha.example.org/", "https://ha.example.org"),
                          ("http://100.101.102.103:8123", "http://100.101.102.103:8123")):
            self.assertEqual(out.clean_home(good), now)
        for bad in ("http://ha.example.org", "http://8.8.8.8:8123", "ftp://192.168.1.5", ""):
            self.assertEqual(out.clean_home(bad), "", bad)
        self.assertEqual(out.clean_web("http://192.168.1.5:1880/in"), "http://192.168.1.5:1880/in")
        for bad in ("http://example.org/x", "https://a b", "https://me:pw@example.org", "https://x:0/", "https://x:99999/", "ftp://example.org/x"):
            self.assertEqual(out.clean_web(bad), "", bad)

    def test_small_fields(self):
        self.assertEqual((out.clean_bot(BOT), out.clean_bot("12:short")), (BOT, ""))
        self.assertEqual([out.clean_chat(x) for x in (CHAT, "@my_channel", "@x", "12a", 77)], [CHAT, "@my_channel", "", "", "77"])
        self.assertEqual([out.clean_service(x) for x in ("notify.mobile_app_x", "mobile_app_x", "light/turn_on")],
                         ["mobile_app_x", "mobile_app_x", ""])
        self.assertEqual([out.clean_token(x) for x in (" ab ", "a\r\nX: y", "ä")], ["ab", "", ""])

    def test_ready(self):
        self.assertTrue(all(out.ready(t, options()) for t in out.TARGETS))
        self.assertFalse(out.ready("home", options(out_home_way="notify")))
        self.assertTrue(out.ready("home", options(out_home_way="notify", out_home_service="notify.me")))
        self.assertTrue(out.ready("home", options(out_home_way="webhook", out_home_token="")))
        self.assertFalse(out.ready("telegram", options(out_telegram_chat="")))

    def test_quiet_hours(self):
        o = options(out_quiet=True, out_quiet_from=22, out_quiet_to=8)
        self.assertEqual([h for h in range(24) if out.quiet_at(o, h)], [0, 1, 2, 3, 4, 5, 6, 7, 22, 23])
        o = options(out_quiet=True, out_quiet_from=1, out_quiet_to=3)
        self.assertEqual([h for h in range(24) if out.quiet_at(o, h)], [1, 2])
        self.assertFalse(any(out.quiet_at(options(), h) for h in range(24)))


class MessageTest(unittest.TestCase):
    def test_discord(self):
        o = options()
        told = body("discord", o, letter(text="@everyone *Star* https://a.b/x_y_z"))
        self.assertEqual((told["allowed_mentions"], told["flags"]), ({"parse": []}, 0))
        self.assertEqual(told["embeds"][0]["description"], r"@everyone \*Star\* https://a.b/x_y_z")
        self.assertIn("Steam Idle", told["embeds"][0]["title"])
        plain = body("discord", options(out_discord_card=False, out_discord_silent=True), letter(text="_" * 5000))
        self.assertNotIn("embeds", plain)
        self.assertLessEqual(len(plain["content"]), 2000)
        self.assertEqual(plain["flags"], 4096)

    def test_telegram(self):
        post = out.make("telegram", options(out_telegram_topic=7), letter(text="<b>&_x" * 2000))
        self.assertEqual(post.url, f"https://api.telegram.org/bot{BOT}/sendMessage")
        told = json.loads(post.body)
        self.assertEqual((told["chat_id"], told["message_thread_id"], told["disable_notification"]), (int(CHAT), 7, False))
        self.assertNotIn("parse_mode", told)        # so nothing in a name of a game can break the message
        self.assertLessEqual(out._units(told["text"]), 4096)
        head = told["text"].split("\n")[0]
        self.assertEqual(told["entities"], [{"type": "bold", "offset": 0, "length": out._units(head)}])
        self.assertEqual(body("telegram", options(out_telegram_chat="@me_news"))["chat_id"], "@me_news")

    def test_home_assistant(self):
        base = FULL["out_home_url"]
        panel = out.make("home", options(), letter())
        self.assertEqual(panel.url, base + "/api/services/persistent_notification/create")
        self.assertEqual(panel.headers["Authorization"], "Bearer " + HA_TOKEN)
        self.assertEqual(json.loads(panel.body)["notification_id"], "steam_idle_finished")
        notify = out.make("home", options(out_home_way="notify", out_home_service="mobile_app_x"), letter())
        self.assertEqual((notify.url, set(json.loads(notify.body))), (base + "/api/services/notify/mobile_app_x", {"title", "message"}))
        event = out.make("home", options(out_home_way="event"), letter())
        self.assertEqual((event.url, json.loads(event.body)["kind"]), (base + "/api/events/steam_idle_message", "finished"))
        hook = out.make("home", options(out_home_way="webhook"), letter())
        self.assertEqual((hook.url, "Authorization" in hook.headers), (base + "/api/webhook/my_hook-1", False))

    def test_own_address(self):
        post = out.make("web", options(), letter(title="Limit"))
        told = json.loads(post.body)
        self.assertEqual((post.url, post.headers["Authorization"]), (FULL["out_web_url"], "Bearer " + WEB_TOKEN))
        self.assertEqual((told["kind"], told["title"], told["text"], told["silent"]), ("finished", "Limit", "Portal 2: done", False))
        self.assertNotIn("pc", told)
        self.assertIn("pc", body("web", options(out_pc_name=True)))
        self.assertTrue(body("web", options(out_web_form="slack"), letter(text="<!channel> & x"))["text"].endswith("&lt;!channel&gt; &amp; x"))
        text = out.make("web", options(out_web_form="text", out_web_token=""), letter())
        self.assertEqual(text.headers, {"Content-Type": "text/plain; charset=utf-8"})
        self.assertIn("Portal 2", text.body.decode())

    def test_silent_at_night_but_not_the_test(self):
        o = options(out_quiet=True, out_quiet_from=11, out_quiet_to=13)
        self.assertTrue(body("telegram", o)["disable_notification"])
        self.assertTrue(body("web", o)["silent"])
        self.assertFalse(body("telegram", o, letter("test"))["disable_notification"])


class Desk(unittest.TestCase):
    def setUp(self) -> None:
        self.net = Receiver(self)
        self.s = cfg.Settings(language="en")
        for key, value in FULL.items():
            setattr(self.s, key, value)
        self.now = time.time()
        self.status: dict = {}
        self.log: list[str] = []
        self.desk = out.Outlets(lambda: self.s, lambda: TR, lambda: self.status, self.log.append,
                                opener=self.net.open, clock=lambda: self.now)
        self.addCleanup(self.desk.close, 2.0)

    def turn_on(self, *targets: str) -> None:
        for target in targets or out.TARGETS:
            setattr(self.s, f"out_{target}_on", True)
        self.desk.options_changed()

    def error(self, target: str) -> str:
        return self.desk.of[target].state()["error"]


class SendingTest(Desk):
    def test_nothing_leaves_while_everything_is_off(self):
        self.desk.send("check", "T", "text")
        self.desk.tick(0.0)
        time.sleep(0.1)
        self.assertEqual(self.net.got, [])

    def test_every_target_gets_only_its_kinds(self):
        self.s.out_discord_tell, self.s.out_web_tell = ["limit"], ["morning"]
        self.turn_on()
        self.desk.send("limit", "Limit", "32 of 32")
        self.assertTrue(until(lambda: len(self.net.got) == 3))
        self.assertEqual({x.host for x in self.net.got}, {"discord.com", "api.telegram.org", "homeassistant.local"})

    def test_without_names(self):
        self.s.out_telegram_names = False
        self.turn_on("telegram", "web")
        self.desk.send("net", "Net", "Portal 2 waits", "a game waits")
        self.assertTrue(until(lambda: len(self.net.got) == 2))
        self.assertNotIn(b"Portal", self.net.of("api.telegram.org")[0].body)
        self.assertIn(b"Portal", self.net.of("n8n.example.org")[0].body)

    def test_a_hanging_target_holds_up_nobody(self):
        self.net.hold["discord.com"] = threading.Event()
        self.turn_on()
        begin = time.monotonic()
        for i in range(5):
            self.desk.send("check", "T", f"text {i}")
        self.desk.tick(0.0)
        self.assertLess(time.monotonic() - begin, 1.0)
        self.assertTrue(until(lambda: all(len(self.net.of(h)) == 5 for h in ("api.telegram.org", "homeassistant.local", "n8n.example.org"))))
        self.assertEqual(len(self.net.of("discord.com")), 1)
        self.net.hold["discord.com"].set()
        self.assertTrue(until(lambda: len(self.net.of("discord.com")) == 5))        # in order and complete
        self.assertEqual([b"text %d" % i in x.body for i, x in enumerate(self.net.of("discord.com"))], [True] * 5)

    def test_waits_as_long_as_asked(self):
        self.net.answers["api.telegram.org"] = [(429, {}, b'{"ok":false,"parameters":{"retry_after":30}}')]
        self.net.answers["discord.com"] = [(429, {"Retry-After": "7"}, b"{}")]
        self.turn_on("telegram", "discord")
        self.desk.send("check", "T", "text")
        self.assertTrue(until(lambda: self.error("telegram") == self.error("discord") == "limit"))
        self.assertAlmostEqual(self.desk.of["telegram"]._retry_at - self.now, 30)
        self.assertAlmostEqual(self.desk.of["discord"]._retry_at - self.now, 7)
        self.now += 31
        self.desk.options_changed()
        self.assertTrue(until(lambda: len(self.net.got) == 4 and self.error("telegram") == self.error("discord") == ""))

    def test_an_outage_loses_nothing_a_wrong_token_does_not_repeat(self):
        self.net.answers["discord.com"] = [(503, {}, b""), (204, {}, b"")]
        self.net.answers["homeassistant.local"] = [(401, {}, b"")]
        self.turn_on("discord", "home")
        self.desk.send("check", "T", "text")
        self.assertTrue(until(lambda: self.error("discord") == "net" and self.error("home") == "login"))
        self.now += 3600
        self.desk.of["discord"].take(out.options_from(self.s))
        self.assertTrue(until(lambda: self.error("discord") == "" and len(self.net.of("discord.com")) == 2))
        self.assertIn(time.strftime("(%H:%M)", time.localtime(self.now - 3600)).encode(), self.net.of("discord.com")[1].body)
        self.assertEqual(len(self.net.of("homeassistant.local")), 1)
        self.desk.tick(0.0)
        self.assertEqual(len(self.log), 2)

    def test_day_limit(self):
        self.s.out_day_max = 2
        self.turn_on("web")
        for i in range(4):
            self.desk.send("check", "T", str(i))
        self.assertTrue(until(lambda: self.error("web") == "day"))
        self.assertEqual(len(self.net.got), 2)
        self.assertTrue(self.desk.test("web"))          # a test still goes out
        self.assertTrue(until(lambda: len(self.net.got) == 3))

    def test_the_test_works_while_off_and_only_when_filled_in(self):
        self.assertTrue(self.desk.test("telegram"))
        self.assertTrue(until(lambda: self.desk.of["telegram"].state()["last"]))
        self.assertIn("1", self.desk.of["telegram"].line())
        self.s.out_discord_url = ""
        self.assertFalse(self.desk.test("discord"))
        self.assertEqual(self.desk.of["discord"].line(), TR("out_missing"))

    def test_sign_of_life(self):
        self.s.out_home_way, self.s.out_home_alive = "webhook", 10
        self.s.out_web_alive, self.s.out_web_form = 10, "slack"         # a chat never gets one
        self.turn_on("home", "web")
        self.status = {"playtime": {"running": True}}
        for now in (0.0, 300.0, 601.0):
            self.desk.tick(now)
            self.assertTrue(until(lambda: not self.desk.of["home"]._queue))
        told = [json.loads(x.body) for x in self.net.got]
        self.assertEqual([(x["kind"], x["running"]) for x in told], [("alive", True)] * 2)
        self.assertEqual(self.desk.of["home"].state()["sent_today"], 0)

    def test_switching_off_drops_what_waits(self):
        self.net.answers["discord.com"] = [(500, {}, b"")]
        self.turn_on("discord")
        self.desk.send("check", "T", "a")
        self.assertTrue(until(lambda: self.error("discord") == "net"))
        self.s.out_discord_on = False
        self.desk.options_changed()
        self.assertTrue(until(lambda: self.desk.of["discord"]._thread is None))
        self.assertEqual(len(self.net.got), 1)

    def test_closing_does_not_hang(self):
        self.net.hold["discord.com"] = threading.Event()
        self.turn_on("discord")
        self.desk.send("check", "T", "a")
        begin = time.monotonic()
        self.desk.close(0.3)
        self.assertLess(time.monotonic() - begin, 2.0)


class ProblemTest(Desk):
    def problem(self, target: str, code: int) -> str:
        host = {"discord": "discord.com", "telegram": "api.telegram.org", "home": "homeassistant.local", "web": "n8n.example.org"}[target]
        self.net.answers[host] = [(code, {"Location": "https://elsewhere.example/"} if code == 302 else {}, b"{}")]
        with self.assertRaises(out.OutletError) as caught:
            out.send_test(target, options(), TR, opener=self.net.open)
        return caught.exception.code

    def test_codes(self):
        for target, code, wanted in (("discord", 404, "place"), ("discord", 401, "login"), ("discord", 400, "http"), ("telegram", 404, "login"),
                                     ("telegram", 401, "login"), ("telegram", 400, "place"), ("telegram", 403, "place"), ("home", 401, "login"),
                                     ("home", 400, "place"), ("web", 403, "login"), ("web", 404, "place"), ("web", 502, "net"), ("web", 429, "limit")):
            self.assertEqual(self.problem(target, code), wanted, (target, code))

    def test_a_token_is_not_carried_to_another_address(self):
        self.problem("web", 302)
        self.assertEqual(len(self.net.got), 1)

    def test_certificate(self):
        def bad(_request, _timeout):
            raise urllib.error.URLError(ssl.SSLCertVerificationError("n8n.example.org"))
        with self.assertRaises(out.OutletError) as caught:
            out.send_test("web", options(), TR, opener=bad)
        self.assertEqual((caught.exception.code, "example" in str(caught.exception)), ("cert", False))

    def test_every_error_has_its_text_and_none_names_a_secret(self):
        def dead(request, _timeout):
            raise OSError("no route to " + request.full_url)
        self.desk.opener = dead
        for target, outlet in self.desk.of.items():
            outlet._opener = dead
            self.assertTrue(self.desk.test(target))
            self.assertTrue(until(lambda o=outlet: o.state()["error"] == "net"))
        self.desk.tick(0.0)
        said = " ".join(self.log + [x.line() for x in self.desk.of.values()])
        self.assertEqual(len(self.log), 4)
        for secret in (HOOK, BOT, CHAT, HA_TOKEN, WEB_TOKEN, "s3cret", "example.org"):
            self.assertNotIn(secret, said)
        for code in ("net", "limit", "login", "place", "cert", "http"):
            self.assertIn("HTTP 1", TR("out_err_" + code, error="HTTP 1"))


class CommandTest(Desk):
    def run_it(self, *args: str) -> tuple[int, str]:
        said = io.StringIO()
        with mock.patch.object(cfg, "load_settings", lambda: self.s), mock.patch.object(out, "send_test", self.send_test), \
                contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            code = cli.main(["notify-test", *args])
        return code, said.getvalue()

    def send_test(self, target, o, tr) -> None:
        REAL_TEST(target, o, tr, opener=self.net.open)

    def test_command(self):
        self.s.out_discord_url = ""
        code, said = self.run_it()
        self.assertEqual((code, len(self.net.got)), (0, 3), said)
        self.assertNotIn("Discord", said)
        self.assertNotEqual(self.run_it("discord")[0], 0)
        self.net.answers["api.telegram.org"] = [(401, {}, b"")]
        code, said = self.run_it("telegram")
        self.assertNotEqual(code, 0)
        self.assertIn("HTTP 401", said)
        self.assertNotIn(BOT, said)


class FindChatTest(Desk):
    def ask(self, raw: bytes, code: int = 200):
        self.net.answers["api.telegram.org"] = [(code, {}, raw)]
        return out.find_chat(BOT, opener=self.net.open)

    def test_newest_chat(self):
        told = {"ok": True, "result": [{"update_id": 1, "message": {"chat": {"id": 5, "first_name": "Old"}}},
                                       {"update_id": 2, "my_chat_member": {"chat": {"id": -100, "title": "Group"}}}, {"update_id": 3}]}
        self.assertEqual(self.ask(json.dumps(told).encode()), ("-100", "Group"))
        self.assertEqual(self.net.got[0].path, f"/bot{BOT}/getUpdates")
        self.assertIsNone(self.ask(b'{"ok":true,"result":[]}'))

    def test_trouble(self):
        for raw, code, wanted in ((b"<html>", 200, "http"), (b"[]", 200, "http"), (b"{}", 401, "login"), (b"{}", 409, "http")):
            with self.assertRaises(out.OutletError) as caught:
                self.ask(raw, code)
            self.assertEqual(caught.exception.code, wanted, raw)


class SecretsTest(unittest.TestCase):
    def test_encrypted_on_the_disk_and_blackened_in_the_log(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
            cfg.set_data_dir(Path(tmp))
            s = cfg.Settings()
            for key, value in FULL.items():
                setattr(s, key, value)
            cfg.save_settings(s)
            raw = "".join(p.read_text("utf-8", "replace") for p in Path(tmp).rglob("*.json*"))
            again = cfg.load_settings()
        for key in out.SECRETS:
            self.assertIn(key, secret_box.SECRET_KEYS)
            self.assertNotIn(FULL[key], raw, key)
            self.assertEqual(getattr(again, key), FULL[key], key)
        self.assertEqual(again.out_home_url, FULL["out_home_url"])

    def test_patterns(self):
        for line, secret in ((f"POST {HOOK} 404", "abcDEF_ghi-jkl"), (f"https://api.telegram.org/bot{BOT}/getUpdates", "AAabcdef"),
                             ("http://ha.local:8123/api/webhook/my_hook-1", "my_hook-1")):
            self.assertNotIn(secret, debug_log.get_logger().redact(line), line)


class NewsTest(Desk):
    def test_events_of_the_program(self):
        """The same sentences as on the phone, each target by its own choice and with or without names."""
        self.s.out_web_tell, self.s.out_telegram_names = ["finished"], False
        self.s.out_collect_minutes = 5
        self.turn_on("telegram", "web", "discord")
        playing = [{"mode": "playtime", "appid": 1, "name": "Portal", "progress": 1.0}]
        for i, (running, left, active) in enumerate(((False, 1, []), (True, 1, playing), (True, 1, []))):
            self.status = {"playtime": {"running": running, "open": left}, "active": active}
            self.desk.tick(i * 1000.0)
        time.sleep(0.05)
        self.assertEqual(self.net.got, [])          # finished games wait for each other
        self.now += 301
        self.desk.tick(2500.0)
        self.assertTrue(until(lambda: len(self.net.got) == 2))
        self.assertNotIn(b"Portal", self.net.of("api.telegram.org")[0].body)
        self.assertIn(b"Portal", self.net.of("discord.com")[0].body)
        self.status = {"playtime": {"running": False, "open": 0}}
        self.desk.tick(4000.0)
        self.assertTrue(until(lambda: len(self.net.got) == 5))
        self.assertEqual([json.loads(x.body)["kind"] for x in self.net.of("n8n.example.org")], ["finished"])


if __name__ == "__main__":
    unittest.main()
