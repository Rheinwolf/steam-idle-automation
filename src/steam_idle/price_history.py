"""What things on the Steam market used to cost (v4.7.6), kept in ``steam_cache.db``.

Steam names the median price and the pieces sold for every day since an item exists, and for every hour of
the last month. A day is one entry here; an item with ten years of sales takes about 30 KB.

Document ``price_history`` with three maps:

* ``items``  ``"3|440-Heavy (Trading Card)"`` (currency and :func:`market.market_key`) -> time and the days,
* ``short``  the same for the currency that was asked for -> time, last price, how it changed and the currency
  Steam answered in, small enough to lie in memory,
* ``worth``  ``"SteamID|currency|day"`` -> what the own inventory was worth that day.
"""
from __future__ import annotations

import json
import sqlite3
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Optional

from . import cache_store, market as mk
from .debug_log import dlog_warn

DOC = "price_history"
CACHE_FILE = DOC + ".json"
ITEMS, SHORT, WORTH = "items", "short", "worth"
DAY = 86400
SPANS = (3, 7, 14, 30, 90, 180, 365, 0)            # days a chart shows, 0 = everything

Days = tuple[tuple[int, int, int], ...]     # day since 1970, price in hundredths, pieces sold


@dataclass(frozen=True)
class History:
    currency: int = 0
    days: Days = ()
    time: float = 0.0               # when Steam said so


@dataclass(frozen=True)
class Short:
    time: float = 0.0
    last: Optional[int] = None
    month: Optional[int] = None     # change against a month ago in percent
    year: Optional[int] = None
    currency: int = 0               # of the kept days; without a login Steam only knows US dollars


@dataclass(frozen=True)
class Worth:
    day: int
    value: int                      # after the fees
    pieces: int
    unpriced: int


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


