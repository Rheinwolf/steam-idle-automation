"""Self-destruct mode (v2.6.6): the whole library at once. This is not a simulation.

The mode starts one worker for EVERY game, far beyond the 32 Steam is known to count. The PC may run
out of memory and crash. So three things live here, all without a window and without an engine:

* :class:`Gate` – like the two keys of a rocket: somebody has to arm the mode first, and until at least
  120 seconds have passed no key in the world starts it. The PC keeps the time, a phone only shows it.
* :class:`BlackBox` – the flight recorder. Every line is on the disk (flush + fsync) before the next game
  may start, so after a blue screen the file still says what came last.
* :class:`SelfDestructRun` – the run itself, a :class:`scheduler.Scheduler` that starts in waves.

``engine_boom.py`` puts them together. Whether Steam counts the playtime of more than 32 games is not
known, so nothing here credits any hours.
"""
from __future__ import annotations

import ctypes
import functools
import os
import platform
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import family, hidden_games, licence, real_games, refund_guard
from .debug_log import dlog_error, dlog_warn
from .library import Game
from .safe_store import inside
from .scheduler import MODE_IDLE, Job, JobView, Scheduler, Snapshot, SteamSlotPool

MIN_TIMER = 120                 # seconds nobody can get around
OPEN_SECONDS = 600              # so long may "Start" be clicked afterwards, then the timer has to run again
WHATS = ("idle", "real", "both")   # the whole library idles | the installed games really start | both (v3.0.2)
KINDS = ("game", "free", "app", "tool", "demo", "extra", "family")
USUAL = tuple(k for k in KINDS if k != "demo")     # v4.0.6: demos only if somebody ticks them, and only while they are switched on at all
WORKER_MB = 42                  # memory one worker asks for, measured on a real Windows PC (38 to 45 MB)

DEFAULTS: dict[str, Any] = {
    "boom_timer_seconds": MIN_TIMER, "boom_kinds": list(USUAL), "boom_excluded": False,
    "boom_wave": 10, "boom_wave_pause": 1.0, "boom_minutes": 0, "boom_min_free_mb": 0,
    "boom_low_priority": True, "boom_resume": True, "boom_backup": True,
    "boom_beat_seconds": 1.0, "boom_keep_logs": 10,
    "boom_what": "idle", "boom_phone": False, "boom_real_pause": 5.0, "boom_real_max": 0, "boom_real_grace": 10}
LIMITS: dict[str, tuple[float, float]] = {
    "boom_timer_seconds": (MIN_TIMER, 3600), "boom_wave": (1, 200), "boom_wave_pause": (0.0, 60.0),
    "boom_minutes": (0, 43200), "boom_min_free_mb": (0, 65536), "boom_beat_seconds": (0.5, 30.0),
    "boom_keep_logs": (1, 200), "boom_real_pause": (0.0, 120.0), "boom_real_max": (0, 1000), "boom_real_grace": (0, 60)}


def options_from(settings: Any) -> dict[str, Any]:
    """Valid values for every key; ``settings`` is a Settings object or a mapping."""
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if key == "boom_kinds":
            kinds = [k for k in KINDS if k in value] if isinstance(value, (list, tuple)) else []
            out[key] = kinds or list(default)
        elif key == "boom_what":
            out[key] = value if value in WHATS else default
        elif isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
        else:
            low, high = LIMITS[key]
            try:
                number = float(value.replace(",", ".") if isinstance(value, str) else value)
            except (TypeError, ValueError, OverflowError):
                number = float(default)
            number = float(default) if number != number else max(low, min(high, number))
            out[key] = int(number) if isinstance(default, int) else number
    return out


def pick(games: Iterable[Game], settings: Any) -> list[Game]:
    """Everything that would start. "Done" does not matter here, but the protections always do: games that
    could still be refunded, borrowed games somebody else may need and games without a licence stay out."""
    opts = options_from(settings)
    kinds = set(opts["boom_kinds"])
    excluded = set() if opts["boom_excluded"] else set(hidden_games.left_alone(settings))
    return [g for g in games if g.kind in kinds and g.appid not in excluded and not licence.held(g.appid)
            and not family.held(g.appid) and not refund_guard.is_held(g.appid)]


