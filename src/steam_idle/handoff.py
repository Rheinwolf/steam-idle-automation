"""Hand running idle workers over to the next program version (v1.2.5).

When the built-in updater swaps the program files, the window closes and the
new version starts a few seconds later. The idle workers (one process per
game) do not have to stop for that: they are separate processes and keep
Steam's playtime clock running. This module is the small protocol that lets
them change owners:

1. The old window writes ``<stop file>.handoff`` next to every worker's stop
   file: ``{"v": 1, "deadline": <unix time>, "parent": 0}``. From then on the
   worker
   * no longer stops when its old window is gone, as long as the deadline has
     not passed or a new owner is set and alive, and
   * appends every output line to ``<stop file>.out`` (the pipe to the old
     window breaks when it closes).
2. The old window writes ``update_handoff_<edition>.json`` into the data folder
   with one entry per worker (process id, game, run time, stop file …) and the
   modes that were running.
3. The new window reads that file once, writes its own process id as
   ``"parent"`` into every ``.handoff`` file (that is the moment it owns the
   worker) and follows each worker through its ``.out`` file until it ends.

A worker that nobody claims before the deadline stops by itself, exactly as it
would have when its window closed.

Analogy: a relay race. The baton (the running game) is never put down; the
next runner just has to grab it within the exchange zone (the deadline).
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable, Optional

HANDOFF_SUFFIX = ".handoff"
OUT_SUFFIX = ".out"
FILE_VERSION = 1
# How long a worker waits for the new window (the update itself takes seconds).
WORKER_GRACE_SECONDS = 300.0
# An app hand-over file older than this is ignored (the update did not happen).
MAX_AGE_SECONDS = 600.0


class UnsafePathError(OSError):
    """A stop file outside the temp folder or with a strange name (never touched)."""


_STOP_NAME = re.compile(r"stop_\d{1,10}")


def safe_stop_file(stop_file: str | os.PathLike) -> str:
    """The stop file as a real path inside the temp folder, named ``stop_<appid>``.

    Stop files come from the command line and from the hand-over file in the
    data folder; anything else (another folder, ``..``, another name) is
    refused, so the hand-over can only ever touch its own small files.
    """
    root = os.path.realpath(tempfile.gettempdir())
    real = os.path.realpath(os.fspath(stop_file))
    if not real.startswith(root + os.sep) or not _STOP_NAME.fullmatch(os.path.basename(real)):
        raise UnsafePathError(f"not a stop file of this program: {stop_file}")
    return real


def handoff_path(stop_file: str | os.PathLike) -> Path:
    return Path(safe_stop_file(stop_file) + HANDOFF_SUFFIX)


def out_path(stop_file: str | os.PathLike) -> Path:
    return Path(safe_stop_file(stop_file) + OUT_SUFFIX)


def app_handoff_file(data_dir: Path, edition: str) -> Path:
    """``update_handoff_python.json`` / ``update_handoff_flutter.json`` in the data folder."""
    return Path(data_dir) / f"update_handoff_{edition}.json"


# -- process helpers ----------------------------------------------------------

def pid_alive(pid: int) -> bool:
    """True while the process ``pid`` is still running."""
    if pid <= 0:
        return False
    if sys.platform == "win32":
        import ctypes

        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        handle = kernel32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not handle:
            return False
        try:
            code = ctypes.c_ulong()
            if not kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
                return False
            return code.value == 259  # STILL_ACTIVE
        finally:
            kernel32.CloseHandle(handle)
    try:
        os.kill(pid, 0)
    except PermissionError:
        return True
    except OSError:
        return False
    try:  # a finished child nobody collected yet ("zombie") is not running any more
        state = Path(f"/proc/{pid}/stat").read_text(encoding="ascii", errors="replace").rsplit(")", 1)[1].split()[0]
        return state not in ("Z", "X")
    except (OSError, IndexError):
        return True


def pid_created(pid: int) -> str:
    """A stamp of when ``pid`` was started ("" when unknown).

    Process ids are reused; comparing this stamp makes sure a hand-over never
    adopts (or kills) an unrelated program that got the same number later.
    """
    if pid <= 0:
        return ""
    if sys.platform == "win32":
        try:
            import ctypes
            from ctypes import wintypes

            kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            handle = kernel32.OpenProcess(0x1000, False, pid)
            if not handle:
                return ""
            try:
                times = [wintypes.FILETIME() for _ in range(4)]
                if not kernel32.GetProcessTimes(handle, *[ctypes.byref(t) for t in times]):
                    return ""
                created = times[0]
                return str((created.dwHighDateTime << 32) | created.dwLowDateTime)
            finally:
                kernel32.CloseHandle(handle)
        except Exception:  # noqa: BLE001
            return ""
    try:
        raw = Path(f"/proc/{pid}/stat").read_text(encoding="ascii", errors="replace")
        return raw.rsplit(")", 1)[1].split()[19]  # field 22: start time in clock ticks
    except (OSError, IndexError):
        return ""


def process_age() -> float:
    """Seconds since this program was started, with the time before Python ran; -1.0 when unknown."""
    stamp = pid_created(os.getpid())
    if not stamp:
        return -1.0
    try:
        if sys.platform == "win32":
            return time.time() - (int(stamp) / 1e7 - 11644473600)       # 100 ns since 1601
        up = float(Path("/proc/uptime").read_text(encoding="ascii").split()[0])
        return up - int(stamp) / os.sysconf("SC_CLK_TCK")
    except (OSError, ValueError, AttributeError):
        return -1.0


def same_process(pid: int, created: str) -> bool:
    """``pid`` is alive and (when a stamp was recorded) still the same process."""
    if not pid_alive(pid):
        return False
    if not created:
        return True
    now = pid_created(pid)
    return not now or now == created


def kill_pid(pid: int) -> None:
    if pid <= 0:
        return
    try:
        if sys.platform == "win32":
            import ctypes

            kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            handle = kernel32.OpenProcess(0x0001, False, pid)  # PROCESS_TERMINATE
            if handle:
                try:
                    kernel32.TerminateProcess(handle, 1)
                finally:
                    kernel32.CloseHandle(handle)
        else:
            import signal

            os.kill(pid, signal.SIGTERM)
    except OSError:
        pass


# -- worker side ---------------------------------------------------------------

def read_worker_handoff(path: str | os.PathLike) -> Optional[dict]:
    """The ``.handoff`` file next to a worker's stop file, or ``None``."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def owner_alive(parent_pid: int, handoff_file: Optional[str | os.PathLike],
                now: Optional[float] = None, alive=pid_alive) -> bool:
    """Should the worker keep running? (its window, or the window it was handed to, is there)

    Without a hand-over file this is simply "is my window still running".
    With one: the new owner counts once it is set; before that the worker
    waits until the deadline.
    """
    info = read_worker_handoff(handoff_file) if handoff_file else None
    if info is None:
        return alive(parent_pid) if parent_pid else True
    try:
        new_parent = int(info.get("parent") or 0)
        deadline = float(info.get("deadline") or 0.0)
    except (TypeError, ValueError):
        return alive(parent_pid) if parent_pid else True
    if new_parent:
        return alive(new_parent)
    now = time.time() if now is None else now
    return now < deadline or (bool(parent_pid) and alive(parent_pid))


