"""The screenshots for the phone (v3.3.8): which game has how many and how many are copied; Steam's small pictures only on request.

Nothing is sent before the PC allows it (``remote_shots``, for the pictures ``remote_shot_pics``, which is off), and only over the
encrypted line. A phone never learns where something lies on the PC. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, shot_guard as sg
from .remote_friends import paged
from .shot_guard_desk import ShotDesk, small_picture

SHOWN = ("all", "open", "saved")    # every game, with pictures that have no copy, with copies
PAGE = 12                           # so many pictures of one game in one answer


def _row(r: sg.Row) -> dict[str, Any]:
    # the number of a game that is not from Steam is too long for some phones, so it goes as text
    return {"game": r.game, "name": r.name, "last": int(r.last), "n": r.shots, "saved": r.saved, "kept": r.kept, "size": r.size}


def answer(desk: ShotDesk, ask: Mapping[str, str], pictures: bool) -> dict[str, Any]:
    """Answer of ``GET /api/v1/shots``; with ``game`` the pictures of this one. Any thread."""
    view, rows, o = desk.view, desk.rows(hidden_games.PHONE), desk.options
    if not view.loaded and not view.error:
        desk.post(desk.wake)
    if ask.get("game"):
        return _one(desk, rows, ask, pictures)
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    keep = {"all": lambda r: True, "open": lambda r: r.saved < r.shots, "saved": lambda r: r.saved + r.kept > 0}
    last = view.last
    out = {"on": o["ssg_on"], "loaded": view.loaded, "running": view.running, "error": view.error, "now": int(time.time()), "show": show, "pics": pictures,
           "games": len(rows), "open": sum(map(keep["open"], rows)), "copied": sum(map(keep["saved"], rows)),
           "shots": sum(r.shots for r in rows), "saved": sum(r.saved for r in rows), "size": sum(r.size for r in rows),
           "last": {"at": int(last.at), "done": last.done, "size": last.size, "bad": len(last.problems)}}
    return paged(out, [_row(r) for r in rows if keep[show](r)], ask)


def _one(desk: ShotDesk, rows: list[sg.Row], ask: Mapping[str, str], pictures: bool) -> dict[str, Any]:
    game = next((r for r in rows if r.game == ask["game"]), None)
    shots = sorted((s for s in desk.shots if s.game == game.game), key=lambda s: s.taken, reverse=True) if game is not None else []
    try:
        offset = max(0, int(ask.get("offset") or 0))
    except ValueError:
        offset = 0
    saved = desk.saved
    return {"game": ask["game"], "name": game.name if game is not None else "", "pics": pictures, "total": len(shots), "offset": offset,
            "items": [{"at": int(s.taken), "size": s.size, "w": s.width, "h": s.height, "saved": sg.key_of(s) in saved, "up": s.uploaded,
                       "pic": small_picture(s) if pictures else ""} for s in shots[offset:offset + PAGE]]}
