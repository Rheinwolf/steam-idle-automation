"""Automatic updates (v1.7.7): when to look, the good moment, and the one permission for Program Files."""
import io
import json
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import i18n, self_update, update_auto as ua, update_permission as up, update_tools, updater  # noqa: E402
from steam_idle import update_push, update_watch as uw  # noqa: E402
from steam_idle.config import Settings, load_settings  # noqa: E402

SHARED = json.loads((ROOT / "tests/fixtures/shared/update_auto.json").read_text(encoding="utf-8"))


def opts(**changed):
    return updater.options_from({**updater.OPTIONS, **changed})


def release(version, unfinished=False):
    return updater.ReleaseInfo(version=version, page_url="", notes="", assets={}, digests={}, unfinished=unfinished)


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)


class RulesTest(unittest.TestCase):
    def test_good_moment(self):
        for case in SHARED["decide"]:
            with self.subTest(case):
                self.assertEqual(ua.decide(opts(**case["opts"]), ua.Facts(**case["facts"])), case["want"])

    def test_free_packages_never_hold_an_update_up_for_good(self):
        for case in SHARED["free"]:
            with self.subTest(case["why"]), tempfile.TemporaryDirectory() as tmp:
                now = [1000.0]
                auto = ua.Auto(Path(tmp), clock=lambda: now[0])
                for seconds, state, want in case["steps"]:
                    now[0] = 1000.0 + seconds
                    self.assertIs(auto.free_blocks(state), want, (seconds, state))

    def test_next_look(self):
        for case in SHARED["next"]:
            with self.subTest(case):
                got = uw.next_look(opts(**case["opts"]), datetime.fromisoformat(case["last"]), case.get("told", False))
                self.assertEqual(got.isoformat(), case["want"])

    def test_options_that_change_nothing_are_grey(self):
        for case in SHARED["fits"]:
            with self.subTest(case["opts"]):
                o = opts(**case["opts"])
                self.assertEqual(sorted(k for k in updater.OPTIONS if not ua.fits(k, o, case["looking"])), case["off"])

    def test_level_of_older_settings(self):
        for case in SHARED["mode"]:
            with self.subTest(case):
                self.assertEqual(ua.mode_from(case["raw"]), case["want"])

    def test_every_choice_has_a_text(self):
        for key, values in updater.CHOICES.items():
            for name in (key, *(f"{key}_{v}" for v in values)):
                self.assertNotEqual(i18n.Translator("de")(name), name)
        for key in updater.OPTIONS:
            self.assertNotEqual(i18n.Translator("de")(key), key)


class SettingsTest(Folder):
    def load(self, **data):
        path = self.dir / "config.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return load_settings(path)

    def test_hours_of_older_versions_are_kept(self):
        s = self.load(update_check_hours=12)
        self.assertEqual((s.update_check_every, s.update_check_unit, s.update_mode), (12, "hours", "load"))
        s = self.load(update_check_hours=12, update_check_every=2, update_check_unit="weeks")
        self.assertEqual((s.update_check_every, s.update_check_unit), (2, "weeks"))

    def test_nonsense_falls_back(self):
        s = self.load(update_check_every=0, update_check_unit="years", update_push_rest_hours=999, update_check_plan=3, update_mode="maybe")
        self.assertEqual((s.update_check_every, s.update_check_unit, s.update_push_rest_hours, s.update_check_plan, s.update_mode),
                         (1, "hours", 168, "every", "load"))

    def test_fixed_time_of_day_becomes_the_interval_next_to_it(self):
        s = self.load(update_check_plan="clock", update_check_hour=3, update_check_every=5, update_check_unit="minutes")
        self.assertEqual((s.update_check_plan, uw.interval_minutes(update_tools.options(s))), ("every", 5))

    def test_level_moves_the_old_switch_along(self):
        s = Settings()
        update_tools.set_mode(s, "off")
        self.assertFalse(s.update_auto_download)
        self.assertTrue(ua.looks(s))        # "off" only means: load nothing
        s.check_updates = False
        self.assertFalse(ua.looks(s))
        update_tools.set_mode(s, "auto")
        self.assertTrue(s.update_auto_download and ua.looks(s))