def split(games: Iterable[Game], settings: Any, ready: Callable[[], Mapping[int, Path]]) -> tuple[list[Game], list[Game]]:
    """(what idles, what really starts); no game is in both. ``ready`` = :func:`real_games.installed`."""
    opts, games = options_from(settings), pick(games, settings)
    if opts["boom_what"] == "idle":
        return games, []
    real = real_games.pick(games, ready())
    real = real[:opts["boom_real_max"]] if opts["boom_real_max"] else real
    taken = {g.appid for g in real}
    return [g for g in games if g.appid not in taken] if opts["boom_what"] == "both" else [], real


# -- the two keys ---------------------------------------------------------------------------------------
@dataclass
class _Key:
    since: float
    wait: float
    what: str = ""      # the warning the person has read


class Gate:
    """Any thread. Knows its keys only in memory: after a restart of the program nothing is armed."""
    MOST = 16

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock, self._lock = clock, threading.Lock()
        self._keys: dict[str, _Key] = {}

    def arm(self, seconds: float = MIN_TIMER, what: str = "") -> str:
        with self._lock:
            now = self._clock()
            for token in [t for t, k in self._keys.items() if now - k.since > k.wait + OPEN_SECONDS]:
                del self._keys[token]
            while len(self._keys) >= self.MOST:
                del self._keys[next(iter(self._keys))]
            token = secrets.token_urlsafe(18)
            self._keys[token] = _Key(now, max(float(MIN_TIMER), float(seconds)), what)
            return token

    def left(self, token: str) -> Optional[float]:
        """Seconds until "Start" works, 0 = now, None = this key was never made or is too old."""
        with self._lock:
            key = self._keys.get(token) if isinstance(token, str) else None
            if key is None:
                return None
            gone = self._clock() - key.since
            return None if gone > key.wait + OPEN_SECONDS else max(0.0, key.wait - gone)

    def fits(self, token: str, what: str) -> bool:
        """Is this still what the warning said? A key for idling must not start real games."""
        with self._lock:
            key = self._keys.get(token) if isinstance(token, str) else None
            return key is None or key.what == what

    def use(self, token: str) -> str:
        """"" = go (the key is used up), else ``wait`` or ``unknown``."""
        left = self.left(token)
        if left is None:
            return "unknown"
        if left > 0:
            return "wait"
        with self._lock:
            return "" if self._keys.pop(token, None) is not None else "unknown"

    def cancel(self, token: str) -> None:
        with self._lock:
            self._keys.pop(token, None)

    def clear(self) -> None:
        with self._lock:
            self._keys.clear()


# -- how the PC feels ----------------------------------------------------------------------------------------
class _PerformanceInfo(ctypes.Structure):
    _fields_ = [("cb", ctypes.c_uint32), *((name, ctypes.c_size_t) for name in (
        "CommitTotal", "CommitLimit", "CommitPeak", "PhysicalTotal", "PhysicalAvailable", "SystemCache",
        "KernelTotal", "KernelPaged", "KernelNonpaged", "PageSize")),
        *((name, ctypes.c_uint32) for name in ("HandleCount", "ProcessCount", "ThreadCount"))]


