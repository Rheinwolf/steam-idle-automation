"""Remaining time of the overview in words: one mode, and all modes side by side. No window needed."""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Callable, Optional

from .eta import (CONF_EXACT, CONF_LEARNING, CONF_PRECISE, CONF_ROUGH, EtaEstimate, FreeInflow, FreeLoad, ModeLoad,
                  TotalEstimate, estimate_total_eta, format_eta_duration, format_eta_finish)
from .free_claimer import format_clock

Tr = Callable[..., str]


@dataclass(frozen=True)
class EtaText:
    value: str = "–"
    sub: str = ""
    why: str = ""           # every step of the estimate, for the tooltip


def _rhythm(t: Tr, est: EtaEstimate) -> list[str]:
    def dur(seconds: float) -> str:
        return format_eta_duration(t, seconds)
    lines = [t("eta_tip_rhythm", pct=f"{est.uptime * 100:.0f}", dur=dur(est.remaining_seconds))
             if est.uptime is not None else t("eta_tip_no_rhythm")]
    if est.low_seconds is not None and est.high_seconds is not None:
        lines.append(t("eta_tip_range", low=dur(est.low_seconds), high=dur(est.high_seconds)))
    if est.inflow_seconds is not None:
        lines.append(t("eta_tip_inflow", dur=dur(est.inflow_seconds)))
    return lines


def mode_text(t: Tr, est: EtaEstimate, achievements: bool) -> EtaText:
    if est.endless:
        value, sub = t("endless_label"), t("eta_endless_sub")
    elif est.done:
        value, sub = t("eta_done"), ""
    elif est.finish_ts is None:
        return EtaText()
    else:
        value = ("" if est.confidence == CONF_EXACT else "~") + format_eta_duration(t, est.remaining_seconds)
        sub = t("eta_finish_at", when=format_eta_finish(t, est.finish_ts))
    if est.inflow_seconds is not None:
        sub += ("\n" if sub else "") + t("eta_sub_inflow", dur=format_eta_duration(t, est.inflow_seconds))
    lines = []
    if est.stages:
        if achievements:
            lines.append(t("eta_tip_ach_model", per_game=f"{est.stages['per_game']:.1f}",
                           per_ach=f"{est.stages['per_ach']:.2f}"))
        lines.append(t("eta_tip_slots", games=f"{est.stages['games']:,}", slots=est.stages["slots"]))
    if est.work_seconds is not None:
        lines.append(t("eta_tip_work", dur=format_eta_duration(t, est.work_seconds)))
    if not est.done and not est.endless:
        lines += _rhythm(t, est)
    title = t("eta_tip_title_ach" if achievements else "eta_tip_title_pt")
    return EtaText(value, sub, "\n".join([title, *lines]) if lines else "")


def phone_text(t: Tr, est: EtaEstimate) -> tuple[str, str]:
    """Value and line below for the phones: only the games of today, see :func:`phone_all` for the others."""
    if est.endless:
        return t("endless_label"), t("eta_endless_sub")
    if est.done or (est.inflow_seconds is not None and not est.stages):     # nothing left but what is still to come
        return t("eta_done"), ""
    if est.finish_ts is None:
        return "–", ""
    value = ("" if est.confidence == CONF_EXACT else "~") + format_eta_duration(t, est.remaining_seconds)
    return value, t("eta_finish_at", when=format_eta_finish(t, est.finish_ts))


def phone_all(t: Tr, est: EtaEstimate, inflow: Optional[FreeInflow], done: int, total: int) -> dict:
    """v3.7.2: the same with everything Free Packages still brings; empty texts when nothing is to come.

    A package counts as one game, as in the estimate itself."""
    if est.inflow_seconds is None or inflow is None:
        return {"eta_all": "", "eta_all_sub": "", "coming": 0, "progress_all": 0.0}
    coming = round(inflow.count)
    return {"eta_all": "~" + format_eta_duration(t, est.inflow_seconds),
            "eta_all_sub": t("eta_finish_at", when=format_eta_finish(t, time.time() + est.inflow_seconds)),
            "coming": coming, "progress_all": round(done / max(1, total + coming), 4)}


