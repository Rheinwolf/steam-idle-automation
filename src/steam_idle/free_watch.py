"""Watcher mode for limited-time free giveaways (#13 of the comparison checklist).

While the app is open it asks the Steam Store every few hours which paid games are
currently 100 % off ("free to keep") and claims the ones the account does not own yet.

Steam lists such giveaways under the search filter ``maxprice=free`` together with
``specials=1`` (only discounted items), so permanent free-to-play titles are left out.
The state (last check, what was already seen) lives in ``free_watch.json`` and is shared
with the Flutter app, which uses the same file and the same rules.
"""

from __future__ import annotations

import json
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

from .freepackages import (
    STORE_SEARCH_URL,
    USER_AGENT,
    ClaimedHistory,
    FreeItem,
    FreePackagesError,
    parse_search_results_html,
)

WATCH_HOURS_MAX = 168          # once a week at most
WATCH_SEEN_MAX = 500           # keep the file small
WATCH_HISTORY_MAX = 50         # last found giveaways shown in the log


def giveaway_search_params(start: int = 0, count: int = 100) -> dict[str, str]:
    """Store search for paid items that are free right now (100 % discount)."""
    return {
        "query": "",
        "start": str(max(0, start)),
        "count": str(max(1, min(count, 100))),
        "maxprice": "free",
        "specials": "1",
        "infinite": "1",
    }


def find_giveaways(opener: Optional[Callable[..., object]] = None,
                   max_pages: int = 3) -> list[FreeItem]:
    """Return the giveaways Steam lists right now (usually a handful)."""
    fetch = urllib.request.urlopen if opener is None else opener
    found: list[FreeItem] = []
    seen: set[str] = set()
    start = 0
    for _ in range(max(1, max_pages)):
        url = STORE_SEARCH_URL + "?" + urllib.parse.urlencode(giveaway_search_params(start))
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with fetch(req, timeout=20) as resp:  # type: ignore[operator]
                raw = resp.read().decode("utf-8", errors="replace")
            payload = json.loads(raw)
        except ValueError as exc:
            raise FreePackagesError("Steam Store search returned invalid JSON.", retryable=True) from exc
        except Exception as exc:  # network errors: report, the next check tries again
            raise FreePackagesError(f"Could not query Steam Store search: {exc}", retryable=True) from exc
        page = parse_search_results_html(str(payload.get("results_html") or ""))
        for item in page:
            if item.key not in seen:
                seen.add(item.key)
                found.append(item)
        total = int(payload.get("total_count") or 0)
        start += 100
        if not page or start >= total:
            break
    return found


def select_new_giveaways(items: Iterable[FreeItem], history: ClaimedHistory,
                         owned_appids: Iterable[int] = ()) -> list[FreeItem]:
    """Giveaways worth claiming: not owned, not claimed before, not skipped before."""
    owned = set(owned_appids)
    out: list[FreeItem] = []
    for item in items:
        if item.appid is not None and (item.appid in owned or item.appid in history.appids):
            continue
        if item.subid is not None and item.subid in history.subids:
            continue
        if item.key in history.skipped:
            continue
        out.append(item)
    return out


@dataclass
class WatchState:
    last_check: float = 0.0               # Unix time of the last finished check
    seen: list[str] = field(default_factory=list)   # FreeItem keys found before
    history: list[dict] = field(default_factory=list)  # [{"key","name","time","result"}]

    def is_due(self, hours: float, now: Optional[float] = None) -> bool:
        if hours <= 0:
            return False
        now = time.time() if now is None else now
        return now - self.last_check >= hours * 3600.0

    def next_check_at(self, hours: float) -> float:
        return self.last_check + max(0.0, hours) * 3600.0 if hours > 0 else 0.0

    def remember(self, items: Iterable[FreeItem], results: dict[str, str],
                 now: Optional[float] = None) -> list[FreeItem]:
        """Store a finished check; returns the items not seen in earlier checks."""
        now = time.time() if now is None else now
        self.last_check = now
        fresh: list[FreeItem] = []
        known = set(self.seen)
        for item in items:
            if item.key not in known:
                fresh.append(item)
                self.seen.append(item.key)
                known.add(item.key)
        for item in items:
            if item.key in results:
                self.history.append({"key": item.key, "name": item.display_name,
                                     "time": now, "result": results[item.key]})
        self.seen = self.seen[-WATCH_SEEN_MAX:]
        self.history = self.history[-WATCH_HISTORY_MAX:]
        return fresh


def load_watch_state(path: Path) -> WatchState:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return WatchState()
    if not isinstance(raw, dict):
        return WatchState()
    try:
        last = float(raw.get("last_check") or 0.0)
    except (TypeError, ValueError):
        last = 0.0
    seen = [str(x) for x in raw.get("seen", []) if isinstance(x, (str, int))]
    hist = [h for h in raw.get("history", []) if isinstance(h, dict)]
    return WatchState(last_check=last, seen=seen[-WATCH_SEEN_MAX:], history=hist[-WATCH_HISTORY_MAX:])


def save_watch_state(state: WatchState, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps({"last_check": state.last_check, "seen": state.seen,
                               "history": state.history}, indent=2), encoding="utf-8")
    tmp.replace(path)


def normalize_watch_hours(value: object) -> int:
    try:
        hours = int(float(str(value)))
    except (TypeError, ValueError):
        return 0
    return max(0, min(hours, WATCH_HOURS_MAX))
