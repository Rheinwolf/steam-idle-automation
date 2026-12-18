"""Search box per table column ("column filter").

Same rules in both programs (Dart twin: ``flutter_preview/lib/core/column_filter.dart``):

* plain text      – the cell contains it, upper/lower case ignored: ``portal``
* several words   – the cell contains every word, in any order: ``half life``
* ``!text``       – the cell does NOT contain it: ``!demo``, ``portal !demo``
* ``>5`` ``<5`` ``>=5`` ``<=5`` ``=5`` – compares the first number in the cell,
  so ``>20`` on "21.5 h / 26 h" matches and ``<50`` on "45 %" matches
* ``5..10``       – first number from 5 to 10
* ``a | b``       – either one matches: ``läuft | wartet``

A row is shown when every filled-in column box matches.
"""

from __future__ import annotations

import re
from typing import Mapping, Optional

_NUMBER = re.compile(r"-?\d+(?:[.,]\d+)?")
_COMPARE = re.compile(r"^(>=|<=|>|<|=)\s*(-?\d+(?:[.,]\d+)?)$")
_RANGE = re.compile(r"^(-?\d+(?:[.,]\d+)?)\s*\.\.\s*(-?\d+(?:[.,]\d+)?)$")


def _num(text: str) -> float:
    return float(text.replace(",", "."))


def first_number(value: str) -> Optional[float]:
    """First number in a cell ("1,234" counts as 1234 when it is a thousands group)."""
    compact = re.sub(r"(?<=\d)[,  ](?=\d{3}\b)", "", value)
    match = _NUMBER.search(compact)
    return _num(match.group(0)) if match else None


def _match_one(query: str, value: str) -> bool:
    q = query.strip()
    if not q:
        return True
    cmp = _COMPARE.match(q)
    if cmp:
        n = first_number(value)
        if n is None:
            return False
        target = _num(cmp.group(2))
        op = cmp.group(1)
        return {
            ">": n > target, "<": n < target, ">=": n >= target,
            "<=": n <= target, "=": n == target,
        }[op]
    rng = _RANGE.match(q)
    if rng:
        n = first_number(value)
        lo, hi = sorted((_num(rng.group(1)), _num(rng.group(2))))
        return n is not None and lo <= n <= hi
    if q.startswith("!") and len(q) > 1 and (_COMPARE.match(q[1:].strip()) or _RANGE.match(q[1:].strip())):
        return not _match_one(q[1:], value)
    hay = value.casefold()
    for word in q.casefold().split():
        if word.startswith("!") and len(word) > 1:
            if word[1:] in hay:
                return False
        elif word not in hay:
            return False
    return True


def cell_matches(query: str, value: object) -> bool:
    """True when ``value`` (any cell, turned into text) fits ``query``."""
    text = "" if value is None else str(value)
    parts = [p for p in query.split("|")]
    if len(parts) > 1:
        return any(_match_one(p, text) for p in parts if p.strip()) or not any(p.strip() for p in parts)
    return _match_one(query, text)


def row_matches(queries: Mapping[str, str], values: Mapping[str, object]) -> bool:
    """True when every non-empty query matches its column's value."""
    for col, query in queries.items():
        if query and query.strip() and not cell_matches(query, values.get(col, "")):
            return False
    return True


def active(queries: Mapping[str, str]) -> bool:
    return any(q and q.strip() for q in queries.values())
