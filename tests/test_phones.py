"""Every phone by itself (v2.5.7): own key, own rights, signing off at home and on the road."""
from __future__ import annotations

import contextlib
import dataclasses
import datetime
import importlib.util
import io
import json
import os
import ssl
import sys
import tempfile
import threading
import time
import types
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "src"), str(HERE.parent / "packaging")]

from steam_idle import cli, config as cfg, control, i18n_phones, phones as ph, remote_relay as rr, remote_server as rs, remote_tls  # noqa: E402
from fake_relay import FakeRelay  # noqa: E402
from test_remote_relay import REAL, SECRET, Ear, tr, until  # noqa: E402
from test_remote_server import FakeBridge, free_port  # noqa: E402

CODE = "ABCD2345"
HAVE_QT = importlib.util.find_spec("PySide6") is not None and importlib.util.find_spec("qfluentwidgets") is not None


class Program:
    """Settings, list and server put together the way ``headless.Engine`` does it."""

    def __init__(self, test: unittest.TestCase, tls: bool = True, **options) -> None:
        self.now = time.time()
        self.s = types.SimpleNamespace(remote_phones="", remote_token=CODE, remote_pair_secret=SECRET, **options)
        self.saves = 0
        self.phones = ph.Phones(lambda: self.s, self.save, self.renew, clock=lambda: self.now)
        self.bridge = FakeBridge()
        self.server = rs.RemoteServer(self.bridge, version="2.5.7", phones=self.phones)
        info = None
        if tls:
            tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
            test.addCleanup(tmp.cleanup)
            info = remote_tls.CertStore(Path(tmp.name)).ensure("never", 30, "days", starting=False)
        self.server.start(free_port(), CODE, host="127.0.0.1", tls=info, pair_secret=SECRET)
        test.addCleanup(self.server.stop)

    def save(self, **values) -> None:
        self.saves += 1
        vars(self.s).update(values)

    def renew(self) -> None:
        self.s.remote_token, self.s.remote_pair_secret = rs.generate_token(), remote_tls.new_pair_secret()
        self.server.renew(self.s.remote_token, self.s.remote_pair_secret)

    def ask(self, header: str, method: str, path: str, body=None, way: str = ""):
        scheme = "https" if self.server.encrypted else "http"
        data = json.dumps(body).encode() if method == "POST" else None
        request = urllib.request.Request(f"{scheme}://127.0.0.1:{self.server.port}/api/v1/{path}", data=data, method=method,
                                         headers={"Authorization": header} | ({"X-SIA-Way": way} if way else {}))
        try:
            with urllib.request.urlopen(request, timeout=10, context=ssl._create_unverified_context()) as got:
                return got.status, json.loads(got.read())
        except urllib.error.HTTPError as exc:
            with exc:
                return exc.code, json.loads(exc.read())


class Phone:
    """What a phone app does."""

    def __init__(self, program: Program, name: str = "Pixel", role: str = "") -> None:
        self.p, self.secret, self.id, self.name = program, rr.new_key(), "", name
        status, got = self.join("SIA-OTP " + remote_tls.otp_code(program.server.pair_secret))
        assert status == 200, got
        self.id = got["phone"]["id"]
        if role:
            program.phones.set_role(self.id, role)

    def join(self, header: str):
        return self.p.ask(header, "POST", "phones", {"do": "join", "secret": self.secret, "name": self.name, "model": "Pixel 10",
                                                     "os": "Android 17", "app": "2.5.7"})

    @property
    def header(self) -> str:
        return f"SIA-PHONE {self.id} {remote_tls.otp_code(self.secret)}"

    def ask(self, method: str, path: str, body=None, way: str = ""):
        return self.p.ask(self.header, method, path, body, way)

    def do(self, what: str, **more):
        return self.ask("POST", "phones", {"do": what, **more})


