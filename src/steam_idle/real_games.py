"""The installed games for real (v3.0.2): the second kind of self-destruct, see :mod:`self_destruct`.

Nothing here idles. Steam itself is asked to start each game, as if somebody clicked "Play", so windows, graphics
and sound are real. The other half of the work is the way back: every process that runs from the folder of one of
these games, and was not there before, is asked to close and is ended by force after a grace period.

What was already running when the mode began belongs to the person and is never touched. A game that starts
through a launcher in some other folder can be counted (Steam says that it runs), but not closed from here.
"""
from __future__ import annotations

import ctypes
import os
import signal
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import play_detect
from .cleanup import _linux_steam_command
from .debug_log import dlog_warn
from .library import NO_GAMES, Game, library_folders
from .storage import parse_manifest

REAL_MB = 2048                  # memory for one real game; a rough guess, the span is enormous
LINK = "steam://rungameid/{}"
SEEN_SECONDS = 180.0            # not a single process by then: it did not start
EMPTY_SECONDS = 120.0           # all games closed by hand for so long: the run is over
FLAG_SECONDS = 15.0             # Steam's own "it runs" lags behind: a game that was idled a moment ago still has it
LATE_SECONDS = 20.0             # Steam may still open a game so long after it was asked to
STRAGGLER_SECONDS = 90.0        # after that the end comes, whatever still refuses to go
READY, NOT_READY = 4, 2 | 32 | 64 | 128 | 256 | 512 | 1024      # StateFlags: installed / update, broken files, busy


def installed(steam: Optional[Path]) -> dict[int, Path]:
    """Games Steam could start at once: AppID -> folder. One that waits for an update would begin a download."""
    found: dict[int, Path] = {}
    for library in library_folders(steam) if steam is not None else ():
        for manifest in (library / "steamapps").glob("appmanifest_*.acf"):
            try:
                app = parse_manifest(manifest.read_text(encoding="utf-8", errors="replace"), library)
            except OSError:
                continue
            if app is None or not app.state_flags & READY or app.state_flags & NOT_READY:
                continue
            name = app.installdir                   # one folder name, or a broken file could point anywhere
            if name and name not in (".", "..") and not set(name) & set('/\\:') and app.path.is_dir():
                found[app.appid] = app.path
    return found


def pick(games: Iterable[Game], ready: Mapping[int, Path]) -> list[Game]:
    """The ones out of ``games`` (already checked by :func:`self_destruct.pick`) that start for real; no tools."""
    return [g for g in games if g.appid in ready and g.kind not in NO_GAMES]


def launch(appid: int, steam: Optional[Path]) -> None:
    """Like a click on "Play". Raises ``OSError``."""
    open_link(LINK.format(int(appid)), steam)


def open_link(link: str, steam: Optional[Path]) -> None:
    """Hands a ``steam://`` link to Steam. Raises ``OSError``."""
    quiet = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if sys.platform == "win32":
        exe = steam / "steam.exe" if steam is not None else None
        if exe is not None and exe.is_file():
            subprocess.Popen([str(exe), link], **quiet)
        else:
            os.startfile(link)          # type: ignore[attr-defined]
        return
    command = ["open"] if sys.platform == "darwin" else _linux_steam_command(steam)
    if not command:
        raise OSError("Steam not found")
    process = subprocess.Popen([*command, link], **quiet)
    threading.Thread(target=process.wait, daemon=True).start()      # no zombies


# -- processes ---------------------------------------------------------------------------------------------
class _Entry(ctypes.Structure):
    _fields_ = [("dwSize", ctypes.c_uint32), ("cntUsage", ctypes.c_uint32), ("th32ProcessID", ctypes.c_uint32),
                ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", ctypes.c_uint32), ("cntThreads", ctypes.c_uint32),
                ("th32ParentProcessID", ctypes.c_uint32), ("pcPriClassBase", ctypes.c_int32), ("dwFlags", ctypes.c_uint32),
                ("szExeFile", ctypes.c_wchar * 260)]


