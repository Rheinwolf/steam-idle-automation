"""The DLCs of the own games, for the phone (v3.4.9), in pieces.

Nothing is sent before the PC allows it (``remote_addons``), and only over the encrypted line. Prices leave the PC as finished texts
and percentages as finished numbers, so the phone cannot count or round them differently; every other word is said in the language of the phone. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import addons as ad, hidden_games
from .addon_desk import AddonDesk
from .remote_friends import paged
from .wish_desk import cash

ALL, SALE, FREE, NEWS, GAMES = SHOWN = ("all", "sale", "free", "news", "games")


def answer(desk: AddonDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/addons``. ``open=1``: the page has just been opened, ``game``: only the DLCs of this one."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(lambda: desk.wake(True))
    t, view, c = desk._tr(), desk.view, desk.shelf(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else ALL
    game = int(ask["game"]) if ask.get("game", "").isdecimal() else 0

    def row(r: ad.Row, at: float = 0.0) -> dict[str, Any]:
        full = cash(t, r.full, c.currency) if r.cut else ""
        # the search looks into "name", so that of the game stands in it as well
        return {"appid": r.appid, "name": f"{r.game}: {r.name}", "title": r.name, "game": r.game, "state": r.state, "price": cash(t, r.price, c.currency) if r.price else "", "full": full,
                "cut": r.cut, "ends": int(r.ends), "released": int(r.released), "at": int(at)}

    rows: list[dict[str, Any]]
    if show == GAMES:
        rows = [{"appid": g.appid, "name": g.name, "have": g.have, "all": g.all, "left": g.left, "percent": g.percent,
                 "price": cash(t, g.cost, c.currency) if g.cost else "", "full": cash(t, g.full, c.currency) if g.full > g.cost else ""} for g in c.games]
    elif show == NEWS:
        rows = [row(r, n.at) for n, r in c.news if not game or r.base == game]
    else:
        rows = [row(r) for r in {ALL: c.rows, SALE: c.sale, FREE: c.free}[show] if not game or r.base == game]
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "done": view.done, "todo": view.total, "error": view.error,
           "show": show, "asked": c.asked, "known": c.known, "left": sum(bool(g.left) for g in c.games),
           "cost": cash(t, c.cost, c.currency) if c.cost else "", "full": cash(t, c.full, c.currency) if c.full > c.cost else "",
           "counts": {ALL: len(c.rows), SALE: len(c.sale), FREE: len(c.free), NEWS: len(c.news), GAMES: len(c.games)}}
    return paged(out, rows, ask)
