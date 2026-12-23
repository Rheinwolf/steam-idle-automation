"""Push messages to the phone (v4.3.1): options, what is sent when, retries and the offline alarm."""
from __future__ import annotations

import io
import json
import re
import tempfile
import time
import unittest
import urllib.error
from pathlib import Path

from steam_idle import config as cfg, i18n, i18n_push, phone_push as pp, secret_box
from steam_idle.debug_log import _SENSITIVE_SETTINGS

NIGHT = time.mktime((2026, 12, 23, 23, 30, 0, 0, 0, -1))
NOON = time.mktime((2026, 12, 23, 12, 0, 0, 0, 0, -1))


def refused(code: int):
    return urllib.error.HTTPError("https://x", code, "", {}, io.BytesIO(b""))


class Rig:
    """The module with a fake server, a fake clock and a program that can be switched."""

    def __init__(self, **options) -> None:
        self.s = cfg.Settings(push_enabled=True, push_topic="sia-test", push_collect_minutes=0)
        for key, value in options.items():
            setattr(self.s, key, value)
        self.now, self.mono = NOON, 0.0
        self.calls: list[tuple[str, str, dict, dict]] = []
        self.fail: list[Exception] = []
        self.log: list[str] = []
        self.dir = tempfile.TemporaryDirectory()
        self.status = {"playtime": {"running": False, "open": 3}, "achievements": {}, "free": {}, "active": []}
        self.push = self.make()

    def make(self) -> pp.PhonePush:
        return pp.PhonePush(lambda: self.s, lambda: i18n.Translator("en"), lambda: json.loads(json.dumps(self.status)),
                            lambda **v: [setattr(self.s, k, x) for k, x in v.items()], self.log.append,
                            lambda: Path(self.dir.name), opener=self.answer, clock=lambda: self.now)

    def answer(self, request, _timeout) -> bytes:
        if self.fail:
            raise self.fail.pop(0)
        body = json.loads(request.data) if request.data else {}
        self.calls.append((request.get_method(), request.full_url, body, dict(request.headers)))
        return b'{"id":"abc"}'

    def step(self, seconds: float = 11.0) -> None:
        self.now += seconds
        self.mono += seconds
        self.push.tick(self.mono)
        self.settle()
        self.push.tick(self.mono + 0.5)

    def settle(self) -> None:
        """Until the sending thread has nothing to do at this time of the clock."""
        end = time.monotonic() + 5
        while time.monotonic() < end:
            p = self.push
            with p._cond:
                p._cond.notify_all()
                if p._thread is None or self.now < p._retry_at or not (p._queue or p._alarm_due(self.now)):
                    return
            time.sleep(0.005)
        raise AssertionError("the sending thread hangs")

    def texts(self) -> list[str]:
        return [b["message"] for m, _u, b, _h in self.calls if m == "POST" and "delay" not in b]

    def alarms(self) -> list[dict]:
        return [b for _m, _u, b, _h in self.calls if "delay" in b]

    def deleted(self) -> list[str]:
        return [u for m, u, _b, _h in self.calls if m == "DELETE"]


class OptionTests(unittest.TestCase):
    def test_nonsense_becomes_the_default(self) -> None:
        o = pp.options_from({"push_enabled": "yes", "push_offline_minutes": 1, "push_priority": 99, "push_tell": "all",
                             "push_server": "ftp://x", "push_topic": "a b", "push_token": "ä"})
        self.assertFalse(o["push_enabled"])
        self.assertEqual((o["push_offline_minutes"], o["push_priority"]), (20, 5))
        self.assertEqual(o["push_tell"], list(pp.DEFAULT_TELL))
        self.assertEqual((o["push_server"], o["push_topic"], o["push_token"]), (pp.DEFAULT_SERVER, "", ""))

    def test_defaults_are_those_of_the_settings(self) -> None:
        s = cfg.Settings()
        self.assertEqual(pp.options_from({}), {k: getattr(s, k) for k in pp.options_from({})})

    def test_server_names(self) -> None:
        self.assertEqual(pp.clean_server("ntfy.example.org/"), "https://ntfy.example.org")
        self.assertEqual(pp.clean_server("http://10.0.0.5:8080/push"), "http://10.0.0.5:8080/push")
        for bad in ("", "https://", "https://u:p@x.org", "https://x.org?a=1", "https://x.org:99999", "https://x y"):
            self.assertEqual(pp.clean_server(bad), "", bad)

    def test_topics_are_random_and_valid(self) -> None:
        topics = {pp.new_topic() for _ in range(200)}
        self.assertEqual(len(topics), 200)
        self.assertTrue(all(pp.valid_topic(t) and re.fullmatch(r"sia(-[a-z2-9]{4}){4}", t) for t in topics))

    def test_channel_and_token_are_secrets(self) -> None:
        for key in ("push_topic", "push_token"):
            self.assertIn(key, secret_box.SECRET_KEYS)
            self.assertIn(key, _SENSITIVE_SETTINGS)

    def test_link_for_android(self) -> None:
        self.assertEqual(pp.subscribe_url("https://ntfy.sh", "sia-a"), "ntfy://ntfy.sh/sia-a")
        self.assertEqual(pp.subscribe_url("http://pc:80", "sia-a"), "ntfy://pc:80/sia-a?secure=false")

    def test_quiet_hours_over_midnight(self) -> None:
        o = pp.options_from({"push_quiet": True, "push_priority": 4})
        self.assertEqual([pp.quiet_at(o, h) for h in (21, 22, 3, 7, 8)], [False, True, True, True, False])
        self.assertEqual(pp.priority_for("game", o, NIGHT), 2)
        self.assertEqual(pp.priority_for("game", o, NOON), 4)
        self.assertEqual(pp.priority_for("offline", o, NIGHT), 2)
        self.assertEqual(pp.priority_for("offline", {**o, "push_alarm_loud": True, "push_priority": 1}, NIGHT), 4)

    def test_long_texts_are_cut_between_letters(self) -> None:
        text = pp._cut("ä" * 3000)
        self.assertLessEqual(len(text.encode()), 3510)
        self.assertTrue(text.endswith("ä …"))

    def test_every_language_has_the_same_placeholders(self) -> None:
        for texts, keys in ((i18n_push.TEXTS, i18n_push.KEYS), (i18n_push.PHONE_TEXTS, i18n_push.PHONE_KEYS)):
            for key in keys:
                wanted = set(re.findall(r"{\w+}", texts["en"][key]))
                for lang in i18n.LANGUAGE_NAMES:
                    self.assertEqual(set(re.findall(r"{\w+}", texts[lang][key])), wanted, (lang, key))


