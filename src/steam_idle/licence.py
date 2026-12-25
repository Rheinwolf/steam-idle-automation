"""Games Steam does not start for this account, because it holds no licence for them (v4.1.8).

They end up in the library anyway: a free weekend that is over, a refunded game, or something that was played
once on somebody else's copy. Steam then refuses every connection for that AppID, although it runs and somebody
is signed in. Such a game used to go back to "open" and fail again in every run.

Two sources tell it:

* **free weekend over** – ``packageinfo.vdf`` holds the package of the weekend together with its end. Counts only
  when no other package covers the game. Free promotions carry an end date as well but are kept for good, so only
  packages marked ``freeweekend`` are looked at.
* **refused** – the worker was turned away although Steam answers and is online (``worker.py``, second opinion).
  Remembered in ``licence.json`` per account.

Nothing is unlocked or bypassed: these games are left alone, and they come back by themselves once a licence shows
up or the waiting time is over. Starting one by hand always works and asks Steam again.
"""
from __future__ import annotations

import math
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import safe_store
from .debug_log import dlog_info, dlog_warn

FILE_NAME = "licence.json"
VERSION = 1
NO_LICENCE = "no_licence"        # the hold reason (family.held) and the worker's status word
WEEKEND, REFUSED = "weekend", "refused"

DEFAULTS: dict[str, Any] = {
    "licence_check": True,       # leave out games without a licence
    "licence_retry_days": 7,     # ask Steam again about a refused game after so many days
}
LIMITS = {"licence_retry_days": (1, 365)}
# Refused although a package covers the game (just claimed, region, parental lock): ask again soon.
SOON_SECONDS = 3600.0


@dataclass(frozen=True)
class Refusal:
    at: float                    # when Steam said no
    licensed: bool = False       # a package covered the game at that moment


@dataclass(frozen=True)
class Hold:
    why: str                     # WEEKEND or REFUSED
    since: float                 # end of the weekend, or when Steam said no
    until: float                 # inf = until a licence shows up


_lock = threading.RLock()
_folder: Optional[Path] = None
_account = ""
_licensed: frozenset[int] = frozenset()
_weekends: dict[int, float] = {}
_refused: dict[int, Refusal] = {}
_allowed: set[int] = set()       # tried again on request; until Steam refuses again
_games: frozenset[int] = frozenset()
_options: dict[str, Any] = dict(DEFAULTS)
_holds: dict[int, Hold] = {}


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    check = get("licence_check", True)
    low, high = LIMITS["licence_retry_days"]
    try:
        days = float(get("licence_retry_days", DEFAULTS["licence_retry_days"]))
        days = int(days) if math.isfinite(days) else DEFAULTS["licence_retry_days"]
    except (TypeError, ValueError):
        days = DEFAULTS["licence_retry_days"]
    return {"licence_check": check if isinstance(check, bool) else True,
            "licence_retry_days": max(low, min(high, days))}


# -- packages --------------------------------------------------------------------------------
def weekend_end(package: Any) -> Optional[float]:
    """When the free weekend of this package ends; ``None`` = an ordinary package."""
    extended = package.get("extended") if isinstance(package, Mapping) else None
    if not isinstance(extended, Mapping):
        return None
    try:
        end = int(extended.get("expirytime") or 0)
        return float(end) if int(extended.get("freeweekend") or 0) == 1 and end > 0 else None
    except (TypeError, ValueError):
        return None


# -- the file --------------------------------------------------------------------------------
def _read(path: Path) -> dict[str, dict[int, Refusal]]:
    raw = safe_store.read_json(path, None, expect=dict) or {}
    accounts = raw.get("accounts") if raw.get("version") == VERSION else None
    out: dict[str, dict[int, Refusal]] = {}
    for account, rows in accounts.items() if isinstance(accounts, dict) else ():
        for key, row in rows.items() if isinstance(rows, dict) else ():
            try:
                out.setdefault(str(account), {})[int(key)] = Refusal(float(row["at"]), row.get("licensed") is True)
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
    return out


def _change(edit: Callable[[dict[int, Refusal]], None]) -> None:
    """Apply ``edit`` to what the file says right now: the other app may have written it meanwhile."""
    global _refused
    rows = dict(_refused)
    if _folder is None:
        edit(rows)
        _refused = rows
        return
    path = _folder / FILE_NAME
    data = _read(path)
    before = data.get(_account, {})
    rows = {**rows, **before}
    edit(rows)
    _refused = rows
    if rows == before:
        return
    data[_account] = rows
    try:
        safe_store.atomic_write_json(path, {"version": VERSION, "accounts": {
            account: {str(a): {"at": round(r.at, 3), "licensed": r.licensed} for a, r in sorted(apps.items())}
            for account, apps in sorted(data.items()) if apps}}, keep_backup=False)
    except OSError as exc:
        dlog_warn("lib", f"{FILE_NAME} not saved: {exc.__class__.__name__}")


