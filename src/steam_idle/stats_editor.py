"""Stats editor (B): read and change a game's numeric Steam stats ("Kills: 1000").

Same idea as Steam Achievement Manager's "Statistics" tab, but every safety rule is
an option the user can switch off (all of them on by default = recommended):

* the stat definitions (name, type, min/max, increment-only, protected) come from
  Steam's own schema cache ``appcache/stats/UserGameStatsSchema_<appid>.bin``;
* the worker (``--list-stats`` / ``--set-stat`` / ``--reset-stats``) does the Steam
  part and prints ``STAT_*`` lines that this module parses;
* :func:`plan_stat_changes` checks the wanted values against the options and says
  for every change whether it is ok, only worth a warning or blocked;
* before every change a backup of the old values can be written, so one click
  puts everything back (:func:`save_backup` / :func:`list_backups`).

"""

from __future__ import annotations

import json
import math
import os
import re
import struct
import subprocess
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

KIND_INT = "int"
KIND_FLOAT = "float"
KIND_AVGRATE = "avgrate"
KINDS = (KIND_INT, KIND_FLOAT, KIND_AVGRATE)

# schema "type": newer schemas use words, older ones numbers (type_int)
_TYPE_WORDS = {"int": KIND_INT, "integer": KIND_INT, "float": KIND_FLOAT, "avgrate": KIND_AVGRATE,
               "averagerate": KIND_AVGRATE}
_TYPE_NUMBERS = {1: KIND_INT, 2: KIND_FLOAT, 3: KIND_AVGRATE}

# Stats whose permission has bit 2 set are written by the game's server only; Steam
# ignores a client change (SAM calls them "protected").
STAT_PERMISSION_PROTECTED = 2

INT32_MIN, INT32_MAX = -2**31, 2**31 - 1

CONFIRM_MODES = ("always", "warnings", "never")   # ask before saving: always / only with warnings / never

# Option defaults (= recommended values). Keys are the config.json names.
DEFAULTS = {
    "stats_editor_enabled": True,       # show the "Stats" tab in the achievement window
    "stats_confirm": "always",          # always | warnings | never
    "stats_respect_limits": True,       # keep values inside the schema's min/max
    "stats_respect_increment_only": True,  # never lower an increment-only stat
    "stats_respect_max_change": True,   # warn when one change is bigger than the schema's maxchange
    "stats_edit_protected": False,      # also send changes for protected (server-only) stats
    "stats_show_protected": True,       # list protected stats (read-only unless the option above)
    "stats_show_avgrate": True,         # list average-rate stats (always read-only)
    "stats_warn_percent": 1000.0,       # warn when a value grows/shrinks by more than N % (0 = off)
    "stats_warn_absolute": 1_000_000.0,  # warn when a value changes by more than N (0 = off)
    "stats_backup": True,               # write a backup of the old values before every change
    "stats_backup_keep": 20,            # backups kept per game (0 = keep all)
    "stats_reset_enabled": False,       # show the "reset all stats" button
    "stats_reset_achievements_too": False,  # the reset also locks every achievement again
    "stats_save_wait_seconds": 5,       # how long the worker stays connected so Steam uploads the change
    "stats_float_decimals": 2,          # decimals shown for float stats
    "achv_confirm": True,               # ask before unlocking/locking achievements
    "achv_fetch_percent": True,         # load worldwide unlock rates for the achievement list
    "achv_default_filter": "all",       # all | unlocked | locked
    "achv_allow_protected": False,      # also try protected achievements (Steam usually ignores it)
    "achv_allow_closed": False,         # also try achievements of missing DLCs and archived ones (v4.9.7)
}
ACHV_FILTERS = ("all", "unlocked", "locked", "reachable", "closed")


def normalize_options(values: dict) -> dict:
    """Return every option with a valid value (unknown/broken ones fall back to the default)."""
    out: dict = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        try:
            if isinstance(default, bool):
                out[key] = raw if isinstance(raw, bool) else str(raw).strip().lower() in ("1", "true", "yes", "on")
            elif isinstance(default, int):
                out[key] = int(float(raw))
            elif isinstance(default, float):
                value = float(raw)
                out[key] = value if math.isfinite(value) else default
            else:
                out[key] = str(raw)
        except (TypeError, ValueError):
            out[key] = default
    if out["stats_confirm"] not in CONFIRM_MODES:
        out["stats_confirm"] = DEFAULTS["stats_confirm"]
    if out["achv_default_filter"] not in ACHV_FILTERS:
        out["achv_default_filter"] = DEFAULTS["achv_default_filter"]
    out["stats_warn_percent"] = max(0.0, out["stats_warn_percent"])
    out["stats_warn_absolute"] = max(0.0, out["stats_warn_absolute"])
    out["stats_backup_keep"] = max(0, min(out["stats_backup_keep"], 1000))
    out["stats_save_wait_seconds"] = max(1, min(out["stats_save_wait_seconds"], 120))
    out["stats_float_decimals"] = max(0, min(out["stats_float_decimals"], 6))
    return out


