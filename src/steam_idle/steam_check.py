"""Does Steam still answer the way the program expects (v3.3.7)? No window and no thread in here.

Steam rebuilds its pages and interfaces without a word. The tests of the program only know invented answers, so nobody would notice
before something stays empty. Every probe here asks Steam one real question through the very reader the program itself uses, and says
what came back: as expected, different from before, or something that has nothing to do with a change (no connection, too many
questions, login gone).

Only reading: no probe buys, sells, claims, votes or changes anything. Nothing of an answer is kept except the state, a number of
things found, the time it took and the size.
"""
from __future__ import annotations

import http.client
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import (achievement_view, card_farming as cf, cloud_saves, collections_tidy, dlc_sets, family, free_dlc, freepackages as fp, game_news, library, media_tools, players_now,
               license_cleanup as lc, market as mk, other_device, paid_prices, profile_features, safe_store, steam_level, steam_stream, store_userdata, trophies, wishlist)
from .card_swap import FriendClient, FriendsClosed

FILE = "steam_check.json"
VERSION = 1
SAMPLES = (620, 400)            # Portal 2 and Portal: old, paid, with achievements, sold everywhere
NEWS_SAMPLES = (440, 730)       # never short of news
DLC_SAMPLES = (8930, 227300)    # Civilization V and Euro Truck Simulator 2: with DLCs for as long as anybody can remember
MOD_SAMPLES = ("160250458", "104691717", "557962238")        # well-known mods for Garry's Mod: Wire, PAC3, ULib
COUNTRY = "DE"
OWN_GAMES = 20                  # so many of the own games are asked for their achievements
KEEP_BYTES = 6_000_000          # of an answer, to tell why a reader found nothing
YOUNG = 600.0                   # two looks within ten minutes are one: the second says nothing new
NET_STOP = 3                    # so many questions without a connection in a row: the rest is not asked

# what a probe can find out
OK, EMPTY = "ok", "empty"                                   # as expected; as expected, but there is nothing in it to check
CHANGED = "changed"                                         # Steam answered, and the program cannot read it
REFUSED, PRIVATE = "refused", "private"                     # Steam says no with a page of its own; the profile hides it
LOGIN, KEY = "login", "key"                                 # Steam does not take the login or the Web API key
BUSY, DOWN, NET = "busy", "down", "net"                     # too many questions; Steam has a fault; no connection
NO_KEY, NO_LOGIN, OFF, NEW = "nokey", "nologin", "off", "new"     # not asked: nothing to ask with, switched off, not yet
STATES = (OK, EMPTY, CHANGED, REFUSED, PRIVATE, LOGIN, KEY, BUSY, DOWN, NET, NO_KEY, NO_LOGIN, OFF, NEW)
GOOD = frozenset({OK, EMPTY})
UNASKED = frozenset({NO_KEY, NO_LOGIN, OFF, NEW})
TROUBLE = frozenset({CHANGED, LOGIN, KEY, DOWN})            # worth a message if it stays
SILENT = frozenset({BUSY, NET, NO_KEY, NO_LOGIN, OFF, NEW})     # says nothing about Steam: what was known before stays known

PUBLIC, WITH_KEY, WITH_LOGIN = GROUPS = ("public", "key", "login")
T_CHANGED, T_ALL, T_NONE = TELL = ("changed", "all", "none")

SWITCHES = {"sc_on": False, "sc_well": True, "sc_desktop": True, "sc_phone": True}
# key: (default, least, most)
LIMITS = {"sc_hours": (24, 1, 336), "sc_sure": (2, 1, 5), "sc_slow": (10, 0, 60)}
PAUSE = (1.0, 0.5, 30.0)


# -- listening in ----------------------------------------------------------------------------------------
class _Answer:
    """Steam's answer, handed on as it is, while its size and its beginning are noted."""

    def __init__(self, inner: Any, ear: "Ear") -> None:
        self._inner, self._ear = inner, ear

    def read(self, *size: Any) -> bytes:
        try:
            data = self._inner.read(*size)
        except (OSError, http.client.HTTPException):
            self._ear.lost = True
            raise
        if len(self._ear.body) < KEEP_BYTES:
            self._ear.body += data
        self._ear.size += len(data)
        return data

    def geturl(self) -> str:
        return str(getattr(self._inner, "geturl", lambda: "")())

    def __enter__(self) -> "_Answer":
        self._inner.__enter__()
        return self

    def __exit__(self, *exc: Any) -> Any:
        return self._inner.__exit__(*exc)

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)


