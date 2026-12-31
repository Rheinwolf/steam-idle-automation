"""The game night for the phone (v3.6.7): the group, what everybody has, and the draw.

Nothing is sent before the PC allows it (``remote_night``), and only over the encrypted line. The phone has a group of
its own and may look at the list another way without changing the options of the PC; only a saved group is saved for
both. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Callable, Collection, Mapping, Optional

from . import friend_hours as fh, game_night as gn
from .remote_friends import paged
from .wish_desk import cash


def _options(opts: Mapping[str, Any], ask: Mapping[str, str]) -> dict[str, Any]:
    out = dict(opts)
    for key in ("kind", "sort", "show", "played"):
        if ask.get(key) in gn.CHOICES["ng_" + key]:
            out["ng_" + key] = ask[key]
    return out


def _ids(value: Any) -> list[str]:
    return gn.clean_people(value.split(",") if isinstance(value, str) else value)


def item(r: gn.Pick, t: Any) -> dict[str, Any]:
    return {"appid": r.appid, "name": r.name, "state": r.state, "owners": r.owners, "missing": ["" if p.me else p.name for p in r.missing],
            "free": r.free, "minutes": r.minutes, "mine": r.mine, "best": r.best, "best_minutes": r.best_minutes, "never": r.never,
            "reviews": r.reviews, "price": cash(t, r.price, r.currency) if r.price > 0 else "", "cut": r.cut, "kinds": list(r.kinds)}


def answer(desk: Optional[gn.Desk], ask: Mapping[str, str], t: Any, has_key: bool = True, gone: Collection[int] = ()) -> dict[str, Any]:
    """Answer of ``GET /api/v1/night``. ``with``: the friends, "none" = nobody. ``open=1``: what this group lacks may be read. ``roll=1``: draw one as well.
    ``text=1``: the list as text for a chat, in the language of the PC."""
    opts = _options(desk.options if desk is not None else gn.options_from({}), ask)
    ids = _ids(ask["with"]) if "with" in ask else opts["ng_people"]
    out: dict[str, Any] = {"kind": opts["ng_kind"], "show": opts["ng_show"], "sort": opts["ng_sort"], "played": opts["ng_played"],
                           "groups": opts["ng_groups"], "most": gn.MOST_PEOPLE, "now": int(time.time()), "people": [], "left": 0,
                           "me": fh.NEW, "counts": dict.fromkeys(gn.STATES, 0), "drawn": None,
                           "reading": {"running": False, "step": gn.PEOPLE, "done": 0, "total": 0, "error": "key"}}
    rows: list[gn.Pick] = []
    if desk is not None:
        if ask.get("open") == "1" and has_key and opts["ng_open"]:
            desk.want(ids)
        group, book = desk.people(ids, ""), desk.hours.book
        chosen = {p.id for p in group}
        every = [r for r in desk.rows(group, opts) if r.appid not in gone]
        rows = gn.found(gn.shown(every, opts["ng_show"]), ask.get("q", ""))      # as on the PC: draw and copy what is to be seen
        friends = {f.id for f in desk.hours.friends()}      # whoever is no friend any more cannot be ticked on the phone either
        out.update(groups=[{**g, "ids": [i for i in g["ids"] if i in friends] or g["ids"]} for g in opts["ng_groups"]], people=[{"id": f.id, "name": f.title, "state": book.shelf(f.id).state, "chosen": f.id in chosen} for f in desk.hours.friends()],
                   me=group[0].shelf.state, counts=gn.counts(every), left=gn.candidates(group, opts)[1],
                   reading={"running": desk.running, "step": desk.step, "done": desk.done, "total": desk.total,
                            "error": "" if desk.running else desk.error if has_key else "key"})
        if ask.get("roll") == "1":
            drawn = desk.drawn(rows)
            out["drawn"] = item(drawn, t) if drawn is not None else None
        if ask.get("text") == "1":
            out["text"] = gn.invitation(t, [p for p in group if p.counted], rows, opts["ng_names"], lambda cents, currency: cash(t, cents, currency)) if rows else ""
    return paged(out, [item(r, t) for r in rows], {**ask, "q": ""})


def action(desk: Optional[gn.Desk], name: str, body: Mapping[str, Any], has_key: bool, t: Any,
           save: Callable[[list[dict[str, Any]]], Any]) -> dict[str, Any]:
    """``night_load`` (``with``), ``night_stop``, ``night_save`` (``name``, ``with``) and ``night_forget`` (``name``)."""
    if name == "night_stop":
        if desk is not None:
            desk.stop()
        return {"ok": True, "message": ""}
    if name not in ("night_load", "night_save", "night_forget"):
        return {"ok": False, "error": "unknown action"}
    if desk is None or name == "night_load" and not has_key:
        return {"ok": False, "error": t("fc_err_key")}
    if name == "night_forget":
        save(gn.without_group(desk.options["ng_groups"], str(body.get("name") or "")))
        return {"ok": True, "message": ""}
    friends = {f.id for f in desk.hours.friends()}
    ids = [i for i in _ids(body.get("with") or []) if i in friends]
    if name == "night_load":
        desk.start(True, tuple(ids))        # already reading: nothing to add, the phone sees how far it is
        return {"ok": True, "message": ""}
    title = gn.clean_name(body.get("name"))
    if not title or not ids:
        return {"ok": False, "error": t("ng_pick_one")}
    save(gn.with_group(desk.options["ng_groups"], title, ids))
    return {"ok": True, "message": ""}
