"""What was paid for the games, for the phone (v3.3.0): the list of the PC, in pieces.

Nothing is sent before the PC allows it (``remote_paid``), and only over the encrypted line. Of a purchase only its
day, its name and its price go out: no number of the transaction, no way of payment. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, paid_prices as pp
from .paid_desk import Facts, PaidDesk, per_hour_of_all
from .remote_friends import paged

SHOWN = ("all", "refund", "unknown")        # every line, those that can be returned, those without a game


def _row(f: Facts, names: Mapping[int, str]) -> dict[str, Any]:
    x, game = f.line, names.get(f.line.appid or 0, "")
    return {"appid": x.appid or 0, "name": x.name, "of": "" if pp.key_of(game) == pp.key_of(x.name) else game, "at": int(x.at), "kind": x.kind,
            "cents": x.cents, "currency": x.currency, "guess": x.guess, "back": x.back, "extra": x.extra, "known": x.appid is not None or x.kind != pp.BUY, "hours": round(f.hours, 2),
            "per_hour": round(f.per_hour, 4) if f.per_hour is not None else -1, "until": int(f.until)}


def answer(desk: PaidDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/paid``."""
    view, rows = desk.view, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    each = per_hour_of_all(view, desk.minutes())
    out: dict[str, Any] = {
        "at": int(view.good), "running": view.running, "error": view.error, "now": int(time.time()), "show": show, "currency": view.sum.currency,
        "spent": view.sum.spent, "refunded": view.sum.refunded, "games": len(view.prices), "unknown": view.unknown,
        "per_hour": round(each, 4) if each is not None else -1, "refundable": sum(bool(f.until) for f in rows),
        "years": [{"year": year, "cents": cents} for year, cents in view.sum.years]}
    if show == "refund":
        rows = sorted((f for f in rows if f.until), key=lambda f: f.until)
    elif show == "unknown":
        rows = [f for f in rows if f.line.kind == pp.BUY and f.line.appid is None and not f.line.back]
    names = desk.names()
    return paged(out, [_row(f, names) for f in rows], ask)
