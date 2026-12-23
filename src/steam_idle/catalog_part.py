"""How much of the Steam catalog lies in memory (v4.4.5).

All of Steam is more than 300,000 apps. ``full`` keeps every entry in memory (about 250 MB).
``part`` keeps a short :class:`Core` of each app – what counts, updates and Free Packages ask
all the time – and reads the rest (name, tags, languages, publisher …) from steam_cache.db when
it is needed; the entries used last stay (:class:`DiskApps`). ``auto`` picks by the memory built
into the computer.
"""

from __future__ import annotations

import ctypes
import functools
import json
import os
import subprocess
import sys
import threading
from collections import OrderedDict
from collections.abc import MutableMapping
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

from . import cache_store, give_way

AUTO, FULL, PART = "auto", "full", "part"
MODES = (AUTO, FULL, PART)
DEFAULT_AUTO_GB, MIN_AUTO_GB, MAX_AUTO_GB = 24, 2, 1024
DEFAULT_ENTRIES, MIN_ENTRIES, MAX_ENTRIES = 5000, 500, 400000

_mode, _auto_gb, _entries = AUTO, DEFAULT_AUTO_GB, DEFAULT_ENTRIES


def normalize_mode(value: Any) -> str:
    return value if value in MODES else AUTO


def clamp(value: Any, low: int, high: int, default: int) -> int:
    try:
        return max(low, min(int(value), high))
    except (TypeError, ValueError, OverflowError):
        return default


def configure(settings: Any) -> None:
    """Take the choice from the settings; it counts for every catalog opened from now on."""
    global _mode, _auto_gb, _entries
    _mode = normalize_mode(settings.catalog_memory)
    _auto_gb = clamp(settings.catalog_memory_auto_gb, MIN_AUTO_GB, MAX_AUTO_GB, DEFAULT_AUTO_GB)
    _entries = clamp(settings.catalog_memory_entries, MIN_ENTRIES, MAX_ENTRIES, DEFAULT_ENTRIES)


@functools.lru_cache(maxsize=1)
def installed_gb() -> int:
    """Memory built into this computer in whole GB (0 = unknown). Windows shows a little less than there is."""
    size = 0
    try:
        if sys.platform == "win32":
            kilobytes = ctypes.c_ulonglong(0)
            if ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(kilobytes)):
                size = kilobytes.value * 1024
        elif sys.platform == "darwin":
            size = int(subprocess.run(["/usr/sbin/sysctl", "-n", "hw.memsize"], capture_output=True,
                                      timeout=5, check=True).stdout)
        else:
            size = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
        return 0
    return round(size / 1024 ** 3)


def keeps_everything(mode: Optional[str] = None, auto_gb: Optional[int] = None, gb: Optional[int] = None) -> bool:
    """True: the whole catalog belongs in memory. ``auto`` without a known size: only a part."""
    mode = _mode if mode is None else normalize_mode(mode)
    if mode == AUTO:
        return (installed_gb() if gb is None else gb) >= (_auto_gb if auto_gb is None else auto_gb)
    return mode == FULL


def current() -> tuple:
    """How a catalog opened now lies in memory: ``(everything, entries that stay)``."""
    whole = keeps_everything()
    return whole, 0 if whole else _entries


def now_text(t: Callable[..., str], settings: Any) -> str:
    """The line below the choice: the size of this computer and what is used because of it."""
    full = keeps_everything(settings.catalog_memory, settings.catalog_memory_auto_gb)
    return t("cmem_now", gb=installed_gb() or "?", mode=t("cmem_full" if full else "cmem_part"))


def pick(apps: Any, appids: Iterable[int]) -> dict:
    """Only the entries ``appids`` as a plain dict (never ``dict(apps)``: that reads all of Steam)."""
    if isinstance(apps, DiskApps):
        return apps.pick(appids)
    return {a: apps[a] for a in appids if a in apps}


class Facts:
    """What a catalog entry and its :class:`Core` answer alike."""

    __slots__ = ()

    @property
    def free_now(self) -> bool:
        """Costs nothing right now: free to play or a purchase option at 0 (a -100 % giveaway)."""
        return self.kind is not None and self.kind >= 0 and (self.free or (self.package > 0 and self.price == 0))


