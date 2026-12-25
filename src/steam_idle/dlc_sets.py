"""Achievements that belong to a DLC the account does not have (v4.8.3).

Since October 2026 a game can sort its achievements into sets, and a set can belong to a DLC. Steam does not
unlock an achievement of a DLC set for somebody who cannot play that DLC, nor one of an archived set. A game with
244 of 1001 achievements therefore looked open for ever: the other 757 belonged to a free DLC nobody had added,
and the run knocked at each of the 757 closed doors, with a polite pause in between.

Who knows what:

* **Steam's public list** (``IPlayerService/GetGameAchievements``, no key) says which achievement is in which set
  and which DLC the set belongs to. The worker reads it, it holds the connection of that game anyway.
* **the Steam client** answers whether the account has that DLC (``ISteamApps::BIsSubscribedApp``).
* **the store** says what the DLC costs. Only shown: nothing here ever buys or adds anything.

The worker leaves the closed doors alone and tells the program which ones they were. That verdict is kept in
``dlc_sets.json`` per account. A game that is done apart from them stands under "Checked", its place is free for the
next one, and it comes back by itself: once a package with the DLC shows up, some minutes after the DLC was opened
in Steam from here, or after ``dlc_retry_days``. Whenever a question stays unanswered (no network, an old library)
nothing is left out and the run behaves as before.
"""
from __future__ import annotations

import json
import math
import threading
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import ach_sets, safe_store
from .debug_log import dlog_info, dlog_warn

FILE_NAME = "dlc_sets.json"
VERSION = 1
MISSING = "dlc"                  # Row.detail of a game that waits for a DLC
LINE = "DLC_SETS "               # the worker's line for the program, followed by JSON
ARCHIVED = 0                     # stands in for the DLC number of an archived set
SETS_URL = "https://api.steampowered.com/IPlayerService/GetGameAchievements/v1/"
ITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
STORE_PAGE = "https://store.steampowered.com/app/{}/"
RUN_LINK = "steam://run/{}"      # what the button on the store page of a free DLC does
BATCH = 100
MODE_MISSING, MODE_ALL = "missing", "all"       # --dlc-sets: DLC sets only, or archived ones as well

DEFAULTS: dict[str, Any] = {
    "dlc_check": True,           # leave out achievements of missing DLCs
    "dlc_archived": True,        # and those of archived sets
    "dlc_retry_days": 7,         # look again after so many days
    "dlc_click_minutes": 10,     # and so many minutes after a DLC was opened in Steam from here
    "dlc_prices": True,          # ask the store what the missing DLCs cost
    "dlc_price_hours": 24,       # how long such a price counts
    "dlc_button": True,          # the button "Missing DLCs" above the list
}
LIMITS = {"dlc_retry_days": (1, 365), "dlc_click_minutes": (1, 1440), "dlc_price_hours": (1, 720)}


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
            continue
        try:
            number = float(value)
            number = int(number) if math.isfinite(number) else default
        except (TypeError, ValueError):
            number = default
        low, high = LIMITS[key]
        out[key] = max(low, min(high, number))
    return out


def worker_mode(settings: Any) -> str:
    """The value of ``--dlc-sets`` for a new worker; "" = do not look."""
    opts = options_from(settings)
    return "" if not opts["dlc_check"] else MODE_ALL if opts["dlc_archived"] else MODE_MISSING


# -- what Steam says about a game (runs in the worker) -----------------------------------------
@dataclass(frozen=True)
class Set:
    dlc: int                     # 0 = belongs to the game itself
    name: str
    archived: bool = False


def _get_json(url: str, opener: Callable[..., Any], timeout: float) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"})
    with opener(request, timeout=timeout) as answer:
        return json.loads(answer.read().decode("utf-8", "replace"))


