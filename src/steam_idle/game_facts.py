"""Playthrough time and ProtonDB rating beside the Steam catalog (v4.3.3).

The store search and the collection rules both ask "how long is it" and "does it run on Linux".
Steam's catalog does not know either, so the answers come from :mod:`beat_times` (IGDB and own
times) and :mod:`protondb`. This module reads what is already here, and gets what is missing.
"""
from __future__ import annotations

import time
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import beat_times, protondb

BEAT, PROTON = "beat", "proton"
KINDS = (BEAT, PROTON)


@dataclass
class GameFacts:
    """An AppID that is missing in a table was never asked for; that differs from "has none"."""
    beat: dict[int, Optional[float]] = field(default_factory=dict)      # hours; None = IGDB has no time
    proton: dict[int, protondb.Rating] = field(default_factory=dict)
    old: dict[str, set[int]] = field(default_factory=dict)               # kind -> answers older than the options allow

    def current(self, kind: str, appid: int) -> bool:
        """Known and not too old: no need to ask again."""
        return self.knows(kind, appid) and appid not in self.old.get(kind, ())

    def knows(self, kind: str, appid: int) -> bool:
        return appid in (self.beat if kind == BEAT else self.proton)


def _beat_table(times: dict[int, beat_times.BeatTime], own: dict[int, float],
                opts: dict[str, Any]) -> dict[int, Optional[float]]:
    return {a: beat_times.base_hours(a, times, own, opts) for a in {*times, *own}}


def load(cache_dir: Path, data_dir: Path, settings: Any) -> GameFacts:
    """What is stored on this computer, without asking anybody."""
    times = beat_times.load_cache(Path(cache_dir) / beat_times.CACHE_FILE_NAME)
    own = beat_times.load_own(Path(data_dir) / beat_times.OWN_FILE_NAME)
    ratings, opts, now = protondb.load_cache(Path(cache_dir) / protondb.CACHE_FILE_NAME), beat_times.options_from(settings), time.time()
    beat_age, proton_age = opts["beat_cache_days"] * 86400, protondb.options_from(settings)["proton_cache_days"] * 86400
    return GameFacts(_beat_table(times, own, opts), ratings, {
        BEAT: {a for a, x in times.items() if a not in own and now - x.fetched >= beat_age},
        PROTON: {a for a, x in ratings.items() if now - x.fetched >= proton_age}})


def fetch(beat: Iterable[int], proton: Iterable[int], cache_dir: Path, data_dir: Path, settings: Any, *,
          force: bool = False, opener: Callable[..., Any] = urllib.request.urlopen,
          pause: Callable[[float], None] = time.sleep, should_stop: Callable[[], bool] = lambda: False,
          on_progress: Callable[[int, int], None] = lambda done, total: None) -> tuple[GameFacts, dict[str, str]]:
    """Ask IGDB and ProtonDB for these games: everything known afterwards, and what went wrong per kind.

    ``on_progress`` counts the ProtonDB questions; IGDB answers for 200 games at once.
    """
    errors: dict[str, str] = {}
    beat, proton = list(beat), list(proton)
    if beat and not should_stop():
        result = beat_times.refresh(beat, cache_dir, data_dir, settings, force=force, opener=opener, pause=pause,
                                    show=False)
        if result.error:
            errors[BEAT] = result.error
    if proton and not should_stop():
        _ratings, error = protondb.refresh(proton, cache_dir, settings, force=force, opener=opener, pause=pause,
                                               should_stop=should_stop, on_progress=on_progress)
        if error:
            errors[PROTON] = error
    return load(cache_dir, data_dir, settings), errors
