"""Free DLCs of the games in the account (v2.4.6).

A free DLC used to turn up in Free Packages only when the Store search happened to list it, often long before its
game was there ("needs the base game"). Now it is the other way round, like a side dish that comes with the plate:

* **a game was just added**: Steam is asked at once which DLCs it has, and the free ones are next in line
* **games that are already in the account** are gone through in the background, and again after some days

Both questions need no login: ``GetDLCForAppsSolr`` names the DLCs of up to 200 games in one answer, ``GetItems``
tells what they cost. What costs money is dropped right here. A free DLC that Steam only hands out through its own
program (no package on the web) cannot be added from outside; Free Packages finds that out when it tries, and on
request it opens the DLC in Steam. The state lives in ``free_dlc.json``.
"""
from __future__ import annotations

import json
import math
import threading
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import dlc_sets, safe_store
from .debug_log import dlog_info, dlog_warn
from .free_live import FEATURE_ACHIEVEMENTS, FEATURE_CARDS, KINDS, env_disabled
from .freepackages import FreeItem

FILE_NAME = "free_dlc.json"
VERSION = 1
SOURCE = "dlc"                    # FreeItem.source of everything from here
LIST_URL = "https://api.steampowered.com/IStoreBrowseService/GetDLCForAppsSolr/v1/"
NEW, ALL, OFF = "new", "all", "off"     # "new": DLCs of a game that was just added

BATCH = 200
DLC_PER_GAME = 5000               # one train simulator has 900 of them; Steam sends as many as there are
FIRST_DELAY = 90.0                # seconds after the start of the program
PAUSE = 15 * 60.0                 # between two rounds
ROUND_MAX = 25                    # batches of games in one round
AT_ONCE_TIMEOUT = 10.0            # the claimer waits for this answer
RETRY_SECONDS = 300.0

DEFAULTS: dict[str, Any] = {
    "free_dlc": True,             # look for free DLCs at all
    "free_dlc_own": True,         # also those of games that were in the account before
    "free_dlc_first": NEW,        # in front of the queue: new | all | off
    "free_dlc_claim": NEW,        # add them although Free Packages is not running: new | all | off
    "free_dlc_always": True,      # although DLCs are switched off as a kind, or have no achievements
    "free_dlc_steam": False,      # open the ones Steam gives out only in its own program, one per round
    "free_dlc_tell": True,        # a message when some were found
    "free_dlc_days": 14,          # ask about a game again after so many days
    "free_dlc_pause_ms": 1000,    # between two questions to Steam
}
CHOICES = {"free_dlc_first": (NEW, ALL, OFF), "free_dlc_claim": (NEW, ALL, OFF)}
LIMITS = {"free_dlc_days": (1, 365), "free_dlc_pause_ms": (250, 10_000)}


