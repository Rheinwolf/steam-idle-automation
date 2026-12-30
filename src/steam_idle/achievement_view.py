"""Achievement view for one game: list every achievement, unlock or lock single ones.

The worker does the Steam part (``--list-achievements`` / ``--unlock`` / ``--lock``) and prints
machine-readable lines; this module builds its command, reads those lines and adds how many players
worldwide own each achievement (Steam Web API, no key needed).

v2.5.9: the worker also says which set an achievement belongs to and whether it is out of reach (its DLC is not
on the account, or it is archived). Those are left out when unlocking by hand, as the automatic run does.
"""

from __future__ import annotations

import contextlib
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Optional

from .ach_sets import LINE as SETS_LINE, Group

GLOBAL_PERCENT_URL = (
    "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/?gameid={appid}"
)

RESULTS_OK = ("unlocked", "locked")
LONG_LIST = 6000                 # more characters than this go through a file: Windows ends a command line at 32,767


@dataclass
class AchievementRow:
    name: str                # API name
    display: str
    desc: str = ""
    hidden: bool = False
    achieved: bool = False
    unlocktime: int = 0      # Unix time, 0 = locked or unknown
    protected: bool = False  # server-only: Steam ignores a client change
    percent: Optional[float] = None  # global unlock rate, None = unknown
    set: int = 0             # Steam's number of its set, 0 = the game itself
    closed: str = ""         # out of reach: "dlc" (not on the account) or "archived"

    @classmethod
    def from_dict(cls, data: dict) -> "AchievementRow":
        name = str(data.get("name") or "")
        return cls(
            name=name,
            display=str(data.get("display") or name),
            desc=str(data.get("desc") or ""),
            hidden=bool(data.get("hidden")),
            achieved=bool(data.get("achieved")),
            unlocktime=int(data.get("unlocktime") or 0),
            protected=bool(data.get("protected")),
            set=int(data.get("set") or 0),
            closed=str(data.get("closed") or ""),
        )


@dataclass
class WorkerResult:
    rows: list[AchievementRow]
    changes: list[tuple[str, str]]  # (name, result) from ACH_SET lines
    listed: bool                    # ACH_LIST_DONE seen
    error: str = ""
    groups: dict[int, Group] = field(default_factory=dict)      # the sets of the game, empty = unknown
    missing: set[int] = field(default_factory=set)              # DLCs with a set that the account lacks

    def count(self, *answers: str) -> int:
        """How many achievements ended like this; the last word about each one counts."""
        return sum(answer in answers for answer in dict(self.changes).values())


def _payload(line: str) -> str:
    """Strip the worker's ``[appid] `` prefix."""
    line = line.strip()
    if line.startswith("[") and "] " in line:
        return line.split("] ", 1)[1]
    return line


def parse_worker_output(lines: Iterable[str]) -> WorkerResult:
    rows: list[AchievementRow] = []
    changes: list[tuple[str, str]] = []
    groups: dict[int, Group] = {}
    missing: set[int] = set()
    listed = False
    error = ""
    for raw in lines:
        line = _payload(raw)
        if line.startswith("ACH_ITEM "):
            try:
                data = json.loads(line[len("ACH_ITEM "):])
            except ValueError:
                continue
            if isinstance(data, dict) and data.get("name"):
                rows.append(AchievementRow.from_dict(data))
        elif line.startswith(SETS_LINE):
            try:
                for g in json.loads(line[len(SETS_LINE):])["sets"]:
                    found = Group(int(g["id"]), str(g["name"]), int(g["dlc"]), bool(g["archived"]), int(g["order"]))
                    groups[found.id] = found
                    if g["missing"]:
                        missing.add(found.dlc)
            except (KeyError, TypeError, ValueError):
                continue
        elif line.startswith("ACH_LIST_DONE"):
            listed = True
        elif line.startswith("ACH_SET ") and not line.startswith("ACH_SET_DONE"):
            parts = line.split(" ", 2)
            if len(parts) == 3:
                changes.append((parts[2], parts[1]))
        elif line.startswith("STATUS error"):
            error = line[len("STATUS error"):].strip()
    return WorkerResult(rows, changes, listed, error, groups, missing)


def parse_global_percentages(payload: dict) -> dict[str, float]:
    block = (payload or {}).get("achievementpercentages") or {}
    out: dict[str, float] = {}
    for item in block.get("achievements") or []:
        try:
            out[str(item["name"])] = float(item.get("percent"))
        except (KeyError, TypeError, ValueError):
            continue
    return out


def fetch_global_percentages(appid: int, timeout: float = 15.0, opener: Any = None) -> dict[str, float]:
    """Global unlock rate per API name; empty when Steam has none (or no network)."""
    req = urllib.request.Request(GLOBAL_PERCENT_URL.format(appid=int(appid)),
                                 headers={"User-Agent": "SteamIdleAutomation"})
    try:
        with (opener or urllib.request.urlopen)(req, timeout=timeout) as resp:
            return parse_global_percentages(json.loads(resp.read().decode("utf-8", "replace")))
    except Exception:
        return {}