class PushTests(unittest.TestCase):
    def rig(self, **options) -> Rig:
        r = Rig(**options)
        self.addCleanup(r.dir.cleanup)
        self.addCleanup(lambda: r.push.close(wait=2))
        return r

    def test_off_means_silence(self) -> None:
        r = self.rig(push_enabled=False, push_topic="")
        r.step()
        r.status["playtime"]["running"] = True
        r.step()
        r.push.notice("Sale", "now")
        self.assertFalse(r.push.send("notice", "a", "b"))
        r.step()
        self.assertEqual((r.calls, r.s.push_topic), ([], ""))
        self.assertEqual(r.push.line(), "off")

    def test_switching_on_makes_a_channel(self) -> None:
        r = self.rig(push_topic="")
        r.step()
        self.assertTrue(pp.valid_topic(r.s.push_topic))

    def test_messages_of_a_run(self) -> None:
        r = self.rig(push_tell=["game", "finished", "started"], push_token="tk_1")
        r.step()
        r.status["playtime"]["running"] = True
        r.status["active"] = [{"mode": "playtime", "appid": 1, "name": "Portal", "progress": 1.0}]
        r.step()
        r.status["active"] = []
        r.status["playtime"] = {"running": False, "open": 0}
        r.step()
        self.assertEqual(r.texts(), ["Playtime: started", "Portal reached its goal", "Playtime: finished, nothing left to do"])
        method, url, body, headers = r.calls[0]
        self.assertEqual((method, url, body["topic"], body["click"]), ("POST", "https://ntfy.sh/", "sia-test", pp.CLICK))
        self.assertEqual(headers["Authorization"], "Bearer tk_1")
        self.assertEqual(r.push.state()["sent_today"], 3)

    def test_finished_games_are_collected(self) -> None:
        r = self.rig(push_collect_minutes=5, push_tell=["game", "free"])
        for left in (("A", "B", "C"), ("B", "C"), ("C",), ()):
            r.status["active"] = [{"mode": "playtime", "appid": n, "name": n, "progress": 1} for n in left]
            r.status["free"] = {"claimed_session": 3 - len(left)}
            r.step()
        self.assertEqual(r.texts(), [])
        r.step(300)
        self.assertEqual(r.texts(), ["3 games reached their goal: A, B, C", "New free packages: 3"])

    def test_names_can_stay_out(self) -> None:
        r = self.rig(push_names=False, push_tell=["game"], push_click=False)
        r.status["active"] = [{"mode": "playtime", "appid": 1, "name": "Secret Game", "progress": 1}]
        r.step()
        r.status["active"] = []
        r.step()
        self.assertEqual(r.texts(), ["Games that reached their goal: 1"])
        self.assertNotIn("click", r.calls[0][2])

    def test_the_alarm_is_pushed_back_and_taken_away(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        first = r.alarms()[0]
        self.assertEqual((first["delay"], first["sequence_id"], first["priority"]), ("30m", pp.ALARM_ID, 4))
        r.step(60)
        self.assertEqual(len(r.alarms()), 1)
        r.step(15 * 60)
        self.assertEqual(len(r.alarms()), 2)
        r.status["playtime"]["running"] = False
        r.step()
        self.assertEqual(r.deleted(), ["https://ntfy.sh/sia-test/sia-offline"])
        self.assertEqual(r.push.state()["alarm_at"], 0)

    def test_after_the_alarm_rang_the_phone_hears_that_all_is_well(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        r.step(3600)
        self.assertEqual(r.texts(), ["The PC is reachable again"])

    def test_closing_takes_the_alarm_away_but_an_update_leaves_it(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        r.push.close(update=True)
        self.assertEqual(r.deleted(), [])
        r.push = r.make()           # the next version, its runs are not back yet
        r.status["playtime"]["running"] = False
        r.step()
        self.assertEqual(r.deleted(), [])
        r.push.close()
        self.assertEqual(len(r.deleted()), 1)
        self.assertEqual(json.loads((Path(r.dir.name) / pp.STATE_FILE_NAME).read_text())["alarm_at"], 0)

    def test_an_old_alarm_goes_when_no_run_comes_back(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        r.push.close(update=True)
        r.push = r.make()
        r.status["playtime"]["running"] = False
        r.step()
        r.step(pp.GRACE_SECONDS + 1)
        self.assertEqual(len(r.deleted()), 1)

    def test_a_new_channel_takes_the_alarm_along(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        r.s.push_topic = "sia-new"
        r.push.options_changed()
        r.settle()
        r.step()
        self.assertEqual(r.deleted(), ["https://ntfy.sh/sia-test/sia-offline"])
        self.assertEqual(r.alarms()[-1]["topic"], "sia-new")

    def test_switching_off_takes_the_alarm_away(self) -> None:
        r = self.rig(push_tell=["offline"])
        r.status["playtime"]["running"] = True
        r.step()
        r.push.action("push_off")
        r.settle()
        self.assertEqual(len(r.deleted()), 1)
        r.step()
        self.assertEqual(len(r.alarms()), 1)

    def test_no_network_is_tried_again(self) -> None:
        r = self.rig(push_tell=["notice"])
        r.step()
        r.fail = [urllib.error.URLError(ConnectionRefusedError()), refused(502)]
        done: list[bool] = []
        self.assertTrue(r.push.send("notice", "Sale", "It begins", done.append))
        r.settle()
        self.assertIn("ConnectionRefusedError", r.push.line())
        r.step(16)
        r.step(61)
        self.assertEqual((r.texts(), done), (["It begins"], [True]))
        self.assertEqual(r.calls[0][2]["title"], "Steam Idle: Sale")
        self.assertEqual(len(r.log), 1)

    def test_a_late_message_names_its_time(self) -> None:
        r = self.rig(push_tell=["notice"])
        r.fail = [refused(429)]
        r.push.notice("", "x")
        r.settle()
        self.assertEqual(r.push.state()["error"], "quota")
        r.step(3601)
        self.assertRegex(r.texts()[0], r"^x \(12:00\)$")

    def test_old_and_refused_messages_are_given_up(self) -> None:
        r = self.rig(push_tell=["notice"])
        done: list[bool] = []
        r.fail = [refused(400)]
        r.push.send("notice", "", "bad", done.append)
        r.settle()
        self.assertEqual(done, [False])
        r.step(3601)
        r.fail = [refused(403)]
        r.push.send("notice", "", "old", done.append)
        r.settle()
        r.step(pp.MAX_AGE + 1)
        self.assertEqual((done, r.texts()), ([False, False], []))

    def test_daily_limit(self) -> None:
        r = self.rig(push_day_max=2, push_tell=["notice"])
        for i in range(4):
            r.push.notice("", str(i))
            r.step()
        self.assertEqual(r.texts(), ["0", "1"])
        self.assertIn("midnight", r.push.line())
        r.now += 24 * 3600
        r.push.notice("", "next day")
        r.step()
        self.assertEqual(r.texts()[-1], "next day")

    def test_a_test_goes_out_even_when_switched_off(self) -> None:
        r = self.rig(push_enabled=False, push_topic="")
        r.push.test()
        r.settle()
        self.assertEqual(r.texts(), ["It works! Messages from the PC now arrive here."])
        self.assertTrue(r.s.push_topic)
        r.fail = [urllib.error.URLError(OSError())]
        r.push.test()
        r.settle()
        self.assertFalse(r.push.state()["sending"])
        self.assertEqual(r.push.state()["error"], "net")

    def test_some_other_web_page_is_no_success(self) -> None:
        with self.assertRaises(pp.PushError) as got:
            pp.call(pp.options_from({}), "POST", body={}, opener=lambda *_a: b"<html>")
        self.assertEqual(got.exception.code, "http")

    def test_the_phone_only_learns_the_channel_over_an_encrypted_line(self) -> None:
        r = self.rig()
        r.step()
        self.assertEqual(r.push.answer(False)["topic"], "")
        self.assertEqual(r.push.answer(True)["subscribe"], "ntfy://ntfy.sh/sia-test")
        self.assertNotIn("sia-test", json.dumps(r.push.answer(False)))
        self.assertIsNone(r.push.action("playtime_start"))


if __name__ == "__main__":
    unittest.main()
