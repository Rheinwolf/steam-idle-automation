"""Idle schedules (v3.8.1): when each function may run.

A schedule is a list of *rules*. Every rule names the functions it is for
(Playtime, Achievements, card farming, Free Packages), the weekdays, a time
window and whether that window **allows** or **blocks** them. A rule can be
limited to a date range ("only until Tuesday 20:00") and can lower the number
of games idled at the same time while it is active.

How a function's state is decided at a moment ``now``:

1. Only rules that are switched on, name the function and whose date range
   contains ``now`` count.
2. If a *block* rule covers ``now``, the function must not run.
3. If there is at least one *allow* rule, the function may only run while one
   of them covers ``now``. Without allow rules it may always run.

A window whose end is earlier than its start runs over midnight (22:00–06:00)
and belongs to the weekday it starts on. Start = end means the whole day.

Per function the settings say what happens outside the allowed time
(``pause`` = workers stop and continue later, ``stop`` = the mode is stopped,
``ignore`` = the schedule only reports) and whether the function is started by
itself when its time begins. The Flutter app has the same logic in
``flutter_preview/lib/core/schedule.dart``; both read the same config keys.
"""
from __future__ import annotations

import datetime as _dt
import re
from typing import Iterable, Optional

MODES = ("playtime", "achievements", "cards", "free")
ACTIONS = ("allow", "block")
OUTSIDE = ("pause", "stop", "ignore")
# Free Packages cannot be paused half-way through a claim: "pause" means "stop" there.
PAUSABLE = ("playtime", "achievements", "cards")
WEEKDAYS = (0, 1, 2, 3, 4, 5, 6)  # Monday = 0 … Sunday = 6, like datetime.weekday()
MAX_RULES = 50
CHECK_SECONDS = 15

_TIME = re.compile(r"^\s*(\d{1,2})(?::(\d{2}))?\s*$")
_DATE = re.compile(r"^\s*(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{1,2}):(\d{2}))?\s*$")

PRESETS = {
    # name -> rule template (without "name"; the caller adds a translated one)
    "nights": {"action": "allow", "days": list(WEEKDAYS), "start": "22:00", "end": "08:00"},
    "workdays_daytime": {"action": "allow", "days": [0, 1, 2, 3, 4], "start": "08:00", "end": "17:00"},
    "weekend": {"action": "allow", "days": [5, 6], "start": "00:00", "end": "00:00"},
    "evening_block": {"action": "block", "days": list(WEEKDAYS), "start": "18:00", "end": "23:00"},
}


def parse_time(text: object, default: str = "00:00") -> str:
    """'7' -> '07:00', '22:30' -> '22:30'; anything invalid -> ``default``."""
    m = _TIME.match(str(text or ""))
    if not m:
        return default
    h, mi = int(m.group(1)), int(m.group(2) or 0)
    if h == 24 and mi == 0:
        return "24:00"
    if not (0 <= h <= 23 and 0 <= mi <= 59):
        return default
    return f"{h:02d}:{mi:02d}"


def _minutes(hhmm: str) -> int:
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def parse_date(text: object, end_of_day: bool = False) -> Optional[_dt.datetime]:
    """'2026-12-22' or '2026-12-22 20:00' -> datetime; '' or invalid -> None."""
    m = _DATE.match(str(text or ""))
    if not m:
        return None
    try:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if m.group(4) is not None:
            return _dt.datetime(y, mo, d, int(m.group(4)), int(m.group(5)))
        if end_of_day:
            return _dt.datetime(y, mo, d) + _dt.timedelta(days=1)
        return _dt.datetime(y, mo, d)
    except ValueError:
        return None


def _clean_date(text: object) -> str:
    m = _DATE.match(str(text or ""))
    if not m or parse_date(text) is None:
        return ""
    base = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    if m.group(4) is not None:
        base += f" {int(m.group(4)):02d}:{m.group(5)}"
    return base


