"""The good-morning report (v4.3.9): what happened since the last one, as numbers and as text.

Analogy: a newspaper with exactly one reader. :class:`Diary` is the reporter: at every report it
photographs the library (hours and achievements per game) and the list of claimed free packages, and
the next morning it only prints the difference. So nothing is counted twice, no matter how often
games were stopped, paused or handed over to a new version in between.

No window, no network and no translation in :class:`Diary`; the texts are made by :func:`lines` from
the saved numbers. The Flutter edition (``flutter_preview/lib/core/morning_report.dart``) has the same
rules, the same ``morning_*`` options and the same file, so the reader may switch programs.
"""
from __future__ import annotations

import datetime as dt
import math
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import problems, safe_store

STATE_FILE = "morning_report.json"
HOURS, GAMES, FREE, ACH, ERRORS, NOW, TOTAL, JOKE = (
    "hours", "games", "free", "ach", "errors", "now", "total", "joke")
PARTS = (HOURS, GAMES, FREE, ACH, ERRORS, NOW, TOTAL, JOKE)
# key: (default, lowest, highest)
LIMITS = {"morning_hour": (8, 0, 23), "morning_minute": (0, 0, 59), "morning_late_hours": (6, 0, 23),
          "morning_top": (3, 1, 10)}
SWITCHES = {"morning_enabled": True, "morning_phone": True, "morning_push_names": False,
            "morning_desktop": False, "morning_skip_empty": False}
DAYS = tuple(range(7))                  # 0 = Monday
LATE_LEAST = dt.timedelta(minutes=10)   # "only on time" still allows for a busy moment
NAMES_KEPT = 20                         # names per list in the file
JOKES = 5


@dataclass(frozen=True)
class GameNow:
    name: str
    minutes: float
    unlocked: Optional[int] = None      # None = not asked yet, which is not the same as 0


@dataclass(frozen=True)
class Now:
    """What the program knows at this moment. ``games`` is None until the library is there."""
    games: Optional[dict[int, GameNow]] = None
    running: int = 0                    # games idling for playtime
    unlocking: int = 0                  # games in the achievements run
    waiting: int = 0                    # still in the queue for playtime
    claimed: frozenset[str] = frozenset()       # everything ever claimed: "a<AppID>" / "s<SubID>"


@dataclass(frozen=True)
class Report:
    since: float
    until: float
    minutes: float = 0.0
    played: int = 0                     # games with new playtime
    top: tuple[tuple[str, float], ...] = ()
    total_minutes: float = 0.0
    library: bool = True                # False: the library could not be read, hours are unknown
    free: int = 0
    free_names: tuple[str, ...] = ()
    unlocked: int = 0
    errors: dict[str, int] = field(default_factory=dict)
    error_games: tuple[str, ...] = ()
    running: int = 0
    unlocking: int = 0
    waiting: int = 0

    @property
    def empty(self) -> bool:
        return self.minutes < 1 and not (self.free or self.unlocked or self.errors)