class ListTest(unittest.TestCase):
    def test_what_is_stored_survives_and_what_is_broken_does_not(self):
        good = {"id": "abcdefgh1234", "secret": rr.new_key(), "role": "admin", "name": "A\u202e\nB", "chat": {"key": 1}}
        rows = [good, dict(good), {**good, "id": "x"}, {**good, "id": "abcdefgh1235", "secret": "short"}, 7,
                {**good, "id": "abcdefgh1236", "role": "king"}]
        data = ph.parse(json.dumps({"phones": rows, "later": [1], "salt": 5, "out": "no", "box": "x"}))
        self.assertEqual([(p["id"], p["role"], p["name"]) for p in data["phones"]],
                         [("abcdefgh1234", "admin", "A B"), ("abcdefgh1236", "read", "A B")])
        self.assertEqual((data["phones"][0]["chat"], data["later"], data["salt"], data["out"], data["box"]), ({"key": 1}, [1], "", [], 0))
        self.assertEqual(ph.dump(ph.parse(ph.dump(data))), ph.dump(data))
        for broken in ("", None, "[]", "{", "[" * 100000, 5):
            self.assertEqual(ph.parse(broken)["phones"], [])
        self.assertEqual(ph.secrets_in(ph.dump(data)), [good["secret"]] * 2)

    def test_invitations(self):
        now, s = [1_000_000.0], cfg.Settings()
        phones = ph.Phones(lambda: s, lambda **values: vars(s).update(values), clock=lambda: now[0])
        self.assertIsNone(phones.invited())
        first = phones.invite()
        self.assertEqual((first.until, first.left), (1_000_600, 1))
        self.assertIn(ph.road_name(first.road), phones.road_list()["ok"])
        phones.tick()
        self.assertIn(first.key, ph.secrets_in(s.remote_phones))
        again = ph.Phones(lambda: s, lambda **values: vars(s).update(values), clock=lambda: now[0])
        self.assertEqual(again.invited(), first)            # the program was started again
        secret = rr.new_key()
        self.assertEqual(again.redeem(first.id, {"secret": secret})["role"], "control")
        self.assertEqual(again.invited().left, 0)
        again.tick()
        with self.assertRaises(ph.PhoneError):
            ph.Phones(lambda: s, lambda **_v: None, clock=lambda: now[0]).redeem(first.id, {"secret": rr.new_key()})
        now[0] += 600
        self.assertIsNone(again.invited())
        self.assertNotIn(ph.road_name(first.road), again.road_list()["ok"])
        self.assertRaises(ph.PhoneError, again.redeem, first.id, {"secret": secret})
        again.tick()
        self.assertEqual(ph.parse(s.remote_phones)["invite"], {})
        good = {"id": "a" * 12, "key": rr.new_key(), "until": 5, "max": 1, "used": []}
        self.assertEqual(ph.parse(json.dumps({"invite": good}))["invite"], good)
        for bad in ([], "x", {**good, "key": "x"}, {**good, "id": "!"}, {**good, "until": True}, {**good, "max": 0}, {**good, "until": 1.5}):
            self.assertEqual(ph.parse(json.dumps({"invite": bad}))["invite"], {}, bad)
        self.assertEqual({k: ph.rights_from({k: v})[k] for k, v in (("remote_invite_minutes", 0), ("remote_invite_phones", 99))},
                         {"remote_invite_minutes": 1, "remote_invite_phones": 32})
        self.assertEqual(ph.rights_from({"remote_invite_minutes": "x"})["remote_invite_minutes"], 10)

    def test_an_admin_phone_invites(self):
        now, s = [1_000_000.0], cfg.Settings(remote_new_role="read")
        phones = ph.Phones(lambda: s, lambda **values: vars(s).update(values), clock=lambda: now[0])
        boss, kid = (phones.join({"secret": rr.new_key(), "name": n}, ph.Who("", ph.CONTROL))["id"] for n in ("Boss", "Kid"))
        phones.set_role(boss, "admin")
        self.assertEqual(phones.invite().role, "read")                  # nothing said: as in the settings
        got = phones.invite("control", "30", 2, by=boss)
        self.assertEqual((got.role, got.until, got.left, got.by), ("control", 1_001_800, 2, boss))
        self.assertEqual((phones.invite(minutes=10**9, count=0).until, phones.invite(count=99).left), (1_086_400, 32))
        got = phones.invite("control", by=boss)
        phones.tick()
        self.assertEqual(ph.Phones(lambda: s, lambda **_v: None, clock=lambda: now[0]).invited(), got)
        self.assertEqual(phones.redeem(got.id, {"secret": rr.new_key()})["role"], "control")
        for role in ("admin", "king"):
            self.assertRaises(ph.PhoneError, phones.invite, role)
        self.assertRaises(ph.PhoneError, phones.invite, by=kid)
        self.assertRaises(ph.PhoneError, phones.invite, by="nobody")
        self.assertEqual(phones.invited(), got._replace(left=0))        # none of that touched it
        for end in (lambda: phones.set_role(boss, "control"), lambda: phones.sign_off([boss], renew=False)):
            phones.set_role(boss, "admin")
            phones.invite(by=boss)
            phones.rename(boss, "Chief")
            self.assertTrue(phones.invited())
            end()
            self.assertIsNone(phones.invited())                         # who is no admin any more lets nobody in
        phones.invite()
        phones.sign_off([kid], renew=False)
        self.assertTrue(phones.invited())                               # made at the PC: it has nothing to do with that phone

    def test_settings(self):
        o = ph.options_from({"remote_new_role": "admin", "remote_away_days": "1e9", "remote_read_log": "no"})
        self.assertEqual((o["remote_new_role"], o["remote_away_days"], o["remote_read_log"], o["remote_phones"]), ("control", 0, True, ""))
        self.assertEqual(set(o) - {f.name for f in dataclasses.fields(cfg.Settings)}, set())
        plain = cfg.Settings()
        self.assertEqual(o, {key: getattr(plain, key) for key in o})
        self.assertFalse(ph.may("king", ph.READ) or ph.may(ph.READ, ph.CONTROL))
        self.assertTrue(ph.may(ph.ADMIN, ph.CONTROL))

    def test_the_day_of_the_security_update(self):
        day = datetime.date(2026, 12, 26)
        for text, want in (("2026-12-05", "2026-12-05"), ("2026-13-01", ""), ("5.12.2026", ""), ("20261205", ""), ("2026-12-05\n", ""), (None, ""), (7, "")):
            self.assertEqual(ph.clean_patch(text), want, text)
        show = ph.rights_from({})
        self.assertEqual((show["remote_patch_show"], show["remote_patch_days"]), (True, 90))
        for text, options, want in (("2026-12-05", {}, ("2026-12-05", False)), ("2026-09-27", {}, ("2026-09-27", False)), ("2026-09-26", {}, ("2026-09-26", True)),
                                    ("2020-01-01", {"remote_patch_days": 0}, ("2020-01-01", False)), ("2027-01-05", {}, ("2027-01-05", False)),
                                    ("2020-01-01", {"remote_patch_show": False}, ("", False)), ("", {}, ("", False))):
            self.assertEqual(ph.patch_of({"patch": text}, ph.rights_from(options), day), want, (text, options))
        self.assertEqual(ph.patch_of({}, show), ("", False))                            # an iPhone, or a program from before

    def test_the_key_to_the_box(self):
        access = rr.new_key()
        key = ph.road_access(access, "abcdefgh1234")
        self.assertTrue(rr._key_bytes(key))                 # phone apps before v2.5.7 take it as well
        self.assertNotEqual(key, ph.road_access(access, "abcdefgh1235"))
        self.assertEqual(rr._key_bytes(key)[:8].hex(), ph.road_name("abcdefgh1234"))

    def test_the_texts_of_the_phone_apps_are_up_to_date(self):
        import phones_l10n
        for lang in i18n_phones.LANGS:
            text = (phones_l10n.PHONE / f"{lang}.tsv").read_text(encoding="utf-8").splitlines()
            self.assertEqual([x for x in text if x.startswith("fleet_")], phones_l10n.lines(lang), lang)


