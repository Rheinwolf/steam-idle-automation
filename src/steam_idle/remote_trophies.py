"""The trophy cabinet for the phone (v3.4.3): the rarest achievements of the whole library, in pieces.

Nothing is sent before the PC allows it (``remote_trophies``), and only over the encrypted line. The phone may look at it another way
(only the games without this program's help) without changing the options of the PC. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, trophies as tr
from .remote_friends import paged, switch
from .trophies_desk import TrophyDesk

SHOWN = ("rarest", "games", "news")


def answer(desk: TrophyDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/trophies``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(lambda: desk.wake(True))
    o = desk.options
    own = switch(ask, "own", o["trophy_own"])
    secret = desk._tr()("trophy_hidden") if not o["trophy_secret"] else ""     # once, not for every line
    view, c, name = desk.view, desk.cabinet(hidden_games.PHONE, {**o, "trophy_own": own}), desk.name
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    game = ask.get("game", "")
    appid = int(game[:10]) if game.isascii() and game.isdigit() else 0

    def row(x: tr.Trophy) -> dict[str, Any]:
        return {"id": "/".join(map(str, x.id)), "appid": x.appid, "name": f"{x.name} · {name(x.appid)}", "title": x.name, "game": name(x.appid), "text": secret if x.hidden and secret else x.text, "percent": x.percent}

    rows: list[dict[str, Any]]
    if show == "games":
        rows = [{"appid": g.appid, "name": name(g.appid), "unlocked": g.unlocked, "of": g.total, "points": g.points, "rare": g.rare, "rarest": g.rarest} for g in c.games]
    elif show == "news":
        rows = [{**row(n.trophy), "at": int(n.at)} for n in c.news if not appid or n.trophy.appid == appid]
    else:
        rows = [row(x) for x in c.trophies if not appid or x.appid == appid]
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "done": view.done, "todo": view.total, "error": view.error,
           "show": show, "own": own, "game": appid, "unlocked": c.unlocked, "points": c.points, "perfect": c.perfect, "left_out": c.left_out,
           "steps": [{"to": int(to), "n": n} for to, n in zip(tr.STEPS, c.steps)],
           "counts": {"rarest": len(c.trophies), "games": len(c.games), "news": len(c.news)}}
    return paged(out, rows, ask)
