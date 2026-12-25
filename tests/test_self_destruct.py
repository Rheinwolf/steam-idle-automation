"""v5.0.4: self-destruct mode without a window: the timer, the crash log, the backup and the run itself.

No Steam anywhere: the workers load tests/fake_steam/fake_steam_api.c, compiled on the spot."""
from __future__ import annotations

import ctypes
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "packaging"))

from steam_idle import config as cfg, family, licence, mcp_core, refund_guard, self_destruct as sd  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import Game  # noqa: E402
from steam_idle.scheduler import SteamSlotPool  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")


class Folder(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)


class GateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = 1000.0
        self.gate = sd.Gate(lambda: self.now)

    def test_nobody_gets_around_two_minutes(self) -> None:
        for wanted in (0, -5, 1, 119, 120):
            token = self.gate.arm(wanted)
            self.assertEqual(self.gate.left(token), 120)
        self.now += 119.9
        self.assertEqual(self.gate.use(token), "wait")
        self.now += 0.1
        self.assertEqual(self.gate.use(token), "")
        self.assertEqual(self.gate.use(token), "unknown")          # one key, one start

    def test_longer_timers_and_keys_that_are_wrong_or_too_old(self) -> None:
        token = self.gate.arm(300)
        self.now += 200
        self.assertEqual(self.gate.use(token), "wait")
        for wrong in ("", "x", None, 5, ["a"], {}):
            self.assertEqual(self.gate.use(wrong), "unknown")
        self.now += 100 + sd.OPEN_SECONDS + 1
        self.assertEqual(self.gate.use(token), "unknown")
        token = self.gate.arm()
        self.gate.cancel(token)
        self.assertIsNone(self.gate.left(token))

    def test_keys_do_not_pile_up(self) -> None:
        for _ in range(100):
            last = self.gate.arm()
        self.assertLessEqual(len(self.gate._keys), sd.Gate.MOST)
        self.assertEqual(self.gate.left(last), 120)


class OptionTests(unittest.TestCase):
    def test_config_and_module_agree(self) -> None:
        fresh = Settings()
        self.assertEqual({k: getattr(fresh, k) for k in sd.DEFAULTS}, sd.DEFAULTS)
        self.assertEqual(sd.options_from(fresh), sd.DEFAULTS)

    def test_nonsense_becomes_something_valid(self) -> None:
        got = sd.options_from({"boom_timer_seconds": 5, "boom_kinds": ["nope"], "boom_wave": "abc", "boom_wave_pause": "2,5",
                               "boom_minutes": float("nan"), "boom_excluded": "yes", "boom_keep_logs": 10 ** 9})
        self.assertEqual(got["boom_timer_seconds"], 120)
        self.assertEqual(got["boom_kinds"], list(sd.KINDS))
        self.assertEqual((got["boom_wave"], got["boom_wave_pause"], got["boom_minutes"]), (10, 2.5, 0))
        self.assertIs(got["boom_excluded"], False)
        self.assertEqual(got["boom_keep_logs"], 200)

    def test_a_short_timer_in_the_file_is_corrected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps({"boom_timer_seconds": 1, "boom_kinds": ["free"]}), encoding="utf-8")
            s = cfg.load_settings(path)
        self.assertEqual((s.boom_timer_seconds, s.boom_kinds), (120, ["free"]))


class PickTests(unittest.TestCase):
    def test_protections_always_hold_and_done_does_not_matter(self) -> None:
        games = [Game(i, f"g{i}") for i in range(1, 7)] + [Game(7, "tool", kind="app")]
        s = Settings(excluded=[2])
        with mock.patch.object(licence, "held", lambda a: a == 3), mock.patch.object(family, "held", lambda a: a == 4), \
                mock.patch.object(refund_guard, "is_held", lambda a: a == 5):
            self.assertEqual([g.appid for g in sd.pick(games, s)], [1, 6, 7])
            s.boom_excluded, s.boom_kinds = True, ["game"]
            self.assertEqual([g.appid for g in sd.pick(games, s)], [1, 2, 6])