class Ear:
    """Stands between a reader and the network. Most readers turn every trouble into "nothing": this knows what it was.

    It never keeps an address, because keys and tokens stand in some of them. Some readers ask several times: ``rest`` lies between
    two requests (False = the look was stopped), and after "too many questions" no further one goes out."""

    def __init__(self, rest: Callable[[], bool] = lambda: True) -> None:
        self.code, self.body, self.size, self.lost, self.asked, self.at_login = 0, b"", 0, False, 0, False
        self.rest, self.enough, self.cut, self.waited = rest, False, False, 0.0

    def on(self, opener: Callable[..., Any]) -> Callable[..., Any]:
        def ask(request: Any, *args: Any, **kw: Any) -> _Answer:
            if self.enough or self.asked and self.busy:
                self.enough = True
                raise OSError("Steam has had enough")
            if self.asked:
                start = time.monotonic()
                go = self.rest()
                self.waited += time.monotonic() - start
                if self.cut or not go:
                    self.cut = True
                    raise OSError("stopped")
            self.code, self.body, self.size, self.lost = 0, b"", 0, False
            self.asked += 1
            try:
                inner = opener(request, *args, **kw)
            except urllib.error.HTTPError as exc:
                self.code = int(exc.code)
                raise
            except (OSError, http.client.HTTPException):
                self.lost = True
                raise
            answer = _Answer(inner, self)
            self.code = int(getattr(inner, "status", None) or 200)
            self.at_login = "/login" in answer.geturl()
            return answer
        return ask

    @property
    def busy(self) -> bool:
        """Did the last answer say "not now"? In the shop Steam does that with an answer that holds nothing."""
        return not self.lost and (self.code == 429 or self.code == 200 and self.body.strip() in (b"", b"null"))

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", errors="replace")

    @property
    def json(self) -> Any:
        try:
            return json.loads(self.text)
        except ValueError:
            return None

    @property
    def kind(self) -> str:
        """What sort of answer it was: ``json``, ``page``, ``other`` or "" = none."""
        start = self.body[:200].lstrip(b"\xef\xbb\xbf \t\r\n")
        return "" if not start else "json" if start[:1] in b"{[" or start[:4] == b"null" else "page" if start[:1] == b"<" else "other"


# Steam's own pages for "not now" or "not for you"
_SORRY = re.compile(r"error_ctn|id=\"error_box\"|class=\"profile_fatalerror", re.I)


def why(ear: Ear, group: str) -> str:
    """The reader came back with nothing: was that Steam's change or something else?"""
    if ear.lost or not ear.asked:
        return NET
    if ear.busy or group == PUBLIC and ear.code in (401, 403):
        return BUSY                     # without a login a "no" is about this connection
    if ear.code in (401, 403):
        return KEY if group == WITH_KEY else LOGIN
    if ear.code >= 500 or ear.code == 408:
        return DOWN
    if ear.at_login:
        return LOGIN
    if ear.kind == "page" and _SORRY.search(ear.text):
        return REFUSED
    return CHANGED


# -- what is asked with ----------------------------------------------------------------------------------
@dataclass
class Access:
    """Everything the probes may use. Made anew for every look, on its thread."""
    key: str = ""
    steam_id: str = ""
    sessionid: str = field(default="", repr=False)
    login: str = field(default="", repr=False)
    steam_path: str = ""
    opener: Callable[..., Any] = urllib.request.urlopen
    store: Any = None           # the web session of the shop …
    community: Any = None       # … and of the community
    apps: list[int] = field(default_factory=list)       # own games, filled by the probe of the library
    good: set[str] = field(default_factory=set)         # what has answered as expected in this look
    full: set[str] = field(default_factory=set)         # the houses that said "too many questions": nobody asks there
    rest: Callable[[], bool] = lambda: True             # between two requests, False = stopped

    @property
    def me(self) -> int:
        """Whose login it is, 0 = nobody's."""
        return cf.steamid_from_login_secure(self.login) or 0

    def can(self, need: str) -> str:
        """"" = everything is there, otherwise the state that says what is missing."""
        if need == WITH_KEY and not (self.key.strip() and self.steam_id.strip().isdigit()):
            return NO_KEY
        if need == WITH_LOGIN and not (self.sessionid.strip() and self.me):
            return NO_LOGIN
        return ""


Result = tuple[str, int]        # state, how many things were found


def _count(n: int) -> Result:
    return (OK, n) if n > 0 else ("", 0)


# -- the probes: open to everybody -----------------------------------------------------------------------
def _price(a: Access, ear: Ear) -> Result:
    found = wishlist.fetch_prices(list(SAMPLES), COUNTRY, opener=ear.on(a.opener))
    return _count(sum(bool(i.name and i.final_cents and i.original_cents) for i in found.values()))


