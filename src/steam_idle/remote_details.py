"""Everything the phone shows when somebody taps a card (v2.0.5): statistics, one game, its achievements.

The window's thread only takes a :class:`Snapshot`; files and Steam are read on the thread of the phone
server, so a slow disk or network never holds up the window. All values are language-neutral numbers;
only the texts Steam itself delivers (achievement names) come in the language of the PC program.

Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import copy
import datetime as _dt
import math
import struct
import threading
import time
import urllib.parse
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from . import ach_extras, beat_times, chase, config as cfg, hidden_games, idle_review, plans, power_cost, price_target, protondb, rank_hunter, rank_places, schedule, stats_dashboard
from .i18n import steam_language
from .library import _as_int, _read_bvdf, find_steam_folder
from .rank_engine import View, account_id, asking, make_views

ICON_URL = "https://cdn.cloudflare.steamstatic.com/steamcommunity/public/images/apps/{appid}/{file}"
SCHEDULED = ("playtime", "achievements", "cards", "free")
KEEP_SECONDS = 1800.0       # what Steam said about one game is asked again after half an hour
KEEP_GAMES = 40


@dataclass
class Snapshot:
    """A copy of what the window knows, taken on its own thread."""

    settings: cfg.Settings
    language: str = "en"
    games: list = field(default_factory=list)
    done: set = field(default_factory=set)
    keeper: Any = None                              # rank_hunter.Keeper
    playing: frozenset[int] = frozenset()           # AppIDs that collect playtime right now
    busy: frozenset[int] = frozenset()              # AppIDs with a job, also while everything is paused (v3.1.1)
    rows: dict[str, dict] = field(default_factory=dict)     # mode -> the row of the asked game
    runs: dict[str, dict] = field(default_factory=dict)     # mode -> its running job
    blocks: dict[str, dict] = field(default_factory=dict)   # tripwire, steam_events
    extras: Any = None                              # ach_extras.Runner: when achievements were unlocked


def snapshot(settings: cfg.Settings, language: str, games: Optional[list], done: set, keeper: Any = None,
             playing: frozenset[int] = frozenset(), **blocks: dict) -> Snapshot:
    return Snapshot(copy.copy(settings), language, list(games or []), set(done), keeper, playing, playing, blocks=blocks)


def run_of(snap: Any, appid: int) -> Optional[dict]:
    """The running job of a game out of a scheduler snapshot."""
    job = next((j for j in snap.running if j.appid == appid), None) if snap is not None else None
    if job is None:
        return None
    return {"elapsed": round(job.elapsed), "remaining": round(job.remaining), "unlocked_now": job.unlocked_now}


def game_row(row: Any, base: dict) -> dict:
    """The row of a list plus what only the detail view needs. ``base``: the same dict the list sends."""
    return {**base, "protected": row.protected, "detail": row.detail, "counts": row.counts}


# -- the big picture ---------------------------------------------------------------------------

def overview(snap: Snapshot) -> dict:
    """Answer of ``GET /api/v1/details``."""
    return {"stats": _stats(snap), "rank": _rank(snap), "schedule": _schedule(snap.settings),
            "review": idle_review.reminder_year(snap.settings), "cost": power_cost.document(snap.settings, cfg.DATA_DIR), **snap.blocks}


def _prices(snap: Snapshot, appids: list[int]) -> tuple[dict, dict]:
    try:
        return (price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME, appids),
                price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME))
    except Exception:  # noqa: BLE001 - a broken cache file must not cost the other numbers
        return {}, {}


def _value(v: stats_dashboard.GameValue) -> dict:
    return {"appid": v.appid, "name": v.name, "hours": round(v.hours, 2), "price": round(v.price, 2),
            "per_hour": None if v.per_hour is None else round(v.per_hour, 4)}


def _stats(snap: Snapshot) -> Optional[dict]:
    if not snap.games:
        return None
    source = plans.price_options(snap.settings)[0]
    hidden = hidden_games.gone(snap.settings, hidden_games.PHONE, snap.busy)
    games = hidden_games.counted(snap.games, snap.settings, hidden_games.PHONE, snap.busy)
    st = stats_dashboard.compute(games, *_prices(snap, [g.appid for g in games]), source, hidden)
    limits = {key: (low, high) for key, low, high in stats_dashboard.BUCKETS}
    return {
        "games": st.total, "by_kind": st.by_kind, "played": st.played, "unplayed": st.unplayed,
        "hours": round(st.total_hours, 6), "avg_hours": round(st.avg_hours, 2),
        "median_hours": round(st.median_hours, 2),
        "recent_hours": round(sum(g.recent_minutes for g in games) / 60, 1),
        "buckets": [{"key": key, "from": limits[key][0], "to": limits[key][1], "count": n} for key, n in st.buckets],
        "top": [{"appid": a, "name": name, "hours": round(h, 1)} for a, name, h in st.top_played],
        "achievements": {"games": st.ach_games, "unlocked": st.ach_unlocked, "total": st.ach_total,
                         "perfect": st.ach_perfect, "started": st.ach_started,
                         "percent": round(st.ach_avg_percent, 1)},
        "value": {"currency": st.currency, "source": source, "priced": st.priced,
                  "regular": round(st.value_regular, 2), "current": round(st.value_current, 2),
                  "lowest": round(st.value_lowest, 2) if st.lowest_known else None,
                  "chosen": round(st.value_chosen, 2), "unplayed": round(st.value_unplayed, 2),
                  "per_hour": None if st.per_hour is None else round(st.per_hour, 4), "at_goal": st.at_goal},
        "closest": [_value(v) for v in st.closest], "worst": [_value(v) for v in st.worst_value],
    }


def _rank(snap: Snapshot) -> Optional[dict]:
    if not snap.games or snap.keeper is None:
        return None
    views = make_views(snap.games, snap.done, snap.settings, snap.keeper, snap.playing)
    ladder = views.all.report.ladder
    opts = rank_hunter.options_from(snap.settings)
    now = asking(snap.keeper, snap.settings)
    return {**_view(views.all, opts), "paid": _view(views.paid, opts) if views.paid else None,
            "known": {**_view(views.known, opts), "left_out": views.steam.learning} if views.known else None,
            "ladder": {"at": int(ladder.at), "hours": round(ladder.hours, 2), **_places(ladder, views.all.report)} if ladder else None,
            "ladder_ask": {"busy": now.busy, "error": now.error, "wait": math.ceil(now.wait), "fresh_at": int(now.fresh_at),
                           "requests": now.requests, "most": rank_hunter.MOST_REQUESTS, "rereads": now.rereads} if now else None}


def _next(p: rank_places.Places) -> dict:
    return {"measured": int(p.measured),
            "next": [{"place": x.place, "ahead": x.ahead, "hours": None if x.hours is None else round(x.hours, 1),
                      "days": None if x.days is None else round(x.days, 2)} for x in p.spots]}


def _places(ladder: rank_hunter.Ladder, report: rank_hunter.Report) -> dict:
    """The own places with what was gained, and the next ones (v2.9.2), for every area (v3.0.0)."""
    p = report.places
    if p is None:
        return {}
    ranks = []
    for area in ("country", "region", "world"):
        if getattr(ladder, area) > 0:
            g = p.gains.get(area)
            ranks.append({"area": area, "place": getattr(ladder, area), "gain": g.places if g else None, "since": int(g.since) if g else 0})
    return {"area": p.area, "ranks": ranks, **_next(p), "areas": {area: _next(x) for area, x in report.areas.items()}}


def _view(v: View, opts: dict) -> dict:
    """The phone counts on by itself: ``total_hours`` plus ``running`` hours per hour."""
    rep = v.report
    return {"total_hours": round(rep.total, 12), "decimals": opts["rank_decimals"], "split": opts["rank_split"],
            "rate": opts["rank_live_rate"], "running": v.running, "games": v.games, "title": rank_hunter.title_of(rep.total),
            "per_day": round(rep.pace.per_day, 1), "source": rep.pace.source, "reached": rep.reached,
            "limit": None if rep.limit is None else round(rep.limit, 1),
            "steps": [{"hours": s.goal.hours, "name": s.goal.name, "place": s.goal.place,
                       "missing": round(s.missing, 1), "days": None if s.days is None else round(s.days, 2),
                       "beyond": s.beyond} for s in rep.steps[:12]]}


def _schedule(s: cfg.Settings) -> dict:
    rules, now, modes = s.schedule_rules, _dt.datetime.now(), {}
    if s.schedule_enabled:
        for mode in SCHEDULED:
            if schedule.has_rules(rules, mode):
                change = schedule.next_change(rules, mode, now)
                modes[mode] = {"allowed": schedule.is_allowed(rules, mode, now),
                               "next": int(change.timestamp()) if change else 0}
    return {"enabled": bool(s.schedule_enabled), "rules": len(rules), "modes": modes}


# -- one game ----------------------------------------------------------------------------------

def game(snap: Snapshot, appid: int) -> Optional[dict]:
    """Answer of ``GET /api/v1/game``; ``None`` for a game that is not in the library."""
    g = next((x for x in snap.games if x.appid == appid), None)
    if g is None:
        return None
    row = snap.rows.get("playtime") or {}
    hours = max(g.playtime_hours, float(row.get("hours") or 0))
    return {"appid": appid, "name": g.name, "kind": g.kind, "hours": round(hours, 2),
            "recent_hours": round(g.recent_minutes / 60, 2),
            "playtime": {**row, "run": snap.runs.get("playtime")} if row else None,
            "achievements": ({**snap.rows["achievements"], "run": snap.runs.get("achievements")}
                             if snap.rows.get("achievements") else None),
            "price": _price(snap, g, hours), "beat": _beat(snap.settings, appid), "proton": _proton(appid),
            "chase": _chase(snap.settings, g, hours), "hidden": appid in hidden_games.ids(snap.settings)}


def _price(snap: Snapshot, g: Any, hours: float) -> Optional[dict]:
    store, own = _prices(snap, [g.appid])
    entry = store.get(g.appid)
    if entry is None and g.appid not in own:
        return None
    entry, (source, goal, most) = entry or price_target.StorePrice(), plans.price_options(snap.settings)
    price = price_target.choose_price(g.appid, entry, own, source)
    per_hour = price_target.price_per_hour(price, hours) if price else None

    def cash(cents: Optional[int]) -> Optional[float]:
        return None if cents is None else cents / 100

    return {"currency": entry.currency, "free": entry.free, "regular": cash(entry.regular),
            "current": cash(entry.final), "lowest": cash(entry.lowest), "own": own.get(g.appid), "chosen": price,
            "per_hour": None if per_hour is None else round(per_hour, 4),
            "target_hours": (price_target.target_hours(price, goal, most) if price else None)}


def _beat(s: cfg.Settings, appid: int) -> Optional[dict]:
    try:
        entry = beat_times.load_cache(cfg.CACHE_DIR / beat_times.CACHE_FILE_NAME).get(appid)
        own = beat_times.load_own(cfg.DATA_DIR / beat_times.OWN_FILE_NAME).get(appid)
    except Exception:  # noqa: BLE001 - the detail view works without it
        return None
    if entry is None and own is None:
        return None
    return {"main": entry.main if entry else None, "extra": entry.extra if entry else None,
            "full": entry.full if entry else None, "own": own,
            "chosen": beat_times.base_hours(appid, {appid: entry} if entry else {}, {appid: own} if own else {},
                                            beat_times.options_from(s))}


def _chase(s: cfg.Settings, g: Any, hours: float) -> Optional[dict]:
    """The players to catch up with (v3.0.8), typed in on the PC."""
    opts = chase.options_from(s)
    rivals = opts["chase_rivals"].get(str(g.appid))
    if not rivals:
        return None
    pace = chase.own_pace(opts, g.recent_minutes)
    return {"pace": round(pace, 2), "players": [
        {"name": x.name, "hours": round(x.hours, 1), "gap": round(x.gap, 1), "pace": None if x.speed is None else round(x.speed, 2),
         "cases": [{"case": case, "kind": o.kind, "days": None if o.days is None else round(o.days, 2)}
                   for case, o in x.outcomes.items() if opts["chase_" + case]]}
        for x in chase.lines(rivals, hours, pace, opts, time.time())]}


def _proton(appid: int) -> Optional[dict]:
    try:
        rating = protondb.load_cache(cfg.CACHE_DIR / protondb.CACHE_FILE_NAME).get(appid)
    except Exception:  # noqa: BLE001
        return None
    return {"tier": rating.tier, "reports": rating.reports} if rating is not None and rating.tier else None


# -- the achievements of one game --------------------------------------------------------------

def _text(block: Any, language: str) -> str:
    """A text of Steam's schema: a plain string, or one string per language."""
    if isinstance(block, dict):
        return str(block.get(language) or block.get("english") or "")
    return str(block or "")


