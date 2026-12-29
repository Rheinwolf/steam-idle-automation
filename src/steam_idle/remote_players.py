"""How many people are playing the games of the library, for the phone (v3.5.2), in pieces.

Nothing is sent before the PC allows it (``remote_players``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, players_now as pn
from .players_desk import PlayersDesk
from .remote_friends import paged

ALL, NEWS = "all", "news"
SHOWN = (ALL, *pn.STATES, *pn.MOODS, NEWS)


def answer(desk: PlayersDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/players``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(desk.wake)
    view, c = desk.view, desk.shelf(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else ALL
    rows: list[dict[str, Any]]
    if show == NEWS:
        names = desk.names(n.appid for n in c.news)
        rows = [{"appid": n.appid, "name": names[n.appid], "state": n.kind, "n": n.n, "usual": n.usual, "at": int(n.at)} for n in c.news]
    else:
        rows = [{"appid": r.appid, "name": r.name, "state": r.state, "mood": r.mood, "n": r.n, "usual": -1 if r.usual is None else r.usual, "peak": r.peak, "peak_at": int(r.peak_at),
                 "at": int(r.at), "minutes": r.minutes} for r in c.rows if show == ALL or show in (r.state, r.mood)]
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "done": view.done, "todo": view.total, "error": view.error,
           "show": show, "players": c.players, "waiting": c.waiting,
           "counts": {ALL: len(c.rows), **{key: c.count(key) for key in (*pn.STATES, *pn.MOODS)}, NEWS: len(c.news)}}
    return paged(out, rows, ask)