def options_from(settings: object) -> dict:
    """The editor options of a Settings object (or a dict)."""
    if isinstance(settings, dict):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


# -- schema ----------------------------------------------------------------------------------

def _num(value: object, default: Optional[float]) -> Optional[float]:
    try:
        out = float(str(value).strip()) if isinstance(value, str) else float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return default
    return out if math.isfinite(out) else default


def _flag(value: object) -> bool:
    if isinstance(value, str):
        return value.strip().lower() in ("1", "true", "yes")
    try:
        return bool(int(value))  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return False


def _localized(node: object, language: str, fallback: str) -> str:
    if isinstance(node, str):
        return node or fallback
    if isinstance(node, dict):
        for key in (language.lower(), "english"):
            val = node.get(key)
            if isinstance(val, str) and val:
                return val
        for val in node.values():
            if isinstance(val, str) and val:
                return val
    return fallback


def _kind(sdef: dict) -> Optional[str]:
    raw = sdef.get("type")
    if isinstance(raw, str):
        word = raw.strip().lower()
        if word in _TYPE_WORDS:
            return _TYPE_WORDS[word]
        if word.isdigit():
            return _TYPE_NUMBERS.get(int(word))
        return None
    for key in ("type_int", "type"):
        val = sdef.get(key)
        if isinstance(val, int):
            return _TYPE_NUMBERS.get(val)
    return None


@dataclass
class StatDef:
    name: str
    display: str
    kind: str
    default: float = 0.0
    min: Optional[float] = None
    max: Optional[float] = None
    max_change: float = 0.0
    increment_only: bool = False
    protected: bool = False
    permission: int = 0


def parse_stat_schema(buf: bytes, appid: int, language: str = "english") -> list[StatDef]:
    """Every numeric stat (int, float, average rate) of a ``UserGameStatsSchema`` blob."""
    from .library import _read_bvdf_skipping

    kv, _ = _read_bvdf_skipping(buf, 0, {"progress"})
    root = kv.get(str(appid)) or (next(iter(kv.values())) if kv else {})
    block = root.get("stats", {}) if isinstance(root, dict) else {}
    out: list[StatDef] = []
    if not isinstance(block, dict):
        return out
    for _sid, sdef in block.items():
        if not isinstance(sdef, dict):
            continue
        kind = _kind(sdef)
        if kind is None:
            continue
        name = str(sdef.get("name") or "").strip()
        if not name:
            continue
        display = sdef.get("display")
        label = _localized(display.get("name") if isinstance(display, dict) else None, language, name)
        perm = int(_num(sdef.get("permission"), 0) or 0)
        out.append(StatDef(
            name=name, display=label, kind=kind,
            default=_num(sdef.get("default"), 0.0) or 0.0,
            min=_num(sdef.get("min"), None), max=_num(sdef.get("max"), None),
            max_change=abs(_num(sdef.get("maxchange"), 0.0) or 0.0),
            increment_only=_flag(sdef.get("incrementonly")),
            protected=bool(perm & STAT_PERMISSION_PROTECTED), permission=perm,
        ))
    return out


def read_stat_schema(steam: Optional[Path], appid: int, language: str = "english") -> list[StatDef]:
    """Stat definitions of one game from Steam's local schema cache (empty when unknown)."""
    if steam is None:
        return []
    try:
        path = _inside(steam, os.path.join("appcache", "stats", f"UserGameStatsSchema_{int(appid)}.bin"))
        with open(path, "rb") as fh:
            return parse_stat_schema(fh.read(), int(appid), language)
    except (OSError, ValueError, struct.error, IndexError, KeyError):
        return []


# -- rows ------------------------------------------------------------------------------------