def parse_sets(payload: Any) -> dict[str, Set]:
    """API name -> its set, only for achievements in a DLC set or an archived one."""
    answer = payload.get("response") if isinstance(payload, Mapping) else None
    answer = answer if isinstance(answer, Mapping) else {}
    groups: dict[int, Set] = {}
    for g in answer.get("groups") or ():
        try:
            groups[int(g["groupid"])] = Set(max(0, int(g.get("dlcappid") or 0)), str(g.get("localized_name") or ""),
                                            g.get("archived") is True)
        except (KeyError, TypeError, ValueError, AttributeError):
            continue
    out: dict[str, Set] = {}
    for a in answer.get("achievements") or ():
        try:
            name, found = str(a["internal_name"]), groups.get(int(a.get("groupid") or 0), Set(0, ""))
        except (KeyError, TypeError, ValueError, AttributeError):
            continue
        if a.get("archived") is True and not found.archived:
            found = replace(found, archived=True)
        if name and (found.dlc or found.archived):
            out[name] = found
    return out


def fetch_list(appid: int, language: str = "english", *, opener: Optional[Callable[..., Any]] = None,
               timeout: float = 15.0) -> Mapping[str, Any]:
    """Steam's public list of a game's achievements and sets; raises when there is no usable answer."""
    query = urllib.parse.urlencode({"appid": int(appid), "language": language or "english"})
    payload = _get_json(f"{SETS_URL}?{query}", opener or urllib.request.urlopen, timeout)
    if not isinstance(payload, Mapping) or not isinstance(payload.get("response"), Mapping):
        raise ValueError("unexpected answer")
    return payload


def fetch_sets(appid: int, *, opener: Optional[Callable[..., Any]] = None, timeout: float = 15.0) -> dict[str, Set]:
    """The achievements in DLC sets and archived ones; raises like :func:`fetch_list`."""
    return parse_sets(fetch_list(appid, opener=opener, timeout=timeout))


def closed(sets: Mapping[str, Set], owns: Callable[[int], Optional[bool]], mode: str = MODE_ALL) -> dict[str, int]:
    """Achievement -> the missing DLC (or :data:`ARCHIVED`). ``owns`` may answer ``None`` = Steam did not say."""
    has = {dlc: owns(dlc) for dlc in sorted({s.dlc for s in sets.values() if s.dlc})}
    out: dict[str, int] = {}
    for name, found in sets.items():
        if found.dlc and has[found.dlc] is False:
            out[name] = found.dlc
        elif found.archived and mode == MODE_ALL:
            out[name] = ARCHIVED
    return out


def report(left_out: Iterable[str], shut: Mapping[str, int], sets: Mapping[str, Set],
           beyond: Iterable[str] = ()) -> str:
    """The JSON behind :data:`LINE`: how many *locked* achievements are out of reach, per DLC.

    ``beyond``: within reach, but past the goal of their set (v4.9.7, ach_sets.py)."""
    counts: dict[int, int] = {}
    past, goal = set(beyond), 0
    for name in left_out:
        if name in shut:
            counts[shut[name]] = counts.get(shut[name], 0) + 1
        elif name in past:
            goal += 1
    names = {s.dlc: s.name for s in sets.values() if s.dlc}
    return json.dumps({"dlcs": [{"id": dlc, "name": names.get(dlc, ""), "count": n}
                                for dlc, n in sorted(counts.items()) if dlc],
                       "archived": counts.get(ARCHIVED, 0), **({"goal": goal} if goal else {})}, ensure_ascii=False)


def sentence(text: str) -> str:
    """The same for the log, in the worker's own (English) words."""
    data = json.loads(text)
    parts = [f"{d['count']} need DLC {d['id']}" + (f" \"{d['name']}\"" if d["name"] else "") for d in data["dlcs"]]
    if data["archived"]:
        parts.append(f"{data['archived']} are archived")
    if data.get("goal"):
        parts.append(f"{data['goal']} are beyond the goal of their set")
    return ", ".join(parts)


# -- the verdict -------------------------------------------------------------------------------
@dataclass(frozen=True)
class Need:
    dlc: int
    name: str                    # name of the set, until the store has told the one of the DLC
    count: int                   # locked achievements in it
    known: bool = False          # a package covered the DLC already when Steam said no


