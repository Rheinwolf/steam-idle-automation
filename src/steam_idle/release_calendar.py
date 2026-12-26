"""When the games of the Steam wishlist come out (v5.1.9) – no window in here.

Steam knows a planned day for some games, only a month, a quarter or a year for others, and for the rest just
"coming soon". The calendar never makes a day out of less: such games stand below the month or in the list.

Asked are the wishlist (``IWishlistService/GetWishlist``) and the public store data (``IStoreBrowseService/GetItems``),
both without a sign-in. What was known last time stays in ``release_calendar.json``, so a changed date is noticed.
"""
from __future__ import annotations

import datetime as dt
import json
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import safe_store, wishlist
from .debug_log import dlog_warn

STATE_FILE = "release_calendar.json"
DAY, MONTH, QUARTER, YEAR, OPEN = PRECISIONS = ("day", "month", "quarter", "year", "open")
SHOWN_AS = {"date_full": DAY, "date_month": MONTH, "date_quarter": QUARTER, "date_year": YEAR}
SOON, OUT, MOVED, DATED = NOTICES = ("soon", "out", "moved", "dated")
NET, EMPTY, NO_ID = "net", "empty", "noid"
ERRORS = {NET: "wish_error", EMPTY: "wish_empty", NO_ID: "wish_no_steamid"}     # code: its text
VIEWS, WEEK_STARTS = ("month", "list"), ("auto", "monday", "sunday")
RETRY = 3600.0              # after an error, and while a game is late
LATE = 86400.0              # so long after its hour a game that is still "coming" is asked about more often
ON_TIME = 180.0
KEEP = 400 * 86400.0        # how long told marks are remembered
GAME = 0                    # Steam's kind of a store page; everything else is an extra (DLC, software, soundtrack …)

SWITCHES = {"cal_on": True, "cal_extras": True, "cal_early": True, "cal_rough": True, "cal_undated": True,
            "cal_on_time": True, "cal_desktop": True, "cal_phone": True}
# key: (default, lowest, highest)
LIMITS = {"cal_hours": (12, 1, 168), "cal_days_before": (1, 1, 60), "cal_days_first": (0, 0, 180),
          "cal_from_hour": (9, 0, 23), "cal_past_days": (30, 0, 365)}
CHOICES = {"cal_view": (VIEWS, "month"), "cal_week": (WEEK_STARTS, "auto")}


