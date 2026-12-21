"""Built-in updater without a Setup + games that keep running through the update (v3.6.8)."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
import unittest.mock
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import handoff, self_update, updater  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import AdoptedJob, Scheduler  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


class WorkerOwnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.stop = self.tmp / "stop_10"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_without_handoff_the_old_window_decides(self):
        self.assertTrue(handoff.owner_alive(111, None, alive=lambda pid: pid == 111))
        self.assertFalse(handoff.owner_alive(111, handoff.handoff_path(self.stop), alive=lambda pid: False))

    def test_waits_until_the_deadline_then_new_owner_counts(self):
        handoff.write_worker_handoff(self.stop, deadline=1000.0)
        hf = handoff.handoff_path(self.stop)
        dead = lambda pid: False  # noqa: E731
        self.assertTrue(handoff.owner_alive(111, hf, now=999.0, alive=dead))
        self.assertFalse(handoff.owner_alive(111, hf, now=1001.0, alive=dead))
        self.assertTrue(handoff.claim_worker(self.stop, 222))
        self.assertTrue(handoff.owner_alive(111, hf, now=5000.0, alive=lambda pid: pid == 222))
        self.assertFalse(handoff.owner_alive(111, hf, now=5000.0, alive=lambda pid: pid == 111))
        self.assertEqual(handoff.read_worker_handoff(hf)["deadline"], 1000.0)

    def test_out_file_only_complete_lines(self):
        out = handoff.out_path(self.stop)
        out.write_bytes(b"[10] STATUS running\n[10] half")
        lines, offset = handoff.read_out_lines(self.stop)
        self.assertEqual(lines, ["[10] STATUS running"])
        with open(out, "ab") as fh:
            fh.write(b" line\n[10] STATUS finished\n")
        more, offset = handoff.read_out_lines(self.stop, offset)
        self.assertEqual(more, ["[10] half line", "[10] STATUS finished"])
        self.assertEqual(handoff.final_status_in(lines + more), "finished")
        self.assertEqual(handoff.final_status_in(["STATUS done"]), "finished")  # Flutter worker wording

    def test_app_handoff_round_trip_edition_and_age(self):
        path = handoff.app_handoff_file(self.tmp, "python")
        job = handoff.HandoffJob(mode="idle", appid=10, name="Ten", pid=4242, created="77", stop_file=str(self.stop),
                                 seconds=3600, started_wall=100.0, achievements_total=5)
        handoff.save_app_handoff(path, handoff.Handoff("python", 1, 1000.0, "3.6.7", [job], ["playtime"]))
        self.assertEqual(json.loads(path.read_text())["jobs"][0]["appid"], 10)
        self.assertIsNone(handoff.load_app_handoff(path, "flutter", now=1001.0, consume=False))
        self.assertIsNone(handoff.load_app_handoff(path, "python", now=1000.0 + 3600, consume=False))
        data = handoff.load_app_handoff(path, "python", now=1010.0)
        self.assertEqual(data.jobs_for("idle")[0].achievements_total, 5)
        self.assertEqual(data.modes, ["playtime"])
        self.assertFalse(path.exists())  # read once

    def test_process_stamp(self):
        self.assertTrue(handoff.pid_alive(os.getpid()))
        stamp = handoff.pid_created(os.getpid())
        self.assertTrue(handoff.same_process(os.getpid(), stamp))
        if stamp:
            self.assertFalse(handoff.same_process(os.getpid(), stamp + "1"))
        self.assertFalse(handoff.pid_alive(0))


class StopFileSafetyTests(unittest.TestCase):
    def test_only_own_stop_files_in_the_temp_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = os.path.join(tmp, "stop_440")
            self.assertEqual(handoff.safe_stop_file(good), os.path.realpath(good))
            self.assertTrue(str(handoff.out_path(good)).endswith("stop_440.out"))
            for bad in (os.path.join(tmp, "config.json"), os.path.join(tmp, "..", "stop_1", "..", "x"),
                        os.path.join(os.path.expanduser("~"), "stop_440") if not os.path.realpath(
                            os.path.expanduser("~")).startswith(os.path.realpath(tempfile.gettempdir())) else "/etc/x"):
                with self.assertRaises(OSError):
                    handoff.safe_stop_file(bad)
            # A hand-over file pointing elsewhere is simply not followed.
            self.assertFalse(handoff.claim_worker("/etc/passwd", 1))
            handoff.remove_worker_files("/etc/passwd")  # must not raise


class SelfUpdateFileTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _zip(self, files, name="u.zip"):
        path = self.tmp / name
        with zipfile.ZipFile(path, "w") as zf:
            for rel, data in files.items():
                zf.writestr(rel, data)
        return path

    def test_detect_copy(self):
        exe = self.tmp / "app" / "SteamIdleAutomation.exe"
        self.assertEqual(self_update.detect_copy(frozen=False).kind, self_update.KIND_SOURCE)
        onedir = self_update.detect_copy(True, str(exe), str(exe.parent / "_internal"))
        self.assertEqual((onedir.kind, onedir.folder), (self_update.KIND_FOLDER, exe.parent.resolve()))
        onefile = self_update.detect_copy(True, str(exe), str(self.tmp / "_MEI123"))
        self.assertEqual(onefile.kind, self_update.KIND_ONEFILE)
        self.assertEqual(onefile.folder, exe.parent.resolve() / self_update.FOLDER_NAME)

    def test_unpack_refuses_escaping_names(self):
        bad = self._zip({"../evil.exe": "x", "SteamIdleAutomation.exe": "x"})
        with self.assertRaises(self_update.SelfUpdateError):
            self_update.unpack_zip(bad, self.tmp / "stage")

    def test_unpack_needs_the_program_and_accepts_one_top_folder(self):
        with self.assertRaises(self_update.SelfUpdateError):
            self_update.unpack_zip(self._zip({"readme.txt": "x"}), self.tmp / "s1")
        root = self_update.unpack_zip(self._zip({"App/SteamIdleAutomation.exe": "new", "App/_internal/a.dll": "d"}),
                                      self.tmp / "s2")
        self.assertEqual(root.name, "App")
        self.assertEqual((root / "_internal" / "a.dll").read_text(), "d")

    def test_install_swaps_files_keeps_flag_and_sweeps_later(self):
        folder = self.tmp / "prog"
        (folder / "_internal").mkdir(parents=True)
        (folder / "SteamIdleAutomation.exe").write_text("old")
        (folder / "_internal" / "a.dll").write_text("old")
        (folder / "installed.flag").write_text("installed")
        z = self._zip({"SteamIdleAutomation.exe": "new", "_internal/a.dll": "new", "_internal/b.dll": "new"})
        exe = self_update.install(z, self_update.CopyInfo(self_update.KIND_FOLDER, folder / "SteamIdleAutomation.exe",
                                                          folder))
        self.assertEqual(exe.read_text(), "new")
        self.assertEqual((folder / "_internal" / "b.dll").read_text(), "new")
        self.assertEqual((folder / "installed.flag").read_text(), "installed")
        self.assertEqual((folder / ("SteamIdleAutomation.exe" + self_update.OLD_SUFFIX)).read_text(), "old")
        self.assertFalse(self_update.stage_dir(folder).exists())
        self.assertEqual(self_update.sweep_leftovers(folder), 2)
        self.assertEqual(sorted(p.name for p in folder.rglob("*") if p.is_file()),
                         ["SteamIdleAutomation.exe", "a.dll", "b.dll", "installed.flag"])

    def test_failed_swap_restores_the_old_program(self):
        folder = self.tmp / "prog"
        new = self.tmp / "new"
        for base, text in ((folder, "old"), (new, "new")):
            (base / "_internal").mkdir(parents=True)
            (base / "SteamIdleAutomation.exe").write_text(text)
            (base / "_internal" / "a.dll").write_text(text)
        (new / "z_last.dll").write_text("new")
        calls = {"n": 0}

        def flaky(src, dst):
            calls["n"] += 1
            if Path(src).name == "z_last.dll":
                raise PermissionError("in use")
            os.replace(src, dst)

        with self.assertRaises(self_update.SelfUpdateError):
            self_update.swap_tree(new, folder, replace=flaky)
        self.assertEqual((folder / "SteamIdleAutomation.exe").read_text(), "old")
        self.assertEqual((folder / "_internal" / "a.dll").read_text(), "old")
        self.assertFalse((folder / "z_last.dll").exists())
        self.assertFalse(any(self_update.OLD_SUFFIX in p.name for p in folder.rglob("*")))

    def test_failure_between_set_aside_and_move_in_restores_that_file(self):
        folder = self.tmp / "prog"
        new = self.tmp / "new"
        for base, text in ((folder, "old"), (new, "new")):
            base.mkdir(parents=True)
            (base / "a.dll").write_text(text)
            (base / "b.dll").write_text(text)

        def flaky(src, dst):
            if Path(src).parent == new and Path(src).name == "b.dll":
                raise PermissionError("locked")  # b.dll was already set aside
            os.replace(src, dst)

        with self.assertRaises(self_update.SelfUpdateError):
            self_update.swap_tree(new, folder, replace=flaky)
        self.assertEqual((folder / "a.dll").read_text(), "old")
        self.assertEqual((folder / "b.dll").read_text(), "old")
        self.assertFalse(any(self_update.OLD_SUFFIX in p.name for p in folder.rglob("*")))

    def test_old_portable_is_only_deleted_next_to_the_new_folder(self):
        base = self.tmp / "games"
        folder = base / self_update.FOLDER_NAME
        folder.mkdir(parents=True)
        exe = folder / self_update.APP_EXE_NAME
        exe.write_text("x")
        old = base / "SteamIdleAutomation-v3.6.7-Python-Tkinter-Portable.exe"
        old.write_text("x")
        self.assertEqual(self_update.old_onefile_beside(old, exe), Path(os.path.realpath(old)))
        elsewhere = self.tmp / "SteamIdleAutomation-v3.6.7-Python-Tkinter-Portable.exe"
        self.assertIsNone(self_update.old_onefile_beside(elsewhere, exe))
        self.assertIsNone(self_update.old_onefile_beside(base / "notes.exe", exe))

    def test_restart_arguments_and_old_portable_check(self):
        cmd = self_update.restart_command(Path("C:/x/SteamIdleAutomation.exe"), 99, Path("C:/x/old.exe"))
        self.assertEqual(self_update.parse_after_update(cmd[1:]), (99, Path("C:/x/old.exe")))
        self.assertEqual(self_update.parse_after_update(["--autostart"]), (None, None))
        self.assertTrue(self_update.is_old_onefile(Path("SteamIdleAutomation-v3.6.5-Python-Tkinter-Portable.exe")))
        self.assertFalse(self_update.is_old_onefile(Path("C:/Windows/notepad.exe")))
        self.assertFalse(self_update.is_old_onefile(Path("SteamIdleAutomation-v3.6.5-Portable.zip")))

    def test_data_next_to_the_program(self):
        self.assertTrue(self_update.data_next_to(self.tmp / "data", self.tmp))
        self.assertTrue(self_update.data_next_to(self.tmp, self.tmp))
        self.assertFalse(self_update.data_next_to(self.tmp.parent / "elsewhere", self.tmp))

    def test_update_asset_follows_the_architecture(self):
        info = updater.parse_release({"tag_name": "v3.6.9", "assets": [
            {"name": f"SteamIdleAutomation-v3.6.9-{ed}-windows-{arch}-Update.zip",
             "browser_download_url": f"https://github.com/x/{ed}-{arch}.zip"}
            for ed in ("Python-Tkinter", "Flutter-Dart") for arch in ("x64", "arm64")]})
        self.assertEqual(info.asset_for("Update", arm64=False)[0],
                         "SteamIdleAutomation-v3.6.9-Python-Tkinter-windows-x64-Update.zip")
        self.assertEqual(info.asset_for("Update", arm64=True)[0],
                         "SteamIdleAutomation-v3.6.9-Python-Tkinter-windows-arm64-Update.zip")
        self.assertIsNone(info.asset_for("Setup", arm64=False))


OLD_APP = textwrap.dedent("""
    import sys, time
    sys.path.insert(0, {src!r})
    from pathlib import Path
    from steam_idle import handoff
    from steam_idle.config import Settings
    from steam_idle.library import Game
    from steam_idle.scheduler import Scheduler
    sched = Scheduler([Game(10, "Ten")], Settings(max_parallel=1), set(), log=lambda m: None,
                      on_change=lambda *a: None, dll={dll!r}, remember=False, seconds={seconds!r})
    sched.start()
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        snap = sched.snapshot()
        if snap.running and snap.running[0].state == "running":
            break
        time.sleep(0.1)
    records = sched.detach_for_handoff(grace={grace!r})
    handoff.save_app_handoff(Path({out!r}), handoff.Handoff("python", 0, time.time(), "old", records, ["playtime"]))
    print(len(records), records[0].pid if records else 0, flush=True)
