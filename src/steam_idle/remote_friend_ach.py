"""The achievements of the friends for the phone (v3.2.6): what the page on the PC shows, in pieces.

Like :mod:`remote_friends`, whose rules count here as well: nothing is sent before the PC allows it
(``remote_friend_achievements``), only over the encrypted line, and asking changes no option of the PC.
Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Collection, Mapping, Optional

from . import friend_achievements as fa, friend_hours as fh
from .i18n import LANGUAGE_NAMES, steam_language
from .remote_friends import paged, switch

GAME = "game"                           # one game with every achievement, beside one friend
SHOWN = {"ahead": fa.MINE, "behind": fa.THEIRS}     # the words of the comparison of hours


def options(opts: Mapping[str, Any], ask: Mapping[str, str]) -> dict[str, Any]:
    """The options of the PC with what this one question wants differently."""
    by = ask.get("by", "")
    return {**opts, "fa_by": by if by in fa.MEASURES else opts["fa_by"], "fa_started": switch(ask, "played", opts["fa_started"])}


def reading(desk: Optional[fa.Desk]) -> dict[str, Any]:
    """How far the PC is, and what it has: ``at`` is when the own achievements were read, 0 = never."""
    if desk is None:
        return {"running": False, "done": 0, "total": 0, "error": "key", "at": 0, "open": 0, "closed": 0}
    states = [desk.book.sheet(f.id).state for f in desk.friends()]
    good = states.count(fa.OK)
    return {"running": desk.running, "done": desk.done, "total": desk.total, "error": "" if desk.running else desk.error,
            "at": int(desk.book.sheet(desk.me).time), "open": good, "closed": len(states) - good}


def _row(r: Optional[fa.Row]) -> Optional[dict[str, Any]]:
    """My own row has no name, the phone writes "You"."""
    return None if r is None else {
        "id": r.id, "name": "" if r.me else r.name, "me": r.me, "state": r.state, "place": r.place, "unlocked": r.unlocked,
        "perfect": r.perfect, "average": r.average, "started": r.started, "shared": r.shared, "ahead": r.ahead}


def answer(desk: Optional[fa.Desk], ask: Mapping[str, str], has_key: bool = True, gone: Collection[int] = (),
           language: str = "en") -> dict[str, Any]:
    """Answer of ``GET /api/v1/friend_ach``. ``open=1``: the page has just been opened, so what is too old is read again.
    ``gone``: hidden games; they count in the sums, but have no line."""
    view = ask.get("view", "")
    if desk is not None and view != GAME and ask.get("open") == "1" and has_key and desk.options["fa_open"] and not desk.running \
            and not desk.fresh:
        desk.start()
    base = desk.options if desk is not None else fa.options_from({})
    opts = options(base, ask)
    if view not in (*fa.VIEWS, GAME):
        view = fh.GAMES if base["fa_view"] == fh.GAMES else fh.FRIENDS
    out: dict[str, Any] = {"view": view, "by": opts["fa_by"], "played": opts["fa_started"], "reading": reading(desk), "now": int(time.time())}
    if desk is None:
        return paged(out, [], ask)
    desk.book.look_again()
    desk.hours.book.look_again()
    if view == GAME:
        return _game(out, desk, ask, language)
    friends, hours, book, skip = desk.friends(), desk.hours.book, desk.book, desk.skip
    mine, shelves, names = hours.shelf(desk.me).games, dict(hours.shelves), dict(hours.names)
    if view == fh.FRIENDS:
        people = fa.ranking(fh.Friend(desk.me), friends, book, shelves, skip, opts, desk.hours.options["fc_private"])
        above, me, below = fh.around(people)
        out.update(me=_row(me), above=_row(above), below=_row(below if below is not None and below.ahead < 0 else None),
                   counted=sum(r.counted for r in people))
        return paged(out, [_row(r) or {} for r in people], ask)
    if view == fh.GAMES:
        games = fa.by_game(mine, friends, book, shelves, names, skip, opts)
        return paged(out, [{"appid": g.appid, "name": g.name, "total_ach": g.total, "mine": g.mine, "place": g.place if g.mine else 0, "owners": g.owners,
                            "best": g.best, "best_count": g.best_count, "best_id": g.best_id} for g in games if g.appid not in gone], ask)
    who = next((f for f in friends if f.id == ask.get("with")), None)
    sheet = book.sheet(who.id) if who is not None else fa.Sheet()
    both = fa.together(mine, hours.shelf(who.id).games, book.sheet(desk.me), sheet, book.totals, names, skip, opts) \
        if who is not None and sheet.state == fa.OK else []
    out.update(friend=None if who is None else {"id": who.id, "name": who.title, "state": sheet.state, "at": int(sheet.time)},
               common=len(both), more=sum(g.ahead < 0 for g in both), less=sum(g.ahead > 0 for g in both))
    return paged(out, [{"appid": g.appid, "name": g.name, "total_ach": g.total, "mine": g.mine, "theirs": g.theirs}
                       for g in fa.pick(both, SHOWN.get(ask.get("show", ""), fa.ALL)) if g.appid not in gone], ask)


def _game(out: dict[str, Any], desk: fa.Desk, ask: Mapping[str, str], language: str) -> dict[str, Any]:
    """Every achievement of one game. Steam is asked in the background; ``loading`` = come back in a moment."""
    book, hours, text = desk.book, desk.hours.book, ask.get("appid", "")
    appid = int(text) if text.isascii() and text.isdigit() and len(text) < 11 else 0
    owners = sorted((f for f in desk.friends() if book.sheet(f.id).state == fa.OK and appid in hours.shelf(f.id).games),
                    key=lambda f: (-book.sheet(f.id).count(appid), f.title.casefold()))
    who = next((f for f in owners if f.id == ask.get("with")), owners[0] if owners else None)
    lang = ask.get("lang", "")
    found = desk.peek(appid, who.id, steam_language(lang if lang in LANGUAGE_NAMES else language), ask.get("again") == "1") if who is not None else fa.Game(appid)
    lines = fa.lines(found.what, found.mine or {}, found.theirs or {}) if found is not None else []
    groups = [r.group for r in lines]
    both = groups.count(fa.BOTH)
    out.update(appid=appid, name=hours.names.get(appid, f"App {appid}"), loading=found is None, error=found.error if found is not None else "",
               friend=None if who is None else {"id": who.id, "name": who.title, "state": fa.OK, "at": 0},
               friends=[{"id": f.id, "name": f.title, "unlocked": book.sheet(f.id).count(appid)} for f in owners],
               all=len(lines), mine=groups.count(fa.MINE) + both, theirs=groups.count(fa.THEIRS) + both, both=both,
               mine_closed=bool(lines) and found is not None and found.mine is None,
               theirs_closed=bool(lines) and found is not None and found.theirs is None)
    has, secret = ask.get("has", fa.ALL), desk.options["fa_secret"]
    rows = []
    for r in lines:
        if has in fa.PICKS[1:] and r.group != has:
            continue
        hidden = r.what.hidden and r.mine is None and not secret       # the text does not even leave the PC
        rows.append({"name": r.what.title, "text": "" if hidden else r.what.text, "secret": hidden, "percent": r.what.percent,
                     "mine": -1 if r.mine is None else r.mine, "theirs": -1 if r.theirs is None else r.theirs})
    return paged(out, rows, ask)
