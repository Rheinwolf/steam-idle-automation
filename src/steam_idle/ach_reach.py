"""How many achievements are possible: library, plus every free package, on all of Steam (v4.6.4).

Three rows, each one contains the row above it, and next to each number what the Steam profile counts of it
("Steam is learning about this game" is left out there, see :mod:`profile_features`):

* **library** – every game on the account,
* **free** – the library plus every free package that is not in it yet,
* **steam** – all of that plus every other app with achievements that can be had on Steam.

:func:`own` is quick and follows the list live. :func:`beyond` walks through the whole catalog and belongs on a
background thread. ``flutter_preview/lib/core/ach_reach.dart`` is the same in Dart, both are checked against
``tests/fixtures/shared/ach_reach.json``.
"""
from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Mapping, Optional

from . import profile_features as pf
from .debug_log import dlog_debug
from .give_way import breathe

KIND_GAME = 0             # EStoreAppType of a real game
SECONDS = 60.0            # the walk through the catalog is work: once a minute is enough
DEFAULTS = {"ach_table_on": True, "ach_table_games": True, "ach_table_have": True, "ach_table_gone": False,
            "ach_table_only_games": False}
CATALOG_OFF, CATALOG_WAIT, CATALOG_READY = "off", "wait", "ready"
ROWS = ("library", "free", "steam")


@dataclass
class Sum:
    games: int = 0          # with achievements
    total: int = 0          # their achievements
    counted: int = 0        # … of these on the Steam profile, as far as known
    open: int = 0           # games whose answer is missing: "counted" is then a lower limit
    unlocked: int = 0
    unlocked_counted: int = 0

    def __add__(self, other: "Sum") -> "Sum":
        return Sum(*(getattr(self, k) + getattr(other, k) for k in self.__dataclass_fields__))


@dataclass
class Beyond:
    """What is not in the library."""
    free: Sum = field(default_factory=Sum)
    steam: Sum = field(default_factory=Sum)      # without the free ones
    gone_games: int = 0                          # no longer in the store and not in the library
    gone_total: int = 0
    partial: bool = False                        # the catalog is still being filled


def own(rows: Iterable[tuple[int, int, Optional[int]]], statuses: Mapping[int, str]) -> Sum:
    """``rows``: ``(appid, unlocked, total)`` of the account (nothing borrowed)."""
    out = Sum()
    for appid, unlocked, total in rows:
        if not total or total <= 0:
            continue
        got = max(0, min(int(unlocked or 0), int(total)))
        out.games += 1
        out.total += total
        out.unlocked += got
        status = statuses.get(appid)
        if status is None:
            out.open += 1
        elif status != pf.LIMITED:       # no store page: counted, like in the line above the bar
            out.counted += total
            out.unlocked_counted += got
    return out


def beyond(owned: Any, free: Iterable[tuple[int, Optional[int]]], apps: Mapping[int, Any], statuses: Mapping[int, str],
           *, gone: bool = False, only_games: bool = False, complete: bool = True) -> Beyond:
    """``free``: ``(appid, achievements or None)``. ``apps``: ``catalog.core``. Every app counts once."""
    out, missing = Beyond(), 0

    def add(to: Sum, appid: int, count: int) -> None:
        to.games += 1
        to.total += count
        status = statuses.get(appid)
        if status == pf.FULL:
            to.counted += count
        elif status != pf.LIMITED:
            to.open += 1

    seen: dict[int, int] = {}
    for i, (appid, count) in enumerate(free):
        if not i % 200:
            breathe()
        if appid and appid not in owned and (count or 0) >= seen.get(appid, 0):
            seen[appid] = count or 0
    for appid, count in seen.items():
        if count > 0:
            add(out.free, appid, count)
    for i, appid in enumerate(list(apps)):       # the update thread may add apps meanwhile
        if not i % 200:
            breathe()
        e = apps.get(appid)
        if e is None or appid in owned:
            continue
        if e.kind is None or (e.achievements is None and e.store_ach is not False):
            missing += 1
            continue
        if not e.achievements or seen.get(appid) or e.coming_soon or (only_games and e.kind != KIND_GAME):
            continue
        if e.free_now or (e.kind >= 0 and e.price >= 0):
            add(out.steam, appid, e.achievements)
            continue
        out.gone_games += 1
        out.gone_total += e.achievements
        if gone:
            add(out.steam, appid, e.achievements)
    out.partial = not complete or missing * 200 > len(apps)      # a handful of new apps is missing every day
    return out