@dataclass(frozen=True)
class Verdict:
    at: float
    needs: tuple[Need, ...] = ()
    archived: int = 0
    done: bool = False           # everything else is unlocked: the game waits for the DLC
    opened: float = 0.0          # when the DLC was opened in Steam from here
    goal: int = 0                # locked ones past the goal of their set (v4.9.7)

    @property
    def count(self) -> int:
        return self.archived + self.goal + sum(n.count for n in self.needs)


@dataclass(frozen=True)
class Offer:
    """What the store says about a DLC."""
    at: float
    name: str = ""
    free: bool = False
    price: str = ""              # as Steam writes it, "" = not for sale
    cents: int = 0
    off: int = 0                 # percent


@dataclass(frozen=True)
class Missing:
    """One line of the list: a DLC and the achievements of a game that wait for it."""
    appid: int
    game: str
    dlc: int
    name: str
    count: int
    offer: Optional[Offer]
    done: bool

    @property
    def free(self) -> bool:
        return self.offer is not None and self.offer.free


@dataclass
class _State:
    folder: Optional[Path] = None
    account: str = ""
    licensed: frozenset[int] = frozenset()       # from Steam's package list on this PC
    owned: frozenset[int] = frozenset()          # from the store, while the program is signed in there
    verdicts: dict[int, Verdict] = field(default_factory=dict)
    offers: dict[int, Offer] = field(default_factory=dict)
    options: dict[str, Any] = field(default_factory=lambda: dict(DEFAULTS))
    goals: str = ""                              # ach_sets.sign: with which options the goals were counted


_lock = threading.RLock()
_now = _State()


def _verdict(row: Mapping[str, Any]) -> Verdict:
    needs = tuple(Need(int(n["id"]), str(n.get("name") or ""), max(0, int(n["count"])), n.get("known") is True)
                  for n in row.get("dlcs") or ())
    return Verdict(float(row["at"]), needs, max(0, int(row.get("archived") or 0)), row.get("done") is True,
                   float(row.get("opened") or 0.0), max(0, int(row.get("goal") or 0)))


def _read(path: Path) -> tuple[dict[str, dict[int, Verdict]], dict[int, Offer]]:
    raw = safe_store.read_json(path, None, expect=dict) or {}
    if raw.get("version") != VERSION:
        return {}, {}
    accounts: dict[str, dict[int, Verdict]] = {}
    found = raw.get("accounts")
    for account, rows in found.items() if isinstance(found, dict) else ():
        for key, row in rows.items() if isinstance(rows, dict) else ():
            try:
                accounts.setdefault(str(account), {})[int(key)] = _verdict(row)
            except (KeyError, TypeError, ValueError, AttributeError):
                continue
    offers: dict[int, Offer] = {}
    found = raw.get("store")
    for key, row in found.items() if isinstance(found, dict) else ():
        try:
            offers[int(key)] = Offer(float(row["at"]), str(row.get("name") or ""), row.get("free") is True,
                                     str(row.get("price") or ""), int(row.get("cents") or 0), int(row.get("off") or 0))
        except (KeyError, TypeError, ValueError, AttributeError):
            continue
    return accounts, offers


def _save() -> None:
    if _now.folder is None:
        return
    path = _now.folder / FILE_NAME
    accounts, offers = _read(path)
    accounts[_now.account] = _now.verdicts
    offers.update(_now.offers)
    used = {n.dlc for rows in accounts.values() for v in rows.values() for n in v.needs}
    data = {"version": VERSION, "accounts": {
        account: {str(a): {"at": round(v.at, 3), "done": v.done, "opened": round(v.opened, 3), "archived": v.archived,
                           **({"goal": v.goal} if v.goal else {}),
                           "dlcs": [{"id": n.dlc, "name": n.name, "count": n.count, "known": n.known} for n in v.needs]}
                  for a, v in sorted(rows.items())}
        for account, rows in sorted(accounts.items()) if rows},
        "store": {str(a): {"at": round(o.at, 3), "name": o.name, "free": o.free, "price": o.price, "cents": o.cents,
                           "off": o.off} for a, o in sorted(offers.items()) if a in used}}
    try:
        safe_store.atomic_write_json(path, data, keep_backup=False)
    except OSError as exc:
        dlog_warn("lib", f"{FILE_NAME} not saved: {exc.__class__.__name__}")


