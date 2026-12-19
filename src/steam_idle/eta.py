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

# Keep hourly buckets for three weeks: enough to learn the daily rhythm, short
# enough that old habits fade out.
FREE_BUCKET_RETENTION_SEC = 21 * 24 * 3600
ACTIVITY_RETENTION_SEC = 21 * 24 * 3600
# Hard upper bound of what the app itself may claim per hour (its own counter).
FREE_STEAM_HOURLY_CAP = 50.0
# What Steam really allows today: 30 free licenses per rolling 90 minutes
# (confirmed in real logs, see the competitor analysis). Used for the prior only:
# if Steam ever allows more, the measured rate takes over by itself.
STEAM_FREE_LIMIT = 30
STEAM_FREE_WINDOW_MINUTES = 90
# Recent hours count more than old ones: weight halves every 3 days.
RECENCY_HALF_LIFE_H = 72.0
# Daily rhythm needs at least one full day of history before it is used.
RHYTHM_MIN_SPAN_H = 24.0
RHYTHM_PRIOR_HOURS = 1.0   # per hour-of-day slot, pulls towards "always on"
RHYTHM_FLOOR = 0.15        # never assume the app runs less than 15 % of the time
CALENDAR_MAX_HOURS = 24 * 365 * 5

# Confidence tiers shown subtly alongside ETA
CONF_ROUGH = "rough"
CONF_LEARNING = "learning"
CONF_PRECISE = "precise"
CONF_EXACT = "exact"


@dataclass
class EtaEstimate:
    remaining_seconds: float = 0.0          # wall-clock time until done (rhythm included)
    finish_ts: Optional[float] = None
    rate_per_hour: Optional[float] = None
    confidence: str = CONF_ROUGH
    endless: bool = False
    done: bool = False
    # v3.2.5 multi-stage details (all optional, older callers ignore them)
    work_seconds: Optional[float] = None    # pure running time if the app ran non-stop
    low_seconds: Optional[float] = None     # optimistic end of the range (wall clock)
    high_seconds: Optional[float] = None    # pessimistic end of the range (wall clock)
    uptime: Optional[float] = None          # learned share of time the mode actually runs
    inflow_seconds: Optional[float] = None  # incl. games still coming from Free Packages
    stages: dict = field(default_factory=dict)


@dataclass
class FreeInflow:
    """Games that Free Packages will still hand over to Playtime / Achievements."""
    count: float
    rate_per_hour: float
    ach_share: float = 1.0       # share of incoming games that have achievements
    avg_achievements: float = 12.0


@dataclass
class FreeHourBucket:
    hour_ts: int           # epoch seconds floored to the hour
    active_sec: float = 0.0
    claimed: int = 0
    processed: int = 0     # claimed + skipped (net queue reduction)


