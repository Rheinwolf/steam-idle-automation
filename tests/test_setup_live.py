"""A Setup updates the running program (v4.1.5): the talk between the two, and the texts and names both sides share."""
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import config as cfg, handoff, self_update, setup_live  # noqa: E402
from steam_idle.setup_live import FileSigns, SetupLive, read_request  # noqa: E402

TOKEN = "20261222050000123"


def names(folder: Path) -> list[str]:
    signs = FileSigns(folder)
    return sorted(p.name for p in signs.dir.iterdir()) if signs.dir.is_dir() else []


class SetupLiveTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "program"
        self.folder.mkdir()
        self.baton = Path(tmp.name) / "update_handoff_python.json"
        self.signs = FileSigns(self.folder)
        self.gone = False
        self.live = SetupLive(self_update.CopyInfo(self_update.KIND_FOLDER, self.folder / "app", self.folder),
                              self.signs, gone=lambda _pid: self.gone)

    def ask(self, token=TOKEN, **extra):
        self.signs.dir.mkdir(exist_ok=True)
        self.signs.request_file.write_text(json.dumps({"v": 1, "pid": 4242, "token": token, **extra}), encoding="utf-8")

    def test_the_sign_follows_the_setting(self):
        me = os.getpid()
        self.assertIsNone(self.live.tick(False))
        self.assertEqual(names(self.folder), [])
        self.assertIsNone(self.live.tick(True))
        self.assertEqual(names(self.folder), [f"Live-{me}"])
        self.live.tick(False)
        self.assertEqual(names(self.folder), [])
        self.ask()
        self.assertIsNone(self.live.tick(False), "switched off: the Setup asks the user as before")

    def test_request_is_answered_once(self):
        self.live.tick(True)
        self.ask(version="4.1.6")
        request = self.live.tick(True)
        self.assertEqual((request.pid, request.token, request.version), (4242, TOKEN, "4.1.6"))
        self.assertIn(f"Heard-{os.getpid()}-{TOKEN}", names(self.folder))
        self.assertIsNone(self.live.tick(True))
        self.live.refuse()
        self.assertNotIn(f"Heard-{os.getpid()}-{TOKEN}", names(self.folder))
        self.assertIsNone(self.live.tick(True), "a refused request must not come again")
        self.ask(token=TOKEN + "9")
        self.assertIsNotNone(self.live.tick(True), "the next Setup may ask")

    def test_nonsense_and_old_requests_are_ignored(self):
        self.live.tick(True)
        for text in ("", "[]", "{", '{"pid": 1}', '{"pid": -5, "token": "12345678"}', '{"pid": 1, "token": "../../x1234"}',
                     '{"pid": "x", "token": "12345678"}'):
            self.signs.request_file.write_text(text, encoding="utf-8")
            self.assertIsNone(read_request(self.signs.request_file), text)
            self.assertIsNone(self.live.tick(True), text)
        self.gone = True
        self.ask()
        self.assertIsNone(self.live.tick(True), "left behind by a Setup that is not there any more")

    def wait(self, minutes=10, on_sleep=lambda step: None):
        clock = SimpleNamespace(now=0.0, steps=0)

        def sleep(seconds):
            clock.now += seconds
            clock.steps += 1
            on_sleep(clock.steps)

        self.live.tick(True)
        self.ask()
        self.assertIsNotNone(self.live.tick(True))
        why = self.live.stand_by(self.baton, minutes, sleep=sleep, clock=lambda: clock.now)
        self.assertEqual([n for n in names(self.folder) if n != "request.json"], [], "no sign is left behind")
        self.assertIsNone(self.live.request)
        return why, clock.now

    def test_waits_until_the_request_is_gone(self):
        seen = []

        def step(n):
            seen.extend(names(self.folder))
            if n == 5:
                self.signs.request_file.unlink()

        why, _ = self.wait(on_sleep=step)
        self.assertEqual(why, "the Setup is done")
        self.assertIn(f"Ready-{os.getpid()}-{TOKEN}", seen)

    def test_comes_back_when_the_setup_crashed(self):
        why, _ = self.wait(on_sleep=lambda n: setattr(self, "gone", n >= 3))
        self.assertEqual(why, "the Setup ended early")

    def test_comes_back_after_the_longest_wait(self):
        why, waited = self.wait(minutes=2)
        self.assertEqual(why, "the longest wait is over")
        self.assertAlmostEqual(waited, 120, delta=1)

    def test_wait_setting_is_kept_in_its_limits(self):
        for raw, want in ((0, 1), (999, 60), ("7", 7), ("x", 10), (None, 10)):
            self.assertEqual(setup_live.clamp_wait(raw), want)
        self.assertEqual(cfg.Settings().setup_live_wait_minutes, setup_live.WAIT_MINUTES)
        self.assertTrue(cfg.Settings().setup_live_update)

    def test_a_long_setup_does_not_let_the_games_expire(self):
        """Hand-over 10 minutes, games 5 minutes: both get new time as long as the program waits."""
        stop = Path(tempfile.gettempdir()) / f"stop_{os.getpid()}"
        self.addCleanup(handoff.remove_worker_files, stop)
        me = os.getpid()
        rec = handoff.HandoffJob(mode="idle", appid=480, name="Spacewar", pid=me, created=handoff.pid_created(me),
                                 stop_file=str(stop), seconds=60.0, started_wall=1.0)
        old = time.time() - 3000
        handoff.save_app_handoff(self.baton, handoff.Handoff("python", me, old, "4.1.5", [rec], ["playtime"]))
        handoff.write_worker_handoff(stop, old)
        self.assertIsNone(handoff.load_app_handoff(self.baton, "python", consume=False), "would be too old")
        self.wait(on_sleep=lambda _n: self.signs.request_file.unlink(missing_ok=True))
        kept = handoff.load_app_handoff(self.baton, "python", consume=False)
        self.assertEqual(([j.appid for j in kept.jobs], kept.modes), ([480], ["playtime"]))
        self.assertTrue(handoff.owner_alive(0, handoff.handoff_path(stop)))

    def test_only_a_program_folder_can_be_updated(self):
        for kind in (self_update.KIND_ONEFILE, self_update.KIND_SOURCE):
            live = SetupLive(self_update.CopyInfo(kind, self.folder / "x.exe", self.folder))
            self.assertIsNone(live.signs)
            self.assertIsNone(live.tick(True))

    def test_start_is_tried_again(self):
        calls = []

        def launch(cmd):
            calls.append(cmd)
            if len(calls) < 3:
                raise OSError("in use")

        self.live.start_again(launch=launch, sleep=lambda _s: None)
        self.assertEqual(calls[-1], [str(self.folder / "app"), "--after-update", str(os.getpid())])
        self.assertEqual(len(calls), 3)
        with self.assertRaises(OSError):
            self.live.start_again(launch=mock.Mock(side_effect=OSError("no")), sleep=lambda _s: None)

    @unittest.skipUnless(sys.platform.startswith("linux"), "the signs are files on Linux")
    def test_two_real_processes(self):
        """A stand-in for the program and this test as the Setup; the 'new version' writes a file."""
        app, proof = self.folder / "app", self.folder.parent / "proof.txt"
        app.write_text("#!/bin/sh\necho old\n", encoding="utf-8")
        app.chmod(0o700)
        code = ("import sys, time\nfrom pathlib import Path\nfrom steam_idle import self_update as s, setup_live as l\n"
                "f = Path(sys.argv[1])\nlive = l.SetupLive(s.CopyInfo(s.KIND_FOLDER, f / 'app', f))\n"
                "while live.tick(True) is None: time.sleep(0.05)\n"
                "live.stand_by(f.parent / 'none.json', 1)\nlive.start_again()\n")
        prog = subprocess.Popen([sys.executable, "-c", code, str(self.folder)],
                                env={**os.environ, "PYTHONPATH": str(ROOT / "src")})
        self.addCleanup(prog.kill)

        def until(name):
            end = time.monotonic() + 20
            while time.monotonic() < end and name not in names(self.folder):
                time.sleep(0.05)
            self.assertIn(name, names(self.folder))

        until(f"Live-{prog.pid}")
        self.signs.request_file.write_text(json.dumps({"v": 1, "pid": os.getpid(), "token": TOKEN}), encoding="utf-8")
        until(f"Heard-{prog.pid}-{TOKEN}")
        until(f"Ready-{prog.pid}-{TOKEN}")
        app.unlink()
        app.write_text(f'#!/bin/sh\necho "$@" > "{proof}.tmp" && mv "{proof}.tmp" "{proof}"\n', encoding="utf-8")
        app.chmod(0o700)
        self.assertIsNone(prog.poll(), "it waits as long as the request is there")
        self.signs.request_file.unlink()
        self.assertEqual(prog.wait(20), 0)
        end = time.monotonic() + 10
        while time.monotonic() < end and not proof.exists():
            time.sleep(0.05)
        self.assertEqual(proof.read_text(encoding="utf-8").strip(), f"--after-update {prog.pid}")
        self.assertFalse(self.signs.dir.exists())


class SharedNamesTest(unittest.TestCase):
    """Program and Setups are built apart; a name changed on one side only would silently end the talk."""
    def test_same_names_everywhere(self):
        isi = (ROOT / "packaging" / "close_running.isi").read_text(encoding="utf-8")
        dart = (ROOT / "flutter_preview" / "lib" / "core" / "setup_live.dart").read_text(encoding="utf-8")
        linux = (ROOT / "packaging" / "linux_setup.py").read_text(encoding="utf-8")
        window = (ROOT / "installer_ui" / "lib" / "backend_io.dart").read_text(encoding="utf-8")
        for text in (isi, dart):
            self.assertIn(setup_live.REQUEST_NAME, text)
        for text in (dart, linux):
            self.assertIn(setup_live.LIVE_DIR_SUFFIX, text)
        for text in (isi, window):
            self.assertIn("Global\\SiaLive-", text)
        self.assertIn("Global\\\\Sia", dart)
        for sign in ("Live-", "Heard-", "Ready-"):
            self.assertIn(f"Global\\Sia{sign}", isi)
            self.assertIn(sign, dart)
            self.assertIn(sign, linux)


if __name__ == "__main__":
    unittest.main()