def set_library(folder: Optional[Path], account: str, licensed: Iterable[int]) -> None:
    """The packages of this account; called with every library load. ``licensed``: AppIDs, DLCs among them."""
    with _lock:
        folder = Path(folder) if folder is not None else None
        if folder is None:
            _now.verdicts, _now.offers = {}, {}
        elif (folder, account) != (_now.folder, _now.account):
            accounts, _now.offers = _read(folder / FILE_NAME)
            _now.verdicts = accounts.get(account, {})
        if account != _now.account:
            _now.owned = frozenset()
        _now.folder, _now.account, _now.licensed = folder, account, frozenset(licensed)


def set_owned(appids: Iterable[int]) -> None:
    """What the store says this account has (Free Packages asks for it anyway)."""
    with _lock:
        _now.owned = frozenset(appids)


def _known(dlc: int) -> bool:
    return dlc in _now.licensed or dlc in _now.owned


def update(settings: Any) -> None:
    """An option may have changed."""
    with _lock:
        _now.options = options_from(settings)
        goals = ach_sets.sign(settings)
        if _now.goals and _now.goals != goals:
            drop_goals(list(_now.verdicts))
        _now.goals = goals


def reset() -> None:
    """Forget everything in memory (another account, tests)."""
    global _now
    with _lock:
        _now = _State()


def note(appid: int, text: str, now: Optional[float] = None) -> None:
    """The worker's verdict about one game; an empty one takes an older one away."""
    try:
        data = json.loads(text)
        needs = tuple(Need(int(d["id"]), str(d.get("name") or ""), int(d["count"]), _known(int(d["id"])))
                      for d in data["dlcs"] if int(d["count"]) > 0)
        archived, goal = max(0, int(data.get("archived") or 0)), max(0, int(data.get("goal") or 0))
    except (KeyError, TypeError, ValueError):
        return
    with _lock:
        if needs or archived or goal:
            _now.verdicts[appid] = Verdict(time.time() if now is None else now, needs, archived, goal=goal)
        elif _now.verdicts.pop(appid, None) is None:
            return
        _save()


def finish(appid: int) -> bool:
    """The run got everything else; ``True`` = the game waits for a DLC from now on instead of being done."""
    with _lock:
        found = verdict(appid)
        if found is None or not found.count:
            return False
        _now.verdicts[appid] = replace(_now.verdicts[appid], done=True)
        _save()
    dlog_info("lib", f"[{appid}] {found.count} achievement(s) left out (DLC, archived or past the goal), checked off")
    return True


def _over(v: Verdict, now: float) -> bool:
    """Is it time to look at this game again?"""
    return (now >= v.at + _now.options["dlc_retry_days"] * 86400.0
            or bool(v.opened) and now >= v.opened + _now.options["dlc_click_minutes"] * 60.0
            or any(_known(n.dlc) and not n.known for n in v.needs))


def verdict(appid: int) -> Optional[Verdict]:
    """What is known about a game. Without the option only the goals count, they have one of their own."""
    found = _now.verdicts.get(appid)
    if found is None or _now.options["dlc_check"]:
        return found
    return replace(found, needs=(), archived=0) if found.goal else None


def blocked(appid: int) -> int:
    """Locked achievements that nobody can reach on this account right now."""
    found = verdict(appid)
    return found.count - found.goal if found is not None else 0


def past_goal(appid: int) -> int:
    """Locked achievements that stay locked because their set is where it should be (v4.9.7)."""
    found = verdict(appid)
    return found.goal if found is not None else 0


def held(appid: int) -> bool:
    """Everything else is unlocked, so the run leaves this game alone."""
    found = verdict(appid)
    return found is not None and found.done


