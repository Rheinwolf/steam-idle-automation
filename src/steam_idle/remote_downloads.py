"""Steam's downloads for the phone (v3.4.6): what loads, what waits and what was loaded.

Nothing is sent before the PC allows it (``remote_downloads``), and only over the encrypted line. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

from typing import Any, Mapping

from . import downloads as dl, hidden_games
from .downloads_desk import DownloadsDesk
from .remote_friends import paged


def _item(x: dl.Item) -> dict[str, Any]:
    return {"appid": x.appid, "name": x.name, "state": x.state, "need": x.need, "have": x.have, "share": x.share, "install": x.install, "planned": x.planned}


def _done(d: dl.Done) -> dict[str, Any]:
    return {"appid": d.appid, "name": d.name, "at": d.at, "size": d.size, "install": d.install, "secs": d.secs, "speed": round(d.speed)}


def answer(desk: DownloadsDesk, ask: Mapping[str, str]) -> dict[str, Any]:
    """Answer of ``GET /api/v1/downloads``. Any thread."""
    if desk.options["dl_on"]:
        desk.post(desk.wake)
    view, items, done = desk.view, desk.items(hidden_games.PHONE), desk.done(hidden_games.PHONE)
    s, big = dl.sums(items), max(done, key=lambda d: d.size, default=None)
    out = {"on": desk.options["dl_on"], "loaded": view.loaded, "error": view.error, "now": int(desk._clock()), "looked": int(view.looked), "unit": desk.options["dl_unit"],
           "way": view.way, "until": int(view.until), "allow": view.rules.allow, "hours": list(view.rules.window) if view.rules.window is not None else None,
           "limit": view.rules.limit * 125,
           "open": [_item(x) for x in items[:100]], "sums": {"games": s.games, "need": s.need, "have": s.have, "speed": round(s.speed), "seconds": round(s.seconds)},
           "all": {"games": len(done), "size": sum(d.size for d in done), "name": big.name if big else "", "big": big.size if big else 0}}
    return paged(out, [_done(d) for d in done], ask)