# -- options ---------------------------------------------------------------------------------
def options_from(source: Any) -> dict[str, Any]:
    """All ``morning_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            value = int(float(get(key, default)))
        except (TypeError, ValueError, OverflowError):
            value = default
        out[key] = max(low, min(high, value))
    for key, allowed in (("morning_days", DAYS), ("morning_parts", PARTS)):
        wanted = get(key, None)
        out[key] = ([x for x in allowed if any(x == w and not isinstance(w, bool) for w in wanted)]
                    if isinstance(wanted, (list, tuple)) else list(allowed))
    return out


def _at(day: dt.date, opts: dict[str, Any]) -> dt.datetime:
    return dt.datetime(day.year, day.month, day.day, opts["morning_hour"], opts["morning_minute"])


def next_time(opts: dict[str, Any], now: dt.datetime, sent: str = "") -> Optional[dt.datetime]:
    """When the next report is planned, None = never."""
    if not opts["morning_enabled"]:
        return None
    for ahead in range(8):
        day = now.date() + dt.timedelta(days=ahead)
        at = _at(day, opts)
        if day.weekday() in opts["morning_days"] and day.isoformat() != sent and (at > now or is_due(opts, now, sent)):
            return at
    return None


def is_due(opts: dict[str, Any], now: dt.datetime, sent: str = "") -> bool:
    """``sent`` = the day of the last report. A PC that was asleep may be late, but not endlessly."""
    today = now.date()
    if not opts["morning_enabled"] or today.weekday() not in opts["morning_days"] or today.isoformat() == sent:
        return False
    late = now - _at(today, opts)
    return dt.timedelta(0) <= late <= max(dt.timedelta(hours=opts["morning_late_hours"]), LATE_LEAST)


# -- numbers -----------------------------------------------------------------------------------
def _number(value: Any) -> float:
    ok = isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
    return float(value) if ok else 0.0


def _numbers(raw: Any) -> dict[int, float]:
    return {int(k): _number(v) for k, v in raw.items() if str(k).isdecimal()} if isinstance(raw, dict) else {}


def _names(raw: Any) -> list[str]:
    return [str(x) for x in raw][:NAMES_KEPT] if isinstance(raw, list) else []


def report_from(raw: Any) -> Optional[Report]:
    """The last report out of the file."""
    if not isinstance(raw, dict) or _number(raw.get("until")) <= 0:
        return None
    top = [(str(r[0]), _number(r[1])) for r in raw.get("top") or [] if isinstance(r, list) and len(r) == 2]
    errors = raw.get("errors")
    whole = {k: int(_number(raw.get(k))) for k in ("played", "free", "unlocked", "running", "unlocking", "waiting")}
    return Report(_number(raw.get("since")), _number(raw.get("until")), _number(raw.get("minutes")), top=tuple(top),
                  total_minutes=_number(raw.get("total_minutes")), library=raw.get("library") is not False,
                  free_names=tuple(_names(raw.get("free_names"))), error_games=tuple(_names(raw.get("error_games"))),
                  errors={k: int(_number(errors.get(k))) for k in problems.KINDS if _number(errors.get(k)) > 0}
                  if isinstance(errors, dict) else {}, **whole)


class Diary:
    """Keeps the picture of the last report and the errors since then, one page per account."""

    def __init__(self, path: Callable[[], Path], clock: Callable[[], dt.datetime] = dt.datetime.now) -> None:
        self.path, self.clock = path, clock
        self._lock = threading.RLock()

    # -- file ----------------------------------------------------------------------------------
    def _load(self) -> dict[str, Any]:
        return safe_store.read_json(self.path(), default={}, expect=dict)

    def page(self, account: str) -> dict[str, Any]:
        accounts = self._load().get("accounts")
        page = accounts.get(account) if isinstance(accounts, dict) else None
        return page if isinstance(page, dict) else {}

    def _write(self, account: str, page: dict[str, Any]) -> None:
        data = self._load()
        accounts = data.get("accounts")
        accounts = {k: v for k, v in accounts.items() if isinstance(v, dict)} if isinstance(accounts, dict) else {}
        accounts[account] = page
        safe_store.atomic_write_json(self.path(), {"accounts": accounts})

    def last(self, account: str) -> Optional[Report]:
        return report_from(self.page(account).get("report"))

    def sent(self, account: str) -> str:
        return str(self.page(account).get("sent") or "")

    # -- while the program works -----------------------------------------------------------------
    def follow(self, account: str, now: Now, found: Iterable[tuple[str, str]] = ()) -> None:
        """Every few minutes: learn games that are new here and keep the errors.

        A game that shows up in between (bought, borrowed, just claimed) begins with the hours it has
        at that moment, else its old hours would be sold as last night's work."""
        with self._lock:
            page, changed = dict(self.page(account)), False
            stamp = self.clock().timestamp()
            if not 0 < _number(page.get("since")) <= stamp:       # first time, or the clock was put back
                page = {"since": stamp, "sent": page.get("sent", ""), "report": page.get("report")}
                changed = True
            if now.games is not None:
                minutes, unlocked = _numbers(page.get("minutes")), _numbers(page.get("unlocked"))
                new = {a: round(g.minutes, 1) for a, g in now.games.items() if a not in minutes}
                fresh = {a: g.unlocked for a, g in now.games.items() if g.unlocked is not None and a not in unlocked}
                if new or fresh:
                    page["minutes"], page["unlocked"] = {**minutes, **new}, {**unlocked, **fresh}
                    changed = True
            if not isinstance(page.get("claimed"), list):
                page["claimed"], changed = sorted(now.claimed), True
            for kind, name in found:
                errors = page["errors"] = dict(page.get("errors") or {})
                errors[kind] = int(_number(errors.get(kind))) + 1
                names = _names(page.get("error_games"))
                if kind == problems.GAME and name and name not in names:
                    names.append(name)
                page["error_games"], changed = names[:NAMES_KEPT], True
            if changed:
                self._write(account, page)

    # -- the report ------------------------------------------------------------------------------
    def compare(self, account: str, now: Now) -> Optional[Report]:
        """The report as of now; nothing is saved. None = there is no picture to compare with yet."""
        page = self.page(account)
        since, until = _number(page.get("since")), self.clock().timestamp()
        if not 0 < since <= until:
            return None
        minutes, unlocked = _numbers(page.get("minutes")), _numbers(page.get("unlocked"))
        games = now.games or {}
        gained = {a: g.minutes - minutes.get(a, g.minutes) for a, g in games.items()}
        gained = {a: m for a, m in gained.items() if m >= 1}
        ach = sum(max(0, g.unlocked - int(unlocked.get(a, g.unlocked))) for a, g in games.items()
                  if g.unlocked is not None)
        old = page.get("claimed")
        claimed = now.claimed - {str(x) for x in old} if isinstance(old, list) else frozenset()
        apps, subs = ({c[1:] for c in claimed if c[0] == kind} for kind in "as")
        known = sorted(games[int(a)].name for a in apps if int(a) in games)
        errors = page.get("errors")
        top = sorted(gained, key=lambda a: (-gained[a], games[a].name.lower()))
        return Report(
            since, until, round(sum(gained.values()), 1), len(gained),
            tuple((games[a].name, round(gained[a], 1)) for a in top[:LIMITS["morning_top"][2]]),
            round(sum(g.minutes for g in games.values()), 1), now.games is not None,
            max(len(apps), len(subs)), tuple(known[:NAMES_KEPT]), ach,
            {k: int(_number(errors.get(k))) for k in problems.KINDS if _number(errors.get(k)) > 0}
            if isinstance(errors, dict) else {},
            tuple(_names(page.get("error_games"))), now.running, now.unlocking, now.waiting)

    def close(self, account: str, now: Now, report: Optional[Report]) -> None:
        """The report is out (or skipped): today is done and the next one starts from here."""
        with self._lock:
            page = self.page(account)
            clock = self.clock()
            fresh: dict[str, Any] = {"since": clock.timestamp(), "sent": clock.date().isoformat(),
                                     "claimed": sorted(now.claimed), "errors": {}, "error_games": []}
            if now.games is None:       # without a library the old picture stays, the hours come tomorrow
                fresh.update({k: page[k] for k in ("minutes", "unlocked", "since") if k in page})
            else:
                fresh["minutes"] = {a: round(g.minutes, 1) for a, g in now.games.items()}
                kept = {a: n for a, n in _numbers(page.get("unlocked")).items() if a in now.games}
                fresh["unlocked"] = {**kept, **{a: g.unlocked for a, g in now.games.items() if g.unlocked is not None}}
            fresh["report"] = _as_json(report) if report is not None else page.get("report")
            self._write(account, fresh)

    def skip_today(self, account: str) -> None:
        with self._lock:
            self._write(account, {**self.page(account), "sent": self.clock().date().isoformat()})