def options_from(source: Any) -> dict[str, Any]:
    """Valid values for every option; ``source`` is a Settings object or a mapping."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        if isinstance(default, bool):
            out[key] = value if isinstance(value, bool) else default
        elif key in CHOICES:
            out[key] = value if value in CHOICES[key] else default
        else:
            try:
                number = float(value)
                number = int(number) if math.isfinite(number) else default
            except (TypeError, ValueError):
                number = default
            out[key] = max(LIMITS[key][0], min(LIMITS[key][1], number))
    return out


@dataclass
class Dlc:
    appid: int
    base: int
    name: str = ""
    kind: str = "dlc"
    subid: int = 0                # 0 = the store page has to tell
    achievements: Optional[int] = None
    cards: bool = False
    found: float = 0.0
    new: bool = False             # its game was just added
    opened: float = 0.0           # opened in Steam from here

    def item(self) -> FreeItem:
        return FreeItem(appid=self.appid, subid=self.subid or None, name=self.name, source=SOURCE,
                        achievements=self.achievements, dlc_of=self.base)

    @classmethod
    def from_json(cls, raw: Any) -> Optional["Dlc"]:
        try:
            ach = raw.get("achievements")
            found = cls(int(raw["appid"]), int(raw["base"]), str(raw.get("name") or ""),
                        raw["kind"] if raw.get("kind") in KINDS.values() else "dlc", int(raw.get("subid") or 0),
                        None if ach is None else int(ach), raw.get("cards") is True, float(raw.get("found") or 0),
                        raw.get("new") is True, float(raw.get("opened") or 0))
            return found if found.appid > 0 and found.base > 0 else None
        except (AttributeError, KeyError, TypeError, ValueError, OverflowError):
            return None


# -- the two questions ----------------------------------------------------------------------------------
def fetch_lists(appids: list[int], country: str, *, opener: Optional[Callable[..., Any]] = None,
                timeout: float = 60.0) -> dict[int, list[int]]:
    """Game -> its DLCs, for up to :data:`BATCH` games. A game Steam does not name has none."""
    asked = {"context": {"language": "english", "country_code": country}, "appids": appids, "flavor": "",
             "count": DLC_PER_GAME}
    url = LIST_URL + "?" + urllib.parse.urlencode({"input_json": json.dumps(asked, separators=(",", ":"))})
    request = urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"})
    with (opener or urllib.request.urlopen)(request, timeout=timeout) as answer:
        payload = json.loads(answer.read().decode("utf-8", "replace"))
    response = payload.get("response") if isinstance(payload, dict) else None
    if not isinstance(response, dict):
        raise ValueError("unexpected answer")
    out: dict[int, list[int]] = {}
    for row in response.get("dlc_lists") or ():
        try:
            out[int(row["parent_appid"])] = [int(a) for a in row.get("dlc_appids") or () if int(a) > 0]
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
    return out


def judge(appid: int, base: int, entry: Mapping[str, Any], now: float) -> Optional[Dlc]:
    """The free DLC in one Store answer; ``None``: costs money, not out yet, or no page."""
    if entry.get("success") != 1 or entry.get("visible") is False:
        return None
    try:
        kind = KINDS.get(int(entry.get("type") or 0))
    except (TypeError, ValueError):
        return None
    release = entry.get("release")
    if kind not in ("dlc", "soundtracks") or isinstance(release, dict) and release.get("is_coming_soon") is True:
        return None
    best, subid = entry.get("best_purchase_option"), 0
    if isinstance(best, dict):
        try:
            if int(best.get("final_price_in_cents", 1)) == 0:
                subid = int(best.get("packageid") or 0)
        except (TypeError, ValueError):
            subid = 0
    if not subid and entry.get("is_free") is not True:
        return None
    cats = entry.get("categories")
    features = (cats.get("feature_categoryids") if isinstance(cats, dict) else None) or ()
    return Dlc(appid, base, str(entry.get("name") or ""), kind, subid, None if FEATURE_ACHIEVEMENTS in features else 0,
               FEATURE_CARDS in features, now)


def _fetch_items(ids: list[int], timeout: float) -> dict[int, dict]:
    from . import catalog
    return catalog.fetch_store_items(ids, lambda request, timeout=timeout, _t=timeout:
                                     urllib.request.urlopen(request, timeout=min(timeout, _t)))


def _fetch_lists(ids: list[int], timeout: float) -> dict[int, list[int]]:
    from . import catalog
    return fetch_lists(ids, catalog.STORE_COUNTRY, timeout=timeout)


def _count(base: int, timeout: float) -> dict[int, int]:
    """DLC -> how many achievements of the game belong to it."""
    counts: dict[int, int] = {}
    for found in dlc_sets.fetch_sets(base, timeout=timeout).values():
        if found.dlc and not found.archived:
            counts[found.dlc] = counts.get(found.dlc, 0) + 1
    return counts


# -- the finder --------------------------------------------------------------------------------------------
class DlcFinder:
    """Goes through the games on a thread of its own; the owner calls :meth:`tick` once a second."""

    def __init__(self, path: Callable[[], Path], options: Callable[[], dict[str, Any]], *,
                 games: Callable[[], Iterable[int]] = lambda: (), wanted: Callable[[], bool] = lambda: True,
                 rests: Callable[[], bool] = lambda: False, on_change: Callable[[], None] = lambda: None,
                 on_round: Callable[[list[Dlc]], None] = lambda _fresh: None,
                 lists: Callable[[list[int], float], dict[int, list[int]]] = _fetch_lists,
                 items: Callable[[list[int], float], dict[int, dict]] = _fetch_items,
                 count: Callable[[int, float], dict[int, int]] = _count,
                 clock: Callable[[], float] = time.time) -> None:
        self._path, self._options, self._games, self._wanted, self._rests = path, options, games, wanted, rests
        self._on_change, self._on_round, self._clock = on_change, on_round, clock
        self._lists, self._items, self._count = lists, items, count
        self._lock = threading.RLock()
        self._due: dict[int, None] = {}           # just added, the answer is still missing
        self.stop = threading.Event()
        self.busy = False
        self.error = ""
        self.left = 0                             # games nobody has asked about yet
        self.next_at = clock() + FIRST_DELAY
        self._load()

    # -- what is remembered ---------------------------------------------------------------------------------
    def _load(self) -> None:
        self._from = self._path()
        try:
            raw = json.loads(Path(safe_store.inside(self._from.parent, self._from.name)).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = {}
        raw = raw if isinstance(raw, dict) else {}
        asked = raw.get("asked") if isinstance(raw.get("asked"), dict) else {}
        found = raw.get("found") if isinstance(raw.get("found"), list) else []
        with self._lock:
            self.asked = {int(a): float(at) for a, at in asked.items()
                          if str(a).isdigit() and isinstance(at, (int, float))}
            self.found = {d.appid: d for d in map(Dlc.from_json, found) if d}

    def save(self) -> None:
        with self._lock:
            data = {"version": VERSION, "asked": {str(a): int(at) for a, at in sorted(self.asked.items())},
                    "found": [dict(d.__dict__) for _a, d in sorted(self.found.items())]}
        try:
            safe_store.atomic_write_json(self._from, data, indent=None)
        except OSError as exc:
            dlog_warn("free", f"free DLCs not saved: {exc}")

    def reread(self) -> None:
        """Another account or another data folder."""
        with self._lock:
            self._due.clear()
            self._load()
        self.next_at = self._clock() + FIRST_DELAY

    # -- what others see --------------------------------------------------------------------------------------
    def all(self) -> list[Dlc]:
        """DLCs of just added games first, each group with the most achievements on top."""
        if not self._options()["free_dlc"]:
            return []
        with self._lock:
            rows = list(self.found.values())
        return sorted(rows, key=lambda d: (not d.new, -(d.achievements or 0), d.appid))

    def rows(self, flt: Any) -> list[Dlc]:
        o = self._options()
        word = (flt.term or "").strip().lower()
        return [d for d in self.all() if (o["free_dlc_own"] or d.new) and (not word or word in d.name.lower())
                and (o["free_dlc_always"] or getattr(flt, f"include_{d.kind}", True)
                     and not (flt.only_achievements and d.achievements == 0)
                     and not (flt.only_trading_cards and not d.cards))]

    def front(self) -> list[str]:
        """Keys of what is added before everything else."""
        first = self._options()["free_dlc_first"]
        return [d.item().key for d in self.all() if first == ALL or first == NEW and d.new]

    def note_opened(self, appid: int) -> None:
        with self._lock:
            if appid in self.found:
                self.found[appid].opened = self._clock()
        self.save()

    # -- a game was just added --------------------------------------------------------------------------------
    def added(self, base: int) -> list[Dlc]:
        """Ask about this game now, on the caller's thread. Without an answer it is asked again in a moment."""
        if not self._options()["free_dlc"] or env_disabled() or self.stop.is_set():
            return []
        try:
            fresh = self._ask([base], AT_ONCE_TIMEOUT, {base})
        except Exception as exc:  # noqa: BLE001 - adding packages goes on
            dlog_warn("free", f"free DLCs of {base}: {exc.__class__.__name__}: {exc}")
            with self._lock:
                self._due[base] = None
            self.next_at = min(self.next_at, self._clock() + RETRY_SECONDS)
            return []
        self.save()
        self._on_change()
        return fresh

    # -- the clock ------------------------------------------------------------------------------------------------
    def tick(self) -> None:
        if (not self.busy and self._clock() >= self.next_at and self._options()["free_dlc"] and self._wanted()
                and not env_disabled() and not self._rests()):
            self.look_now()

    def options_changed(self) -> None:
        self.next_at = min(self.next_at, self._clock() + 5.0)
        self._on_change()

    def look_now(self, again: bool = False) -> bool:
        """``again``: ask about every game once more."""
        with self._lock:
            if self.busy or self.stop.is_set():
                return False
            self.busy = True
            if again:
                self.asked.clear()
        threading.Thread(target=self._work, name="free-dlc", daemon=True).start()
        return True

    def close(self) -> None:
        self.stop.set()

    def due(self) -> list[int]:
        """Games to ask about: just added ones, then those never asked, then the oldest answers."""
        o, now = self._options(), self._clock()
        with self._lock:
            first, asked = list(self._due), dict(self.asked)
        if not o["free_dlc_own"]:
            return first
        limit = now - o["free_dlc_days"] * 86400
        old = {a for a in self._games() if a and not limit < asked.get(a, 0.0) <= now + 86400} - set(first)
        return first + sorted(old, key=lambda a: (asked.get(a, 0.0), a))

    def _work(self) -> None:
        fresh: list[Dlc] = []
        pause = PAUSE
        self._on_change()
        try:
            fresh = self.round()
            self.error = ""
            if self.left:
                pause = 60.0
        except Exception as exc:  # noqa: BLE001 - the next round goes on where this one stopped
            self.error = str(exc) or exc.__class__.__name__
            dlog_warn("free", f"free DLCs: {exc.__class__.__name__}: {exc}")
        self.next_at = self._clock() + pause
        self.busy = False
        if not self.stop.is_set():
            self._on_round(fresh)
        self._on_change()

    def round(self) -> list[Dlc]:
        """Ask about the next few thousand games; returns the free DLCs nobody knew before."""
        todo, fresh = self.due(), []
        self.left = len(todo)
        try:
            for start in range(0, min(len(todo), ROUND_MAX * BATCH), BATCH):
                if start and self.stop.wait(self._options()["free_dlc_pause_ms"] / 1000.0) \
                        or self.stop.is_set() or self._rests() or self._path() != self._from:
                    break
                part = todo[start:start + BATCH]
                with self._lock:
                    new = {a for a in part if a in self._due}
                fresh += self._ask(part, 60.0, new)
                self.left = len(todo) - start - len(part)
                self._on_change()
        finally:
            if todo:
                self.save()
        if fresh:
            dlog_info("free", f"{len(fresh)} free DLC(s) of {len(todo):,} game(s)")
        return fresh

    def _ask(self, bases: list[int], timeout: float, new: set[int]) -> list[Dlc]:
        place, now = self._from, self._clock()
        lists = self._lists(bases, timeout)
        owner = {dlc: base for base, dlcs in lists.items() for dlc in dlcs if base in set(bases)}
        ids, answers = sorted(owner), {}
        for start in range(0, len(ids), BATCH):
            if start and self.stop.wait(self._options()["free_dlc_pause_ms"] / 1000.0):
                return []
            answers.update(self._items(ids[start:start + BATCH], timeout))
        free = [d for a in ids if (d := judge(a, owner[a], answers.get(a, {}), now)) is not None]
        for base in sorted({d.base for d in free}):
            try:                                 # nice to know, not worth a second try
                counts = self._count(base, timeout)
            except Exception:  # noqa: BLE001
                continue
            for d in free:
                if d.base == base:
                    d.achievements = counts.get(d.appid, d.achievements or 0)
        with self._lock:
            if place != self._from:              # the account changed meanwhile
                return []
            gone = {a: d for a, d in self.found.items() if d.base in set(bases)}
            for a in gone:
                del self.found[a]
            for d in free:
                before = gone.get(d.appid)
                d.new = d.base in new or before is not None and before.new
                if before is not None:
                    d.found, d.opened = before.found, before.opened
                self.found[d.appid] = d
            for base in bases:
                self.asked[base] = now
                self._due.pop(base, None)
        return [d for d in free if d.appid not in gone or d.base in new]