def _recency_weight(age_h: float) -> float:
    return 0.5 ** (max(0.0, age_h) / RECENCY_HALF_LIFE_H)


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
    # Achievements "one neuron" model: time = a + b * unlocked, learned by least squares
    ach_fit_n: float = 0.0
    ach_fit_su: float = 0.0
    ach_fit_suu: float = 0.0
    ach_fit_st: float = 0.0
    ach_fit_sut: float = 0.0
    # Free Packages rolling multi-day rhythm buckets
    free_buckets: list[FreeHourBucket] = field(default_factory=list)
    # Any mode running (Playtime / Achievements / Free / Cards): hour_ts -> seconds
    activity: dict[int, float] = field(default_factory=dict)
    # keys written by other app versions (e.g. the Flutter app) are kept untouched
    extra: dict = field(default_factory=dict)

    def prune_free_buckets(self, now_ts: Optional[float] = None) -> None:
        now = time.time() if now_ts is None else now_ts
        cutoff = int(now - FREE_BUCKET_RETENTION_SEC)
        self.free_buckets = [b for b in self.free_buckets if b.hour_ts >= cutoff and b.active_sec >= 0]
        a_cut = int(now - ACTIVITY_RETENTION_SEC)
        self.activity = {h: v for h, v in self.activity.items() if h >= a_cut and v > 0}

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
        # least-squares sums, slowly forgetting old games (~150 games memory)
        u = float(max(0, unlocked_count))
        t = float(min(actual_sec, 6 * 3600.0))
        decay = 0.993
        self.ach_fit_n = self.ach_fit_n * decay + 1.0
        self.ach_fit_su = self.ach_fit_su * decay + u
        self.ach_fit_suu = self.ach_fit_suu * decay + u * u
        self.ach_fit_st = self.ach_fit_st * decay + t
        self.ach_fit_sut = self.ach_fit_sut * decay + u * t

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
        bucket.active_sec = min(3600.0, bucket.active_sec + max(0.0, active_sec))
        bucket.claimed += max(0, claimed)
        bucket.processed += max(0, processed)

    def record_activity(self, active_sec: float, now_ts: Optional[float] = None) -> None:
        """Seconds in which any mode was running (learns when the PC/app is on)."""
        if active_sec <= 0:
            return
        now = time.time() if now_ts is None else now_ts
        hour_ts = int(now // 3600) * 3600
        self.activity[hour_ts] = min(3600.0, self.activity.get(hour_ts, 0.0) + active_sec)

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

    def ach_model(self, delay_seconds: float) -> tuple[float, float]:
        """Learned ``(seconds per game, seconds per achievement)``.

        A single artificial neuron (linear regression) fitted to every finished
        game, with a gentle prior so the first games cannot throw it off.
        """
        prior_a = self.ach_per_game_overhead()
        prior_b = max(0.05, delay_seconds + 0.04)
        # Prior = 3 virtual games: 0, 20 and 40 achievements on the prior line
        pn, psu, psuu = 3.0, 60.0, 2000.0
        pst = 3 * prior_a + 60.0 * prior_b
        psut = 60.0 * prior_a + 2000.0 * prior_b
        n = pn + self.ach_fit_n
        su = psu + self.ach_fit_su
        suu = psuu + self.ach_fit_suu
        st = pst + self.ach_fit_st
        sut = psut + self.ach_fit_sut
        den = n * suu - su * su
        if den <= 1e-9:
            return prior_a, prior_b
        b = (n * sut - su * st) / den
        a = (st - b * su) / n
        # physically sensible: never faster than the configured delay allows
        b = max(max(0.02, delay_seconds * 0.9), min(b, delay_seconds + 30.0))
        a = max(2.0, min(a, 600.0))
        return a, b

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
    fit = raw.get("ach_fit")
    if isinstance(fit, list) and len(fit) == 5:
        try:
            (stats.ach_fit_n, stats.ach_fit_su, stats.ach_fit_suu,
             stats.ach_fit_st, stats.ach_fit_sut) = (max(0.0, float(x)) for x in fit)
        except (TypeError, ValueError):
            pass
    buckets = []
    for entry in raw.get("free_buckets") or []:
        if not isinstance(entry, dict):
            continue
        try:
            buckets.append(FreeHourBucket(
                hour_ts=int(entry["hour_ts"]),
                active_sec=min(3600.0, max(0.0, float(entry.get("active_sec", 0.0)))),
                claimed=max(0, int(entry.get("claimed", 0))),
                processed=max(0, int(entry.get("processed", 0))),
            ))
        except (KeyError, TypeError, ValueError):
            continue
    stats.free_buckets = sorted(buckets, key=lambda b: b.hour_ts)
    act = raw.get("activity")
    if isinstance(act, dict):
        for k, v in act.items():
            try:
                stats.activity[int(k)] = min(3600.0, max(0.0, float(v)))
            except (TypeError, ValueError):
                continue
    known = {"version", "playtime_planned_sec", "playtime_actual_sec", "ach_games_done",
             "ach_overhead_sec", "ach_unlocked_observed", "ach_fit", "free_buckets", "activity"}
    stats.extra = {k: v for k, v in raw.items() if k not in known}
    stats.prune_free_buckets()
    return stats


def save_eta_stats(stats: EtaStats, path: Path) -> None:
    stats.prune_free_buckets()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    payload = dict(stats.extra)
    payload.update({
        "version": 2,
        "playtime_planned_sec": round(stats.playtime_planned_sec, 1),
        "playtime_actual_sec": round(stats.playtime_actual_sec, 1),
        "ach_games_done": stats.ach_games_done,
        "ach_overhead_sec": round(stats.ach_overhead_sec, 2),
        "ach_unlocked_observed": stats.ach_unlocked_observed,
        "ach_fit": [round(x, 4) for x in (stats.ach_fit_n, stats.ach_fit_su, stats.ach_fit_suu,
                                          stats.ach_fit_st, stats.ach_fit_sut)],
        "free_buckets": [
            {
                "hour_ts": b.hour_ts,
                "active_sec": round(b.active_sec, 1),
                "claimed": b.claimed,
                "processed": b.processed,
            }
            for b in stats.free_buckets
        ],
        "activity": {str(h): round(v, 1) for h, v in sorted(stats.activity.items())},
    })
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# -- daily rhythm & calendar --------------------------------------------------

def learn_rhythm(active_by_hour: dict[int, float], now_ts: float) -> Optional[list[float]]:
    """Share of each hour of the day (local time, 0-23) in which the mode ran.

    Looks at every hour since the first recorded activity (max. 21 days). Returns
    ``None`` while there is less than one day of history.
    """
    if not active_by_hour:
        return None
    first = min(active_by_hour)
    last_full = int(now_ts // 3600) * 3600
    span_h = (last_full - first) / 3600.0
    if span_h < RHYTHM_MIN_SPAN_H:
        return None
    seen = [0.0] * 24
    on = [0.0] * 24
    h = first
    while h <= last_full:
        slot = datetime.fromtimestamp(h).hour
        w = 1.0 if h < last_full else max(0.05, (now_ts - h) / 3600.0)
        seen[slot] += w
        on[slot] += min(w, active_by_hour.get(h, 0.0) / 3600.0)
        h += 3600
    return [max(RHYTHM_FLOOR, min(1.0, (RHYTHM_PRIOR_HOURS + on[i]) / (RHYTHM_PRIOR_HOURS + seen[i])))
            for i in range(24)]


def rhythm_share(rhythm: Optional[list[float]]) -> Optional[float]:
    return None if rhythm is None else sum(rhythm) / 24.0


def calendar_seconds(work_sec: float, now_ts: float, rhythm: Optional[list[float]],
                     running_now: bool = False) -> float:
    """Turn pure running time into wall-clock time using the learned daily rhythm.

    While the mode is running right now, the rest of the current hour counts as fully on.
    """
    if work_sec <= 0:
        return 0.0
    if rhythm is None:
        return work_sec
    left = work_sec
    t = now_ts
    # current (partial) hour
    hour_end = (int(t // 3600) + 1) * 3600
    span = hour_end - t
    share = 1.0 if running_now else rhythm[datetime.fromtimestamp(t).hour]
    if left <= span * share:
        return left / share
    left -= span * share
    t = hour_end
    # whole days first (fast path for months-long estimates)
    day_cap = 3600.0 * sum(rhythm)
    if day_cap > 0 and left > day_cap:
        days = int(left // day_cap)
        days = min(days, CALENDAR_MAX_HOURS // 24)
        left -= days * day_cap
        t += days * 86400
    steps = 0
    while left > 0 and steps < 48:
        share = rhythm[datetime.fromtimestamp(t).hour]
        cap = 3600.0 * share
        if left <= cap:
            return (t - now_ts) + left / share
        left -= cap
        t += 3600
        steps += 1
    return t - now_ts


def _activity_rhythm(stats: Optional[EtaStats], now: float) -> Optional[list[float]]:
    if stats is None or not stats.activity:
        return None
    return learn_rhythm(stats.activity, now)


def _with_inflow(base_rem: float, total_work: float, slots: int, per_game_sec: float,
                 inflow: Optional[FreeInflow], share: float = 1.0) -> Optional[float]:
    """Finish time when Free Packages keeps adding games at ``inflow.rate_per_hour``."""
    if inflow is None or inflow.count <= 0 or per_game_sec <= 0:
        return None
    n = inflow.count * max(0.0, min(1.0, share))
    if n < 1:
        return None
    arrive_sec = inflow.count / max(0.1, inflow.rate_per_hour) * 3600.0
    by_capacity = (total_work + n * per_game_sec) / max(1, slots)
    return max(base_rem, by_capacity, arrive_sec + per_game_sec)


def _finish(now: float, work: float, rhythm: Optional[list[float]], running_now: bool,
            **kwargs) -> EtaEstimate:
    wall = calendar_seconds(work, now, rhythm, running_now)
    est = EtaEstimate(remaining_seconds=wall, finish_ts=now + wall, work_seconds=work,
                      uptime=rhythm_share(rhythm), **kwargs)
    return est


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
    inflow: Optional[FreeInflow] = None,
) -> EtaEstimate:
    """ETA for Playtime idling – works both as upfront preview and live while running.

    Stage 1: exact slot simulation of the current list. Stage 2: learned daily rhythm
    (when the PC/app actually runs). Stage 3: games Free Packages is still going to add.
    """
    now = time.time() if now_ts is None else now_ts
    if (active and snapshot is not None and snapshot.endless) or (not active and is_endless_mode(settings)):
        return EtaEstimate(endless=True, confidence=CONF_EXACT)

    ratio = stats.playtime_overhead_ratio() if stats is not None else 1.0
    slots = max(1, effective_parallel if effective_parallel is not None else settings.max_parallel)
    rhythm = _activity_rhythm(stats, now)
    new_game_sec = run_seconds(Game(0, "", 0), settings) * ratio

    if active and snapshot is not None:
        running_rem = [j.remaining for j in snapshot.running]
        pending_dur = [run_seconds(g, settings) * ratio for g in snapshot.pending]
        if not running_rem and not pending_dur:
            if inflow is not None and inflow.count >= 1:
                work = _with_inflow(0.0, 0.0, slots, new_game_sec, inflow) or 0.0
                return _finish(now, work, rhythm, True, confidence=CONF_LEARNING,
                               inflow_seconds=calendar_seconds(work, now, rhythm, True))
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        rem = estimate_remaining(running_rem, pending_dur, slots)
        total_work = sum(running_rem) + sum(pending_dur)
        est = _finish(now, rem, rhythm, True, confidence=CONF_EXACT)
    else:
        if games is None:
            return EtaEstimate()
        sel = select_games(games, done, settings)
        if not sel.todo:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        pending_dur = [run_seconds(g, settings) * ratio for g in sel.todo]
        rem = estimate_remaining([], pending_dur, slots)
        total_work = sum(pending_dur)
        est = _finish(now, rem, rhythm, False, confidence=CONF_EXACT)
    if rhythm is not None and (est.uptime or 1.0) < 0.97:
        est.confidence = CONF_PRECISE
    infl = _with_inflow(rem, total_work, slots, new_game_sec, inflow)
    if infl is not None and infl > rem + 60:
        est.inflow_seconds = calendar_seconds(infl, now, rhythm, active)
    est.stages = {"games": len(pending_dur) + (len(snapshot.running) if active and snapshot else 0),
                  "slots": slots, "ratio": ratio}
    return est


def estimate_achievement_game_seconds(
    game: Game,
    settings: Settings,
    overhead_sec: float,
    avg_unknown_ach: float,
    sec_per_ach: Optional[float] = None,
) -> float:
    """Estimated seconds for one game in Achievements mode."""
    if game.achievements_total is not None and game.achievements_total > 0:
        open_ach = max(0, game.achievements_total - game.achievements_unlocked)
    else:
        open_ach = int(round(avg_unknown_ach))
    planned = min(open_ach, settings.achievements_max) if settings.achievements_max > 0 else open_ach
    if sec_per_ach is None:
        sec_per_ach = max(0.05, settings.achievements_delay_seconds + 0.04)
    if getattr(settings, "achievements_natural", False):
        # natural mode waits a random 0..max seconds between unlocks
        sec_per_ach += max(0.0, float(getattr(settings, "achievements_delay_max_seconds", 0.0) or 0.0)) / 2.0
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
    inflow: Optional[FreeInflow] = None,
) -> EtaEstimate:
    """Adaptive ETA for Achievements mode using known open counts & a learned time model."""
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
    if stats is not None:
        overhead, per_ach = stats.ach_model(settings.achievements_delay_seconds)
    else:
        overhead, per_ach = 9.0, max(0.05, settings.achievements_delay_seconds + 0.04)
    slots = max(1, effective_parallel if effective_parallel is not None else settings.achievements_max_parallel)
    rhythm = _activity_rhythm(stats, now)

    def game_sec(g: Game) -> float:
        return estimate_achievement_game_seconds(g, settings, overhead, avg_unknown, per_ach)

    if active and snapshot is not None:
        by_id = {g.appid: g for g in game_list}
        running_rem: list[float] = []
        for job in snapshot.running:
            g = by_id.get(job.appid)
            if g is not None:
                running_rem.append(max(2.0, game_sec(g) - job.elapsed))
            else:
                running_rem.append(max(2.0, job.remaining))
        pending_dur = [game_sec(g) for g in snapshot.pending]
        total_games = len(running_rem) + len(pending_dur)
        if total_games == 0:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        rem = estimate_remaining(running_rem, pending_dur, slots)
        total_work = sum(running_rem) + sum(pending_dur)
    else:
        sel = select_achievement_games(game_list, ach_done, settings)
        total_games = len(sel.todo)
        if total_games == 0:
            return EtaEstimate(done=True, confidence=CONF_EXACT)
        pending_dur = [game_sec(g) for g in sel.todo]
        rem = estimate_remaining([], pending_dur, slots)
        total_work = sum(pending_dur)

    rate_games_h = (total_games / (rem / 3600.0)) if rem > 0 else None
    done_obs = stats.ach_games_done if stats is not None else 0
    if done_obs >= 8:
        conf = CONF_PRECISE
    elif done_obs >= 2:
        conf = CONF_LEARNING
    else:
        conf = CONF_ROUGH

    # Range: the fitted model is good to roughly +-(30 % / sqrt(games seen))
    rel = max(0.05, 0.6 / (1.0 + done_obs) ** 0.5)
    est = _finish(now, rem, rhythm, active, rate_per_hour=rate_games_h, confidence=conf)
    est.low_seconds = calendar_seconds(rem * (1 - rel / 2), now, rhythm, active)
    est.high_seconds = calendar_seconds(rem * (1 + rel), now, rhythm, active)
    if inflow is not None:
        per_new = overhead + inflow.avg_achievements * per_ach
        infl = _with_inflow(rem, total_work, slots, per_new, inflow, inflow.ach_share)
        if infl is not None and infl > rem + 60:
            est.inflow_seconds = calendar_seconds(infl, now, rhythm, active)
    est.stages = {"games": total_games, "per_game": overhead, "per_ach": per_ach, "slots": slots}
    return est


def _quantile(values: list[float], q: float) -> float:
    vals = sorted(values)
    if not vals:
        return 0.0
    pos = (len(vals) - 1) * q
    lo = int(pos)
    hi = min(len(vals) - 1, lo + 1)
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def free_learned_rates(settings: Settings, stats: Optional[EtaStats],
                       now: float) -> dict:
    """Stage-by-stage numbers the Free Packages ETA is built from."""
    window_limit = int(getattr(settings, "free_window_limit", 0) or 0)
    window_minutes = max(1, int(getattr(settings, "free_window_minutes", 60) or 60))
    steam_rate = STEAM_FREE_LIMIT * 60.0 / STEAM_FREE_WINDOW_MINUTES
    if window_limit > 0:
        app_cap = min(FREE_STEAM_HOURLY_CAP, window_limit * 60.0 / window_minutes)
    else:
        app_cap = FREE_STEAM_HOURLY_CAP
    prior_rate = min(app_cap, steam_rate) * 0.92
    if settings.pipeline_playtime:
        prior_rate = max(8.0, prior_rate * 0.55)
    elif settings.pipeline_achievements:
        prior_rate = max(10.0, prior_rate * 0.78)

    w_hours = w_claimed = w_proc = w_cap_hours = 0.0
    raw_hours = 0.0
    blocks: dict[int, list[float]] = {}
    active_by_hour: dict[int, float] = {}
    if stats is not None:
        stats.prune_free_buckets(now)
        for b in stats.free_buckets:
            age_h = (now - b.hour_ts) / 3600.0
            w = _recency_weight(age_h)
            hours = b.active_sec / 3600.0
            w_hours += w * hours
            w_cap_hours += w * b.claimed / max(1.0, app_cap)
            w_claimed += w * b.claimed
            w_proc += w * b.processed
            raw_hours += b.active_sec / 3600.0
            blk = blocks.setdefault(b.hour_ts // (6 * 3600), [0.0, 0.0])
            blk[0] += hours
            blk[1] += b.claimed
            if b.active_sec > 0:
                active_by_hour[b.hour_ts] = b.active_sec
    # Burst guard: 30 claims in 90 seconds still use up a whole activation window.
    w_hours = max(w_hours, w_cap_hours)
    prior_hours = 3.0
    claim_rate = max(1.0, (prior_hours * prior_rate + w_claimed) / (prior_hours + w_hours))
    # Outcome mix (Beta prior: ~5 % skipped, worth 4 packages)
    skipped_w = max(0.0, w_proc - w_claimed)
    skip_share = (4 * 0.05 + skipped_w) / (4 + w_proc)
    block_rates = [c / h for h, c in blocks.values() if h >= 2.0]
    return {
        "prior_rate": prior_rate,
        "claim_rate": claim_rate,
        "skip_share": max(0.0, min(0.95, skip_share)),
        "obs_hours": raw_hours,
        "obs_processed": w_proc,
        "block_rates": block_rates,
        "rhythm": learn_rhythm(active_by_hour, now) if active_by_hour else None,
        "app_cap": app_cap,
        "steam_rate": steam_rate,
    }


def estimate_free_eta(
    remaining_open: int,
    settings: Settings,
    stats: Optional[EtaStats] = None,
    *,
    session_active_sec: float = 0.0,
    session_claimed: int = 0,
    session_processed: int = 0,
    now_ts: Optional[float] = None,
    running_now: bool = False,
    use_rhythm: bool = True,
) -> EtaEstimate:
    """Multi-stage, learning ETA for Free Packages.

    1. Outcome mix: how many open packages end as a claim vs. a quick skip (learned).
    2. Claim speed: Steam's activation limit as starting point, then the measured
       rate (recent days weigh more, burst-guarded).
    3. Skip cost: each skip only costs the request delay.
    4. Daily rhythm: in which hours the pipeline actually ran (wall-clock finish).
    5. Range: spread of the measured 6-hour blocks.
    """
    now = time.time() if now_ts is None else now_ts
    if remaining_open <= 0:
        return EtaEstimate(done=True, confidence=CONF_EXACT)

    r = free_learned_rates(settings, stats, now)
    claim_rate = r["claim_rate"]
    if session_claimed > 0 or session_active_sec > 0:
        # extra live numbers not yet in the buckets (used by tests / previews)
        hours = max(session_active_sec / 3600.0, session_claimed / max(1.0, r["app_cap"]))
        base_h = 3.0 + r["obs_hours"]
        claim_rate = max(1.0, (claim_rate * base_h + session_claimed) / (base_h + hours))
    skip_share = r["skip_share"]
    claims = remaining_open * (1.0 - skip_share)
    skips = remaining_open - claims
    skip_sec = max(0.5, float(getattr(settings, "free_request_delay", 1.5) or 0.0)) + 1.0
    work = claims / claim_rate * 3600.0 + skips * skip_sec
    rhythm = r["rhythm"] if use_rhythm else None
    wall = calendar_seconds(work, now, rhythm, running_now)

    obs_hours = r["obs_hours"] + session_active_sec / 3600.0
    obs_proc = r["obs_processed"] + session_processed
    if obs_hours >= 6.0 and obs_proc >= 50:
        conf = CONF_PRECISE
    elif obs_hours >= 1.0 or obs_proc >= 25:
        conf = CONF_LEARNING
    else:
        conf = CONF_ROUGH

    br = r["block_rates"]
    if len(br) >= 4:
        fast, slow = _quantile(br, 0.75), _quantile(br, 0.25)
        fast = max(fast, claim_rate * 1.02)
        slow = max(1.0, min(slow, claim_rate * 0.98))
    else:
        rel = 0.35 / (1.0 + obs_hours / 6.0) ** 0.5
        fast, slow = claim_rate * (1 + rel), max(1.0, claim_rate * (1 - rel))
    work_low = claims / fast * 3600.0 + skips * skip_sec
    work_high = claims / slow * 3600.0 + skips * skip_sec

    return EtaEstimate(
        remaining_seconds=wall,
        finish_ts=now + wall,
        rate_per_hour=claim_rate,
        confidence=conf,
        work_seconds=work,
        low_seconds=calendar_seconds(work_low, now, rhythm, running_now),
        high_seconds=calendar_seconds(work_high, now, rhythm, running_now),
        uptime=rhythm_share(rhythm),
        stages={
            "open": remaining_open,
            "claims": claims,
            "skips": skips,
            "skip_share": skip_share,
            "claim_rate": claim_rate,
            "prior_rate": r["prior_rate"],
            "steam_rate": r["steam_rate"],
            "skip_sec": skip_sec,
            "obs_hours": obs_hours,
        },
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
