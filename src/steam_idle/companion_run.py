"""Starts a program for :mod:`companion_desk` and closes it again (v3.5.8). Everything in here may take long: a network drive may be gone.

Nothing goes through a shell. Only what this program has started itself is ever closed: every process is kept with the moment it was
created, because the system gives the numbers out again.
"""
from __future__ import annotations

import errno
import os
import shlex
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import companions as cp, handoff, real_games
from .pc_power_os import clean_env

FIND_SECONDS = 45.0             # a launcher hands over to the real program, that takes a while
LOOK_SECONDS = 3.0
DIRECT = (".exe", ".com", ".bat", ".cmd")               # what Windows starts without asking the shell
OWN_KEYS = ("_MEIPASS2", "_PYI_APPLICATION_HOME_DIR", "_PYI_ARCHIVE_FILE", "_PYI_PARENT_PROCESS_LEVEL", "PYTHONHOME", "PYTHONPATH")
Pid = tuple[int, str]


class CannotStart(Exception):
    """``str()`` is one of :data:`companions.WHATS`."""


def _why(exc: OSError) -> str:
    code = getattr(exc, "winerror", None)
    if code == 740:                                     # the program wants administrator rights, this one has none
        return cp.ADMIN
    if code in (2, 3, 53, 67) or isinstance(exc, FileNotFoundError) or exc.errno in (errno.ENOTDIR, errno.EHOSTDOWN, errno.ENODEV):
        return cp.MISSING
    if code in (5, 1260) or isinstance(exc, PermissionError):
        return cp.DENIED
    return cp.BROKEN


def there(p: cp.Program) -> str:
    """Why it cannot start, "" = the file is there."""
    if bad := cp.bad_file(p):
        return bad
    if p.link:
        return ""
    try:
        path = Path(p.file)
        if not path.exists() or path.is_dir() and not (sys.platform == "darwin" and path.suffix == ".app"):
            return cp.MISSING
        if p.folder and not os.path.isdir(p.folder):
            return cp.MISSING
    except (OSError, ValueError):
        return cp.MISSING
    return ""


def _reap(process: subprocess.Popen) -> None:
    threading.Thread(target=process.wait, name="companion-wait", daemon=True).start()        # no zombies


def launch(p: cp.Program) -> int:
    """Starts it and returns its number, 0 = the system does not tell. Raises :class:`CannotStart`."""
    if bad := there(p):
        raise CannotStart(bad)
    env = clean_env()
    for key in OWN_KEYS:
        env.pop(key, None)
    quiet: dict = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "env": env, "close_fds": True}
    where = p.folder or (None if p.link else str(Path(p.file).parent))
    try:
        if sys.platform == "win32":
            if p.link or not p.file.lower().endswith(DIRECT):
                os.startfile(p.file, "open", p.args, where, 7 if p.small else 1)        # type: ignore[attr-defined,call-arg]
                return 0
            info = subprocess.STARTUPINFO()             # type: ignore[attr-defined]
            if p.small:
                info.dwFlags |= subprocess.STARTF_USESHOWWINDOW         # type: ignore[attr-defined]
                info.wShowWindow = 7                    # SW_SHOWMINNOACTIVE: the game keeps the keyboard
            process = subprocess.Popen(f'"{p.file}" {p.args}'.rstrip(), cwd=where, startupinfo=info, creationflags=0x200, **quiet)
            _reap(process)
            return process.pid
        words = shlex.split(p.args)
        starter = sys.platform != "darwin" and not p.link and p.file.lower().endswith(".desktop")
        own = not p.link and not starter and os.access(p.file, os.X_OK) and not os.path.isdir(p.file)
        if own:
            command = [p.file, *words]
        elif sys.platform == "darwin":
            command = ["open", p.file, *(["--args", *words] if words else [])]
        elif starter:                                   # not a text to look at, and on the desktop it is marked as a program although it is none
            command = ["gio", "launch", p.file]
        else:
            command = ["xdg-open", p.file]
        try:
            process = subprocess.Popen(command, cwd=where, start_new_session=True, **quiet)
        except FileNotFoundError as exc:
            raise CannotStart(cp.BROKEN) from exc       # the file was there a moment ago: what is missing is the helper, or what the first line of a script names
        except OSError as exc:
            if not own or exc.errno != errno.ENOEXEC:
                raise
            process = subprocess.Popen(["/bin/sh", *command], cwd=where, start_new_session=True, **quiet)      # a script without a first line, as every terminal does it
        _reap(process)
        return process.pid if own else 0
    except OSError as exc:
        raise CannotStart(_why(exc)) from exc
    except ValueError as exc:                           # a quotation mark that is never closed
        raise CannotStart(cp.ARGS) from exc


def born(pid: int) -> Optional[Pid]:
    """``None``: it is over already, or the system does not say when it was created. Then it is never closed."""
    stamp = handoff.pid_created(pid)
    return (pid, stamp) if stamp else None


def alive(pids: Iterable[Pid]) -> list[Pid]:
    return [(pid, stamp) for pid, stamp in pids if stamp and handoff.pid_alive(pid) and handoff.pid_created(pid) == stamp]


def called(name: str) -> set[int]:
    """Every process of this name."""
    if not name:
        return set()
    try:
        return {pid for pid, path in real_games.programs() if cp.same_name(cp.base(path), name) and pid != os.getpid()}
    except OSError:
        return set()


def _end(pids: Iterable[Pid], force: bool) -> None:
    """A program that leads a group of its own goes together with its children: an AppImage or a script is only the wrapping."""
    rest = {pid for pid, _born in pids}
    if sys.platform != "win32":
        for pid in sorted(rest):
            try:
                if os.getpgid(pid) == pid and pid not in (os.getpid(), os.getpgrp()):
                    os.killpg(pid, signal.SIGKILL if force else signal.SIGTERM)
                    rest.discard(pid)
            except OSError:
                continue
    real_games.end(rest, force)


def close(pids: Iterable[Pid], grace: float, force: bool, wait: Callable[[float], object] = time.sleep, clock: Callable[[], float] = time.monotonic) -> str:
    """Asks the programs to close and looks whether they did. ``force``: what is still there after ``grace`` seconds is ended."""
    left = alive(pids)
    if not left:
        return ""                                       # the person was faster
    _end(left, False)
    end = clock() + grace
    while (left := alive(left)) and clock() < end:
        wait(0.3)
    if not left:
        return cp.CLOSED
    if not force:
        return cp.STAYS
    _end(left, True)
    end = clock() + 5.0
    while (left := alive(left)) and clock() < end:
        wait(0.2)
    return cp.STAYS if left else cp.FORCED


def running_now() -> list[tuple[str, str]]:
    """``(name, path)`` of what runs right now, for choosing a program by a click; without the parts of the system. Raises ``OSError``."""
    skip = ("/usr/lib/", "/usr/libexec/", "/lib/", "/sbin/", "/usr/sbin/", "/system/")
    root = os.environ.get("SystemRoot", r"C:\Windows").casefold().rstrip("\\") + "\\"
    mine, out = os.path.normcase(sys.executable), {}
    for _pid, path in real_games.programs():
        low = path.replace("\\", "/").casefold()
        if not path or os.path.normcase(path) == mine or path.casefold().startswith(root) or low.startswith(skip) or "/steamapps/common/" in low:
            continue
        out.setdefault(os.path.normcase(path), (cp.name_of(path), path))
    return sorted(out.values(), key=lambda x: (x[0].casefold(), x[1]))
