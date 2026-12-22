"""Let the Setup update a running program without stopping the games (v4.1.6).

The built-in updater swaps the files and restarts; the Setup used to close the program first, games
included. Now the two talk to each other. Analogy: a pit stop where the engine keeps running. The
Setup raises its hand, the driver gets out but stays at the car, the mechanics change the parts, and
the driver gets back in.

1. While the window is open it shows the sign ``Live-<pid>``: "you may ask me".
2. The Setup writes a small request file. The program answers with ``Heard-<pid>-<token>``, lets go of
   the running games (:mod:`handoff`), closes window, engine and databases and shows
   ``Ready-<pid>-<token>``. It then only waits; the games run on.
3. The Setup replaces the files (those in use are renamed) and deletes the request. That is the signal:
   the waiting program starts whatever version is in the folder now and ends.

If anything goes wrong the request disappears too (cancelled), or the Setup itself is gone, or the
longest wait is over: in every case the program starts again and picks its games up.

Windows: signs are named mutexes, which vanish with their process by themselves; the request lies in
the program folder, so only somebody who may change the program can ask. Linux: everything is a file
in ``<program folder>.sia-live`` (the Linux Setup deletes the program folder on the way).
The Flutter edition (``flutter_preview/lib/core/setup_live.dart``) and the Setups
(``packaging/close_running.isi``, ``packaging/linux_setup.py``) use the same names.
"""
from __future__ import annotations

import json
import os
import re
import subprocess  # noqa: F401 - self_update.launch needs it after the files were replaced
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional

from . import handoff, self_update
from .debug_log import dlog_info, dlog_warn

REQUEST_NAME = ".sia-setup-request.json"    # Windows: in the program folder
LIVE_DIR_SUFFIX = ".sia-live"               # Linux: next to the program folder
FILE_VERSION = 1
POLL_MS = 1000                  # how often a running program looks for a request
STEP_SECONDS = 0.3              # how often a waiting program looks whether the Setup is done
RENEW_SECONDS = 30.0            # keeps the hand-over young, it expires after 5 to 10 minutes
WAIT_MINUTES = 10               # recommended; setting ``setup_live_wait_minutes``
WAIT_RANGE = (1, 60)
START_TRIES = 10                # a virus scanner may hold the new .exe for a moment
_TOKEN = re.compile(r"[0-9A-Za-z]{8,64}")


def clamp_wait(value: Any) -> int:
    try:
        return max(WAIT_RANGE[0], min(int(value), WAIT_RANGE[1]))
    except (TypeError, ValueError):
        return WAIT_MINUTES


@dataclass(frozen=True)
class Request:
    pid: int            # the Setup
    token: str          # new for every request
    version: str = ""


# -- signs ------------------------------------------------------------------------------
class WindowsSigns:
    """Named mutexes: visible to a Setup with admin rights, gone when the program is gone."""

    def __init__(self, folder: Path) -> None:
        self.request_file = Path(folder) / REQUEST_NAME

    def show(self, name: str) -> Any:
        import ctypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)  # type: ignore[attr-defined]
        kernel32.CreateMutexW.restype = ctypes.c_void_p
        kernel32.CreateMutexW.argtypes = (ctypes.c_void_p, ctypes.c_int, ctypes.c_wchar_p)
        handle = kernel32.CreateMutexW(None, 0, f"Global\\Sia{name}")
        if not handle:
            raise OSError(f"CreateMutex failed ({ctypes.get_last_error()})")  # type: ignore[attr-defined]
        return handle

    def hide(self, handle: Any) -> None:
        import ctypes

        kernel32 = ctypes.WinDLL("kernel32")  # type: ignore[attr-defined]
        kernel32.CloseHandle.argtypes = (ctypes.c_void_p,)
        kernel32.CloseHandle(handle)


class FileSigns:
    """Linux: empty files next to the program folder, only for this user."""

    def __init__(self, folder: Path) -> None:
        self.dir = Path(f"{folder}{LIVE_DIR_SUFFIX}")
        self.request_file = self.dir / "request.json"

    def show(self, name: str) -> Path:
        self.dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        path = self.dir / name
        path.write_text("", encoding="ascii")
        return path

    def hide(self, handle: Any) -> None:
        for remove in (Path(handle).unlink, self.dir.rmdir):    # the folder only goes when it is empty
            try:
                remove()
            except OSError:
                pass


def signs_for(copy: self_update.CopyInfo) -> Optional[Any]:
    """Only a program folder can be updated by a Setup (no Portable .exe, no source code)."""
    if copy.kind != self_update.KIND_FOLDER or copy.folder is None:
        return None
    if sys.platform == "win32":
        return WindowsSigns(copy.folder)
    return FileSigns(copy.folder) if sys.platform.startswith("linux") else None


def process_gone(pid: int) -> bool:
    """Has the Setup ended? One that runs with admin rights may refuse to answer: then it is there."""
    if sys.platform == "win32":
        import ctypes

        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)  # type: ignore[attr-defined]
        kernel32.OpenProcess.restype = ctypes.c_void_p
        handle = kernel32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
        if not handle:
            return ctypes.get_last_error() != 5             # type: ignore[attr-defined]  # ERROR_ACCESS_DENIED
        kernel32.CloseHandle.argtypes = (ctypes.c_void_p,)
        kernel32.CloseHandle(handle)
    return not handoff.pid_alive(pid)


