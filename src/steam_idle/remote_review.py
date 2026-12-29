"""The year in review for the phone (v2.7.7): the numbers of the personnel file, without any words.

The window's thread only takes a :class:`remote_details.Snapshot`; the files are read on the thread of the
phone server. Steam's Replay may take longer than a phone in the mailbox waits, so it is asked for on a
thread of its own: the first answer says ``loading`` and the phone asks again.

Days go out as text (``2026-12-14``) in the clock of the PC, so a phone in another time zone shows the same
days. Names are left out when the PC hides them. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import datetime as _dt
import threading
import time
from typing import Any, Callable, Collection, Mapping, Optional

from . import ach_extras, config as cfg, hidden_games, idle_review, play_history, steam_replay
from .rank_engine import account_id
from .remote_details import Snapshot

KEEP_SECONDS = {steam_replay.READY: 1800.0}     # so long an answer of Steam is good
RETRY_SECONDS = 60.0                            # every other answer: a new login or network gets its chance soon
KEEP_ANSWERS = 12


class Replays:
    """Asks Steam once per account and year and remembers the answer for a while."""

    def __init__(self, fetch: Callable[..., steam_replay.Replay] = steam_replay.fetch,
                 clock: Callable[[], float] = time.monotonic) -> None:
        self._fetch, self._clock = fetch, clock
        self._lock = threading.Lock()
        self._kept: dict[tuple, tuple[float, steam_replay.Replay]] = {}
        self._asking: dict[tuple, threading.Thread] = {}

    def get(self, steamid: str, year: int, login: str, api_key: str) -> steam_replay.Replay:
        """At once: what is known, else ``loading`` while a thread asks."""
        key = (steamid, year, login, api_key)
        with self._lock:
            kept = self._kept.get(key)
            if kept is not None and 0 <= self._clock() - kept[0] < KEEP_SECONDS.get(kept[1].state, RETRY_SECONDS):
                return kept[1]
            if key not in self._asking:
                thread = threading.Thread(target=self._ask, args=(key,), name="phone-replay", daemon=True)
                self._asking[key] = thread
                thread.start()
        return steam_replay.Replay(year)

    def _ask(self, key: tuple) -> None:
        found = steam_replay.Replay(key[1], steam_replay.CHANGED)
        try:
            found = self._fetch(*key)
        finally:
            with self._lock:
                self._asking.pop(key, None)
                self._kept.pop(key, None)
                self._kept[key] = (self._clock(), found)
                while len(self._kept) > KEEP_ANSWERS:
                    self._kept.pop(next(iter(self._kept)))

    def wait(self, timeout: float = 5.0) -> None:
        """For tests: until nobody is asking any more."""
        with self._lock:
            threads = list(self._asking.values())
        for thread in threads:
            thread.join(timeout)


REPLAYS = Replays()


def _day(value: Any) -> str:
    return (value if isinstance(value, _dt.date) else _dt.date.fromtimestamp(value)).isoformat()


def _named(rows: list, names: Mapping[int, str], shown: bool) -> list[dict]:
    """``appid`` 0 and no name when the PC hides the names: the cover would tell as much."""
    return [{"appid": appid if shown else 0, "name": names.get(appid, f"App {appid}") if shown else "",
             "seconds": round(seconds)} for appid, seconds in rows]


def _replay(found: steam_replay.Replay, names: Mapping[int, str], opts: Mapping, skip: Collection[int] = ()) -> dict:
    out: dict = {"state": found.state, "page": steam_replay.page_address(found.year)}
    if found.state == steam_replay.READY:
        out.update(seconds=found.seconds, sessions=found.sessions, games=found.games, new_games=found.new_games,
                   achievements=found.achievements, streak=found.streak,
                   months=list(found.months) if opts["review_steam_months"] else [],
                   top=_named([x for x in found.top if x[0] not in skip][:opts["review_steam_top"]], names, opts["review_names"]))
    return out


def document(review: idle_review.Review, years: list[int], opts: Mapping) -> dict:
    """The review as the phone gets it. Seconds are whole seconds, days are days of the PC's clock."""
    r, shown = review, bool(opts["review_names"])
    return {
        "year": r.year, "years": years,
        "options": {"names": shown, "humor": opts["review_humor"], "animate": opts["review_animate"],
                    "steam": opts["review_steam"], "compare": opts["review_steam_compare"]},
        "since": _day(r.since) if r.since is not None else None, "until": _day(max(r.until - 1, 0)),
        "from_log": r.from_log,
        "seconds": round(r.machine), "clock": round(r.clock), "factor": round(r.factor, 2), "runs": r.runs,
        "games": r.games, "most": r.most, "longest": round(r.longest[1]) if r.longest else None,
        "days": {_day(d): round(s) for d, s in sorted(r.days.items())},
        "best_day": {"day": _day(r.best_day[0]), "seconds": round(r.best_day[1])} if r.best_day else None,
        "hours": [round(s) for s in r.hours],
        "top": _named([(appid, seconds) for appid, _name, seconds in r.top], r.names, shown),
        "unlocked": r.unlocked, "unlocked_games": r.unlocked_games, "unlock_months": list(r.unlock_months),
        "unlock_day": {"day": _day(r.unlock_day[0]), "count": r.unlock_day[1]} if r.unlock_day else None,
        "unlock_read": r.unlock_read, "unlock_total": r.unlock_total, "free": r.free,
        "replay": _replay(r.replay, r.names, opts, r.skip) if r.replay is not None else None,
    }


def _times(snap: Snapshot) -> dict[int, dict[str, int]]:
    try:
        cache = snap.extras.cache() if snap.extras is not None else ach_extras.ExtrasCache(cfg.CACHE_DIR / ach_extras.CACHE_FILE)
        return cache.times_of(account_id(snap.settings))
    except Exception:  # noqa: BLE001 - a broken cache file must not cost the other pages
        return {}


def answer(snap: Snapshot, year: int = 0, now: Optional[float] = None, replays: Optional[Replays] = None) -> dict:
    """Answer of ``GET /api/v1/review``. A year nothing is known about (or none) becomes the one to look back on."""
    s, now = snap.settings, time.time() if now is None else now
    opts, sid = idle_review.options_from(s), play_history.account_of(s)
    history, times = idle_review.load(cfg.DATA_DIR, sid), _times(snap)
    known = idle_review.years(history, times, now)
    if year not in known:
        wanted = idle_review.season(_dt.date.fromtimestamp(now))
        year = wanted if wanted in known else known[0]
    names = {g.appid: g.name for g in snap.games}
    review = idle_review.build(history, times, year, now, opts, names,
                               sum(g.achievements_unlocked > 0 for g in snap.games), hidden_games.gone(s, hidden_games.PHONE))
    if opts["review_steam"]:
        review.replay = (replays or REPLAYS).get(sid, year, s.free_steam_login_secure, s.api_key.strip())
    return document(review, known, opts)
