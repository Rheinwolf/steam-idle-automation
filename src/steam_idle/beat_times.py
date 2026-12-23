"""Playthrough times as the idle target: run each game as long as people need to finish it (v4.0.7).

HowLongToBeat has no public interface and turns programs away, so this module does not read that
site. The times come from two places instead:

* **IGDB** (igdb.com, owned by Twitch) – an official, free interface with the average time for the
  story, the story with extras and 100 %. It allows storing the answers. The user needs an own
  Client ID and Client Secret from the Twitch developer console.
* **own times** – typed in per game (right click) or imported as CSV, e.g. looked up by hand on
  HowLongToBeat. An own time always wins.

IGDB is asked in two steps: Steam AppID -> IGDB game (``external_games``), then IGDB game -> times
(``game_time_to_beats``, in seconds). The answers are kept in ``beat_times`` of ``steam_cache.db``,
also "IGDB knows nothing about this one", so a normal start asks for nothing. Own times live in
``own_times.json``. Both are shared with the Flutter app (``core/beat_times.dart``).
"""

from __future__ import annotations

import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, price_target, safe_store

KIND_MAIN, KIND_EXTRA, KIND_FULL = "main", "extra", "full"
KINDS = (KIND_MAIN, KIND_EXTRA, KIND_FULL)
MISSING_SKIP, MISSING_FIXED = "skip", "fixed"
MISSING = (MISSING_SKIP, MISSING_FIXED)

# setting -> default; the same keys and values in the Flutter app
DEFAULTS: dict[str, Any] = {
    "beat_kind": KIND_MAIN,          # which of the three times
    "beat_next_best": True,          # that time is unknown: take the closest other one
    "beat_factor": 100,              # percent of the time
    "beat_extra_hours": 0.0,         # added on top
    "beat_min_hours": 0.0,           # never less than this
    "beat_max_hours": 0.0,           # never more than this, 0 = no limit
    "beat_min_reports": 1,           # ignore times that fewer players reported
    "beat_missing": MISSING_SKIP,    # games without a time: skip | fixed (the fixed target playtime)
    "beat_column": True,             # show the times in the library
    "beat_cache_days": 30,           # ask IGDB again after this many days
}
LIMITS = {"beat_factor": (1, 1000), "beat_extra_hours": (0.0, 10_000.0), "beat_min_hours": (0.0, 100_000.0),
          "beat_max_hours": (0.0, 100_000.0), "beat_min_reports": (1, 1000), "beat_cache_days": (1, 365)}

CACHE_FILE_NAME = "beat_times.json"
OWN_FILE_NAME = "own_times.json"
TOKEN_URL = "https://id.twitch.tv/oauth2/token"
API_URL = "https://api.igdb.com/v4/"
KEY_PAGE = "https://dev.twitch.tv/console/apps"
LOOKUP_PAGE = "https://howlongtobeat.com/?q="
STEAM_SOURCE = 1                     # external_game_source of Steam
MAX_ROWS = 500                       # IGDB's limit per answer
ID_BATCH = 200                       # AppIDs per question; one AppID can belong to several entries
PAUSE_SECONDS = 0.3                  # IGDB allows four questions per second
# the closest other time when the wanted one is unknown
_CLOSEST = {KIND_MAIN: (KIND_EXTRA, KIND_FULL), KIND_EXTRA: (KIND_MAIN, KIND_FULL), KIND_FULL: (KIND_EXTRA, KIND_MAIN)}

ERR_NO_KEY, ERR_LOGIN, ERR_NETWORK = "no_key", "login", "network"


class BeatError(Exception):
    """``code`` is one of the ERR_ values; the windows turn it into a text."""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code = code


@dataclass
class BeatTime:
    """Hours of one game; ``None`` = unknown. ``fetched`` is when IGDB was asked."""

    main: Optional[float] = None
    extra: Optional[float] = None
    full: Optional[float] = None
    reports: int = 0
    fetched: float = 0.0

    def known(self) -> bool:
        return any(getattr(self, k) for k in KINDS)


# -- settings --------------------------------------------------------------------------
def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if key in LIMITS:
            low, high = LIMITS[key]
            try:
                number = float(value)
                if number != number:
                    raise ValueError
                value = type(default)(max(low, min(high, number)))
            except (TypeError, ValueError, OverflowError):
                value = default
        elif isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        elif value not in (KINDS if key == "beat_kind" else MISSING):
            value = default
        out[key] = value
    return out


def is_beat(mode: object) -> bool:
    return price_target.normalize_mode(mode) == price_target.TARGET_BEAT