def _each(ear: Ear, ask: Callable[[int], int], samples: Iterable[int] = SAMPLES) -> Result:
    """One game may be taken off sale: only if no sample can be read, something is wrong."""
    for appid in samples:
        found = ask(appid)
        if found:
            return OK, found
        if ear.lost or ear.busy or ear.code != 200:
            break                       # not the fault of the game: asking for another one helps nobody
    return "", 0


def _details(a: Access, ear: Ear) -> Result:
    def one(appid: int) -> int:
        info = store_userdata.fetch_appdetails(appid, ear.on(a.opener))
        return int(info is not None and info.ok and info.type == "game" and not info.is_free)
    return _each(ear, one)


def _page(a: Access, ear: Ear) -> Result:
    return _each(ear, lambda appid: int(profile_features.fetch_store_page_status(appid, ear.on(a.opener)) == profile_features.FULL))


def _search(a: Access, ear: Ear) -> Result:
    total, items = fp.search_free_store_page(fp.FreeSearchFilter(), 0, 25, opener=ear.on(a.opener))
    return _count(total if any(i.appid and i.name for i in items) else 0)


def _tags(a: Access, ear: Ear) -> Result:
    return _count(len(collections_tidy.fetch_tag_names("english", ear.on(a.opener))))


def _rare(a: Access, ear: Ear) -> Result:
    return _each(ear, lambda appid: len(achievement_view.fetch_global_percentages(appid, opener=ear.on(a.opener))))


def _sets(a: Access, ear: Ear) -> Result:
    def one(appid: int) -> int:
        rows = dlc_sets.fetch_list(appid, opener=ear.on(a.opener))["response"].get("achievements")
        return sum(isinstance(r, Mapping) and bool(r.get("internal_name")) for r in rows) if isinstance(rows, list) else 0
    return _each(ear, one)


def _news(a: Access, ear: Ear) -> Result:
    opts = game_news.options_from({})
    return _each(ear, lambda appid: len(game_news.read_game(appid, opts, get=lambda url: game_news.fetch(url, opener=ear.on(a.opener)))), NEWS_SAMPLES)


def _dlcs(a: Access, ear: Ear) -> Result:
    return _each(ear, lambda appid: len(free_dlc.fetch_lists([appid], COUNTRY, opener=ear.on(a.opener)).get(appid, ())), DLC_SAMPLES)


def _players(a: Access, ear: Ear) -> Result:
    return _each(ear, lambda appid: players_now.fetch(appid, ear.on(a.opener)) or 0)


def _mods(a: Access, ear: Ear) -> Result:
    from . import mod_desk                                       # not above: it needs the folders, which need this module
    try:
        found = mod_desk.ask(list(MOD_SAMPLES), lambda url, form: media_tools.post_form(url, form, ear.on(a.opener)))
    except mod_desk.Trouble:
        return "", 0
    return _count(sum(d["latest"] > 0 for d in found.values()))


def _servers(a: Access, ear: Ear) -> Result:
    return _count(len(steam_stream.find_servers(ear.on(a.opener))))


def _market(a: Access, ear: Ear) -> Result:
    price = mk.OpenMarket(ear.on(a.opener)).price(mk.market_key(mk.STEAM_APP, mk.SACK_OF_GEMS), 3)
    return _count(int(price.lowest is not None))


# -- with the Web API key --------------------------------------------------------------------------------
def _hidden(ear: Ear) -> bool:
    """The Web API sends an empty answer for a profile that shows nothing."""
    raw = ear.json
    return isinstance(raw, Mapping) and raw.get("response") == {}


def _library(a: Access, ear: Ear) -> Result:
    try:
        games = library.fetch_owned_games(a.key, a.steam_id, opener=ear.on(a.opener))
    except library.LibraryError:
        if ear.code == 200 and not ear.lost and _hidden(ear):
            return PRIVATE, 0
        raise
    a.apps = [g.appid for g in sorted(games, key=lambda g: -g.playtime_minutes) if g.has_stats][:OWN_GAMES]
    return (OK, len(games)) if games else (EMPTY, 0)


def _counts(a: Access, ear: Ear) -> Result:
    if not a.apps and "library" not in a.good:     # not asked, or without an answer
        state, _n = _library(a, ear)
        if state not in GOOD:
            return state, 0
    if not a.apps:
        return EMPTY, 0
    found = library.fetch_achievement_progress(a.key, a.steam_id, a.apps, steam_path=a.steam_path, server_only=True, opener=ear.on(a.opener))
    return (OK, len(found)) if any(total for _done, total in found.values()) else (EMPTY, 0) if found else ("", 0)