def _as_json(r: Report) -> dict[str, Any]:
    out = {k: getattr(r, k) for k in r.__dataclass_fields__}
    return {**out, "top": [list(x) for x in r.top], "free_names": list(r.free_names),
            "error_games": list(r.error_games)}


# -- text ------------------------------------------------------------------------------------------
Tr = Callable[..., str]


def lines(t: Tr, r: Report, opts: dict[str, Any], num: Callable[[float], str], *, names: bool = True) -> list[str]:
    """The report, one line per topic. ``names=False`` leaves every game name out."""
    parts, top = opts["morning_parts"], opts["morning_top"]

    def hours(minutes: float) -> str:
        return num(round(minutes / 60, 1))

    def some(items: Iterable[str]) -> str:
        got = list(items)
        return ", ".join(got[:top]) + (" …" if len(got) > top else "")

    out = []
    if HOURS in parts:
        out.append("⏱ " + (t("mr_hours", hours=hours(r.minutes), games=num(r.played)) if r.library else t("mr_no_library")))
    if GAMES in parts and names and r.top:
        out.append("🎮 " + t("mr_games", names=", ".join(f"{n} (+{hours(m)} h)" for n, m in r.top[:top])))
    if FREE in parts:
        text = t("mr_free", count=num(r.free))
        out.append("🎁 " + (f"{text} ({some(r.free_names)})" if names and r.free_names else text))
    if ACH in parts and (r.library or r.unlocked):
        out.append("🏆 " + t("mr_ach", count=num(r.unlocked)))
    if ERRORS in parts:
        for kind, count in r.errors.items():
            text = t("mr_err_" + kind, count=num(count))
            more = some(r.error_games) if kind == problems.GAME and names else ""
            out.append("⚠ " + (f"{text} ({more})" if more else text))
        if not r.errors:
            out.append("✅ " + t("mr_no_errors"))
    if NOW in parts:
        out.append("▶ " + t("mr_now", running=num(r.running + r.unlocking), waiting=num(r.waiting))
                   if r.running or r.unlocking else "⏸ " + t("mr_now_nothing"))
    if TOTAL in parts and r.library:
        out.append("Σ " + t("mr_total", hours=num(round(r.total_minutes / 60))))
    if JOKE in parts and r.library:
        which = 0 if r.minutes < 1 else 1 + dt.date.fromtimestamp(r.until).toordinal() % (JOKES - 1)
        out.append("☕ " + t(f"mr_joke_{which}", days=num(round(r.minutes / 1440, 1))))
    return out