def sums(mine: Sum, rest: Optional[Beyond]) -> tuple[Sum, Optional[Sum], Optional[Sum]]:
    """The three rows; ``None`` until the walk through the catalog is done."""
    if rest is None:
        return mine, None, None
    return mine, mine + rest.free, mine + rest.free + rest.steam


def options_from(settings: Any) -> dict[str, bool]:
    out = {}
    for key, default in DEFAULTS.items():
        value = getattr(settings, key, default)
        out[key] = value if isinstance(value, bool) else default
    return out


class Desk:
    """Keeps the last :class:`Beyond` and works out a new one in the background when it is old or something changed."""

    def __init__(self, done: Callable[[], None] = lambda: None) -> None:
        self.rest: Optional[Beyond] = None
        self._key: Any = None
        self._until = 0.0
        self._busy = False
        self._done = done

    def get(self, key: Any, work: Callable[[], Beyond]) -> Optional[Beyond]:
        """The last answer at once (``None`` before the first one). ``work`` runs on a thread of its own."""
        last = self.rest
        if not self._busy and (key != self._key or time.monotonic() >= self._until):
            self._busy = True
            threading.Thread(target=self._run, args=(key, work), name="ach-reach", daemon=True).start()
        return last

    def _run(self, key: Any, work: Callable[[], Beyond]) -> None:
        new = self.rest
        try:
            new = work()
        except Exception as exc:  # noqa: BLE001 - for example a list that changed meanwhile: next time
            dlog_debug("ui", f"achievement table: {exc}")
        changed = new != self.rest or key != self._key
        self.rest, self._key, self._until = new, key, time.monotonic() + SECONDS
        self._busy = False
        if changed:
            self._done()


def catalog_state(settings: Any, cat: Any) -> str:
    if not settings.catalog_cache:
        return CATALOG_OFF
    return CATALOG_READY if cat is not None and cat.apps else CATALOG_WAIT


# -- text, the same for both Python windows ---------------------------------------------------------------------
@dataclass(frozen=True)
class Table:
    head: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]
    notes: tuple[str, ...] = ()


def table(t: Callable[..., str], settings: Any, mine: Sum, rest: Optional[Beyond], catalog: str,
          num: Callable[[int], str], comma: bool) -> Table:
    o, steam = options_from(settings), bool(settings.ach_count_steam)

    def have(got: int, of: int, least: bool) -> str:
        if not of or least:          # a share of a lower limit would be too high
            return num(got)
        share = f"{got * 100 / of:.1f}"
        return f"{num(got)} ({share.replace('.', ',') if comma else share} %)"

    head = [""] + [t("ar_col_games")] * o["ach_table_games"] + [t("ar_col_all")]
    head += [t("ar_col_have")] * o["ach_table_have"]
    if steam:
        head += [t("ar_col_counts")] + [t("ar_col_have")] * o["ach_table_have"]
    rows = []
    for name, s in zip(ROWS, sums(mine, rest)):
        cells = [t("ar_row_" + name)]
        if name == "steam" and catalog != CATALOG_READY:
            cells += [t("ar_" + catalog)] + [""] * (len(head) - 2)
        elif s is None:
            cells += ["…"] * (len(head) - 1)
        else:
            unfinished = name == "steam" and bool(rest and rest.partial)
            cells += [num(s.games)] * o["ach_table_games"] + ["≥ " * unfinished + num(s.total)]
            cells += [have(s.unlocked, s.total, unfinished)] * o["ach_table_have"]
            if steam:
                least = unfinished or s.open > 0
                cells += ["≥ " * least + num(s.counted)]
                cells += [have(s.unlocked_counted, s.counted, least)] * o["ach_table_have"]
        rows.append(tuple(cells))
    notes = []
    if rest is not None and catalog == CATALOG_READY:
        whole = sums(mine, rest)[2]
        if steam and whole.open:
            notes.append(t("ar_note_open", open=num(whole.open),
                           percent=str(int(100 - whole.open * 100 / whole.games))))
            if getattr(settings, "profile_scan_scope", "catalog") != "catalog":
                notes.append(t("profile_catalog_off_scope"))
        if rest.partial:
            notes.append(t("ar_note_missing"))
        if rest.gone_games:
            notes.append(t("ar_note_gone_in" if o["ach_table_gone"] else "ar_note_gone", ach=num(rest.gone_total),
                           games=num(rest.gone_games)))
    return Table(tuple(head), tuple(rows), tuple(notes))