def has_key(settings: Any) -> bool:
    return bool(str(settings.igdb_client_id or "").strip() and str(settings.igdb_client_secret or "").strip())


# -- hours of one game -----------------------------------------------------------------
def pick(entry: Optional[BeatTime], opts: Mapping[str, Any]) -> tuple[Optional[float], str]:
    """The time the options ask for and which of the three it is."""
    if entry is None or entry.reports < opts["beat_min_reports"]:
        return None, ""
    wanted = opts["beat_kind"]
    for kind in (wanted, *(_CLOSEST[wanted] if opts["beat_next_best"] else ())):
        hours = getattr(entry, kind)
        if hours:
            return hours, kind
    return None, ""


def base_hours(appid: int, times: Mapping[int, BeatTime], own: Mapping[int, float],
               opts: Mapping[str, Any]) -> Optional[float]:
    """The plain playthrough time (what the library column shows), without factor and limits."""
    return own.get(appid) or pick(times.get(appid), opts)[0]


def target_hours(base: Optional[float], opts: Mapping[str, Any]) -> Optional[float]:
    if not base or base <= 0:
        return None
    hours = max(base * opts["beat_factor"] / 100 + opts["beat_extra_hours"], opts["beat_min_hours"])
    if opts["beat_max_hours"] > 0:
        hours = min(hours, opts["beat_max_hours"])
    return round(hours, 4)


def compute_targets(appids: Iterable[int], times: Mapping[int, BeatTime], own: Mapping[int, float],
                    opts: Mapping[str, Any]) -> dict[int, Optional[float]]:
    return {a: target_hours(base_hours(a, times, own, opts), opts) for a in appids}


def full_hours(cache_dir: Path) -> dict[int, float]:
    """All stored 100 % times in hours, without asking anybody. For other features (quickest 100 %).

    Own times are left out: they do not say which of the three times they are.
    """
    return {a: e.full for a, e in load_cache(Path(cache_dir) / CACHE_FILE_NAME).items() if e.full}


# -- what the library column shows -------------------------------------------------------
_shown: dict[int, float] = {}
_known: dict[int, BeatTime] = {}


def set_shown(hours: Mapping[int, Optional[float]], times: Optional[Mapping[int, BeatTime]] = None) -> None:
    global _shown, _known
    _shown, _known = {a: h for a, h in hours.items() if h}, dict(times or {})


def any_shown() -> bool:
    return bool(_shown)


def shown(appid: int) -> float:
    """Playthrough time for the column; ``0`` = unknown."""
    return _shown.get(appid, 0.0)


def text(hours: Optional[float]) -> str:
    return f"{hours:,.1f}" if hours else "–"


def tip(t: Callable[..., str], appid: int) -> str:
    """All three times of one game for the tooltip; "" = nothing known."""
    entry = _known.get(appid)
    if entry is None or not entry.known():
        return ""
    return t("beat_tip", **{k: text(getattr(entry, k)) for k in KINDS}) + "\nIGDB.com"


# -- files -----------------------------------------------------------------------------
def _hours(value: object) -> Optional[float]:
    try:
        number = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return number if 0 < number < 1e6 else None


def load_cache(path: Path) -> dict[int, BeatTime]:
    try:
        raw = cache_store.load(path, {})
    except (OSError, ValueError):
        return {}
    apps = raw.get("apps") if isinstance(raw, dict) else None
    out: dict[int, BeatTime] = {}
    for key, v in (apps.items() if isinstance(apps, dict) else ()):
        if not isinstance(v, dict):
            continue
        try:
            out[int(key)] = BeatTime(_hours(v.get("main")), _hours(v.get("extra")), _hours(v.get("full")),
                                     int(v.get("n") or 0), float(v.get("t") or 0))
        except (TypeError, ValueError):
            continue
    return out


def save_cache(path: Path, times: Mapping[int, BeatTime]) -> None:
    apps = {str(a): {"main": e.main, "extra": e.extra, "full": e.full, "n": e.reports, "t": round(e.fetched, 1)}
            for a, e in sorted(times.items())}
    cache_store.save(path, {"version": 1, "apps": apps})


def load_own(path: Path) -> dict[int, float]:
    """The user's own times; a damaged file falls back to its ``.bak`` copy like the other lists."""
    apps = safe_store.read_json(path, {}, expect=dict).get("apps")
    out = {}
    for key, value in (apps.items() if isinstance(apps, dict) else ()):
        hours = _hours(value)
        if hours and str(key).isdigit():
            out[int(key)] = hours
    return out


def save_own(path: Path, own: Mapping[int, float]) -> None:
    safe_store.atomic_write_json(path, {"version": 1, "apps": {str(a): round(h, 2) for a, h in sorted(own.items())
                                                               if h > 0}}, indent=1)