def _trophies(a: Access, ear: Ear) -> Result:
    if not a.apps and "library" not in a.good:
        state, _n = _library(a, ear)
        if state not in GOOD:
            return state, 0
    if not a.apps:
        return EMPTY, 0
    try:
        found = trophies.fetch(a.key, a.steam_id, a.apps, opener=ear.on(a.opener))
    except trophies.TrophyError as exc:
        if exc.code == trophies.CHANGED:
            return CHANGED, 0
        raise
    n = sum(len(s.trophies) for s in found.values())
    return (OK, n) if n else (EMPTY, 0) if found else ("", 0)


def _level(a: Access, ear: Ear) -> Result:
    try:
        now = steam_level.fetch(a.key, a.steam_id, opener=ear.on(a.opener))
    except steam_level.LevelError:
        if ear.code == 200 and not ear.lost and _hidden(ear):
            return PRIVATE, 0
        raise
    return OK, now.badges


def _profile(a: Access, ear: Ear) -> Result:
    rows = FriendClient(a.key, ear.on(a.opener)).players([a.steam_id])
    return _count(sum(str(r.get("steamid")) == a.steam_id and bool(r.get("personaname")) and "communityvisibilitystate" in r for r in rows))


def _wishes(a: Access, ear: Ear) -> Result:
    items = wishlist.fetch_wishlist(a.steam_id, a.key, ear.on(a.opener))
    return (OK, len(items)) if items else (EMPTY, 0) if items is not None and _hidden(ear) else ("", 0)


def _friends(a: Access, ear: Ear) -> Result:
    try:
        ids = FriendClient(a.key, ear.on(a.opener)).friend_ids(a.steam_id)
    except FriendsClosed:       # the same answer for a wrong key and for a hidden list
        return (PRIVATE if a.good & {"library", "level", "profile"} else KEY), 0
    raw = ear.json
    box = raw.get("friendslist") if isinstance(raw, Mapping) else None
    return (OK, len(ids)) if ids else (EMPTY, 0) if isinstance(box, Mapping) and box.get("friends") == [] else ("", 0)


# -- with the login at Steam's website -------------------------------------------------------------------
def _owned(a: Access, ear: Ear) -> Result:
    data = store_userdata.fetch_userdata(ear.on(a.store.open))
    if data is not None:
        return OK, len(data.owned_apps)
    known = store_userdata.parse_userdata(ear.json) if ear.code == 200 and not ear.lost else None
    return (LOGIN, 0) if known is not None else ("", 0)     # Steam answers strangers with empty lists


def _licences(a: Access, ear: Ear) -> Result:
    found = lc.fetch_free_licenses(a.store, ear.on(a.store.open))
    if found is None:           # nobody is signed in there – unless the shop has just said otherwise
        return ("", 0) if "owned" in a.good and not ear.at_login else (LOGIN, 0)
    return (OK, len(found)) if found else (EMPTY, 0) if lc.has_rows(ear.text) else ("", 0)


def _history(a: Access, ear: Ear) -> Result:
    class First:                # only the newest page: the rest looks the same
        open = staticmethod(ear.on(a.store.open))
        current_sessionid = a.store.current_sessionid

    try:
        paid_prices.fetch(First, stop=lambda: True, pause=lambda _s: None)
    except paid_prices.HistoryError as exc:
        if exc.code == paid_prices.LOGIN:
            return LOGIN, 0
        if exc.code != paid_prices.NET:         # NET = stopped after the first page, as asked for
            raise
    rows, lines = paid_prices.parse_rows(ear.text)
    return (OK, len(rows)) if rows else (EMPTY, 0) if lines or "wallet_history_table" in ear.text else ("", 0)


def _cloud(a: Access, ear: Ear) -> Result:
    class Page:
        open = staticmethod(ear.on(a.store.open))

    try:
        games = cloud_saves.fetch_games(Page)
    except cloud_saves.CloudError as exc:
        return (LOGIN if exc.code == cloud_saves.LOGIN and ear.code == 200 else ""), 0
    return (OK, len(games)) if games else (EMPTY, 0)


def _client(a: Access, ear: Ear) -> mk.MarketClient:
    return mk.MarketClient(a.community, a.me, ear.on(a.community.open))


