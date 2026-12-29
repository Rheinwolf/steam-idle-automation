"""The pile of shame for the phone (v3.4.4): what waits, how long it takes and what to finish next.

Nothing is sent before the PC allows it (``remote_pile``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

from typing import Any, Mapping

from . import hidden_games, shame_pile as sp
from .pile_desk import PileDesk
from .remote_friends import paged

NEXT, ALL = "next", "all"
SHOWN = (NEXT, *sp.STATES, ALL)


def _row(r: sp.Row) -> dict[str, Any]:
    f = r.fact
    return {"appid": f.appid, "name": f.name, "state": r.state, "hand": r.by_hand, "own": f.minutes, "need": r.need, "guess": r.guess, "left": r.left,
            "share": round(r.share * 100) if r.share >= 0 else -1, "last": f.last, "lately": f.lately, "hidden": f.hidden, "have": f.have, "ach": f.total}


def answer(desk: PileDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/pile``. Any thread."""
    desk.post(desk.wake)
    view, o, rows = desk.view, desk.options, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else NEXT
    s, pace, trend, line = sp.sums(rows, o), desk.pace(), desk.trend(), desk.queue(rows)
    until = sp.finish(s.left, pace)
    rows = line if show == NEXT else rows if show == ALL else [r for r in rows if r.state == show]
    out = {"loaded": view.loaded, "running": view.running, "failed": view.failed, "now": int(desk._clock()), "looked": int(view.looked), "beat": view.beat_error, "show": show,
           "counts": {NEXT: len(line), **s.states, ALL: sum(s.states.values())}, "share": s.share, "order": o["pile_order"],
           "pile": {"games": s.pile, "left": s.left, "unknown": s.unknown, "pace": round(pace.minutes), "source": pace.source, "until": -1 if until is None else round(until)},
           "trend": None if trend is None else {"since": trend[0].isoformat(), "games": trend[1]}}
    return paged(out, [_row(r) for r in rows], ask)