class _Mac:
    """The numbers of macOS (v2.6.9), asked straight from the system library. No helper program is started:
    when the memory runs out, a new process would be the first thing to fail. Raises OSError without an answer."""
    CPU_LOAD, MEMORY = 3, 4                 # HOST_CPU_LOAD_INFO, HOST_VM_INFO64
    MEMORY_WORDS = 38                       # size of vm_statistics64 in 32-bit words; word 0 = free pages, 2 = inactive

    def __init__(self, lib: Any = None) -> None:
        self._lib = lib = lib or ctypes.CDLL("/usr/lib/libSystem.B.dylib")
        lib.mach_host_self.restype = ctypes.c_uint32
        for ask in (lib.host_statistics, lib.host_statistics64):
            ask.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
        lib.sysctlbyname.argtypes = [ctypes.c_char_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t]
        self._host = lib.mach_host_self()

    def _words(self, ask: Any, what: int, count: int) -> list[int]:
        words, size = (ctypes.c_uint32 * count)(), ctypes.c_uint32(count)
        if ask(self._host, what, ctypes.addressof(words), ctypes.addressof(size)):
            raise OSError(f"host_statistics {what}")
        return list(words)

    def _number(self, name: bytes, room: int) -> int:
        """The first 64 bits of a system value that is ``room`` bytes long."""
        value, size = (ctypes.c_int64 * (room // 8))(), ctypes.c_size_t(room)
        if self._lib.sysctlbyname(name, ctypes.addressof(value), ctypes.addressof(size), None, 0):
            raise OSError(name.decode())
        return value[0]

    def busy_idle(self) -> tuple[float, float]:
        user, system, idle, nice = self._words(self._lib.host_statistics, self.CPU_LOAD, 4)
        return float(user + system + nice), float(idle)

    def memory(self) -> dict[str, int]:
        words = self._words(self._lib.host_statistics64, self.MEMORY, self.MEMORY_WORDS)
        mb = 1024 * 1024
        return {"ram_free": (words[0] + words[2]) * os.sysconf("SC_PAGE_SIZE") // mb,
                "ram_total": self._number(b"hw.memsize", 8) // mb}

    def booted(self) -> float:
        return float(self._number(b"kern.boottime", 16))


@functools.lru_cache(maxsize=1)
def _mac() -> _Mac:
    return _Mac()


def _busy_idle() -> Optional[tuple[float, float]]:
    """Time all processors were busy and idle since the PC started, in whatever unit the system counts."""
    if sys.platform == "win32":
        idle, kernel, user = ctypes.c_uint64(), ctypes.c_uint64(), ctypes.c_uint64()
        if not ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel), ctypes.byref(user)):
            return None
        return float(kernel.value + user.value - idle.value), float(idle.value)      # "kernel" contains "idle"
    try:
        if sys.platform == "darwin":
            return _mac().busy_idle()
        parts = [float(x) for x in Path("/proc/stat").read_text().split("\n", 1)[0].split()[1:9]]
    except (OSError, ValueError, AttributeError):
        return None
    rest = parts[3] + parts[4]
    return sum(parts) - rest, rest


class Vitals:
    """Memory, load and processes of the whole PC. Missing numbers are simply left out."""

    def __init__(self) -> None:
        self._before = _busy_idle()

    def read(self) -> dict[str, int]:
        out = memory()
        now, before = _busy_idle(), self._before
        if now is not None and before is not None and sum(now) > sum(before):
            out["cpu"] = round(100 * (now[0] - before[0]) / (sum(now) - sum(before)))
        self._before = now
        return out


def memory() -> dict[str, int]:
    mb = 1024 * 1024
    try:
        if sys.platform == "win32":
            info = _PerformanceInfo()
            info.cb = ctypes.sizeof(info)
            if not ctypes.windll.kernel32.K32GetPerformanceInfo(ctypes.byref(info), info.cb):
                return {}
            pages = info.PageSize / mb
            return {"ram_free": int(info.PhysicalAvailable * pages), "ram_total": int(info.PhysicalTotal * pages),
                    "commit": int(info.CommitTotal * pages), "commit_limit": int(info.CommitLimit * pages),
                    "kernel": int(info.KernelTotal * pages), "processes": info.ProcessCount,
                    "threads": info.ThreadCount, "handles": info.HandleCount}
        if sys.platform == "darwin":
            return _mac().memory()
        rows = dict(line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines() if ":" in line)
        value = {k: int(v.split()[0]) // 1024 for k, v in rows.items() if v.split()}
        out = {"ram_free": value["MemAvailable"], "ram_total": value["MemTotal"]}
        if "Committed_AS" in value and "CommitLimit" in value:
            out.update(commit=value["Committed_AS"], commit_limit=value["CommitLimit"])
        return out
    except (OSError, ValueError, KeyError, IndexError, AttributeError):
        return {}


def booted() -> Optional[float]:
    """When the PC was started (wall clock), None = unknown."""
    try:
        if sys.platform == "win32":
            ticks = ctypes.windll.kernel32.GetTickCount64
            ticks.restype = ctypes.c_uint64
            return time.time() - ticks() / 1000
        if sys.platform == "darwin":
            return _mac().booted()
        return time.time() - float(Path("/proc/uptime").read_text().split()[0])
    except (OSError, ValueError, IndexError, AttributeError):
        return None


# -- the flight recorder -----------------------------------------------------------------------------------------
PREFIX, SUFFIX = "self_destruct_", ".log"
LAUNCH, STATE, END, NOTED = "LAUNCH", "STATE", "END", "NOTED"
_LINE = re.compile(r"^(\S+ \S+) \+\s*([\d.]+)s ([A-Z]+) ?(.*)$")
_PAIR = re.compile(r"\b([a-z_]+)=(-?\d+)\b")


class BlackBox:
    """A log of its own for one run. A line is on the disk when :meth:`note` returns.

    Any thread. Never raises after it is open: a full disk must not stop the recorder, it tries the next line."""

    def __init__(self, folder: Path, keep: int = 10) -> None:
        folder = Path(os.path.dirname(inside(folder, PREFIX + SUFFIX)))
        os.makedirs(folder, exist_ok=True)
        stamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        for old in files(folder)[max(0, int(keep) - 1):]:
            try:
                old.unlink()
            except OSError:
                pass
        n = 0
        while True:
            path = inside(folder, f"{PREFIX}{stamp}{f'_{n}' if n else ''}{SUFFIX}")
            try:
                self._fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_APPEND | getattr(os, "O_BINARY", 0), 0o600)
                break
            except FileExistsError:
                n += 1
        self.path = Path(path)
        self._lock, self._began = threading.Lock(), time.monotonic()
        self._spare: Optional[bytearray] = bytearray(4 * 1024 * 1024)      # given back when memory runs out
        self.lost = 0

    def note(self, kind: str, text: str = "") -> bool:
        try:
            gone = time.monotonic() - self._began
            clean = " ".join(str(text).split())
            now = time.time()
            stamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now)) + f".{int(now * 1000) % 1000:03d}"
            return self._write(f"{stamp} +{gone:9.3f}s {kind} {clean}\n".encode("utf-8", "replace"))
        except MemoryError:
            self._spare = None
            return self._write(b"0000-00-00 00:00:00.000 +0.000s MEMORY the program itself got no more memory\n")

    def _write(self, data: bytes) -> bool:
        with self._lock:
            if self._fd < 0:
                return False
            try:
                os.write(self._fd, data)
                os.fsync(self._fd)
                return True
            except OSError:
                self.lost += 1
                return False

    def close(self) -> None:
        with self._lock:
            fd, self._fd = self._fd, -1
        if fd >= 0:
            try:
                os.close(fd)
            except OSError:
                pass