_FRACTIONS = {"½": ".5", "¼": ".25", "¾": ".75"}


def parse_hours(value: str) -> Optional[float]:
    """``"12.5"``, ``"12,5 h"``, ``"12½ Hours"``, ``"12h 30m"``, ``"45 min"`` or ``"12:30"`` -> hours."""
    raw = str(value).strip().lower()
    for sign, decimal in _FRACTIONS.items():
        raw = re.sub(r"(\d*)\s*" + sign, lambda m, d=decimal: (m.group(1) or "0") + d, raw)
    clock = re.fullmatch(r"(\d+):([0-5]\d)", raw)
    if clock:
        return _hours(int(clock.group(1)) + int(clock.group(2)) / 60)
    number, minutes = r"(\d+(?:[.,]\d+)?)", r"(\d+)\s*m(?:in(?:utes?|uten)?)?\.?"
    unit = r"\s*(?:h|std|hours?|stunden?)\.?"
    for pattern, parts in ((number + f"(?:{unit})?", (1, 0)), (minutes, (0, 1)), (number + unit + r"\s*" + minutes, (1, 2))):
        found = re.fullmatch(pattern, raw)
        if found:
            hour, minute = (found.group(n) if n else "0" for n in parts)
            return _hours(float(hour.replace(",", ".")) + int(minute) / 60)
    return None


def parse_csv(content: str, names: Optional[Mapping[str, int]] = None) -> tuple[dict[int, float], list[str]]:
    """``appid;hours`` or ``name;hours`` lines, the same rules as for own prices."""
    return price_target.parse_csv(content, names, parse_hours)


# -- IGDB ------------------------------------------------------------------------------
_token: dict[str, Any] = {}
_token_lock = threading.Lock()


def _post(url: str, data: bytes, headers: Mapping[str, str], opener: Callable[..., Any]) -> Any:
    req = urllib.request.Request(url, data=data, method="POST",
                                 headers={"User-Agent": price_target.USER_AGENT, "Accept": "application/json", **headers})
    try:
        with opener(req, timeout=30.0) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        code = ERR_LOGIN if exc.code in (400, 401, 403) else ERR_NETWORK
        raise BeatError(code, f"HTTP {exc.code}") from None    # never the address or the body: they hold the key
    except (OSError, ValueError) as exc:
        raise BeatError(ERR_NETWORK, exc.__class__.__name__) from None


def access_token(client_id: str, secret: str, opener: Callable[..., Any] = urllib.request.urlopen,
                 now: Optional[float] = None) -> str:
    """Twitch hands out a token for about two months; it only stays in memory."""
    client_id, secret = client_id.strip(), secret.strip()
    if not client_id or not secret:
        raise BeatError(ERR_NO_KEY)
    now = time.time() if now is None else now
    with _token_lock:
        if _token.get("for") == (client_id, secret) and _token.get("until", 0) > now:
            return _token["value"]
        form = urllib.parse.urlencode({"client_id": client_id, "client_secret": secret,
                                       "grant_type": "client_credentials"}).encode()
        answer = _post(TOKEN_URL, form, {"Content-Type": "application/x-www-form-urlencoded"}, opener)
        value = str(answer.get("access_token") or "") if isinstance(answer, dict) else ""
        if not value:
            raise BeatError(ERR_LOGIN, "no token")
        _token.update({"for": (client_id, secret), "value": value,
                       "until": now + max(60.0, float(answer.get("expires_in") or 0) - 300.0)})
        return value


def forget_token() -> None:
    with _token_lock:
        _token.clear()


def _whole(value: object) -> int:
    try:
        return int(value)  # type: ignore[call-overload]
    except (TypeError, ValueError):
        return 0