def standby_text(t: Tr, loading: bool, seconds: Optional[float]) -> EtaText:
    """Everything is done. ``seconds``: until the next look for new games, ``None`` = never on its own."""
    if loading:
        sub = t("standby_checking_now")
    elif seconds is None:
        sub = t("standby_manual_hint")
    else:
        sub = t("standby_next_check", clock=format_clock(seconds))
    return EtaText(t("standby_eta_value"), sub)


def inflow_of(est: Optional[EtaEstimate], ach_share: float, average: float) -> Optional[FreeInflow]:
    """Games that running Free Packages will still add."""
    if est is None or est.done or not est.stages:
        return None
    claims, rate = float(est.stages.get("claims", 0.0)), float(est.rate_per_hour or 0.0)
    if claims < 1 or rate <= 0:
        return None
    return FreeInflow(count=claims, rate_per_hour=rate, ach_share=ach_share, avg_achievements=average)


def ach_confidence(games_done: int) -> str:
    return CONF_PRECISE if games_done >= 8 else CONF_LEARNING if games_done >= 2 else CONF_ROUGH


def total_text(t: Tr, stats: Any, free: Optional[FreeLoad], ach: Optional[ModeLoad], pt: Optional[ModeLoad], pool: int,
               running: bool, free_conf: Optional[str] = None) -> EtaText:
    est = estimate_total_eta(free, ach, pt, stats, pool=pool, running_now=running, free_confidence=free_conf,
                             ach_confidence=ach_confidence(stats.ach_games_done) if ach is not None else None)
    why = _total_why(t, est, free, ach, pt, running)
    if not est.modes:
        return EtaText("–", t("total_eta_none_sub"))
    if est.endless:
        rest = max(est.stage_end.values()) if est.stage_end else 0.0
        return EtaText(t("endless_label"), t("total_eta_endless_sub", dur=format_eta_duration(t, rest)), why)
    if est.done:
        return EtaText(t("eta_done"), "", why)
    return EtaText(("" if est.confidence == CONF_EXACT else "~") + format_eta_duration(t, est.remaining_seconds),
                   t("total_eta_sub", when=format_eta_finish(t, est.finish_ts),
                     mode=t("total_mode_" + (est.bottleneck or est.modes[-1]))), why)


def _total_why(t: Tr, est: TotalEstimate, free: Optional[FreeLoad], ach: Optional[ModeLoad], pt: Optional[ModeLoad],
               running: bool) -> str:
    if not est.modes:
        return ""

    def dur(seconds: float) -> str:
        return format_eta_duration(t, seconds)

    lines = [t("total_tip_title"), t("total_tip_running" if running else "total_tip_preview",
                                     modes=", ".join(t("total_mode_" + m) for m in est.modes))]
    ends, jobs = est.stage_end, est.stage_jobs
    if free is not None and "free" in ends:
        lines.append(t("total_tip_free", claims=f"{round(free.claims):,}", rate=f"{free.rate_per_hour:.1f}",
                       dur=dur(ends["free"])))
    if ach is not None and "achievements" in ends:
        now, new = jobs.get("achievements", (0, 0))
        lines.append(t("total_tip_ach", now=f"{now:,}", new=f"{round(new):,}", slots=ach.slots,
                       dur=dur(ends["achievements"])))
    if pt is not None and pt.endless:
        lines.append(t("total_tip_pt_endless"))
    elif pt is not None and "playtime" in ends:
        now, new = jobs.get("playtime", (0, 0))
        lines.append(t("total_tip_pt", now=f"{now:,}", new=f"{round(new):,}", hours=f"{pt.per_new / 3600.0:.1f}",
                       slots=pt.slots, dur=dur(ends["playtime"])))
    if ach is not None and pt is not None:
        lines.append(t("total_tip_pool", pool=est.pool))
    if est.bottleneck and len(ends) > 1:
        lines.append(t("total_tip_bottleneck", mode=t("total_mode_" + est.bottleneck)))
    if est.done or est.endless:
        return "\n".join(lines)
    lines.append(t("total_tip_work", dur=dur(est.work_seconds)))
    lines.append(t("total_tip_rhythm", pct=f"{est.uptime * 100:.0f}", dur=dur(est.remaining_seconds))
                 if est.uptime is not None else t("total_tip_no_rhythm"))
    low, high = est.low_seconds, est.high_seconds
    if low is not None and high is not None and high - low > max(60.0, 0.01 * est.remaining_seconds):
        lines.append(t("total_tip_range", low=dur(low), high=dur(high)))
    return "\n".join(lines)