class WatchTest(Folder):
    def setUp(self):
        super().setUp()
        self.now = datetime(2026, 12, 22, 7, 0)
        self.w = self.watch()

    def watch(self):
        return uw.Watch(self.dir, clock=lambda: self.now)

    def later(self, **t):
        self.now += timedelta(**t)

    def test_interval_survives_a_restart(self):
        o = opts(update_check_start=False, update_check_every=2, update_check_unit="weeks")
        self.assertTrue(self.w.due(o))      # never looked
        self.w.looked(o)
        self.later(days=13)
        self.assertFalse(self.watch().due(o))
        self.assertTrue(self.watch().due(opts()))       # "when the program starts"
        self.later(days=1)
        self.assertTrue(self.watch().due(o))

    def test_failure_is_repeated_soon_and_not_remembered(self):
        o = opts(update_check_every=1, update_check_unit="weeks")
        self.w.looked(o, failed=True)
        self.assertFalse(self.w.due(o))
        self.later(minutes=15)
        self.assertTrue(self.w.due(o))
        self.assertIsNone(self.watch().last)
        fast = opts(update_check_every=1, update_check_unit="minutes")
        self.w.looked(fast, failed=True)
        self.later(minutes=1)
        self.assertTrue(self.w.due(fast))

    def test_version_being_built_is_looked_at_again(self):
        o = opts(update_check_every=1, update_check_unit="months", update_pending_minutes=20)
        self.w.looked(o, building=True)
        self.later(minutes=19)
        self.assertFalse(self.w.due(o))
        self.later(minutes=1)
        self.assertTrue(self.w.due(o))

    def test_clock_set_back_and_broken_file(self):
        o = opts(update_check_start=False)
        self.w.looked(o)
        self.now -= timedelta(days=400)
        self.assertTrue(self.watch().due(o))
        for text in ('{"last": "2026-13-99"}', '{"last": 5}', "[]", '{"last": "2026-01-01T00:00:00+00:00"}'):
            (self.dir / uw.STATE_FILE).write_text(text, encoding="utf-8")
            self.assertIsNone(self.watch().last)

    def test_door_sign_only_for_short_intervals(self):
        fast, slow = opts(update_check_every=1, update_check_unit="minutes"), opts()
        self.assertFalse(self.w.sign_is_enough(fast))       # the first look is a proper one
        self.w.looked(fast)
        self.assertTrue(self.w.sign_is_enough(fast))
        self.assertFalse(self.w.sign_is_enough(slow))
        self.w.looked(fast, building=True)
        self.assertFalse(self.w.sign_is_enough(fast))
        self.w.looked(fast)
        for _ in range(59):
            self.later(minutes=1)
            self.assertTrue(self.w.sign_is_enough(fast))
            self.w.looked(fast, full=False)
        self.later(minutes=1)
        self.assertFalse(self.w.sign_is_enough(fast))       # once an hour it asks properly