def parse_schema(blob: bytes, appid: int, language: str) -> list[dict]:
    """The achievements in the file ``UserGameStatsSchema_<appid>.bin`` that the Steam client keeps."""
    kv, _ = _read_bvdf(blob, 0)
    root = kv.get(str(appid)) or (next(iter(kv.values())) if kv else {})
    stats = root.get("stats") if isinstance(root, dict) else None
    out: list[dict] = []
    for stat_id, definition in (stats.items() if isinstance(stats, dict) else ()):
        bits = definition.get("bits") if isinstance(definition, dict) else None
        for bit, info in (bits.items() if isinstance(bits, dict) else ()):
            if not isinstance(info, dict):
                continue
            show = info.get("display") if isinstance(info.get("display"), dict) else {}
            name = str(info.get("name") or f"{stat_id}_{bit}")
            out.append({"name": name, "display": _text(show.get("name"), language) or name,
                        "desc": _text(show.get("desc"), language), "hidden": _as_int(show.get("hidden")) == 1,
                        "icon": _icon(appid, show.get("icon")), "icon_locked": _icon(appid, show.get("icon_gray"))})
    return out


def _icon(appid: int, file: Any) -> str:
    """Only the file name out of Steam's file is used, so nothing in it can lead the phone elsewhere."""
    name = str(file or "").rsplit("/", 1)[-1]
    return ICON_URL.format(appid=appid, file=name) if name.lower().endswith(".jpg") and "%" not in name else ""


