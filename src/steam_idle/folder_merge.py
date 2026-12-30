"""Connect a folder the program used before and put both sides together (v2.1.5).

After Windows was installed again the old folder still lies on another drive, and the fresh program
has made a few files of its own. :func:`connect_plan` finds the old folder, wherever in it the person
clicked, and :func:`run` merges the new files into the old ones. Nothing of either side is overwritten
blindly:

* lists (finished games, claimed packages, own prices, keys, play history) are united,
* hours never add up: two notes about the same thing give the larger or the newer one,
* settings: the chosen side counts, gaps are filled from the other one, and a secret this PC cannot
  open gives way to the one typed in just now,
* another Steam account's lists go to that account's drawer (``accounts/<SteamID>``), never into ours,
* databases are merged row by row inside a transaction,
* notes about running programs (hand-over, "resume") of the old PC never count.

Of every list and setting that changes, the old version is kept in ``_before_merge <time>`` first. Databases
only gain rows (or newer answers of Steam) and are not kept twice; store pictures can be many gigabytes.

Every rule gives the same answer when it runs twice, so a crash half way does no harm: the next start
simply does it again. The files are carried by :class:`folder_move.Mover`; it only comes here for the
ones that exist on both sides. ``tests/fixtures/shared/folder_merge_vectors.json`` holds the results.

Analogy: a Steam library folder on an external drive. Plug it in, point at it, and the games are back.
"""
from __future__ import annotations

import copy
import json
import os
import re
import shutil
import sqlite3
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable, Iterable, Mapping, Optional

from . import account_switch, addons, cache_store, card_log, card_watch, cloud_saves, companions, config as cfg, downloads, game_news, gone_games, inventory_log, jotter, launch_options, limit_watch, milestones, mod_watch, other_shops, paid_prices, perfect_games, play_diary, play_history, players_now, safe_store, secret_box, shame_pile, shot_guard, steam_check, steam_level, trophies, wish_prices
from .debug_log import dlog_info, dlog_warn

if TYPE_CHECKING:
    from .folder_move import Mover, Plan

OLD, NEW = "old", "new"
PREFER = (OLD, NEW)                      # setting connect_settings: whose settings count
BEFORE = "_before_merge"                 # the old versions of the files that changed

CONFIG = "config.json"
CACHE_DB, PICTURES_DB, HISTORY_DB = "steam_cache.db", "store_pictures.db", "market_history.db"
LOGIN = "steam_login_profile"
TLS = ("remote_tls_cert.pem", "remote_tls_key.pem", "remote_tls.json")
# what the program noted about itself on this PC; the same notes from another Windows mean nothing
_HERE = re.compile(r"(?:resume|rgb_restore|room_guard|phone_push|update_(?:auto|watch|handoff|leftovers)_(?:python|flutter)"
                   r"|version_back_(?:python|flutter))\.json")
_PATHS = ("cache_dir", "spic_folder", "spic_place", "savegame_dir", "shots_backup_dir", "ssg_dir", "log_dir")
_THIS_PC = ("autostart",)                # registered with this Windows, not with the folder
_ACCOUNT_FILES = {name: part for part, names in account_switch.PART_FILES.items() for name in names}


# -- reading ---------------------------------------------------------------------------------------
def read(path: Any) -> Any:
    """The JSON of a file, or of its backup when it is damaged. ``None``: neither can be read."""
    folder, name = os.path.split(os.fspath(path))
    for each in (name, name + safe_store.BACKUP_SUFFIX):
        try:
            with open(safe_store.inside(folder, each), encoding="utf-8") as fh:
                return json.load(fh)
        except (OSError, ValueError):
            continue
    return None


def _dict(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def _list(value: Any) -> list:
    return value if isinstance(value, list) else []


def _number(value: Any) -> float:
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0


def _ids(*lists: Any) -> list[int]:
    return sorted({int(x) for values in lists for x in _list(values) if str(x).isdigit()})


def _same_json(a: Any, b: Any) -> bool:
    return isinstance(a, bool) == isinstance(b, bool) and a == b


def _rows(*lists: Any) -> list:
    """All rows of both lists once, in their order."""
    out, seen = [], set()
    for row in (r for values in lists for r in _list(values)):
        key = json.dumps(row, sort_keys=True)
        if key not in seen:
            seen.add(key)
            out.append(row)
    return out


def _by_time(rows: list, key: str) -> list:
    return sorted(rows, key=lambda r: _number(_dict(r).get(key)))


# -- one JSON file: (theirs, ours, ours is the newer file) -> both ----------------------------------
def deep(theirs: Any, ours: Any, newer: bool) -> Any:
    """Maps are united level by level; what both have comes from the newer file."""
    if isinstance(theirs, dict) and isinstance(ours, dict):
        out = {**theirs}
        for key, value in ours.items():
            out[key] = deep(theirs[key], value, newer) if key in theirs else value
        return out
    return ours if newer else theirs


def _claimed(theirs: dict, ours: dict, newer: bool) -> dict:
    out = deep(theirs, ours, newer)
    for key in ("subids", "appids"):
        out[key] = _ids(theirs.get(key), ours.get(key))
    a, b = _dict(theirs.get("skipped")), _dict(ours.get("skipped"))
    out["skipped"] = {**a, **{k: v for k, v in b.items()
                              if _number(_dict(v).get("timestamp")) >= _number(_dict(a.get(k)).get("timestamp"))}}
    out["activations"] = sorted({_number(x) for x in (*_list(theirs.get("activations")), *_list(ours.get("activations")))})
    a, b = _dict(theirs.get("fail_counts")), _dict(ours.get("fail_counts"))
    out["fail_counts"] = {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}}
    out["fail_counts"] = {k: int(v) for k, v in out["fail_counts"].items()}
    a, b = _dict(theirs.get("playtests")), _dict(ours.get("playtests"))
    out["playtests"] = {**a, **{k: v for k, v in b.items()
                                if _number(_dict(v).get("time")) >= _number(_dict(a.get(k)).get("time"))}}
    return out