# -- what is known now -----------------------------------------------------------------------
def set_library(folder: Optional[Path], account: str, licensed: Iterable[int], weekends: Mapping[int, float]) -> None:
    """The packages of this account; called with every library load.

    ``licensed``: AppIDs with an ordinary package, ``weekends``: AppID -> end, covered by free weekends only.
    """
    global _folder, _account, _licensed, _weekends, _refused
    with _lock:
        if account != _account:
            _allowed.clear()
        _folder, _account = Path(folder) if folder is not None else None, account
        _licensed, _weekends = frozenset(licensed), dict(weekends)
        _refused = _read(_folder / FILE_NAME).get(account, {}) if _folder is not None else {}
        bought = {a for a, r in _refused.items() if not r.licensed and a in _licensed}
        if bought:
            _change(lambda rows: [rows.pop(a, None) for a in bought] and None)
        _rebuild()


def update(games: Iterable[Any], settings: Any) -> None:
    """The library or an option has changed. Games borrowed from the family have their own rules."""
    global _games, _options
    with _lock:
        _games = frozenset(g.appid for g in games if g.kind != "family")
        _options = options_from(settings)
        _rebuild()


def _rebuild() -> None:
    global _holds
    holds: dict[int, Hold] = {}
    if _options["licence_check"]:
        for appid, end in _weekends.items():
            if appid in _games and appid not in _allowed:
                holds[appid] = Hold(WEEKEND, end, math.inf)
        for appid, r in _refused.items():
            if appid in _games and appid not in _allowed and appid not in holds:
                wait = SOON_SECONDS if r.licensed else _options["licence_retry_days"] * 86400.0
                holds[appid] = Hold(REFUSED, r.at, r.at + wait)
    _holds = holds


def hold(appid: int, now: Optional[float] = None) -> Optional[Hold]:
    """Why this game is left out at the moment."""
    found = _holds.get(appid)
    if found is None:
        return None
    stamp = time.time() if now is None else now
    return found if found.since <= stamp < found.until else None


def held(appid: int, now: Optional[float] = None) -> str:
    return NO_LICENCE if hold(appid, now) is not None else ""


def note_refused(game: Any, now: Optional[float] = None) -> bool:
    """Steam turned this game away; ``True`` = it is left out from now on."""
    if game.kind == "family" or not _options["licence_check"]:
        return False
    stamp = time.time() if now is None else now
    with _lock:
        _allowed.discard(game.appid)
        licensed = game.appid in _licensed
        _change(lambda rows: rows.__setitem__(game.appid, Refusal(stamp, licensed)))
        global _games
        _games = _games | {game.appid}
        _rebuild()
    dlog_info("lib", f"[{game.appid}] {game.name}: Steam refuses it (package known: {licensed}), left out")
    return True


def refused() -> set[int]:
    """Games Steam has turned away."""
    with _lock:
        return set(_refused)


def retry(appids: Iterable[int]) -> None:
    """Asked for by hand: forget the refusal and let these games run once more."""
    wanted = set(appids)
    with _lock:
        _allowed.update(wanted)
        if wanted & set(_refused):
            _change(lambda rows: [rows.pop(a, None) for a in wanted] and None)
        _rebuild()


def reset() -> None:
    """Forget everything in memory (another account, tests)."""
    global _folder, _account, _licensed, _weekends, _refused, _games, _options, _holds
    with _lock:
        _folder, _account, _licensed, _weekends, _refused = None, "", frozenset(), {}, {}
        _games, _options, _holds = frozenset(), dict(DEFAULTS), {}
        _allowed.clear()


# -- texts -----------------------------------------------------------------------------------
def _day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp))


def tip(t: Callable[..., str], appid: int, now: Optional[float] = None) -> str:
    found = hold(appid, now)
    if found is None:
        return ""
    if found.why == WEEKEND:
        return t("lic_tip_weekend", date=_day(found.since))
    return t("lic_tip_refused", date=_day(found.since), next=_day(found.until))


def status_line(t: Callable[..., str], games: Iterable[Any], names: int = 5) -> str:
    """One line for the log after loading; empty when nothing is left out."""
    out = sorted((g.name for g in games if held(g.appid)), key=str.lower)
    if not out:
        return ""
    return t("lic_log", count=len(out), names=", ".join(out[:names]) + (" …" if len(out) > names else ""))