def parse_web_schema(payload: dict, appid: int) -> list[dict]:
    """The same out of Steam's Web API, for a game this computer has no file of."""
    block = ((payload.get("game") or {}).get("availableGameStats") or {}).get("achievements")
    return [{"name": str(a["name"]), "display": str(a.get("displayName") or a["name"]),
             "desc": str(a.get("description") or ""), "hidden": _as_int(a.get("hidden")) == 1,
             "icon": _icon(appid, a.get("icon")), "icon_locked": _icon(appid, a.get("icongray"))}
            for a in (block if isinstance(block, list) else []) if isinstance(a, dict) and a.get("name")]


class AchievementReader:
    """Reads names, unlock times and worldwide rates, and remembers them for a while."""

    def __init__(self, get: Callable[[str], dict] = ach_extras._get_json, clock: Callable[[], float] = time.time) -> None:
        self._get, self._clock = get, clock
        self._lock = threading.Lock()
        self._kept: dict[tuple, tuple[float, Any]] = {}

    def _keep(self, key: tuple, ask: Callable[[], Any]) -> Any:
        now = self._clock()
        with self._lock:
            entry = self._kept.get(key)
        if entry is not None and 0 <= now - entry[0] < KEEP_SECONDS:
            return entry[1]
        value = ask()
        with self._lock:
            self._kept[key] = (now, value)
            while len(self._kept) > KEEP_GAMES * 3:
                self._kept.pop(next(iter(self._kept)))
        return value

    def read(self, s: cfg.Settings, language: str, appid: int) -> dict:
        """Answer of ``GET /api/v1/achievements``. ``error``: why the list is empty or lacks the unlocked ones."""
        lang, steam, key = steam_language(language), find_steam_folder(s.steam_path), s.api_key.strip()
        sid, error, rows = account_id(s), "", []
        if steam is not None:
            try:
                rows = parse_schema((steam / "appcache" / "stats" / f"UserGameStatsSchema_{appid}.bin").read_bytes(),
                                    appid, lang)
            except (OSError, ValueError, struct.error, IndexError):
                rows = []
        if not rows and key:
            query = urllib.parse.urlencode({"key": key, "appid": appid, "l": lang})
            url = f"{ach_extras.API}ISteamUserStats/GetSchemaForGame/v2/?{query}"
            try:
                rows = self._keep(("schema", appid, lang), lambda: parse_web_schema(self._get(url), appid))
            except ach_extras.SourceError as exc:
                error = exc.code
        if not rows:
            return {"appid": appid, "items": [], "error": error or "no_data"}
        times = ach_extras.read_local_times(steam, sid, appid)
        if times is None and key and sid:
            try:
                times = self._keep(("own", appid, sid), lambda: ach_extras.fetch_own_times(key, sid, appid, self._get))
            except ach_extras.SourceError as exc:
                error = exc.code
        try:
            rates = self._keep(("rates", appid), lambda: ach_extras.fetch_rates(appid, self._get))
        except ach_extras.SourceError:
            rates = {}
        return {"appid": appid, "error": error if times is not None or error else "no_times",
                "items": _sorted([{**row, "unlocked": None if times is None else row["name"] in times,
                                   "time": (times or {}).get(row["name"], 0), "percent": rates.get(row["name"])}
                                  for row in rows])}


def _sorted(rows: list[dict]) -> list[dict]:
    """The newest unlocked ones first, then the open ones from easy to hard."""
    return sorted(rows, key=lambda r: (not r["unlocked"], -r["time"], -(r["percent"] or 0.0), r["display"].lower()))


READER = AchievementReader()


def achievements(snap: Snapshot, appid: int) -> Optional[dict]:
    return READER.read(snap.settings, snap.language, appid) if any(g.appid == appid for g in snap.games) else None
