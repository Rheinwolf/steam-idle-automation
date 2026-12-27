"""v3.0.2: the installed games for real, with stand-ins: small programs in a made-up Steam folder. Steam is never asked."""
from __future__ import annotations

import ctypes
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from steam_idle import real_games as rg, self_destruct as sd  # noqa: E402
from steam_idle.config import Settings  # noqa: E402
from steam_idle.library import KIND_APP, Game  # noqa: E402
from steam_idle.scheduler import SteamSlotPool  # noqa: E402

CC = shutil.which("gcc") or shutil.which("cc")
WINDOWS = sys.platform == "win32"
STUBBORN = "#include <signal.h>\n#include <unistd.h>\nint main(int n, char **v) { if (n > 1) signal(SIGTERM, SIG_IGN); for (;;) sleep(1); }\n"


def wait(until, seconds: float = 20.0) -> bool:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if until():
            return True
        time.sleep(0.05)
    return until()


class Steam(unittest.TestCase):
    """A Steam folder with games 10, 20, …; what a "click on Play" would start is a program of ours."""

    def setUp(self) -> None:
        self.steam = Path(os.path.realpath(tempfile.mkdtemp()))
        self.addCleanup(shutil.rmtree, self.steam, True)
        (self.steam / "steamapps" / "common").mkdir(parents=True)
        self.processes: dict[int, subprocess.Popen] = {}
        self.notes: list[str] = []
        self.addCleanup(self._kill)

    def _kill(self) -> None:
        for p in self.processes.values():
            if p.poll() is None:
                p.kill()
            p.wait()

    def add(self, appid: int, flags: int = 4, folder: str = "") -> Path:
        name = folder or f"Game {appid}"
        (self.steam / "steamapps" / f"appmanifest_{appid}.acf").write_text(
            f'"AppState"\n{{\n"appid" "{appid}"\n"name" "Game {appid}"\n"StateFlags" "{flags}"\n"installdir" "{name}"\n}}\n', encoding="utf-8")
        path = self.steam / "steamapps" / "common" / name
        path.mkdir(exist_ok=True)
        return path

    def program(self, appid: int, folder: Path) -> Path:
        path = folder / "bin" / ("game.exe" if WINDOWS else "game")
        path.parent.mkdir(exist_ok=True)
        if WINDOWS:
            system = ctypes.create_unicode_buffer(260)          # asked of Windows itself, not of a variable
            self.assertTrue(ctypes.windll.kernel32.GetSystemDirectoryW(system, 260))
            shutil.copy(Path(system.value) / "PING.EXE", path)
        else:
            subprocess.run([CC, "-x", "c", "-", "-o", str(path)], input=STUBBORN.encode(), check=True)
        return path

    def play(self, appid: int, stubborn: bool = False) -> None:
        path = self.program(appid, rg.installed(self.steam)[appid])
        more = ["-n", "600", "127.0.0.1"] if WINDOWS else ["x"] if stubborn else []
        self.processes[appid] = subprocess.Popen([str(path), *more], stdout=subprocess.DEVNULL)

    def games(self, *ids: int, **kw) -> rg.RealGames:
        self.stop = threading.Event()
        self.addCleanup(self.stop.set)
        kw = {"pause": 0.0, "grace": 1.0, "on_launch": lambda g: self.notes.append(f"LAUNCH {g.appid}"), "flags": set,
              "note": lambda word, text: self.notes.append(f"{word} {text}"), "start": lambda appid, _steam: self.play(appid), **kw}
        return rg.RealGames([Game(i, f"Game {i}") for i in ids], rg.installed(self.steam), self.steam, self.stop, **kw)


class InstalledTests(Steam):
    def test_only_what_steam_could_start_at_once(self) -> None:
        self.add(10)
        self.add(20, flags=6)                   # update wanted
        self.add(30, flags=1026)                # is being downloaded
        self.add(40, folder="gone").rmdir()
        (self.steam / "steamapps" / "appmanifest_50.acf").write_text(
            '"AppState"\n{\n"appid" "50"\n"name" "x"\n"StateFlags" "4"\n"installdir" ".."\n}\n', encoding="utf-8")
        self.assertEqual(set(rg.installed(self.steam)), {10})
        self.assertEqual(rg.installed(None), {})

    def test_split(self) -> None:
        games = [Game(10, "a"), Game(20, "b"), Game(30, "tool", kind=KIND_APP), Game(40, "not installed"), Game(50, "excluded")]
        ready = {10: Path("a"), 20: Path("b"), 30: Path("c"), 50: Path("d")}

        def ids(**kw) -> tuple[list[int], list[int]]:
            idle, real = sd.split(games, Settings(excluded=[50], **kw), lambda: ready)
            return [g.appid for g in idle], [g.appid for g in real]

        self.assertEqual(ids(), ([10, 20, 30, 40], []))
        self.assertEqual(ids(boom_what="real"), ([], [10, 20]))
        self.assertEqual(ids(boom_what="both"), ([30, 40], [10, 20]))
        self.assertEqual(ids(boom_what="both", boom_real_max=1), ([20, 30, 40], [10]))

    def test_the_link_goes_to_steam(self) -> None:
        (self.steam / "steam.exe").write_text("")
        with mock.patch.object(rg.subprocess, "Popen") as popen, mock.patch.object(rg, "_linux_steam_command", return_value=["steam"]):
            popen.return_value.wait = lambda: 0
            rg.launch(440, self.steam)
        self.assertEqual(popen.call_args.args[0][-1], "steam://rungameid/440")