def files(folder: Path) -> list[Path]:
    """The logs of all runs, newest first (the date is part of the name)."""
    try:
        return sorted((p for p in Path(folder).iterdir() if p.name.startswith(PREFIX) and p.name.endswith(SUFFIX)),
                      key=lambda p: p.name, reverse=True)
    except OSError:
        return []


@dataclass(frozen=True)
class Report:
    """What the log of one run says."""
    path: Path
    began: str = ""             # wall clock, as written
    total: int = 0
    seconds: float = 0.0        # until the last line that arrived
    peak: int = 0               # most games running at the same moment
    launched: int = 0
    failed: int = 0
    ram_free: int = -1          # MB in the last line, -1 = unknown
    ram_total: int = -1
    last: str = ""              # name of the last game that was started
    end: str = ""               # why it ended; "" = the log just stops, so something crashed
    rebooted: bool = False      # … and the PC has been started again since
    noted: bool = False         # the person has been told already
    pid: int = 0                # the program that wrote it

    @property
    def crashed(self) -> bool:
        return not self.end


def read_report(path: Path, boot: Optional[float] = None) -> Optional[Report]:
    """Reads what is there: after a crash the end of the file may be torn or full of zeros."""
    try:
        text = Path(path).read_bytes().replace(b"\0", b"").decode("utf-8", "replace")
    except OSError:
        return None
    found: dict[str, Any] = {}
    peak = launched = 0
    stamp = ""
    for line in text.splitlines():
        m = _LINE.match(line)
        if m is None:
            continue
        when, gone, kind, rest = m.groups()
        if kind == NOTED:
            found["noted"] = True
            continue
        if kind == "MEMORY":
            continue
        found.setdefault("began", when.split(".")[0])
        stamp = when
        found["seconds"] = max(found.get("seconds", 0.0), float(gone))
        numbers = {k: int(v) for k, v in _PAIR.findall(rest.split(" last=", 1)[0])} if kind != LAUNCH else {}
        if kind == LAUNCH:
            launched += 1
            found["last"] = rest.split(" ", 2)[2] if rest.count(" ") >= 2 else rest
        elif kind == END:
            found["end"] = rest.split(" ", 1)[0] or "stopped"
        elif kind == "SYSTEM":
            found["pid"] = numbers.get("pid", 0)
        elif kind == "START":
            found["total"] = numbers.get("total", 0)
        if kind in (STATE, END):
            peak = max(peak, numbers.get("running", 0))
            for key in ("failed", "ram_free", "ram_total"):
                if key in numbers:
                    found[key] = numbers[key]
    if not stamp:
        return None
    if boot is not None and "end" not in found:
        try:
            found["rebooted"] = time.mktime(time.strptime(stamp.split(".")[0], "%Y-%m-%d %H:%M:%S")) < boot
        except (ValueError, OverflowError):
            pass
    return Report(Path(path), peak=peak, launched=launched, **found)


