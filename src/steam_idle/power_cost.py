"""What idling costs in electricity (v3.0.9): running time x watts x price.

The running time is a fact (:mod:`play_history`), the watts and the price come from the settings, so every
amount is an estimate and has to be shown as one. The PC draws the same whether one game runs or thirty, that
is why overlapping games count once here.

``cost_anyway``: a PC that would be on anyway costs nothing extra but the few watts of the games themselves
(``cost_extra_watts``). Analogy: who drives to work anyway only pays the detour for the bread, not the car.

No window code.
"""
from __future__ import annotations

import datetime as _dt
import math
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

from . import play_history, safe_store
from .pc_power import in_hours

NEVER, HOURS, ALWAYS = "never", "hours", "always"
ANYWAY = (NEVER, HOURS, ALWAYS)
PERIODS = ("today", "week", "month", "year", "all")
PARTS = ("playtime", "achievements")
KIND_OF = {"playtime": play_history.IDLE, "achievements": play_history.ACH}
DAYS = tuple(range(7))                  # 0 = Monday
CURRENCIES = ("EUR", "USD", "GBP", "CHF", "PLN", "CZK", "HUF", "RON", "BGN", "SEK", "NOK", "DKK", "TRY", "UAH", "RUB", "JPY",
              "CNY", "TWD", "KRW", "INR", "BRL", "MXN", "ARS", "CAD", "AUD", "NZD", "SAR", "AED", "EGP", "ZAR")

SWITCHES = {"cost_on": True, "cost_night": False}
NUMBERS = {                             # default, lowest, highest
    "cost_watts": (60.0, 1.0, 3000.0),          # a desktop PC without a game, measured at the wall
    "cost_extra_watts": (5.0, 0.0, 1000.0),
    "cost_price": (0.373, 0.0, 10_000.0),       # Germany 2026, households (BDEW, October 2026)
    "cost_night_price": (0.3, 0.0, 10_000.0),
}
CLOCKS = {"cost_from": 8, "cost_to": 23, "cost_night_from": 22, "cost_night_to": 6}
CHOICES = {"cost_anyway": ANYWAY, "cost_main": PERIODS, "cost_currency": CURRENCIES}
DEFAULT_CHOICE = {"cost_anyway": NEVER, "cost_main": "month", "cost_currency": "EUR"}
LISTS = {"cost_parts": PARTS, "cost_days": DAYS}