def _eta(theirs: dict, ours: dict, newer: bool) -> dict:
    """What was learned about durations. Never added up: the side that saw more counts."""
    out = deep(theirs, ours, newer)

    def take(keys: tuple[str, ...], by: str) -> None:
        better = ours if _number(ours.get(by)) > _number(theirs.get(by)) else theirs
        for key in keys:
            if key in better:
                out[key] = better[key]
    take(("playtime_planned_sec", "playtime_actual_sec"), "playtime_planned_sec")
    take(("ach_games_done", "ach_overhead_sec", "ach_unlocked_observed", "ach_fit"), "ach_games_done")
    hours: dict[int, dict] = {}
    for row in (*_list(theirs.get("free_buckets")), *_list(ours.get("free_buckets"))):
        have = hours.setdefault(int(_number(_dict(row).get("hour_ts"))), {})
        for key, value in _dict(row).items():
            have[key] = max(have.get(key, value), value)
    out["free_buckets"] = [hours[h] for h in sorted(hours)]
    a, b = _dict(theirs.get("activity")), _dict(ours.get("activity"))
    out["activity"] = {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}}
    return out


def _free_watch(theirs: dict, ours: dict, newer: bool) -> dict:
    return {**deep(theirs, ours, newer), "last_check": max(_number(theirs.get("last_check")), _number(ours.get("last_check"))),
            "seen": _rows(theirs.get("seen"), ours.get("seen")),
            "history": _rows(theirs.get("history"), ours.get("history"))}


def _free_live(theirs: dict, ours: dict, _newer: bool) -> dict:
    """``number`` is a place in Steam's list of changes: the head comes whole from the side that is further."""
    ahead, behind = (ours, theirs) if _number(ours.get("number")) >= _number(theirs.get("number")) else (theirs, ours)
    out = {**behind, **ahead}
    waiting = {str(r[0]): r for r in (*_list(behind.get("waiting")), *_list(ahead.get("waiting"))) if isinstance(r, list) and r}
    finds = {str(r.get("subid")): r for r in (*_list(behind.get("finds")), *_list(ahead.get("finds"))) if isinstance(r, dict)}
    return {**out, "waiting": list(waiting.values()), "finds": list(finds.values())}


def _free_dlc(theirs: dict, ours: dict, _newer: bool) -> dict:
    """The later question about a game counts; every find stays, the next look sorts them out."""
    a, b = _dict(theirs.get("asked")), _dict(ours.get("asked"))
    found = {str(r.get("appid")): r for r in (*_list(theirs.get("found")), *_list(ours.get("found"))) if isinstance(r, dict)}
    return {**theirs, **ours, "asked": {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}},
            "found": list(found.values())}


def _apps(pick: Callable[[float, float], float]) -> Callable[[Any, Any, bool], Any]:
    def merge(theirs: dict, ours: dict, newer: bool) -> dict:
        out = deep(theirs, ours, newer)
        a, b = _dict(theirs.get("apps")), _dict(ours.get("apps"))
        out["apps"] = {k: pick(a[k], b[k]) if k in a and k in b else a.get(k, b.get(k)) for k in {**a, **b}}
        return out
    return merge


def _licence(theirs: dict, ours: dict, newer: bool) -> dict:
    out = deep(theirs, ours, newer)
    for account, rows in _dict(out.get("accounts")).items():
        a, b = (_dict(_dict(_dict(side.get("accounts")).get(account))) for side in (theirs, ours))
        for app in _dict(rows):
            both = [r[app] for r in (a, b) if app in r]
            rows[app] = max(both, key=lambda r: _number(_dict(r).get("at")))
    return out


def _ranks(theirs: dict, ours: dict, newer: bool) -> dict:
    out = deep(theirs, ours, newer)
    for account, have in out.items():
        both = [_dict(_dict(side.get(account)).get("ladder")) for side in (theirs, ours)]
        if isinstance(have, dict) and any(both):          # one look at the table, never half of two
            have["ladder"] = max(both, key=lambda r: _number(r.get("at")))
    return out


def _tripwire(theirs: dict, ours: dict, newer: bool) -> dict:
    out = deep(theirs, ours, newer)
    a, b = _dict(theirs.get("told")), _dict(ours.get("told"))
    out["told"] = {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}}
    side = ours if newer else theirs
    for key in ("at", "quiet", "games", "reached", "tries", "fixed"):      # one evening, never half of two
        out.pop(key, None)
        if key in side:
            out[key] = side[key]
    return out


def _giveaways(theirs: dict, ours: dict, newer: bool) -> dict:
    """The lists come whole from the newer side; what the person ticked off or already heard stays from both."""
    out = {**theirs, **ours} if newer else {**ours, **theirs}
    a, b = _dict(theirs.get("done")), _dict(ours.get("done"))
    out["done"] = {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}}
    out["told"] = deep(_dict(theirs.get("told")), _dict(ours.get("told")), newer)
    return out


def _releases(theirs: dict, ours: dict, newer: bool) -> dict:
    """The dates come whole from the newer side; muted games and what was already heard stay from both."""
    out = {**theirs, **ours} if newer else {**ours, **theirs}
    for part in ("told", "muted"):
        a, b = _dict(theirs.get(part)), _dict(ours.get(part))
        out[part] = {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}}
    return out


def _watch_list(theirs: dict, ours: dict, newer: bool) -> dict:
    """Everything that is on one of the two lists; what is on both comes from the newer file."""
    first, second = (theirs, ours) if newer else (ours, theirs)
    items = {_dict(e).get("key"): e for e in (*_list(first.get("items")), *_list(second.get("items")))}
    return {**first, **second, "items": list(items.values()), "held": _rows(first.get("held"), second.get("held")),
            "alarms": _by_time(_rows(first.get("alarms"), second.get("alarms")), "time")}