class HomeTest(unittest.TestCase):
    def setUp(self):
        self.p = Program(self)
        self.list = self.p.phones

    def test_a_phone_gets_a_key_of_its_own_and_its_name_stays(self):
        phone = Phone(self.p)
        status, got = phone.ask("GET", "status")
        self.assertEqual((status, got["me"]["id"], got["me"]["role"], got["me"]["name"]), (200, phone.id, "control", "Pixel"))
        self.list.rename(phone.id, "Mum's")
        phone.name = "Pixel new"
        self.assertEqual(phone.join(phone.header)[1]["phone"]["id"], phone.id)         # the same phone, not a second one
        row, = self.list.rows()
        self.assertEqual((row["name"], row["own_name"], row["os"], row["role"]), ("Mum's", "Pixel new", "Android 17", "control"))
        self.assertEqual(phone.join("Bearer " + CODE)[1]["phone"]["id"], phone.id)
        self.assertEqual(len(self.list.rows()), 1)
        self.assertEqual(row["patch"], "")
        body = {"do": "join", "secret": phone.secret, "patch": "2026-12-05"}            # it says so since v2.9.4, and after every update
        self.assertEqual(self.p.ask(phone.header, "POST", "phones", body)[1]["phone"]["patch"], "2026-12-05")
        self.p.ask(phone.header, "POST", "phones", {**body, "patch": "yesterday"})
        self.list.tick()
        self.assertEqual(ph.parse(self.p.s.remote_phones)["phones"][0]["patch"], "2026-12-05")
        self.list.tick()
        self.assertEqual(ph.parse(self.p.s.remote_phones)["phones"][0]["secret"], phone.secret)
        self.assertNotIn(phone.secret, json.dumps([self.list.rows(), self.list.shared_row()]))

    def test_the_rights_count_for_every_request(self):
        action = {"action": "idle_start"}
        look = Phone(self.p, "Look", "read")
        for path in ("status", "games?list=playtime", "log?n=5", "events?since=0"):
            self.assertEqual(look.ask("GET", path)[0], 200, path)
        status, got = look.ask("POST", "action", action)
        self.assertEqual((status, got["denied"], got["role"]), (403, "only_read", "read"))
        self.assertEqual(look.ask("POST", "chat/send", {})[0], 403)                     # also what does not exist yet
        self.assertEqual(self.p.bridge.actions, [])
        for do in ({"do": "role", "id": look.id, "role": "admin"}, {"do": "remove", "id": look.id}, {"do": "rename", "id": look.id}):
            self.assertEqual(look.ask("POST", "phones", do)[1]["denied"], "only_admin")
        self.assertEqual(look.ask("GET", "phones")[0], 403)
        self.assertEqual(look.ask("GET", "pairing")[1]["secret"], "")
        steer = Phone(self.p, "Steer")
        self.assertEqual(steer.ask("POST", "action", action)[0], 200)
        self.assertEqual(steer.ask("GET", "phones")[0], 403)
        self.p.s.remote_control_login = self.p.s.remote_read_log = False
        self.assertEqual(steer.ask("POST", "action", {"action": "steam_login_start"})[1]["denied"], "no_login")
        self.assertEqual(steer.ask("GET", "steam_login")[0], 403)
        self.assertEqual(look.ask("GET", "log")[1]["denied"], "no_log")
        self.assertEqual(self.p.bridge.actions, ["idle_start"])
        self.assertEqual(look.ask("GET", "status")[1]["me"] | {"id": ""},
                         {"id": "", "name": "Look", "role": "read", "login": False, "log": False, "settings": False, "friends": False,
                          "friend_ach": False, "paid": False, "wishes": False, "saves": False, "level": False, "steam_check": False, "shots": False, "shot_pics": False, "room": False, "diary": False, "trophies": False, "pile": False, "downloads": False, "gone": False, "addons": False, "launch": False, "players": False, "cloud": False, "mods": False, "jotter": False, "shops": False, "companions": False, "road": ""})

    def test_an_admin_phone_manages_the_others(self):
        boss, other = Phone(self.p, "Boss", "admin"), Phone(self.p, "Other")
        got = boss.ask("GET", "phones")[1]
        self.assertEqual(({p["name"] for p in got["phones"]}, got["me"], got["shared"]["role"]), ({"Boss", "Other"}, boss.id, "control"))
        self.assertEqual(boss.do("rename", id=other.id, name="Kid")[0], 200)
        self.assertEqual(boss.do("role", id=other.id, role="read")[0], 200)
        self.assertEqual(other.ask("GET", "status")[1]["me"]["role"], "read")
        self.assertEqual(boss.do("role", id=other.id, role="king")[0], 400)
        self.assertEqual(boss.do("remove", id="abcdefgh1234")[0], 404)
        self.assertEqual(boss.do("remove", id=other.id)[0], 200)
        status, got = other.ask("GET", "status")
        self.assertEqual((status, got["signed_out"], got["phones"]), (401, True, True))
        self.assertEqual(boss.ask("GET", "status")[0], 200)
        self.assertEqual(boss.do("dance")[0], 400)

    def test_a_phone_that_was_signed_off_cannot_come_back_with_the_old_code(self):
        gone, stays = Phone(self.p, "Gone"), Phone(self.p, "Stays")
        told = []
        self.list.on_out.append(told.extend)
        old = "SIA-OTP " + remote_tls.otp_code(SECRET)
        self.assertEqual(self.list.sign_off([gone.id]), [gone.id])
        self.assertEqual(told, [gone.id])
        for header in (old, "Bearer " + CODE):
            status, got = gone.join(header)
            self.assertEqual((status, got["signed_out"]), (401, False))
        for _ in range(12):                             # being told so is no guessing, nobody gets locked out
            self.assertTrue(gone.ask("GET", "status")[1]["signed_out"])
        self.assertEqual(stays.ask("GET", "status")[0], 200)
        fp = self.p.server.tls.fingerprint              # it can still see that this is the right PC
        self.assertEqual(self.p.ask("", "GET", "cert?phone=" + gone.id)[1]["proof"], remote_tls.cert_proof(gone.secret, fp))
        self.assertEqual(self.p.ask("", "GET", "cert?phone=nobody")[0], 404)
        status, got = gone.join("Bearer " + self.p.s.remote_token)      # with the new code it is welcome, as a new phone
        self.assertEqual(status, 200)
        self.assertNotEqual(got["phone"]["id"], gone.id)

    def test_less_rights_close_the_way_around_them(self):
        phone = Phone(self.p)
        self.assertTrue(self.list.set_role(phone.id, "read"))
        self.assertEqual(self.p.ask("Bearer " + CODE, "GET", "status")[0], 401)         # it knew that one
        self.assertFalse(self.list.set_role(phone.id, "admin"))
        self.assertFalse(self.list.set_role(phone.id, "control"))       # not less than the shared code

    def test_phones_that_only_look_do_not_profit_from_a_stronger_shared_code(self):
        self.p.s.remote_new_role = "read"
        self.list.tick()
        phone = Phone(self.p)
        self.assertEqual(self.list.rows()[0]["role"], "read")
        self.assertEqual(self.p.ask("Bearer " + CODE, "POST", "action", {"action": "idle_start"})[0], 403)
        self.p.s.remote_new_role = "control"
        self.list.tick()
        self.assertEqual(self.p.ask("Bearer " + CODE, "GET", "status")[0], 401)
        self.assertEqual(phone.ask("GET", "status")[1]["me"]["role"], "read")

    def test_joining_has_limits(self):
        phone = Phone(self.p, role="admin")
        header = phone.header
        phone.secret = rr.new_key()
        self.assertEqual(phone.join(header)[0], 403)                    # a phone cannot bring in another one
        phone.secret = "short"
        self.assertEqual(phone.join("Bearer " + CODE)[1]["code"], "invalid")
        for _ in range(ph.JOIN_PER_MINUTE - 1):
            Phone(self.p)
        phone.secret = rr.new_key()
        self.assertEqual(phone.join("Bearer " + CODE)[1]["code"], "busy")
        while len(self.list.rows()) < ph.MAX_PHONES:
            self.p.now += 61
            Phone(self.p)
        self.p.now += 61
        self.assertEqual(phone.join("Bearer " + CODE)[1]["code"], "full")

    def test_without_encryption_nobody_gets_a_key(self):
        plain = Program(self, tls=False)
        self.assertNotIn("phones", plain.ask("", "GET", "ping")[1]["capabilities"])
        self.assertIn("phones", self.p.ask("", "GET", "ping")[1]["capabilities"])
        body = {"do": "join", "secret": rr.new_key()}
        self.assertEqual(plain.ask("Bearer " + CODE, "POST", "phones", body)[0], 409)

    def test_seen_leaving_and_forgetting_unused_phones(self):
        phone, other = Phone(self.p, "A"), Phone(self.p, "B")
        phone.ask("GET", "status", way="cloudflare")
        row = next(r for r in self.list.rows() if r["id"] == phone.id)
        self.assertEqual((row["way"], row["seen"]), ("cloudflare", int(self.p.now)))
        self.list.tick()
        saves = self.p.saves
        self.p.now += 5
        phone.ask("GET", "status", way="cloudflare")
        self.list.tick()
        self.assertEqual(self.p.saves, saves)                           # not a write for every request
        self.p.now += ph.SAVE_SECONDS
        self.list.tick()
        self.assertEqual(self.p.saves, saves + 1)
        self.assertEqual(other.do("leave")[0], 200)
        self.assertEqual([r["id"] for r in self.list.rows()], [phone.id])
        self.assertEqual(self.p.s.remote_token, CODE)                   # it went by itself, nobody else is bothered
        self.p.s.remote_away_days = 30
        self.p.now += 29 * 86400
        self.list.tick()
        self.assertEqual(len(self.list.rows()), 1)
        self.p.now += 2 * 86400
        self.list.tick()
        self.assertEqual(self.list.rows(), [])

    def test_new_code_signs_everybody_off(self):
        phone = Phone(self.p)
        self.list.sign_off_all()
        self.assertTrue(phone.ask("GET", "status")[1]["signed_out"])
        self.assertEqual(self.p.ask("Bearer " + CODE, "GET", "status")[0], 401)

    def test_a_list_from_outside_is_taken_over(self):
        phone = Phone(self.p)
        self.list.tick()
        self.p.s.remote_phones = ""
        self.list.tick()
        self.assertEqual(self.list.rows(), [])
        self.assertFalse(phone.ask("GET", "status")[1]["signed_out"])   # unknown, not signed off: it asks for a key again

    def test_news_for_one_phone_only(self):
        one, two = Phone(self.p, "One"), Phone(self.p, "Two")
        feed = self.p.server.feed
        feed.emit("notice", title="x", text="y")
        feed.emit("chat", to=[one.id])
        self.assertEqual([[e["kind"] for e in x.ask("GET", "events?since=0")[1]["events"]] for x in (one, two)],
                         [["notice", "chat"], ["notice"]])
        self.assertNotIn(one.id, json.dumps(one.ask("GET", "events?since=0")[1]))
        got = []
        waits = threading.Thread(target=lambda: got.append(two.ask("GET", f"events?since={feed.seq}&wait=60")))
        waits.start()
        self.assertTrue(until(lambda: feed._waiting == 1))
        self.list.sign_off([two.id])
        waits.join(10)
        self.assertEqual((got[0][0], got[0][1]["signed_out"]), (401, True))

    def test_the_pc_is_found_with_the_phones_own_key(self):
        phone = Phone(self.p)
        def find(wanted: str) -> str:
            data = (rs.DISCOVER_MAGIC + b" " + wanted.encode()).ljust(96, b"\0")
            return json.loads(rs.discover_answer(data, 1, SECRET, True, [k.secret for k in self.list.keys()]))["id"]
        self.assertEqual(find(remote_tls.pc_id(phone.secret)), remote_tls.pc_id(phone.secret))
        self.assertEqual(find("0" * 16), remote_tls.pc_id(SECRET))
        self.assertEqual(find(""), remote_tls.pc_id(SECRET))


