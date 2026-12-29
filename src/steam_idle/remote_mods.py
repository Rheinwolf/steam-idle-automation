"""Mods from the Steam Workshop for the phone (v3.5.9), in pieces.

Nothing is sent before the PC allows it (``remote_mods``), and only over the encrypted line. A phone sees the mods with their state and size,
never a folder of the PC. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, mod_watch as mw
from .mod_desk import COPY, ModDesk
from .remote_friends import paged
from .storage import human_size

ALL, SINCE, OPEN = "all", "since", "open"
SHOWN = (ALL, mw.GONE, mw.WAITS, mw.FRESH, SINCE, OPEN, mw.LEFT)


def fits(r: mw.Row, show: str) -> bool:
    """Is this mod in the list ``show``?"""
    if show == SINCE:
        return r.since
    if show == OPEN:
        return r.files and r.copy != mw.GOOD_COPY
    return show == ALL and r.state != mw.LEFT or show == r.state


def answer(desk: ModDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/mods``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(desk.wake)
    view, every = desk.view, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else ALL
    here = [r for r in every if r.files]
    now_at = next((r.name for r in every if r.item == view.item), "") if view.running == COPY else ""       # not the name of a mod of a hidden game
    out = {"at": int(view.at), "now": int(time.time()), "running": bool(view.running) or soon, "copying": view.running == COPY, "done": view.done, "todo": view.total, "mod": now_at,
           "error": view.error, "show": show, "auto": bool(desk.options["mods_copy"]),
           "mods": len(here), "games": len({r.appid for r in here}), "size": human_size(sum(r.size for r in here)), "gone": sum(r.state == mw.GONE for r in every),
           "copied": sum(r.copy == mw.GOOD_COPY for r in here),
           "last": {"at": int(view.last.at), "mods": len(view.last.done), "size": human_size(view.last.size), "problems": len(view.last.problems)},
           "counts": {key: sum(fits(r, key) for r in every) for key in SHOWN}}
    rows = [{"item": r.item, "appid": r.appid, "name": r.name, "game": r.game, "state": r.state, "sure": r.sure, "changed": r.changed, "gone_at": int(r.gone_at), "size": human_size(r.size),
             "here": r.files, "copy": r.copy, "copied": int(r.copied), "since": r.since} for r in every if fits(r, show)]
    words = ask.get("q", "").casefold().split()
    if words:                               # also by the name of the game
        rows = [x for x in rows if all(w in f"{x['name']} {x['game']}".casefold() for w in words)]
    return paged(out, rows, {k: v for k, v in ask.items() if k != "q"})