JSON_RULES: dict[str, Callable[[Any, Any, bool], Any]] = {
    "done.json": lambda a, b, _n: _ids(a, b),
    "achievements_done.json": lambda a, b, _n: _ids(a, b),
    "claimed_free.json": _claimed,
    "free_watch.json": _free_watch,
    "free_live.json": _free_live,
    "free_dlc.json": _free_dlc,
    "eta_stats.json": _eta,
    "first_seen.json": _apps(min),
    "own_games.json": lambda a, b, _n: {k: max(_number(a.get(k)), _number(b.get(k))) for k in {**a, **b}},
    "keys_redeemed.json": lambda a, b, _n: _by_time(_rows(a, b), "time"),
    "card_drops.json": lambda a, b, _n: card_log.merge(a, b),
    "card_watch.json": card_watch.merge,
    "market_log.json": lambda a, b, n: {**deep(a, b, n), "sales": _by_time(_rows(a.get("sales"), b.get("sales")), "time")},
    "licence.json": _licence,
    "dlc_sets.json": _licence,
    "rank_hunter.json": _ranks,
    "milestones.json": milestones.merge,
    "perfect_games.json": perfect_games.merge,
    "purchases.json": paid_prices.merge,
    "wish_prices.json": wish_prices.merge,
    "steam_level.json": steam_level.merge,
    "steam_check.json": steam_check.merge,
    "shot_guard.json": shot_guard.merge,
    "play_diary.json": play_diary.combine,
    "trophies.json": trophies.merge,
    "shame_pile.json": shame_pile.combine,
    "downloads.json": downloads.combine,
    "gone_games.json": gone_games.merge,
    "addons.json": addons.merge,
    "launch_options.json": launch_options.merge,
    "players_now.json": players_now.merge,
    "cloud_saves.json": cloud_saves.merge,
    "mod_watch.json": mod_watch.merge,
    "jotter.json": jotter.combine,
    "other_shops.json": other_shops.merge,
    "companions.json": companions.combine,
    "tripwire.json": _tripwire,
    "market_watch.json": _watch_list,
    "net_watch.json": lambda a, b, newer: b if newer else a,     # one outage, never half of two
    "giveaways.json": _giveaways,
    "release_calendar.json": _releases,
    "news_marks.json": game_news.merge_marks,
    "font_shuffle.json": lambda a, b, newer: b if newer else a,  # names and files belong together
    "messenger.json": lambda a, b, newer: b if newer else a,     # sealed as a whole
    "messenger_post.json": lambda a, b, newer: b if newer else a,
}


def merge_json(name: str, theirs: Any, ours: Any, newer: bool) -> Any:
    """Both versions of the file ``name`` in one. ``newer``: ours was written last."""
    if ours is None or theirs is None:
        return theirs if ours is None else ours
    if type(theirs) is not type(ours):
        return ours if newer else theirs
    if isinstance(theirs, dict):
        a, b = theirs.get("version"), ours.get("version")
        if a != b and isinstance(a, int) and isinstance(b, int):     # another layout: do not mix the two
            return ours if b > a else theirs
    if play_history._FILE.match(name):
        return play_history.combine(theirs, ours)
    theirs, ours = copy.deepcopy(theirs), copy.deepcopy(ours)
    return JSON_RULES.get(name, deep)(theirs, ours, newer)


# -- the settings ------------------------------------------------------------------------------------
def _named(row: Any) -> str:
    return str(_dict(row).get("id") or _dict(row).get("name") or json.dumps(row, sort_keys=True))


def _room(side: dict) -> dict:
    """v2.1.7: settings of an older version say "tell" whether it was chosen or not, see limit_watch.room_by_default.
    Without this the "tell" of an old folder would win and count as chosen, as our side has already moved on."""
    old = "limit_watch_action" in side and limit_watch.room_by_default(side)
    return {**side, "limit_watch_action": "room"} if old else side


def merge_config(theirs: dict, ours: dict, prefer: str = OLD, *, defaults: Optional[Mapping[str, Any]] = None,
                 opens: Callable[[Any], bool] = lambda v: secret_box.open_value(v)[1]) -> tuple[dict, list[str]]:
    """``(settings, secrets nobody can open here)``. Folders are not decided here, see :func:`connect_plan`."""
    std = asdict(cfg.Settings()) if defaults is None else defaults
    theirs, ours = _room(theirs), _room(ours)
    first, second = (ours, theirs) if prefer == NEW else (theirs, ours)
    out: dict[str, Any] = {}
    for key in {**theirs, **ours}:
        a, b, base = first.get(key), second.get(key), std.get(key)
        if key not in first or key not in second:
            out[key] = a if key in first else b
        elif key in cfg.ID_SET_KEYS:                                 # what was added on either side
            out[key] = _ids(a, [x for x in _list(b) if x not in _list(base)])
        elif _same_json(a, base):
            out[key] = b                                             # a gap: never set on that side
        elif _same_json(b, base):
            out[key] = a
        elif isinstance(a, dict) and isinstance(b, dict):
            out[key] = {**b, **a}
        elif isinstance(a, list) and isinstance(b, list) and any(isinstance(x, dict) for x in (*a, *b)):
            have = {_named(x) for x in a}                            # playlists, rules, saved searches
            out[key] = a + [x for x in b if _named(x) not in have]
        else:
            out[key] = a
    lost = []
    for key in secret_box.SECRET_KEYS:
        old, new = theirs.get(key) or "", ours.get(key) or ""
        if new and opens(new):
            out[key] = new                                           # typed in on this PC just now
        elif old:
            out[key] = old                                           # sealed text stays: a transfer pack may open it
            if not opens(old):
                lost.append(key)
    for key in _THIS_PC:
        if key in ours:
            out[key] = ours[key]
    return out, lost


def accounts_of(theirs: Mapping, ours: Mapping) -> tuple[str, str]:
    """The two SteamIDs when the folder belongs to another account, else two empty texts."""
    a, b = (str(side.get("steam_id") or "").strip() for side in (theirs, ours))
    valid = account_switch.valid_steam_id
    return (a, b) if a != b and valid(a) and valid(b) else ("", "")


# -- databases ---------------------------------------------------------------------------------------
def _attach(dst: Path, src: Path) -> sqlite3.Connection:
    con = sqlite3.connect(os.fspath(dst), timeout=20.0, isolation_level=None)
    try:
        con.execute("PRAGMA synchronous=NORMAL")
        con.execute("ATTACH DATABASE ? AS new", (os.fspath(src),))
    except sqlite3.Error:
        con.close()
        raise
    return con