def last_report(folder: Path) -> Optional[Report]:
    newest = files(folder)
    return read_report(newest[0], booted()) if newest else None


def mark_noted(report: Report) -> None:
    """The person has seen how it ended; the log stays."""
    try:
        with open(report.path, "ab") as fh:
            fh.write(f"\n{time.strftime('%Y-%m-%d %H:%M:%S')} +0s {NOTED}\n".encode())
    except OSError as exc:
        dlog_warn("boom", f"could not mark the report: {exc.__class__.__name__}")


# -- before the start ------------------------------------------------------------------------------------------------
BACKUPS = "self_destruct_backup"
KEEP_BACKUPS = 3
BACKUP_MOST = 256 * 1024 * 1024      # bigger databases are caches that can be fetched again


def backup(data: Path) -> Path:
    """Copies of the settings, lists and databases in the data folder. Raises ``OSError`` when one fails."""
    data = Path(data)
    root = data / BACKUPS
    target = root / time.strftime("%Y-%m-%d_%H-%M-%S")
    target.mkdir(parents=True, exist_ok=True)
    try:
        for path in sorted(data.iterdir()):
            if not path.is_file() or path.suffix not in (".json", ".db"):
                continue
            if path.suffix == ".json":
                shutil.copy2(path, target / path.name)
            elif path.stat().st_size <= BACKUP_MOST:
                source = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True, timeout=10)
                copy = sqlite3.connect(target / path.name)
                try:
                    source.backup(copy)
                finally:
                    copy.close()
                    source.close()
        if hasattr(os, "sync"):
            os.sync()
    except (OSError, sqlite3.Error) as exc:
        shutil.rmtree(target, ignore_errors=True)
        raise OSError(f"{exc.__class__.__name__}: {exc}") from exc
    for old in sorted((p for p in root.iterdir() if p.is_dir()), key=lambda p: p.name, reverse=True)[KEEP_BACKUPS:]:
        shutil.rmtree(old, ignore_errors=True)
    return target


