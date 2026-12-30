"""The programs that start with the games, for the phone (v3.5.8).

Nothing is sent before the PC allows it (``remote_companions``), and only over the encrypted line. A file, a folder or an argument never
leaves the PC. There are fifty programs at most, so one answer holds everything. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any

from . import companions as cp, hidden_games
from .companion_desk import CompanionDesk
from .save_guard_desk import can_watch

PAST = 40                       # entries of the history
NAMES = 5                       # games that are named for one program


def answer(desk: CompanionDesk) -> dict[str, Any]:
    """Answer of ``GET /api/v1/companions``."""
    desk.post(desk.wake)
    names, gone = desk.names(), hidden_games.gone(desk.engine.settings, hidden_games.PHONE)

    def item(key: str, p: cp.Program, state: str, trouble: str) -> dict[str, Any]:
        ids = [a for a in (p.never if p.games is None else p.games) if a not in gone]
        shown = sorted((names.get(a, f"App {a}") for a in ids), key=str.casefold)
        return {"id": key, "name": p.name, "on": p.on, "state": state, "trouble": trouble, "scope": "all" if p.games is None and not ids else "but" if p.games is None else "only",
                "games": shown[:NAMES], "more": max(0, len(shown) - NAMES), "when": p.when, "wait": p.wait, "end": p.end}
    return {"ok": True, "loaded": desk.loaded, "now": int(time.time()), "auto": desk.options["comp_on"], "watch": can_watch(),
            "items": [item(r.id, r.program, r.state, r.trouble) for r in desk.rows()],
            "past": [{"at": x.at, "name": x.name, "game": game, "what": x.what} for x, game in desk.history(hidden_games.PHONE)[:PAST]]}