def _badges(a: Access, ear: Ear) -> Result:
    request = urllib.request.Request(cf.BADGES_URL.format(steamid=a.me) + "?l=english&p=1", headers={"User-Agent": fp.USER_AGENT})
    with ear.on(a.community.open)(request, timeout=30) as answer:       # the first page is enough
        page, final = answer.read().decode("utf-8", errors="replace"), answer.geturl()
    if cf.looks_logged_out(page, final):
        return LOGIN, 0
    drops, sets = cf.parse_badges_page(page), mk.parse_badge_sets(page)
    if drops or sets:
        return OK, len({g.appid for g in drops} | {b.appid for b in sets})
    return (EMPTY, 0) if "badge" in page and "/gamecards/" not in page else ("", 0)


def _inventory(a: Access, ear: Ear) -> Result:
    try:
        items = _client(a, ear).inventory(limit=1)
    except mk.MarketError as exc:
        if exc.code == "refused" and isinstance(ear.json, Mapping) and "success" not in ear.json:
            return CHANGED, 0           # a "no" of Steam's says so
        raise
    raw = ear.json
    return (OK, len(items)) if items else ("", 0) if isinstance(raw, Mapping) and raw.get("assets") else (EMPTY, 0)


def _wallet(a: Access, ear: Ear) -> Result:
    if _client(a, ear).wallet().known:
        return OK, 1
    return (EMPTY, 0) if "g_rgWalletInfo" in ear.text else ("", 0)      # an account that never had money in it


def _listings(a: Access, ear: Ear) -> Result:
    total, rows = _client(a, ear).first_listings()
    return (OK, total) if rows else ("", 0) if total else (EMPTY, 0)


def _boosters(a: Access, ear: Ear) -> Result:
    games, _purse = _client(a, ear).booster_games()
    return (OK, len(games)) if games else (EMPTY, 0)


def _family(a: Access, ear: Ear) -> Result:
    reader = family.Reader(ear.on(a.opener), community=lambda _sid, _secure: ear.on(a.community.open))
    state, share = reader.read({"family_enabled": True, "family_playtime": False}, api_key=a.key, steam_id="", sessionid=a.sessionid, login_secure=a.login)
    if state == family.MEMBER and share is not None:
        return _count(len(share.apps))
    return (EMPTY, 0) if state == family.NONE else (LOGIN, 0) if state == family.DENIED else ("", 0)


def _devices(a: Access, ear: Ear) -> Result:
    prober = other_device.Prober(ear.on(a.opener), lambda _sid, _secure: ear.on(a.community.open), local=set, host="-")
    found = prober.probe({"other_device_profile": False, "other_device_devices": True, "other_device_nonsteam": False, "other_device_skip_devices": []},
                         api_key="", steam_id="", sessionid=a.sessionid, login_secure=a.login)
    state = found.states["devices"]
    if state == other_device.OK:
        return (OK, len(found.devices)) if found.devices else (EMPTY, 0) if _hidden(ear) or isinstance((ear.json or {}).get("response"), Mapping) else ("", 0)
    return (LOGIN, 0) if state == other_device.DENIED else ("", 0)


@dataclass(frozen=True)
class Probe:
    """One question to Steam."""
    id: str
    group: str
    host: str                           # a "too many questions" counts for all of the same house
    uses: tuple[str, ...]               # text keys: which parts of the program live on it
    run: Callable[[Access, Ear], Result]


