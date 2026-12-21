"""Achievement view for one game: list every achievement, unlock or lock single ones.

The worker does the Steam part (``--list-achievements`` / ``--unlock`` / ``--lock``)
and prints machine-readable lines; this module builds its command, reads those
lines and adds how many players worldwide own each achievement (Steam Web API,
no key needed). Same rules as ``flutter_preview/lib/core/achievement_view.dart``.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request
from dataclasses import dataclass
from typing import Callable, Iterable, Optional

GLOBAL_PERCENT_URL = (
    "https://api.steampowered.com/ISteamUserStats/GetGlobalAchievementPercentagesForApp/v2/?gameid={appid}"
)

RESULTS_OK = ("unlocked", "locked")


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
        )


@dataclass
class WorkerResult:
    rows: list[AchievementRow]
    changes: list[tuple[str, str]]  # (name, result) from ACH_SET lines
    listed: bool                    # ACH_LIST_DONE seen
    error: str = ""


def _payload(line: str) -> str:
    """Strip the worker's ``[appid] `` prefix."""
    line = line.strip()
    if line.startswith("[") and "] " in line:
        return line.split("] ", 1)[1]
    return line


def parse_worker_output(lines: Iterable[str]) -> WorkerResult:
    rows: list[AchievementRow] = []
    changes: list[tuple[str, str]] = []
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
        elif line.startswith("ACH_LIST_DONE"):
            listed = True
        elif line.startswith("ACH_SET ") and not line.startswith("ACH_SET_DONE"):
            parts = line.split(" ", 2)
            if len(parts) == 3:
                changes.append((parts[2], parts[1]))
        elif line.startswith("STATUS error"):
            error = line[len("STATUS error"):].strip()
    return WorkerResult(rows, changes, listed, error)


def parse_global_percentages(payload: dict) -> dict[str, float]:
    block = (payload or {}).get("achievementpercentages") or {}
    out: dict[str, float] = {}
    for item in block.get("achievements") or []:
        try:
            out[str(item["name"])] = float(item.get("percent"))
        except (KeyError, TypeError, ValueError):
            continue
    return out


def fetch_global_percentages(appid: int, timeout: float = 15.0) -> dict[str, float]:
    """Global unlock rate per API name; empty when Steam has none (or no network)."""
    req = urllib.request.Request(GLOBAL_PERCENT_URL.format(appid=int(appid)),
                                 headers={"User-Agent": "SteamIdleAutomation"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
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
                 allow_protected: bool = False) -> list[str]:
    """Names among ``selected`` that would really change (protected ones are left out unless allowed)."""
    chosen = set(selected)
    return [r.name for r in rows
            if r.name in chosen and (allow_protected or not r.protected) and r.achieved != unlock]


def format_unlock_time(stamp: int) -> str:
    if stamp <= 0:
        return ""
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp))


def manage_command(appid: int, *, list_all: bool = False, unlock: Iterable[str] = (),
                   lock: Iterable[str] = (), dll: Optional[str] = None, steam_path: str = "",
                   frozen: Optional[bool] = None, allow_protected: bool = False) -> list[str]:
    from .worker_launch import worker_prefix

    prefix = worker_prefix(frozen)
    cmd = [*prefix, "--appid", str(appid), "--parent-pid", str(os.getpid())]
    if list_all:
        cmd.append("--list-achievements")
    unlock, lock = list(unlock), list(lock)
    if unlock:
        cmd += ["--unlock", ",".join(unlock)]
    if lock:
        cmd += ["--lock", ",".join(lock)]
    if allow_protected and (unlock or lock):
        cmd.append("--allow-protected")
    if dll:
        cmd += ["--dll", dll]
    if steam_path.strip():
        cmd += ["--steam-path", steam_path.strip()]
    return cmd


def run_worker(appid: int, *, list_all: bool = False, unlock: Iterable[str] = (), lock: Iterable[str] = (),
               dll: Optional[str] = None, steam_path: str = "", timeout: float = 90.0,
               on_line: Optional[Callable[[str], None]] = None, allow_protected: bool = False) -> WorkerResult:
    """Run the worker once (blocking – call it from a thread) and parse what it printed."""
    from .scheduler import CREATE_NO_WINDOW, SRC_DIR
    from .steamworks import environment_for

    env = environment_for(appid)
    if not getattr(sys, "frozen", False):
        env["PYTHONPATH"] = str(SRC_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"
    cmd = manage_command(appid, list_all=list_all, unlock=unlock, lock=lock, dll=dll, steam_path=steam_path,
                         allow_protected=allow_protected)
    try:
        proc = subprocess.run(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              stdin=subprocess.DEVNULL, timeout=timeout, creationflags=CREATE_NO_WINDOW)
    except subprocess.TimeoutExpired:
        return WorkerResult([], [], False, "timeout")
    except OSError as exc:
        return WorkerResult([], [], False, str(exc))
    lines = proc.stdout.decode("utf-8", "replace").splitlines()
    if on_line is not None:
        for line in lines:
            on_line(line)
    result = parse_worker_output(lines)
    if not result.error and proc.returncode not in (0, None):
        result.error = f"exit={proc.returncode}"
    return result
