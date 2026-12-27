"""One list out of two (v3.0.1): the next places and the goals in hours, sorted by hours, each with its place and its hours.

A goal in hours gets the place it leads to, a place gets the total it takes. Everything counts from the total shown above the
list and with the pace stated there, so that the rows fit together. No window code in here.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from . import rank_hunter as rh


@dataclass(frozen=True)
class Row:
    hours: Optional[float]      # the own total by then, None = nothing to calculate with
    missing: Optional[float]
    days: Optional[float]       # None = never at this pace
    place: int = 0              # 0 = nobody knows
    ahead: int = 0              # so many places away
    player: str = ""            # who has this place now
    name: str = ""              # what the person calls this goal
    goal: bool = False          # a goal in hours
    known: bool = False         # the hours are exact, not estimated
    beyond: bool = False        # the games run out before


def rows(r: rh.Report) -> list[Row]:
    """Nearest first."""
    p, own = r.places, r.places.place if r.places else 0
    best = [x for x in (r.ladder.of(p.area).players if r.ladder and p else ())]

    def ahead(place: int) -> int:
        return max(0, own - place) if place else 0

    def place_at(goal: rh.Step) -> int:
        """Where that many hours lead to."""
        if p is None:
            return 0
        above = sum(1 for x in best if x.hours > goal.goal.hours)
        if best and (above < len(best) or own <= len(best)):
            return min(own, above + 1)
        found = p.place_after(goal.missing)
        return max(len(best) + 1, found) if found else 0

    out = []
    for s in r.steps:
        g = s.goal
        place = g.place or place_at(s)
        out.append(Row(g.hours, s.missing, s.days, place, ahead(place), g.name if g.place else "", "" if g.place else g.name,
                       not g.place, True, s.beyond))
    named = {x.place for x in out if x.player}
    for spot in p.spots if p else ():
        if spot.place in named:
            continue
        who = best[spot.place - 1] if spot.place <= len(best) else None
        if who is not None and who.hours > r.total:
            hours, missing = who.hours, who.hours - r.total
        elif spot.hours is None:
            hours = missing = None
        else:                       # nobody below the named ones has more than the last of them
            most = best[-1].hours - r.total if best and who is None and best[-1].hours > r.total else spot.hours
            missing = min(spot.hours, most)
            hours = r.total + missing
        out.append(Row(hours, missing, missing / r.pace.per_day if missing is not None and r.pace.per_day > 0 else None,
                       spot.place, spot.ahead, who.name if who else "", known=who is not None and who.hours > r.total,
                       beyond=r.limit is not None and hours is not None and hours > r.limit))
    return sorted(out, key=lambda x: (x.hours is None, x.hours or 0.0, -x.place))
