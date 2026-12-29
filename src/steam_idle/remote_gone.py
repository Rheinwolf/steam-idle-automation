"""Games that can no longer be bought, for the phone (v3.4.7), in pieces.

Nothing is sent before the PC allows it (``remote_gone``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import gone_games as gg, hidden_games
from .gone_desk import GoneDesk
from .remote_friends import paged

ALL, NEWS = "all", "news"
SHOWN = (ALL, *gg.LOST, NEWS)


def answer(desk: GoneDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/gone``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(lambda: desk.wake(True))
    view, c = desk.view, desk.shelf(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else ALL
    rows: list[dict[str, Any]]
    if show == NEWS:
        rows = [{"appid": n.appid, "name": desk.name(n.appid), "state": n.state if n.kind == gg.GONE else gg.BACK, "since": int(n.at)} for n in c.news]
    else:
        rows = [{"appid": r.appid, "name": r.name, "state": r.state, "since": int(r.since), "seen": int(r.seen), "minutes": r.minutes, "wish": r.wish}
                for r in c.rows if show in (ALL, r.state)]
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "done": view.done, "todo": view.total, "error": view.error,
           "show": show, "asked": c.asked, "waiting": c.waiting,
           "counts": {ALL: len(c.rows), **{state: c.count(state) for state in gg.LOST}, NEWS: len(c.news)}}
    return paged(out, rows, ask)
