"""Steam Families (v4.1.2): which games come from the family, whose they are, and when to leave them alone.

Read only. Three questions go to Steam, with the login the app already has:

``GetFamilyGroupForUser``  the family and its members
``GetSharedLibraryApps``   the shared library: owners of every game, or why it is not shared
``GetPlaytimeSummary``     who played what and when (last time only, never "right now")

Nothing here can invite, remove, approve or buy anything. :data:`METHODS` is the full list of what is asked.

A borrowed game occupies somebody's copy while it runs. That is why borrowed games are shown at once but
only idled when ``family_idle`` / ``family_achievements`` is switched on, and then stay out of the way of
people who played the game lately. Starting a single game by hand always works.

Plain logic without threads; ``flutter_preview/lib/core/family.dart`` does the same and both are checked
against ``tests/fixtures/shared/family.json``.
"""
from __future__ import annotations

import json
import math
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, community_login, licence
from .debug_log import dlog_debug, dlog_warn
from .library import KIND_APP, KIND_FAMILY, KIND_GAME, SYSTEM_APPIDS, SYSTEM_NAME, Game
from .other_device import SUMMARY_URL, Denied, Prober, parse_names, token_from_login

SERVICE = "https://api.steampowered.com/IFamilyGroupsService/{method}/v1/"
GROUP, LIBRARY, PLAYTIME = "GetFamilyGroupForUser", "GetSharedLibraryApps", "GetPlaytimeSummary"
METHODS = {GROUP: "GET", LIBRARY: "GET", PLAYTIME: "POST"}   # PLAYTIME only reads, Steam just wants a POST
FILE_NAME = "family.json"           # v4.5.7: the document "family" in steam_cache.db; the file is taken over once
VERSION = 1
TIMEOUT = 30.0
RETRY_SECONDS = 600.0                # after an error, automatic loads wait this long

DEFAULTS: dict[str, Any] = {
    "family_enabled": True,          # ask Steam at all
    "include_family": True,          # type box: show borrowed games
    "family_show_all": True,         # also games that could be borrowed but were never played here
    "family_owner_column": True,
    "family_playtime": True,         # ask who played what and when
    "family_idle": False,            # borrowed games join Playtime runs
    "family_achievements": False,    # ... and Achievements runs
    "family_quiet_days": 14,         # leave a game alone when others played it this recently (0 = off)
    "family_min_copies": 1,          # only games the family owns at least this often
    "family_max_parallel": 0,        # borrowed games at the same time (0 = no extra limit)
    "family_guard_own_days": 0,      # the same courtesy for own games that others borrow (0 = off)
    "family_skip_members": [],       # never idle games these people own (name or SteamID64)
    "family_refresh_hours": 24,
}
LIMITS = {"family_quiet_days": (0, 365), "family_min_copies": (1, 6), "family_max_parallel": (0, 32),
          "family_guard_own_days": (0, 365), "family_refresh_hours": (1, 720)}

# States
MEMBER, NONE, OFF, NO_LOGIN, OTHER_ACCOUNT, DENIED, ERROR, UNKNOWN = (
    "member", "none", "off", "no_login", "other_account", "denied", "error", "unknown")
STATES = (MEMBER, NONE, OFF, NO_LOGIN, OTHER_ACCOUNT, DENIED, ERROR, UNKNOWN)
ROLES = {1: "adult", 2: "child"}

# Why a game is held back
HOLD_OFF, HOLD_MEMBER, HOLD_COPIES, HOLD_IN_USE, HOLD_NO_DATA = "off", "member", "copies", "in_use", "no_data"
HOLDS = (HOLD_OFF, HOLD_MEMBER, HOLD_COPIES, HOLD_IN_USE, HOLD_NO_DATA)


def why_not_shared(reason: int) -> str:
    """Steam's number for "not shared" as one of a few words (text key ``fam_why_<word>``)."""
    known = {0: "", 1: "partner", 3: "free", 4: "private", 7: "dlc", 8: "unreleased", 9: "parent",
             24: "pending", 25: "refund"}
    if reason in known:
        return known[reason]
    return "license" if reason == 2 or 10 <= reason <= 26 else "other"


def _number(value: Any, default: int = 0) -> int:
    try:
        number = float(value)
        return int(number) if math.isfinite(number) else default
    except (TypeError, ValueError):
        return default


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
        elif isinstance(default, list):
            out[key] = parse_names(value)
        else:
            low, high = LIMITS[key]
            out[key] = max(low, min(high, _number(value, default)))
    return out