def _kernel() -> Any:
    k = ctypes.WinDLL("kernel32", use_last_error=True)      # type: ignore[attr-defined]    # our own copy: argtypes are per object
    k.CreateToolhelp32Snapshot.restype = k.OpenProcess.restype = ctypes.c_void_p
    k.CreateToolhelp32Snapshot.argtypes = [ctypes.c_uint32, ctypes.c_uint32]
    k.OpenProcess.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
    k.Process32FirstW.argtypes = k.Process32NextW.argtypes = [ctypes.c_void_p, ctypes.POINTER(_Entry)]
    k.QueryFullProcessImageNameW.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_wchar_p, ctypes.POINTER(ctypes.c_uint32)]
    k.TerminateProcess.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    k.CloseHandle.argtypes = [ctypes.c_void_p]
    return k


def _windows_programs() -> list[tuple[int, str]]:
    k, out = _kernel(), []
    snap = k.CreateToolhelp32Snapshot(2, 0)                 # TH32CS_SNAPPROCESS
    if snap in (None, ctypes.c_void_p(-1).value):
        raise OSError(ctypes.get_last_error(), "process list")      # type: ignore[attr-defined]
    try:
        entry = _Entry()
        entry.dwSize = ctypes.sizeof(entry)
        more = k.Process32FirstW(snap, ctypes.byref(entry))
        while more:
            handle = k.OpenProcess(0x1000, 0, entry.th32ProcessID)      # PROCESS_QUERY_LIMITED_INFORMATION
            if handle:
                size = ctypes.c_uint32(4096)
                path = ctypes.create_unicode_buffer(size.value)
                if k.QueryFullProcessImageNameW(handle, 0, path, ctypes.byref(size)):
                    out.append((int(entry.th32ProcessID), path.value))
                k.CloseHandle(handle)
            more = k.Process32NextW(snap, ctypes.byref(entry))
    finally:
        k.CloseHandle(snap)
    return out


def _linux_programs() -> list[tuple[int, str]]:
    """Under Proton the program itself is Wine; the path of the game is what it was started with."""
    out = []
    for entry in os.scandir("/proc"):
        if not entry.name.isdigit():
            continue
        try:
            out.append((int(entry.name), os.readlink(f"/proc/{entry.name}/exe").removesuffix(" (deleted)")))
            first = Path(f"/proc/{entry.name}/cmdline").read_bytes().split(b"\0", 1)[0].decode("utf-8", "replace")
        except OSError:
            continue
        if first[1:3] == ":\\":
            out.append((int(entry.name), first[2:].replace("\\", "/")))
    return out


def _mac_programs() -> list[tuple[int, str]]:
    text = subprocess.run(["ps", "-axo", "pid=,comm="], capture_output=True, timeout=20).stdout.decode("utf-8", "replace")
    rows = (line.strip().split(None, 1) for line in text.splitlines())
    return [(int(r[0]), r[1]) for r in rows if len(r) == 2 and r[0].isdigit()]


def programs() -> list[tuple[int, str]]:
    """Every process with the full path of its program. Raises ``OSError`` when the system does not say."""
    if sys.platform == "win32":
        return _windows_programs()
    try:
        return _mac_programs() if sys.platform == "darwin" else _linux_programs()
    except subprocess.SubprocessError as exc:
        raise OSError(str(exc)) from exc


def _close_windows(pids: set[int]) -> None:
    """The same as a click on the X of every window."""
    user = ctypes.WinDLL("user32")          # type: ignore[attr-defined]
    kind = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p)      # type: ignore[attr-defined]
    user.GetWindowThreadProcessId.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
    user.IsWindowVisible.argtypes = [ctypes.c_void_p]
    user.PostMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_size_t, ctypes.c_ssize_t]
    user.EnumWindows.argtypes = [kind, ctypes.c_void_p]

    def each(window: Any, _more: Any) -> int:
        pid = ctypes.c_uint32()
        user.GetWindowThreadProcessId(window, ctypes.byref(pid))
        if pid.value in pids and user.IsWindowVisible(window):
            user.PostMessageW(window, 0x0010, 0, 0)         # WM_CLOSE
        return 1

    user.EnumWindows(kind(each), None)


