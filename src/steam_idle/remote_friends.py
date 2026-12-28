"""The comparison with friends for the phone (v3.2.1): what the page on the PC shows, in pieces.

Nothing is sent before the PC allows it (``remote_friends``), and only over the encrypted line. The phone may
look at it another way (measure, only common games …) without changing the options of the PC. Searching and
paging happen here: a friend can have thousands of games. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Collection, Mapping, Optional

from . import friend_hours as fh

PAGE_MAX = 200
SHOWN = ("all", "ahead", "behind")      # one friend: every game, those I have more hours in, those the friend has


def switch(ask: Mapping[str, str], key: str, default: bool) -> bool:
    return {"1": True, "0": False}.get(ask.get(key, ""), default)


def _number(text: Any, default: int) -> int:
    try:
        return max(0, int(text))
    except (TypeError, ValueError):
        return default


def options(opts: Mapping[str, Any], ask: Mapping[str, str]) -> dict[str, Any]:
    """The options of the PC with what this one question wants differently."""
    by = ask.get("by", "")
    return {**opts, "fc_by": by if by in fh.MEASURES else opts["fc_by"], "fc_played": switch(ask, "played", opts["fc_played"])}


def reading(desk: Optional[fh.Desk]) -> dict[str, Any]:
    """How far the PC is, and what it has: ``at`` is when the own hours were read, 0 = never."""
    if desk is None:
        return {"running": False, "done": 0, "total": 0, "error": "key", "at": 0, "open": 0, "closed": 0}
    states = [desk.book.shelf(f.id).state for f in desk.friends()]
    good = states.count(fh.OK)
    return {"running": desk.running, "done": desk.done, "total": desk.total, "error": "" if desk.running else desk.error,
            "at": int(desk.book.shelf(desk.me).time), "open": good, "closed": len(states) - good}


def _row(r: Optional[fh.Row]) -> Optional[dict[str, Any]]:
    """My own row has no name, the phone writes "You"."""
    return None if r is None else {
        "id": r.id, "name": "" if r.me else r.name, "me": r.me, "state": r.state, "at": int(r.time), "place": r.place,
        "minutes": r.minutes, "recent": r.recent, "games": r.games, "shared": r.shared, "ahead": r.ahead}


def answer(desk: Optional[fh.Desk], ask: Mapping[str, str], has_key: bool = True, gone: Collection[int] = ()) -> dict[str, Any]:
    """Answer of ``GET /api/v1/friends``. ``open=1``: the page has just been opened, so what is too old is read again.
    ``gone``: hidden games (v3.2.2); they count in the sums, but have no line."""
    if desk is not None and ask.get("open") == "1" and has_key and desk.options["fc_open"] and not desk.running and not desk.fresh:
        desk.start()
    base = desk.options if desk is not None else fh.options_from({})
    opts, view = options(base, ask), ask.get("view", "")
    if view not in fh.VIEWS:
        view = fh.GAMES if base["fc_view"] == fh.GAMES else fh.FRIENDS
    out: dict[str, Any] = {"view": view, "by": opts["fc_by"], "played": opts["fc_played"], "reading": reading(desk),
                           "now": int(time.time())}
    rows: list[dict[str, Any]] = []
    if desk is not None:
        desk.book.look_again()
        friends, mine, shelves, names = desk.friends(), desk.mine(), dict(desk.book.shelves), dict(desk.book.names)
        if view == fh.FRIENDS:
            people = fh.ranking(fh.Friend(desk.me), mine, friends, shelves, opts)
            above, me, below = fh.around(people)
            out.update(me=_row(me), above=_row(above), below=_row(below if below is not None and below.ahead < 0 else None),
                       counted=sum(r.counted for r in people))
            rows = [_row(r) or {} for r in people]
        elif view == fh.GAMES:
            rows = [{"appid": g.appid, "name": g.name, "mine": g.mine, "place": g.place if g.mine else 0, "owners": g.owners,
                     "best": g.best, "best_minutes": g.best_minutes} for g in fh.by_game(mine.games, friends, shelves, names, opts) if g.appid not in gone]
        else:
            who = next((f for f in friends if f.id == ask.get("with")), None)
            shelf = shelves.get(who.id, fh.Shelf()) if who is not None else fh.Shelf()
            games = fh.together(mine.games, shelf.games, names, opts) if shelf.state == fh.OK else []
            out.update(friend=None if who is None else {"id": who.id, "name": who.title, "state": shelf.state, "at": int(shelf.time)},
                       common=len(games), more=sum(g.ahead > 0 for g in games), less=sum(g.ahead < 0 for g in games))
            shown = ask.get("show") if ask.get("show") in SHOWN else "all"
            rows = [{"appid": g.appid, "name": g.name, "mine": g.mine, "theirs": g.theirs} for g in games if g.appid not in gone
                    and (shown == "all" or (g.ahead > 0 if shown == "ahead" else g.ahead < 0))]
    return paged(out, rows, ask)


def paged(out: dict[str, Any], rows: list[dict[str, Any]], ask: Mapping[str, str]) -> dict[str, Any]:
    """The answer with the part of the rows that was asked for: the search, then the page."""
    words = ask.get("q", "").strip().casefold()
    if words:
        rows = [r for r in rows if words in r["name"].casefold()]
    offset, limit = _number(ask.get("offset"), 0), min(PAGE_MAX, max(1, _number(ask.get("limit"), 50)))
    return {**out, "total": len(rows), "offset": offset, "items": rows[offset:offset + limit]}


def action(desk: Any, name: str, body: Mapping[str, Any], has_key: bool, t: Any, start: str = "friends_") -> dict[str, Any]:
    """``friends_load`` (everybody, or only ``with``) and ``friends_stop``; ``friend_ach_…`` for the achievements (v3.2.6)."""
    if name == start + "stop":
        if desk is not None:
            desk.stop()
        return {"ok": True, "message": ""}
    if name != start + "load":
        return {"ok": False, "error": "unknown action"}
    if desk is None or not has_key:
        return {"ok": False, "error": t("fc_err_key")}
    who = str(body.get("with") or "")
    if who and all(f.id != who for f in desk.friends()):
        return {"ok": False, "error": "unknown friend"}
    desk.start(not who, (who,) if who else ())      # already reading: nothing to add, the phone sees how far it is
    return {"ok": True, "message": ""}
