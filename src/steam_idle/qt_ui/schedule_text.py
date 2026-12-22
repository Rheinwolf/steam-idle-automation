"""Schedule rules in words (no Qt): "is allowed now, until tomorrow 08:00"."""
from __future__ import annotations

import datetime as _dt
from typing import Callable, Optional

from .. import schedule
from ..config import Settings


def when(t: Callable[..., str], moment: Optional[_dt.datetime], now: _dt.datetime) -> str:
    if moment is None:
        return t("schedule_no_change")
    clock = moment.strftime("%H:%M")
    days = (moment.date() - now.date()).days
    if days in (0, 1):
        return t("schedule_tomorrow" if days else "schedule_today", time=clock)
    return f"{t('schedule_days_short').split(',')[moment.weekday()]} {moment.strftime('%d.%m.')} {clock}"


def describe(t: Callable[..., str], rule: dict) -> str:
    texts = {k: t("schedule_" + k) for k in ("every_day", "no_days", "whole_day", "no_modes")}
    texts["parallel"] = t("schedule_rule_parallel", n="{n}")
    return schedule.describe_rule(rule, t("schedule_days_short").split(","),
                                  {m: t("schedule_mode_" + m) for m in schedule.MODES}, texts)


def status(t: Callable[..., str], s: Settings, now: Optional[_dt.datetime] = None) -> str:
    """What the schedule says right now, one line per function."""
    now = now or _dt.datetime.now()
    rules = schedule.normalize_rules(s.schedule_rules)
    if not s.schedule_enabled:
        return t("schedule_state_off")
    if not rules:
        return t("schedule_state_norules")
    lines = []
    for mode in schedule.MODES:
        name = t("schedule_mode_" + mode)
        if not schedule.has_rules(rules, mode):
            lines.append(t("schedule_state_free", mode=name))
            continue
        allowed = schedule.is_allowed(rules, mode, now)
        line = t("schedule_state_allowed" if allowed else "schedule_state_blocked", mode=name,
                 when=when(t, schedule.next_change(rules, mode, now), now))
        cap = schedule.parallel_limit(rules, mode, now) if mode in ("playtime", "achievements") else 0
        if allowed and cap and s.schedule_apply_parallel:
            line += " · " + t("schedule_rule_parallel", n=cap)
        lines.append(line)
    return "\n".join(lines)