def apply_percentages(rows: list[AchievementRow], percents: dict[str, float]) -> None:
    for row in rows:
        if row.name in percents:
            row.percent = percents[row.name]


def summary(rows: Iterable[AchievementRow]) -> tuple[int, int, int]:
    """(unlocked, total, protected)."""
    rows = list(rows)
    return sum(1 for r in rows if r.achieved), len(rows), sum(1 for r in rows if r.protected)


def plan_changes(rows: Iterable[AchievementRow], selected: Iterable[str], unlock: bool,
                 allow_protected: bool = False, allow_closed: bool = False) -> list[str]:
    """Names among ``selected`` that would really change (protected ones are left out unless allowed).

    The same goes for unlocking what is out of reach; locking it again is always fine."""
    chosen = set(selected)
    return [r.name for r in rows
            if r.name in chosen and (allow_protected or not r.protected) and r.achieved != unlock
            and (allow_closed or not (unlock and r.closed))]


def format_unlock_time(stamp: int) -> str:
    if stamp <= 0:
        return ""
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))


def manage_command(appid: int, *, list_all: bool = False, unlock: Iterable[str] = (),
                   lock: Iterable[str] = (), dll: Optional[str] = None, steam_path: str = "",
                   frozen: Optional[bool] = None, allow_protected: bool = False, allow_closed: bool = False,
                   language: str = "", names_file: str = "") -> list[str]:
    from .worker_launch import worker_prefix

    prefix = worker_prefix(frozen)
    cmd = [*prefix, "--appid", str(appid), "--parent-pid", str(os.getpid())]
    if list_all:
        cmd.append("--list-achievements")
    unlock, lock = list(unlock), list(lock)
    if (list_all or unlock) and not allow_closed:
        cmd += ["--dlc-sets", "all"]
    if list_all and language:
        cmd += ["--sets-language", language]
    if names_file:
        cmd += ["--names-file", names_file]
        unlock, lock = [], []
    if unlock:
        cmd += ["--unlock", ",".join(unlock)]
    if lock:
        cmd += ["--lock", ",".join(lock)]
    if allow_protected and (unlock or lock or names_file):
        cmd.append("--allow-protected")
    if dll:
        cmd += ["--dll", dll]
    if steam_path.strip():
        cmd += ["--steam-path", steam_path.strip()]
    return cmd


def _names_file(unlock: list[str], lock: list[str]) -> str:
    """The names in a file for the worker, "" if they fit on the command line.

    A name with a comma or a space at its end would not survive the way there."""
    names = [*unlock, *lock]
    if sum(len(n) + 1 for n in names) <= LONG_LIST and not any("," in n or n != n.strip() for n in names):
        return ""
    handle, path = tempfile.mkstemp(prefix="sia-names-", suffix=".json")
    with os.fdopen(handle, "w", encoding="utf-8") as out:
        json.dump({"unlock": unlock, "lock": lock}, out)
    return path


def run_worker(appid: int, *, list_all: bool = False, unlock: Iterable[str] = (), lock: Iterable[str] = (),
               dll: Optional[str] = None, steam_path: str = "", timeout: float = 90.0,
               on_line: Optional[Callable[[str], None]] = None, allow_protected: bool = False,
               allow_closed: bool = False, language: str = "") -> WorkerResult:
    """Run the worker once (blocking – call it from a thread) and parse what it printed."""
    from .scheduler import CREATE_NO_WINDOW, SRC_DIR
    from .steamworks import environment_for

    env = environment_for(appid)
    if not getattr(sys, "frozen", False):
        env["PYTHONPATH"] = str(SRC_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"
    unlock, lock = list(unlock), list(lock)
    try:
        names_file = _names_file(unlock, lock)
    except OSError as exc:
        return WorkerResult([], [], False, str(exc))
    cmd = manage_command(appid, list_all=list_all, unlock=unlock, lock=lock, dll=dll, steam_path=steam_path,
                         allow_protected=allow_protected, allow_closed=allow_closed, language=language,
                         names_file=names_file)
    try:
        proc = subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              stdin=subprocess.DEVNULL, timeout=timeout, creationflags=CREATE_NO_WINDOW)
    except subprocess.TimeoutExpired:
        return WorkerResult([], [], False, "timeout")
    except OSError as exc:
        return WorkerResult([], [], False, str(exc))
    finally:
        if names_file:
            with contextlib.suppress(OSError):
                os.unlink(names_file)
    lines = proc.stdout.decode("utf-8", "replace").splitlines()
    if on_line is not None:
        for line in lines:
            on_line(line)
    result = parse_worker_output(lines)
    if not result.error and proc.returncode not in (0, None):
        result.error = f"exit={proc.returncode}"
    return result