def end(pids: Iterable[int], force: bool) -> None:
    pids = {p for p in pids if p > 1 and p != os.getpid()}
    if sys.platform == "win32":
        if not force:
            _close_windows(pids)
            return
        k = _kernel()
        for pid in pids:
            handle = k.OpenProcess(1, 0, pid)               # PROCESS_TERMINATE
            if handle:
                k.TerminateProcess(handle, 1)
                k.CloseHandle(handle)
        return
    for pid in pids:
        try:
            os.kill(pid, signal.SIGKILL if force else signal.SIGTERM)
        except OSError:
            pass


class Watcher:
    """Which processes belong to which game. Knows what was there before."""

    def __init__(self, folders: Mapping[int, Path], read: Callable[[], list[tuple[int, str]]] = programs) -> None:
        self._read = read
        self._roots: dict[str, set[int]] = {}               # two games may share a folder
        for appid, folder in folders.items():
            for path in {str(folder), os.path.realpath(folder)}:
                self._roots.setdefault(self._norm(path), set()).add(appid)
        self._mine = self._norm(sys.executable)
        self._before: set[int] = set()
        self.before = set(self.look())                      # games that run already
        self._before = {pid for pids in self.look().values() for pid in pids}

    @staticmethod
    def _norm(path: str) -> str:
        return os.path.normcase(os.path.normpath(path))

    def look(self) -> dict[int, set[int]]:
        """AppID -> its processes. Raises ``OSError``."""
        out: dict[int, set[int]] = {}
        old = set()
        for pid, path in self._read():
            path = self._norm(path)
            if path == self._mine:
                continue
            # …/steamapps/common/<folder>/…: every parent is asked, so a thousand games cost nothing
            parent = os.path.dirname(path)
            while parent and parent != os.path.dirname(parent):
                games = self._roots.get(parent)
                if games:
                    if pid in self._before:
                        old.add(pid)
                    else:
                        for appid in games:
                            out.setdefault(appid, set()).add(pid)
                    break
                parent = os.path.dirname(parent)
        self._before = old                  # a number that is free again may belong to a new game
        return out


@dataclass
class _Live:
    game: Game
    asked: float
    seen: bool = False
    on: bool = False


