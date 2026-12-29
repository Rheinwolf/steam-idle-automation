"""Which game ran when, kept for good (v1.9.8).

Until now the programs forgot this: ``eta_stats.json`` keeps three weeks of activity without
games, and the log only holds its last parts. The year in review needs the runs themselves.

One file per year in the data folder, ``play_history_2026.json``, shared by both programs::

    {"accounts": {"<SteamID64>": {"since": 1798000000,          recording began
                                  "log": [1797000000, …],        first/last run found in the log
                                  "idle": {"<start>-<appid>": <end>, …},
                                  "ach":  {…},                   runs that only unlock achievements
                                  "free": {"<package>": <time>}}},
     "names": {"<appid>": "…"}}

Only facts go in: start and end of a worker that Steam accepted. A run belongs to the file of the
year it began in. The same run seen twice (log and recorder, both programs, before and after an
update) overlaps itself; :func:`merge_spans` counts such time once.

No window code.
"""
from __future__ import annotations

import re
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import account_switch, config as cfg, safe_store
from .debug_log import get_logger
from .library import detect_local_steam_id, find_steam_folder

IDLE, ACH = "idle", "ach"
KINDS = (IDLE, ACH)
UNKNOWN = "unknown"         # no SteamID known when the run was noted
POLL_SECONDS = 1.0
SAVE_SECONDS = 300.0
ASLEEP_SECONDS = 120.0      # no look for this long: the computer slept, nothing ran

_FILE = re.compile(r"^play_history_(\d{4})\.json$")
_STAMP = r"^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)"
_LOG_RUN = re.compile(_STAMP + r".*?\] reaped appid=(\d+) name=(.*) mode=(\w+) final=(?!error)\w+ rc=\S+ elapsed=([\d.]+)s")
_LOG_RUN_DART = re.compile(_STAMP + r".*?exited appid=(\d+) owner=(\w+) code=.*? elapsed=(\d+)s")
_LOG_FREE = re.compile(_STAMP + r".*?claim_free_license subid=(\d+) -> status=claimed ")


def file_for(folder: Path, year: int) -> Path:
    return Path(folder) / f"play_history_{year:04d}.json"


def files_in(folder: Path) -> list[tuple[int, Path]]:
    try:
        found = [(int(m.group(1)), p) for p in Path(folder).iterdir() if (m := _FILE.match(p.name))]
    except OSError:
        return []
    return sorted(found)


def year_of(ts: float) -> int:
    return time.localtime(ts).tm_year


def merge_spans(spans: Iterable[tuple[float, float]]) -> list[tuple[float, float]]:
    """Overlapping or touching stretches of time as one."""
    out: list[tuple[float, float]] = []
    for start, end in sorted(spans):
        if end <= start:
            continue
        if out and start <= out[-1][1]:
            if end > out[-1][1]:
                out[-1] = (out[-1][0], end)
        else:
            out.append((start, end))
    return out


# ------------------------------------------------------------------------------ the file

def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def combine(disk: Any, ours: Any) -> dict:
    """Both sides together: nothing is lost, a run keeps its later end, ``since`` its earlier start."""
    disk, ours = _dict(disk), _dict(ours)
    out = {**ours, **disk}
    accounts = {k: dict(_dict(v)) for k, v in _dict(disk.get("accounts")).items()}
    for sid, new in _dict(ours.get("accounts")).items():
        have, new = accounts.setdefault(sid, {}), _dict(new)
        for part, value in new.items():
            old = have.get(part)
            if part == "since":
                have[part] = min(value, old) if isinstance(old, (int, float)) else value
            elif part == "log":
                pair = [*(old if isinstance(old, list) else []), *value]
                have[part] = [min(pair), max(pair)] if pair else []
            else:
                pick = min if part == "free" else max
                box = dict(_dict(old))
                for key, stamp in value.items():
                    box[key] = pick(stamp, box[key]) if isinstance(box.get(key), (int, float)) else stamp
                have[part] = box
    out["accounts"] = accounts
    out["names"] = {**_dict(disk.get("names")), **_dict(ours.get("names"))}
    return out


def save(folder: Path, year: int, ours: dict) -> None:
    path = file_for(folder, year)
    with safe_store.FileLock(path):
        disk = safe_store.read_json(path, default={}, expect=dict)
        safe_store.not_from_backup(path)
        safe_store.atomic_write_json(path, combine(disk, ours))