@dataclass
class StatRow:
    name: str
    display: str
    kind: str
    value: Optional[float] = None   # None = Steam did not answer for this stat
    default: float = 0.0
    min: Optional[float] = None
    max: Optional[float] = None
    max_change: float = 0.0
    increment_only: bool = False
    protected: bool = False

    @classmethod
    def from_dict(cls, data: dict) -> "StatRow":
        kind = str(data.get("kind") or KIND_INT)
        return cls(
            name=str(data.get("name") or ""),
            display=str(data.get("display") or data.get("name") or ""),
            kind=kind if kind in KINDS else KIND_INT,
            value=_num(data.get("value"), None) if data.get("ok", True) else None,
            default=_num(data.get("default"), 0.0) or 0.0,
            min=_num(data.get("min"), None), max=_num(data.get("max"), None),
            max_change=_num(data.get("max_change"), 0.0) or 0.0,
            increment_only=bool(data.get("increment_only")),
            protected=bool(data.get("protected")),
        )

    @property
    def editable_kind(self) -> bool:
        return self.kind in (KIND_INT, KIND_FLOAT)


def visible_rows(rows: Iterable[StatRow], options: dict, needle: str = "", show: str = "all",
                 pending: Optional[dict] = None) -> list[StatRow]:
    """Rows the table shows: options (protected / avg rate) + search + filter (all|changed|nondefault)."""
    needle = needle.strip().lower()
    pending = pending or {}
    out = []
    for row in rows:
        if row.protected and not options.get("stats_show_protected", True):
            continue
        if row.kind == KIND_AVGRATE and not options.get("stats_show_avgrate", True):
            continue
        if show == "changed" and row.name not in pending:
            continue
        if show == "nondefault" and (row.value is None or row.value == row.default):
            continue
        if needle and needle not in f"{row.display} {row.name}".lower():
            continue
        out.append(row)
    return out


def format_value(value: Optional[float], kind: str, decimals: int = 2) -> str:
    if value is None:
        return "?"
    if kind == KIND_INT:
        return str(int(value))
    return f"{value:.{max(0, decimals)}f}"


def parse_value(text: str, kind: str) -> Optional[float]:
    """User input -> number (accepts 1.5 and 1,5 and 1 000; ints must be whole). None = invalid."""
    cleaned = str(text).strip().replace("\u00a0", "").replace(" ", "").replace("_", "")
    if not cleaned:
        return None
    if "," in cleaned and "." not in cleaned:
        cleaned = cleaned.replace(",", ".")
    else:
        cleaned = cleaned.replace(",", "")
    try:
        value = float(cleaned)
    except ValueError:
        return None
    if not math.isfinite(value):
        return None
    if kind == KIND_INT:
        if value != int(value) or not (INT32_MIN <= value <= INT32_MAX):
            return None
        return float(int(value))
    return value


# -- planning --------------------------------------------------------------------------------

OK, WARN, BLOCK = "ok", "warn", "block"


@dataclass
class PlannedChange:
    name: str
    display: str
    kind: str
    old: Optional[float]
    new: float
    verdict: str = OK
    reasons: list[str] = field(default_factory=list)   # reason keys (i18n: stats_reason_<key>)


def plan_stat_changes(rows: Iterable[StatRow], pending: dict[str, float], options: dict) -> list[PlannedChange]:
    """Check every wanted value against the options.

    Reasons: ``unknown``, ``avgrate``, ``protected``, ``below_min``, ``above_max``,
    ``increment_only``, ``max_change``, ``big_percent``, ``big_absolute``, ``unchanged``.
    A switched-off option turns its "block" into nothing; warnings never block.
    """
    by_name = {r.name: r for r in rows}
    out: list[PlannedChange] = []
    for name, new in pending.items():
        row = by_name.get(name)
        if row is None:
            out.append(PlannedChange(name, name, KIND_INT, None, new, BLOCK, ["unknown"]))
            continue
        change = PlannedChange(name, row.display, row.kind, row.value, new)
        block: list[str] = []
        warn: list[str] = []
        if row.kind == KIND_AVGRATE:
            block.append("avgrate")
        if row.protected and not options.get("stats_edit_protected", False):
            block.append("protected")
        elif row.protected:
            warn.append("protected")
        if options.get("stats_respect_limits", True):
            if row.min is not None and new < row.min:
                block.append("below_min")
            if row.max is not None and new > row.max:
                block.append("above_max")
        if row.kind == KIND_INT and not (INT32_MIN <= new <= INT32_MAX):
            block.append("above_max" if new > 0 else "below_min")
        old = row.value
        if old is not None:
            if old == new:
                block.append("unchanged")
            if row.increment_only and new < old:
                (block if options.get("stats_respect_increment_only", True) else warn).append("increment_only")
            diff = abs(new - old)
            if row.max_change > 0 and diff > row.max_change and options.get("stats_respect_max_change", True):
                warn.append("max_change")
            pct = float(options.get("stats_warn_percent", 0) or 0)
            if pct > 0 and diff > 0:
                base = abs(old)
                if base == 0 or diff / base * 100.0 > pct:
                    warn.append("big_percent")
            absolute = float(options.get("stats_warn_absolute", 0) or 0)
            if absolute > 0 and diff > absolute:
                warn.append("big_absolute")
        if block:
            change.verdict, change.reasons = BLOCK, block + warn
        elif warn:
            change.verdict, change.reasons = WARN, warn
        out.append(change)
    return out


