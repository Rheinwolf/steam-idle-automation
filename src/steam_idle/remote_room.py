"""The drives for the phone (v3.4.0): how full they are and which games could go. No folders, and nothing can be uninstalled from there.

Nothing is sent before the PC allows it (``remote_room``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping, Optional

from . import hidden_games, room_guard as rg
from .remote_friends import paged
from .room_desk import RoomDesk

SHOWN = ("picks", "could", "all")       # what makes the room, everything that might go, every installed game


def _row(g: rg.Item, drive: str, backups: Optional[Mapping[int, float]]) -> dict[str, Any]:
    return {"appid": g.appid, "name": g.name, "size": g.size, "drive": drive, "played": g.played, "minutes": -1 if g.minutes is None else g.minutes,
            "lately": g.lately, "idled": g.idled, "pick": g.pick, "keep": g.keep, "backup": -1 if backups is None else int(backups.get(g.appid, 0))}


def answer(desk: RoomDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/room``. Any thread."""
    view, plans, backups = desk.view, [p for p in desk.plans(hidden_games.PHONE) if not p.skip], desk.backups()
    if not view.loaded and not view.error:
        desk.post(desk.wake)
    if backups is None:
        desk.post(desk.engine.save_guard.wake)
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    drive = ask.get("drive", "")
    keep = {"picks": lambda g: g.pick, "could": lambda g: not g.keep, "all": lambda g: True}
    here = [(g, p.place.label) for p in plans if drive in ("", p.place.label) for g in p.items]
    out = {"on": desk.options["room_on"], "loaded": view.loaded, "running": view.running, "error": view.error, "now": int(time.time()), "at": int(view.looked),
           "show": show, "drive": drive, "counts": {k: sum(keep[k](g) for g, _d in here) for k in SHOWN},
           "drives": [{"name": p.place.label, "total": p.place.total, "free": p.place.free, "low": p.low, "goal": p.goal, "need": p.need, "left": p.left,
                       "picks": len(p.picks), "gain": p.gain, "games": len(p.items), "size": sum(g.size for g in p.items)} for p in plans]}
    return paged(out, [_row(g, d, backups) for g, d in here if keep[show](g)], ask)