def _tables(con: sqlite3.Connection, side: str) -> set[str]:
    return {name for (name,) in con.execute(f"SELECT name FROM {side}.sqlite_master WHERE type='table'")}  # nosec B608


def newer_database(folder: Path) -> bool:
    """The caches there were written by a newer program whose layout we do not know."""
    path = Path(folder) / CACHE_DB
    if not path.is_file():
        return False
    try:
        con = sqlite3.connect(os.fspath(path), timeout=5.0)
        try:
            row = con.execute("SELECT value FROM meta WHERE key='schema'").fetchone()
        finally:
            con.close()
        return row is not None and int(row[0]) > cache_store.SCHEMA_VERSION
    except (sqlite3.Error, ValueError):
        return False


_MARK = '{"__map__":true}'


def _merge_log(con: sqlite3.Connection, doc: str, theirs: dict[str, str], ours: dict[str, str]) -> None:
    items, reads = inventory_log.ITEMS, inventory_log.READS

    def entries(side: str, head: dict[str, str]) -> dict[str, Any]:
        if head.get(items, _MARK) != _MARK:
            return _dict(json.loads(head[items]))
        return {k: json.loads(v) for k, v in con.execute(
            f"SELECT key, value FROM {side}.docs WHERE doc=? AND part=?", (doc, items))}  # nosec B608

    kept, new = entries("main", theirs), entries("new", ours)
    rows = [(doc, items, k, cache_store._dumps(inventory_log.merge_rows(kept.get(k), v))) for k, v in new.items()]
    rows += [(doc, items, k, cache_store._dumps(v)) for k, v in kept.items() if k not in new]
    one, two = (_dict(json.loads(side.get(reads, "{}"))) for side in (theirs, ours))
    last = {**one, **{k: v for k, v in two.items()
                      if k not in one or _dict(v).get("time", 0) >= _dict(one[k]).get("time", 0)}}
    rows += [(doc, "", items, _MARK), (doc, "", reads, cache_store._dumps(last))]
    con.executemany("REPLACE INTO main.docs(doc, part, key, value) VALUES(?,?,?,?)", rows)
    con.execute("UPDATE main.doc_info SET updated_at=MAX(updated_at, (SELECT updated_at FROM new.doc_info WHERE doc=?)) "
                "WHERE doc=?", (doc, doc))


def _merge_doc(con: sqlite3.Connection, doc: str, account: str) -> None:
    ours_at = con.execute("SELECT updated_at FROM new.doc_info WHERE doc=?", (doc,)).fetchone()[0]
    row = con.execute("SELECT updated_at FROM main.doc_info WHERE doc=?", (doc,)).fetchone()

    def head(side: str) -> dict[str, str]:
        return dict(con.execute(f"SELECT key, value FROM {side}.docs WHERE doc=? AND part=''", (doc,)))  # nosec B608

    def whole() -> None:
        con.execute("DELETE FROM main.docs WHERE doc=?", (doc,))
        con.execute("INSERT INTO main.docs SELECT doc, part, key, value FROM new.docs WHERE doc=?", (doc,))
        con.execute("REPLACE INTO main.doc_info(doc, updated_at) VALUES(?,?)", (doc, ours_at))

    if row is None:
        whole()
        return
    newer, theirs, ours = ours_at >= row[0], head("main"), head("new")
    if "steam_id" in theirs or "steam_id" in ours:                  # belongs to one account: never mixed
        fits = [str(json.loads(side.get("steam_id", '""'))) == account for side in (theirs, ours)]
        if fits[1] and (newer or not fits[0]):
            whole()
        return
    marks = {k for side in (theirs, ours) for k, v in side.items() if v == _MARK}
    if marks:
        count = [con.execute(f"SELECT COUNT(*) FROM {side}.docs WHERE doc=?", (doc,)).fetchone()[0]  # nosec B608
                 for side in ("main", "new")]
        ours_leads = count[1] > count[0]        # progress notes ("resume at") only fit the fuller list
    else:
        ours_leads = newer
    how = "REPLACE" if newer else "INSERT OR IGNORE"
    if doc == inventory_log.DOC:                # v2.4.0: the lines of both logbooks, not only the newer one
        _merge_log(con, doc, theirs, ours)
        return
    for key in marks:                           # one side is still small enough for a single row
        for side, table, verb in ((theirs, "main", "REPLACE"), (ours, "new", how)):
            if side.get(key, _MARK) != _MARK:
                entries = _dict(json.loads(side[key]))
                rows = [(doc, key, k, cache_store._dumps(v)) for k, v in entries.items()]
                con.executemany(f"{verb} INTO main.docs(doc, part, key, value) VALUES(?,?,?,?)", rows)  # nosec B608
            elif table == "new":
                con.execute(f"{how} INTO main.docs SELECT doc, part, key, value FROM new.docs "  # nosec B608
                            "WHERE doc=? AND part=?", (doc, key))
    for key, text in ours.items():
        value = text
        if key in marks:
            value = _MARK
        elif key in theirs and text.startswith("{") and theirs[key].startswith("{"):
            value = cache_store._dumps(deep(json.loads(theirs[key]), json.loads(text), newer))
        elif key in theirs and not ours_leads:
            continue
        con.execute("REPLACE INTO main.docs(doc, part, key, value) VALUES(?,'',?,?)", (doc, key, value))
    con.execute("UPDATE main.doc_info SET updated_at=MAX(updated_at, ?) WHERE doc=?", (ours_at, doc))


def merge_cache(dst: Path, src: Path, account: str = "", tick: Callable[[], None] = lambda: None) -> None:
    """All cached answers of ``src`` into ``dst``; the newer answer counts, nothing disappears."""
    con = _attach(dst, src)
    try:
        if not {"docs", "doc_info"} <= _tables(con, "new"):
            return
        if not {"docs", "doc_info"} <= _tables(con, "main"):
            raise sqlite3.DatabaseError("not a cache database")
        for (doc,) in con.execute("SELECT doc FROM new.doc_info ORDER BY doc").fetchall():
            tick()
            con.execute("BEGIN IMMEDIATE")
            try:
                _merge_doc(con, doc, account)
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                raise
        con.execute("PRAGMA main.wal_checkpoint(TRUNCATE)")
    finally:
        con.close()