def normalize_rule(raw: object) -> Optional[dict]:
    """A clean rule dict, or None for something that is not a rule at all."""
    if not isinstance(raw, dict):
        return None
    days = raw.get("days", list(WEEKDAYS))
    if not isinstance(days, (list, tuple)):
        days = list(WEEKDAYS)
    clean_days = sorted({int(d) for d in days if isinstance(d, (int, float)) and int(d) in WEEKDAYS})
    modes = raw.get("modes", list(MODES))
    if not isinstance(modes, (list, tuple)):
        modes = list(MODES)
    clean_modes = [m for m in MODES if m in modes]
    try:
        parallel = max(0, min(int(raw.get("max_parallel", 0) or 0), 32))
    except (TypeError, ValueError):
        parallel = 0
    action = raw.get("action", "allow")
    return {
        "name": str(raw.get("name", "") or "").strip()[:60],
        "enabled": raw.get("enabled", True) is not False,
        "action": action if action in ACTIONS else "allow",
        "days": clean_days,
        "start": parse_time(raw.get("start"), "00:00"),
        "end": parse_time(raw.get("end"), "00:00"),
        "modes": clean_modes,
        "date_from": _clean_date(raw.get("date_from")),
        "date_until": _clean_date(raw.get("date_until")),
        "max_parallel": parallel,
    }


def normalize_rules(raw: object) -> list[dict]:
    if not isinstance(raw, list):
        return []
    out = []
    for item in raw:
        rule = normalize_rule(item)
        if rule is not None:
            out.append(rule)
        if len(out) >= MAX_RULES:
            break
    return out


def default_mode_options() -> dict:
    return {m: {"outside": "pause" if m in PAUSABLE else "stop", "auto_start": False} for m in MODES}


def normalize_mode_options(raw: object) -> dict:
    out = default_mode_options()
    if not isinstance(raw, dict):
        return out
    for mode in MODES:
        item = raw.get(mode)
        if not isinstance(item, dict):
            continue
        outside = item.get("outside")
        if outside in OUTSIDE:
            out[mode]["outside"] = "stop" if (outside == "pause" and mode not in PAUSABLE) else outside
        out[mode]["auto_start"] = item.get("auto_start") is True
    return out


# -- evaluation ---------------------------------------------------------------
def _date_ok(rule: dict, now: _dt.datetime) -> bool:
    start = parse_date(rule.get("date_from"))
    until = parse_date(rule.get("date_until"), end_of_day=True)
    if start is not None and now < start:
        return False
    if until is not None and now >= until:
        return False
    return True


def window_covers(rule: dict, now: _dt.datetime) -> bool:
    """True when the rule's weekday/time window contains ``now`` (dates not checked)."""
    days = rule.get("days") or []
    if not days:
        return False
    start, end = _minutes(rule["start"]), _minutes(rule["end"])
    minute = now.hour * 60 + now.minute
    today = now.weekday()
    yesterday = (today - 1) % 7
    if start == end or (start == 0 and end == 24 * 60):  # whole day
        return today in days
    if start < end:
        return today in days and start <= minute < end
    # over midnight: the evening part belongs to today, the morning part to yesterday
    if minute >= start:
        return today in days
    return minute < end and yesterday in days


def active_rules(rules: Iterable[dict], mode: str, now: _dt.datetime) -> list[dict]:
    """Rules that count for ``mode`` right now (on, for this mode, inside their dates)."""
    return [r for r in rules if r.get("enabled", True) and mode in (r.get("modes") or []) and _date_ok(r, now)]


def is_allowed(rules: Iterable[dict], mode: str, now: _dt.datetime) -> bool:
    counting = active_rules(rules, mode, now)
    if any(r["action"] == "block" and window_covers(r, now) for r in counting):
        return False
    allows = [r for r in counting if r["action"] == "allow"]
    if not allows:
        return True
    return any(window_covers(r, now) for r in allows)


def has_rules(rules: Iterable[dict], mode: str) -> bool:
    return any(r.get("enabled", True) and mode in (r.get("modes") or []) for r in rules)


def parallel_limit(rules: Iterable[dict], mode: str, now: _dt.datetime) -> int:
    """Smallest 'games at the same time' of the allow rules covering now; 0 = no limit."""
    limits = [r["max_parallel"] for r in active_rules(rules, mode, now)
              if r["action"] == "allow" and r.get("max_parallel", 0) > 0 and window_covers(r, now)]
    return min(limits) if limits else 0