def parse(data: Any, now: float) -> History:
    """Steam's answer; the hours of the last month become days, weighted by the pieces sold."""
    if not isinstance(data, dict):
        return History(time=now)            # never traded
    sums: dict[int, list[float]] = {}
    for point in data.get("prices") or []:
        if not isinstance(point, dict):
            continue
        price, sold = _number(point.get("price_median")), _number(point.get("purchases"))
        day = int(_number(point.get("time")) // DAY)
        if price > 0 and sold > 0 and day > 0:
            line = sums.setdefault(day, [0.0, 0.0])
            line[0] += price * sold
            line[1] += sold
    return History(int(_number(data.get("ecurrency"))),
                   tuple((day, max(1, round(100 * total / sold)), int(sold)) for day, (total, sold) in sorted(sums.items())),
                   now)


def _average(days: Days, first: int, last: int) -> Optional[float]:
    part = [(price, max(1, sold)) for day, price, sold in days if first <= day <= last]
    return sum(p * n for p, n in part) / sum(n for _p, n in part) if part else None


def change(days: Days, back: int, today: int) -> Optional[int]:
    """The last week against the week ``back`` days before, in percent. ``None`` without sales in one of them."""
    new, old = _average(days, today - 6, today), _average(days, today - back - 6, today - back)
    return None if new is None or not old else round(100 * new / old - 100)


def shorten(history: History) -> Short:
    today = int(history.time // DAY)
    return Short(history.time, history.days[-1][1] if history.days else None,
                 change(history.days, 30, today), change(history.days, 365, today), history.currency)


def spread(days: Days, span: int, today: int) -> Days:
    """The days a chart of ``span`` days shows; the last sale before it gives the price at its beginning."""
    if not span:
        return days
    first = today - span
    inside = tuple(d for d in days if d[0] >= first)
    before = [d for d in days if d[0] < first]
    return ((first, before[-1][1], 0), *inside) if before and (not inside or inside[0][0] > first) else inside


# -- rows ----------------------------------------------------------------------------------------
def to_row(history: History, keep_days: int = 0) -> dict[str, Any]:
    """Days as steps from one to the next in one flat list: a third of the room of the full numbers."""
    days, flat, last = history.days, [], 0
    if keep_days:
        days = tuple(d for d in days if d[0] > history.time // DAY - keep_days)
    for day, price, sold in days:
        flat += [day - last, price, sold]
        last = day
    return {"time": int(history.time), "days": flat}


def from_row(currency: int, row: Any) -> Optional[History]:
    flat = row.get("days") if isinstance(row, dict) else None
    if not isinstance(flat, list) or len(flat) % 3 or not all(type(n) is int for n in flat):
        return None
    days, day = [], 0
    for i in range(0, len(flat), 3):
        day += flat[i]
        days.append((day, flat[i + 1], flat[i + 2]))
    return History(currency, tuple(days), _number(row.get("time")))


class Book:
    """The kept histories. Only the short lines are in memory; a whole history is read when it is shown."""

    def __init__(self, folder: Path) -> None:
        self.path = Path(folder) / CACHE_FILE
        self._read()

    def _read(self) -> None:
        self._seen = cache_store.generation(self.path)
        self.short: dict[str, Short] = {}
        self.accounts: dict[str, int] = {}      # Steam ID -> currency of its wallet, for looking without a line
        try:
            accounts = cache_store.load_head(self.path).get("accounts")
            self.accounts = {str(k): int(v) for k, v in (accounts if isinstance(accounts, dict) else {}).items()}
            for key, text in cache_store.iter_map(self.path, SHORT):
                row = json.loads(text)
                if isinstance(row, dict):
                    self.short[key] = Short(_number(row.get("time")), row.get("last"), row.get("month"), row.get("year"),
                                            int(_number(row.get("in"))))
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("market", f"price history not read: {exc}")

    def look(self, key: str, currency: int) -> Optional[Short]:
        if self._seen != cache_store.generation(self.path):     # refreshed or deleted in the cache overview
            self._read()
        return self.short.get(f"{currency}|{key}")

    def young(self, key: str, currency: int, hours: float, now: Optional[float] = None) -> bool:
        found = self.look(key, currency)
        return found is not None and 0 <= (time.time() if now is None else now) - found.time < hours * 3600

    def get(self, key: str, currency: int) -> Optional[History]:
        found = self.look(key, currency)
        if found is None:
            return None
        currency = found.currency or currency
        name = f"{currency}|{key}"
        try:
            return from_row(currency, cache_store.load_entries(self.path, ITEMS, [name]).get(name))
        except (OSError, ValueError, sqlite3.Error):
            return None

    def put(self, key: str, asked: int, history: History, keep_days: int = 0) -> History:
        """``asked``: the currency the program counts in; an item nobody ever sold has none of its own."""
        currency = history.currency or asked
        history = History(currency, history.days, history.time)
        name, short = f"{asked}|{key}", shorten(history)
        self.look(key, asked)                   # never on top of a deleted cache
        self._write({ITEMS: {f"{currency}|{key}": to_row(history, keep_days)}, SHORT: {name: {
            "time": int(short.time), "last": short.last, "month": short.month, "year": short.year, "in": currency}}})
        self.short[name] = short
        return history

    def _write(self, parts: dict[str, dict], head: Optional[dict[str, Any]] = None) -> None:
        cache_store.write_rows(self.path, {ITEMS: {}, SHORT: {}, WORTH: {}, **parts}, head={"version": 1, **(head or {})})

    def note_account(self, steam_id: Any, currency: int) -> None:
        if self.accounts.get(str(steam_id)) != currency:
            self.accounts[str(steam_id)] = currency
            self._write({}, {"accounts": self.accounts})

    # -- what the inventory was worth ------------------------------------------------------------
    def note_worth(self, steam_id: Any, currency: int, value: int, pieces: int, unpriced: int, now: float) -> None:
        day = int((now - time.timezone) // DAY)
        self._write({WORTH: {f"{steam_id}|{currency}|{day}": [value, pieces, unpriced]}})

    def worth(self, steam_id: Any, currency: int) -> list[Worth]:
        start, out = f"{steam_id}|{currency}|", []
        try:
            for key, text in cache_store.iter_map(self.path, WORTH):
                row = json.loads(text)
                if key.startswith(start) and isinstance(row, list) and len(row) == 3:
                    out.append(Worth(int(key[len(start):]), *row))
        except (OSError, ValueError, sqlite3.Error):
            return []
        return sorted(out, key=lambda w: w.day)


def fetch(client: mk.MarketClient, key: str) -> History:
    """One question to Steam. The answer comes in the currency of the wallet, without a login in US dollars."""
    return parse(client.history(key), time.time())


def percent(value: Optional[int]) -> str:
    return "–" if value is None else f"{value:+d} %"


def csv_rows(history: History) -> Iterable[tuple[str, str, str]]:
    for day, price, sold in history.days:
        yield time.strftime("%Y-%m-%d", time.gmtime(day * DAY)), f"{price / 100:.2f}", str(sold)
