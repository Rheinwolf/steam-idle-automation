"""The person's Steam Cloud for the phone (v3.5.3), in pieces.

Nothing is sent before the PC allows it (``remote_cloud``), and only over the encrypted line. A phone sees games with the number and the
size of their files, never the name of a file, a folder of the PC or what is in a file. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import cloud_saves as cs, hidden_games
from .cloud_desk import COPY, CloudDesk
from .remote_friends import paged
from .storage import human_size

ALL, OPEN, ABSENT, GONE = SHOWN = ("all", "open", "absent", "gone")


def fits(r: cs.Row, show: str) -> bool:
    """Is this game in the list ``show``?"""
    if show == GONE or r.gone:
        return show == GONE and r.gone
    return show == ALL or show == OPEN and not r.fresh or show == ABSENT and not r.installed


def answer(desk: CloudDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/cloud``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(lambda: desk.wake(True))
    view, every = desk.view, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else ALL
    here = [r for r in every if not r.gone]
    now_at = next((r.name for r in here if r.appid == view.appid), "") if view.running else ""      # not the name of a hidden game
    out = {"at": int(view.at), "now": int(time.time()), "running": bool(view.running) or soon, "copying": view.running == COPY, "done": view.done, "todo": view.total, "game": now_at,
           "error": view.error, "show": show, "auto": bool(desk.options["cl_copy"]),
           "games": len(here), "files": sum(r.count for r in here), "size": human_size(sum(r.size for r in here)), "copied": sum(r.fresh for r in here),
           "last": {"at": int(view.last.at), "files": view.last.count, "size": human_size(view.last.size), "problems": len(view.last.problems)},
           "counts": {key: sum(fits(r, key) for r in every) for key in SHOWN}}
    return paged(out, [{"appid": r.appid, "name": r.name, "files": r.count, "size": human_size(r.size), "copied": int(r.copied), "fresh": r.fresh, "gone": r.gone, "installed": r.installed}
                       for r in every if fits(r, show)], ask)
