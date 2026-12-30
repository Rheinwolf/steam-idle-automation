"""Steam's launch options for the phone (v3.5.0), in pieces and only to read.

Nothing is sent before the PC allows it (``remote_launch``), and only over the encrypted line. A launch option can start any
program, so no phone may change one. Passwords and keys in them are blacked out. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, launch_options as lo
from .launch_desk import ODD, WAITING, WITH, LaunchDesk, fits
from .remote_friends import paged

SHOWN = (WITH, WAITING, ODD)


def answer(desk: LaunchDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/launch``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    if opened:
        desk.post(desk.wake)
    view, every = desk.view, desk.rows(hidden_games.PHONE)
    rows = [r for r in every if fits(r, WITH)]
    show = ask.get("show", "") if ask.get("show") in SHOWN else WITH
    out = {"at": int(view.looked), "now": int(time.time()), "running": view.running or opened and not view.looked and not view.error, "error": view.error, "show": show,
           "auto": bool(desk.options["lo_auto"]), "games": sum(not r.foreign for r in every), "using": sum(bool(r.text) and not r.foreign for r in every), "counts": {key: sum(fits(r, key) for r in rows) for key in SHOWN}}
    return paged(out, [{"appid": r.appid, "name": r.name, "text": lo.mask(r.text), "planned": None if r.planned is None else lo.mask(r.planned), "minutes": r.minutes, "hints": list(r.hints)}
                       for r in rows if fits(r, show)], ask)