def options_from(source: Any) -> dict[str, Any]:
    """All ``cal_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, (allowed, default) in CHOICES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, str) and value in allowed else default
    value = get("cal_tell", NOTICES)
    out["cal_tell"] = [n for n in NOTICES if n in value] if isinstance(value, (list, tuple)) else list(NOTICES)
    return out


@dataclass(frozen=True)
class Entry:
    """One game. ``stamp`` is Steam's moment, or the last day of the month, quarter or year it names."""
    appid: int
    name: str
    precision: str = OPEN
    stamp: float = 0.0
    coming: bool = True
    early: bool = False         # begins (or began) as Early Access
    extra: bool = False         # not a game of its own

    @property
    def url(self) -> str:
        return wishlist.STORE_APP_URL.format(appid=self.appid)

    @property
    def day(self) -> Optional[dt.date]:
        """The day it comes out here, or the last day of the named span; ``None`` without any date."""
        if self.precision == OPEN:
            return None
        try:
            if self.precision == DAY:
                return dt.datetime.fromtimestamp(self.stamp).date()
            return dt.datetime.fromtimestamp(self.stamp, dt.timezone.utc).date()
        except (OverflowError, OSError, ValueError):
            return None

    @property
    def first(self) -> Optional[dt.date]:
        """The first day of the span."""
        day = self.day
        if day is None or self.precision == DAY:
            return day
        month = {MONTH: day.month, QUARTER: (day.month - 1) // 3 * 3 + 1, YEAR: 1}[self.precision]
        return dt.date(day.year, month, 1)


def date_text(e: Entry) -> str:
    """``2027-01-15``, ``2027-01``, ``2027 Q1``, ``2027`` or nothing."""
    day = e.day
    if day is None:
        return ""
    return {DAY: day.isoformat(), MONTH: f"{day:%Y-%m}", QUARTER: f"{day.year} Q{(day.month + 2) // 3}",
            YEAR: str(day.year)}[e.precision]


# -- reading Steam -----------------------------------------------------------------------------------
class SourceError(Exception):
    """``code``: net, empty or noid."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


def request_url(appids: Iterable[int], country: str, language: str) -> str:
    payload = {"ids": [{"appid": int(a)} for a in appids],
               "context": {"language": language, "country_code": country or "US"},
               "data_request": {"include_release": True}}
    return f"{wishlist.ITEMS_URL}?input_json={urllib.parse.quote(json.dumps(payload, separators=(',', ':')))}"


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _num(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


def parse_entry(row: Any) -> Optional[Entry]:
    """One ``store_items`` row; ``None`` for pages Steam does not show (hidden, removed, not sold here)."""
    row = _dict(row)
    release, name = _dict(row.get("release")), " ".join(str(row.get("name") or "").split())[:120]
    appid = int(_num(row.get("appid") or row.get("id")))
    if appid <= 0 or not name:
        return None
    coming = release.get("is_coming_soon") is True or row.get("is_coming_soon") is True
    stamp = max(0.0, _num(release.get("steam_release_date")))
    precision = SHOWN_AS.get(str(release.get("coming_soon_display")), OPEN) if coming else DAY
    if not stamp:
        precision = OPEN
    return Entry(appid, name, precision, stamp if precision != OPEN else 0.0, coming,
                 release.get("is_early_access") is True, _num(row.get("type")) != GAME)


@dataclass(frozen=True)
class Answer:
    """What Steam said: the wishlist, what is known about its games, and which games got no answer."""
    steam_id: str
    wished: frozenset[int]
    entries: tuple[Entry, ...]
    missing: frozenset[int] = frozenset()


def look(steam_id: str, api_key: str, country: str, language: str, *, opener: Callable[..., Any] = urllib.request.urlopen,
         rest: Callable[[float], Any] = lambda _s: None, stopped: Callable[[], bool] = lambda: False) -> Answer:
    """Asks for the wishlist and for its games, 50 at a time. Raises :class:`SourceError`."""
    if not steam_id:
        raise SourceError(NO_ID)
    wish = wishlist.fetch_wishlist(steam_id, api_key, opener)
    if wish is None:
        raise SourceError(NET)
    if not wish:
        raise SourceError(EMPTY)
    ids = [w.appid for w in wish]
    entries: list[Entry] = []
    missing: set[int] = set()
    for i in range(0, len(ids), wishlist.BATCH):
        chunk = ids[i:i + wishlist.BATCH]
        if i:
            rest(0.5)
        if stopped():
            missing.update(ids[i:])
            break
        try:
            data = wishlist._get_json(request_url(chunk, country, language), opener)
            rows = _dict(_dict(data).get("response")).get("store_items")
            if not isinstance(rows, list):
                raise ValueError("no store_items")
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            dlog_warn("calendar", f"{len(chunk)} games: {exc.__class__.__name__}")
            missing.update(chunk)
            continue
        entries += [e for e in map(parse_entry, rows) if e is not None]
    if len(missing) == len(ids):
        raise SourceError(NET)
    return Answer(steam_id, frozenset(ids), tuple(entries), frozenset(missing))


# -- what is remembered --------------------------------------------------------------------------------
@dataclass(frozen=True)
class News:
    kind: str
    entry: Entry
    before: str = ""            # the date that was named until now
    days: int = 0               # days until it comes out


class Memory:
    """``release_calendar.json``. Belongs to one thread; the window only gets :class:`Row`."""

    def __init__(self, path: Path) -> None:
        self.path = path
        data = _dict(safe_store.read_json(path, {}, expect=dict))
        self.steam_id = str(data.get("steam_id") or "")
        self.checked = _num(data.get("checked"))        # last try
        self.good = _num(data.get("good"))              # last answer
        self.error = data.get("error") if data.get("error") in ERRORS else ""
        self.wished = int(_num(data.get("wished")))
        self.entries: dict[int, Entry] = {}
        for key, row in _dict(data.get("games")).items():
            entry = self._entry(key, row)
            if entry is not None:
                self.entries[entry.appid] = entry
        self.told = {str(k): _num(v) for k, v in _dict(data.get("told")).items()}
        self.muted = {int(k): _num(v) for k, v in _dict(data.get("muted")).items() if str(k).isdigit()}

    @staticmethod
    def _entry(key: Any, row: Any) -> Optional[Entry]:
        row = _dict(row)
        name = str(row.get("name") or "")[:120]
        if not str(key).isdigit() or not name or row.get("precision", OPEN) not in PRECISIONS:
            return None
        return Entry(int(key), name, row.get("precision", OPEN), _num(row.get("stamp")), row.get("coming") is not False,
                     row.get("early") is True, row.get("extra") is True)

    def save(self) -> None:
        usual = {f.name: f.default for f in fields(Entry)}
        games = {str(a): {k: v for k, v in asdict(e).items() if k != "appid" and v != usual[k]}
                 for a, e in sorted(self.entries.items())}
        try:
            safe_store.atomic_write_json(self.path, {
                "steam_id": self.steam_id, "checked": self.checked, "good": self.good, "error": self.error,
                "wished": self.wished, "games": games, "told": self.told, "muted": {str(k): v for k, v in self.muted.items()}})
        except OSError as exc:
            dlog_warn("calendar", f"state not saved: {exc.__class__.__name__}")

    def fits(self, steam_id: str) -> bool:
        """Is this the list of that account? Without a number in the settings the last one counts."""
        return not steam_id or not self.steam_id or self.steam_id == steam_id

    def answer(self, found: Any, now: float) -> list[News]:
        """``found`` = the :class:`Answer`, or the code of the error. Returns what has changed since last time."""
        self.checked = now
        if isinstance(found, str):
            self.error = found
            return []
        known = self.entries if self.steam_id == found.steam_id else {}
        self.error, self.good, self.steam_id, self.wished = NET if found.missing else "", now, found.steam_id, len(found.wished)
        fresh = {a: known[a] for a in found.missing if a in known}
        news = []
        for e in found.entries:
            old = known.get(e.appid)
            # Most wishes came out long ago: they are not kept, so a big wishlist stays a small file.
            if not e.coming and (old is None or not old.coming) and now - e.stamp > LIMITS["cal_past_days"][2] * 86400:
                continue
            fresh[e.appid] = e
            if old is not None and (one := changed(old, e)) is not None:
                news.append(one)
        self.entries = fresh
        self.told = {k: v for k, v in self.told.items() if now - v < KEEP}
        self.muted = {a: v for a, v in self.muted.items() if a in fresh or now - v < KEEP}
        return news


def changed(old: Entry, new: Entry) -> Optional[News]:
    """What is new about a game that was already known."""
    before, after = date_text(old), date_text(new)
    if old.coming and not new.coming:
        return News(OUT, new, before)
    if not new.coming or before == after:
        return None
    if new.precision == DAY and old.precision != DAY or not before:
        return News(DATED, new, before)
    return News(MOVED, new, before)


# -- what is shown and told ----------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    entry: Entry
    days: Optional[int] = None      # until the day itself; None without an exact day
    muted: bool = False

    @property
    def out(self) -> bool:
        return not self.entry.coming


def wanted(e: Entry, o: dict[str, Any]) -> bool:
    return (o["cal_extras"] or not e.extra) and (o["cal_early"] or not e.early)


def rows(m: Memory, o: dict[str, Any], now: float) -> list[Row]:
    """What comes next first, then what has no exact day, at the end what is already out."""
    today, out = dt.datetime.fromtimestamp(now).date(), []
    for e in m.entries.values():
        if not wanted(e, o):
            continue
        if e.coming:
            if e.precision == OPEN and not o["cal_undated"] or e.precision in (MONTH, QUARTER, YEAR) and not o["cal_rough"]:
                continue
        elif now - e.stamp > o["cal_past_days"] * 86400:
            continue
        out.append(Row(e, (e.day - today).days if e.precision == DAY and e.day else None, e.appid in m.muted))
    return sorted(out, key=_order)


def _order(r: Row) -> tuple:
    day = r.entry.day or dt.date.max
    when = -day.toordinal() if r.out else day.toordinal()
    return r.out, when, PRECISIONS.index(r.entry.precision), r.entry.name.casefold()


def reminders(m: Memory, o: dict[str, Any], now: float) -> list[News]:
    """Games whose day is close. They count as told from here on; a new date rings again."""
    here = dt.datetime.fromtimestamp(now)
    if SOON not in o["cal_tell"] or here.hour < o["cal_from_hour"]:
        return []
    out = []
    steps = sorted({o["cal_days_before"], o["cal_days_first"]} - {0})
    for r in rows(m, o, now):
        if r.out or r.muted or r.days is None or not 0 <= r.days <= steps[-1]:
            continue
        step = next(s for s in steps if r.days <= s)
        # Each step on its own: "in 14 days" and "tomorrow" are two reminders of the same date.
        key = f"{r.entry.appid}:{date_text(r.entry)}:"
        if any(key + str(s) in m.told for s in steps if s <= step):
            continue
        m.told[key + str(step)] = now
        out.append(News(SOON, r.entry, days=r.days))
    return out


def worth_telling(m: Memory, o: dict[str, Any], news: Iterable[News]) -> list[News]:
    return [n for n in news if n.kind in o["cal_tell"] and wanted(n.entry, o) and n.entry.appid not in m.muted]


def due(m: Memory, o: dict[str, Any], now: float) -> bool:
    """Is it time to ask Steam?"""
    if not o["cal_on"]:
        return False
    if m.checked > now:         # the clock was wrong once
        return True
    wait, since = o["cal_hours"] * 3600.0, now - m.checked
    if m.error in (NET, NO_ID):
        wait = min(wait, RETRY)
    if o["cal_on_time"]:
        for e in m.entries.values():
            if e.coming and e.precision == DAY and wanted(e, o) and e.stamp + ON_TIME <= now < e.stamp + LATE:
                if m.checked < e.stamp + ON_TIME:       # its hour has struck
                    return True
                wait = min(wait, RETRY)
    return since >= wait


# -- the calendar file ---------------------------------------------------------------------------------
def _ics(text: str) -> str:
    return text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line: str) -> str:
    """RFC 5545: no line longer than 75 bytes, and no character cut in half."""
    out, size = "", 0
    for char in line:
        width = len(char.encode("utf-8"))
        if size + width > 74:
            out, size = out + "\r\n ", 1
        out, size = out + char, size + width
    return out


def to_ics(found: Iterable[Row], title: str, now: float) -> str:
    """The games with an exact day as whole-day entries for Google Calendar, Outlook, the phone …"""
    stamp = dt.datetime.fromtimestamp(now, dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Steam Idle Automation//Release calendar//EN",
             "CALSCALE:GREGORIAN", f"X-WR-CALNAME:{_ics(title)}"]
    for r in found:
        e = r.entry
        if e.precision != DAY or e.day is None:
            continue
        # The same UID every time: a second import moves the entry instead of adding another one.
        lines += ["BEGIN:VEVENT", f"UID:steam-app-{e.appid}@steam-idle-automation", f"DTSTAMP:{stamp}",
                  f"DTSTART;VALUE=DATE:{e.day:%Y%m%d}", f"DTEND;VALUE=DATE:{e.day + dt.timedelta(days=1):%Y%m%d}",
                  f"SUMMARY:{_ics(e.name)}", f"URL:{e.url}", f"DESCRIPTION:{_ics(e.url)}", "TRANSP:TRANSPARENT", "END:VEVENT"]
    return "".join(_fold(line) + "\r\n" for line in (*lines, "END:VCALENDAR"))