# -- the run ------------------------------------------------------------------------------------------------------------
class _RunSettings:
    """The live settings, as a run without any goal sees them."""
    FIXED = {"target_mode": "hours", "skip_above_hours": 0.0, "hours_per_game": 0.0, "slot_share": False,
             "unlock_achievements": False, "schedule_apply_parallel": False}

    def __init__(self, base: Any, places: int) -> None:
        self.__dict__.update(_base=base, max_parallel=max(1, places), **self.FIXED)

    def __getattr__(self, name: str) -> Any:
        return getattr(self.__dict__["_base"], name)


class _Worker(Job):
    """Like any other game, but it says so when Windows has no room for it, and it leaves the PC some air."""
    remembered = False          # its hours are not proven, so the history of this program does not count them

    def __init__(self, game: Game, dll: Optional[str], stop_dir: Path, on_line: Callable[[Job, str], None],
                 steam_path: str, low: bool) -> None:
        self.low = low
        try:
            super().__init__(game, 0.0, False, dll, stop_dir, on_line, steam_path=steam_path)
        except (RuntimeError, MemoryError) as exc:          # no thread any more to read what it says
            process = getattr(self, "process", None)
            if process is not None:
                process.kill()
            raise OSError(f"{exc.__class__.__name__}: {exc}") from exc
        if low and sys.platform != "win32":
            try:
                os.setpriority(os.PRIO_PROCESS, self.process.pid, 10)
            except OSError:
                pass

    @property
    def flags(self) -> int:
        return subprocess.BELOW_NORMAL_PRIORITY_CLASS if self.low and sys.platform == "win32" else 0