def options_from(source: Any) -> dict[str, Any]:
    """All ``cost_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in NUMBERS.items():
        try:
            value = float(get(key, default))
            out[key] = max(low, min(high, value)) if math.isfinite(value) else default
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, default in CLOCKS.items():
        try:
            out[key] = max(0, min(23, int(get(key, default))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, allowed in CHOICES.items():
        value = get(key, "")
        out[key] = value if value in allowed else DEFAULT_CHOICE[key]
    for key, allowed in LISTS.items():
        value = get(key, allowed)
        out[key] = [x for x in allowed if x in value] if isinstance(value, (list, tuple)) else list(allowed)
    return out


def typical(opts: Mapping) -> bool:
    """Nobody has entered an own value yet."""
    return all(opts[key] == NUMBERS[key][0] for key in ("cost_watts", "cost_price"))


def draw(opts: Mapping, weekday: int, hour: int) -> tuple[float, float]:
    """(watts that idling is to blame for, price per kWh) in one hour of the week."""
    way = opts["cost_anyway"]
    anyway = way == ALWAYS or way == HOURS and weekday in opts["cost_days"] and in_hours(hour, opts["cost_from"], opts["cost_to"])
    night = opts["cost_night"] and in_hours(hour, opts["cost_night_from"], opts["cost_night_to"])
    return opts["cost_extra_watts" if anyway else "cost_watts"], opts["cost_night_price" if night else "cost_price"]


def around_the_clock(opts: Mapping, days: float = 30.0) -> float:
    """What it would cost if games ran day and night."""
    week = sum(watts * price for day in DAYS for hour in range(24) for watts, price in [draw(opts, day, hour)])
    return week / 1000 / 7 * days


@dataclass
class Period:
    seconds: float = 0.0        # the PC was running games
    games: float = 0.0          # the same, every game for itself
    kwh: float = 0.0
    cost: float = 0.0


@dataclass
class Report:
    periods: dict[str, Period] = field(default_factory=lambda: {key: Period() for key in PERIODS})
    since: Optional[float] = None       # beginning of the oldest run that is known
    around: float = 0.0                 # 30 days day and night, with these settings
    typical: bool = True

    @property
    def per_thousand(self) -> Optional[float]:
        """What 1,000 hours in the games cost; ``None`` below one hour, that would only be noise."""
        everything = self.periods["all"]
        return everything.cost / everything.games * 3_600_000 if everything.games >= 3600 else None


Spans = list[tuple[float, float]]


def _starts(now: float) -> dict[str, float]:
    today = _dt.date.fromtimestamp(now)
    days = {"today": today, "week": today - _dt.timedelta(days=6), "month": today.replace(day=1), "year": today.replace(month=1, day=1)}
    return {**{key: time.mktime(day.timetuple()) for key, day in days.items()}, "all": -math.inf}


def _next_hour(ts: float) -> float:
    """Every price and every day changes at a full hour of the local clock, also where that is half past in UTC."""
    here = time.localtime(ts)
    return math.floor(ts) - here.tm_min * 60 - here.tm_sec + 3600


def compute(games: Iterable[Spans], opts: Mapping, now: float) -> Report:
    """``games``: when each game ran, overlaps inside one game already removed."""
    out = Report(around=around_the_clock(opts), typical=typical(opts))
    games = [[(a, min(b, now)) for a, b in spans if a < now] for spans in games]
    starts = _starts(now)
    for spans in games:
        for a, b in spans:
            for key, start in starts.items():
                out.periods[key].games += max(0.0, b - max(a, start))
    pc = play_history.merge_spans(span for spans in games for span in spans)
    if pc:
        out.since = pc[0][0]
    for a, b in pc:
        while a < b:
            end, here = min(b, _next_hour(a)), time.localtime(a)
            watts, price = draw(opts, here.tm_wday, here.tm_hour)
            kwh = watts * (end - a) / 3_600_000
            for key, start in starts.items():
                if a >= start:
                    p = out.periods[key]
                    p.seconds += end - a
                    p.kwh += kwh
                    p.cost += kwh * price
            a = end
    return out


# ------------------------------------------------------------------------------ reading

_lock = threading.Lock()
_kept: tuple[Any, list[Spans]] = (None, [])


def read(folder: Path, parts: Iterable[str] = PARTS) -> list[Spans]:
    """Every game that ran on this PC, whoever's account it was: the meter does not ask for the name.

    The files are only read again after a change; the recorder writes every five minutes.
    """
    global _kept
    kinds = [KIND_OF[part] for part in parts]
    files, stamps = play_history.files_in(folder), []
    for _year, path in files:
        try:
            info = path.stat()
            stamps.append((str(path), info.st_mtime_ns, info.st_size))
        except OSError:
            continue
    mark = (tuple(kinds), tuple(stamps))
    with _lock:
        if _kept[0] == mark:
            return _kept[1]
    found: dict[str, Spans] = {}
    for _year, path in files:
        doc = safe_store.read_json(path, default={}, expect=dict)
        accounts = doc.get("accounts")
        for mine in accounts.values() if isinstance(accounts, dict) else ():
            for kind in kinds:
                runs = mine.get(kind) if isinstance(mine, dict) else None
                for key, end in runs.items() if isinstance(runs, dict) else ():
                    start, _, appid = str(key).partition("-")
                    if start.isdigit() and appid.isdigit() and isinstance(end, (int, float)) and end > int(start):
                        found.setdefault(appid, []).append((float(start), float(end)))
    games = [play_history.merge_spans(spans) for spans in found.values()]
    with _lock:
        _kept = (mark, games)
    return games


def report(folder: Path, settings: Any, now: Optional[float] = None) -> Report:
    opts = options_from(settings)
    return compute(read(folder, opts["cost_parts"]), opts, time.time() if now is None else now)


def document(settings: Any, folder: Path, now: Optional[float] = None) -> Optional[dict]:
    """The ``cost`` block of ``GET /api/v1/details``; ``None`` = switched off."""
    opts = options_from(settings)
    if not opts["cost_on"]:
        return None
    r = report(folder, opts, now)
    return {"currency": opts["cost_currency"], "main": opts["cost_main"], "typical": r.typical, "since": int(r.since or 0),
            "watts": opts["cost_watts"], "price": opts["cost_price"],
            "extra_watts": opts["cost_extra_watts"] if opts["cost_anyway"] != NEVER else None,
            "around": round(r.around, 2), "per_thousand": None if r.per_thousand is None else round(r.per_thousand, 4),
            "periods": {key: {"cost": round(p.cost, 4), "kwh": round(p.kwh, 4), "seconds": round(p.seconds), "game_seconds": round(p.games)}
                        for key, p in r.periods.items()}}