def merge_pictures(dst: Path, src: Path, tick: Callable[[], None] = lambda: None, batch: int = 200) -> None:
    """The larger picture counts, among equals the newer one."""
    con = _attach(dst, src)
    try:
        need = {"pics", "data"}
        if not need <= _tables(con, "new"):
            return
        if not need <= _tables(con, "main"):
            raise sqlite3.DatabaseError("not a picture database")
        better = [a for (a,) in con.execute(
            "SELECT n.appid FROM new.pics n LEFT JOIN main.pics m ON m.appid=n.appid WHERE m.appid IS NULL OR "
            "(n.state=1 AND (m.state<>1 OR n.q>m.q OR (n.q=m.q AND n.at>m.at)))")]
        for start in range(0, len(better), batch):
            tick()
            some = better[start:start + batch]
            marks = ",".join("?" * len(some))
            con.execute("BEGIN IMMEDIATE")
            try:
                con.execute("REPLACE INTO main.data(appid, body) SELECT appid, body FROM new.data "  # nosec B608
                            f"WHERE appid IN ({marks})", some)
                con.execute("REPLACE INTO main.pics(appid, state, size, ver, at, q) SELECT appid, state, size, ver, "  # nosec B608
                            f"at, q FROM new.pics WHERE appid IN ({marks})", some)
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                raise
        if "notes" in _tables(con, "new"):                          # v2.1.4: where a picture came from
            con.execute("CREATE TABLE IF NOT EXISTS main.notes(appid INTEGER PRIMARY KEY, src TEXT NOT NULL, "
                        "t INTEGER NOT NULL, places TEXT NOT NULL, author TEXT NOT NULL)")
            con.execute("REPLACE INTO main.notes(appid, src, t, places, author) SELECT n.appid, n.src, n.t, n.places, "
                        "n.author FROM new.notes n LEFT JOIN main.notes m ON m.appid=n.appid "
                        "WHERE m.appid IS NULL OR n.t>m.t")
        con.execute("PRAGMA main.wal_checkpoint(TRUNCATE)")
    finally:
        con.close()


def merge_histories(dst: Path, src: Path, tick: Callable[[], None] = lambda: None, batch: int = 500) -> None:
    """The price history of the whole market (v2.4.4): the one Steam was asked for last counts."""
    con = _attach(dst, src)
    try:
        need = {"things", "days"}
        if not need <= _tables(con, "new"):
            return
        if not need <= _tables(con, "main"):
            raise sqlite3.DatabaseError("not a database of price histories")
        better = con.execute(
            "SELECT n.id, n.app, n.name FROM new.things n LEFT JOIN main.things m ON m.app=n.app AND m.name=n.name "
            "WHERE n.at>0 AND (m.id IS NULL OR n.at>m.at) AND (n.size>0 OR COALESCE(m.size,0)=0)").fetchall()
        for start in range(0, len(better), batch):
            tick()
            con.execute("BEGIN IMMEDIATE")
            try:
                for number, app, name in better[start:start + batch]:
                    con.execute("INSERT INTO main.things(app, name, price, offers, at, size, month, year) SELECT app, name, price, "
                                "offers, at, size, month, year FROM new.things WHERE id=? ON CONFLICT(app, name) DO UPDATE SET "
                                "at=excluded.at, size=excluded.size, month=excluded.month, year=excluded.year", (number,))
                    con.execute("REPLACE INTO main.days(id, body) SELECT m.id, d.body FROM new.days d, main.things m "
                                "WHERE d.id=? AND m.app=? AND m.name=?", (number, app, name))
                con.execute("COMMIT")
            except BaseException:
                con.execute("ROLLBACK")
                raise
        con.execute("DELETE FROM main.meta WHERE key='sign'")       # the list is made again
        con.execute("PRAGMA main.wal_checkpoint(TRUNCATE)")
    finally:
        con.close()


# -- finding the old folder ----------------------------------------------------------------------------
def is_ours(folder: Path) -> bool:
    """A ``config.json`` alone says little; ours has several settings we know."""
    data = _dict(read(Path(folder) / CONFIG))
    return len(set(data) & set(cfg.Settings.__dataclass_fields__)) >= 3


def find_root(chosen: Any) -> Optional[Path]:
    """The data folder the person meant: the picked one, one above it or one below it."""
    from .folder_move import SUBFOLDER
    here = cfg.check_cache_dir(str(chosen))
    if here is None:
        return None
    tries = [str(here), os.path.join(here, cfg.APP_NAME)]
    if here.name.casefold() in {*SUBFOLDER.values(), "accounts"} - {""}:
        tries.append(str(here.parent))
    try:
        with os.scandir(here) as it:
            tries += sorted(e.path for e in it if e.is_dir(follow_symlinks=False))[:200]
    except OSError:
        pass
    for text in tries:
        folder = cfg.check_cache_dir(text)
        if folder is not None and is_ours(folder):
            return folder
    return None


def _find_place(text: str, place: str, root: Path) -> Optional[Path]:
    """A folder the old settings name. An external drive often has another letter now."""
    from .folder_move import files_of
    was = Path(os.path.expanduser(text))
    tries = [was]
    if root.anchor and was.anchor and was.anchor != root.anchor:
        tries.append(Path(root.anchor).joinpath(*was.parts[1:]))
    there = cfg.check_cache_dir(str(was))
    if there is not None and os.path.isdir(there):
        return there
    for base in (root, *list(root.parents)[:2]):
        tries += [base.joinpath(*was.parts[-n:]) for n in (3, 2, 1) if len(was.parts) > n]
    for folder in tries[1:]:
        checked = cfg.check_cache_dir(str(folder))
        if checked is not None and os.path.isdir(checked) and next(files_of(place, checked), None) is not None:
            return checked
    return None