API, SHOP, COMMUNITY = "api", "store", "community"
PROBES: tuple[Probe, ...] = (
    Probe("price", PUBLIC, API, ("wish_title", "catalog_title", "gone_title", "addon_title", "sc_u_price"), _price),
    Probe("details", PUBLIC, SHOP, ("sc_u_free",), _details),
    Probe("page", PUBLIC, SHOP, ("sc_u_counts",), _page),
    Probe("search", PUBLIC, SHOP, ("sc_u_free",), _search),
    Probe("tags", PUBLIC, API, ("sc_u_search", "coll_title"), _tags),
    Probe("rare", PUBLIC, API, ("achs_title", "sc_u_rare"), _rare),
    Probe("sets", PUBLIC, API, ("achs_title", "dlcs_title"), _sets),
    Probe("news", PUBLIC, API, ("gn_title",), _news),
    Probe("dlcs", PUBLIC, API, ("addon_title", "fd_title"), _dlcs),
    Probe("players", PUBLIC, API, ("players_title",), _players),
    Probe("mods", PUBLIC, API, ("mods_title", "med_title"), _mods),
    Probe("servers", PUBLIC, API, ("sc_u_catalog",), _servers),
    Probe("market", PUBLIC, COMMUNITY, ("mw_title", "mh_title", "buy_title"), _market),
    Probe("library", WITH_KEY, API, ("sc_u_library", "fc_title"), _library),
    Probe("counts", WITH_KEY, API, ("sc_u_progress", "perfect_title"), _counts),
    Probe("trophies", WITH_KEY, API, ("trophy_title",), _trophies),
    Probe("level", WITH_KEY, API, ("lv_title",), _level),
    Probe("profile", WITH_KEY, API, ("od_title", "fc_title"), _profile),
    Probe("wishes", WITH_KEY, API, ("wish_title", "cal_title"), _wishes),
    Probe("friends", WITH_KEY, API, ("fc_title", "fa_title", "sw_title"), _friends),
    Probe("owned", WITH_LOGIN, SHOP, ("sc_u_free",), _owned),
    Probe("licences", WITH_LOGIN, SHOP, ("lic_title", "sc_u_free"), _licences),
    Probe("history", WITH_LOGIN, SHOP, ("paid_title",), _history),
    Probe("cloud", WITH_LOGIN, SHOP, ("cl_title",), _cloud),
    Probe("badges", WITH_LOGIN, COMMUNITY, ("cards_title", "cw_title", "lv_title"), _badges),
    Probe("inventory", WITH_LOGIN, COMMUNITY, ("mk_title", "sw_title"), _inventory),
    Probe("wallet", WITH_LOGIN, COMMUNITY, ("mk_title", "buy_title"), _wallet),
    Probe("listings", WITH_LOGIN, COMMUNITY, ("mk_title",), _listings),
    Probe("boosters", WITH_LOGIN, COMMUNITY, ("mk_title",), _boosters),
    Probe("family", WITH_LOGIN, API, ("fam_title",), _family),
    Probe("devices", WITH_LOGIN, API, ("od_title",), _devices),
)
IDS = tuple(p.id for p in PROBES)
NEEDS = {"licences": "owned", "friends": "library"}     # only together with that one it can be told what a "nothing" means
BY_ID = {p.id: p for p in PROBES}