class BlackBoxTests(Folder):
    def test_every_line_is_on_the_disk_before_note_returns(self) -> None:
        with mock.patch.object(sd.os, "fsync", wraps=os.fsync) as sync:
            box = sd.BlackBox(self.tmp)
            box.note("START", "total=9 wave=3")
            box.note("LAUNCH", "1/9 480 Half\nLife running=99")
            self.assertEqual(sync.call_count, 2)
        text = box.path.read_text("utf-8")                         # not closed: this is what a crash leaves
        self.assertEqual(text.count("\n"), 2)
        report = sd.read_report(box.path)
        self.assertTrue(report.crashed)
        self.assertEqual((report.total, report.launched, report.last, report.peak), (9, 1, "Half Life running=99", 0))
        box.close()
        self.assertFalse(box.note("STATE"))

    def test_a_torn_file_still_tells_the_story(self) -> None:
        box = sd.BlackBox(self.tmp)
        box.note("START", "total=500")
        box.note("STATE", "running=211 starting=9 failed=3 waiting=277 ram_free=87 ram_total=16000 last=X running=999")
        box.close()
        with open(box.path, "ab") as fh:
            fh.write(b"2026-12-25 11:0\0\0\0\0\xff\xfe" + b"\0" * 4096)
        report = sd.read_report(box.path, boot=time.time() + 60)
        self.assertEqual((report.peak, report.failed, report.ram_free, report.ram_total), (211, 3, 87, 16000))
        self.assertTrue(report.crashed and report.rebooted)
        self.assertFalse(sd.read_report(box.path, boot=time.time() - 3600).rebooted)
        sd.mark_noted(report)
        after = sd.read_report(box.path)
        self.assertTrue(after.noted and after.crashed)

    def test_end_means_no_crash_and_old_logs_go(self) -> None:
        for n in range(5):
            box = sd.BlackBox(self.tmp, keep=3)
            box.note("END", "button running=0")
            box.close()
        self.assertEqual(len(sd.files(self.tmp)), 3)
        self.assertEqual(sd.last_report(self.tmp).end, "button")
        self.assertIsNone(sd.last_report(self.tmp / "nothing"))

    def test_a_full_disk_does_not_stop_the_recorder(self) -> None:
        box = sd.BlackBox(self.tmp)
        with mock.patch.object(sd.os, "write", side_effect=OSError(28, "full")):
            self.assertFalse(box.note("STATE"))
        self.assertTrue(box.note("STATE"))
        self.assertEqual(box.lost, 1)
        box.close()

    def test_vitals_have_numbers(self) -> None:
        got = sd.Vitals().read()
        self.assertGreater(got["ram_total"], got["ram_free"])
        self.assertLess(sd.booted(), time.time())

    def test_the_numbers_of_a_mac(self) -> None:
        """v5.0.7: on a Mac the memory, the load and the start of the PC were missing."""
        page, gb = os.sysconf("SC_PAGE_SIZE") if hasattr(os, "sysconf") else 4096, 1024 ** 3
        ticks = [100, 50, 850, 0]

        def put(address: int, kind: type, *values: int) -> int:
            (kind * len(values)).from_address(address)[:] = values
            return 0

        class Lib:                          # what libSystem would write into the program's memory
            mach_host_self = staticmethod(lambda: 7)
            host_statistics = staticmethod(lambda host, what, out, size: put(out, ctypes.c_uint32, *ticks))
            host_statistics64 = staticmethod(lambda host, what, out, size: put(
                out, ctypes.c_uint32, 2 * gb // page, 9, 1 * gb // page, 9))
            sysctlbyname = staticmethod(lambda name, out, size, new, length: put(
                out, ctypes.c_int64, *((16 * gb,) if name == b"hw.memsize" else (1_700_000_000, 0))))

        with mock.patch.object(sd, "_mac", return_value=sd._Mac(Lib())), mock.patch.object(sd.sys, "platform", "darwin"), \
                mock.patch.object(sd.os, "sysconf", return_value=page, create=True):
            vitals = sd.Vitals()
            ticks[:] = [160, 70, 870, 0]    # 80 busy and 20 idle since then
            self.assertEqual(vitals.read(), {"ram_free": 3 * 1024, "ram_total": 16 * 1024, "cpu": 80})
            self.assertEqual(sd.booted(), 1_700_000_000)
            with mock.patch.object(Lib, "sysctlbyname", staticmethod(lambda *a: -1)):
                self.assertEqual(sd.memory(), {})
                self.assertIsNone(sd.booted())


class BackupTests(Folder):
    def test_copies_lists_and_databases_and_keeps_three(self) -> None:
        (self.tmp / "config.json").write_text('{"a": 1}', encoding="utf-8")
        (self.tmp / "notes.txt").write_text("x", encoding="utf-8")
        db = sqlite3.connect(self.tmp / "steam.db")
        self.addCleanup(db.close)
        db.execute("PRAGMA journal_mode=WAL")
        db.execute("CREATE TABLE t (x)")
        db.execute("INSERT INTO t VALUES (7)")
        db.commit()                                                # still open and only in the WAL file
        for old in ("2020-01-01_00-00-00", "2020-01-02_00-00-00", "2020-01-03_00-00-00"):
            (self.tmp / sd.BACKUPS / old).mkdir(parents=True)
        target = sd.backup(self.tmp)
        self.assertEqual(sorted(p.name for p in target.iterdir()), ["config.json", "steam.db"])
        copy = sqlite3.connect(target / "steam.db")
        self.assertEqual(copy.execute("SELECT x FROM t").fetchall(), [(7,)])
        copy.close()
        self.assertEqual(len(list((self.tmp / sd.BACKUPS).iterdir())), 3)

    def test_a_broken_database_is_an_error_not_half_a_copy(self) -> None:
        (self.tmp / "steam.db").write_bytes(b"this is no database" * 100)
        with self.assertRaises(OSError):
            sd.backup(self.tmp)
        self.assertEqual(list((self.tmp / sd.BACKUPS).iterdir()), [])


@unittest.skipUnless(CC and sys.platform != "win32", "needs a C compiler")
class RunTests(Folder):
    @classmethod
    def setUpClass(cls) -> None:
        cls.lib = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.lib, True)
        cls.dll = str(cls.lib / "fake.so")
        subprocess.run([CC, "-shared", "-fPIC", "-DLEGACY", "-o", cls.dll, str(ROOT / "tests/fake_steam/fake_steam_api.c")], check=True)

    def make(self, n: int, **options) -> sd.SelfDestructRun:
        s = Settings(**{"boom_wave": 20, "boom_wave_pause": 0.0, "boom_beat_seconds": 0.5, **options})
        self.box = sd.BlackBox(self.tmp)
        run = sd.SelfDestructRun([Game(1000 + i, f"Game {i}") for i in range(n)], s, self.box, dll=self.dll,
                                 slot_pool=SteamSlotPool(n + 32))
        self.addCleanup(run.stop, 20)
        return run

    def until(self, check, seconds: float = 60) -> None:
        end = time.monotonic() + seconds
        while not check():
            self.assertLess(time.monotonic(), end, "took too long")
            time.sleep(0.05)

    def finish(self, run) -> sd.Report:
        self.until(lambda: not run.is_alive() and not run.jobs)    # as the engine does
        run.close()
        return sd.read_report(self.box.path)

    def test_more_than_32_at_once_and_everything_is_written_down(self) -> None:
        run = self.make(40)
        run.start()
        self.until(lambda: run.count()[0] == 40)
        jobs = [j.process for j in run.jobs]
        run.end("button")
        run.end("memory")                                          # the first reason counts
        report = self.finish(run)
        self.assertTrue(all(p.poll() is not None for p in jobs))
        self.assertEqual((report.end, report.total, report.launched, report.peak, report.failed), ("button", 40, 40, 40, 0))
        lines = self.box.path.read_text("utf-8").splitlines()
        self.assertEqual(sum(" LAUNCH " in line for line in lines), 40)
        self.assertIn(" END button", lines[-1])

    def test_stop_in_the_middle_starts_nothing_more(self) -> None:
        run = self.make(200, boom_wave=5, boom_wave_pause=0.3)
        run.start()
        self.until(lambda: run.launched >= 5)
        run.end("button")
        report = self.finish(run)
        self.assertLess(report.launched, 60)
        self.assertEqual(len(run.jobs), 0)

    def test_the_brake_and_the_time_limit_end_it(self) -> None:
        told = []
        run = self.make(3, boom_min_free_mb=65536)
        run._on_low = lambda: told.append("low")
        with mock.patch.object(sd.Vitals, "read", return_value={"ram_free": 100, "ram_total": 16000}):
            run.start()
            self.assertEqual(self.finish(run).end, "memory")
        self.assertEqual(told, ["low"])
        run = self.make(3, boom_minutes=1)
        run.start()
        self.until(lambda: run.count()[0] == 3)
        run.began -= 60
        self.assertEqual(self.finish(run).end, "time")

    def test_a_pc_without_room_for_more_is_a_failure_not_a_crash(self) -> None:
        run = self.make(4)
        real = sd.Job.__init__

        def full(job, game, *a, **k):
            if game.appid == 1002:
                raise MemoryError
            real(job, game, *a, **k)

        with mock.patch.object(sd.Job, "__init__", full):
            run.start()
            self.until(lambda: run.count()[0] == 3)
        self.assertEqual(run.failed, 1)
        run.end("button")
        self.assertEqual(self.finish(run).failed, 1)

    def test_nothing_is_credited_and_nobody_changes_the_run(self) -> None:
        run = self.make(1)
        run.start()
        self.assertFalse(sd._Worker.remembered)
        self.assertEqual(run.fixed_seconds, 0.0)                   # never handed to the next version
        self.assertEqual(run.enqueue_games([Game(1, "x")]), [])
        self.assertEqual(run.flush_completed_deltas(), ({}, {}))
        run.end("button")
        self.finish(run)


class ReachTests(unittest.TestCase):
    def test_the_phone_texts_are_up_to_date(self) -> None:
        import boom_l10n
        for lang in boom_l10n.LANGS:
            have = [x for x in (boom_l10n.STRINGS / f"{lang}.tsv").read_text("utf-8").splitlines() if x.startswith("boom_")]
            self.assertEqual(have, boom_l10n.lines(lang), lang)

    def test_an_ai_cannot_press_the_button(self) -> None:
        self.assertNotIn("boom_", Path(mcp_core.__file__).read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