class Core(Facts):
    """The part of an entry that stays in memory for every app."""

    __slots__ = ("achievements", "kind", "free", "price", "discount", "package", "store_ach", "cards",
                 "details_at", "coming_soon", "dv", "rv_count", "name")

    def __init__(self, app: Any) -> None:
        self.take(app)

    def take(self, app: Any) -> None:
        for field in Core.__slots__:
            setattr(self, field, getattr(app, field))
        if not self.free_now:
            self.name = ""      # only Free Packages needs names of thousands of apps at once


class DiskApps(MutableMapping):
    """``{appid: entry}`` like the dict of the full catalog, but most entries stay in steam_cache.db.

    ``core`` has every app. Changed entries stay in memory until they are saved (:meth:`pin`,
    :meth:`saved`), besides them the ``limit`` entries used last.
    """

    def __init__(self, path: Path, read: Callable[[dict], Any], limit: Optional[int] = None) -> None:
        self.path = path
        self.core: dict[int, Core] = {}
        self._read = read
        self._limit = _entries if limit is None else limit
        self._pinned: dict[int, Any] = {}
        self._recent: OrderedDict[int, Any] = OrderedDict()
        self._lock = threading.RLock()

    def _keep(self, appid: int, entry: Any) -> None:
        self._recent[appid] = entry
        self._recent.move_to_end(appid)
        while len(self._recent) > self._limit:
            self._recent.popitem(last=False)

    def _here(self, appid: int) -> Any:
        entry = self._pinned.get(appid)
        if entry is None:
            entry = self._recent.get(appid)
            if entry is not None:
                self._recent.move_to_end(appid)
        return entry

    def pick(self, appids: Iterable[int]) -> dict:
        out: dict[int, Any] = {}
        missing = []
        with self._lock:
            for appid in appids:
                if appid in self.core:
                    entry = self._here(appid)
                    if entry is None:
                        missing.append(appid)
                    else:
                        out[appid] = entry
        if missing:
            rows = cache_store.load_entries(self.path, "apps", missing)
            with self._lock:
                for key, val in rows.items():
                    appid = int(key)
                    entry = self._here(appid)      # another thread may have been faster
                    if entry is None and isinstance(val, dict):
                        entry = self._read(val)
                        self._keep(appid, entry)
                    if entry is not None:
                        out[appid] = entry
        return out

    def __getitem__(self, appid: int) -> Any:
        return self.pick((appid,))[appid]

    def __setitem__(self, appid: int, entry: Any) -> None:
        self.pin(appid, entry)

    def __delitem__(self, appid: int) -> None:
        with self._lock:
            del self.core[appid]
            self._pinned.pop(appid, None)
            self._recent.pop(appid, None)

    def __contains__(self, appid: object) -> bool:
        return appid in self.core

    def __iter__(self) -> Iterator[int]:
        return iter(list(self.core))

    def __len__(self) -> int:
        return len(self.core)

    def pin(self, appid: int, entry: Any) -> None:
        """A changed entry: it stays in memory until it is saved."""
        with self._lock:
            self._recent.pop(appid, None)
            self._pinned[appid] = entry
            core = self.core.get(appid)
            if core is None:
                self.core[appid] = Core(entry)
            else:
                core.take(entry)

    def saved(self, appids: Iterable[int]) -> None:
        with self._lock:
            for appid in appids:
                entry = self._pinned.pop(appid, None)
                if entry is not None:
                    self._keep(appid, entry)

    def each(self, words: Iterable[str] = ()) -> Iterator[tuple[int, Any]]:
        """Every entry, one after the other from the file. ``words``: lower-case words the name must
        contain – rows without them are skipped unread (the caller still has to check the name)."""
        words = [w for w in words if '"' not in w and "\\" not in w]    # written differently in JSON
        with self._lock:
            changed = dict(self._pinned)
        yield from changed.items()
        for n, (key, text) in enumerate(cache_store.iter_map(self.path, "apps")):
            if n % 64 == 0:
                give_way.breathe()      # the window goes first
            if words:
                low = text.lower()
                if not all(w in low for w in words):
                    continue
            appid = int(key)
            if appid not in changed and appid in self.core:
                yield appid, self._read(json.loads(text))

    def items(self) -> Iterator[tuple[int, Any]]:      # type: ignore[override]
        return self.each()

    def values(self) -> Iterator[Any]:                 # type: ignore[override]
        return (entry for _appid, entry in self.each())
