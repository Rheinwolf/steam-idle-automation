"""The savegame backups for the phone (v3.3.4): which game has how many, from when. No files, no folders, no restoring.

Nothing is sent before the PC allows it (``remote_saves``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, save_guard as sg
from .remote_friends import paged
from .save_guard_desk import GuardDesk, can_watch

SHOWN = ("all", "auto", "hand")     # every game, with automatic backups, with others
COPIES = 50                         # so many backups of one game go over the line, the newest first


def _row(r: sg.Row) -> dict[str, Any]:
    return {"appid": r.appid, "name": r.name, "last": int(r.last), "n": len(r.copies), "auto": r.auto, "size": sum(c.size for c in r.copies),
            "copies": [{"at": int(c.at), "tag": c.tag, "files": c.files, "size": c.size} for c in r.copies[:COPIES]]}


def answer(desk: GuardDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/saves``. Any thread."""
    view, rows, o = desk.view, desk.rows(hidden_games.PHONE), sg.options_from(desk.engine.settings)
    if not view.loaded and not view.error:
        desk.post(desk.wake)
    gone, last = hidden_games.gone(desk.engine.settings, hidden_games.PHONE), view.last
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    keep = {"all": lambda r: True, "auto": lambda r: r.auto > 0, "hand": lambda r: r.auto < len(r.copies)}
    out = {"on": o["asv_on"], "watch": can_watch(), "loaded": view.loaded, "running": view.running, "error": view.error, "now": int(time.time()), "show": show,
           "playing": sum(a not in gone for a in view.playing), "games": len(rows), "auto": sum(map(keep["auto"], rows)), "hand": sum(map(keep["hand"], rows)),
           "size": sum(c.size for r in rows for c in r.copies),
           "last": {"at": int(last.at), "done": last.done, "same": last.same, "none": last.none, "size": last.size, "bad": len(last.problems)}}
    return paged(out, [_row(r) for r in rows if keep[show](r)], ask)
