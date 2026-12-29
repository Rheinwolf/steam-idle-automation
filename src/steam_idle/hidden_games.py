"""Games that somebody does not want to see (v3.2.2).

Hiding is about looking, not about running: a hidden game leaves the lists, but it goes on idling and counts in the sums,
unless ``hide_alone`` or ``hide_sums`` say otherwise. That is the difference to the exclusion list, which stops a game and
still shows it. The log and Steam itself know nothing of it.

``gone`` answers which AppIDs a place leaves out; every list asks it with the name of its place.
"""
from __future__ import annotations

from typing import Any, Callable, Collection, Iterable, TypeVar

LIBRARY, TOOLS, FILES, PHONE = PLACES = ("library", "tools", "files", "phone")
DEFAULTS: dict[str, Any] = {
    "hidden_games": [], "hide_places": list(PLACES),
    "hide_running": False,      # shown all the same while it runs
    "hide_alone": False,        # neither idled nor unlocked, like the exclusion list
    "hide_sums": True,          # counts in totals and progress
    "hide_note": True,          # the line under the list says how many are hidden
}
EVERY = "every"             # filter of ``remote_list`` for this PC's own questions: hidden games as well
NONE: frozenset[int] = frozenset()
T = TypeVar("T")


def clean_ids(value: Any) -> list[int]:
    out: set[int] = set()
    for x in value if isinstance(value, (list, tuple, set, frozenset)) else ():
        if isinstance(x, bool):
            continue
        try:
            out.add(int(x))
        except (TypeError, ValueError, OverflowError):
            continue
    return sorted(a for a in out if a > 0)


def options_from(settings: Any) -> dict[str, Any]:
    """Every option, repaired."""
    out = {key: getattr(settings, key, usual) for key, usual in DEFAULTS.items()}
    places = out["hide_places"]
    out["hidden_games"] = clean_ids(out["hidden_games"])
    out["hide_places"] = [p for p in PLACES if p in places] if isinstance(places, (list, tuple)) else list(PLACES)
    for key, usual in DEFAULTS.items():
        if isinstance(usual, bool) and not isinstance(out[key], bool):
            out[key] = usual
    return out


def ids(settings: Any) -> frozenset[int]:
    return frozenset(getattr(settings, "hidden_games", None) or ())


def running(*snaps: Any) -> frozenset[int]:
    """AppIDs with a job in one of these scheduler snapshots."""
    return frozenset(j.appid for snap in snaps if snap is not None for j in snap.running)


def gone(settings: Any, place: str, running: Collection[int] = ()) -> frozenset[int]:
    """AppIDs this place leaves out. ``running``: the games that run right now."""
    hidden = ids(settings)
    if not hidden or place not in getattr(settings, "hide_places", PLACES):
        return NONE
    return hidden.difference(running) if running and getattr(settings, "hide_running", False) else hidden


def shown(items: Iterable[T], settings: Any, place: str, running: Collection[int] = (),
          key: Callable[[T], int] = lambda x: x.appid) -> list[T]:     # type: ignore[attr-defined]
    """What is left for a list of this place, in the same order."""
    out = gone(settings, place, running)
    return [x for x in items if key(x) not in out] if out else list(items)


def counted(games: Iterable[T], settings: Any, place: str, running: Collection[int] = ()) -> list[T]:
    """The games for the sums of this place."""
    return list(games) if getattr(settings, "hide_sums", True) else shown(games, settings, place, running)


def left_alone(settings: Any) -> list[int]:
    """The exclusion list, with the hidden games on it if they are to be left alone as well."""
    excluded = list(getattr(settings, "excluded", None) or ())
    return [*excluded, *ids(settings).difference(excluded)] if getattr(settings, "hide_alone", False) else excluded


def with_game(settings: Any, appids: Iterable[int], hide: bool = True) -> list[int]:
    """The new value of ``hidden_games``."""
    hidden, chosen = ids(settings), clean_ids(list(appids))
    return sorted(hidden.union(chosen) if hide else hidden.difference(chosen))
