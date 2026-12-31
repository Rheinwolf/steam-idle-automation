"""The Steam level and the cheapest way to the next one, for the phone (v3.3.5).

Nothing is sent before the PC allows it (``remote_level``), and only over the encrypted line. The phone may ask for another goal
without changing the options of the PC. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import hidden_games, market as mk, steam_level as sl
from .remote_friends import paged
from .steam_level_desk import LevelDesk


def _row(line: sl.Line) -> dict[str, Any]:
    b = line.badge
    return {"key": b.key, "appid": b.appid, "name": b.name, "foil": b.foil, "level": b.level, "more": line.count, "cost": line.cost, "pieces": line.pieces,
            "current": line.current}


def answer(desk: LevelDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/level``. ``open=1``: the page has just been opened."""
    opened = ask.get("open") == "1"
    soon = opened and desk.waking           # asked before the post below, whose work may be over at once
    if opened:
        desk.post(lambda: desk.wake(True))
    goal = ask.get("goal", "")
    wanted = int(goal[:9]) if goal.isascii() and goal.isdigit() else 0          # Python refuses numbers of thousands of digits
    view, plan, cards = desk.view, desk.plan(hidden_games.PHONE, wanted), desk.deck()
    now, base = view.now, sl.xp_for(view.now.level)
    out = {"at": int(view.at), "now": int(time.time()), "running": view.running or soon, "error": view.error, "level": now.level, "xp": now.xp,
           "into": max(0, now.xp - base), "span": sl.xp_for(now.level + 1) - base, "gained": view.gained, "days": view.days,
           "goal": plan.goal, "need_xp": plan.need_xp, "need": plan.need, "steps": plan.steps, "free": plan.free, "cost": plan.cost, "pieces": plan.pieces,
           "short": plan.short, "reaches": plan.reaches, "held": plan.held, "unpriced": len(plan.unpriced), "opened": len(plan.opened), "out": dict(plan.why), "on": desk.reached_on(plan.goal),
           "friends": sl.friends_at(plan.goal), "showcases": sl.showcases_at(plan.goal), "booster": sl.booster_at(plan.goal),
           "badges": now.badges, "cards_xp": now.cards_xp, "foil_xp": now.foil_xp, "other_xp": now.other_xp,
           "rare": desk.rare(hidden_games.PHONE), "rare_people": now.rare_people,
           "login": cards is not None, "job": cards.job if cards is not None else "", "done": cards.done if cards is not None else 0,
           "of": cards.total if cards is not None else 0, "wait": cards.wait if cards is not None else 0, "trouble": cards.error if cards is not None else "",
           "cards_at": int(cards.book.badges_time) if cards is not None else 0, "currency": mk.CURRENCIES[cards.currency] if cards is not None else "EUR"}
    if not out["rare"]:
        out["rare_people"] = 0
    return paged(out, [_row(line) for line in plan.lines], ask)