def matching_rule(rules: Iterable[dict], mode: str, now: _dt.datetime) -> Optional[dict]:
    """The rule that decides right now (a covering block rule first, then an allow rule)."""
    counting = [r for r in active_rules(rules, mode, now) if window_covers(r, now)]
    for r in counting:
        if r["action"] == "block":
            return r
    return counting[0] if counting else None


def _candidates(rules: Iterable[dict], now: _dt.datetime, days: int) -> list[_dt.datetime]:
    base = now.replace(hour=0, minute=0, second=0, microsecond=0)
    times: set[_dt.datetime] = set()
    for r in rules:
        for key, eod in (("date_from", False), ("date_until", True)):
            d = parse_date(r.get(key), end_of_day=eod)
            if d is not None:
                times.add(d)
        for offset in range(-1, days + 1):
            day = base + _dt.timedelta(days=offset)
            times.add(day)  # midnight (whole-day rules)
            for key in ("start", "end"):
                m = _minutes(r[key])
                times.add(day + _dt.timedelta(minutes=m))
    return sorted(t for t in times if t > now)


def next_change(rules: list[dict], mode: str, now: _dt.datetime, days: int = 8) -> Optional[_dt.datetime]:
    """When ``is_allowed`` for ``mode`` flips next (within ``days``), or None."""
    now = now.replace(second=0, microsecond=0)
    current = is_allowed(rules, mode, now)
    for moment in _candidates(rules, now, days):
        if is_allowed(rules, mode, moment) != current:
            return moment
    return None


def describe_rule(rule: dict, day_names: list[str], mode_names: dict, texts: dict) -> str:
    """One line for the rule list, e.g. 'Mon–Fri 22:00–08:00 · Playtime, Achievements'."""
    days = rule.get("days") or []
    if len(days) == 7:
        day_text = texts.get("every_day", "every day")
    elif not days:
        day_text = texts.get("no_days", "no day")
    else:
        day_text = _day_ranges(days, day_names)
    if rule["start"] == rule["end"]:
        time_text = texts.get("whole_day", "whole day")
    else:
        time_text = f"{rule['start']}–{rule['end']}"
    modes = ", ".join(mode_names.get(m, m) for m in rule.get("modes") or []) or texts.get("no_modes", "—")
    parts = [day_text, time_text, modes]
    if rule.get("date_from") or rule.get("date_until"):
        parts.append(f"{rule.get('date_from') or '…'} → {rule.get('date_until') or '…'}")
    if rule.get("max_parallel"):
        parts.append(texts.get("parallel", "max {n}").format(n=rule["max_parallel"]))
    return " · ".join(parts)


def _day_ranges(days: list[int], names: list[str]) -> str:
    days = sorted(days)
    groups: list[list[int]] = []
    for d in days:
        if groups and d == groups[-1][-1] + 1:
            groups[-1].append(d)
        else:
            groups.append([d])
    out = []
    for g in groups:
        if len(g) >= 3:
            out.append(f"{names[g[0]]}–{names[g[-1]]}")
        else:
            out.extend(names[d] for d in g)
    return ", ".join(out)


class ScheduleWatcher:
    """Remembers each function's last state and reports what changed.

    ``check(now)`` returns ``[(mode, "allowed"|"blocked"), ...]`` for every
    function whose state differs from the previous check (the first check
    reports nothing but sets the baseline, unless ``report_start`` is True).
    """

    def __init__(self) -> None:
        self.state: dict[str, bool] = {}

    def check(self, rules: list[dict], now: _dt.datetime, report_start: bool = False) -> list[tuple[str, str]]:
        changes = []
        for mode in MODES:
            allowed = is_allowed(rules, mode, now)
            before = self.state.get(mode)
            self.state[mode] = allowed
            if before is None and not report_start:
                continue
            if before != allowed:
                changes.append((mode, "allowed" if allowed else "blocked"))
        return changes

    def reset(self) -> None:
        self.state.clear()