def fetch_times(appids: Iterable[int], client_id: str, secret: str, *,
                opener: Callable[..., Any] = urllib.request.urlopen, now: Optional[float] = None,
                pause: Callable[[float], None] = time.sleep,
                store: Optional[Callable[[dict[int, BeatTime]], None]] = None) -> dict[int, BeatTime]:
    """Ask IGDB for these games; every asked AppID gets an entry (an empty one = IGDB has no time).

    ``store`` gets each finished batch, so an interrupted run keeps what it already has.
    """
    now = time.time() if now is None else now
    ids = sorted(set(appids))
    token = access_token(client_id, secret, opener, now)

    def ask(table: str, query: str) -> list[dict]:
        rows: list[dict] = []
        while True:
            body = f"{query} sort id asc; limit {MAX_ROWS}; offset {len(rows)};"
            answer = _post(API_URL + table, body.encode(), {"Client-ID": client_id.strip(), "Content-Type": "text/plain",
                                                            "Authorization": "Bearer " + token}, opener)
            if not isinstance(answer, list):
                raise BeatError(ERR_NETWORK, "unexpected answer")
            rows += [r for r in answer if isinstance(r, dict)]
            pause(PAUSE_SECONDS)
            if len(answer) < MAX_ROWS:
                return rows

    out: dict[int, BeatTime] = {}
    try:
        for start in range(0, len(ids), ID_BATCH):
            chunk = ids[start:start + ID_BATCH]
            quoted = ",".join(f'"{a}"' for a in chunk)
            games: dict[int, set[int]] = {}      # IGDB game -> AppIDs
            for row in ask("external_games",
                           f"fields game,uid; where external_game_source = {STEAM_SOURCE} & uid = ({quoted});"):
                game, appid = _whole(row.get("game")), _whole(row.get("uid"))
                if game and appid:
                    games.setdefault(game, set()).add(appid)
            batch = {a: BeatTime(fetched=now) for a in chunk}
            wanted = sorted(games)
            for at in range(0, len(wanted), MAX_ROWS):
                numbers = ",".join(map(str, wanted[at:at + MAX_ROWS]))
                for row in ask("game_time_to_beats",
                               f"fields game_id,hastily,normally,completely,count; where game_id = ({numbers});"):
                    entry = BeatTime(*(_hours(_whole(row.get(k)) / 3600) for k in ("hastily", "normally", "completely")),
                                     max(1, _whole(row.get("count"))), now)
                    for appid in games.get(_whole(row.get("game_id")), ()):
                        # one AppID can hang on several entries (editions): the best known one counts
                        if appid in batch and entry.known() and entry.reports > batch[appid].reports:
                            batch[appid] = entry
            out.update(batch)
            if store is not None:
                store(batch)
    except BeatError as exc:
        if exc.code == ERR_LOGIN:
            forget_token()
        raise
    return out


# -- all in one ------------------------------------------------------------------------
@dataclass
class Result:
    targets: dict[int, Optional[float]]
    times: dict[int, BeatTime]
    own: dict[int, float]
    error: str = ""                  # ERR_ value; cached and own times count all the same

    @property
    def known(self) -> int:
        return sum(1 for v in self.targets.values() if v)


def refresh(appids: Iterable[int], cache_dir: Path, data_dir: Path, settings: Any, *, force: bool = False,
            opener: Callable[..., Any] = urllib.request.urlopen, now: Optional[float] = None,
            log: Optional[Callable[[str], None]] = None, pause: Callable[[float], None] = time.sleep,
            show: bool = True) -> Result:
    """Cached and own times, plus what IGDB has to be asked for. Never raises for a failed question.

    ``show=False``: these are not the games of the library, so its column stays as it is.
    """
    opts = options_from(settings)
    now = time.time() if now is None else now
    path = Path(cache_dir) / CACHE_FILE_NAME
    ids = sorted(set(appids))
    times, own, error = load_cache(path), load_own(Path(data_dir) / OWN_FILE_NAME), ""
    age = 0.0 if force else opts["beat_cache_days"] * 86400.0
    stale = [a for a in ids if a not in times or now - times[a].fetched >= age]

    def store(batch: dict[int, BeatTime]) -> None:
        times.update(batch)
        try:
            save_cache(path, {**load_cache(path), **batch})     # another window may have saved meanwhile
        except OSError as exc:
            if log:
                log(f"[beat] cache not saved: {exc}")

    if stale:
        try:
            fetch_times(stale, str(settings.igdb_client_id or ""), str(settings.igdb_client_secret or ""),
                        opener=opener, now=now, pause=pause, store=store)
        except BeatError as exc:
            error = exc.code
            if log and exc.code != ERR_NO_KEY:
                log(f"[beat] IGDB: {exc}")
    if not show:
        pass
    elif opts["beat_column"]:
        set_shown({a: base_hours(a, times, own, opts) for a in ids}, times)
    else:
        set_shown({})
    return Result(compute_targets(ids, times, own, opts), times, own, error)


def summary(t: Callable[..., str], sig: Mapping[str, Any]) -> str:
    """What the target means, for the question while games are running."""
    return t("retarget_sum_beat", kind=t("beat_kind_" + sig["beat_kind"]).split(" (")[0], factor=sig["beat_factor"])


def status(t: Callable[..., str], result: Result) -> str:
    line = t("beat_loaded", known=result.known, total=len(result.targets), own=len(result.own))
    return f"{line} {t('beat_err_' + result.error)}" if result.error else line