def write_worker_handoff(stop_file: str | os.PathLike, deadline: float, parent: int = 0) -> None:
    path = handoff_path(stop_file)
    tmp = path.with_name(path.name + ".tmp")
    path.parent.mkdir(exist_ok=True)      # somebody tidied the temp folder: the game still looks there
    tmp.write_text(json.dumps({"deadline": round(deadline, 1), "parent": int(parent), "v": FILE_VERSION},
                              sort_keys=True), encoding="utf-8")
    os.replace(tmp, path)


def claim_worker(stop_file: str | os.PathLike, new_parent: int) -> bool:
    """The new window takes over the worker (keeps the deadline for the record)."""
    try:
        info = read_worker_handoff(handoff_path(stop_file)) or {}
    except OSError:
        return False
    try:
        deadline = float(info.get("deadline") or 0.0)
    except (TypeError, ValueError):
        deadline = 0.0
    try:
        write_worker_handoff(stop_file, deadline, new_parent)
        return True
    except OSError:
        return False


def hold_places(pool, jobs: Iterable["HandoffJob"]) -> None:
    """v2.1.7: games of the previous version keep their places until their run takes them over. Without
    this, the run that is ready first gave the place of a waiting game away and 33 games ran."""
    for job in jobs:
        pool.hold(job.appid, job.mode, lambda pid=job.pid, created=job.created: same_process(pid, created))


# -- app side --------------------------------------------------------------------

@dataclass
class HandoffJob:
    """One running worker, as the old window saw it."""
    mode: str                 # "idle" | "achievements"
    appid: int
    name: str
    pid: int
    created: str              # :func:`pid_created` stamp
    stop_file: str
    seconds: float            # planned run time (0 = endless)
    started_wall: float       # unix time when Steam accepted the game
    state: str = "running"
    unlocked_now: int = 0
    achievements_total: Optional[int] = None
    playtime_minutes: int = 0
    achievements_unlocked: int = 0
    extra: dict = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict) -> Optional["HandoffJob"]:
        try:
            total = data.get("achievements_total")
            return cls(
                mode=str(data["mode"]), appid=int(data["appid"]), name=str(data.get("name") or ""),
                pid=int(data["pid"]), created=str(data.get("created") or ""),
                stop_file=str(data["stop_file"]), seconds=float(data.get("seconds") or 0.0),
                started_wall=float(data.get("started_wall") or 0.0), state=str(data.get("state") or "running"),
                unlocked_now=int(data.get("unlocked_now") or 0),
                achievements_total=None if total is None else int(total),
                playtime_minutes=int(data.get("playtime_minutes") or 0),
                achievements_unlocked=int(data.get("achievements_unlocked") or 0),
                extra=dict(data.get("extra") or {}),
            )
        except (KeyError, TypeError, ValueError):
            return None


