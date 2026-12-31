"""Live pages for the phone (v3.7.1): a question waits until its answer is another one, and only what changed travels.

``GET /api/v1/<page>?...&known=<rev>&wait=<seconds>`` answers ``{"rev": ..., "live": <pace>, "part": {...}, "drop": [...]}``.
``rev`` stands for what the phone has: a few digits for every field at the top of the answer. The phone puts ``part`` over
what it has, takes the fields in ``drop`` away and asks again. A phone that has nothing yet says ``known=0``. Nothing about a phone is kept here.
"""
from __future__ import annotations

import hashlib
import json
import time
from typing import Any, Callable, Optional

# Every GET that only reads. The others are answered as always, whatever the phone asks for.
PAGES = frozenset({
    "status", "details", "games", "game", "friends", "friend_ach", "night", "paid", "wishes", "level", "shots", "room", "diary",
    "trophies", "gone", "players", "jotter", "companions", "shops", "addons", "launch", "cloud", "mods", "pile", "downloads",
    "steamcheck", "saves", "news", "buy", "net", "phones",
})
ONCE = ("open", "again", "roll", "text", "id")      # these start something or are asked for one time
WAIT_MAX = 50                           # seconds; an iPhone and a mailbox keep a quiet line that long
WAITERS = 40                            # questions that wait at the same time; one more is answered at once
PACE = 1.0                              # seconds between two answers of a page, at least
SHARE = 20                              # looking again takes at most one part in so many of the time
REV_MAX = 1200
CLOCKS = {"time", "now"}                # go on by themselves, so they are no news; they travel with every answer


def _print(name: str, value: Any) -> str:
    if name == "server" and isinstance(value, dict):
        value = {k: v for k, v in value.items() if k != "uptime"}
    return hashlib.sha256(json.dumps(value, sort_keys=True, default=str).encode("utf-8", "replace")).hexdigest()[:8]


def marks(answer: dict[str, Any]) -> dict[str, str]:
    return {name: _print(name, value) for name, value in answer.items() if name not in CLOCKS}


def rev_of(found: dict[str, str]) -> str:
    text = ".".join(f"{name}~{mark}" for name, mark in sorted(found.items()))
    return text if len(text) <= REV_MAX else "*~" + hashlib.sha256(text.encode()).hexdigest()[:16]


def read_rev(text: str) -> dict[str, str]:
    return dict(pair.split("~", 1) for pair in text.split(".") if "~" in pair)


def changes(answer: dict[str, Any], known: str, pace: float) -> Optional[dict[str, Any]]:
    """What to tell a phone that has ``known``; None = nothing new."""
    found = marks(answer)
    rev = rev_of(found)
    if rev == known:
        return None
    had = read_rev(known)
    if rev.startswith("*") or "*" in had:
        had = {}                        # too many fields to name them: all of it
    part = {name: value for name, value in answer.items() if name in CLOCKS or had.get(name) != found[name]}
    return {"rev": rev, "live": pace, "part": part, "drop": sorted(set(had) - set(answer)), "all": not had}


def follow(look: Callable[[], tuple[int, Any]], known: str, wait: float, pace: float, alive: Callable[[], bool],
           *, clock: Callable[[], float] = time.monotonic, sleep: Callable[[float], None] = time.sleep) -> tuple[int, Any]:
    """``look`` = (HTTP status, answer). Without ``known`` or ``wait`` the answer goes out at once, else as soon as it is
    another one, never sooner than after ``pace`` seconds."""
    end = clock() + wait
    pause = pace if wait > 0 and known not in ("", "0") else 0.0
    while True:
        left = pause
        while left > 0 and alive():     # in small steps: a phone that has gone frees its place soon
            sleep(min(1.0, left))
            left -= 1.0
        begun = clock()
        status, answer = look()
        if status != 200 or not isinstance(answer, dict):
            return status, answer
        news = changes(answer, known, pace)
        if news is not None:
            return 200, news
        if clock() >= end or not alive():
            return 200, {"rev": known, "live": pace, "part": {k: v for k, v in answer.items() if k in CLOCKS}, "drop": [], "all": False}
        pause = min(max(PACE, SHARE * (clock() - begun)), max(0.1, end - clock()))