class RoadTest(unittest.TestCase):
    def setUp(self):
        self.p = Program(self)
        access = os.environ.get("SIA_RELAY_ACCESS") or rr.new_key()
        self.box = None if REAL else FakeRelay(access)
        if self.box:
            self.addCleanup(self.box.stop)
        vars(self.p.s).update(remote_relay=True, remote_relay_url=REAL or self.box.url, remote_relay_access=access,
                              remote_relay_key=rr.new_key())
        self.relay = rr.Relay(lambda: self.p.s, lambda: tr, lambda: self.p.server, lambda _line: None)
        self.addCleanup(self.relay.close)
        self.p.bridge.remote_relay = self.relay.answer
        self.p.bridge.remote_road = self.relay.road
        self.p.bridge.remote_invitation, self.p.bridge.remote_invite = self.relay.invitation, self.relay.invite_for

    def on(self, box: int = rr.RELAY_VERSION):
        self.relay.tick()
        self.assertTrue(until(lambda: self.relay.state()["state"] == "on" and self.relay._open.version == box), self.relay.line())
        self.relay.tick()

    def told(self):
        """The box has heard of the last change: the test button works again with the newest shared key."""
        self.relay.tick()

        def works() -> bool:
            try:
                return self.relay.check() > 0
            except rr.RelayError:
                return False
        self.assertTrue(until(works))

    def call(self, phone, method, path, body=None, access=""):
        way = phone.way = getattr(phone, "way", None) or phone.ask("GET", "relay")[1]
        return rr.call_as_phone(way["url"], access or way["access"], way["key"], phone.secret, method, "/api/v1/" + path, body)

    def test_one_phone_is_signed_off_and_the_other_stays(self):
        self.on()
        one, two = Phone(self.p, "One"), Phone(self.p, "Two", "read")
        self.told()
        ears = {}
        for phone in (one, two):
            self.assertEqual(self.call(phone, "GET", "status")[1]["me"]["id"], phone.id)
            ears[phone.id] = self.listen(phone)
            self.assertEqual(next(r for r in self.p.phones.rows() if r["id"] == phone.id)["way"], "cloudflare")
        self.assertNotEqual(one.way["access"], two.way["access"])
        self.assertEqual(self.call(two, "POST", "action", {"action": "idle_start"})[0], 403)        # the same rights as at home
        self.p.server.feed.emit("chat", to=[two.id])
        self.relay.tick()
        self.assertTrue(until(lambda: "ring" in ears[two.id]))
        self.assertNotIn("ring", ears[one.id])
        self.p.phones.sign_off([one.id])
        with self.assertRaises(rr.RelayError) as said:      # already here, the box may still hear of it
            self.assertTrue(self.call(one, "GET", "status")[1]["signed_out"])
            self.told()
            self.call(one, "GET", "status")
        self.assertEqual(said.exception.detail, "HTTP 410")
        self.assertTrue(until(lambda: ears[one.id][-1] == "closed"), ears)
        self.assertEqual(self.call(two, "GET", "status")[0], 200)
        with self.assertRaises(rr.RelayError) as said:      # neither does the key all phones shared before
            self.call(two, "GET", "status", access=rr.phone_access(self.p.s.remote_relay_access))
        self.assertEqual(said.exception.detail, "HTTP 404")
        self.assertGreater(self.relay.check(), 0)           # the shared code has a new key of its own

    def listen(self, phone):
        words, line = [], Ear(phone.way["url"], phone.way["access"])
        self.addCleanup(line.close)

        def work():
            try:
                while True:
                    first, data = line._frame(0)
                    if first & 0x0F == 8:
                        break
                    words.append(data.decode())
            except Exception:  # noqa: BLE001 - closed
                pass
            words.append("closed")
        threading.Thread(target=work, daemon=True).start()
        self.assertTrue(until(lambda: words == ["pc:1"]), words)
        return words

    def test_managing_on_the_road_can_be_switched_off(self):
        self.on()
        boss = Phone(self.p, "Boss", "admin")
        self.told()
        self.assertEqual(self.call(boss, "GET", "phones")[0], 200)
        self.p.s.remote_relay_admin = False
        self.relay.tick()
        self.assertEqual(self.call(boss, "GET", "phones")[1]["error"], "rl_held_admin")
        self.assertEqual(self.call(boss, "POST", "phones", {"do": "remove", "id": boss.id})[0], 403)
        self.assertEqual(self.call(boss, "POST", "phones", {"do": "leave"})[0], 200)

    def link(self):
        """What a phone reads out of the QR code."""
        self.assertEqual(self.relay.can_invite(), "")
        url = urlsplit(self.relay.invite())
        got = {key: values[0] for key, values in parse_qs(url.fragment).items()}
        self.assertEqual((set(got), url.path, url.query), ({"a", "i"}, "/", ""))
        name = ph.road_name(self.p.phones.invited().road)
        if self.box:                                        # the news takes a moment, a person with a camera takes longer
            self.assertTrue(until(lambda: name in self.box.known.get("ok", ())))
        else:
            time.sleep(1)
        return f"{url.scheme}://{url.netloc}", got["a"], got["i"]

    @staticmethod
    def knock(way, body, method="POST", path="phones"):
        return rr.call_as_phone(way[0], way[1], way[2], way[1], method, "/api/v1/" + path, body)

    def test_a_phone_is_paired_on_the_road(self):
        self.on()
        news = []
        self.p.phones.on_new.append(news.append)
        way, secret = self.link(), rr.new_key()
        me = {"do": "join", "secret": secret, "name": "Far away", "model": "Pixel", "os": "Android", "app": "2.7.2"}
        for method, path, body in (("GET", "status", None), ("POST", "action", {"action": "idle_start"}), ("GET", "relay", None),
                                   ("POST", "phones", {"do": "remove", "id": ph.SHARED}), ("POST", "phones", {"do": "leave"}),
                                   ("POST", "phones", ["join"])):
            self.assertEqual(self.knock(way, body, method, path)[0], 403, path)     # it is a key for joining and for nothing else
        self.assertEqual(self.knock(way, {**me, "secret": "short"})[0], 400)
        self.assertEqual(news, [])
        status, got = self.knock(way, me)
        self.assertEqual((status, got["ok"], got["phone"]["role"], got["phone"]["name"]), (200, True, "control", "Far away"))
        for hidden in (self.p.s.remote_token, self.p.s.remote_pair_secret, self.p.s.remote_relay_access, secret):
            self.assertNotIn(hidden, json.dumps(got))
        pc = got["pc"]
        self.assertEqual((pc["fp"], pc["port"]), (self.p.server.tls.fingerprint, self.p.server.port))
        road = pc["relay"]                                  # at once, without waiting for the next second
        status, seen = rr.call_as_phone(road["url"], road["access"], road["key"], secret, "GET", "/api/v1/status")
        self.assertEqual((status, seen["me"]["id"], seen["me"]["road"]), (200, got["phone"]["id"], pc["road"]))
        self.assertEqual(self.p.ask("SIA-PHONE " + got["phone"]["id"] + " " + remote_tls.otp_code(secret), "GET", "status")[0], 200)
        self.assertEqual(self.knock(way, me)[1]["phone"]["id"], got["phone"]["id"])     # the answer was lost: the same phone again
        status, no = self.knock(way, {**me, "secret": rr.new_key()})                    # somebody else with the same picture
        self.assertEqual((status, no["ok"], no["code"], no["error"]), (410, False, "invite", "ph_err_invite"))
        self.assertEqual((len(news), len(self.p.phones.rows())), (1, 1))
        self.assertEqual(self.p.phones.rows()[0]["way"], "cloudflare")

    def test_a_phone_brings_in_another_one(self):
        """v2.8.8: both are far away, nobody sits at the PC."""
        self.on()
        boss, kid = Phone(self.p, "Boss", "admin"), Phone(self.p, "Kid")
        self.told()
        none = self.call(boss, "GET", "phones")[1]["invite"]
        self.assertEqual((none["why"], none["link"], none["role"], none["minutes"], none["count"]), ("", "", "control", 10, 1))
        self.assertEqual(self.call(kid, "POST", "phones", {"do": "invite"})[0], 403)
        self.assertNotIn("invite", self.call(kid, "GET", "phones")[1])
        self.assertIsNone(self.p.phones.invited())
        status, got = self.call(boss, "POST", "phones", {"do": "invite", "role": "read", "minutes": 5, "count": 1})
        self.assertEqual((status, got["ok"], got["invite"]["role"], got["invite"]["left"]), (200, True, "read", 1))
        url = urlsplit(got["invite"]["link"])
        a, i = (parse_qs(url.fragment)[key][0] for key in "ai")
        if REAL:
            time.sleep(1)
        else:
            name = ph.road_name(self.p.phones.invited().road)
            self.assertTrue(until(lambda: name in self.box.known.get("ok", ())))
        status, new = self.knock((f"{url.scheme}://{url.netloc}", a, i), {"do": "join", "secret": rr.new_key(), "name": "Pixel 8"})
        self.assertEqual((status, new["phone"]["role"]), (200, "read"))
        seen = self.call(boss, "GET", "phones")[1]
        self.assertEqual(seen["invite"]["left"], 0)
        self.assertIn(new["phone"]["id"], [p["id"] for p in seen["phones"]])
        self.assertEqual(self.call(boss, "POST", "phones", {"do": "invite", "role": "admin"})[1]["code"], "invalid")
        self.assertEqual(self.call(boss, "POST", "phones", {"do": "invite_end"})[0], 200)
        self.assertIsNone(self.p.phones.invited())
        self.p.s.remote_relay_pair = False
        status, no = self.call(boss, "POST", "phones", {"do": "invite"})
        self.assertEqual((status, no["code"], no["error"]), (409, "road", "rl_pair_off"))
        self.assertEqual(self.call(boss, "GET", "phones")[1]["invite"]["why"], "rl_pair_off")

    def test_an_invitation_ends(self):
        self.on()
        me = lambda: {"do": "join", "secret": rr.new_key(), "name": "X"}    # noqa: E731
        first = self.link()
        second = self.link()                                # a new one makes the one before void
        with self.assertRaises(rr.RelayError):
            self.knock(first, me())
        self.p.s.remote_invite_phones = 2
        both = self.link()
        with self.assertRaises(rr.RelayError):
            self.knock(second, me())
        self.assertEqual([self.knock(both, me())[0] for _ in range(3)], [200, 200, 410])
        for end in (self.p.phones.end_invite, self.p.phones.renew_shared, self.p.phones.sign_off_all,
                    lambda: setattr(self.p.s, "remote_relay_pair", False)):
            way = self.link()
            end()
            with self.assertRaises(rr.RelayError):
                self.knock(way, me())
            self.assertEqual(self.relay.invite_link(), "")
        self.assertEqual(self.relay.can_invite(), "rl_pair_off")
        self.assertRaises(rr.RelayError, self.relay.invite)
        self.p.s.remote_relay_pair = True
        self.p.s.remote_relay = False
        self.relay.tick()
        self.assertEqual(self.relay.can_invite(), "rl_state_off")

    @unittest.skipIf(REAL, "only with the stand-in")
    def test_an_old_box_cannot_invite(self):
        self.box.version = 2
        self.on(2)
        self.assertEqual(self.relay.can_invite(), "rl_box_old")

    @unittest.skipIf(REAL, "only with the stand-in")
    def test_a_box_from_before(self):
        """It knows one key for all phones: they go on with it until the box is renewed, then fetch their own."""
        self.box.version = 2
        self.on(2)
        phone = Phone(self.p)
        self.assertEqual(self.call(phone, "GET", "status")[0], 200)
        self.assertEqual(phone.way["access"], self.box.phone_key)
        before = phone.ask("GET", "status")[1]["me"]["road"]
        self.assertTrue(before)
        self.relay.close()
        self.box.version = 3
        self.on()
        self.assertEqual(self.call(phone, "GET", "status")[0], 200)     # the old key still opens the renewed box …
        self.assertNotEqual(phone.ask("GET", "status")[1]["me"]["road"], before)
        phone.way = None
        self.told()
        self.assertEqual(self.call(phone, "GET", "status")[0], 200)     # … and the phone has got one of its own
        self.assertNotEqual(phone.way["access"], self.box.phone_key)


class CommandLineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.addCleanup(cfg.set_data_dir, cfg.DATA_DIR)
        cfg.set_data_dir(Path(tmp.name))
        self.file = Path(tmp.name) / "control.json"
        self.client = mock.patch.object(cli, "_client", lambda: None)
        self.client.start()
        self.addCleanup(mock.patch.stopall)

    def run_cli(self, *words: str) -> tuple[int, str]:
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            code = cli.main(["phones", *words])
        return code, said.getvalue()

    def fill(self, phones) -> list[str]:
        return [phones.join({"secret": rr.new_key(), "name": name}, ph.Who("", ph.CONTROL))["id"] for name in ("Pixel", "Tablet")]

    def test_without_a_running_program(self):
        s = cfg.Settings(remote_token=CODE, remote_pair_secret=SECRET)
        phones = cli._phone_list(s)
        one, two = self.fill(phones)
        phones._data["phones"][0]["patch"] = "2020-01-05"
        phones._changed()
        phones.tick()
        cfg.save_settings(s)
        code, text = self.run_cli()
        self.assertEqual(code, 0)
        self.assertEqual(text.count("security update 2020-01-05 (out of date)"), 1)
        self.assertTrue(one in text and "Tablet" in text and "shared" in text)
        self.assertEqual(self.run_cli("role", "pixel", "read")[0], 0)
        self.assertNotEqual(cfg.load_settings().remote_token, CODE)     # it knew the shared code, which may do more
        self.assertEqual(self.run_cli("rename", two, "Mum's")[0], 0)
        self.assertEqual(self.run_cli("remove", "Mum's")[0], 0)
        left = ph.parse(cfg.load_settings().remote_phones)
        self.assertEqual([(p["id"], p["role"]) for p in left["phones"]], [(one, "read")])
        self.assertEqual([p["id"] for p in left["out"]], [two])
        for words in (("remove", "Mum's"), ("remove",), ("role", "Pixel"), ("role", "Pixel", "king")):
            self.assertEqual(self.run_cli(*words)[0], cli.EXIT_USAGE, words)
        self.assertNotIn(left["phones"][0]["secret"], self.run_cli("--json")[1])

    def test_with_the_running_program(self):
        p = Program(self, tls=False)
        one, two = self.fill(p.phones)
        server = control.ControlServer(p.bridge, kind="window", file=self.file, phones=p.phones)
        server.start()
        self.addCleanup(server.stop)
        mock.patch.object(cli, "_client", lambda: control.ControlClient(self.file)).start()
        self.assertIn(two, self.run_cli()[1])
        self.assertEqual(self.run_cli("remove", "Pixel")[0], 0)
        self.assertEqual(self.run_cli("role", two, "admin")[0], 0)
        self.assertEqual([(r["id"], r["role"]) for r in p.phones.rows()], [(two, "admin")])
        before = p.s.remote_token
        self.assertEqual(self.run_cli("remove", "shared")[0], 0)
        self.assertNotEqual(p.s.remote_token, before)
        self.assertFalse(server.dispatch("phones", {"do": "dance"})["ok"])
        said = io.StringIO()
        pair = lambda: cli.main(["relay", "pair"])          # noqa: E731
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            server.relay = types.SimpleNamespace(invite=mock.Mock(side_effect=rr.RelayError("off", "not set up")))
            self.assertEqual(pair(), cli.EXIT_FAILED)
            self.assertIn("not set up", said.getvalue())
            server.relay.invite = lambda: p.phones.invite() and "https://box.example/#a=1&i=2"
            self.assertEqual(pair(), 0)
            self.assertIn("https://box.example/#a=1&i=2", said.getvalue())
            self.assertIn("lets in: 1", said.getvalue())
            mock.patch.object(cli, "_client", lambda: None).start()
            self.assertEqual(pair(), cli.EXIT_FAILED)