@dataclass
class History:
    """What the files say about one account; times are Unix seconds."""
    runs: dict[str, dict[int, list[tuple[float, float]]]] = field(default_factory=lambda: {k: {} for k in KINDS})
    free: list[float] = field(default_factory=list)
    names: dict[int, str] = field(default_factory=dict)
    since: Optional[float] = None       # recorded all the time from here on
    log_from: Optional[float] = None    # oldest run found in the log


def load(folder: Path, account: str) -> History:
    out = History()
    for _year, path in files_in(folder):
        doc = _dict(safe_store.read_json(path, default={}, expect=dict))
        for appid, name in _dict(doc.get("names")).items():
            if str(appid).isdigit():
                out.names[int(appid)] = str(name)
        mine = _dict(_dict(doc.get("accounts")).get(account))
        for kind in KINDS:
            for key, end in _dict(mine.get(kind)).items():
                start, _, appid = str(key).partition("-")
                if start.isdigit() and appid.isdigit() and isinstance(end, (int, float)) and end > int(start):
                    out.runs[kind].setdefault(int(appid), []).append((float(start), float(end)))
        out.free += [float(v) for v in _dict(mine.get("free")).values() if isinstance(v, (int, float))]
        since, log = mine.get("since"), mine.get("log")
        if isinstance(since, (int, float)):
            out.since = min(out.since or since, since)
        if isinstance(log, list) and log:
            out.log_from = min(out.log_from or log[0], log[0])
    for games in out.runs.values():
        for appid in games:
            games[appid] = merge_spans(games[appid])
    out.free.sort()
    return out


def idled(history: Optional[History], appid: int) -> list[tuple[float, float]]:
    """When this program ran the game, for hours or for achievements; time that both ran counts once (v3.4.2)."""
    return [] if history is None else merge_spans([*history.runs[IDLE].get(appid, ()), *history.runs[ACH].get(appid, ())])


def idled_minutes(playtime: int, spans: Iterable[tuple[float, float]]) -> int:
    """How much of Steam's minutes that was. Whoever shows real hours subtracts exactly this, so every page says the same."""
    return min(max(0, playtime), round(sum(b - a for a, b in spans) / 60))


# ------------------------------------------------------------------------------ old runs from the log

def read_log(paths: Iterable[Path], account: str, until: float) -> dict[int, dict]:
    """Runs and free packages the log still knows, as documents by year. Only lines that name a run's
    length count, so days that were logged with fewer details stay empty instead of being guessed."""
    years: dict[int, dict] = {}

    def box(ts: float) -> dict:
        doc = years.setdefault(year_of(ts), {"accounts": {account: {}}, "names": {}})
        mine = doc["accounts"][account]
        first, last = mine.get("log") or (ts, ts)
        mine["log"] = [int(min(first, ts)), int(max(last, ts))]
        return doc

    for path in paths:
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if "reaped appid=" in line:
                        m = _LOG_RUN.match(line)
                        found = (m[1], m[2], m[3].strip("'\""), m[4], m[5]) if m else None
                    elif "exited appid=" in line:
                        m = _LOG_RUN_DART.match(line)
                        found = (m[1], m[2], "", m[3], m[4]) if m else None
                    elif "status=claimed " in line:
                        m = _LOG_FREE.match(line)
                        if m:
                            ts = _wall(m[1])
                            if 0 < ts <= until:
                                box(ts)["accounts"][account].setdefault("free", {})[m[2]] = int(ts)
                        continue
                    else:
                        continue
                    if not found:
                        continue
                    end, seconds = _wall(found[0]), float(found[4])
                    if seconds < 1 or not 0 < end <= until:
                        continue
                    start = int(end - seconds)
                    doc = box(start)
                    kind = ACH if found[3].startswith("ach") else IDLE
                    doc["accounts"][account].setdefault(kind, {})[f"{start}-{found[1]}"] = int(end)
                    if found[2]:
                        doc["names"][found[1]] = found[2]
        except OSError:
            continue
    return years


def _wall(text: str) -> float:
    try:
        return time.mktime(time.strptime(text, "%Y-%m-%d %H:%M:%S"))
    except (ValueError, OverflowError):
        return 0.0


# ------------------------------------------------------------------------------ recording

@dataclass
class _Seen:
    job: Any
    kind: str
    account: str
    start: Optional[int] = None