class PushTest(Folder):
    """A free service rings when a version is out; the program then looks at GitHub as always (v1.8.5)."""

    def setUp(self):
        super().setUp()
        self.now = datetime(2026, 12, 22, 7, 0)
        self.line = update_push.Line(clock=lambda: self.now)
        self.line.want = lambda on: None            # no real connection
        self.w = uw.Watch(self.dir, clock=lambda: self.now, line=self.line)
        self.o = opts(update_check_plan="push", update_push_spread_seconds=0)

    def say(self, event="keepalive", version=""):
        self.line.hear(json.dumps({"event": event, "time": 1797978171, "message": version}).encode())
        self.w.listen(self.o, True)

    def due_after(self, **t):
        self.now += timedelta(**t)
        return self.w.due(self.o)

    def test_lines(self):
        for case in SHARED["push"]:
            with self.subTest(case["line"]):
                self.assertEqual(list(update_push.read(case["line"].encode())), case["want"])

    def test_open_line_saves_looks_and_a_ring_brings_one(self):
        self.say("open")
        self.w.looked(self.o)
        self.assertFalse(self.due_after(hours=23))
        self.say("message", "0.0.1")                # already have it
        self.assertFalse(self.w.due(self.o))
        self.say("message", "99.0.0")
        self.assertTrue(self.w.due(self.o) and self.w.sign_is_enough(self.o))
        self.w.looked(self.o)
        self.assertFalse(self.due_after(hours=23))
        self.assertTrue(self.due_after(hours=1))    # once a day anyway

    def test_line_down_looks_every_hour(self):
        self.w.looked(self.o)
        self.assertFalse(self.due_after(minutes=59))
        self.assertTrue(self.due_after(minutes=1))
        self.say("open")                            # open again, but nobody knows what was missed before
        self.assertTrue(self.w.due(self.o))
        self.w.looked(self.o)
        self.assertFalse(self.due_after(hours=2))

    def test_short_gap_misses_nothing_a_long_one_does(self):
        self.say("open")
        since = self.line.covered
        for hours, same in ((10, True), (12, False)):
            self.line.open = False
            self.now += timedelta(hours=hours)
            self.say("open")
            self.assertIs(self.line.covered == since, same)

    def test_false_alarms_are_rare_and_cheap(self):
        self.say("open")
        self.w.looked(self.o)
        looks = 0
        for _ in range(3600):
            self.now += timedelta(seconds=1)
            self.say("message", "99.0.0")
            if self.w.due(self.o):
                looks += 1
                self.assertTrue(self.w.sign_is_enough(self.o))      # only the number, not one of the 60 questions
                self.w.looked(self.o, full=False)
        self.assertEqual(looks, 12)

    def test_announced_but_not_visible_yet_is_not_forgotten(self):
        self.say("open")
        self.w.looked(self.o)
        self.say("message", "99.0.0")
        self.w.looked(self.o, full=False)
        self.assertTrue(self.due_after(minutes=60))
        self.w.looked(self.o)
        self.assertFalse(self.due_after(minutes=60))

    def test_other_plan_hears_nothing(self):
        self.o = opts()
        self.w.looked(self.o)
        self.say("message", "99.0.0")
        self.assertFalse(self.w.due(self.o))

    def test_connection(self):
        asked = []

        class Answer(io.BytesIO):
            pass

        def opener(req, timeout):
            asked.append(req.full_url)
            if len(asked) == 1:
                return Answer(b'{"event":"open","time":50}\n{"event":"message","time":60,"message":"2.6.1"}\n')
            if len(asked) == 2:
                raise OSError("no internet")
            done.set()
            return Answer(b"")

        done, waits = threading.Event(), []
        line = update_push.Line(opener=opener, sleep=lambda s: (waits.append(s), time.sleep(0.001)))
        line.want(True)
        self.assertTrue(done.wait(10))
        self.assertEqual(line.take(), "2.6.1")
        line.want(False)
        self.assertEqual(asked[:3], [update_push.URL] + [update_push.URL + "?since=60"] * 2)
        self.assertTrue(all(5 <= w <= update_push.WAIT_MOST for w in waits))
        self.assertEqual((line.open, line.take()), (False, ""))

    def test_release_run_rings_the_same_bell(self):
        text = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn(update_push.URL.removesuffix("/json"), text)


class SignTest(unittest.TestCase):
    def test_number_behind_the_link(self):
        def moved(where, code=302):
            def opener(req, timeout):
                self.assertEqual(req.get_method(), "HEAD")
                raise urllib.error.HTTPError(req.full_url, code, "", {"Location": where}, None)
            return opener

        base = "https://github.com/x/y/releases/"
        self.assertEqual(updater.newest_number(opener=moved(base + "tag/v1.7.8")), "1.7.8")
        self.assertEqual(updater.newest_number(opener=moved(base)), "")
        with self.assertRaises(urllib.error.HTTPError):
            updater.newest_number(opener=moved("", 429))

    def test_known_number_needs_no_question(self):
        seen = updater.Look(None, None, [release("99.0.0"), release("99.1.0", unfinished=True)])
        with mock.patch.object(updater, "look", return_value="asked"):
            for number, want in (("99.0.0", seen), ("98.0.0", seen), ("99.1.0", "asked"), ("", "asked")):
                with mock.patch.object(updater, "newest_number", return_value=number):
                    self.assertIs(update_tools.look(Settings(), seen, True), want)
            self.assertEqual(update_tools.look(Settings(), seen), "asked")