class SelfDestructRun(Scheduler):
    """Starts every game in small waves and keeps them all until somebody stops it.

    ``fixed_seconds`` is 0, not None: for the rest of the program this is no normal run that could be handed
    to the next version, retargeted, paused and resumed, or whose failures say something about a licence."""

    def __init__(self, games: list[Game], settings: Any, box: BlackBox, *,
                 dll: Optional[str], slot_pool: SteamSlotPool, on_cleanup: Any = None,
                 real: Iterable[Game] = (), folders: Mapping[int, Path] = {}, steam: Optional[Path] = None,
                 on_low: Callable[[], None] = lambda: None, on_time: Callable[[], None] = lambda: None) -> None:
        # what a normal run would tell the window about every single game goes into the black box
        super().__init__(games, _RunSettings(settings, len(games)), set(), log=lambda text: box.note("WORKER", text), on_change=lambda *_a: None, dll=dll,
                         seconds=0.0, remember=False, mode=MODE_IDLE, on_cleanup=on_cleanup, slot_pool=slot_pool,
                         allow_achievements=False)
        self.opts, self.box = options_from(settings), box
        real = list(real)
        self.total += len(real)
        self.all_ids = frozenset(g.appid for g in (*games, *real))
        self.real_ids = frozenset(g.appid for g in real)
        self.real = real_games.RealGames(
            real, folders, steam, self._stop, pause=self.opts["boom_real_pause"], grace=self.opts["boom_real_grace"],
            on_launch=self._note_real, note=box.note, claim=lambda appid: slot_pool.try_acquire(appid, self.mode),
            release=slot_pool.release) if real else None
        self._ending = False
        self.reason = ""                # why it ends; the first reason counts
        self.launched = self._broken = self.peak = 0
        self.last = ""
        self.vitals: dict[str, int] = {}
        self.began = time.monotonic()
        self._told: set[int] = set()    # failures the black box knows
        self._on_low, self._on_time = on_low, on_time
        self._beats = threading.Thread(target=self._beat, name="black-box", daemon=True)
        self._over = threading.Event()

    # -- life ---------------------------------------------------------------------------------------------
    def start(self) -> None:
        o = self.opts
        self.box.note("SYSTEM", f"{platform.platform()} cores={os.cpu_count() or 0} pid={os.getpid()}")
        self.box.note("START", f"total={self.total} wave={o['boom_wave']} pause={o['boom_wave_pause']:g}s "
                               f"minutes={o['boom_minutes']} brake_mb={o['boom_min_free_mb']} low={int(o['boom_low_priority'])} "
                               f"real={len(self.real.waiting) if self.real else 0}")
        self._beats.start()
        super().start()
        if self.real is not None:
            self.real.start()

    @property
    def failed(self) -> int:
        return self._broken + (self.real.failed if self.real is not None else 0)

    @property
    def waiting(self) -> int:
        return len(self.pending) + (len(self.real.waiting) if self.real is not None else 0)

    def is_alive(self) -> bool:
        return super().is_alive() or self.real is not None and self.real.is_alive()

    def _note_real(self, game: Game) -> None:
        with self._lock:
            self.launched += 1
            number = self.launched
        self.last = game.name
        self.box.note(LAUNCH, f"{number}/{self.total} {game.appid} {game.name} (real)")

    def end(self, reason: str) -> None:
        """Any thread, returns at once: nothing starts any more, every worker is asked to go."""
        if self._ending:
            return
        self._ending = True
        self.reason = self.reason or reason
        numbers = self._numbers()       # as it was at this moment, so that the peak is not lost between two notes
        self._stop.set()
        self._wake.set()

        def work() -> None:
            self.box.note(STATE, numbers)
            self.box.note("STOPPING", reason)
            self.stop(30.0)

        threading.Thread(target=work, name="boom-stop", daemon=True).start()

    def stop(self, wait: float = 15.0) -> None:
        self.reason = self.reason or "stopped"
        if self.real is not None and self.reason == "stopped":
            self.real.hurry(wait)
        super().stop(wait)
        for _ in range(5):              # a game that was just starting when the order came
            if not self.jobs:
                break
            super().stop(5.0)
        if self.real is not None:
            self.real.join(self.opts["boom_real_grace"] + real_games.LATE_SECONDS + real_games.STRAGGLER_SECONDS)

    def pause(self) -> int:
        """There is no pause: coming back from one would start the whole library again without any warning."""
        self.end("paused")
        return 0

    def close(self) -> None:
        """All workers are gone: the last line, which tells the next start that nothing crashed."""
        self._over.set()
        if self._beats.is_alive():
            self._beats.join(timeout=5)
        self.box.note(END, f"{self.reason or 'empty'} {self._numbers()}")
        self.box.close()

    # -- a run nobody else changes ---------------------------------------------------------------------------
    def enqueue_games(self, games: Iterable[Game], **_kw: Any) -> list[Game]:
        return []

    def make_room(self, pick: str) -> int:
        return 0

    def restart_games(self, appids: Iterable[int]) -> int:
        return 0

    def take_back(self, minutes: Mapping[int, int]) -> None:
        pass

    def set_schedule_cap(self, cap: int) -> None:
        pass

    def flush_completed_deltas(self) -> tuple[dict[int, float], dict[int, int]]:
        return {}, {}

    def snapshot(self) -> Snapshot:
        snap = super().snapshot()
        if self.real is not None:
            snap.running += [JobView(g.appid, g.name, state, seconds, 0.0, 0.0, start_hours=g.playtime_hours)
                             for g, state, seconds in self.real.rows()]
            snap.pending += list(self.real.waiting)
        return replace(snap, endless=True, completed={}, completed_unlocked={}, known_totals={})

    # -- launching ----------------------------------------------------------------------------------------------
    def _fill(self) -> None:
        """One wave after the other. The lock is free in between, so "Stop" and the window never wait."""
        while self.pending and not self._stop.is_set() and not self.hold():
            waiting = 0
            for _n in range(min(self.opts["boom_wave"], len(self.pending))):
                if self._stop.is_set():
                    return
                waiting += not self._launch()
            self._reap()
            if waiting and waiting >= len(self.pending):
                return              # the rest still belongs to somebody else (trading cards); the loop asks again
            if self._stop.wait(self.opts["boom_wave_pause"]):
                return

    def _launch(self) -> bool:
        with self._lock:
            if not self.pending:
                return False
            game = self.pending.pop(0)
        if not self.slot_pool.try_acquire(game.appid, self.mode):
            with self._lock:
                self.pending.append(game)
            return False
        self.last = game.name
        self.box.note(LAUNCH, f"{self.launched + 1}/{self.total} {game.appid} {game.name}")     # first the line, then the game
        try:
            job = _Worker(game, self.dll, self._stop_dir, self._on_line, getattr(self.settings, "steam_path", "") or "",
                          self.opts["boom_low_priority"])
        except (OSError, MemoryError) as exc:
            self.slot_pool.release(game.appid)
            with self._lock:
                self._broken += 1
                self.finished += 1
                self.history.append((game.name, "error", ""))
            self.box.note("FAILED", f"{game.appid} could not be started: {exc}")
            dlog_error("boom", f"[{game.appid}] could not be started: {exc}")
            return True
        with self._lock:
            self.launched += 1
            self.jobs.append(job)
        if self._stop.is_set():
            job.request_stop()
        return True

    def _reap(self) -> None:
        super()._reap()
        with self._lock:
            self._broken = sum(1 for _name, state, _detail in self.history if state in ("error", licence.NO_LICENCE))

    def _on_line(self, job: Job, line: str) -> None:
        """Hundreds of games talk at the same time: only failures are worth a line."""
        if job.final_status not in ("error", licence.NO_LICENCE) or job.game.appid in self._told:
            return
        self._told.add(job.game.appid)
        self.box.note("FAILED", f"{job.game.appid} {job.game.name}: {line.split('STATUS ', 1)[-1]}"[:400])

    # -- the heart beat --------------------------------------------------------------------------------------------
    def count(self) -> tuple[int, int]:
        """Games that run and games that are just starting."""
        states = [j.state for j in list(self.jobs)]
        if self.real is not None:
            states += [state for _g, state, _s in self.real.rows()]
        running = sum(1 for s in states if s == "running")
        return running, len(states) - running

    def _numbers(self) -> str:
        running, starting = self.count()
        self.peak = max(self.peak, running)
        parts = {"running": running, "starting": starting, "failed": self.failed, "waiting": self.waiting, **self.vitals}
        return " ".join(f"{k}={v}" for k, v in parts.items())

    def _beat(self) -> None:
        if sys.platform == "win32":     # the recorder gets the processor before anybody else
            try:
                ctypes.windll.kernel32.SetThreadPriority(ctypes.c_void_p(-2), 2)
            except (OSError, AttributeError):
                pass
        vitals, low = Vitals(), 0
        limit, minutes = self.opts["boom_min_free_mb"], self.opts["boom_minutes"]
        while True:
            try:
                self.vitals = vitals.read()
                self.box.note(STATE, f"{self._numbers()} last={self.last}")
                low = low + 1 if limit and 0 <= self.vitals.get("ram_free", limit) < limit else 0
                if low >= 2 and not self.reason:
                    self.end("memory")
                    self._on_low()
                if minutes and time.monotonic() - self.began >= minutes * 60 and not self.reason:
                    self.end("time")
                    self._on_time()
            except Exception as exc:  # noqa: BLE001 - the recorder is the last one to give up
                self.box.note("RECORDER", exc.__class__.__name__)
            if self._over.wait(self.opts["boom_beat_seconds"]):
                return