@dataclass
class Found:
    """What lies in the folder, for the question before anything happens."""
    root: Path
    places: list[str]
    account: str = ""                     # SteamID of the folder when it is not ours
    games: int = 0                        # finished games in there
    used: float = 0.0                     # when its settings were written last
    lost: list[str] = field(default_factory=list)      # secrets that cannot be opened on this PC
    missing: list[str] = field(default_factory=list)   # folders its settings name that are not there


def connect_plan(chosen: Any, settings: Any) -> tuple["Plan", Found]:
    """What :func:`folder_move.make_plan` is for moving. The connected folder keeps its own layout."""
    from . import folder_move as fm
    root = find_root(chosen)
    if root is None:
        return _caches_only(chosen, settings)
    if fm._same(root, cfg.DATA_DIR):
        raise fm.MoveError(fm.E_SAME, root)
    if os.path.isfile(root / account_switch.ACCOUNTS_DIR / account_switch.JOURNAL_FILE):
        account_switch.ProfileStore(root).recover()                 # a crash in the middle of an account switch
    theirs, ours = _dict(read(root / CONFIG)), _dict(read(cfg.CONFIG_FILE))
    found = Found(root, [fm.DATA], accounts_of(theirs, ours)[0], len(_ids(read(root / "done.json"))))
    try:
        found.used = os.stat(root / CONFIG).st_mtime
    except OSError:
        pass
    found.lost = merge_config(theirs, ours)[1]
    steps, changes = [fm.Step(fm.DATA, Path(cfg.DATA_DIR), root, fm.MERGE)], {}
    cache = root
    for place in fm.PLACES[1:]:
        key, own = fm.SETTING[place], str(theirs.get(fm.SETTING[place]) or "").strip()
        goal = _find_place(own, place, root) if own else None
        if own and goal is None:
            found.missing.append(own)
        standard = fm.default(place, root, cache)
        goal = goal or standard
        if place == fm.CACHE:
            cache = goal
        changes[key] = "" if fm._same(goal, standard) else str(goal)
        if next(fm.files_of(place, goal), None) is not None:
            found.places.append(place)
        src = fm.current(place, settings)
        if not fm._same(src, goal):
            steps.append(fm.Step(place, src, goal, fm.MERGE))
    changes["spic_place"] = str(next((s.dst for s in steps if s.place == fm.PICTURES), fm.current(fm.PICTURES, settings)))
    _check(steps)
    return fm.Plan(steps, changes, *fm._storage_mode(root)), found


def _caches_only(chosen: Any, settings: Any) -> tuple["Plan", Found]:
    """No settings there, but perhaps caches or store pictures somebody kept on another drive."""
    from . import folder_move as fm
    here = cfg.check_cache_dir(str(chosen))
    main = {fm.CACHE: CACHE_DB, fm.PICTURES: PICTURES_DB}
    for folder in (here, here / "cache") if here is not None else ():
        places = [p for p, name in main.items() if fm._has(folder, name)]
        if places:
            plan = fm.make_plan({p: str(folder) for p in places}, settings)
            plan.answer(fm.MERGE)
            _check(plan.steps)
            return plan, Found(folder, places)
    raise fm.MoveError(fm.E_NOTHING, chosen)


def _check(steps: Iterable[Any]) -> None:
    from . import folder_move as fm
    steps = list(steps)
    fm.check_inside(steps)
    for step in steps:
        if step.place == fm.CACHE and newer_database(step.dst):
            raise fm.MoveError(fm.E_NEWER, step.dst)


# -- the files that exist on both sides --------------------------------------------------------------------
def _parts(rel: str) -> list[str]:
    return rel.replace("\\", "/").split("/")


def _base(name: str) -> str:
    """``done.json`` for ``done.json.bak`` and ``steam_cache.db`` for ``steam_cache.db-wal``."""
    return re.sub(r"-wal$|\.bak$", "", name, flags=re.IGNORECASE)


def _login(rel: str) -> str:
    """The browser profile a file belongs to (``accounts/<SteamID>/steam_login_profile``), or ``""``."""
    parts = _parts(rel)
    at = next((n for n, part in enumerate(parts[:-1]) if part.startswith(LOGIN)), None)
    return "" if at is None else "/".join(parts[:at + 1])


def _old_caches(folder: Path) -> list[Path]:
    """Caches from before v1.3.1, one JSON file each."""
    names = [n for n in cfg.CACHE_FILES if n.endswith(".json")]
    return [Path(folder) / n for n in names if os.path.isfile(Path(folder) / n)]


def claims(mover: "Mover", i: int, rel: str) -> bool:
    """Does this file of ours need a rule instead of a plain copy?"""
    from . import folder_move as fm
    step, parts = mover.steps[i], _parts(rel)
    if (i, rel) in mover.wrote or step.place in (fm.SAVES, fm.SHOTS):
        return False
    if step.place == fm.DATA:
        login = _login(rel)
        if login:                                       # as a whole, never file by file
            if (i, login) in mover.logins:
                return False
            if not os.path.isdir(step.dst / login):
                mover.logins.add((i, login))
                return False
            return True
        if rel == CONFIG or rel in TLS or len(parts) == 1 and _HERE.fullmatch(_base(rel)):
            return True
        if len(parts) == 1 and _base(rel) in _ACCOUNT_FILES and accounts_of(*_configs(step))[0]:
            return True
    if step.place == fm.CACHE and _base(rel) == CACHE_DB and _old_caches(step.dst):
        return True
    return os.path.lexists(step.dst / rel) or _base(rel) != rel and os.path.lexists(step.dst / _base(rel))


def _configs(step: Any) -> tuple[dict, dict]:
    return _dict(read(step.dst / CONFIG)), _dict(read(step.src / CONFIG))


