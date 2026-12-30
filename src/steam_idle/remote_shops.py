"""Games from other shops, for the phone (v3.5.6), in pieces.

Nothing is sent before the PC allows it (``remote_shops``), and only over the encrypted line. Folders are never named. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, other_shops as osh
from .remote_friends import paged
from .shops_desk import ShopsDesk


def answer(desk: ShopsDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/shops``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(desk.wake)
    view, every = desk.view, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in osh.SHOWN else osh.ALL
    rows = [{"name": r.name, "shops": [osh.SHOPS[s] for s in r.shops], "here": r.here, "minutes": r.minutes, "appid": r.appid, "wish": r.wish, "sure": r.sure}
            for r in every if osh.fits(r, show)]
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "error": "failed" if view.failed else "", "show": show,
           "launchers": [{"name": osh.LAUNCHER_NAMES[k], "state": state, "games": n} for k, state, n in view.states],
           "counts": {key: sum(osh.fits(r, key) for r in every) for key in osh.SHOWN}}
    return paged(out, rows, ask)