class AutoTest(Folder):
    def setUp(self):
        super().setUp()
        self.now = 1_800_000_000.0
        self.a = self.auto()

    def auto(self):
        return ua.Auto(self.dir, clock=lambda: self.now)

    def tick(self, o, front=False, **facts):
        return self.a.tick(o, self.a.facts("2.6.2", front=front, **facts))

    def test_countdown_later_and_only_once(self):
        o = opts()
        self.assertEqual(self.tick(o, front=True), "wait")
        self.now += 299
        self.assertEqual((self.tick(o), self.a.reason), ("wait", "unused"))
        self.now += 1
        self.assertEqual((self.tick(o), self.a.left), ("count", 30))
        self.now += 12
        self.assertEqual((self.tick(o), self.a.left), ("count", 18))
        self.assertEqual(self.tick(o, dialog=True), "wait")         # starts from the beginning
        self.assertEqual((self.tick(o), self.a.left), ("count", 30))
        self.a.later(o)
        self.assertEqual((self.tick(o), self.a.reason), ("wait", "later"))
        self.now += 4 * 3600
        self.assertEqual(self.tick(o), "count")
        self.now += 30
        self.assertEqual(self.tick(o), "go")
        self.a.remember("2.6.2")
        self.a = self.auto()                # also after a restart: the same version never by itself again
        self.now += 9999
        self.assertEqual((self.tick(o), self.a.reason), ("wait", "tried"))
        self.assertEqual(self.a.tick(opts(update_min_gap_hours=5), self.a.facts("2.6.3", front=False)), "wait")
        self.assertEqual(self.a.reason, "gap")

    def test_without_notice(self):
        self.assertEqual(self.tick(opts(update_install_when="now", update_countdown_seconds=0)), "go")

    def test_age(self):
        t = datetime.fromisoformat("2026-12-22T12:00:00+00:00").timestamp()
        self.assertEqual(ua.age_hours("2026-12-22T06:00:00Z", t), 6)
        self.assertEqual(ua.age_hours("2026-12-23T06:00:00Z", t), 0)
        self.assertIsNone(ua.age_hours("", t))


