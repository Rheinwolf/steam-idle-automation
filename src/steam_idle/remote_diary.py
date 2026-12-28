"""The diary for the phone (v3.4.1): what was really played, without the idling. It can only be read there.

Nothing is sent before the PC allows it (``remote_diary``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

from typing import Any, Mapping

from . import hidden_games, play_diary as pd
from .diary_desk import DiaryDesk, can_watch
from .remote_friends import paged

SHOWN = ("games", "days", "sessions", "library")


def answer(desk: DiaryDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/diary``. Any thread."""
    place = hidden_games.PHONE
    desk.post(desk.wake)
    view = desk.view
    show = ask.get("show", "") if ask.get("show") in SHOWN else SHOWN[0]
    period = ask.get("period", "") if ask.get("period") in pd.PERIODS else "week"
    s, library, name = desk.summary(period, place), desk.library(place), desk.name
    rows: list[dict[str, Any]]
    if show == "games":
        own = {g.appid: g.own for g in library}
        rows = [{"appid": g.appid, "name": name(g.appid), "seconds": g.seconds, "sessions": g.sessions, "longest": g.longest, "end": g.last, "own": own.get(g.appid, -1)} for g in s.games]
    elif show == "days":
        rows = [{"day": d.day.isoformat(), "name": ", ".join(map(name, d.games)), "seconds": d.seconds} for d in s.days]
    elif show == "sessions":
        rows = [{"appid": x.appid, "name": name(x.appid), "start": x.start, "end": x.end, "seconds": x.seconds} for x in s.listed]
    else:
        rows = [{"appid": g.appid, "name": g.name, "total_min": g.total, "idled": g.idled, "own": g.own} for g in library]
    out = {"on": desk.options["diary_on"], "watch": can_watch(), "loaded": view.loaded, "running": view.running, "failed": view.failed, "now": int(desk._clock()), "since": view.since,
           "idle_since": int(view.idle_since), "show": show, "period": period,
           "playing": [{"appid": a, "name": name(a), "start": since} for a, since in desk.playing(place)],
           "sum": {"seconds": s.seconds, "sessions": s.sessions, "days": len(s.days), "longest": s.longest, "before": -1 if s.before is None else s.before},
           "counts": {"games": len(s.games), "days": len(s.days), "sessions": len(s.listed), "library": len(library)},
           "library": {"total": sum(g.total for g in library), "idled": sum(g.idled for g in library)}}
    return paged(out, rows, ask)
