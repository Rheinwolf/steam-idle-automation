"""Texts, colours and test rows of the overview table – plain Python, no Qt (tested on every platform)."""
from __future__ import annotations

import random
from typing import Callable

from .. import dlc_sets
from ..library import KIND_APP, KIND_EXTRA, KIND_FREE, KIND_GAME, Game
from ..progress import (ROW_CHECKED, ROW_DONE, ROW_EXCLUDED, ROW_FILTERED, ROW_NO_ACHIEVEMENTS, ROW_OPEN,
                        ROW_RUNNING, ROW_WAITING, Row)

FIRST_DEMO_APPID = 9_000_000
ROW_TEXTS = {ROW_RUNNING: "row_running", ROW_WAITING: "row_waiting", ROW_OPEN: "row_open",
             ROW_CHECKED: "row_checked", ROW_DONE: "row_done", ROW_NO_ACHIEVEMENTS: "row_no_achievements",
             ROW_EXCLUDED: "row_excluded", ROW_FILTERED: "row_filtered"}
JOB_TEXTS = {"starting": "state_starting", "achievements": "state_achievements", "running": "state_running",
             "finished": "state_finished", "stopped": "state_stopped", "error": "state_error",
             "saving": "state_saving"}
STATE_COLORS = {ROW_RUNNING: "#4fa3e3", ROW_DONE: "#5fb85f", ROW_CHECKED: "#5fb85f", ROW_NO_ACHIEVEMENTS: "#8f98a0",
                ROW_EXCLUDED: "#c27b7b", ROW_FILTERED: "#8f98a0"}


def state_text(row: Row, t: Callable[..., str]) -> str:
    if row.state == ROW_RUNNING and row.detail:
        return t(JOB_TEXTS.get(row.detail, "state_running"))
    if row.state == ROW_FILTERED and row.detail:
        return t("fam_hold_" + row.detail)      # a borrowed game says why it stays out
    if row.state == ROW_CHECKED and row.detail == dlc_sets.MISSING:
        return dlc_sets.state_text(t, row.appid)
    if row.state == ROW_CHECKED and row.detail:
        return t("lic_checked")                 # v1.7.5: not protected, there is no licence
    return t(ROW_TEXTS[row.state])


def progress_text(row: Row, *, achievements: bool, loading: bool = False, endless: str = "") -> str:
    """"12 / 50 (🔒 3)" for achievements, "3.4 / 26 h" for playtime."""
    if achievements:
        if row.state == ROW_NO_ACHIEVEMENTS:
            return "–"
        if not row.total_achievements:
            return "…" if loading else "?"
        text = f"{row.unlocked} / {row.total_achievements}"
        if row.protected and row.unlocked < row.total_achievements:
            text += f"  (🔒 {row.protected})"
        if row.blocked:
            text += f"  (🧩 {row.blocked})"         # v2.4.5: these need a DLC that is not on the account
        return text
    if endless and row.state == ROW_RUNNING:
        return endless
    if 0 < row.target < 1:          # every game for a few minutes
        played = f"{row.played_hours * 60:.0f}" if row.played_hours < 1 else f"{row.played_hours:.1f} h"
        return f"{played} / {row.target * 60:.0f} min"
    if row.target > 0:
        return f"{row.played_hours:.1f} / {row.target:.1f}".removesuffix(".0") + " h"
    return f"{row.played_hours:.1f} h"


def demo_games(count: int, seed: int = 7) -> list[Game]:
    """Made-up titles for the scroll test (clearly marked, never saved anywhere, never started)."""
    rnd = random.Random(seed)
    words = ("Space", "Dungeon", "Farm", "Racing", "Puzzle", "Zombie", "Pixel", "Galaxy", "Castle",
             "Ninja", "Robot", "Ocean", "Dragon", "Neon", "Quest", "Tactics", "Simulator", "Legends")
    kinds = (KIND_GAME, KIND_GAME, KIND_GAME, KIND_FREE, KIND_APP, KIND_EXTRA)
    out = []
    for i in range(count):
        total = rnd.choice((None, 0, 12, 30, 50, 100))
        unlocked = rnd.randint(0, total) if total else 0
        name = f"[Test] {rnd.choice(words)} {rnd.choice(words)} {i + 1}"
        out.append(Game(FIRST_DEMO_APPID + i, name, playtime_minutes=rnd.choice((0, 0, 30, 300, 900, 6000)),
                        kind=rnd.choice(kinds), achievements_unlocked=unlocked, achievements_total=total))
    return out
