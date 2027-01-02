"""The whole ranking as Steam Ladder named it (v4.0.7): the rows for the window and the answer for the phones, without Qt.

How many names there are is up to Steam Ladder: 100, more for its supporters. Nothing is asked here, it only reads the last answer.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Any, Mapping, Optional

from . import rank_hunter as rh
from .rank_engine import account_id
from .remote_friends import paged

if TYPE_CHECKING:
    from .remote_details import Snapshot


@dataclass(frozen=True)
class Row:
    place: int
    steam_id: str
    name: str
    hours: float
    gap: Optional[float]            # to the own hours, above 0 = ahead of me, None = a private profile: Steam Ladder knows no own hours
    speed: Optional[float]          # hours a day, None = not known yet
    me: bool


def list_of(ladder: Optional[rh.Ladder], area: str) -> Optional[rh.Ladder]:
    """The list of one area with the own hours: the other areas keep only what is theirs."""
    return replace(ladder.of(area), hours=ladder.hours) if ladder is not None else None


def known(ladder: Optional[rh.Ladder]) -> list[str]:
    """The areas with names."""
    return [area for area in rh.AREAS if ladder is not None and ladder.of(area).players]


def rows_of(ladder: rh.Ladder, own_id: str) -> list[Row]:
    """Everybody in this list, best first."""
    days = (ladder.at - ladder.before_at) / 86400 if ladder.before_at else 0.0

    def speed(p: rh.Player) -> Optional[float]:
        return max(0.0, p.hours - ladder.before[p.steam_id]) / days if days > 0 and p.steam_id in ladder.before else None

    return [Row(i, p.steam_id, p.name, p.hours, p.hours - ladder.hours if ladder.hours else None, speed(p), bool(own_id) and p.steam_id == own_id)
            for i, p in enumerate(ladder.players, 1)]


def missing(ladder: rh.Ladder, rows: list[Row]) -> float:
    """Hours to the last name of the list, 0 = already among them or nothing known."""
    gap = rows[-1].gap if rows else None
    return gap if gap is not None and gap > 0 and not any(r.me for r in rows) else 0.0


def answer(snap: "Snapshot", ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/ladder``, in pieces. Reads a file, so never on the window's thread."""
    own = account_id(snap.settings)
    ladder = snap.keeper.ladder(own) if snap.keeper is not None and snap.settings.rank_ladder else None
    areas = known(ladder)
    area = next((a for a in (ask.get("area"), snap.settings.rank_ladder_area, *areas) if a in areas), "")
    one = list_of(ladder, area) if area else None
    rows = rows_of(one, own) if one else []
    return paged({"at": int(one.at) if one else 0, "area": area, "areas": areas, "names": len(rows), "missing": round(missing(one, rows), 1) if one else 0.0},
                 [{"place": r.place, "id": r.steam_id, "name": r.name, "hours": round(r.hours, 1), "gap": None if r.gap is None else round(r.gap, 1),
                   "speed": None if r.speed is None else round(r.speed, 2), "me": r.me} for r in rows], ask)