def read_request(path: Path) -> Optional[Request]:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        request = Request(int(data["pid"]), str(data["token"]), str(data.get("version") or "")[:20])
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None
    if request.pid <= 0 or not _TOKEN.fullmatch(request.token):
        return None
    return request


def withdrawn(path: Path) -> bool:
    try:
        path.stat()
        return False
    except FileNotFoundError:
        return True
    except OSError:         # locked for a moment: still there
        return False


# -- the program's side ---------------------------------------------------------------------
class SetupLive:
    """One per window; :meth:`tick` is called every ``POLL_MS`` on the window's thread."""

    def __init__(self, copy: Optional[self_update.CopyInfo] = None, signs: Optional[Any] = None,
                 gone: Callable[[int], bool] = process_gone) -> None:
        self.copy = copy or self_update.detect_copy()
        self.signs = signs if signs is not None else signs_for(self.copy)
        self.request: Optional[Request] = None
        self._gone = gone
        self._live: Any = None
        self._heard: Any = None
        self._seen = ""

    def tick(self, enabled: bool) -> Optional[Request]:
        """A new request of a Setup, or ``None``. The caller answers with :meth:`stand_by` or :meth:`refuse`."""
        if self.signs is None or self.request is not None:
            return None
        try:
            if enabled and self._live is None:
                self._live = self.signs.show(f"Live-{os.getpid()}")
            elif not enabled:
                self.close()
        except OSError as exc:
            dlog_warn("update", f"a Setup cannot reach this window: {exc}")
            self.signs = None
            return None
        if self._live is None:
            return None
        request = read_request(self.signs.request_file)
        if request is None or request.token == self._seen or self._gone(request.pid):
            return None
        self._seen = request.token
        try:
            self._heard = self.signs.show(f"Heard-{os.getpid()}-{request.token}")
        except OSError as exc:
            dlog_warn("update", f"could not answer the Setup: {exc}")
            return None
        dlog_info("update", f"a Setup (process {request.pid}, v{request.version or '?'}) wants to replace the files")
        self.request = request
        return request

    def refuse(self) -> None:
        """Busy with something that must not be interrupted: the Setup then asks the user as before."""
        self._hide("_heard")
        self.request = None

    def close(self) -> None:
        self._hide("_live")

    def _hide(self, attr: str) -> None:
        handle = getattr(self, attr)
        setattr(self, attr, None)
        if handle is not None and self.signs is not None:
            self.signs.hide(handle)

    def stand_by(self, baton: Path, wait_minutes: Any = WAIT_MINUTES, *, sleep: Callable[[float], None] = time.sleep,
                 clock: Callable[[], float] = time.monotonic) -> str:
        """Everything is closed: wait until the Setup is done. Returns why the wait ended."""
        request, signs = self.request, self.signs
        if request is None or signs is None:
            return "no request"
        ready: Any = None
        why = ""
        try:
            renew(baton)
            ready = signs.show(f"Ready-{os.getpid()}-{request.token}")
            start = renewed = clock()
            while not why:
                now = clock()
                if withdrawn(signs.request_file):
                    why = "the Setup is done"
                elif self._gone(request.pid):
                    why = "the Setup ended early"
                elif now - start >= clamp_wait(wait_minutes) * 60:
                    why = "the longest wait is over"
                else:
                    if now - renewed >= RENEW_SECONDS:
                        renew(baton)
                        renewed = now
                    sleep(STEP_SECONDS)
        except OSError as exc:
            why = f"could not wait for the Setup: {exc}"
        renew(baton)
        for handle in (ready, self._heard, self._live):
            if handle is not None:
                signs.hide(handle)
        self._heard = self._live = self.request = None
        dlog_info("update", f"starting again: {why}")
        return why

    def start_again(self, launch: Callable[[list[str]], None] = self_update.launch,
                    sleep: Callable[[float], None] = time.sleep) -> None:
        """Start the version that is in the folder now. Raises ``OSError`` when that does not work."""
        assert self.copy.exe is not None
        cmd = self_update.restart_command(self.copy.exe, os.getpid())
        for left in range(START_TRIES - 1, -1, -1):
            try:
                launch(cmd)
                return
            except OSError:
                if not left:
                    raise
                sleep(1.0)


def renew(baton: Path) -> None:
    """The hand-over and the waiting games get new time (they expire after 10 and 5 minutes)."""
    try:
        folder = os.path.realpath(baton.parent)
        path = os.path.realpath(os.path.join(folder, baton.name))
        if not path.startswith(folder + os.sep):    # a link that leads out of the data folder
            raise ValueError("not in the data folder")
        with open(path, encoding="utf-8") as src:
            data = json.load(src)
        now = time.time()
        data["created"] = int(now * 10) / 10     # rounded down: a time in the future does not count
        with open(path + ".tmp", "w", encoding="utf-8") as out:
            out.write(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
        os.replace(path + ".tmp", path)
        jobs = [handoff.HandoffJob.from_dict(j) for j in data.get("jobs") or []]
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        dlog_warn("update", f"hand-over file not renewed: {exc}")
        return
    for job in jobs:
        if job is None or not handoff.same_process(job.pid, job.created):
            continue
        try:
            handoff.write_worker_handoff(job.stop_file, now + handoff.WORKER_GRACE_SECONDS)
        except OSError as exc:
            dlog_warn("update", f"[{job.appid}] not renewed: {exc}")