def needs_confirm(plan: Iterable[PlannedChange], options: dict) -> bool:
    mode = options.get("stats_confirm", "always")
    sendable = [p for p in plan if p.verdict != BLOCK]
    if not sendable or mode == "never":
        return False
    if mode == "warnings":
        return any(p.verdict == WARN for p in sendable)
    return True


def sendable(plan: Iterable[PlannedChange]) -> list[PlannedChange]:
    return [p for p in plan if p.verdict != BLOCK]


def set_stat_args(plan: Iterable[PlannedChange]) -> list[str]:
    """Worker arguments ``--set-stat NAME=i:123`` / ``NAME=f:1.5`` for every sendable change."""
    args: list[str] = []
    for p in sendable(plan):
        if p.kind == KIND_INT:
            args += ["--set-stat", f"{p.name}=i:{int(p.new)}"]
        else:
            args += ["--set-stat", f"{p.name}=f:{p.new!r}"]
    return args


_SET_RE = re.compile(r"^([^=\s]+)=([if]):(.+)$")


def parse_set_stat(text: str) -> Optional[tuple[str, str, float]]:
    """``NAME=i:123`` -> ("NAME", "int", 123.0); None when malformed."""
    m = _SET_RE.match(str(text).strip())
    if not m:
        return None
    kind = KIND_INT if m.group(2) == "i" else KIND_FLOAT
    value = parse_value(m.group(3), kind)
    if value is None:
        return None
    return m.group(1), kind, value


# -- worker output ---------------------------------------------------------------------------

@dataclass
class StatsWorkerResult:
    rows: list[StatRow]
    changes: list[tuple[str, str]]   # (name, result) from STAT_SET lines
    listed: bool
    reset: str = ""                  # "", "ok" or "failed"
    error: str = ""


def _payload(line: str) -> str:
    line = line.strip()
    if line.startswith("[") and "] " in line:
        return line.split("] ", 1)[1]
    return line


def parse_worker_output(lines: Iterable[str]) -> StatsWorkerResult:
    rows: list[StatRow] = []
    changes: list[tuple[str, str]] = []
    listed = False
    reset = ""
    error = ""
    for raw in lines:
        line = _payload(raw)
        if line.startswith("STAT_ITEM "):
            try:
                data = json.loads(line[len("STAT_ITEM "):])
            except ValueError:
                continue
            if isinstance(data, dict) and data.get("name"):
                rows.append(StatRow.from_dict(data))
        elif line.startswith("STAT_LIST_DONE"):
            listed = True
        elif line.startswith("STAT_SET ") and not line.startswith("STAT_SET_DONE"):
            parts = line.split(" ", 2)
            if len(parts) == 3:
                changes.append((parts[2], parts[1]))
        elif line.startswith("STAT_RESET "):
            reset = line.split(" ", 1)[1].strip()
        elif line.startswith("STATUS error"):
            error = line[len("STATUS error"):].strip()
    return StatsWorkerResult(rows, changes, listed, reset, error)


def stats_command(appid: int, *, list_all: bool = False, plan: Iterable[PlannedChange] = (),
                  reset: bool = False, reset_achievements: bool = False, save_wait: int = 5,
                  dll: Optional[str] = None, steam_path: str = "", frozen: Optional[bool] = None) -> list[str]:
    from .worker_launch import worker_prefix

    cmd = [*worker_prefix(frozen), "--appid", str(appid), "--parent-pid", str(os.getpid())]
    if list_all:
        cmd.append("--list-stats")
    cmd += set_stat_args(plan)
    if reset:
        cmd.append("--reset-stats")
        if reset_achievements:
            cmd.append("--reset-achievements-too")
    if reset or any(True for _ in sendable(plan)):
        cmd += ["--save-wait", str(int(save_wait))]
    if dll:
        cmd += ["--dll", dll]
    if steam_path.strip():
        cmd += ["--steam-path", steam_path.strip()]
    return cmd