class PermissionTest(Folder):
    def setUp(self):
        super().setUp()
        self.root = self.dir / "Program Files"
        folder = self.root / "Sam & Max"
        folder.mkdir(parents=True)
        self.copy = self_update.CopyInfo(self_update.KIND_FOLDER, folder / self_update.APP_EXE_NAME, folder)
        self.calls = []

    def run_ok(self, *args, out=b"", code=0):
        self.calls.append(args)
        if "/XML" in args and args[0] == "/Create":
            self.xml = Path(args[args.index("/XML") + 1]).read_text(encoding="utf-16")
        return subprocess.CompletedProcess(args, code, out, b"")

    def test_only_in_program_files(self):
        self.assertTrue(up.protected(self.copy, [str(self.root)]))
        self.assertFalse(up.protected(self.copy, [str(self.dir / "Program")]))
        self.assertFalse(up.protected(self.copy, []))
        self.assertEqual(up.set_main(["on"], self.copy, [str(self.dir / "other")], self.run_ok), self_update.HELPER_BAD_CALL)
        self.assertEqual(self.calls, [])

    def test_task_takes_no_input_and_is_locked(self):
        self.assertEqual(up.set_main(["on"], self.copy, [str(self.root)], self.run_ok), 0)
        self.assertEqual(list(self.copy.folder.iterdir()), [])          # the description is tidied up
        ns = {"t": "http://schemas.microsoft.com/windows/2004/02/mit/task"}
        root = ET.fromstring(self.xml.split("?>", 1)[1])
        text = lambda path: root.find(path, ns).text  # noqa: E731
        self.assertEqual(text(".//t:Command"), str(self.copy.exe))
        self.assertEqual(text(".//t:Arguments"), up.TASK_FLAG)
        self.assertEqual(text(".//t:UserId"), "S-1-5-18")
        self.assertIsNone(root.find("t:Triggers", ns))                  # Windows never starts it by itself
        sd = text(".//t:SecurityDescriptor")
        self.assertTrue(sd.startswith("D:P"))
        self.assertNotIn("WD", sd)
        self.assertIn("(A;;GRGX;;;IU)", sd)                             # start and read, not change
        self.assertTrue(up.granted(self.copy, lambda *a: self.run_ok(*a, out=self.xml.encode())))
        elsewhere = self_update.CopyInfo(self.copy.kind, Path("/other/x.exe"), Path("/other"))
        self.assertFalse(up.granted(elsewhere, lambda *a: self.run_ok(*a, out=self.xml.encode())))
        self.assertFalse(up.granted(self.copy, lambda *a: self.run_ok(*a, code=1)))
        self.assertEqual(up.set_main(["off"], self.copy, [str(self.root)], self.run_ok), 0)
        self.assertIn("/Delete", self.calls[-1])

    def task(self, offer, helper=lambda *_a: 0):
        def get(url, name, sha256):
            self.got = (url, name, sha256)
            folder = Path(tempfile.mkdtemp(dir=self.dir))
            (folder / name).write_bytes(b"zip")
            return folder / name

        with mock.patch.object(self_update, "helper_main", helper):
            code = up.task_main(self.copy, [str(self.root)], lambda has: updater.Look(offer if offer and has(offer) else None), get)
        return code, up.read_result(self.copy.folder)

    def offer(self, digest="ab" * 32):
        r = SimpleNamespace(version="9.9.9", asset_for=lambda _k: ("x-Update.zip", "https://github.com/x"),
                            digests={"x-Update.zip": digest} if digest else {})
        return r

    def test_task_installs_the_newest_checked_file(self):
        code, result = self.task(self.offer())
        self.assertEqual((code, result["code"], result["version"]), (0, 0, "9.9.9"))
        self.assertEqual(self.got[2], "ab" * 32)
        self.assertEqual(self.task(self.offer(digest=""))[0], up.NOTHING_NEW)      # no checksum: not taken
        self.assertEqual(self.task(None)[1]["code"], up.NOTHING_NEW)

        def broken(*_a):
            raise OSError("disk full")
        code, result = self.task(self.offer(), broken)
        self.assertEqual(code, self_update.HELPER_FAILED)
        self.assertIn("disk full", result["detail"])

    def test_window_waits_for_the_answer(self):
        def answers(code, version="9.9.9", detail=""):
            def start():
                (self.copy.folder / up.RESULT_NAME).write_text(
                    json.dumps({"code": code, "version": version, "detail": detail, "time": len(self.calls)}), encoding="utf-8")
                self.calls.append(code)
                return True
            return start

        go = lambda **k: up.install(self.copy, "9.9.9", sleep=lambda _s: None, **k)  # noqa: E731
        self.assertEqual(go(start=answers(0)), self.copy.folder / self_update.APP_EXE_NAME)
        for start in (answers(22, detail="disk full"), answers(0, "9.9.8"), lambda: False):
            with self.assertRaises(self_update.SelfUpdateError):
                go(start=start)
        ticks = iter(range(0, 10**6, 600))
        with self.assertRaises(self_update.SelfUpdateError):        # the task never answers
            go(start=lambda: True, clock=lambda: next(ticks))

    def test_quiet_install_never_asks_windows(self):
        info = release("9.9.9")
        with mock.patch.object(self_update, "detect_copy", return_value=self.copy), \
                mock.patch.object(self_update, "needs_elevation", return_value=True), \
                mock.patch.object(self_update, "install_elevated") as elevated, \
                mock.patch.object(up, "install", side_effect=self_update.SelfUpdateError("no")):
            for given in (False, True):
                with mock.patch.object(up, "granted", return_value=given):
                    with self.assertRaises(self_update.SelfUpdateError):
                        update_tools.install(self.dir / "x.zip", info, quietly=True)
            elevated.assert_not_called()
            with mock.patch.object(up, "granted", return_value=True):
                update_tools.install(self.dir / "x.zip", info)      # a click may ask as before
            elevated.assert_called_once()


if __name__ == "__main__":
    unittest.main()