@unittest.skipUnless(CC or WINDOWS, "needs a C compiler")
class RealTests(Steam):
    def test_start_watch_and_close_even_a_stubborn_one(self) -> None:
        for i in (10, 20, 30):
            self.add(i)
        self.play(30)                           # the person plays this one already
        with mock.patch.object(rg, "LATE_SECONDS", 1.0):
            run = self.games(10, 20, 30, start=lambda appid, _s: self.play(appid, stubborn=appid == 20))
            run.start()
            self.assertTrue(wait(lambda: sum(state == "running" for _g, state, _s in run.rows()) == 2), self.notes)
            self.assertEqual((run.failed, run.waiting), (0, []))
            self.stop.set()
            run.join(20)
        self.assertFalse(run.is_alive())
        self.assertTrue(all(self.processes[i].wait(5) is not None for i in (10, 20)))
        self.assertIsNone(self.processes[30].poll())
        self.assertIn("SKIPPED 30 Game 30: runs already", self.notes)
        self.assertTrue(any("force=1" in n for n in self.notes), self.notes)
        self.assertNotIn("LAUNCH 30", self.notes)

    def test_all_closed_by_hand_ends_it(self) -> None:
        self.add(10)
        with mock.patch.multiple(rg, LATE_SECONDS=0.0, EMPTY_SECONDS=0.5):
            run = self.games(10)
            run.start()
            self.assertTrue(wait(lambda: [r[1] for r in run.rows()] == ["running"]))
            self.processes[10].kill()
            self.processes[10].wait()
            self.assertTrue(wait(lambda: not run.is_alive()))
        self.assertEqual(run.failed, 0)

    def test_a_whole_run_counts_them_and_writes_them_down(self) -> None:
        self.add(10)
        box = sd.BlackBox(self.steam / "logs")
        run = sd.SelfDestructRun([], Settings(boom_what="real", boom_real_grace=0, boom_beat_seconds=0.5), box, dll=None, slot_pool=SteamSlotPool(33),
                                 real=[Game(10, "Game 10")], folders=rg.installed(self.steam), steam=self.steam)
        run.real._start = lambda appid, _s: self.play(appid)
        with mock.patch.object(rg, "LATE_SECONDS", 0.0), mock.patch.object(rg.play_detect, "running_appids", return_value=set()):
            run.start()
            self.assertTrue(wait(lambda: run.count() == (1, 0)), run.count())
            self.assertEqual((run.total, [v.appid for v in run.snapshot().running]), (1, [10]))
            run.end("button")
            self.assertTrue(wait(lambda: not run.is_alive()))
        run.close()
        report = sd.read_report(box.path)
        self.assertEqual((report.end, report.launched, report.crashed, report.last), ("button", 1, False, "Game 10 (real)"))
        self.assertIsNotNone(self.processes[10].wait(5))


class StandInTests(Steam):
    def test_what_never_appears_has_failed_and_a_refusal_too(self) -> None:
        def start(appid: int, _steam) -> None:
            if appid == 20:
                raise OSError("no Steam")

        for i in (10, 20):
            self.add(i)
        freed: list[int] = []
        with mock.patch.multiple(rg, SEEN_SECONDS=0.3, EMPTY_SECONDS=0.2, LATE_SECONDS=0.0):
            run = self.games(10, 20, start=start, read=list, release=freed.append)
            run.start()
            self.assertTrue(wait(lambda: not run.is_alive()))
            self.assertEqual((run.failed, sorted(freed)), (2, [10, 20]))

    def test_without_a_list_of_processes_nothing_starts(self) -> None:
        self.add(10)
        run = self.games(10, read=mock.Mock(side_effect=OSError("no")))
        run.start()
        self.assertTrue(wait(lambda: not run.is_alive()))
        self.assertEqual((run.failed, [n for n in self.notes if "LAUNCH" in n]), (1, []))

    def test_a_game_that_was_idled_a_moment_ago_still_starts(self) -> None:
        self.add(10)
        answers = [{10}, {10}, set()]
        run = self.games(10, start=lambda *_a: None, read=list, flags=lambda: answers.pop(0) if answers else set())
        run.start()
        self.assertTrue(wait(lambda: "LAUNCH 10" in self.notes), self.notes)
        with mock.patch.object(rg, "LATE_SECONDS", 0.0):
            self.stop.set()
            run.join(10)

    def test_a_program_next_door_is_not_a_game(self) -> None:
        folder = self.add(10)
        rows: list[tuple[int, str]] = []
        watch = rg.Watcher({10: folder}, lambda: rows)
        rows[:] = [(5, str(folder) + " 2/x"), (6, str(folder / "a" / "b")), (7, sys.executable), (8, str(self.steam / "steam"))]
        self.assertEqual(watch.look(), {10: {6}})


if __name__ == "__main__":
    unittest.main()
