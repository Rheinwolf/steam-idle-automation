"""Which list is chosen when a view opens: all, open, done or skipped (v3.0.3).

Playtime, Achievements and Free Packages have tabs above their table. Every view used to begin with "All".
``list_start_tab`` names the tab for all of them, the three others may say something else for one view
("" = like all). ``list_start_when``: after every switch into the view, or only when the program starts;
then each view keeps the tab that was clicked last.

The phone gets the same answer with the status (:func:`for_phone`), its filters have a few names of their own.
"""
from __future__ import annotations

from typing import Any, Mapping

ALL, OPEN, DONE, SKIPPED, CHECKED = "all", "open", "done", "skipped", "checked"
TABS = (ALL, OPEN, DONE, SKIPPED)
SWITCH, START = "switch", "start"
WHENS = (SWITCH, START)
VIEWS = ("playtime", "achievements", "free")
LIKE = ""           # this view does what list_start_tab says
VIEW_TABS = {"playtime": (LIKE, *TABS), "achievements": (LIKE, ALL, OPEN, DONE, CHECKED, SKIPPED), "free": (LIKE, *TABS)}
FREE_NAMES = {OPEN: "waiting", DONE: "claimed"}      # Free Packages: what is done there has been added

DEFAULTS: dict[str, str] = {"list_start_tab": ALL, "list_start_when": SWITCH,
                            **{f"list_start_{view}": LIKE for view in VIEWS}}
_ALLOWED = {"list_start_tab": TABS, "list_start_when": WHENS, **{f"list_start_{view}": VIEW_TABS[view] for view in VIEWS}}


def options_from(settings: Any) -> dict[str, str]:
    """Valid values for every key; ``settings`` is a Settings object or a mapping."""
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    return {key: get(key, default) if get(key, default) in _ALLOWED[key] else default for key, default in DEFAULTS.items()}


def tab(settings: Any, view: str) -> str:
    """The tab this view opens with, by the name the view itself uses."""
    options = options_from(settings)
    chosen = options[f"list_start_{view}"] or options["list_start_tab"]
    return FREE_NAMES.get(chosen, chosen) if view == "free" else chosen


def every_time(settings: Any) -> bool:
    return options_from(settings)["list_start_when"] == SWITCH


def for_phone(settings: Any) -> dict[str, str]:
    """The filters the phone app begins its lists with. Its playtime list has none for skipped games."""
    out = {view: tab(settings, view) for view in VIEWS}
    if out["playtime"] == SKIPPED:
        out["playtime"] = ALL
    return out
