"""Rows of the overview table – plain Python, no Qt (tested on every platform)."""
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Iterable, Optional

from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, Game

STATE_OPEN, STATE_DONE, STATE_SKIPPED, STATE_EXCLUDED, STATE_NO_ACH = "open", "done", "skipped", "excluded", "no_ach"


@dataclass(frozen=True)
class Row:
    appid: int
    name: str
    kind: str
    hours: float
    ach_done: int
    ach_total: Optional[int]
    state: str
    progress: float      # 0..1 in the current view mode
    progress_text: str


def build_rows(games: Iterable[Game], *, mode: str, done: set[int], ach_done: set[int],
               excluded: set[int], target_hours: float, skip_above_hours: float) -> list[Row]:
    """Turn library games into table rows for ``mode`` ("playtime" or "achievements")."""
    rows: list[Row] = []
    for g in games:
        hours = g.playtime_minutes / 60.0
        if mode == "achievements":
            total = g.achievements_total
            if total is not None and total > 0:
                progress = min(1.0, (g.achievements_unlocked + g.achievements_protected) / total)
                text = f"{g.achievements_unlocked} / {total}"
            else:
                progress, text = 0.0, "–" if total is None else "0"
            if g.appid in excluded:
                state = STATE_EXCLUDED
            elif total == 0:
                state = STATE_NO_ACH
            elif g.appid in ach_done or g.achievements_reachable_done:
                state, progress = STATE_DONE, 1.0
            else:
                state = STATE_OPEN
        else:
            goal = target_hours if target_hours > 0 else 0.0
            progress = min(1.0, hours / goal) if goal else 0.0
            text = f"{hours:.1f} / {goal:g} h" if goal else f"{hours:.1f} h"
            if g.appid in excluded:
                state = STATE_EXCLUDED
            elif g.appid in done or (goal and hours >= goal):
                state, progress = STATE_DONE, 1.0
            elif skip_above_hours > 0 and hours > skip_above_hours:
                state = STATE_SKIPPED
            else:
                state = STATE_OPEN
        rows.append(Row(g.appid, g.name or f"App {g.appid}", g.kind, hours, g.achievements_unlocked,
                        g.achievements_total, state, progress, text))
    return rows


def demo_games(count: int, seed: int = 7) -> list[Game]:
    """Made-up titles for the scroll test (clearly marked, never saved anywhere)."""
    rnd = random.Random(seed)
    words = ("Space", "Dungeon", "Farm", "Racing", "Puzzle", "Zombie", "Pixel", "Galaxy", "Castle",
             "Ninja", "Robot", "Ocean", "Dragon", "Neon", "Quest", "Tactics", "Simulator", "Legends")
    kinds = (KIND_GAME, KIND_GAME, KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA)
    out = []
    for i in range(count):
        total = rnd.choice((None, 0, 12, 30, 50, 100))
        unlocked = rnd.randint(0, total) if total else 0
        name = f"[Test] {rnd.choice(words)} {rnd.choice(words)} {i + 1}"
        out.append(Game(9_000_000 + i, name, playtime_minutes=rnd.choice((0, 0, 30, 300, 900, 6000)),
                        kind=rnd.choice(kinds), achievements_unlocked=unlocked, achievements_total=total))
    return out


