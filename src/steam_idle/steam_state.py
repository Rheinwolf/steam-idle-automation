"""Is Steam running and logged in? (v1.5.5, used by ``steam-idle check`` and the server mode)

The question is asked by a short-lived worker process without an AppID, so no game
appears as running and a long-running program never holds on to a Steam that is
restarting or updating itself.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable, Optional

from .steamclient import find_steamclient

OK = "ok"
NO_LIBRARY = "no_library"      # Steam (its steamclient library) was not found
NOT_RUNNING = "not_running"    # installed, but no Steam client answers
LOGGED_OUT = "logged_out"      # Steam runs, nobody is logged in
OFFLINE = "offline"            # logged in, but without a connection to Steam (offline mode)
UNKNOWN = "unknown"
READY = (OK, OFFLINE)          # workers can run

TEXTS = {
    OK: "Steam is running and logged in",
    NO_LIBRARY: "Steam was not found on this computer",
    NOT_RUNNING: "Steam is not running",
    LOGGED_OUT: "Steam is running, but nobody is logged in",
    OFFLINE: "Steam is logged in, but has no connection (offline mode)",
    UNKNOWN: "Steam did not answer",
}


def classify(code: int, output: str) -> str:
    if code == 0 and "STATUS probe ok" in output:
        return OK
    if "ConnectToGlobalUser" in output:
        return LOGGED_OUT
    if "CreateSteamPipe" in output:
        return NOT_RUNNING
    if code == 2:
        return NO_LIBRARY
    return UNKNOWN


def _run(library: Path, timeout: float, appid: str = "") -> str:
    return _ask(library, timeout, appid)[0]


def persona(steam_path: str = "", timeout: float = 15.0) -> tuple[Optional[int], str]:
    """v3.2.9: how friends see the signed-in person (EPersonaState, None = Steam does not tell) and the state of Steam."""
    library = find_steamclient(steam_path)
    if library is None:
        return None, NO_LIBRARY
    state, output = _ask(library, timeout, "", "--persona")
    found = re.search(r"STATUS persona (\d+)", output) if state == OK else None
    return (int(found[1]) if found else None), state


def _ask(library: Path, timeout: float, appid: str = "", question: str = "--probe") -> tuple[str, str]:
    from .worker_launch import worker_prefix
    env = {k: v for k, v in os.environ.items() if k not in ("SteamAppId", "SteamGameId", "SteamOverlayGameId")}
    if appid:
        env["SteamAppId"] = env["SteamGameId"] = appid
    if not getattr(sys, "frozen", False):
        env["PYTHONPATH"] = str(Path(__file__).resolve().parent.parent) + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        res = subprocess.run([*worker_prefix(), "--appid", "480", question, "--dll", str(library)], env=env,
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             timeout=timeout, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except (OSError, subprocess.TimeoutExpired):
        return UNKNOWN, ""
    output = res.stdout.decode("utf-8", "replace")
    return classify(res.returncode, output), output


def second_opinion(steam_path: str = "", timeout: float = 30.0, library: Optional[Path] = None) -> str:
    """``OK`` = Steam runs, is online and somebody is signed in (asked without an AppID)."""
    library = library or find_steamclient(steam_path)
    return NO_LIBRARY if library is None else _run(library, timeout)


def answers(steam_path: str = "", timeout: float = 30.0, library: Optional[Path] = None) -> bool:
    return second_opinion(steam_path, timeout, library) == OK


# A question with an AppID makes that game appear as running. The engine names one that runs anyway: with 480 the
# program took its own question for a 33rd game and stopped one of the others, every minute of an outage (v2.5.1).
running_game: Callable[[], int] = lambda: 0


def probe(steam_path: str = "", timeout: float = 30.0) -> str:
    library = find_steamclient(steam_path)
    if library is None:
        return NO_LIBRARY
    state = _run(library, timeout)
    if state == LOGGED_OUT and _run(library, timeout, str(running_game() or 480)) == OK:
        return OFFLINE  # a worker gets through although Steam reports no connection
    return state
