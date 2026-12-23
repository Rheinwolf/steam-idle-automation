"""The year in review for the classic window (v4.4.1).

The review is drawn with Qt, which cannot share a process with Tk. So the classic window opens it as
a small program of its own (``--review``, :mod:`qt_ui.review_window`). It gets the list of games in a
temporary file, reads the recorded runs itself and changes no settings.
"""
from __future__ import annotations

import contextlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Iterable, Optional

from . import config as cfg, play_history, safe_store
from .library import Game

FLAG = "--review"
_NAME = re.compile(r"sia-review-\w+\.json")

_open: Optional[subprocess.Popen] = None
_list: Optional[Path] = None


def command(games_file: Path) -> list[str]:
    start = [sys.executable] if cfg.is_frozen() else [sys.executable, "-m", "steam_idle.entry"]
    return [*start, FLAG, games_file.name]


def write_games(games: Iterable[Game]) -> Path:
    rows = [[g.appid, g.name, g.achievements_unlocked, g.achievements_total] for g in games]
    handle, name = tempfile.mkstemp(prefix="sia-review-", suffix=".json")
    with os.fdopen(handle, "w", encoding="utf-8") as f:
        json.dump(rows, f)
    return Path(name)


def read_games(name: str) -> list[Game]:
    """Read once, then the file is gone. Only a list of :func:`write_games` is opened, never another file."""
    if not _NAME.fullmatch(name):
        return []
    try:
        path = safe_store.inside(Path(tempfile.gettempdir()), name)
        try:
            with open(path, encoding="utf-8") as f:
                rows = json.load(f)
        finally:
            os.unlink(path)
        return [Game(int(a), str(n), achievements_unlocked=int(u), achievements_total=None if t is None else int(t))
                for a, n, u, t in rows]
    except (OSError, ValueError, TypeError):
        return []                       # the runs carry the names of their games themselves


def show(games: Iterable[Game]) -> None:
    """Open it, or open it again in front with the newest numbers. ``OSError``: it could not start."""
    global _open, _list
    close()
    play_history.flush()
    env = dict(os.environ)
    if not cfg.is_frozen():
        env["PYTHONPATH"] = str(Path(__file__).resolve().parent.parent) + os.pathsep + env.get("PYTHONPATH", "")
    _list = write_games(games)
    _open = subprocess.Popen(command(_list), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)


def close() -> None:
    """The program ends: an update could not replace the .exe while this window still uses it."""
    global _open, _list
    process, _open = _open, None
    if process is not None and process.poll() is None:
        process.terminate()
        with contextlib.suppress(subprocess.TimeoutExpired):
            process.wait(timeout=3)
    if _list is not None:
        with contextlib.suppress(OSError):
            _list.unlink()
        _list = None