def take_due(now: Optional[float] = None) -> list[int]:
    """Games whose waiting time is over; they count as open again from here on."""
    stamp = time.time() if now is None else now
    with _lock:
        out = [a for a in _now.verdicts if (v := verdict(a)) is not None and v.done and _over(v, stamp)]
        retry(out)
    return out


def retry(appids: Iterable[int]) -> None:
    """These games may run again; the numbers stay until the worker has looked."""
    with _lock:
        wanted = [a for a in set(appids) if a in _now.verdicts and _now.verdicts[a].done]
        for a in wanted:
            _now.verdicts[a] = replace(_now.verdicts[a], done=False, opened=0.0)
        if wanted:
            _save()


def drop_goals(appids: Iterable[int]) -> list[int]:
    """The goals of these games changed: which of them were held back by the old ones. They count as open again."""
    with _lock:
        out = [a for a in dict.fromkeys(appids) if a in _now.verdicts and _now.verdicts[a].goal]
        for a in out:
            found = replace(_now.verdicts[a], goal=0, done=False)
            if found.count:
                _now.verdicts[a] = found
            else:
                del _now.verdicts[a]
        if out:
            _save()
    return out


def opened(dlc: int, now: Optional[float] = None) -> int:
    """The DLC was opened in Steam from here: how many games are looked at again in a moment."""
    stamp = time.time() if now is None else now
    with _lock:
        games = [a for a, v in _now.verdicts.items() if any(n.dlc == dlc for n in v.needs)]
        for a in games:
            _now.verdicts[a] = replace(_now.verdicts[a], opened=stamp)
        if games:
            _save()
    return len(games)


# -- the store ---------------------------------------------------------------------------------
def prices_due(now: Optional[float] = None, force: bool = False) -> list[int]:
    """DLCs whose price is unknown or old."""
    stamp = time.time() if now is None else now
    with _lock:
        if not _now.options["dlc_check"] or not (_now.options["dlc_prices"] or force):
            return []
        old = stamp - _now.options["dlc_price_hours"] * 3600.0
        ids = {n.dlc for v in _now.verdicts.values() for n in v.needs}
        return sorted(a for a in ids if force or a not in _now.offers or _now.offers[a].at < old)


def parse_item(item: Any, now: float) -> Optional[tuple[int, Offer]]:
    try:
        appid = int(item.get("appid") or item.get("id"))
        best = item.get("best_purchase_option") or {}
        cents = int(best.get("final_price_in_cents") or 0)
        return appid, Offer(now, str(item.get("name") or ""), item.get("is_free") is True,
                            str(best.get("formatted_final_price") or ""), cents, int(best.get("discount_pct") or 0))
    except (TypeError, ValueError, AttributeError):
        return None


def fetch_offers(dlcs: Iterable[int], country: str = "DE", language: str = "english", *,
                 opener: Optional[Callable[..., Any]] = None, now: Optional[float] = None) -> dict[int, Offer]:
    """Name and price of these DLCs (no key). A question that failed is simply missing in the answer."""
    stamp, ids, out = time.time() if now is None else now, list(dlcs), {}
    for start in range(0, len(ids), BATCH):
        ask = {"ids": [{"appid": a} for a in ids[start:start + BATCH]],
               "context": {"language": language or "english", "country_code": (country or "DE").upper()},
               "data_request": {"include_all_purchase_options": True}}
        try:
            data = _get_json(f"{ITEMS_URL}?input_json={urllib.parse.quote(json.dumps(ask))}",
                             opener or urllib.request.urlopen, 30.0)
            items = data["response"].get("store_items") or ()
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            dlog_warn("lib", f"DLC prices: {exc.__class__.__name__}")
            continue
        for found in filter(None, (parse_item(i, stamp) for i in items)):
            out[found[0]] = found[1]
    return out


def set_offers(offers: Mapping[int, Offer]) -> None:
    if offers:
        with _lock:
            _now.offers.update(offers)
            _save()