# -- options ---------------------------------------------------------------------------------------------
def options_from(source: Any) -> dict[str, Any]:
    """All ``sc_*`` settings, checked. ``source`` = Settings or a map."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, Mapping) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in {**LIMITS, "sc_pause": PAUSE}.items():
        try:
            number = float(get(key, default))
            out[key] = max(low, min(high, round(number, 1) if key == "sc_pause" else int(number))) if number == number else default     # not NaN
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    tell = get("sc_tell", T_CHANGED)
    out["sc_tell"] = tell if isinstance(tell, str) and tell in TELL else T_CHANGED
    asked = get("sc_probes", list(IDS))
    out["sc_probes"] = [i for i in IDS if i in asked] if isinstance(asked, (list, tuple)) else list(IDS)
    return out


# -- one look --------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Found:
    """What one question brought."""
    state: str = NEW
    n: int = 0                  # things the program recognised in the answer
    code: int = 0               # HTTP number, 0 = no answer
    kind: str = ""              # json, page, other
    size: int = 0
    ms: int = 0


def ask(probe: Probe, access: Access, clock: Callable[[], float] = time.monotonic) -> Found:
    """Asks one question. Never raises: an error is an answer, too. ``NEW``: it was stopped halfway."""
    missing = access.can(probe.group)
    if missing:
        return Found(missing)
    ear, start = Ear(access.rest), clock()
    state, n = "", 0
    try:
        state, n = probe.run(access, ear)
    except mk.MarketError as exc:
        state = {"login": LOGIN, "private": PRIVATE, "refused": REFUSED if ear.code == 200 else ""}.get(exc.code, "")
    except Exception:  # noqa: BLE001 - every reader has its own errors; what happened stands in ``ear``
        pass
    if ear.cut:
        return Found()
    state = BUSY if ear.enough else state or why(ear, probe.group)
    if state in GOOD:
        access.good.add(probe.id)
    if ear.busy and state == BUSY:
        access.full.add(probe.host)
    return Found(state, n, ear.code, ear.kind, ear.size, max(0, round((clock() - start - ear.waited) * 1000)))


def look(access: Access, wanted: Iterable[str], *, pause: Callable[[float], None], seconds: float = PAUSE[0], stopped: Callable[[], bool] = lambda: False,
         step: Callable[[str, int, int], None] = lambda _id, _n, _all: None, done: Callable[[str, Found], None] = lambda _id, _f: None) -> dict[str, Found]:
    """Asks one question after the other. After "too many questions" that house of Steam is left alone for the rest of the look, and
    after a "no" to somebody without a login the other questions of that kind are not asked there either.

    ``access.full``: the houses to leave alone from the start, and afterwards all that had enough."""
    chosen = [p for p in PROBES if p.id in set(wanted)]
    out = {p.id: Found(missing) for p in chosen if (missing := access.can(p.group))}
    todo = [p for p in chosen if p.id not in out]
    closed: set[str] = set()
    lost = 0

    def rest() -> bool:
        pause(seconds)
        return not stopped()

    access.rest = rest
    asked = False
    for number, probe in enumerate(todo):
        if stopped():
            break
        if lost >= NET_STOP or probe.host in access.full or probe.group == PUBLIC and probe.host in closed:
            out[probe.id] = Found(NET if lost >= NET_STOP else BUSY)
            done(probe.id, out[probe.id])
            continue
        if asked and not rest():
            break
        asked = True
        step(probe.id, number + 1, len(todo))
        found = ask(probe, access)
        if found.state == NEW:
            break
        out[probe.id] = found
        lost = lost + 1 if found.state == NET else 0
        if found.state == BUSY:
            closed.add(probe.host)
        done(probe.id, found)
    return out


# -- what is remembered ----------------------------------------------------------------------------------
@dataclass(frozen=True)
class Row:
    """One question and what is known about it."""
    found: Found = Found()
    at: float = 0.0             # last asked
    since: float = 0.0          # in this state since then
    good: float = 0.0           # last time everything was as expected
    trouble: str = ""           # what was wrong at the last look that said something, "" = nothing
    streak: int = 0             # … and in how many looks in a row
    told: str = ""              # the trouble that was reported, "" = none

    def after(self, found: Found, now: float) -> "Row":
        since = self.since if self.found.state == found.state else now
        if found.state in SILENT:       # nothing was learned about Steam: a trouble known before is not over
            return replace(self, found=found, since=since, at=now if found.code or found.state == NET else self.at)
        if found.state in GOOD:
            return Row(found, now, since, now, told=self.told)
        again = found.state == self.trouble
        # Asked twice within ten minutes is asked once
        streak = self.streak + int(not 0 <= now - self.at < YOUNG) if again else 1
        return Row(found, now, since, self.good, found.state, streak, self.told)


@dataclass
class Book:
    """All rows. Those with a key or a login belong to one account."""
    account: str = ""
    at: float = 0.0
    rows: dict[str, Row] = field(default_factory=dict)

    def row(self, ident: str) -> Row:
        return self.rows.get(ident, Row())

    def of(self, account: str) -> None:
        """Another account: what was known about the old one says nothing about this one."""
        if account != self.account:
            self.account = account
            self.rows = {i: r for i, r in self.rows.items() if BY_ID[i].group == PUBLIC}

    def learn(self, found: Mapping[str, Found], now: float) -> None:
        for ident, f in found.items():
            self.rows[ident] = self.row(ident).after(f, now)
        if any(f.code for f in found.values()):
            self.at = now

    def news(self, asked: Iterable[str], tell: str, sure: int, well: bool) -> tuple[list[str], list[str]]:
        """(new troubles, over again) among the questions just ``asked``: what has to be said now. Marks it as said."""
        bad, fine, just = [], [], set(asked)
        for ident in IDS:
            r = self.rows.get(ident)
            if r is None or ident not in just:
                continue
            state = r.found.state
            if state in GOOD and r.told:
                self.rows[ident] = replace(r, told="")
                if well and tell != T_NONE:
                    fine.append(ident)
            elif tell != T_NONE and (state == CHANGED or tell == T_ALL and state in TROUBLE) and r.streak >= sure and r.told != state:
                self.rows[ident] = replace(r, told=state)
                bad.append(ident)
        return bad, fine

    def unsure(self, sure: int, chosen: Iterable[str] = IDS, tell: str = T_ALL) -> list[str]:
        """What looks wrong, but not often enough yet to say so, among the questions that are still asked and worth a message."""
        states = {T_CHANGED: (CHANGED,), T_ALL: (CHANGED, DOWN)}.get(tell, ())
        wanted = set(chosen)
        return [i for i in IDS if i in wanted and i in self.rows and self.rows[i].found.state in states and self.rows[i].streak < sure]


def _whole(value: Any) -> int:
    try:
        return max(0, int(value))
    except (TypeError, ValueError, OverflowError):
        return 0


def book_from(raw: Any) -> Book:
    if not isinstance(raw, Mapping):
        return Book()
    book = Book(str(raw.get("account") or ""), float(_whole(raw.get("at"))))
    rows = raw.get("rows")
    for ident, r in rows.items() if isinstance(rows, Mapping) else ():
        if ident not in BY_ID or not isinstance(r, Mapping) or r.get("state") not in STATES:
            continue
        found = Found(r["state"], _whole(r.get("n")), _whole(r.get("code")), str(r.get("kind") or "")[:8], _whole(r.get("size")), _whole(r.get("ms")))
        book.rows[ident] = Row(found, float(_whole(r.get("at"))), float(_whole(r.get("since"))), float(_whole(r.get("good"))),
                               r["trouble"] if r.get("trouble") in STATES else "", _whole(r.get("streak")),
                               r["told"] if r.get("told") in TROUBLE else "")
    return book


def book_to(book: Book) -> dict[str, Any]:
    return {"version": VERSION, "account": book.account, "at": int(book.at), "rows": {
        i: {**r.found.__dict__, "at": int(r.at), "since": int(r.since), "good": int(r.good), "trouble": r.trouble, "streak": r.streak, "told": r.told} for i, r in book.rows.items()}}


def load(path: Path) -> Book:
    return book_from(safe_store.read_json(path, {}, expect=dict))


def save(path: Path, book: Book) -> None:
    safe_store.atomic_write_json(path, book_to(book), indent=1)


def merge(theirs: Any, ours: Any, newer: bool) -> dict[str, Any]:
    """Two data folders become one: the later look counts, never half of two."""
    a, b = book_from(theirs), book_from(ours)
    return book_to(a if a.at > b.at or a.at == b.at and not newer else b)


def shown(book: Book, chosen: Iterable[str]) -> dict[str, Row]:
    """All rows in their order. What nobody wants to be asked says so, whatever is known about it."""
    wanted = set(chosen)
    return {i: book.row(i) if i in wanted else replace(book.row(i), found=Found(OFF)) for i in IDS}


# -- for people ------------------------------------------------------------------------------------------
def slow(found: Found, seconds: int) -> bool:
    return found.state in GOOD and 0 < seconds * 1000 <= found.ms


def summary(rows: Mapping[str, Row]) -> dict[str, int]:
    """How many answer as expected, how many are different, how many have another trouble and how many were not asked."""
    out = {"good": 0, "changed": 0, "trouble": 0, "skipped": 0}
    for ident in IDS:
        state = rows[ident].found.state if ident in rows else NEW
        out["good" if state in GOOD else "changed" if state == CHANGED else "skipped" if state in UNASKED else "trouble"] += 1
    return out


def uses(t: Callable[..., str], probe: Probe) -> str:
    return ", ".join(dict.fromkeys(t(k) for k in probe.uses))


def technical(found: Found) -> str:
    """``HTTP 200 · json · 14 kB · 320 ms``: no address, no name, no key."""
    parts = [f"HTTP {found.code}" if found.code else "", found.kind, f"{found.size / 1000:,.0f} kB" if found.size >= 1000 else f"{found.size} B" if found.size else "",
             f"{found.ms} ms" if found.ms else ""]
    return " · ".join(p for p in parts if p)


def report(t: Callable[..., str], rows: Mapping[str, Row], version: str, at: float) -> str:
    """The result as text for a message to somebody who can help. Nothing private stands in it, not even the numbers of things found."""
    out = [f"{t('sc_title')} · Steam Idle Automation {version}"]
    if at:
        out.append(time.strftime("%Y-%m-%d %H:%M %z", time.localtime(at)))
    for group in GROUPS:
        out += ["", t("sc_g_" + group)]
        for p in PROBES:
            if p.group == group:
                found = rows[p.id].found if p.id in rows else Found()
                tech = technical(found) if found.state not in (NO_KEY, NO_LOGIN, OFF, NEW) else ""
                out.append(f"  {MARKS.get(found.state, '?')} {t('sc_p_' + p.id)} [{p.id}]: {t('sc_s_' + found.state)}" + (f" ({tech})" if tech else ""))
    return "\n".join(out)


MARKS = {OK: "✓", EMPTY: "✓", CHANGED: "✗", REFUSED: "!", PRIVATE: "!", LOGIN: "!", KEY: "!", BUSY: "!", DOWN: "!", NET: "!", NO_KEY: "–", NO_LOGIN: "–", OFF: "–", NEW: "–"}


def access_from(settings: Any, owner: str) -> Access:
    """Everything the settings have to ask with. ``owner``: the SteamID, read before."""
    sid, login = settings.free_sessionid, settings.free_steam_login_secure
    return Access(settings.api_key, owner, sid, login, settings.steam_path, store=fp.SteamWebSession(sid, login), community=cf.CommunitySession(sid, login))
