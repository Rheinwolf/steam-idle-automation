"""One message instead of twenty-nine (v2.9.6).

The phone app shows every event of the PC as a notification of its own. When 29 free packages arrive one after
the other, that is 29 notifications. Like a letter carrier who waits at the door until the bag is full, this part
holds such events back and hands them over as one.

* Only news is held back, never letters of the messenger, events for single phones or the test message.
* The combined event has the kind of the single ones, so phone apps from before v2.9.6 understand it as well.
* What waits is kept in a small file: a restart of the program in between loses nothing.
* Whoever likes every single package as a message of its own chooses ``each``.
* ntfy, Discord and the like collect on their own (``push_collect_minutes``, ``out_collect_minutes``).
"""
from __future__ import annotations

import datetime as dt
import json
import threading
import time
from pathlib import Path
from typing import Any, Callable, Collection, Iterable, Optional

from . import safe_store
from .remote_server import EventFeed

STATE_FILE_NAME = "note_bundle.json"
FREE, GAME, OTHER = KINDS = ("free", "game", "other")
DEFAULT_KINDS = (FREE, GAME)
CALM, EVERY, DAILY, EACH = WAYS = ("calm", "every", "daily", "each")
PACE = "pace"
VERSION_WAYS = (PACE, DAILY, EACH)       # v4.0.2, new versions of this program (version_news)
# key: (default, lowest, highest)
LIMITS = {"nb_quiet_minutes": (5, 1, 120), "nb_max_minutes": (60, 1, 1440), "nb_every_minutes": (60, 5, 1440),
          "nb_hour": (18, 0, 23), "nb_names": (5, 0, 30), "nb_ver_hours": (6, 1, 72), "nb_ver_hour": (18, 0, 23)}
EVENTS = {"free_claimed": FREE, "game_finished": GAME, "notice": OTHER}
ENDS = {"free_finished": FREE, "free_stopped": FREE, "playtime_finished": GAME, "playtime_stopped": GAME}
START_SECONDS = 60.0        # after a start the phones have to find the PC again first
KEEP = 200                  # names and texts that wait at most