class Merger:
    """One run over everything :func:`claims` picked."""

    def __init__(self, mover: "Mover", prefer: str, changes: Mapping[str, str]) -> None:
        self.m, self.prefer, self.changes = mover, prefer, changes
        self.lost: list[str] = []
        self.accounts, self.parts, self.apart = ("", ""), [], frozenset()     # another account's folder
        self.keep_tls = True

    # -- writing --
    def _keep(self, i: int, rel: str) -> None:
        """The version from before, once: after a crash the file may already be the merged one."""
        dst, away = self.m._paths(i, rel)[1], self.m._aside(i, rel)
        if not os.path.isfile(dst):
            return
        if not os.path.exists(away):
            os.makedirs(away.parent, exist_ok=True)
            part = str(away) + ".sia-part"
            shutil.copy2(dst, part)
            os.replace(part, away)
        self.m.replaced[(i, rel)] = away

    def _write(self, i: int, rel: str, data: Any) -> None:
        dst = self.m._paths(i, rel)[1]
        if os.path.isfile(dst) and _same_json(read(dst), data):
            return
        self._keep(i, rel)
        os.makedirs(dst.parent, exist_ok=True)
        self.m.made.add((i, rel))
        safe_store.atomic_write_json(dst, data, keep_backup=False)
        if os.path.isfile(str(dst) + safe_store.BACKUP_SUFFIX):     # its backup is older than both sides
            self.m._set_aside(i, rel + safe_store.BACKUP_SUFFIX)

    def _finished(self, i: int, rel: str) -> None:
        """Everything in our file is over there: it may go like any other original."""
        from .folder_move import _signature
        try:
            self.m.done[(i, rel)] = _signature(self.m.steps[i].src / rel)
        except OSError:
            pass

    # -- all of them --
    def run(self) -> None:
        from . import folder_move as fm
        todo = sorted(self.m.merge)
        sizes = [self.m._size(i, rel) for i, rel in todo]
        self.m.progress = fm.Progress(total_files=len(todo), total_size=sum(sizes), phase="merge",
                                      total_work=sum(sizes) + len(todo) * fm.PER_FILE)
        self.m._goal = 0
        data = next((i for i, s in enumerate(self.m.steps) if s.place == fm.DATA and s.conflict == fm.MERGE), None)
        settings: dict = {}
        if data is not None:
            settings = self._settings(data)
            self._foreign_notes(data)
            for rel in sorted(self.apart):          # also the lists that only their account has
                self._account_list(data, rel)
        for (i, rel), size in zip(todo, sizes):
            self.m.progress.name = rel
            self.m._goal += size + fm.PER_FILE
            if data != i or rel != CONFIG:
                self._one(i, rel, self.m.steps[i])
            self.m.progress.files += 1
            self.m.progress.work = self.m._goal
            self.m._watch()
        if data is not None:                    # last: until it is written, a crash finds the old folder's account
            self._owner(data, str(settings.get("steam_id") or ""))
            self._write(data, CONFIG, settings)
            self._finished(data, CONFIG)

    def _one(self, i: int, rel: str, step: Any) -> None:
        from . import folder_move as fm
        name, parts, data = _parts(rel)[-1], _parts(rel), step.place == fm.DATA
        if step.place == fm.LOGS:
            self._log(i, rel)
        elif data and (_login(rel) or rel in TLS and not self.keep_tls):
            if not os.path.lexists(step.dst / rel):
                self.m._copy(i, rel, True)
        elif data and rel in TLS or _base(name) != name:
            pass                                                    # theirs counts, or part of another file
        elif data and len(parts) == 1 and _HERE.fullmatch(name):
            if not os.path.lexists(step.dst / rel):
                self.m._copy(i, rel, True)
        elif name.endswith(".db"):
            if not self._database(i, rel):
                self.m.both.add((i, rel))
                return
        elif name.endswith(".json"):
            self._json(i, rel, step)
        elif step.place == fm.CACHE or re.fullmatch(r"(?:lib)?steam_api(?:64)?\.\w+", name, re.IGNORECASE):
            pass                                                    # the same picture or library is there
        elif not self.m._equal(step.src / rel, step.dst / rel):
            self.m.both.add((i, rel))
            return
        self._finished(i, rel)

    def _foreign_notes(self, i: int) -> None:
        """What the other Windows noted about its running programs, and a sign-in that only opens there."""
        from .folder_move import files_of
        step = self.m.steps[i]
        ours = {rel for j, rel in self.m.merge if j == i}
        logins = {_login(rel) for rel in ours} - {""}
        if self.accounts[0]:
            logins.add(LOGIN)
        self.keep_tls = all(os.path.isfile(step.dst / name) for name in TLS[:2]) or not ours & set(TLS)
        for rel in list(files_of(step.place, step.dst)):
            here = len(_parts(rel)) == 1 and _HERE.fullmatch(_base(rel)) is not None
            if not (here or _login(rel) in logins or rel in TLS and not self.keep_tls) or (i, rel) in self.m.wrote or \
                    (i, _login(rel)) in self.m.logins:
                continue
            if not (os.path.isfile(step.src / rel) and self.m._equal(step.src / rel, step.dst / rel)):
                self.m._set_aside(i, rel)

    def _json(self, i: int, rel: str, step: Any) -> None:
        from . import folder_move as fm
        src, dst = self.m._paths(i, rel)
        name = _parts(rel)[-1]
        if step.place == fm.DATA and rel in self.apart:
            return
        newer = not os.path.isfile(dst) or os.stat(src).st_mtime >= os.stat(dst).st_mtime
        theirs, ours = read(dst), read(src)
        if step.place == fm.CACHE and name != "pictures.json" and ours is not None and theirs is not None:
            merged = ours if newer else theirs                      # an answer of Steam: the newer one, whole
        elif step.place == fm.DATA and name == "settings.json" and isinstance(theirs, dict) and isinstance(ours, dict):
            merged = {**theirs, **ours, "settings": merge_config(       # the drawer of an account
                _dict(theirs.get("settings")), _dict(ours.get("settings")), self.prefer)[0]}
        else:
            merged = merge_json(name, theirs, ours, newer)
        self._write(i, rel, merged)

    def _account_list(self, i: int, rel: str) -> None:
        """Their list goes to their account's drawer, ours joins what our drawer over there held."""
        (src, dst), away = self.m._paths(i, rel), self.m._aside(i, rel)
        if not os.path.isfile(dst) and not os.path.isfile(away):
            safe_store.atomic_write_json(dst, account_switch.EMPTY[rel], keep_backup=False)
            self.m.made.add((i, rel))
            self.m.blank[(i, rel)] = away
        self._keep(i, rel)
        theirs = read(away)
        self._write(i, os.path.join(account_switch.ACCOUNTS_DIR, self.accounts[0], rel),
                    account_switch.EMPTY[rel] if theirs is None else theirs)
        mine = read(self.m._paths(i, os.path.join(account_switch.ACCOUNTS_DIR, self.accounts[1], rel))[1])
        both = merge_json(rel, mine, read(src), True)
        self._write(i, rel, account_switch.EMPTY[rel] if both is None else both)

    # -- the settings --
    def _settings(self, i: int) -> dict:
        step = self.m.steps[i]
        away = self.m._aside(i, CONFIG)
        theirs = _dict(read(away if os.path.isfile(away) else step.dst / CONFIG))
        ours = _dict(read(step.src / CONFIG))
        self.accounts = accounts_of(theirs, ours)
        merged, self.lost = merge_config(theirs, ours, self.prefer)
        if self.accounts[0]:
            self.parts = account_switch.options_from(_Values(merged))["account_parts"]
            self.apart = frozenset(n for n, part in _ACCOUNT_FILES.items() if part in self.parts)
            keys = account_switch.ProfileStore._keys(self.parts)
            self._write(i, os.path.join(account_switch.ACCOUNTS_DIR, self.accounts[0], "settings.json"),
                        {"modes": [], "settings": {k: theirs[k] for k in keys if k in theirs}})
            for key in keys:
                if key in account_switch.LOGIN_KEYS or key in ours:
                    merged[key] = ours.get(key, "")
            merged["steam_id"] = self.accounts[1]
            self.lost = [k for k in self.lost if k not in account_switch.LOGIN_KEYS]
        for key in _PATHS:
            merged[key] = self.changes.get(key, "")
        if not os.path.isdir(str(merged.get("steam_path") or "")):
            merged["steam_path"] = ours.get("steam_path", "")
        return merged

    def _owner(self, i: int, steam_id: str) -> None:
        """The note whose lists lie in the folder now."""
        rel = os.path.join(account_switch.ACCOUNTS_DIR, account_switch.INDEX_FILE)
        if account_switch.valid_steam_id(steam_id) and (self.accounts[0] or os.path.isfile(self.m._paths(i, rel)[1])):
            self._write(i, rel, {"active": steam_id})
        if self.accounts[0]:
            self._write(i, os.path.join(account_switch.ACCOUNTS_DIR, "login_profile.json"), {"owner": steam_id})

    # -- the rest --
    def _database(self, i: int, rel: str) -> bool:
        """``False``: ours is damaged and stays where it is."""
        src, dst = self.m._paths(i, rel)
        account = str(_dict(read(cfg.CONFIG_FILE)).get("steam_id") or "")
        old = _old_caches(dst.parent) if dst.name == CACHE_DB else []
        try:
            for path in old:                                        # before v1.3.1 every cache was a file
                cache_store.load(path)
            cache_store.close_all()
            if dst.name == CACHE_DB:
                merge_cache(dst, src, account, self.m._watch)
            elif dst.name == HISTORY_DB:
                merge_histories(dst, src, self.m._watch)
            else:
                merge_pictures(dst, src, self.m._watch)
            return True
        except sqlite3.OperationalError:                            # locked, disk full: nothing is broken
            raise
        except sqlite3.DatabaseError as exc:                        # theirs or ours is damaged
            dlog_warn("folders", f"{dst}: {exc}")
        cache_store.close_all()
        if not _healthy(src):
            return False
        if _healthy(dst):                                           # but not one of ours
            return False
        for side in ("", "-wal"):
            if os.path.isfile(str(dst) + side):
                self.m._set_aside(i, rel + side)
        if os.path.isfile(str(dst) + "-shm"):
            os.unlink(str(dst) + "-shm")
        self.m._copy(i, rel, True)
        return True

    def _log(self, i: int, rel: str) -> None:
        """The old log first, then ours: the play history reads both."""
        src, dst = self.m._paths(i, rel)
        ours = src.read_bytes()
        have = dst.read_bytes()
        if have.endswith(ours):
            return
        self._keep(i, rel)
        part = Path(str(dst) + ".sia-part")
        part.write_bytes(have + (b"" if have.endswith(b"\n") or not have else b"\n") + ours)
        self.m.made.add((i, rel))
        os.replace(part, dst)


