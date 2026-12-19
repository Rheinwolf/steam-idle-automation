"""Adaptive ETA estimators with persistent multi-day rhythm tracking for all 3 modes.

Provides immediate rough estimates before or right at the start of a run, then
smoothly refines accuracy via Empirical-Bayes blending as real runtime data is
observed (including Steam's rolling Free Packages activation limit and cooldown rhythm across
hours and days, persisted to ``eta_stats.json`` in the shared data folder).
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Iterable, Optional

from .config import Settings
from .library import Game
from .scheduler import (Snapshot, estimate_remaining, is_endless_mode, run_seconds,
                        select_achievement_games, select_games)

# Keep rolling hourly rhythm buckets for up to 7 days so multi-day runs lock in accurately
FREE_BUCKET_RETENTION_SEC = 7 * 24 * 3600
FREE_STEAM_HOURLY_CAP = 50.0

# Confidence tiers shown subtly alongside ETA
CONF_ROUGH = "rough"
CONF_LEARNING = "learning"
CONF_PRECISE = "precise"
CONF_EXACT = "exact"


@dataclass
class EtaEstimate:
    remaining_seconds: float = 0.0
    finish_ts: Optional[float] = None
    rate_per_hour: Optional[float] = None
    confidence: str = CONF_ROUGH
    endless: bool = False
    done: bool = False


@dataclass
class FreeHourBucket:
    hour_ts: int           # epoch seconds floored to the hour
    active_sec: float = 0.0
    claimed: int = 0
    processed: int = 0     # claimed + skipped (net queue reduction)


@dataclass
class EtaStats:
    """Persistent runtime measurements that make ETAs steadily more accurate."""
    # Playtime calibration: actual elapsed vs planned worker duration
    playtime_planned_sec: float = 0.0
    playtime_actual_sec: float = 0.0
    # Achievements calibration: per-game overhead (excluding configured delay)
    ach_games_done: int = 0
    ach_overhead_sec: float = 0.0
    ach_unlocked_observed: int = 0
    # Free Packages rolling multi-day rhythm buckets
    free_buckets: list[FreeHourBucket] = field(default_factory=list)

    def prune_free_buckets(self, now_ts: Optional[float] = None) -> None:
        now = time.time() if now_ts is None else now_ts
        cutoff = int(now - FREE_BUCKET_RETENTION_SEC)
        self.free_buckets = [b for b in self.free_buckets if b.hour_ts >= cutoff and b.active_sec >= 0]

    def record_playtime_sample(self, planned_sec: float, actual_sec: float) -> None:
        if planned_sec <= 0 or actual_sec <= 0:
            return
        # Cap accumulated weight at ~100 h so recent hardware/Steam behavior stays responsive
        if self.playtime_planned_sec > 360_000:
            self.playtime_planned_sec *= 0.8
            self.playtime_actual_sec *= 0.8
        self.playtime_planned_sec += planned_sec
        self.playtime_actual_sec += actual_sec

    def record_achievement_game(self, actual_sec: float, unlocked_count: int, delay_seconds: float) -> None:
        if actual_sec <= 0:
            return
        expected_delay = max(0, unlocked_count) * max(0.0, delay_seconds)
        overhead = max(2.0, actual_sec - expected_delay)
        # Keep rolling weight bounded (~100 games) so changes adapt smoothly
        if self.ach_games_done >= 100:
            self.ach_games_done = int(self.ach_games_done * 0.8)
            self.ach_overhead_sec *= 0.8
            self.ach_unlocked_observed = int(self.ach_unlocked_observed * 0.8)
        self.ach_games_done += 1
        self.ach_overhead_sec += overhead
        self.ach_unlocked_observed += max(0, unlocked_count)

    def record_free_progress(self, active_sec: float = 0.0, claimed: int = 0,
                             processed: int = 0, now_ts: Optional[float] = None) -> None:
        if active_sec <= 0 and claimed <= 0 and processed <= 0:
            return
        now = time.time() if now_ts is None else now_ts
        hour_ts = int(now // 3600) * 3600
        self.prune_free_buckets(now)
        if self.free_buckets and self.free_buckets[-1].hour_ts == hour_ts:
            bucket = self.free_buckets[-1]
        else:
            bucket = next((b for b in self.free_buckets if b.hour_ts == hour_ts), None)
            if bucket is None:
                bucket = FreeHourBucket(hour_ts=hour_ts)
                self.free_buckets.append(bucket)
                self.free_buckets.sort(key=lambda b: b.hour_ts)
        bucket.active_sec += max(0.0, active_sec)
        bucket.claimed += max(0, claimed)
        bucket.processed += max(0, processed)

    def playtime_overhead_ratio(self) -> float:
        """Blended ratio of actual/planned runtime (prior: 1.0 over 10 min virtual weight)."""
        prior = 600.0
        ratio = (prior * 1.0 + self.playtime_actual_sec) / (prior + self.playtime_planned_sec)
        return max(0.85, min(1.35, ratio))

    def ach_per_game_overhead(self) -> float:
        """Blended per-game Steam init + StoreStats + flush overhead in seconds."""
        prior_games = 3.0
        prior_overhead = 9.0
        return (prior_games * prior_overhead + self.ach_overhead_sec) / (prior_games + self.ach_games_done)

    def free_totals(self, now_ts: Optional[float] = None) -> tuple[float, int, int]:
        self.prune_free_buckets(now_ts)
        active = sum(b.active_sec for b in self.free_buckets)
        claimed = sum(b.claimed for b in self.free_buckets)
        processed = sum(b.processed for b in self.free_buckets)
        return active, claimed, processed


def load_eta_stats(path: Path) -> EtaStats:
    stats = EtaStats()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return stats
    if not isinstance(raw, dict):
        return stats
    try:
        stats.playtime_planned_sec = max(0.0, float(raw.get("playtime_planned_sec", 0.0)))
        stats.playtime_actual_sec = max(0.0, float(raw.get("playtime_actual_sec", 0.0)))
        stats.ach_games_done = max(0, int(raw.get("ach_games_done", 0)))
        stats.ach_overhead_sec = max(0.0, float(raw.get("ach_overhead_sec", 0.0)))
        stats.ach_unlocked_observed = max(0, int(raw.get("ach_unlocked_observed", 0)))
    except (TypeError, ValueError):
        pass
    buckets = []
    for entry in raw.get("free_buckets") or []:
        if not isinstance(entry, dict):
            continue
        try:
            buckets.append(FreeHourBucket(
                hour_ts=int(entry["hour_ts"]),
                active_sec=max(0.0, float(entry.get("active_sec", 0.0))),
                claimed=max(0, int(entry.get("claimed", 0))),
                processed=max(0, int(entry.get("processed", 0))),
            ))
        except (KeyError, TypeError, ValueError):
            continue
    stats.free_buckets = sorted(buckets, key=lambda b: b.hour_ts)
    stats.prune_free_buckets()
    return stats


def save_eta_stats(stats: EtaStats, path: Path) -> None:
    stats.prune_free_buckets()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    payload = {
        "version": 1,
        "playtime_planned_sec": round(stats.playtime_planned_sec, 1),
        "playtime_actual_sec": round(stats.playtime_actual_sec, 1),
        "ach_games_done": stats.ach_games_done,
        "ach_overhead_sec": round(stats.ach_overhead_sec, 2),
        "ach_unlocked_observed": stats.ach_unlocked_observed,
        "free_buckets": [
            {
                "hour_ts": b.hour_ts,
                "active_sec": round(b.active_sec, 1),
                "claimed": b.claimed,
                "processed": b.processed,
            }
            for b in stats.free_buckets
        ],
    }
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# -- mode estimators ---------------------------------------------------------

def estimate_playtime_eta(
    games: Optional[Iterable[Game]],
    done: set[int],
    settings: Settings,
    snapshot: Optional[Snapshot] = None,
    active: bool = False,
    stats: Optional[EtaStats] = None,
    effective_parallel: Optional[int] = None,
    now_ts: Optional[float] = None,
) -> EtaEstimate:
    """ETA for Playtime idling – works both as upfront preview and live while running."""
    now = time.time() if now_ts is None else now_ts
    if (active and snapshot is not None and snapshot.endless) or (not active and is_endless_mode(settings)):
        return EtaEstimate(endless=True, confidence=CONF_EXACT)

    ratio = stats.playtime_overhead_ratio() if stats is not None else 1.0
    slots = max(1, effective_parallel if effective_parallel is not None else settings.max_parallel)

    if active and snapshot is not None:
        running_rem = [j.remaining for j in snapshot.running]
        pending_dur = [run_seconds(g, settings) * ratio for g in snapshot.pending]
        if not running_rem and not pending_dur:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        rem = estimate_remaining(running_rem, pending_dur, slots)
        return EtaEstimate(
            remaining_seconds=rem,
            finish_ts=now + rem,
            confidence=CONF_EXACT,
        )

    if games is None:
        return EtaEstimate()

    sel = select_games(games, done, settings)
    if not sel.todo:
        return EtaEstimate(done=True, confidence=CONF_EXACT)
    pending_dur = [run_seconds(g, settings) * ratio for g in sel.todo]
    rem = estimate_remaining([], pending_dur, slots)
    return EtaEstimate(
        remaining_seconds=rem,
        finish_ts=now + rem,
        confidence=CONF_EXACT,
    )


def estimate_achievement_game_seconds(
    game: Game,
    settings: Settings,
    overhead_sec: float,
    avg_unknown_ach: float,
) -> float:
    """Estimated seconds for one game in Achievements mode."""
    if game.achievements_total is not None and game.achievements_total > 0:
        open_ach = max(0, game.achievements_total - game.achievements_unlocked)
    else:
        open_ach = int(round(avg_unknown_ach))
    planned = min(open_ach, settings.achievements_max) if settings.achievements_max > 0 else open_ach
    sec_per_ach = max(0.05, settings.achievements_delay_seconds + 0.04)
    return max(4.0, overhead_sec + planned * sec_per_ach)


def estimate_achievements_eta(
    games: Optional[Iterable[Game]],
    ach_done: set[int],
    settings: Settings,
    snapshot: Optional[Snapshot] = None,
    active: bool = False,
    stats: Optional[EtaStats] = None,
    effective_parallel: Optional[int] = None,
    now_ts: Optional[float] = None,
) -> EtaEstimate:
    """Adaptive ETA for Achievements mode using known open counts & learned overhead."""
    now = time.time() if now_ts is None else now_ts
    if games is None and not active:
        return EtaEstimate()

    game_list = list(games) if games is not None else []
    known_open = [
        max(1, g.achievements_total - g.achievements_unlocked)
        for g in game_list
        if g.achievements_total is not None and g.achievements_total > g.achievements_unlocked
    ]
    avg_unknown = (sum(known_open) / len(known_open)) if known_open else 12.0
    overhead = stats.ach_per_game_overhead() if stats is not None else 9.0
    slots = max(1, effective_parallel if effective_parallel is not None else settings.achievements_max_parallel)

    if active and snapshot is not None:
        by_id = {g.appid: g for g in game_list}
        running_rem: list[float] = []
        for job in snapshot.running:
            g = by_id.get(job.appid)
            if g is not None:
                est_total = estimate_achievement_game_seconds(g, settings, overhead, avg_unknown)
                running_rem.append(max(2.0, est_total - job.elapsed))
            else:
                running_rem.append(max(2.0, job.remaining))
        pending_dur = [
            estimate_achievement_game_seconds(g, settings, overhead, avg_unknown)
            for g in snapshot.pending
        ]
        total_games = len(running_rem) + len(pending_dur)
        if total_games == 0:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        rem = estimate_remaining(running_rem, pending_dur, slots)
    else:
        sel = select_achievement_games(game_list, ach_done, settings)
        total_games = len(sel.todo)
        if total_games == 0:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        pending_dur = [
            estimate_achievement_game_seconds(g, settings, overhead, avg_unknown)
            for g in sel.todo
        ]
        rem = estimate_remaining([], pending_dur, slots)

    rate_games_h = (total_games / (rem / 3600.0)) if rem > 0 else None
    done_obs = stats.ach_games_done if stats is not None else 0
    if done_obs >= 8:
        conf = CONF_PRECISE
    elif done_obs >= 2:
        conf = CONF_LEARNING
    else:
        conf = CONF_ROUGH

    return EtaEstimate(
        remaining_seconds=rem,
        finish_ts=now + rem,
        rate_per_hour=rate_games_h,
        confidence=conf,
    )


def estimate_free_eta(
    remaining_open: int,
    settings: Settings,
    stats: Optional[EtaStats] = None,
    *,
    session_active_sec: float = 0.0,
    session_claimed: int = 0,
    session_processed: int = 0,
    now_ts: Optional[float] = None,
) -> EtaEstimate:
    """Rhythm-aware Bayesian ETA for Free Packages (adapts across hours & days!).

    * At t=0: gives a realistic rough estimate based on Steam's activation limit
      and enabled pipeline stages.
    * During the first 90-second burst before hitting cooldown: enforces Valve's
      physical 50 claims/hour ceiling so the ETA never wildly underestimates.
    * Over hours & days (persisted in ``eta_stats.json``): smoothly converges to
      the user's exact observed rhythm (e.g. 97 % observed weight after 48 h!).
    """
    now = time.time() if now_ts is None else now_ts
    if remaining_open <= 0:
        return EtaEstimate(done=True, confidence=CONF_EXACT)

    # Prior rate in open-items/hour respecting configured cooldown & pipeline stages
    cooldown_h = max(0.25, settings.free_cooldown_minutes / 60.0)
    window_limit = int(getattr(settings, "free_window_limit", 0) or 0)
    window_minutes = max(1, int(getattr(settings, "free_window_minutes", 60) or 60))
    if window_limit > 0:
        # The app's own activation counter decides the pace (e.g. 30 per 90 min = 20/h).
        hourly_cap = min(FREE_STEAM_HOURLY_CAP, window_limit * 60.0 / window_minutes)
        base_prior = hourly_cap * 0.92
    else:
        hourly_cap = FREE_STEAM_HOURLY_CAP
        base_prior = min(FREE_STEAM_HOURLY_CAP, 50.0 / max(1.0, cooldown_h)) * 0.92
    if settings.pipeline_playtime:
        prior_rate = max(8.0, base_prior * 0.55)
    elif settings.pipeline_achievements:
        prior_rate = max(12.0, base_prior * 0.78)
    else:
        prior_rate = max(15.0, base_prior)

    hist_sec, hist_claimed, hist_proc = stats.free_totals(now) if stats is not None else (0.0, 0, 0)
    obs_sec = hist_sec + max(0.0, session_active_sec)
    obs_claimed = hist_claimed + max(0, session_claimed)
    obs_proc = hist_proc + max(0, session_processed)
    obs_hours = obs_sec / 3600.0

    # Burst guard: claiming 45 items in 90 s still uses ~0.90 h of Steam's activation window!
    min_hours_for_claims = obs_claimed / max(1.0, hourly_cap) if obs_claimed > 0 else 0.0
    effective_obs_hours = max(obs_hours, min_hours_for_claims)

    # Empirical-Bayes blend: virtual prior weight = 1.5 hours
    prior_hours = 1.5
    blended_rate = (prior_hours * prior_rate + obs_proc) / (prior_hours + effective_obs_hours)
    blended_rate = max(1.0, blended_rate)

    rem_sec = (remaining_open / blended_rate) * 3600.0
    if obs_hours >= 6.0 and obs_proc >= 50:
        conf = CONF_PRECISE
    elif obs_hours >= 1.0 or obs_proc >= 25:
        conf = CONF_LEARNING
    else:
        conf = CONF_ROUGH

    return EtaEstimate(
        remaining_seconds=rem_sec,
        finish_ts=now + rem_sec,
        rate_per_hour=blended_rate,
        confidence=conf,
    )


def estimate_scan_eta(loaded: int, total: int, elapsed_sec: float,
                      now_ts: Optional[float] = None) -> Optional[EtaEstimate]:
    """Live ETA for the ``⚡ Load ALL`` catalog stream."""
    if total <= 0 or loaded <= 0 or loaded >= total or elapsed_sec < 0.3:
        return None
    rate_per_sec = loaded / elapsed_sec
    if rate_per_sec <= 0:
        return None
    rem = (total - loaded) / rate_per_sec
    now = time.time() if now_ts is None else now_ts
    return EtaEstimate(
        remaining_seconds=rem,
        finish_ts=now + rem,
        rate_per_hour=rate_per_sec * 3600.0,
        confidence=CONF_LEARNING if loaded >= 300 else CONF_ROUGH,
    )


# -- formatting helpers ------------------------------------------------------

WEEKDAYS_EN = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
WEEKDAYS_DE = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")


def format_eta_duration(t, seconds: float) -> str:
    """Compact human-readable duration: '< 1 min', '18 min', '4 h 12 min', '8 d 11 h', '1 y 25 d'."""
    secs = max(0.0, float(seconds))
    if secs < 60:
        return t("eta_under_min")
    minutes = int(round(secs / 60.0))
    if minutes < 60:
        return t("eta_minutes", minutes=minutes)
    hours, mins = divmod(minutes, 60)
    if hours < 24:
        return t("duration_short", hours=hours, minutes=mins)
    days, rem_hours = divmod(hours, 24)
    if days < 365:
        return t("duration", days=days, hours=rem_hours)
    years, rem_days = divmod(days, 365)
    return t("eta_years", years=years, days=rem_days)


def format_eta_finish(t, finish_ts: float, now_ts: Optional[float] = None) -> str:
    """Readable wall-clock completion timestamp: 'Today 14:20', 'Tomorrow 08:45', 'Thu 14:20', '22.12. 14:20'."""
    now_dt = datetime.fromtimestamp(time.time() if now_ts is None else now_ts)
    fin_dt = datetime.fromtimestamp(finish_ts)
    hm = fin_dt.strftime("%H:%M")
    delta_days = (fin_dt.date() - now_dt.date()).days
    if delta_days == 0:
        return t("eta_today", time=hm)
    if delta_days == 1:
        return t("eta_tomorrow", time=hm)
    if 2 <= delta_days <= 6:
        days = WEEKDAYS_DE if getattr(t, "language", "en") == "de" else WEEKDAYS_EN
        return f"{days[fin_dt.weekday()]} {hm}"
    if fin_dt.year == now_dt.year:
        if getattr(t, "language", "en") == "de":
            return fin_dt.strftime(f"%d.%m. {hm}")
        return fin_dt.strftime(f"%b %d, {hm}")
    if getattr(t, "language", "en") == "de":
        return fin_dt.strftime(f"%d.%m.%Y {hm}")
    return fin_dt.strftime(f"%Y-%m-%d {hm}")
