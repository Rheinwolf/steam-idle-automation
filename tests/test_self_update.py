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

    def test_app_handoff_read_in_the_same_blink(self):
        path = handoff.app_handoff_file(self.tmp, "python")
        handoff.save_app_handoff(path, handoff.Handoff("python", 1, 1000.06, "3.6.7"))   # written as 1000.1
        self.assertIsNone(handoff.load_app_handoff(path, "python", now=990.0, consume=False))
        self.assertIsNotNone(handoff.load_app_handoff(path, "python", now=1000.06))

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


class AllUsersUpdateTests(unittest.TestCase):
    """v3.9.3: Program Files is locked, a helper with admin rights swaps the files."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.folder = self.tmp / "prog"
        self.folder.mkdir()
        exe = self.folder / self_update.APP_EXE_NAME
        exe.write_text("old")
        self.info = self_update.CopyInfo(self_update.KIND_FOLDER, exe, self.folder)
        self.zip = self.tmp / "u.zip"
        with zipfile.ZipFile(self.zip, "w") as zf:
            zf.writestr(self_update.APP_EXE_NAME, "new")
        self.sha = self_update.file_sha256(self.zip)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _helper(self, *argv):
        return self_update.helper_main(list(argv), self.info)

    def test_helper_swaps_the_files_and_tidies_up(self):
        self.assertEqual(self._helper(str(self.zip), self.sha.upper(), "3.9.4"), self_update.HELPER_OK)
        self.assertEqual(self.info.exe.read_text(), "new")
        self.assertFalse((self.folder / self_update.STAGE_ZIP_NAME).exists())
        self.assertTrue(self.zip.is_file())

    def test_helper_refuses_a_changed_file(self):
        self.assertEqual(self._helper(str(self.zip), "0" * 64, "3.9.4"), self_update.HELPER_CHECKSUM)
        self.assertEqual(self.info.exe.read_text(), "old")
        self.assertFalse((self.folder / self_update.STAGE_ZIP_NAME).exists())

    def test_helper_refuses_wrong_calls(self):
        source = self_update.CopyInfo(self_update.KIND_SOURCE, None, None)
        for argv in ([], [str(self.zip)], [str(self.zip), "abc", "3.9.4"], [str(self.zip), self.sha, "3.9.4; x"],
                     [str(self.zip), self.sha, "3.9.4", "C:/Windows"]):
            self.assertEqual(self._helper(*argv), self_update.HELPER_BAD_CALL, argv)
        self.assertEqual(self_update.helper_main([str(self.zip), self.sha, "3.9.4"], source),
                         self_update.HELPER_BAD_CALL)
        self.assertEqual(self._helper(str(self.tmp / "gone.zip"), self.sha, "3.9.4"), self_update.HELPER_FAILED)
        self.assertEqual(self.info.exe.read_text(), "old")

    def test_helper_only_opens_files_of_the_temp_and_user_folders(self):
        home = self.tmp / "users" / "me"
        with unittest.mock.patch.object(self_update.tempfile, "gettempdir", return_value=str(self.tmp / "t")), \
                unittest.mock.patch.object(self_update.os.path, "expanduser", return_value=str(home)):
            self.assertEqual(self._helper(str(self.zip), self.sha, "3.9.4"), self_update.HELPER_FAILED)
            self.assertEqual(self.info.exe.read_text(), "old")
            other = self.tmp / "users" / "other" / "u.zip"  # the admin account is not the one at the PC
            other.parent.mkdir(parents=True)
            shutil.copyfile(self.zip, other)
            self.assertEqual(self._helper(str(other), self.sha, "3.9.4"), self_update.HELPER_OK)
        self.assertEqual(self.info.exe.read_text(), "new")

    def test_window_side_asks_and_reports(self):
        calls = []

        def run(exe, args):
            calls.append((exe, args))
            return self_update.helper_main(args[1:], self.info)

        self.assertEqual(self_update.install_elevated(self.zip, self.info, "3.9.4", run=run), self.info.exe)
        self.assertEqual(calls, [(self.info.exe, ["--apply-update", str(self.zip), self.sha, "3.9.4"])])
        self.assertEqual(self.info.exe.read_text(), "new")
        with self.assertRaisesRegex(self_update.SelfUpdateError, "checksum"):
            self_update.install_elevated(self.zip, self.info, "3.9.4", "0" * 64, run=run)

        def declined(exe, args):
            raise self_update.ElevationDeclined("no")

        with self.assertRaises(self_update.ElevationDeclined):
            self_update.install_elevated(self.zip, self.info, "3.9.4", run=declined)

    def test_only_a_locked_program_folder_needs_the_question(self):
        self.assertFalse(self_update.needs_elevation(self.info))
        with unittest.mock.patch.object(self_update, "folder_writable", return_value=False):
            self.assertTrue(self_update.needs_elevation(self.info))
            self.assertFalse(self_update.needs_elevation(self_update.CopyInfo(self_update.KIND_SOURCE, None, None)))

    @unittest.skipUnless(sys.platform == "win32", "Windows only")
    def test_real_call_with_admin_rights_returns_the_exit_code(self):
        import ctypes
        if not ctypes.windll.shell32.IsUserAnAdmin():
            self.skipTest("would ask the person at the PC")
        self.assertEqual(self_update._run_as_admin(Path(sys.executable), ["-c", "import sys; sys.exit(21)"]), 21)


class FreeNoteTests(unittest.TestCase):
    """v4.2.3: Free Packages goes on in the next version."""

    def read(self, free):
        return handoff.read_free_note({"free": free}, now=1000.0)

    def test_way_there_and_back(self):
        note = handoff.free_note({"until": 1600.04, "reason": "limit", "window": True}, 3, [7, 8])
        self.assertEqual(self.read(json.loads(json.dumps(note))), note)
        self.assertEqual(handoff.free_rest(note), {"until": 1600.0, "reason": "limit", "window": True})

    def test_nothing_was_running(self):
        self.assertIsNone(handoff.read_free_note({"auto": True}))
        self.assertIsNone(handoff.free_rest(None))

    def test_a_break_that_is_over_or_nonsense_is_no_break(self):
        for until in (999.0, 1000.0 + 25 * 3600, 0):
            self.assertIsNone(handoff.free_rest(self.read({"until": until, "claimed": 2})))
        for broken in ({"until": "x"}, {"claimed": [1]}, {"imported": ["a"]}, {"imported": 5}, {"until": 1e999}):
            self.assertIsNone(handoff.free_rest(self.read(broken)))


class InstallerOrderTests(unittest.TestCase):
    """v3.9.3: the Setup used to start first and found the program still running."""

    def _app(self, active):
        from steam_idle.app import App
        app = App.__new__(App)
        app.playtime_scheduler = object() if active else None
        app.ach_scheduler = None
        app.pipeline_active = app._free_scan_active = False
        app.t = lambda key, **kw: key
        app.on_close = unittest.mock.Mock()
        return app

    def test_setup_waits_until_the_window_is_closed(self):
        app = self._app(active=False)
        with unittest.mock.patch("steam_idle.app.subprocess.Popen") as popen, \
                unittest.mock.patch("steam_idle.app.sys.platform", "linux"):
            app._run_installer(Path("setup.exe"))
            app.on_close.assert_called_once_with()
            popen.assert_not_called()
            app._launch_installer()
            app._launch_installer()
            popen.assert_called_once()

    def test_no_to_quit_starts_nothing(self):
        app = self._app(active=True)
        with unittest.mock.patch("steam_idle.app.messagebox.askyesno", return_value=False):
            app._run_installer(Path("setup.exe"))
        app.on_close.assert_not_called()
        self.assertIsNone(getattr(app, "_installer_path", None))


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
