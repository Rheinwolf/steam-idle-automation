"""One button for everything (v4.4.0): what "Stop everything" ends and how long automatic starts rest.

Plain logic without a window, shared by both windows. The Flutter app follows the same rules
(``flutter_preview/lib/core/stop_all.dart``); both are checked against ``tests/fixtures/shared/stop_all.json``.
"""
from __future__ import annotations

import math
from typing import Any, Iterable, Optional

# what can run at the same time; the first four carry the names of :mod:`schedule`
PARTS = ("playtime", "achievements", "free", "cards", "tools", "events", "pictures", "scans")
BUTTONS = ("both", "stop", "quit", "none")
ASKS = ("never", "running", "always")
HOLDS = ("manual", "minutes", "none")

DEFAULTS: dict[str, Any] = {
    "stop_all_buttons": "both",
    "stop_all_ask": "never",
    "stop_all_parts": list(PARTS),
    "stop_all_hold": "manual",          # automatic starts rest until something is started by hand
    "stop_all_hold_minutes": 60,
    "stop_quit_ask": "never",
    "stop_quit_wait_seconds": 15,
    "stop_quit_resume": True,           # like closing the window: the next autostart carries on
    "stop_quit_server": True,
}
CHOICES = {"stop_all_buttons": BUTTONS, "stop_all_ask": ASKS, "stop_quit_ask": ASKS, "stop_all_hold": HOLDS}
LIMITS = {"stop_all_hold_minutes": (1, 10_080), "stop_quit_wait_seconds": (2, 120)}


def normalize_options(values: dict) -> dict[str, Any]:
    """Every option with a valid value; unknown or broken ones fall back to the default."""
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        raw = values.get(key, default)
        if isinstance(default, bool):
            out[key] = raw if isinstance(raw, bool) else default
        elif key in CHOICES:
            out[key] = raw if raw in CHOICES[key] else default
        elif isinstance(default, list):
            out[key] = [p for p in PARTS if p in raw] if isinstance(raw, (list, tuple, set)) else list(default)
        else:
            try:
                number = float(raw)
                low, high = LIMITS[key]
                out[key] = int(max(low, min(number, high))) if math.isfinite(number) else default
            except (TypeError, ValueError):
                out[key] = default
    return out


def options_from(settings: object) -> dict[str, Any]:
    """The options of a Settings object (or a dict)."""
    if isinstance(settings, dict):
        return normalize_options(settings)
    return normalize_options({k: getattr(settings, k) for k in DEFAULTS if hasattr(settings, k)})


def must_ask(when: str, running: bool) -> bool:
    return when == "always" or (when == "running" and running)


class Hold:
    """After "Stop everything" schedules and watchers must not start the same work again a second later."""

    def __init__(self) -> None:
        self.parts: frozenset[str] = frozenset()
        self.until = 0.0            # math.inf: until somebody starts something

    @property
    def active(self) -> bool:
        return bool(self.parts)

    def begin(self, parts: Iterable[str], opts: dict[str, Any], now: float) -> None:
        if opts["stop_all_hold"] == "none":
            self.release()
            return
        self.parts = frozenset(parts)
        self.until = math.inf if opts["stop_all_hold"] == "manual" else now + opts["stop_all_hold_minutes"] * 60.0

    def blocks(self, part: str) -> bool:
        return part in self.parts

    def release(self) -> bool:
        """True: there was something to release."""
        was, self.parts, self.until = self.active, frozenset(), 0.0
        return was

    def by_hand(self, part: str) -> bool:
        """The user starts ``part``: automatic starts are welcome again."""
        return self.blocks(part) and self.release()

    def over(self, now: float) -> bool:
        """Once, when the chosen minutes are over."""
        return self.active and now >= self.until and self.release()

    # -- a change of version must not wake up what the user has just stopped ------------------------
    def note(self, now: float) -> Optional[dict[str, Any]]:
        if not self.active:
            return None
        return {"parts": sorted(self.parts), "seconds": -1 if math.isinf(self.until) else max(0.0, self.until - now)}

    def restore(self, note: object, now: float) -> bool:
        if not isinstance(note, dict) or not isinstance(note.get("parts"), list):
            return False
        try:
            seconds = float(note.get("seconds"))    # type: ignore[arg-type]
        except (TypeError, ValueError):
            return False
        if not math.isfinite(seconds):
            return False
        self.parts = frozenset(p for p in PARTS if p in note["parts"])
        self.until = math.inf if seconds < 0 else now + seconds
        return self.active