class _Values:
    """A config map that reads like a Settings object."""

    def __init__(self, values: Mapping[str, Any]) -> None:
        self.__dict__.update(values)


def _healthy(path: Path) -> bool:
    """``quick_check`` also plays the write-ahead log in, so one file holds everything afterwards."""
    try:
        con = sqlite3.connect(os.fspath(path), timeout=5.0)
        try:
            good = con.execute("PRAGMA quick_check").fetchone()[0] == "ok"
            con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
            return good
        finally:
            con.close()
    except sqlite3.Error:
        return False


def run(mover: "Mover", prefer: str, changes: Mapping[str, str]) -> list[str]:
    """Merge what the mover left for us; the secrets that have to be typed in again come back."""
    from .folder_move import E_READ, E_WRITE, MoveError
    start, merger = time.monotonic(), Merger(mover, prefer if prefer in PREFER else OLD, changes)
    try:
        merger.run()
    except sqlite3.Error as exc:
        raise MoveError(E_WRITE, mover.progress.name, str(exc)) from exc
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        if isinstance(exc, MoveError):
            raise
        raise MoveError(E_READ, mover.progress.name, f"{type(exc).__name__}: {exc}") from exc
    dlog_info("folders", f"merged {len(mover.merge)} files in {time.monotonic() - start:.1f} s, "
                         f"account {'differs' if merger.accounts[0] else 'same'}")
    return merger.lost