def options_from(source: Any) -> dict[str, Any]:
    """All ``nb_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    kinds, way, ver = get("nb_kinds", DEFAULT_KINDS), get("nb_way", CALM), get("nb_ver_way", PACE)
    out: dict[str, Any] = {"nb_way": way if way in WAYS else CALM, "nb_ver_way": ver if ver in VERSION_WAYS else PACE,
                           "nb_kinds": [k for k in KINDS if k in (kinds if isinstance(kinds, (list, tuple)) else DEFAULT_KINDS)]}
    for key, (default, low, high) in LIMITS.items():
        try:
            value = int(float(get(key, default)))
        except (TypeError, ValueError, OverflowError):
            value = default
        out[key] = max(low, min(high, value))
    return out


def next_hour(after: float, hour: int) -> float:
    """The next time the clock of this PC shows ``hour``:00."""
    begin = dt.datetime.fromtimestamp(after)
    at = begin.replace(hour=hour, minute=0, second=0, microsecond=0)
    return (at if at > begin else at + dt.timedelta(days=1)).timestamp()


def due(o: dict[str, Any], first: float, last: float) -> float:
    """When the message goes out that began at ``first`` and grew at ``last``."""
    if o["nb_way"] == EVERY:
        return first + o["nb_every_minutes"] * 60
    if o["nb_way"] == DAILY:
        return next_hour(first, o["nb_hour"])
    return min(last + o["nb_quiet_minutes"] * 60, first + max(o["nb_quiet_minutes"], o["nb_max_minutes"]) * 60)


def listed(names: list[str], count: int, most: int) -> str:
    """``A, B, C …``"""
    shown = names[:most]
    return ", ".join(shown) + (" …" if shown and count > len(shown) else "")


class Bundle:
    """What waits. It belongs to the engine and outlives a restart of the remote server; any thread may call it."""

    def __init__(self, settings: Callable[[], Any], folder: Callable[[], Path],
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._folder, self._clock = settings, folder, clock
        self._lock = threading.RLock()
        self._begun = clock()
        self._claimed: list[str] = []       # names of packages whose event is still to come
        self._held: dict[str, dict[str, Any]] = {}
        self._load()

    def options(self) -> dict[str, Any]:
        return options_from(self._settings())

    def answer(self) -> dict[str, Any]:
        """The settings as the phone app shows them."""
        return {key[3:]: value for key, value in self.options().items()}

    def wish(self, body: dict[str, Any]) -> dict[str, Any]:
        """What a phone wants to change, checked, as settings of the program."""
        known = {f"nb_{key}": value for key, value in body.items() if isinstance(key, str)}
        return {key: value for key, value in options_from({**self.options(), **known}).items() if key in known}

    def claimed(self, name: str) -> None:
        """The event only counts the packages; this is what the next one is called."""
        with self._lock:
            self._claimed = [*self._claimed, str(name)][-KEEP:]

    def named(self, count: int) -> list[str]:
        with self._lock:
            names, self._claimed = self._claimed[-count:] if count > 0 else [], []
        return names

    def take(self, kind: str, data: dict[str, Any]) -> bool:
        """Holds this event back; False = it goes out at once."""
        sort, o = EVENTS.get(kind), self.options()
        if sort is None or o["nb_way"] == EACH or sort not in o["nb_kinds"]:
            return False
        now = self._clock()
        with self._lock:
            held = self._held.setdefault(sort, {"first": now, "count": 0, "names": []})
            held["last"] = now
            held["count"] += int(data.get("count") or 1)
            words = data.get("names") or [data.get("text") if sort == OTHER else data.get("name")]
            held["names"] = [*held["names"], *(str(w) for w in words if w)][-KEEP if sort == OTHER else 0:][:KEEP]
            held["data"] = {k: v for k, v in data.items() if k in ("appid", "mode", "total", "title")}
            self._store()
        return True

    def ripe(self, now_please: Collection[str] = ()) -> list[tuple[str, dict[str, Any]]]:
        """The combined events whose time has come, and those of the kinds ``now_please``."""
        o, now, out = self.options(), self._clock(), []
        with self._lock:
            self._begun = min(self._begun, now)     # the clock was set back
            for kind, sort in EVENTS.items():
                held = self._held.get(sort)
                if held is None:
                    continue
                if held["last"] > now:
                    held["first"] = held["last"] = now
                wanted = o["nb_way"] != EACH and sort in o["nb_kinds"]
                if wanted and sort not in now_please and (now < due(o, held["first"], held["last"])
                                                          or now - self._begun < START_SECONDS):
                    continue
                del self._held[sort]
                out.append((kind, self._event(sort, held, o["nb_names"])))
            if out:
                self._store()
        return out

    @staticmethod
    def _event(sort: str, held: dict[str, Any], most: int) -> dict[str, Any]:
        count, names, data = held["count"], held["names"], dict(held.get("data") or {})
        if sort == OTHER:
            texts = list(dict.fromkeys(names))
            return {**data, "text": "\n".join(texts if len(texts) == 1 else (f"• {x}" for x in texts))}
        if sort == GAME and count == 1:
            return {**data, "name": names[0] if names else ""}
        out = {**data, "count": count, "names": names[:most]}
        if sort == GAME:        # an older phone app puts "name" into its sentence
            out["name"] = listed(names, count, most) or f"🎮 × {count}"
        return out

    # -- what outlives the program ----------------------------------------------------------------
    def _file(self) -> str:
        return safe_store.inside(self._folder(), STATE_FILE_NAME)

    def _load(self) -> None:
        try:
            data = json.loads(Path(self._file()).read_text(encoding="utf-8"))
            for sort in KINDS:
                held = data.get(sort)
                if held:
                    self._held[sort] = {"first": float(held["first"]), "last": float(held["last"]), "count": int(held["count"]),
                                        "names": [str(n) for n in held["names"]][:KEEP], "data": dict(held.get("data") or {})}
        except (OSError, RuntimeError, ValueError, TypeError, KeyError, AttributeError):
            pass            # then nothing waits

    def _store(self) -> None:
        """Caller holds the lock."""
        try:
            path = Path(self._file())
            if self._held:
                safe_store.atomic_write_json(path, self._held, keep_backup=False)
            else:
                path.unlink(missing_ok=True)
        except (OSError, RuntimeError, ValueError):
            pass            # then a restart forgets what waits


class PhoneFeed(EventFeed):
    """The event list of the phones: what belongs together arrives together."""

    def __init__(self, bundle: Bundle, maxlen: int = 500, versions: Any = None) -> None:
        """``versions`` = a ``version_news.VersionNews``."""
        super().__init__(maxlen)
        self.bundle, self.versions = bundle, versions
        self._begun = False
        self._ends: Optional[list[tuple[str, dict[str, Any]]]] = None

    def emit(self, kind: str, to: Optional[Collection[str]] = None, **data: Any) -> dict:
        if to is None:
            if kind == "free_claimed":
                data["names"] = self.bundle.named(int(data.get("count") or 0))
            if self._ends is not None and kind in ENDS:
                self._ends.append((kind, data))         # first the last packages, then "all done"
                return {}
            if self.bundle.take(kind, data):
                return {}
            if kind == "free_claimed":
                names, o = data["names"], self.bundle.options()
                if o["nb_way"] == EACH and len(names) == data.get("count") and len(names) > 1:
                    return [super(PhoneFeed, self).emit(kind, None, **{**data, "count": 1, "names": [n] if o["nb_names"] else []})
                            for n in names][-1]
                data["names"] = names[:o["nb_names"]]
        return super().emit(kind, to, **data)

    def at_once(self, kind: str, **data: Any) -> dict:
        """Past the bundle, such as a test."""
        return super().emit(kind, None, **data)

    def since(self, seq: int, phone: str = "") -> dict:
        """``single``: the phone must not combine what it fetches at once either."""
        out = super().since(seq, phone)
        return {**out, "single": True} if self.bundle.options()["nb_way"] == EACH else out

    def observe(self, status: dict) -> list[dict]:
        self._ends = []
        try:
            out = [e for e in super().observe(status) if e]
        finally:
            ends, self._ends = self._ends, None
        calm = self.bundle.options()["nb_way"] == CALM
        out += self._hand_over({ENDS[kind] for kind, _data in ends} if calm else ())
        out += [EventFeed.emit(self, kind, None, **data) for kind, data in ends]
        return out + [EventFeed.emit(self, "version", None, **data) for data in self._versions()]

    def _versions(self) -> list[dict[str, Any]]:
        if self.versions is None:
            return []
        begun, self._begun = self._begun, True
        last = None if begun else self.versions.again()
        return ([last] if last else []) + self.versions.ripe()

    def _hand_over(self, now_please: Iterable[str]) -> list[dict]:
        return [EventFeed.emit(self, kind, None, **data) for kind, data in self.bundle.ripe(set(now_please))]