@unittest.skipUnless(HAVE_QT, "needs PySide6 and QFluentWidgets")
class WindowTest(unittest.TestCase):
    def test_the_list_in_the_settings(self):
        if sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
            os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication
        from steam_idle.i18n import Translator
        from steam_idle.qt_ui import part_phones, window
        app = QApplication.instance() or QApplication([])
        for p in (mock.patch.object(window.MainWindow, "_begin", lambda _self: None),
                  mock.patch.object(window, "save_settings", lambda _s: None)):
            p.start()
            self.addCleanup(p.stop)
        win = window.MainWindow(cfg.Settings(language="en", remote_token=CODE), Translator("en"))

        def end_window() -> None:
            win._leaving = True
            win.close()
            win.deleteLater()
            app.processEvents()
        self.addCleanup(end_window)
        engine = win.live.engine
        engine.post = lambda fn: fn()
        engine._push_save = lambda **values: vars(engine.settings).update(values)
        win.show()
        win.switchTo(win.settings_page)
        win.settings_page.open("remote")
        part = win.settings_page.pages["remote"].parts()["phones"]
        part.tick()
        self.assertEqual((part.lines, part.none.isHidden()), ({}, False))
        one, two = (engine.phones.join({"secret": rr.new_key(), "name": name}, ph.Who("", ph.CONTROL))["id"] for name in ("<b>A</b>", "B"))
        engine.phones.touch("", "home")
        part.tick()
        self.assertEqual((set(part.lines), part.none.isHidden()), ({one, two, ph.SHARED}, True))
        box = part.boxes[one]
        part.tick()
        self.assertIs(part.boxes[one], box)                         # an open list is not pulled away
        today = datetime.date.today()
        for days, start in ((5, "security update "), (200, "⚠ security update ")):
            engine.phones._find(one)["patch"] = (today - datetime.timedelta(days)).isoformat()
            part.tick()
            words = part.lines[one].text().split(" · ")
            self.assertTrue(words[-1].startswith(start), words)
            self.assertEqual(words[-1].endswith(", out of date"), days == 200)
            self.assertNotIn("security", part.lines[two].text())
        engine.settings.remote_patch_show = False
        part.tick()
        self.assertNotIn("security", part.lines[one].text())
        with mock.patch.object(part_phones, "ask", lambda *_a: False):
            box.setCurrentIndex(2)
            self.assertEqual({r["role"] for r in engine.phones.rows()}, {"control"})
            self.assertEqual(part.boxes[one].currentIndex(), 1)
        with mock.patch.object(part_phones, "ask", lambda *_a: True):
            part.boxes[one].setCurrentIndex(2)
            part._remove(next(r for r in engine.phones.rows() if r["id"] == two))
        self.assertEqual([(r["id"], r["role"]) for r in engine.phones.rows()], [(one, "admin")])
        self.assertNotEqual(engine.settings.remote_token, CODE)


if __name__ == "__main__":
    unittest.main()
