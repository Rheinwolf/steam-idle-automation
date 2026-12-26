"""The total playtime with up to 20 decimals (v5.1.4), split into hours, minutes, seconds, milliseconds ... from the fourth on.

A float carries about eleven decimals of a total like 17,231 hours, so this counts whole nanoseconds. Steam itself reports minutes and
the clock of a PC ends at nanoseconds: picoseconds, femtoseconds and attoseconds are pure show, and the setting says so.
The phone apps follow the same rules (tests/fixtures/shared/rank_digits.json).
"""
from __future__ import annotations

import random
from typing import Callable, Optional

MOST = 20                       # 0.00000000000000000001 h = 36 attoseconds
PLAIN = 3                       # so many decimals are still easy to read
UNITS = ("ms", "µs", "ns", "ps", "fs", "as")
REAL = 3                        # so many of them come from the clock
HOUR = 3_600_000_000_000        # nanoseconds


def nanoseconds(hours: float, running: int = 0, seconds: float = 0.0) -> int:
    """``hours`` plus what ``running`` games have added in ``seconds``. The start is rounded to microseconds: finer, a float only has noise."""
    return round(hours * 3_600_000_000) * 1000 + running * round(max(0.0, seconds) * 1_000_000_000)


def groups(decimals: int) -> int:
    """How many units below a second belong to so many decimals: 4 to 6 end at ms, 7 to 9 at µs ... 19 and 20 at as."""
    return max(0, min((decimals - 1) // 3, len(UNITS)))


def split(ns: int, decimals: int, show: Callable[[], int]) -> tuple[int, str, str]:
    """(hours, "21 min · 04 s", "318 ms · 052 µs"). ``show`` makes up the units no clock can measure."""
    hours, rest = divmod(ns, HOUR)
    values = [rest // 1_000_000 % 1000, rest // 1000 % 1000, rest % 1000]
    values += [show() for _ in range(max(0, groups(decimals) - REAL))]
    small = " · ".join(f"{value:03d} {unit}" for value, unit in zip(values, UNITS[:groups(decimals)]))
    return hours, f"{rest // 60_000_000_000:02d} min · {rest // 1_000_000_000 % 60:02d} s", small


def fraction(ns: int, decimals: int) -> str:
    """The decimals of the hours, digit by digit and never rounded up."""
    rest, out = ns % HOUR, ""
    for _ in range(decimals):
        digit, rest = divmod(rest * 10, HOUR)
        out += str(digit)
    return out


def made_up(running: int, rng: Optional[random.Random] = None) -> Callable[[], int]:
    """Digits for the show. They stand still at zero when nothing runs."""
    draw = rng or random
    return (lambda: draw.randrange(1000)) if running > 0 else (lambda: 0)