class Recorder:
    """Looks at the running workers once a second and writes every few minutes."""

    def __init__(self, folder: Callable[[], Path], account: Callable[[], str],
                 clock: Callable[[], float] = time.time) -> None:
        self.folder, self.account, self.clock = folder, account, clock
        self._seen: list[_Seen] = []
        self._docs: dict[int, dict] = {}
        self._lock = threading.RLock()
        self._last = 0.0
        self._saved = clock()
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    # -- what the rest of the program calls
    def watch(self, job: Any, kind: str) -> None:
        with self._lock:
            self._seen.append(_Seen(job, kind, self._account()))

    def note_free(self, package: Any, now: Optional[float] = None) -> None:
        now = self.clock() if now is None else now
        with self._lock:
            self._mine(now, self._account()).setdefault("free", {})[str(package)] = int(now)

    def begin(self, log_parts: Callable[[], Iterable[Path]] = tuple) -> None:
        """Start recording; the first time ever the log is searched for older runs."""
        self._thread = threading.Thread(target=self._run, args=(log_parts,), name="play-history", daemon=True)
        self._thread.start()

    def close(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5)
        self.look()
        self.flush()

    # -- inside
    def _account(self) -> str:
        try:
            return self.account() or UNKNOWN
        except Exception:  # noqa: BLE001 - never stop a game because of a statistic
            return UNKNOWN

    def _mine(self, ts: float, account: str) -> dict:
        doc = self._docs.setdefault(year_of(ts), {"accounts": {}, "names": {}})
        return doc["accounts"].setdefault(account, {})

    def _run(self, log_parts: Callable[[], Iterable[Path]]) -> None:
        try:
            self._first_time(list(log_parts()))
        except OSError:
            pass
        while not self._stop.wait(POLL_SECONDS):
            self.look()
            if self.clock() - self._saved >= SAVE_SECONDS:
                self.flush()

    def _first_time(self, parts: list[Path]) -> None:
        now, account = self.clock(), self._account()
        if account == UNKNOWN or load(self.folder(), account).since is not None:
            return
        for year, doc in read_log(parts, account, now).items():
            save(self.folder(), year, doc)
        save(self.folder(), year_of(now), {"accounts": {account: {"since": int(now)}}})

    def look(self) -> None:
        now = self.clock()
        with self._lock:
            slept = bool(self._last) and now - self._last > ASLEEP_SECONDS
            still = []
            for seen in self._seen:
                job, alive = seen.job, seen.job.process.poll() is None
                if seen.start is None:
                    if getattr(job, "state", "") != "running":     # Steam has not accepted it (yet)
                        if alive:
                            still.append(seen)
                        continue
                    seen.start = int(now - max(0.0, time.monotonic() - job.started))
                elif slept:
                    seen.start = int(now)
                if now - seen.start >= 1:
                    self._mine(seen.start, seen.account).setdefault(seen.kind, {})[
                        f"{seen.start}-{job.game.appid}"] = int(now)
                    self._docs[year_of(seen.start)]["names"][str(job.game.appid)] = job.game.name
                if alive:
                    still.append(seen)
            self._seen = still
            self._last = now

    def flush(self) -> None:
        with self._lock:
            docs, self._docs, self._saved = self._docs, {}, self.clock()
        for year, doc in docs.items():
            try:
                save(self.folder(), year, doc)
            except OSError:         # kept for the next try
                with self._lock:
                    self._docs[year] = combine(doc, self._docs.get(year))


_recorder: Optional[Recorder] = None


def start(folder: Callable[[], Path], account: Callable[[], str],
          log_parts: Callable[[], Iterable[Path]] = tuple) -> Recorder:
    """Called once by the program that owns the window. Tests and tools that never call it record nothing."""
    global _recorder
    stop()
    _recorder = Recorder(folder, account)
    _recorder.begin(log_parts)
    return _recorder


def account_of(settings: Any) -> str:
    """Whose runs these are: the account whose lists are laid out, else the one in the settings, else Steam's."""
    return (account_switch.ProfileStore(cfg.DATA_DIR).active() or settings.steam_id.strip()
            or detect_local_steam_id(find_steam_folder(settings.steam_path)) or "")


def _log_parts() -> list[Path]:
    """The log does not say whose run it was, so it only counts while there is one account."""
    if account_switch.ProfileStore(cfg.DATA_DIR).active():
        return []
    return [*reversed(get_logger().part_paths()), cfg.LOG_FILE]


def start_for(settings: Any) -> Recorder:
    """What window and server mode call once their log is open."""
    return start(lambda: cfg.DATA_DIR, lambda: account_of(settings), _log_parts)


def stop() -> None:
    global _recorder
    old, _recorder = _recorder, None
    if old is not None:
        old.close()


def flush() -> None:
    if _recorder is not None:
        _recorder.look()
        _recorder.flush()


def watch(job: Any, kind: str) -> None:
    if _recorder is not None:
        _recorder.watch(job, kind)


def note_free(package: Any) -> None:
    if _recorder is not None and package is not None:
        _recorder.note_free(package)
