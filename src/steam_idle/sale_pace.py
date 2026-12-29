"""How fast a sale on the market goes (v3.2.5): a pause after every listing, longer breaks, and a stop while too many
listings still wait for the person's own confirmation in the Steam app. Nothing here confirms anything.

:class:`market_desk.MarketDesk` waits by these rules; all of them may change while a sale runs.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Optional, Sequence

ORDERS = ("list", "dear", "cheap", "game")
PRESETS = (5, 10, 15, 30, 60)       # seconds, one click each
OPTIONS = (("market_sell_pause", "seconds"), ("market_sell_block", "int"), ("market_sell_rest", "int"),
           ("market_sell_waiting", "int"), ("market_sell_order", "sell_order"))
CHECK_EVERY = 30.0                  # seconds between two looks at the unconfirmed listings
CHECK_FAILS = 5                     # so often in a row Steam may leave that question open
STEP = 1.0                          # a changed option or "Continue" counts after this long


def is_rest(number: int, opts: Mapping[str, Any]) -> bool:
    """Is the longer break due before piece ``number`` (the first one is 0)?"""
    block = opts["market_sell_block"]
    return bool(number and block and opts["market_sell_rest"] and number % block == 0)


def gap(number: int, opts: Mapping[str, Any]) -> float:
    """Seconds between piece ``number`` and the one before it."""
    if not number:
        return 0.0
    pause = float(opts["market_sell_pause"])
    return max(pause, opts["market_sell_rest"] * 60.0) if is_rest(number, opts) else pause


def seconds(pieces: int, opts: Mapping[str, Any], number: int = 1) -> float:
    """All gaps from the one before piece ``number`` to the last one, without waiting for confirmations."""
    first, gaps = max(1, number), pieces - max(1, number)
    if gaps <= 0:
        return 0.0
    block = opts["market_sell_block"] if opts["market_sell_rest"] else 0
    rests = (pieces - 1) // block - (first - 1) // block if block else 0
    return (gaps - rests) * gap(1, {**opts, "market_sell_block": 0}) + rests * (gap(block, opts) if rests else 0.0)


def ordered(lines: Sequence[Any], order: str) -> list[Any]:
    """The lines of a plan in the chosen order; "list" leaves them as they are."""
    if order == "dear":
        return sorted(lines, key=lambda x: -x.price)
    if order == "cheap":
        return sorted(lines, key=lambda x: x.price)
    if order == "game":
        return sorted(lines, key=lambda x: (x.item.game.casefold(), -x.price))
    return list(lines)


def span(t: Callable[..., str], time_needed: float) -> str:
    """"2 h 5 min", never less than a minute."""
    minutes = max(1, math.ceil(time_needed / 60))
    return t("sp_span_h", h=minutes // 60, m=minutes % 60) if minutes >= 60 else t("sp_span_m", m=minutes)


def clock(time_left: float) -> str:
    """"0:07" or "1:02:00"."""
    s = max(0, math.ceil(time_left))
    return f"{s // 3600}:{s // 60 % 60:02}:{s % 60:02}" if s >= 3600 else f"{s // 60}:{s % 60:02}"


@dataclass
class Pace:
    """What a running sale does right now. The worker writes it, window and phones read it."""
    held: bool = False              # by hand
    why: str = ""                   # "", pause, rest, full or held
    left: float = 0.0               # seconds until the next piece
    waited: float = 0.0             # of the running gap
    number: int = 0                 # the piece that comes next
    sent: int = 0                   # listings of this run that want a confirmation
    open: Optional[int] = None      # unconfirmed ones by Steam's own count, None = not asked for


def words(t: Callable[..., str], state: Mapping[str, Any]) -> str:
    """One line about :meth:`market_desk.MarketDesk.sale_state`."""
    out = [t("sp_state", n=state["done"], total=state["total"])]
    if state["held"]:
        out.append(t("sp_held"))
    elif state["why"] == "full":
        out.append(t("sp_full", n=state["open"], limit=state["limit"]))
    elif state["why"] in ("pause", "rest"):
        out.append(t("sp_rest" if state["why"] == "rest" else "sp_next", time=clock(state["next"])))
    if state["left"] > 0:
        out.append(t("sp_left", time=span(t, state["left"])))
    return " · ".join(out)