def run_worker(appid: int, *, list_all: bool = False, plan: Iterable[PlannedChange] = (),
               reset: bool = False, reset_achievements: bool = False, save_wait: int = 5,
               dll: Optional[str] = None, steam_path: str = "", timeout: float = 180.0,
               on_line: Optional[Callable[[str], None]] = None) -> StatsWorkerResult:
    """Run the worker once (blocking – call it from a thread) and parse what it printed."""
    from .scheduler import CREATE_NO_WINDOW, SRC_DIR
    from .steamworks import environment_for

    env = environment_for(appid)
    if not getattr(sys, "frozen", False):
        env["PYTHONPATH"] = str(SRC_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"
    cmd = stats_command(appid, list_all=list_all, plan=list(plan), reset=reset,
                        reset_achievements=reset_achievements, save_wait=save_wait, dll=dll, steam_path=steam_path)
    try:
        proc = subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              stdin=subprocess.DEVNULL, timeout=timeout, creationflags=CREATE_NO_WINDOW)
    except subprocess.TimeoutExpired:
        return StatsWorkerResult([], [], False, "", "timeout")
    except OSError as exc:
        return StatsWorkerResult([], [], False, "", str(exc))
    lines = proc.stdout.decode("utf-8", "replace").splitlines()
    if on_line is not None:
        for line in lines:
            on_line(line)
    result = parse_worker_output(lines)
    if not result.error and proc.returncode not in (0, None):
        result.error = f"exit={proc.returncode}"
    return result


# -- backups ---------------------------------------------------------------------------------

def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when ``name`` would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError(f"not a file inside {base!r}: {name!r}")
    return full


def backup_dir(data_dir: Path, appid: int) -> Path:
    return Path(_inside(Path(data_dir), os.path.join("stats_backups", str(int(appid)))))


def save_backup(data_dir: Path, appid: int, game: str, rows: Iterable[StatRow], keep: int = 20,
                reason: str = "edit", now: Optional[float] = None) -> Optional[Path]:
    """Write the current values of every stat; drop the oldest beyond ``keep`` (0 = keep all)."""
    from . import safe_store

    stamp = time.time() if now is None else now
    values = {r.name: {"kind": r.kind, "value": r.value} for r in rows if r.value is not None}
    if not values:
        return None
    folder = backup_dir(data_dir, appid)
    os.makedirs(folder, exist_ok=True)
    name = time.strftime("%Y%m%d-%H%M%S", time.localtime(stamp))
    path = Path(_inside(folder, f"{name}.json"))
    n = 1
    while os.path.exists(path):
        n += 1
        path = Path(_inside(folder, f"{name}-{n}.json"))
    safe_store.atomic_write_json(path, {"appid": int(appid), "game": game, "time": int(stamp),
                                        "reason": reason, "stats": values}, keep_backup=False)
    if keep > 0:
        for old in list_backups(data_dir, appid)[keep:]:
            try:
                os.remove(_inside(folder, old.path.name))
            except (OSError, ValueError):
                pass
    return path


@dataclass
class Backup:
    path: Path
    time: int
    reason: str
    values: dict[str, tuple[str, float]]


def list_backups(data_dir: Path, appid: int) -> list[Backup]:
    """Backups of one game, newest first."""
    folder = backup_dir(data_dir, appid)
    out: list[Backup] = []
    if not os.path.isdir(folder):
        return out
    for entry in sorted(os.listdir(folder)):
        if not entry.endswith(".json"):
            continue
        try:
            path = Path(_inside(folder, entry))
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            continue
        stats = data.get("stats") if isinstance(data, dict) else None
        if not isinstance(stats, dict):
            continue
        values: dict[str, tuple[str, float]] = {}
        for name, item in stats.items():
            if not isinstance(item, dict):
                continue
            value = _num(item.get("value"), None)
            kind = str(item.get("kind") or KIND_INT)
            if value is not None and kind in (KIND_INT, KIND_FLOAT):
                values[str(name)] = (kind, value)
        out.append(Backup(path, int(_num(data.get("time"), 0) or 0), str(data.get("reason") or ""), values))
    out.sort(key=lambda b: (b.time, b.path.name), reverse=True)
    return out


def pending_from_backup(rows: Iterable[StatRow], backup: Backup) -> dict[str, float]:
    """Wanted values that bring the stats back to a backup (only those that differ)."""
    out: dict[str, float] = {}
    for row in rows:
        if row.name in backup.values and row.editable_kind:
            value = backup.values[row.name][1]
            if row.value is None or row.value != value:
                out[row.name] = value
    return out


def to_dict(row: StatRow) -> dict:
    return asdict(row)
