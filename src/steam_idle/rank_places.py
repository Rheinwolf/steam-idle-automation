"""The places right above the own one (v2.9.2): how many were gained, and what the next ones take.

Steam Ladder names only the best 100 of a country or of the world, but it tells everybody's own place, however far down.
So the places in between have a number and no name here:

* **Gained** – the own place of every look is kept, today's is compared with an older one.
* **Next places** – round places above the own one, or every single one with a step of 1.
* **What they take** – hours fall evenly from place to place when both are drawn on a logarithmic scale. That line goes through
  the last named player and the own place. As soon as the own climb was measured, it corrects the line, because the others
  play as well. At the last named player the line stays right, because those hours are known (v3.0.1).

No window code in here.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Mapping, Optional, Sequence

SINCE = {"day": 1.0, "week": 7.0, "month": 30.0, "start": math.inf}
FIELDS = ("world", "region", "country")
FINE_DAYS = 8               # one look an hour is kept, older ones are thinned out to one a day
DAY_SLACK = 4 / 24          # a daily look is never exactly a day after the last one
MOST_OFF = 20.0             # so far may the measured climb bend the line


@dataclass(frozen=True)
class Look:
    """The own place at one moment. ``hours``: the own playtime as the ladder knew it."""

    at: float
    hours: float
    world: int = 0
    region: int = 0
    country: int = 0


@dataclass(frozen=True)
class Gain:
    places: int             # > 0: climbed
    since: float            # time stamp of the look it is compared with


@dataclass(frozen=True)
class Spot:
    place: int
    ahead: int              # so many places away
    hours: Optional[float]  # None = nothing to calculate with
    days: Optional[float]


@dataclass(frozen=True)
class Places:
    area: str               # country or world
    place: int
    gains: Mapping[str, Gain]
    spots: tuple[Spot, ...] = ()
    measured: float = 0.0   # the look the own climb was measured from, 0 = estimated
    line: Optional["Line"] = None       # where the hours of the spots come from
    straight: float = 0.0   # hours per place where nobody is named

    def place_after(self, gained: float) -> int:
        """The own place with so many more hours, 0 = nobody knows. The hours of the spots, read the other way round."""
        gained = max(0.0, gained)
        if self.line is None:
            return max(1, math.ceil(self.place - gained / self.straight)) if self.straight else 0
        low, high = self.line.named, self.place      # the best place these hours are enough for
        while low < high:
            middle = (low + high) // 2
            low, high = (low, middle) if self.line.missing(middle) <= gained else (middle + 1, high)
        return low


@dataclass(frozen=True)
class Line:
    """Hours from the own place up to the last named player."""

    place: int
    hours: float            # the own ones
    named: int
    last: float             # hours of the last named player
    bend: float
    factor: float = 1.0     # how much more the own climb took than the line says

    def missing(self, goal: int) -> float:
        whole = self.last - self.hours
        share = min(1.0, self.hours * ((self.place / goal) ** self.bend - 1) / whole)
        return whole * (1 - (1 - share) ** self.factor)     # so steep at the own place, and still right at the last named player


def add_look(looks: Sequence[Look], new: Look) -> list[Look]:
    """All looks with this one; unchanged ones are not kept, the first one always is."""
    kept = sorted((x for x in looks if x.at < new.at), key=lambda x: x.at)
    if kept and (kept[-1].hours, kept[-1].world, kept[-1].region, kept[-1].country) == (new.hours, new.world, new.region, new.country):
        return kept
    out: list[Look] = []
    for x in kept:
        part = 86400 if new.at - x.at > FINE_DAYS * 86400 else 3600
        if out and int(out[-1].at // part) == int(x.at // part):
            continue
        out.append(x)
    return [*out, new]


def before(looks: Sequence[Look], now: Look, days: float, field: str) -> Optional[Look]:
    """The newest look that is at least so many days old, else the oldest one. Not from the same day."""
    known = [x for x in sorted(looks, key=lambda x: x.at)
             if getattr(x, field) > 0 and now.at - x.at >= (1 - DAY_SLACK) * 86400]
    old = [x for x in known if now.at - x.at >= (days - DAY_SLACK) * 86400]
    return old[-1] if old else known[0] if known else None


def gain(looks: Sequence[Look], now: Look, since: str, field: str) -> Optional[Gain]:
    then = before(looks, now, SINCE[since], field) if getattr(now, field) > 0 else None
    return Gain(getattr(then, field) - getattr(now, field), then.at) if then else None


def auto_step(place: int) -> int:
    """About a hundredth of the place as a round number: 8,685 -> 50."""
    size = max(1, place // 100)
    ten = 10 ** int(math.log10(size))
    return max(n * ten for n in (1, 2, 5) if n * ten <= size)


def next_places(place: int, step: int, rows: int) -> list[int]:
    """The round places above this one, nearest first. ``step`` 0 = :func:`auto_step`."""
    step = step or auto_step(place)
    first = (place - 1) // step * step
    out = [p for p in range(first, 0, -step)][:rows]
    return [*out, 1] if len(out) < rows and place > 1 and 1 not in out else out


def _bend(place: int, hours: float, best: Sequence[float]) -> float:
    """How steep the line is that ends at the last named player; 0 = no line."""
    if not best or place <= len(best) or not 0 < hours < best[-1]:
        return 0.0
    return math.log(best[-1] / hours) / math.log(place / len(best))


def places(looks: Sequence[Look], now: Look, area: str, best: Sequence[float], per_day: float, since: str,
           step: int, rows: int, window_days: float = 7) -> Optional[Places]:
    """``best``: hours of the named players, best first. ``per_day``: the own pace when the ladder's hours tell none."""
    place = getattr(now, area)
    if place <= 0:
        return None
    gains = {field: g for field in FIELDS if (g := gain(looks, now, since, field))}
    bend = _bend(place, now.hours, best)
    then = before(looks, now, window_days, area)
    factor, straight, measured = 1.0, 0.0, 0.0
    if then is not None and now.hours > then.hours:
        per_day = (now.hours - then.hours) / (now.at - then.at) * 86400
        climbed = getattr(then, area) - place
        if climbed > 0:
            measured, straight = then.at, (now.hours - then.hours) / climbed
            if bend:
                usual = now.hours * (1 - (place / getattr(then, area)) ** bend)
                factor = min(MOST_OFF, max(1 / MOST_OFF, (now.hours - then.hours) / usual))

    line = Line(place, now.hours, len(best), best[-1], bend, factor) if bend else None

    def missing(goal: int) -> Optional[float]:
        if goal <= len(best):
            return max(0.0, best[goal - 1] - now.hours)
        if line:
            return line.missing(goal)
        return (place - goal) * straight if straight else None

    spots = []
    for goal in next_places(place, step, rows):
        hours = missing(goal)
        spots.append(Spot(goal, place - goal, hours, hours / per_day if hours is not None and per_day > 0 else None))
    return Places(area, place, gains, tuple(spots), measured, line, straight)
