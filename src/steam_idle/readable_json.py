"""JSON that a person can read in Notepad: one entry per line instead of one endless line.

Containers that only hold plain values (``[appid, subid, "name"]``, ``{"ok": true, …}``)
stay on one line, everything else is indented. So a cache with 66,000 Store items becomes
66,000 short lines – still fast to write and to load, and still normal JSON for both apps.
The Flutter app writes the same layout (``lib/core/readable_json.dart``).

v3.6.0: every object is written with its keys in reading order, A to Z and 0 to infinity
(numbers by value, so ``"9"`` comes before ``"10"`` and ``"app:372000"`` before
``"app:1691280"``). New entries land in their place instead of at the end. Lists keep their
order, because there it can mean something (rule priority, search order, a timeline);
ID lists that are really sets are sorted where they are saved.
"""

from __future__ import annotations

import json
import re
from typing import Any

_RUNS = re.compile(r"(\d+)")


def natural_key(key: Any) -> tuple:
    """Sort key "A to Z, 0 to infinity": digit runs by value, text case-insensitive.

    Digit runs sort before text runs. Same rule as ``naturalCompare`` in the Flutter app.
    """
    text = str(key)
    parts: list[tuple] = []
    for i, run in enumerate(_RUNS.split(text)):
        if not run:
            continue
        if i % 2:  # digit run: compare by value (length of the number without leading zeros first)
            digits = run.lstrip("0") or "0"
            parts.append((0, len(digits), digits, ""))
        else:
            parts.append((1, 0, "", run.lower()))
    return (tuple(parts), text)


def sorted_for_people(value: Any) -> Any:
    """A copy of ``value`` with every object's keys in :func:`natural_key` order (lists keep theirs)."""
    if isinstance(value, dict):
        return {k: sorted_for_people(value[k]) for k in sorted(value, key=natural_key)}
    if isinstance(value, (list, tuple)):
        return [sorted_for_people(v) for v in value]
    return value


def _is_flat(value: Any) -> bool:
    if isinstance(value, dict):
        return all(not isinstance(v, (dict, list)) for v in value.values())
    if isinstance(value, list):
        return all(not isinstance(v, (dict, list)) for v in value)
    return True


def _one_line(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(", ", ": "))


def dumps_readable(value: Any, indent: str = "  ") -> str:
    """``value`` as JSON text, keys sorted, one entry per line (see module doc). Ends with a newline."""
    value = sorted_for_people(value)
    parts: list[str] = []

    def write(v: Any, level: int) -> None:
        if _is_flat(v) or not v:
            parts.append(_one_line(v))
            return
        pad, inner = indent * level, indent * (level + 1)
        if isinstance(v, dict):
            parts.append("{\n")
            for i, (k, item) in enumerate(v.items()):
                parts.append(f"{inner}{json.dumps(str(k), ensure_ascii=False)}: ")
                write(item, level + 1)
                parts.append(",\n" if i < len(v) - 1 else "\n")
            parts.append(pad + "}")
        else:
            parts.append("[\n")
            for i, item in enumerate(v):
                parts.append(inner)
                write(item, level + 1)
                parts.append(",\n" if i < len(v) - 1 else "\n")
            parts.append(pad + "]")

    write(value, 0)
    parts.append("\n")
    return "".join(parts)
