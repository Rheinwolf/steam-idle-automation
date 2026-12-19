"""JSON that a person can read in Notepad: one entry per line instead of one endless line.

Containers that only hold plain values (``[appid, subid, "name"]``, ``{"ok": true, …}``)
stay on one line, everything else is indented. So a cache with 66,000 Store items becomes
66,000 short lines – still fast to write and to load, and still normal JSON for both apps.
The Flutter app writes the same layout (``lib/core/readable_json.dart``).
"""

from __future__ import annotations

import json
from typing import Any


def _is_flat(value: Any) -> bool:
    if isinstance(value, dict):
        return all(not isinstance(v, (dict, list)) for v in value.values())
    if isinstance(value, list):
        return all(not isinstance(v, (dict, list)) for v in value)
    return True


def _one_line(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(", ", ": "))


def dumps_readable(value: Any, indent: str = "  ") -> str:
    """``value`` as JSON text, one entry per line (see module doc). Ends with a newline."""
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