""")


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler on Linux/macOS")
class FolderWritableTests(unittest.TestCase):
    """v3.8.7: "Check for updates" froze the window with an all-users installation."""

    def test_writable_folder_and_no_probe_left(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(self_update.folder_writable(Path(tmp)))
            self.assertEqual(os.listdir(tmp), [])

    def test_access_denied_answers_at_once(self) -> None:
        # What Windows does in Program Files: every create is "access denied" while
        # os.access still says "writable" - tempfile.mkstemp then retried 2**31 times.
        calls = []

        def denied(*args, **kwargs):
            calls.append(args)
            raise PermissionError(13, "Access is denied")

        with tempfile.TemporaryDirectory() as tmp, \
                unittest.mock.patch.object(self_update.os, "open", denied), \
                unittest.mock.patch.object(self_update.os, "access", lambda *a, **k: True):
            start = time.monotonic()
            self.assertFalse(self_update.folder_writable(Path(tmp)))
            self.assertLess(time.monotonic() - start, 1.0)
        self.assertEqual(len(calls), 1)

    def test_name_clashes_are_limited(self) -> None:
        def exists(*args, **kwargs):
            raise FileExistsError(17, "exists")

        with tempfile.TemporaryDirectory() as tmp, \
                unittest.mock.patch.object(self_update.os, "open", exists):
            self.assertFalse(self_update.folder_writable(Path(tmp)))

    @unittest.skipUnless(sys.platform == "win32", "Windows ACLs")
    def test_real_denied_folder_on_windows(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            locked = Path(tmp) / "locked"
            locked.mkdir()
            user = os.environ.get("USERNAME", "")
            subprocess.run(["icacls", str(locked), "/deny", f"{user}:(W,AD)"],
                           check=True, capture_output=True)
            try:
                start = time.monotonic()
                self.assertFalse(self_update.folder_writable(locked))
                self.assertLess(time.monotonic() - start, 5.0)
            finally:
                subprocess.run(["icacls", str(locked), "/remove:d", user], capture_output=True)


class HandoverWithRealWorkersTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.dll = cls.tmp / "fake_legacy.so"
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", str(cls.dll),
                        str(ROOT / "tests" / "fake_steam" / "fake_steam_api.c")], check=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def _old_window(self, seconds, grace):
        out = self.tmp / f"handoff_{time.monotonic_ns()}.json"
        script = OLD_APP.format(src=str(ROOT / "src"), dll=str(self.dll), seconds=seconds, grace=grace, out=str(out))
        res = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        count, pid = (int(x) for x in res.stdout.split())
        self.assertEqual(count, 1)
        return out, pid

    def test_game_keeps_running_and_new_window_finishes_it(self):
        out, pid = self._old_window(seconds=8, grace=30)
        time.sleep(1.0)
        self.assertTrue(handoff.pid_alive(pid), "worker must outlive the old window")
        data = handoff.load_app_handoff(out, "python")
        done: set[int] = set()
        sched = Scheduler([Game(10, "Ten")], Settings(max_parallel=1), done,
                          log=lambda m: None, on_change=lambda *a: None, dll=str(self.dll), seconds=8,
                          done_file=self.tmp / "done.json")
        adopted = sched.adopt(data.jobs_for("idle"))
        self.assertEqual([g.appid for g in adopted], [10])
        self.assertIsInstance(sched.jobs[0], AdoptedJob)
        self.assertEqual(sched.pending, [])  # not started a second time
        sched.start()
        deadline = time.monotonic() + 40
        while sched.is_alive() and time.monotonic() < deadline:
            time.sleep(0.2)
        snap = sched.snapshot()
        self.assertEqual(snap.history[0][1], "finished", snap.history)
        self.assertIn(10, done)
        self.assertFalse(handoff.pid_alive(pid))

    def test_unclaimed_worker_stops_after_the_deadline(self):
        _out, pid = self._old_window(seconds=3600, grace=2)
        deadline = time.monotonic() + 20
        while handoff.pid_alive(pid) and time.monotonic() < deadline:
            time.sleep(0.2)
        self.assertFalse(handoff.pid_alive(pid), "nobody took it over, so it must stop by itself")


if __name__ == "__main__":
    unittest.main()