# -- what Steam says -----------------------------------------------------------------------
@dataclass(frozen=True)
class Member:
    steam_id: str
    name: str = ""
    role: str = ""

    @property
    def label(self) -> str:
        return self.name or f"…{self.steam_id[-4:]}"


@dataclass(frozen=True)
class App:
    appid: int
    name: str
    owners: tuple[str, ...]
    reason: int = 0          # 0 = shared


@dataclass
class Share:
    """The family as Steam described it at ``fetched``."""
    steam_id: str
    name: str = ""
    members: list[Member] = field(default_factory=list)
    apps: dict[int, App] = field(default_factory=dict)
    play: dict[int, dict[str, tuple[int, int]]] = field(default_factory=dict)  # appid -> who -> (seconds, last)
    play_known: bool = False
    fetched: float = 0.0

    def member(self, steam_id: str) -> Member:
        return next((m for m in self.members if m.steam_id == steam_id), Member(steam_id))

    def owners(self, appid: int) -> list[str]:
        app = self.apps.get(appid)
        return [self.member(o).label for o in app.owners] if app else []

    def is_borrowed(self, appid: int) -> bool:
        app = self.apps.get(appid)
        return app is not None and app.reason == 0 and bool(app.owners) and self.steam_id not in app.owners

    def last_other(self, appid: int) -> Optional[tuple[str, int]]:
        """Who else played it last, and when."""
        rows = [(last, who) for who, (_sec, last) in self.play.get(appid, {}).items()
                if who != self.steam_id and last > 0]
        return (self.member(max(rows)[1]).label, max(rows)[0]) if rows else None

    def others_since(self, appid: int, since: float) -> int:
        return sum(1 for who, (_sec, last) in self.play.get(appid, {}).items()
                   if who != self.steam_id and last >= since)

    def to_json(self) -> dict[str, Any]:
        return {"version": VERSION, "steam_id": self.steam_id, "fetched": round(self.fetched, 3), "name": self.name,
                "members": [{"steam_id": m.steam_id, "name": m.name, "role": m.role} for m in self.members],
                "play_known": self.play_known,
                "apps": {str(a.appid): {"name": a.name, "owners": list(a.owners), "reason": a.reason}
                         for a in sorted(self.apps.values(), key=lambda a: a.appid)},
                "play": {str(k): {who: list(v) for who, v in sorted(self.play[k].items())} for k in sorted(self.play)}}

    @classmethod
    def from_json(cls, raw: Any) -> Optional["Share"]:
        if not isinstance(raw, dict) or raw.get("version") != VERSION or not raw.get("steam_id"):
            return None
        try:
            return cls(
                str(raw["steam_id"]), str(raw.get("name") or ""),
                [Member(str(m["steam_id"]), str(m.get("name") or ""), str(m.get("role") or ""))
                 for m in raw.get("members") or []],
                {int(k): App(int(k), str(a.get("name") or f"App {k}"), tuple(str(o) for o in a.get("owners") or []),
                             int(a.get("reason") or 0)) for k, a in (raw.get("apps") or {}).items()},
                {int(k): {str(w): (int(v[0]), int(v[1])) for w, v in who.items()}
                 for k, who in (raw.get("play") or {}).items()},
                raw.get("play_known") is True, float(raw.get("fetched") or 0))
        except (KeyError, TypeError, ValueError, IndexError, AttributeError):
            return None


def _body(payload: Any) -> dict:
    body = payload.get("response") if isinstance(payload, dict) else None
    if not isinstance(body, dict):
        raise ValueError("unexpected answer")
    return body


def _rows(value: Any) -> list[dict]:
    return [row for row in value if isinstance(row, dict)] if isinstance(value, list) else []


def parse_group(payload: Any) -> Optional[tuple[str, str, list[Member]]]:
    """``(family id, name, members)``; ``None`` = this account is in no family."""
    body = _body(payload)
    group_id = str(body.get("family_groupid") or "0")
    if body.get("is_not_member_of_any_group") is True:
        return None
    if group_id == "0":
        raise ValueError("no family id")          # an empty answer is not "no family"
    group = body.get("family_group") if isinstance(body.get("family_group"), dict) else {}
    members = [Member(str(m["steamid"]), "", ROLES.get(_number(m.get("role")), ""))
               for m in _rows(group.get("members")) if m.get("steamid")]
    return group_id, str(group.get("name") or ""), members


