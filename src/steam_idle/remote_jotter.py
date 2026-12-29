"""The own notes about the games, for the phone (v3.5.5), in pieces.

They are private: nothing is sent before the PC allows it (``remote_jotter``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import json
from typing import Any, Mapping

from . import hidden_games, jotter as jt
from .jotter_desk import JotterDesk, count
from .remote_friends import paged

BUDGET = 350_000                # bytes of all games in one answer, the way over the relay has an end; as JSON a Cyrillic letter takes six and an emoji twelve


def answer(desk: JotterDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/jotter``."""
    desk.post(desk.wake)
    rows, o = desk.rows(hidden_games.PHONE), desk.options
    show = ask.get("show", "") if ask.get("show") in jt.SHOWN else jt.NOTED
    words = ask.get("q", "").casefold().split()
    out = {"loaded": desk.loaded, "show": show, "scale": o["jot_scale"], "average": jt.average(rows), "counts": {key: count(rows, key) for key in jt.SHOWN}, "max": jt.TEXT_MAX}
    got = paged(out, [{"row": r} for r in rows if jt.fits(r, show) and jt.found(r, words)], {**ask, "q": ""})
    items: list[dict[str, Any]] = []
    left = BUDGET
    for r in (x["row"] for x in got["items"]):
        n = r.note
        item = {"appid": r.appid, "name": r.name, "text": n.text, "rating": n.rating, "pin": n.pin, "at": n.at, "minutes": r.minutes, "here": r.here, "state": r.state, "hand": r.by_hand}
        left -= len(json.dumps(item))
        if items and left < 0:
            break                       # the phone asks for the rest
        items.append(item)
    return {**got, "items": items}