# -- lists and texts ---------------------------------------------------------------------------
def short_name(name: str, game: str) -> str:
    """"Bonus Pack - Some Game" needs no "Some Game" next to the game it belongs to."""
    for cut in (f" - {game}", f" – {game}", f": {game}"):
        if game and name.lower().endswith(cut.lower()):
            return name[:-len(cut)].strip()
    if game and name.lower().startswith(game.lower()):
        rest = name[len(game):].strip(" -–:")
        return rest or name
    return name


def rows(games: Mapping[int, str], only: Optional[int] = None) -> list[Missing]:
    """Every missing DLC, free ones first, then the ones with the most achievements."""
    out: list[Missing] = []
    with _lock:
        for appid, v in _now.verdicts.items() if _now.options["dlc_check"] else ():
            if appid not in games or (only is not None and appid != only):
                continue
            for n in v.needs:
                offer = _now.offers.get(n.dlc)
                name = short_name(offer.name if offer and offer.name else n.name, games[appid]) or f"App {n.dlc}"
                out.append(Missing(appid, games[appid], n.dlc, name, n.count, offer, v.done))
    return sorted(out, key=lambda m: (not m.free, -m.count, m.game.lower(), m.dlc))


def price_text(t: Callable[..., str], offer: Optional[Offer]) -> str:
    if offer is None:
        return t("dlcs_unknown")
    if offer.free or (offer.price and not offer.cents):
        return t("dlcs_free")
    if not offer.price:
        return t("dlcs_unsold")
    return offer.price + (f"  (-{offer.off} %)" if offer.off else "")


def state_text(t: Callable[..., str], appid: int) -> str:
    """The "Status" column of a game that waits."""
    found = verdict(appid)
    if found is not None and found.goal:
        return t("achs_checked")
    if found is None or not found.needs:
        return t("dlcs_checked_old")
    if len(found.needs) > 1:
        return t("dlcs_checked", what=t("dlcs_count", n=len(found.needs)))
    return t("dlcs_checked", what=price_text(t, _now.offers.get(found.needs[0].dlc)))


def tip(t: Callable[..., str], appid: int, game: str = "", names: int = 6) -> str:
    """Which DLCs, how many achievements, what they cost, and when the game is looked at again."""
    found = verdict(appid)
    if found is None or not found.count:
        return ""
    needs = sorted(found.needs, key=lambda n: -n.count)
    lines = []
    for n in needs[:names]:
        offer = _now.offers.get(n.dlc)
        name = short_name(offer.name if offer and offer.name else n.name, game) or f"App {n.dlc}"
        lines.append(t("dlcs_tip", count=f"{n.count:,}", name=name, price=price_text(t, offer)))
    if len(needs) > names:
        lines.append("…")
    if found.archived:
        lines.append(t("dlcs_tip_old", count=f"{found.archived:,}"))
    if found.goal:
        lines.append(t("achs_tip_goal", count=f"{found.goal:,}"))
    if found.done:
        day = time.strftime("%Y-%m-%d", time.localtime(found.at + _now.options["dlc_retry_days"] * 86400.0))
        lines.append(t("dlcs_tip_next", date=day))
    return "\n".join(lines)


def log_line(t: Callable[..., str], appid: int, game: str) -> str:
    """For the log when such a game leaves the run."""
    found = verdict(appid)
    if found is None:
        return ""
    if found.goal == found.count:
        return t("achs_log", name=game, count=f"{found.goal:,}")
    parts = []
    for n in sorted(found.needs, key=lambda n: -n.count)[:4]:
        offer = _now.offers.get(n.dlc)
        name = short_name(offer.name if offer and offer.name else n.name, game) or f"App {n.dlc}"
        parts.append(name + (f" ({price_text(t, offer)})" if offer else ""))
    if found.archived:
        parts.append(t("dlcs_checked_old").lstrip("✔ "))
    if found.goal:
        parts.append(t("achs_tip_goal", count=f"{found.goal:,}"))
    return t("dlcs_log", name=game, count=f"{found.count:,}", dlcs=", ".join(parts))