class RealGames:
    """Starts the games one after the other in a thread of its own, watches them and closes them at the end.

    ``claim``/``release``: the places of the program, so that no game is idled and really started at once.
    ``note`` writes into the black box. Ends when ``stop`` is set or when everything has been closed by hand."""

    def __init__(self, games: list[Game], folders: Mapping[int, Path], steam: Optional[Path], stop: threading.Event, *,
                 pause: float, grace: float, on_launch: Callable[[Game], None], note: Callable[[str, str], Any],
                 claim: Callable[[int], bool] = lambda _a: True, release: Callable[[int], None] = lambda _a: None,
                 start: Callable[[int, Optional[Path]], None] = launch,
                 read: Callable[[], list[tuple[int, str]]] = programs,
                 flags: Callable[[], set[int]] = play_detect.running_appids) -> None:
        self.waiting = list(games)
        self._folders = {g.appid: folders[g.appid] for g in games}
        self._steam, self._stop, self._pause, self._grace = steam, stop, pause, grace
        self._on_launch, self._note, self._claim, self._release = on_launch, note, claim, release
        self._start, self._read, self._flags = start, read, flags
        self._live: dict[int, _Live] = {}
        self._refused = 0
        self._watch: Optional[Watcher] = None
        self._thread = threading.Thread(target=self._run, name="real-games", daemon=True)

    # -- questions, any thread ---------------------------------------------------------------------------
    def rows(self) -> list[tuple[Game, str, float]]:
        """(game, "running" | "starting", seconds) of everything that is on its way or there."""
        now = time.monotonic()
        return [(x.game, "running" if x.on else "starting", now - x.asked) for x in list(self._live.values())
                if x.on or not x.seen and now - x.asked < SEEN_SECONDS]

    @property
    def failed(self) -> int:
        now = time.monotonic()
        return self._refused + sum(1 for x in list(self._live.values()) if not x.seen and now - x.asked >= SEEN_SECONDS)

    def is_alive(self) -> bool:
        return self._thread.is_alive()

    def start(self) -> None:
        self._thread.start()

    def hurry(self, grace: float) -> None:
        """The program closes and cannot wait as long as it was told to."""
        self._grace = min(self._grace, grace)

    def join(self, seconds: float) -> None:
        if self._thread.ident is not None:
            self._thread.join(seconds)

    # -- the thread ------------------------------------------------------------------------------------------
    def _run(self) -> None:
        try:
            self._watch = Watcher(self._folders, self._read)
            already = self._watch.before | self._settled_flags(self._watch.before)
            for game in [g for g in self.waiting if g.appid in already]:
                self.waiting.remove(game)       # the person plays it: neither started again nor closed
                self._folders.pop(game.appid)
                self._note("SKIPPED", f"{game.appid} {game.name}: runs already")
            self._watch = Watcher(self._folders, self._read) if already else self._watch
            self._loop()
        except OSError as exc:                  # nobody could close what cannot be seen: start nothing
            self._note("FAILED", f"no list of processes: {exc}")
            self._refused += len(self.waiting)
            self.waiting.clear()
        finally:
            try:
                self._close()
            finally:
                for appid in self._live:
                    self._release(appid)

    def _settled_flags(self, known: set[int]) -> set[int]:
        until = time.monotonic() + FLAG_SECONDS
        while True:
            flags = self._running_flags() & set(self._folders) - known
            if not flags or time.monotonic() >= until or self._stop.wait(0.5):
                return flags

    def _running_flags(self) -> set[int]:
        try:
            return set(self._flags())
        except Exception as exc:  # noqa: BLE001 - a broken registry entry is no reason to stop
            dlog_warn("boom", f"running games: {exc.__class__.__name__}")
            return set()

    def _look(self) -> None:
        try:
            found = set(self._watch.look()) if self._watch is not None else set()
        except (OSError, MemoryError):          # a PC out of breath: keep the picture from before
            return
        found |= self._running_flags()
        for appid, live in self._live.items():
            live.on = appid in found
            live.seen = live.seen or live.on

    def _loop(self) -> None:
        next_start = next_look = quiet = 0.0
        while not self._stop.is_set():
            now = time.monotonic()
            if self.waiting and now >= next_start:
                next_start = now + self._pause
                self._launch(self.waiting.pop(0))
            if now >= next_look:
                self._look()
                next_look = time.monotonic() + 2.0
            busy = self.waiting or any(True for _ in self.rows())
            quiet = 0.0 if busy else quiet or now
            if not busy and (not self._live or now - quiet >= EMPTY_SECONDS):
                return
            self._stop.wait(min(0.5, max(0.05, next_start - time.monotonic())) if self.waiting else 0.5)

    def _launch(self, game: Game) -> None:
        if not self._claim(game.appid):         # trading cards have it at the moment
            self.waiting.append(game)
            return
        self._on_launch(game)
        try:
            self._start(game.appid, self._steam)
        except (OSError, MemoryError) as exc:
            self._refused += 1
            self._release(game.appid)
            self._note("FAILED", f"{game.appid} could not be started: {exc}")
            return
        self._live[game.appid] = _Live(game, time.monotonic())

    def _close(self) -> None:
        """Politely, then by force, and once more for games Steam opens late."""
        if self._watch is None or not self._live:
            return
        began = time.monotonic()
        for live in self._live.values():        # the ones that had no time to show up have not failed
            live.seen = live.seen or began - live.asked < SEEN_SECONDS
        last = max(x.asked for x in self._live.values())
        told: set[int] = set()
        while True:
            now = time.monotonic()
            try:
                pids = {p for appid, found in self._watch.look().items() if appid in self._live for p in found}
            except (OSError, MemoryError):
                pids = None
            if pids:
                force = now - began >= self._grace
                fresh = pids if force else pids - told
                if fresh:
                    self._note("CLOSING", f"processes={len(fresh)} force={int(force)}")
                    try:
                        end(fresh, force)
                    except OSError as exc:
                        dlog_warn("boom", f"closing games: {exc}")
                    told |= fresh
            elif pids is not None and now - last >= LATE_SECONDS:
                break
            if now - began >= self._grace + STRAGGLER_SECONDS:
                self._note("FAILED", "some games would not close")
                break
            time.sleep(0.5)
        for live in self._live.values():
            live.on = False
