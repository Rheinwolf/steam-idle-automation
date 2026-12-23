"""What went wrong since the last look (v4.3.9): a small basket that any thread may drop into.

The place where a mistake happens only says ``problems.note(GAME, "Portal")``. Whoever writes a
report empties the basket with :func:`take`. Nothing is translated or saved in here.
"""
from __future__ import annotations

import threading

GAME, STEAM, LIBRARY, LOGIN, CHECK = "game", "steam", "library", "login", "check"
KINDS = (GAME, STEAM, LIBRARY, LOGIN, CHECK)
MOST = 500          # nobody reads more, and nobody may be reading at all

_lock = threading.Lock()
_basket: list[tuple[str, str]] = []


def note(kind: str, name: str = "") -> None:
    if kind not in KINDS:
        return
    with _lock:
        if len(_basket) < MOST:
            _basket.append((kind, name))


def take() -> list[tuple[str, str]]:
    with _lock:
        out = _basket[:]
        _basket.clear()
    return out