def parse_library(payload: Any) -> dict[int, App]:
    out: dict[int, App] = {}
    for row in _rows(_body(payload).get("apps")):
        appid = _number(row.get("appid"))
        if appid > 0:
            owners = row.get("owner_steamids")
            out[appid] = App(appid, str(row.get("name") or f"App {appid}"),
                             tuple(str(o) for o in owners) if isinstance(owners, list) else (),
                             _number(row.get("exclude_reason")))
    return out


def parse_playtime(payload: Any) -> dict[int, dict[str, tuple[int, int]]]:
    out: dict[int, dict[str, tuple[int, int]]] = {}
    for row in _rows(_body(payload).get("entries")):
        appid, who = _number(row.get("appid")), str(row.get("steamid") or "")
        if appid > 0 and who:
            seconds, last = out.setdefault(appid, {}).get(who, (0, 0))
            out[appid][who] = (seconds + max(0, _number(row.get("seconds_played"))),
                               max(last, _number(row.get("latest_played"))))
    return out


# -- asking --------------------------------------------------------------------------------
class Reader:
    """Asks Steam once, on a worker thread. The token never reaches a log or an error text."""

    def __init__(self, opener: Callable[..., Any] = urllib.request.urlopen,
                 community: Optional[Callable[[str, str], Callable[..., Any]]] = None,
                 clock: Callable[[], float] = time.time) -> None:
        self.opener, self.community, self.clock = opener, community, clock
        self._token = ""

    def read(self, opts: Mapping[str, Any], *, api_key: str, steam_id: str, sessionid: str = "",
             login_secure: str = "") -> tuple[str, Optional[Share]]:
        if not opts["family_enabled"]:
            return OFF, None
        login_id = urllib.parse.unquote(login_secure.strip()).split("||", 1)[0]
        if not login_id.isdigit():
            return NO_LOGIN, None
        if steam_id and login_id != steam_id:
            return OTHER_ACCOUNT, None
        try:
            return self._read(opts, api_key.strip(), login_id, sessionid, login_secure)
        except Denied:
            return DENIED, None
        except Exception as exc:  # noqa: BLE001 - network, proxy, broken JSON; the text could hold the address
            dlog_warn("lib", f"Steam family not readable ({exc.__class__.__name__})")
            return ERROR, None

    def _read(self, opts: Mapping[str, Any], api_key: str, me: str, sessionid: str,
              login_secure: str) -> tuple[str, Optional[Share]]:
        ask = {"include_family_group_response": "1"}
        fresh = Prober(community=self.community)._community_token
        self._token = token_from_login(login_secure)
        try:
            if not self._token:
                raise Denied("no token")
            group = parse_group(self._ask(GROUP, ask))
        except Denied:
            self._token = fresh(sessionid, login_secure)
            group = parse_group(self._ask(GROUP, ask))
        if group is None:
            return NONE, None
        group_id, name, members = group
        share = Share(me, name, members, fetched=self.clock())
        share.apps = parse_library(self._ask(LIBRARY, {
            "family_groupid": group_id, "include_own": "1", "include_excluded": "1", "include_free": "0",
            "include_non_games": "0", "language": "english", "steamid": me}))
        if opts["family_playtime"]:
            try:
                share.play, share.play_known = parse_playtime(self._ask(PLAYTIME, {"family_groupid": group_id})), True
            except (Denied, OSError, ValueError) as exc:
                dlog_warn("lib", f"Steam family playtimes not readable ({exc.__class__.__name__})")
        share.members = self._named(members, api_key)
        dlog_debug("lib", f"Steam family: members={len(members)} apps={len(share.apps)} played={len(share.play)}")
        return MEMBER, share

    def _ask(self, method: str, params: dict[str, str]) -> Any:
        verb = METHODS[method]
        query = {"access_token": self._token, **(params if verb == "GET" else {})}
        return self._json(SERVICE.format(method=method), query,
                          urllib.parse.urlencode(params).encode("ascii") if verb == "POST" else None)

    def _json(self, url: str, query: dict[str, str], data: Optional[bytes] = None) -> Any:
        req = urllib.request.Request(f"{url}?{urllib.parse.urlencode(query)}", data=data,
                                     headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        try:
            with self.opener(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as exc:
            exc.close()
            if exc.code in (401, 403):
                raise Denied(str(exc.code)) from None
            raise

    def _named(self, members: list[Member], api_key: str) -> list[Member]:
        """Profile names are a bonus: without them the table shows the last digits of the ID."""
        if not members:
            return members
        auth = {"key": api_key} if len(api_key) == 32 else {"access_token": self._token}
        try:
            data = _body(self._json(SUMMARY_URL, {**auth, "steamids": ",".join(m.steam_id for m in members)}))
        except (Denied, OSError, ValueError):
            return members
        names = {str(p.get("steamid")): str(p.get("personaname") or "") for p in _rows(data.get("players"))}
        return [replace(m, name=names.get(m.steam_id, "")) for m in members]


# -- the current family (one per process, like refund_guard and price_target) --------------
_share: Optional[Share] = None
_state = UNKNOWN
_held: dict[bool, dict[int, str]] = {False: {}, True: {}}    # achievements? -> appid -> reason
_failed: dict[str, float] = {}                               # steam id -> when the last try failed


def current() -> Optional[Share]:
    return _share


def state() -> str:
    return _state


def set_current(new_state: str, share: Optional[Share]) -> None:
    global _share, _state
    _state, _share = new_state, share


def refresh(settings: Any, cache_dir: Path, steam_id: str, *, reader: Reader, force: bool = False,
            now: Optional[float] = None) -> tuple[str, Optional[Share]]:
    """The family from the cache file or fresh from Steam; also becomes :func:`current`.

    An error keeps the last known family. Only Steam's own "in no family" (or switching the option off)
    removes it.
    """
    opts, stamp = options_from(settings), time.time() if now is None else now
    path = Path(cache_dir) / FILE_NAME
    if not opts["family_enabled"]:
        set_current(OFF, None)
        return OFF, None
    try:
        raw = cache_store.load(path, {})
    except (OSError, ValueError, sqlite3.Error) as exc:     # as good as no cache
        dlog_warn("lib", f"{FILE_NAME} not read: {exc.__class__.__name__}")
        raw = {}
    raw = raw if isinstance(raw, dict) else {}
    old = Share.from_json(raw)
    login = str(getattr(settings, "free_steam_login_secure", "") or "")
    me = steam_id or urllib.parse.unquote(login).split("||", 1)[0]
    mine = raw.get("steam_id") == me and bool(me)
    if not mine or raw.get("state") == NONE:
        old = None
    age = stamp - _number(raw.get("fetched"))
    keep = opts["family_refresh_hours"] * 3600
    complete = old is None or old.play_known or not opts["family_playtime"]
    if mine and not force and 0 <= age < keep and (raw.get("state") == NONE or (old is not None and complete)):
        result = (NONE, None) if raw.get("state") == NONE else (MEMBER, old)
    elif not force and stamp - _failed.get(me, 0.0) < RETRY_SECONDS:
        result = (_state if _state in (DENIED, ERROR) else ERROR, old)
    else:
        new_state, share = reader.read(opts, api_key=str(getattr(settings, "api_key", "") or ""), steam_id=steam_id,
                                       sessionid=str(getattr(settings, "free_sessionid", "") or ""),
                                       login_secure=login)
        _failed.pop(me, None)
        if new_state in (MEMBER, NONE):
            data = share.to_json() if share is not None else {
                "version": VERSION, "steam_id": me, "fetched": round(stamp, 3), "state": NONE}
            try:
                cache_store.save(path, data)
            except (OSError, ValueError) as exc:
                dlog_warn("lib", f"{FILE_NAME} not saved: {exc.__class__.__name__}")
        else:
            share = old
            if new_state in (DENIED, ERROR):
                _failed[me] = stamp
        result = (new_state, share)
    set_current(*result)
    return result


# -- the library ---------------------------------------------------------------------------
def apply_to_library(games: Iterable[Game], share: Optional[Share], opts: Mapping[str, Any],
                     licensed: Iterable[int] = ()) -> list[Game]:
    """Mark borrowed games as such and add the ones that were never played here.

    ``licensed``: AppIDs the Steam Web API lists as own or free; those are never "borrowed".
    Free titles and AppIDs typed in by hand keep their type.
    """
    rows = list(games)
    if share is None:
        return rows
    known = {g.appid for g in rows}
    own = set(licensed)

    def minutes(appid: int) -> int:
        return share.play.get(appid, {}).get(share.steam_id, (0, 0))[0] // 60

    out = [replace(g, kind=KIND_FAMILY, has_stats=True, playtime_minutes=max(g.playtime_minutes, minutes(g.appid)))
           if g.kind in (KIND_GAME, KIND_APP) and g.appid not in own and share.is_borrowed(g.appid) else g
           for g in rows]
    if opts["family_show_all"]:
        out += [Game(a.appid, a.name, minutes(a.appid), kind=KIND_FAMILY) for a in share.apps.values()
                if a.appid not in known and a.appid not in SYSTEM_APPIDS and not SYSTEM_NAME.search(a.name)
                and share.is_borrowed(a.appid)]
    return sorted(out, key=lambda g: g.name.lower())


def library_hook(settings: Any, cache_dir: Path, reader: Reader,
                 force: bool = False, later: Optional[Callable[[], None]] = None
                 ) -> Callable[[str, list[Game], set[int]], list[Game]]:
    """The ``family`` argument of :func:`library.fetch_library`.

    With ``later`` the library does not wait until an invisible browser has renewed the sign-in: the
    last known family is used and ``later()`` says that Steam should be asked again afterwards.
    """
    def hook(steam_id: str, games: list[Game], licensed: set[int]) -> list[Game]:
        if later is None or force:
            _state_now, share = refresh(settings, cache_dir, steam_id, reader=reader, force=force)
        else:
            with community_login.without_browser() as skipped:
                _state_now, share = refresh(settings, cache_dir, steam_id, reader=reader)
                asked = not skipped()
            if not asked and _state_now in (DENIED, ERROR):
                _failed.clear()          # Steam was not really asked, so there is no pause either
                if share is not None:
                    set_current(MEMBER, share)
                later()
        return apply_to_library(games, share, options_from(settings), licensed)
    return hook


def hold_reason(game: Game, share: Optional[Share], opts: Mapping[str, Any], *, achievements: bool = False,
                now: Optional[float] = None) -> str:
    """Why this game does not join a run by itself ("" = it may)."""
    stamp = time.time() if now is None else now
    app = share.apps.get(game.appid) if share is not None else None
    if game.kind == KIND_FAMILY:
        if not opts["family_achievements" if achievements else "family_idle"]:
            return HOLD_OFF
        if share is None or app is None:
            return HOLD_NO_DATA
        skip = {n.casefold() for n in opts["family_skip_members"]}
        if any(o in skip or share.member(o).name.casefold() in skip for o in app.owners):
            return HOLD_MEMBER
        if len(app.owners) < opts["family_min_copies"]:
            return HOLD_COPIES
        days = opts["family_quiet_days"]
        if days and not share.play_known:
            return HOLD_NO_DATA
    elif game.kind == KIND_GAME and share is not None and app is not None and app.reason == 0 \
            and share.steam_id in app.owners:
        days = opts["family_guard_own_days"]
    else:
        return ""
    if days and share.others_since(game.appid, stamp - days * 86400) >= len(app.owners):
        return HOLD_IN_USE
    return ""


def update_held(games: Iterable[Game], settings: Any, now: Optional[float] = None) -> dict[bool, dict[int, str]]:
    """Work out once which games stay out of the runs; :func:`held` is then a plain lookup."""
    opts, share, rows = options_from(settings), _share, list(games)
    licence.update(rows, settings)
    for mode in (False, True):
        _held[mode] = {g.appid: why for g in rows
                       if (why := hold_reason(g, share, opts, achievements=mode, now=now))}
    return _held


def held(appid: int, achievements: bool = False) -> str:
    """Why the game stays out of the runs; no licence (v4.1.8) comes before every family rule."""
    return licence.held(appid) or _held[achievements].get(appid, "")


def is_borrowed(appid: int) -> bool:
    return _share is not None and _share.is_borrowed(appid)


def owner_text(appid: int) -> str:
    """The "Owner" column: only borrowed games have somebody else's name there."""
    return ", ".join(_share.owners(appid)) if _share is not None and _share.is_borrowed(appid) else ""


def tip(t: Callable[..., str], appid: int) -> str:
    """Owner and who played it last, for a borrowed game or an own one that others play; or the missing licence."""
    share = _share
    if share is None or appid not in share.apps:
        return licence.tip(t, appid)
    last, lines = share.last_other(appid), []
    if share.is_borrowed(appid):
        lines.append(t("fam_tip_owners", names=owner_text(appid)))
    if last:
        lines.append(t("fam_tip_last", name=last[0], date=time.strftime("%Y-%m-%d", time.localtime(last[1]))))
    return "\n".join(filter(None, (*lines, licence.tip(t, appid))))


def shows_owner(settings: Any) -> bool:
    """The column only takes room when it is wanted and something is borrowed."""
    return bool(settings.family_owner_column) and borrowed_count(_share) > 0


def is_full(active: Iterable[int], settings: Any) -> bool:
    """True when as many borrowed games run as ``family_max_parallel`` allows."""
    limit = int(getattr(settings, "family_max_parallel", 0) or 0)
    share = _share
    return limit > 0 and share is not None and sum(1 for a in active if share.is_borrowed(a)) >= limit


# -- what the settings page shows ----------------------------------------------------------
@dataclass(frozen=True)
class MemberRow:
    member: Member
    me: bool
    owned: int        # games in the shared library this person owns
    shared: int       # ... that the others may play
    only: int         # ... that nobody else in the family owns
    borrowed: int     # games of others this person has played


def member_rows(share: Share) -> list[MemberRow]:
    out = []
    for m in share.members:
        mine = [a for a in share.apps.values() if m.steam_id in a.owners]
        shared = [a for a in mine if a.reason == 0]
        borrowed = sum(1 for appid, who in share.play.items() if m.steam_id in who and appid in share.apps
                       and share.apps[appid].reason == 0 and m.steam_id not in share.apps[appid].owners)
        out.append(MemberRow(m, m.steam_id == share.steam_id, len(mine), len(shared),
                             sum(1 for a in shared if len(a.owners) == 1), borrowed))
    return sorted(out, key=lambda r: (not r.me, r.member.label.casefold()))


def not_shared(share: Share) -> dict[str, list[str]]:
    """My games the others cannot play, by reason; free games are left out (everybody can have them)."""
    out: dict[str, list[str]] = {}
    for app in share.apps.values():
        why = why_not_shared(app.reason)
        if why and why != "free" and share.steam_id in app.owners:
            out.setdefault(why, []).append(app.name)
    return {k: sorted(out[k], key=str.lower) for k in sorted(out, key=lambda k: (-len(out[k]), k))}


def borrowed_count(share: Optional[Share]) -> int:
    return sum(1 for a in share.apps if share.is_borrowed(a)) if share is not None else 0


def status_line(t: Callable[..., str], games: Iterable[Game]) -> str:
    """One line for the log and the settings page."""
    if _state in (OFF, UNKNOWN, NONE, NO_LOGIN):
        return ""      # nothing to report: that is normal for most accounts
    rows = [g for g in games if g.kind == KIND_FAMILY]
    head = "" if _state == MEMBER else t("fam_state_" + _state) + " "
    if _share is None:
        return head.strip()
    return head + t("fam_log_loaded", members=len(_share.members), count=len(rows),
                    idle=sum(1 for g in rows if not held(g.appid)),
                    ach=sum(1 for g in rows if not held(g.appid, True)))


def about(t: Callable[..., str], games: Iterable[Game]) -> str:
    """The state for the settings page: unlike :func:`status_line` it always says something."""
    text = status_line(t, games) or t("fam_state_" + _state)
    if _share is None or not _share.fetched:
        return text
    return text + "\n" + t("fam_age", time=time.strftime("%Y-%m-%d %H:%M", time.localtime(_share.fetched)))


def not_shared_text(t: Callable[..., str], names: int = 12) -> str:
    """"My games the family cannot play", one line per reason."""
    rows = not_shared(_share) if _share is not None else {}
    if not rows:
        return ""
    lines = [t("fam_not_shared", count=sum(map(len, rows.values())))]
    for why, titles in rows.items():
        more = f" … (+{len(titles) - names})" if len(titles) > names else ""
        lines.append(f"• {t('fam_why_' + why)} ({len(titles)}): {', '.join(titles[:names])}{more}")
    return "\n".join(lines)


def table(t: Callable[..., str]) -> list[tuple[str, ...]]:
    """Members with their numbers, ready to be shown (columns: :data:`TABLE_COLUMNS`)."""
    if _share is None:
        return []
    return [(r.member.label + (f" ({t('fam_me')})" if r.me else ""),
             t("fam_role_" + r.member.role) if r.member.role else "–",
             *(str(n) for n in (r.owned, r.shared, r.only)), str(r.borrowed) if _share.play_known else "–")
            for r in member_rows(_share)]


TABLE_COLUMNS = ("fam_col_name", "fam_col_role", "fam_col_owned", "fam_col_shared", "fam_col_only", "fam_col_borrowed")


def hold_counts(games: Iterable[Game], achievements: bool = False) -> Counter:
    """How many borrowed games may join ("") or why not."""
    return Counter(held(g.appid, achievements) for g in games if g.kind == KIND_FAMILY)