@dataclass
class Handoff:
    edition: str
    old_pid: int
    created: float
    version_from: str
    jobs: list[HandoffJob] = field(default_factory=list)
    modes: list[str] = field(default_factory=list)
    extra: dict = field(default_factory=dict)

    def jobs_for(self, mode: str) -> list[HandoffJob]:
        return [j for j in self.jobs if j.mode == mode]


# Steam's limit lasts about 90 minutes; a longer wait in a note is nonsense (or the clock was changed).
FREE_WAIT_MAX = 24 * 3600.0


def free_note(rest: Optional[dict], claimed: int = 0, imported: Iterable[int] = (), store: bool = True) -> dict:
    """v1.8.0: what the next program needs to carry on with Free Packages (``Handoff.extra["free"]``).

    ``rest``: the wait that is running now, ``{"until": <unix time>, "reason": str, "window": bool}``
    (``window``: the program's own counting ends it, no trial claims), or ``None`` while packages are added.
    ``store`` (v3.8.5): the Store search is used, not only the pasted list.
    """
    rest = rest or {}
    return {"claimed": int(claimed), "imported": [int(s) for s in imported], "reason": str(rest.get("reason") or ""),
            "until": round(float(rest.get("until") or 0.0), 1), "window": bool(rest.get("window")), "store": bool(store)}


def read_free_note(extra: dict, now: Optional[float] = None) -> Optional[dict]:
    """The note of the previous version, or ``None`` if it was not adding packages."""
    raw = extra.get("free")
    if not isinstance(raw, dict):
        return None
    now = time.time() if now is None else now
    try:
        imported = raw.get("imported")
        note = free_note(raw, raw.get("claimed") or 0, imported if isinstance(imported, list) else (),
                         raw.get("store", True))
    except (TypeError, ValueError, OverflowError):
        return free_note(None)
    if not now < note["until"] <= now + FREE_WAIT_MAX:
        note["until"] = 0.0
    return note


def free_rest(note: Optional[dict]) -> Optional[dict]:
    """The part of a note that says how long to wait; ``None``: start adding at once."""
    return {k: note[k] for k in ("until", "reason", "window")} if note and note["until"] else None


def save_app_handoff(path: Path, handoff: Handoff) -> None:
    data = {
        "created": round(handoff.created, 1),
        "edition": handoff.edition,
        "extra": handoff.extra,
        "jobs": [asdict(j) for j in sorted(handoff.jobs, key=lambda j: (j.mode, j.appid))],
        "modes": sorted(set(handoff.modes)),
        "old_pid": handoff.old_pid,
        "v": FILE_VERSION,
        "version_from": handoff.version_from,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_app_handoff(path: Path, edition: str, now: Optional[float] = None,
                     consume: bool = True) -> Optional[Handoff]:
    """Reads (and by default removes) the hand-over file of the previous version.

    Returns ``None`` when there is none, it belongs to the other edition or it
    is too old to still mean anything.
    """
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if consume:
        try:
            path.unlink()
        except OSError:
            pass
    if not isinstance(data, dict) or str(data.get("edition")) != edition:
        return None
    now = time.time() if now is None else now
    try:
        created = float(data.get("created") or 0.0)
    except (TypeError, ValueError):
        return None
    # the file holds tenths of a second, maybe rounded up: read at once, it is a blink "from the future"
    if not (-0.1 <= now - created <= MAX_AGE_SECONDS):
        return None
    jobs = [j for j in (HandoffJob.from_dict(x) for x in data.get("jobs") or [] if isinstance(x, dict)) if j]
    return Handoff(
        edition=edition, old_pid=int(data.get("old_pid") or 0), created=created,
        version_from=str(data.get("version_from") or ""), jobs=jobs,
        modes=[str(m) for m in data.get("modes") or []], extra=dict(data.get("extra") or {}),
    )


def read_out_lines(stop_file: str | os.PathLike, offset: int = 0) -> tuple[list[str], int]:
    """New complete lines of a worker's ``.out`` file from byte ``offset`` on."""
    path = out_path(stop_file)
    try:
        with open(path, "rb") as fh:
            fh.seek(offset)
            raw = fh.read()
    except OSError:
        return [], offset
    end = raw.rfind(b"\n")
    if end < 0:
        return [], offset
    chunk = raw[: end + 1]
    lines = [line.decode("utf-8", "replace").rstrip("\r") for line in chunk.split(b"\n")[:-1]]
    return lines, offset + len(chunk)


def final_status_in(lines: Iterable[str]) -> Optional[str]:
    """``finished`` / ``stopped`` / ``error`` when the worker reported its end."""
    result = None
    for line in lines:
        if " STATUS " in f" {line} ":
            parts = line.split("STATUS ", 1)[1].split()
            if parts and parts[0] in ("finished", "stopped", "error", "done"):
                result = "finished" if parts[0] == "done" else parts[0]
    return result


def remove_worker_files(stop_file: str | os.PathLike) -> None:
    try:
        paths = (handoff_path(stop_file), out_path(stop_file))
    except OSError:
        return
    for path in paths:
        try:
            path.unlink()
        except OSError:
            pass
