"""The wishlist with its prices and wishes, for the phone (v3.3.3): the list of the PC, in pieces.

Nothing is sent before the PC allows it (``remote_wishes``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, wish_prices as wp
from .remote_friends import paged
from .wish_desk import WishDesk

SHOWN = ("all", "sale", "fits", "own")      # everything, on sale, a wish or a rule fits today, with a wish of its own


def _row(r: wp.Row, currency: str) -> dict[str, Any]:
    i, w = r.item, r.wish
    return {"appid": i.appid, "name": i.display_name, "price": i.final_cents or 0, "text": i.final_text, "was": i.original_text if i.on_sale else "", "cut": i.discount_pct,
            "free": i.is_free, "until": i.discount_end, "currency": r.currency, "lowest": r.lowest, "low_kind": r.kind, "low_at": int(r.at), "low_since": int(r.since), "why": r.why,
            "most": w.most, "most_in": w.currency or (currency if w.most else ""), "wish_cut": w.cut, "wish_low": w.low, "mute": w.mute}


def answer(desk: WishDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/wishes``."""
    view, rows = desk.view, desk.rows(hidden_games.PHONE)
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    out = {"at": int(view.good), "running": view.running, "error": view.error, "now": int(time.time()), "show": show, "currency": desk.currency(),
           "games": len(rows), "sale": sum(r.item.on_sale for r in rows), "fits": sum(bool(r.why) for r in rows), "own": sum(not r.wish.empty for r in rows)}
    keep = {"all": lambda r: True, "sale": lambda r: r.item.on_sale, "fits": lambda r: bool(r.why), "own": lambda r: not r.wish.empty}[show]
    return paged(out, [_row(r, out["currency"]) for r in rows if keep(r)], ask)
