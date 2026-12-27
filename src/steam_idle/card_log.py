"""Which trading cards have arrived, and when (v3.0.4).

``card_drops.json`` in the data folder: ``{"version": 1, "cards": [{"at", "account", "appid", "name", "card", "left",
"minutes"}, …]}``, oldest first. ``minutes`` is how long the game ran for this card, 0 = not measured (several games
at once, or the hours before the first card). The times of this very account tell how long the next card may take.
"""
from __future__ import annotations

import statistics
import time
from pathlib import Path
from typing import Any, Iterable

from . import safe_store
from .card_farming import PACE_MINUTES

FILE_NAME = "card_drops.json"
VERSION = 1
KEEP = 500
SAMPLES = 40                    # the last ones count, Steam changes its mind now and then
MIN_SAMPLES = 5
PACE_RANGE = 5.0, 180.0


def _row(raw: Any) -> dict[str, Any]:
    """A row as it should be; {} = unusable."""
    try:
        row = {"at": int(raw["at"]), "account": str(raw.get("account") or ""), "appid": int(raw["appid"]),
               "name": str(raw.get("name") or ""), "card": str(raw.get("card") or ""), "left": max(0, int(raw.get("left") or 0)),
               "minutes": round(max(0.0, float(raw.get("minutes") or 0)), 1)}
    except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
        return {}
    return row if row["at"] > 0 and row["appid"] > 0 else {}


def load(path: Path) -> list[dict[str, Any]]:
    data = safe_store.read_json(path, default={}, expect=dict)
    rows = data.get("cards")
    return [row for row in map(_row, rows if isinstance(rows, list) else []) if row][-KEEP:]


def save(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    safe_store.atomic_write_json(path, {"version": VERSION, "cards": list(rows)[-KEEP:]})


def rows_for(account: str, appid: int, name: str, cards: Iterable[str], count: int, left: int, minutes: float,
             now: float) -> list[dict[str, Any]]:
    """One row for every card that came, also when nobody knows its name."""
    names = [*cards][:count]
    return [{"at": int(now), "account": account, "appid": appid, "name": name, "card": names[i] if i < len(names) else "",
             "left": left + count - 1 - i, "minutes": round(minutes, 1)} for i in range(count)]


def pace(rows: Iterable[dict[str, Any]], account: str) -> float:
    """Minutes one card takes: the middle of what this account has seen, or the usual half hour."""
    seen = [r["minutes"] for r in rows if r["account"] == account and r["minutes"] > 0][-SAMPLES:]
    if len(seen) < MIN_SAMPLES:
        return PACE_MINUTES
    return max(PACE_RANGE[0], min(PACE_RANGE[1], float(statistics.median(seen))))


def today(rows: Iterable[dict[str, Any]], now: float = 0.0) -> int:
    day = time.localtime(now or time.time())[:3]
    return sum(1 for r in rows if time.localtime(r["at"])[:3] == day)


def merge(theirs: Any, ours: Any) -> dict[str, Any]:
    """Two folders become one: every card once, by time."""
    rows = [row for side in (theirs, ours) for row in map(_row, side.get("cards") if isinstance(side.get("cards"), list) else []) if row]
    once = {(r["at"], r["account"], r["appid"], r["card"], r["left"]): r for r in rows}
    return {"version": VERSION, "cards": sorted(once.values(), key=lambda r: (r["at"], r["appid"], -r["left"]))[-KEEP:]}
