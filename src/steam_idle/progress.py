"""The whole library as rows for the overview table, with progress per title and overall."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional

from .config import Settings
from .library import Game
from .scheduler import Snapshot, passes_filter

# Row states, in the order they are sorted in the table
ROW_RUNNING = "running"
ROW_WAITING = "waiting"
ROW_OPEN = "open"
ROW_DONE = "done"
ROW_EXCLUDED = "excluded"
ROW_FILTERED = "filtered"
ORDER = {ROW_RUNNING: 0, ROW_WAITING: 1, ROW_OPEN: 2, ROW_DONE: 3, ROW_EXCLUDED: 4, ROW_FILTERED: 5}


@dataclass
class Row:
    appid: int
    name: str
    kind: str
    state: str
    played_hours: float
    fraction: float
    detail: str = ""  # e.g. worker state or achievements

    @property
    def counts(self) -> bool:
        """Excluded and filtered titles do not count towards the overall progress."""
        return self.state not in (ROW_EXCLUDED, ROW_FILTERED)


@dataclass
class LibraryView:
    rows: list[Row]
    fraction: float  # overall progress of every counted title
    counted: int
    done: int


def build_view(games: Iterable[Game], settings: Settings, done: set[int], snapshot: Optional[Snapshot],
               session_seconds: Optional[dict[int, float]] = None, active: bool = False) -> LibraryView:
    """``session_seconds``: time already idled in this session for titles whose run has ended.

    Playtime from the Web API only changes when the library is loaded again, so the
    window adds what it has idled itself to show up-to-date numbers.
    """
    session = dict(session_seconds or {})
    running = {}
    pending = set()
    if snapshot is not None:
        for appid, seconds in snapshot.completed.items():
            session[appid] = session.get(appid, 0.0) + seconds
        if active:
            running = {job.appid: job for job in snapshot.running}
            pending = {g.appid for g in snapshot.pending}
    excluded = set(settings.excluded)
    target = settings.skip_above_hours
    rows = []
    for game in games:
        job = running.get(game.appid)
        extra = session.get(game.appid, 0.0) + (job.elapsed if job else 0.0)
        played = game.playtime_hours + extra / 3600
        if target > 0:
            fraction = min(1.0, played / target)
        elif game.appid in done:
            fraction = 1.0
        else:
            fraction = job.fraction if job else 0.0
        if not passes_filter(game, settings):
            state = ROW_FILTERED
        elif game.appid in excluded:
            state = ROW_EXCLUDED
        elif job is not None:
            state = ROW_RUNNING
        elif game.appid in pending:
            state = ROW_WAITING
        elif fraction >= 1.0 or (target <= 0 and game.appid in done):
            state = ROW_DONE
        else:
            state = ROW_OPEN
        rows.append(Row(game.appid, game.name, game.kind, state, played, fraction, job.state if job else ""))
    rows.sort(key=lambda r: (ORDER[r.state], -r.fraction if r.state == ROW_OPEN else 0, r.name.lower()))
    counted = [r for r in rows if r.counts]
    overall = sum(r.fraction for r in counted) / len(counted) if counted else 0.0
    return LibraryView(rows, overall, len(counted), sum(1 for r in counted if r.state == ROW_DONE))
