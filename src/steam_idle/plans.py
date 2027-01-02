"""The Playtime plan (v3.1.7): what a run is made of, block after block.

Until v3.1.6 a run had one target for everything, chosen in the settings, plus a handful of special modes. Now it is a
**plan**: a list of blocks that build on each other. Every block answers four questions:

* **Which games?** ``games``: ``all``, ``paid``, ``free`` or ``list:<id of a playlist>``; ``share`` takes only a part of them.
* **How long?** ``goal``: one of :data:`GOALS`, each with its own values. ``random`` lets the small neural network of
  :mod:`playtime_dice` give every game its own target between ``low`` and ``high`` hours.
* **Which first?** ``order``, the usual orders or the one of the playlist.
* **And then?** ``wait``: this block waits until the ones before it are through, or it already uses places they leave empty.

A game may be in several blocks. The first one that is not finished for it is its **stage**; when that is reached the game
moves on. So "every game five minutes, then the paid ones to 40 hours" is just two blocks. What a stage is follows from the
hours of the game and from :data:`_passed` (what this run already did), so nothing else has to be written down.

``config.json``: ``plans`` and ``plan_active`` (the id of a plan). ``plan_active`` "" = the old way, only for settings that were
never opened by this version: :func:`adopt` turns the mode and the targets of before into a plan with the same behaviour.
The old keys stay where they are, so an older version finds its settings again, and whoever still sets one of them (command
line, an older phone app) changes the blocks that use it (:func:`follow`).
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import beat_times, hidden_games, playlists as pl, price_target, playtime_dice as dice
from .config import PT_ORDER_MODES

MAX_PLANS, MAX_BLOCKS, MAX_PLACES = 50, 12, pl.MAX_GAMES
ID = "@plan"                                # stands for "a plan" where the id of a playlist is expected
KEYS = ("plans", "plan_active")

ALL, PAID, FREE, LIST = "all", "paid", "free", "list:"
GOAL_HOURS = "hours"        # until every game has ``hours``
GOAL_RANDOM = "random"      # until every game has its own number of hours between ``low`` and ``high``
GOAL_EACH = "each"          # every game runs ``hours``, whatever it has already
GOAL_PRICE = "price"        # until the price per hour is reached
GOAL_COMBO = "combo"        # the same, games without a price until ``hours``
GOAL_BEAT = "beat"          # as long as people need to finish the game
GOAL_TOUCH = "touch"        # a few minutes, so that no game stays "never played"
GOAL_LIST = "list"          # what the playlist says
GOAL_ENDLESS = "endless"    # until somebody stops it
GOALS = (GOAL_HOURS, GOAL_RANDOM, GOAL_EACH, GOAL_PRICE, GOAL_COMBO, GOAL_BEAT, GOAL_TOUCH, GOAL_LIST, GOAL_ENDLESS)
PRICED = (GOAL_PRICE, GOAL_COMBO)
ORDER_LIST = pl.ORDER_LIST
ORDERS = (*PT_ORDER_MODES, ORDER_LIST)

NUMBERS: dict[str, tuple[float, float, float]] = {       # default, lowest, highest
    "hours": (100.0, 0.1, 100_000.0), "cap": (0.0, 0.0, 1000.0),
    "low": (36.0, dice.LOW, dice.HIGH), "high": (384.0, dice.LOW, dice.HIGH), "share": (100, 1, 100),
    "price_goal": (0.0, 0.0, 10.0), "price_max_hours": (0.0, 0.0, 100_000.0),
    "minutes": (5, 1, 600), "extra_minutes": (1, 0, 30), "parallel": (0, 0, MAX_PLACES)}
_WHOLE = frozenset({"share", "minutes", "extra_minutes", "parallel"})
BEAT = {k: v for k, v in beat_times.DEFAULTS.items() if k not in ("beat_column", "beat_cache_days")}
BLOCK: dict[str, Any] = {"games": ALL, "goal": GOAL_HOURS, "order": "least_left", "wait": True, "remember": True,
                         "price_source": price_target.SOURCE_REGULAR, **{k: v[0] for k, v in NUMBERS.items()}, **BEAT}
PLAN: dict[str, Any] = {"unknown": pl.GROUP_PAID, "family": pl.GROUP_FREE}      # see playlists.SPLIT_DEFAULTS

DONE, NONE, WAIT, NO_TARGET = -1, -2, -3, -4        # instead of the number of a block, see Compiled.stage()


# -- cleaning up what config.json says -----------------------------------------------------------------
def clean_block(raw: Any, ident: str = "") -> dict[str, Any]:
    raw = raw if isinstance(raw, Mapping) else {}
    out: dict[str, Any] = {"id": ident or str(raw.get("id") or "")}
    games = raw.get("games")
    out["games"] = games if games in (ALL, PAID, FREE) or isinstance(games, str) and games.startswith(LIST) and len(games) > len(LIST) else ALL
    out["goal"] = raw["goal"] if raw.get("goal") in GOALS else GOAL_HOURS
    out["order"] = raw["order"] if raw.get("order") in ORDERS else BLOCK["order"]
    for key in ("wait", "remember"):
        out[key] = raw[key] if isinstance(raw.get(key), bool) else BLOCK[key]
    for key, (default, low, high) in NUMBERS.items():
        value = pl._number(raw.get(key, default), default, low, high)
        out[key] = int(round(value)) if key in _WHOLE else value
    out["price_source"] = price_target.normalize_source(raw.get("price_source"))
    out.update({k: v for k, v in beat_times.options_from({**BEAT, **{k: raw[k] for k in BEAT if k in raw}}).items() if k in BEAT})
    is_list = out["games"].startswith(LIST)
    if not is_list and out["goal"] == GOAL_LIST:
        out["goal"] = GOAL_HOURS
    if not is_list and out["order"] == ORDER_LIST:
        out["order"] = BLOCK["order"]
    if out["games"] == FREE and out["goal"] in PRICED:      # what costs nothing has no price per hour
        out["goal"] = GOAL_HOURS
    return out


def _new_id(used: Iterable[str], prefix: str) -> str:
    taken, n = set(used), 1
    while f"{prefix}{n}" in taken:
        n += 1
    return f"{prefix}{n}"


def clean_plan(raw: Mapping[str, Any], ident: str) -> dict[str, Any]:
    blocks: list[dict[str, Any]] = []
    for block in raw.get("blocks") if isinstance(raw.get("blocks"), list) else ():
        if not isinstance(block, Mapping) or len(blocks) >= MAX_BLOCKS:
            continue
        used = [b["id"] for b in blocks]
        own = str(block.get("id") or "").strip()
        blocks.append(clean_block(block, own if own and own not in used and "." not in own else _new_id(used, "b")))
    out = {"id": ident, "name": pl.clean_name(raw.get("name")), "blocks": blocks or [clean_block({}, "b1")]}
    for key, default in PLAN.items():
        out[key] = raw[key] if raw.get(key) in pl.GROUPS else default
    return out


def normalize_plans(value: Any) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for raw in value if isinstance(value, list) else ():
        if not isinstance(raw, Mapping) or len(out) >= MAX_PLANS:
            continue
        used = [p["id"] for p in out]
        ident = str(raw.get("id") or "").strip()
        out.append(clean_plan(raw, ident if ident and ident not in used and "." not in ident else _new_id(used, "plan")))
    return out


def options_from(settings: Any) -> dict[str, Any]:
    get = settings.get if isinstance(settings, Mapping) else lambda k, d=None: getattr(settings, k, d)
    plans, active = normalize_plans(get("plans", [])), get("plan_active", "")
    if active and find(plans, active) is None:
        active = plans[0]["id"] if plans else ""
    return {"plans": plans, "plan_active": active if isinstance(active, str) else ""}


def find(plans: Iterable[Mapping[str, Any]], ident: str) -> Optional[Mapping[str, Any]]:
    return next((p for p in plans if p.get("id") == ident), None)


def active(settings: Any) -> Optional[Mapping[str, Any]]:
    """The plan a Playtime run follows, None = these settings know no plan yet."""
    ident = getattr(settings, "plan_active", "")
    return find(getattr(settings, "plans", ()) or (), ident) if ident else None


# -- from the settings of before ------------------------------------------------------------------------
def _old_goal(s: Any) -> dict[str, Any]:
    """The target of the settings as the values of a block."""
    mode, target, once = price_target.normalize_mode(s.target_mode), float(s.skip_above_hours or 0), float(s.hours_per_game or 0)
    out: dict[str, Any] = {"cap": once, **({"hours": target} if target > 0 else {})}
    out.update(price_goal=s.price_goal, price_source=s.price_source, price_max_hours=s.price_max_hours, **{k: getattr(s, k) for k in BEAT})
    if mode == price_target.TARGET_PRICE:
        return {**out, "goal": GOAL_PRICE}
    if mode == price_target.TARGET_COMBO:
        return {**out, "goal": GOAL_COMBO if target > 0 else GOAL_PRICE}
    if mode == price_target.TARGET_BEAT:
        return {**out, "goal": GOAL_BEAT, "beat_missing": s.beat_missing if target > 0 else "skip"}
    if target > 0:
        return {**out, "goal": GOAL_HOURS}
    return {**out, "goal": GOAL_EACH, "hours": once, "cap": 0.0} if once > 0 else {**out, "goal": GOAL_ENDLESS}


def _list_goal(chosen: Mapping[str, Any], old: Mapping[str, Any]) -> dict[str, Any]:
    """The target of a playlist or of "paid games only", see :data:`playlists.GOALS`."""
    goal = chosen["goal"]
    if goal == pl.GOAL_APP:
        return dict(old)
    if goal == pl.GOAL_ENDLESS:
        return {**old, "goal": GOAL_ENDLESS}
    return {**old, "goal": GOAL_HOURS if goal == pl.GOAL_TOTAL else GOAL_EACH, "hours": chosen["hours"], "cap": 0.0,
            "remember": False}


def from_old(settings: Any, ident: str, name: str = "") -> dict[str, Any]:
    """The plan that does what the mode ``ident`` (see ``playlists.playlist_active``) did, with the targets of the settings."""
    s, old = settings, _old_goal(settings)
    order = s.playtime_order
    plan: dict[str, Any] = {"id": "old" + ident, "name": name}
    groups: tuple[str, ...] = (ALL,)
    base: dict[str, Any] = {**old, "order": order}
    split = pl.normalize_split(s.playlist_split)
    if ident == pl.PAID:
        paid = pl.normalize_paid(s.playlist_paid)
        base.update(_list_goal(paid, old), parallel=paid["parallel"])
        plan.update(unknown=pl.GROUP_PAID if paid["unsold"] else pl.GROUP_SKIP, family=pl.GROUP_SKIP)
        groups = (PAID,)
    elif ident == pl.TOUCH:
        own = pl.touch_options(s)
        base.update(goal=GOAL_TOUCH, minutes=own["touch_minutes"], extra_minutes=own["touch_extra_minutes"],
                    parallel=own["touch_parallel"])
        word = pl.TOUCH_GAMES[own["touch_games"]]
        groups = {pl.PAID: (PAID,), pl.FREE: (FREE,)}.get(word) or pl.SPLITS.get(word) or (ALL,)
        plan.update(unknown=split["unknown"], family=split["family"])
    elif ident in pl.MODES:
        base.update(_list_goal(split, old), parallel=split["parallel"])
        plan.update(unknown=split["unknown"], family=split["family"])
        groups = pl.SPLITS.get(ident, (FREE,))
    elif ident:
        chosen = pl.find(s.playlists or (), ident) or pl.DEFAULTS
        base.update(goal=GOAL_LIST, parallel=chosen["parallel"] or MAX_PLACES,
                    order=ORDER_LIST if chosen["order"] == pl.ORDER_LIST else order)
        groups = (LIST + ident,)
    blocks = [{**base, "games": g, "wait": not split["fill"]} for g in groups]
    for block in blocks:
        if block["games"] == FREE and block["goal"] in PRICED:      # a free game has no price: the hours count, as before
            block["goal"] = GOAL_HOURS
    if len(blocks) > 1 and old["goal"] == GOAL_PRICE and split["goal"] == pl.GOAL_APP and ident != pl.TOUCH:
        blocks = [b for b in blocks if b["games"] != FREE]          # "until the price per hour" left the free games out
    return clean_plan({**plan, "blocks": blocks}, plan["id"])


def adopt(settings: Any, name: Callable[[str], str] = lambda _ident: "") -> bool:
    """Settings from before v3.1.7: what is chosen there becomes the first plan. ``True`` = there is something to save."""
    if getattr(settings, "plan_active", "") and active(settings) is not None:
        return False
    ident = settings.playlist_active
    plan = from_old(settings, ident, name(ident))
    settings.plans = [plan, *(p for p in settings.plans if p["id"] != plan["id"])]
    settings.plan_active = plan["id"]
    return True


BACKUP = "config.before-plans.json"


def take_over(settings: Any) -> bool:
    """:func:`adopt` for the start of the program: config.json as it was stays beside the new one."""
    from . import config as cfg, safe_store
    from .debug_log import dlog_info, dlog_warn
    from .i18n import Translator
    t = Translator(settings.language)
    if not adopt(settings, lambda ident: pl.label(t, settings, ident)):
        return False
    try:
        folder = cfg.CONFIG_FILE.parent
        now, kept = safe_store.inside(folder, cfg.CONFIG_FILE.name), safe_store.inside(folder, BACKUP)
        if os.path.exists(now):
            if not os.path.exists(kept):
                with open(now, encoding="utf-8") as file:
                    safe_store.atomic_write_text(Path(kept), file.read(), keep_backup=False)
            cfg.save_settings(settings)
        dlog_info("config", f"Playtime settings are a plan now: {settings.plan_active}")
    except (OSError, RuntimeError, ValueError) as exc:
        dlog_warn("config", f"The plan could not be saved yet: {exc.__class__.__name__}")
    return True


_PRICE_KEYS = ("price_goal", "price_source", "price_max_hours")
_HOUR_KEYS = ("skip_above_hours", "hours_per_game")
OLD_KEYS = frozenset({"playlist_active", "playlist_paid", "playlist_split", "target_mode", "playtime_order", *_HOUR_KEYS, *_PRICE_KEYS,
                      *BEAT, *pl.TOUCH_DEFAULTS})


def _new_hours(settings: Any, block: Mapping[str, Any], keys: Iterable[str]) -> dict[str, Any]:
    """One of the two hour keys was set. The other one, and the kind of target, are what the block says: the old keys beside it
    are left over from before the plan."""
    goal = block["goal"]
    target = float(settings.skip_above_hours or 0) if "skip_above_hours" in keys else block["hours"] if goal == GOAL_HOURS else 0.0
    once = float(settings.hours_per_game or 0) if "hours_per_game" in keys else \
        block["cap"] if goal == GOAL_HOURS else block["hours"] if goal == GOAL_EACH else 0.0
    if target > 0:
        return {"goal": GOAL_HOURS, "hours": target, "cap": once}
    return {"goal": GOAL_EACH, "hours": once, "cap": 0.0} if once > 0 else {"goal": GOAL_ENDLESS}


def follow(settings: Any, keys: Iterable[str], name: Callable[[str], str] = lambda _ident: "") -> bool:
    """Somebody set one of the old keys (command line, an older phone app): the plan does what they wanted.
    ``True`` = ``plans`` or ``plan_active`` is another one now."""
    keys, plan = OLD_KEYS & set(keys), active(settings)
    if not keys or plan is None:
        return False
    if keys & {"playlist_active", "playlist_paid", "playlist_split"}:
        ident = settings.playlist_active
        if "playlist_active" in keys and (kept := find(settings.plans, "old" + ident)) is not None and keys == {"playlist_active"}:
            settings.plan_active = kept["id"]
            return True
        if "playlist_active" not in keys and plan["id"] != "old" + ident:
            return False
        fresh = from_old(settings, ident, name(ident))
        settings.plans = [fresh, *(p for p in settings.plans if p["id"] != fresh["id"])][:MAX_PLANS]
        settings.plan_active = fresh["id"]
        return True
    old, blocks = _old_goal(settings), []
    for block in plan["blocks"]:
        new, goal = dict(block), block["goal"]
        usual = goal not in (GOAL_TOUCH, GOAL_LIST, GOAL_RANDOM)
        if usual and "target_mode" in keys:
            new.update(old)
        elif goal in (GOAL_HOURS, GOAL_EACH, GOAL_ENDLESS) and keys & set(_HOUR_KEYS):
            new.update(_new_hours(settings, block, keys))
        elif goal in (GOAL_COMBO, GOAL_BEAT) and keys & set(_HOUR_KEYS):
            new.update({mine: old[mine] for mine, theirs in (("hours", "skip_above_hours"), ("cap", "hours_per_game"))
                        if theirs in keys and mine in old})
        if goal in PRICED:
            new.update({k: getattr(settings, k) for k in _PRICE_KEYS if k in keys})
        if goal == GOAL_BEAT:
            new.update({k: getattr(settings, k) for k in BEAT if k in keys})
        if goal == GOAL_TOUCH:
            own = pl.touch_options(settings)
            new.update({mine: own[theirs] for mine, theirs in (("minutes", "touch_minutes"), ("extra_minutes", "touch_extra_minutes"),
                                                               ("parallel", "touch_parallel")) if theirs in keys})
        if "playtime_order" in keys and block["order"] != ORDER_LIST:
            new["order"] = settings.playtime_order
        blocks.append(new)
    return put(settings, {**plan, "blocks": blocks})


# -- changing plans (the caller saves) --------------------------------------------------------------------
def put(settings: Any, plan: Mapping[str, Any]) -> bool:
    """Store this plan in place of the one with its id, or as a new one."""
    plan = clean_plan(plan, str(plan["id"]))
    before = settings.plans
    known = find(before, plan["id"]) is not None
    settings.plans = [plan if p["id"] == plan["id"] else p for p in before] if known else [*before, plan][-MAX_PLANS:]
    return settings.plans != before


def changed(plan: Mapping[str, Any], block: str, key: str, value: Any) -> dict[str, Any]:
    """The plan with another value: of a block, or with ``block`` "" of the plan itself."""
    if not block:
        return clean_plan({**plan, key: value}, str(plan["id"]))
    return clean_plan({**plan, "blocks": [{**b, key: value} if b["id"] == block else b for b in plan["blocks"]]}, str(plan["id"]))


def add_block(plan: Mapping[str, Any], like: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    blocks = list(plan["blocks"])
    if len(blocks) < MAX_BLOCKS:
        blocks.append({**(like or {}), "id": _new_id((b["id"] for b in blocks), "b")})
    return clean_plan({**plan, "blocks": blocks}, str(plan["id"]))


def drop_block(plan: Mapping[str, Any], block: str) -> dict[str, Any]:
    left = [b for b in plan["blocks"] if b["id"] != block]
    return clean_plan({**plan, "blocks": left or plan["blocks"]}, str(plan["id"]))


def move_block(plan: Mapping[str, Any], block: str, step: int) -> dict[str, Any]:
    blocks = list(plan["blocks"])
    at = next((i for i, b in enumerate(blocks) if b["id"] == block), -1)
    if at >= 0 and 0 <= at + step < len(blocks):
        blocks[at], blocks[at + step] = blocks[at + step], blocks[at]
    return clean_plan({**plan, "blocks": blocks}, str(plan["id"]))


# -- drafts: changes of the page that nobody has saved yet ---------------------------------------------------
# A page of the window or of a phone collects ``{key: value}``. Every key names one place, so the order of the changes does not
# matter and the last value wins:
#   plan_active               the id of a plan, or "new:<template>"
#   plan.<plan>.blocks        the ids of its blocks in their order, "b2,b1,b3"; an unknown id is a new block
#   plan.<plan>.gone          True = delete this plan
#   plan.<plan>.<key>         a value of the plan (name, unknown, family)
#   plan.<plan>.<block>.<key> a value of a block
# What belongs to a plan or block that is not there (any more) is left out.
NEW = "new:"


def is_draft(key: str) -> bool:
    return key == "plan_active" or key.startswith("plan.")


def new_plan(settings: Any) -> str:
    """The id the next new plan will get."""
    return _new_id((p["id"] for p in settings.plans), "plan")


def uses_dice(settings: Any) -> bool:
    plan = active(settings)
    return plan is not None and any(b["goal"] == GOAL_RANDOM or b["share"] < 100 for b in plan["blocks"])


def is_lost(saved: Any, shown: Any, key: str) -> bool:
    """A draft of a plan or block that is not there any more. ``shown`` = the settings with all drafts."""
    if not key.startswith("plan."):
        return False
    _plan, ident, *rest = key.split(".")
    plan = find(saved.plans if rest == ["gone"] else shown.plans, ident)
    return plan is None or len(rest) == 2 and find(plan["blocks"], rest[0]) is None


def value(settings: Any, key: str) -> Any:
    """What a key like ``plan.plan1.b2.goal`` says; :class:`config.Settings` asks this for every name with a dot."""
    _plan, ident, *rest = key.split(".")
    plan = find(getattr(settings, "plans", ()) or (), ident)
    if plan is None or not 1 <= len(rest) <= 2:
        raise AttributeError(key)
    if rest == ["blocks"]:
        return ",".join(b["id"] for b in plan["blocks"])
    if rest == ["gone"]:
        return False
    home = plan if len(rest) == 1 else find(plan["blocks"], rest[0])
    if home is None or rest[-1] not in home:
        raise AttributeError(key)
    return home[rest[-1]]


# What a new block starts with. Its id says which one it is, so it stays the same while the blocks around it change.
STARTS: dict[str, dict[str, Any]] = {
    "b": {"games": ALL, "goal": GOAL_HOURS},
    "f": {"games": FREE, "goal": GOAL_HOURS, "hours": 20.0},
    "p": {"games": PAID, "goal": GOAL_RANDOM, "order": "most_done"},
}


def new_id(plan: Mapping[str, Any]) -> str:
    """For one more block: the games the plan does not have yet."""
    kinds = {b["games"] for b in plan["blocks"]}
    word = "f" if PAID in kinds and FREE not in kinds else "p" if FREE in kinds and PAID not in kinds else "b"
    return _new_id((b["id"] for b in plan["blocks"]), word)


def drafted(settings: Any, drafts: Mapping[str, Any], name: Callable[[str], str] = lambda _word: "") -> dict[str, Any]:
    """``plans`` and ``plan_active`` as they are with these changes."""
    plans, chosen = list(getattr(settings, "plans", ()) or ()), getattr(settings, "plan_active", "")
    wanted = drafts.get("plan_active", chosen)
    if isinstance(wanted, str) and wanted.startswith(NEW) and known_word(wanted[len(NEW):], settings):
        word = wanted[len(NEW):]
        fresh = template(word, plans, name(word), find(plans, chosen))
        plans = [*plans, fresh][-MAX_PLANS:]
        chosen = fresh["id"]
    elif find(plans, wanted) is not None:
        chosen = wanted
    values: dict[tuple[str, str], dict[str, Any]] = {}
    for key, new in drafts.items():
        if key.startswith("plan.") and 3 <= len(parts := key.split(".")) <= 4:
            values.setdefault((parts[1], parts[2] if len(parts) == 4 else ""), {})[parts[-1]] = new
    out = []
    for plan in plans:
        own = values.get((plan["id"], ""), {})
        if own.get("gone") is True:
            continue
        blocks = plan["blocks"]
        if isinstance(own.get("blocks"), str):
            idents = [i for i in dict.fromkeys(x.strip() for x in own["blocks"].split(",")) if i][:MAX_BLOCKS]
            made: list[Mapping[str, Any]] = []
            for ident in idents:
                made.append(find(blocks, ident) or {**STARTS.get(ident[:1], STARTS["b"]), "id": ident})
            blocks = made or blocks
        blocks = [{**b, **values.get((plan["id"], b["id"]), {}), "id": b["id"]} for b in blocks]
        out.append(clean_plan({**plan, **{k: v for k, v in own.items() if k in ("name", *PLAN)}, "blocks": blocks}, plan["id"]))
    if not out:
        out = [template("empty", (), name("empty"))]
    return {"plans": out, "plan_active": chosen if find(out, chosen) is not None else out[0]["id"]}


TEMPLATES = ("mix", "touch", "real", "price")
WORDS = (*TEMPLATES, "copy", "empty")


def known_word(word: str, settings: Any) -> bool:
    """Is there something like this to start from? ``list:<id>`` makes a plan that runs a playlist."""
    return word in WORDS or word.startswith(LIST) and pl.find(getattr(settings, "playlists", ()) or (), word[len(LIST):]) is not None


def template(word: str, plans: Iterable[Mapping[str, Any]], name: str, like: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """A plan to start from. ``mix`` is the example the whole thing was asked for with, ``copy`` takes ``like``."""
    ident = _new_id((p["id"] for p in plans), "plan")
    if word == "copy" and like is not None:
        return clean_plan({**like, "name": name}, ident)
    if word.startswith(LIST):
        return clean_plan({"name": name, "blocks": [{"games": word, "goal": GOAL_LIST, "order": ORDER_LIST}]}, ident)
    blocks: list[dict[str, Any]] = {
        "mix": [{"games": PAID, "goal": GOAL_RANDOM, "low": 36, "high": 384, "order": "most_done"},
                {"games": FREE, "goal": GOAL_HOURS, "hours": 20}],
        "touch": [{"games": ALL, "goal": GOAL_TOUCH}, {"games": PAID, "goal": GOAL_RANDOM, "low": 1, "high": 100, "order": "most_done"}],
        "real": [{"games": ALL, "goal": GOAL_RANDOM, "low": 0.1, "high": 1000, "share": 45, "order": "random"}],
        "price": [{"games": PAID, "goal": GOAL_PRICE, "price_goal": 0.5}, {"games": FREE, "goal": GOAL_HOURS, "hours": 10}],
    }.get(word, [{}])
    return clean_plan({"name": name, "blocks": blocks}, ident)


# -- what a run did, and what is known about the games ------------------------------------------------------
_kept: Optional[tuple[tuple, tuple, "Compiled"]] = None         # the last answer of compiled()
_passed: set[tuple[str, int]] = set()                           # (block, AppID) this run is through with
_aims: dict[str, tuple] = {}                                    # block -> what "through with" meant when it was worked out last
_kinds: dict[int, tuple[str, str]] = {}                         # AppID -> (kind, name in small letters), for the filters
_targets: dict[tuple, Mapping[int, Optional[float]]] = {}       # what the prices or playthrough times say, see _target_key()
_grouped: Optional[tuple[str, str]] = None                      # the options playlists._groups was made with
_done: Iterable[int] = frozenset()                              # done.json, for blocks that remember
_change = 0                                                     # counts up when one of these is another one now


def _touched() -> None:
    global _change
    _change += 1


def begin() -> None:
    """A run begins: nothing is behind it yet."""
    _passed.clear()
    _aims.clear()
    _touched()


def passed(block: str, appid: int) -> None:
    _passed.add((block, appid))
    if _kept is not None:
        _kept[2].forget(appid)


def recall(appids: Iterable[int]) -> None:
    """Steam has fewer hours of these games than this run believed: they count from there again."""
    gone, kept = set(appids), _kept
    each = {s.id for s in kept[2].stages if s.goal == GOAL_EACH} if kept is not None else set()
    _passed.difference_update([key for key in _passed if key[1] in gone and key[0] not in each])
    if kept is not None:
        for appid in gone:
            kept[2].forget(appid)


def restart(appid: int) -> None:
    """Somebody starts this game by hand: it begins with its first block again."""
    _passed.difference_update([key for key in _passed if key[1] == appid])
    if _kept is not None:
        _kept[2].forget(appid)


def roll_again() -> None:
    """New random hours for every game, from now on. Who was through with the old ones is not through with the new ones."""
    dice.dice().again()
    if _kept is not None:
        rolled = {s.id for s in _kept[2].stages if s.goal == GOAL_RANDOM}
        _passed.difference_update([key for key in tuple(_passed) if key[0] in rolled])
    _touched()


def use_done(done: Iterable[int]) -> None:
    """The set of finished games the engine keeps; it is read, never changed."""
    global _done
    _done = done
    _touched()


def learn(games: Iterable[Any]) -> None:
    """Kind and name of the games, so that the filters of the library count inside a block as well."""
    fresh = {g.appid: (g.kind, g.name.lower()) for g in games}
    if any(_kinds.get(a) != v for a, v in fresh.items()):
        _kinds.update(fresh)
        _touched()


def forget() -> None:
    """For tests and another account."""
    global _grouped
    _passed.clear()
    _aims.clear()
    _kinds.clear()
    _targets.clear()
    _grouped = None
    use_done(frozenset())


def other_account(done: Iterable[int]) -> None:
    """The files of another account are in place: its finished games and its dice count from now on."""
    forget()
    dice.forget()
    use_done(done)


def _target_key(block: Mapping[str, Any]) -> Optional[tuple]:
    """What the targets of a block depend on, None = it needs neither prices nor playthrough times."""
    if block["goal"] in PRICED:
        return ("price", block["price_source"], block["price_goal"], block["price_max_hours"])
    if block["goal"] == GOAL_BEAT:
        return ("beat", *(block[k] for k in BEAT))
    return None


def _worked_out(block: Mapping[str, Any], settings: Any) -> Mapping[str, Any]:
    """The block with the target it really has: "what the playlist says" may be the price per hour or the playthrough time."""
    if block["goal"] != GOAL_LIST:
        return block
    chosen = pl.find(getattr(settings, "playlists", ()) or (), block["games"][len(LIST):])
    return {**block, **_list_goal(chosen or pl.DEFAULTS, {**block, **_old_goal(settings)})}


def _worked_blocks(settings: Any) -> list[Mapping[str, Any]]:
    plan = active(settings)
    return [_worked_out(b, settings) for b in plan["blocks"]] if plan is not None else []


def _needs(blocks: Iterable[Mapping[str, Any]]) -> tuple[bool, set[str], bool]:
    """(sides of the games?, price sources, playthrough times?) these blocks have to know."""
    blocks = list(blocks)
    return (any(b["games"] in (PAID, FREE) for b in blocks),
            {b["price_source"] for b in blocks if b["goal"] in PRICED}, any(b["goal"] == GOAL_BEAT for b in blocks))


def needs_prices(settings: Any) -> bool:
    """Something has to be asked before this plan can say what a game needs."""
    return any(map(bool, _needs(_worked_blocks(settings))))


def uses_beat(settings: Any) -> bool:
    """Do playthrough times decide how long games run?"""
    return _needs(_worked_blocks(settings))[2] if active(settings) is not None else beat_times.is_beat(settings.target_mode)


def price_sources(settings: Any) -> list[str]:
    return (sorted(_needs(_worked_blocks(settings))[1]) or [price_target.SOURCE_REGULAR]) if active(settings) is not None else [settings.price_source]


def price_options(settings: Any) -> tuple[str, float, float]:
    """(source, price per hour, most hours) for pages that show prices: those of the first block that goes by prices."""
    block = next((b for b in _worked_blocks(settings) if b["goal"] in PRICED), None)
    source, goal, most = (block[k] for k in ("price_source", "price_goal", "price_max_hours")) if block is not None \
        else (settings.price_source, settings.price_goal, settings.price_max_hours)
    return price_target.normalize_source(source), goal, most


def waits(settings: Any) -> bool:
    """It is still missing."""
    return bool(missing(settings))


def missing(settings: Any) -> str:
    """What is still missing (v3.8.5): "price", "beat" (playthrough times) or "". Prices first, they take longest."""
    plan = active(settings)
    if plan is None:
        return ""
    blocks = _worked_blocks(settings)
    if _needs(blocks)[0] and (pl.groups() is None or _grouped != (plan["unknown"], plan["family"])):
        return "price"
    kinds = {key[0] for key in map(_target_key, blocks) if key is not None and key not in _targets}
    return "price" if "price" in kinds else "beat" if kinds else ""


def compute(settings: Any, games: Iterable[Any], prices: Callable[[str], Mapping[int, Any]], own: Callable[[], Mapping[int, float]],
            times: Callable[[], tuple[Mapping[int, Any], Mapping[int, float]]]) -> Callable[[], None]:
    """Everything the plan needs to know, asked through the three functions (another thread may do this). The answer puts
    it in place."""
    plan, games = active(settings), list(games)
    if plan is None:
        return lambda: None
    blocks = _worked_blocks(settings)
    sides, sources, beat = _needs(blocks)
    found: dict[tuple, Mapping[int, Optional[float]]] = {}
    groups: Optional[dict[int, str]] = None
    ids = [g.appid for g in games if g.kind not in ("free", "family")]
    mine = own() if sides or sources else {}
    store: Mapping[int, Any] = {}
    for source in sorted(sources) or ([price_target.SOURCE_REGULAR] if sides else []):
        store = prices(source)
        for block in blocks:
            if block["goal"] in PRICED and block["price_source"] == source:
                found[_target_key(block)] = price_target.compute_targets(ids, store, mine, source, block["price_goal"],
                                                                         block["price_max_hours"])
    if sides:
        groups = pl.group_all(games, store, mine, plan)
    if beat:
        known, by_hand = times()
        for block in blocks:
            if block["goal"] == GOAL_BEAT:
                found[_target_key(block)] = beat_times.compute_targets([g.appid for g in games], known, by_hand, block)

    def put_in_place() -> None:
        global _grouped
        _targets.clear()
        _targets.update(found)
        if groups is not None:
            pl.set_groups(groups)
            _grouped = (plan["unknown"], plan["family"])
        _touched()
    return put_in_place


# -- the plan as a run works with it --------------------------------------------------------------------------
class Stage:
    """One block, worked out."""
    __slots__ = ("id", "index", "games", "share", "goal", "hours", "cap", "low", "high", "targets", "missing", "extra", "order", "ranks",
                 "parallel", "wait", "remember", "block", "key")

    def __init__(self, index: int, block: Mapping[str, Any], base: Any, excluded: frozenset[int]) -> None:
        self.block, self.index, self.id, self.games, self.share = block, index, block["id"], None, block["share"]
        self.wait, self.parallel, self.order, self.ranks = index > 0 and block["wait"], block["parallel"], block["order"], None
        self.remember, self.extra, self.targets, self.missing, self.key = block["remember"], None, None, 0.0, None
        values = _worked_out(block, base)
        if block["games"].startswith(LIST):
            chosen = pl.find(getattr(base, "playlists", ()) or (), block["games"][len(LIST):])
            games = chosen["games"] if chosen is not None else ()
            self.games = frozenset(games) if chosen is not None and chosen["excluded"] else frozenset(games) - excluded
            if block["order"] == ORDER_LIST:
                self.ranks = {appid: i for i, appid in enumerate(games)}
            if block["goal"] == GOAL_LIST:
                self.remember = values.get("remember", True)
        self.goal, self.hours, self.low, self.high = values["goal"], float(values["hours"]), *sorted((values["low"], values["high"]))
        self.cap = float(values["cap"]) if self.goal not in (GOAL_EACH, GOAL_TOUCH, GOAL_ENDLESS) else 0.0
        if self.goal == GOAL_TOUCH:
            self.hours, self.extra = values["minutes"] / 60, values["extra_minutes"] / 60
        elif self.goal in PRICED or self.goal == GOAL_BEAT:
            self.key = _target_key(values)
            self.targets = _targets.get(self.key)
            if self.goal == GOAL_COMBO or self.goal == GOAL_BEAT and values["beat_missing"] == "fixed":
                self.missing = self.hours

    def aim(self, plan: str) -> tuple:
        """What a game has to do to be through with this block. ``plan`` = its id: every plan has a "b1"."""
        values = {GOAL_RANDOM: (self.low, self.high), GOAL_ENDLESS: ()}.get(self.goal, (self.hours,))
        return (plan, self.goal, *values, self.key, self.missing)

    def target(self, appid: int) -> Optional[float]:
        """Hours the game should have, 0 = there is no such number for it, None = nobody knows yet."""
        if self.goal in (GOAL_HOURS, GOAL_TOUCH):
            return self.hours
        if self.goal == GOAL_RANDOM:
            return dice.hours(appid, self.low, self.high)
        if self.goal in (GOAL_EACH, GOAL_ENDLESS):
            return 0.0
        return None if self.targets is None else self.targets.get(appid) or self.missing


class Compiled:
    """The active plan with everything looked up once. Get it from :func:`compiled`."""

    def __init__(self, base: Any, plan: Mapping[str, Any]) -> None:
        self.plan, self.done = plan, _done
        # "as in the settings" of a playlist: only then the keys of before count, see compiled()
        self.old = _old_goal(base) if any(b["goal"] == GOAL_LIST for b in plan["blocks"]) else None
        excluded = frozenset(hidden_games.left_alone(base))
        self.excluded = excluded
        self.stages = [Stage(i, b, base, excluded) for i, b in enumerate(plan["blocks"])]
        self._sides = pl.groups() or {}
        self._unknown = plan["unknown"]
        self._kinds = {"game": base.include_games, "free": base.include_free, "app": base.include_apps, "tool": base.include_tools, "demo": base.include_demos, "extra": base.include_extra,
                       "family": base.include_family}
        self._needle = str(base.name_filter or "").strip().lower()
        places = [s.parallel for s in self.stages]
        usual = int(base.max_parallel)
        self.endless = all(s.goal == GOAL_ENDLESS for s in self.stages)
        self._stages: dict[int, tuple[float, int]] = {}         # AppID -> (hours, stage): a run asks for it every second
        self._ahead: dict[int, tuple[float, float, list[tuple[int, float]]]] = {}
        start = 0
        self.barriers = []                                      # block -> the first of the blocks that run beside it
        for s in self.stages:
            start = s.index if s.wait else start
            self.barriers.append(start)
        together: dict[int, list[int]] = {}
        for start, wanted in zip(self.barriers, places):
            together.setdefault(start, []).append(wanted)
        # blocks beside each other add up when each has places of its own; without, they share the usual number
        self.max_parallel = min(MAX_PLACES, max(sum(g) if all(g) else max(usual, *g) for g in together.values()))
        self.most = min(MAX_PLACES, max(map(sum, together.values()))) if all(places) else 0    # 0 = a block has no limit of its own

    def forget(self, appid: int) -> None:
        self._stages.pop(appid, None)
        self._ahead.pop(appid, None)

    def _in_library(self, appid: int) -> bool:
        """Do the filters above the table let this game through?"""
        kind, name = _kinds.get(appid, ("game", ""))
        return bool(self._kinds.get(kind, True)) and (not self._needle or self._needle in name) and appid not in self.excluded

    def holds(self, stage: Stage, appid: int) -> bool:
        """Does this block take the game?"""
        if stage.games is not None:
            if appid not in stage.games:
                return False
        else:
            if stage.block["games"] != ALL and self._sides.get(appid, self._unknown if pl.groups() is not None else "") != stage.block["games"]:
                return False
            if not self._in_library(appid):
                return False
        return stage.share >= 100 or dice.picked(appid, stage.share)

    def stage(self, appid: int, hours: float) -> int:
        """The number of the block this game is in now. :data:`DONE` = through with all of them, :data:`NONE` = in none,
        :data:`WAIT` = the prices are not there yet, :data:`NO_TARGET` = its blocks have no target for it."""
        kept = self._stages.get(appid)
        if kept is not None and kept[0] == hours:
            return kept[1]
        found = self._stage(appid, hours)
        self._stages[appid] = (hours, found)
        return found

    def _stage(self, appid: int, hours: float) -> int:
        reached = lacking = False
        for s in self.stages:
            if not self.holds(s, appid):
                continue
            if (s.id, appid) in _passed:
                reached = True
                continue
            if s.goal == GOAL_ENDLESS:
                return s.index
            if s.goal == GOAL_EACH:
                if s.remember and appid in self.done:
                    reached = True
                    continue
                return s.index
            target = s.target(appid)
            if target is None:
                return WAIT
            if target <= 0:
                lacking = True
            elif hours >= target:
                reached = True
            else:
                return s.index
        return DONE if reached else NO_TARGET if lacking else NONE

    def place(self, appid: int, hours: float) -> int:
        """Like :meth:`stage`, but always the number of a block: for a finished game its last one, for others the end."""
        found = self.stage(appid, hours)
        if found >= 0:
            return found
        return next((s.index for s in reversed(self.stages) if self.holds(s, appid)), len(self.stages))

    def of(self, appid: int, hours: float) -> Stage:
        return self.stages[min(self.place(appid, hours), len(self.stages) - 1)]

    def reached(self, appid: int, hours: float) -> bool:
        """Is there nothing left to do for this game? One outside the plan (started by hand) is measured by the first block."""
        found = self.stage(appid, hours)
        if found == NONE:
            target = self.stages[0].target(appid) or 0.0
            return 0 < target <= hours
        return found == DONE

    def lacks(self, appid: int, hours: float) -> bool:
        """Nobody can say how long this game should run (no price, no playthrough time, or not loaded yet)."""
        found = self.stage(appid, hours)
        if found == NONE:
            first = self.stages[0]
            return first.goal not in (GOAL_EACH, GOAL_ENDLESS) and not first.target(appid)
        return found in (WAIT, NO_TARGET)

    def contains(self, appid: int) -> bool:
        return any(self.holds(s, appid) for s in self.stages)

    def final(self, appid: int) -> float:
        """The most hours the plan wants this game to have, 0 = it names no such number."""
        return max((s.target(appid) or 0.0 for s in self.stages if self.holds(s, appid)), default=0.0)

    def target(self, appid: int, hours: float) -> float:
        """The hours this game works towards now; for a finished one the highest it was meant to get."""
        found = self.stage(appid, hours)
        if found >= 0:
            return self.stages[found].target(appid) or 0.0
        if found == DONE:
            return self.final(appid)
        return (self.stages[0].target(appid) or 0.0) if found == NONE else 0.0

    def _seconds(self, s: Stage, appid: int, hours: float, usual_extra: float) -> float:
        if s.goal == GOAL_EACH:
            return s.hours * 3600
        target = s.target(appid) or 0.0
        if target <= 0:
            return 0.0
        needed = target - hours + (usual_extra if s.extra is None else s.extra)
        return max(60.0, (min(s.cap, needed) if s.cap > 0 else needed) * 3600)

    def seconds(self, appid: int, hours: float, usual_extra: float) -> float:
        """How long the game runs for its block, 0 = until somebody stops it."""
        found = self.stage(appid, hours)
        if found in (DONE, WAIT, NO_TARGET):
            return 60.0
        return self._seconds(self.stages[max(0, found)], appid, hours, usual_extra)       # by hand: a game outside the plan

    def further(self, appid: int, hours: float, usual_extra: float) -> list[tuple[int, float]]:
        """(block, seconds) of what is still ahead of the game behind its present block, for the estimates."""
        kept = self._ahead.get(appid)
        if kept is not None and kept[:2] == (hours, usual_extra):
            return kept[2]
        out = self._further(appid, hours, usual_extra)
        self._ahead[appid] = (hours, usual_extra, out)
        return out

    def _further(self, appid: int, hours: float, usual_extra: float) -> list[tuple[int, float]]:
        at, out = self.stage(appid, hours), []
        if at < 0:
            return out
        hours += self._seconds(self.stages[at], appid, hours, usual_extra) / 3600
        for s in self.stages[at + 1:]:
            if not self.holds(s, appid) or (s.id, appid) in _passed or s.goal == GOAL_ENDLESS or s.goal == GOAL_EACH and s.remember and appid in self.done:
                continue
            target = s.target(appid) or 0.0
            if s.goal != GOAL_EACH and hours >= target:
                continue
            seconds = self._seconds(s, appid, hours, usual_extra)
            out.append((s.index, seconds))
            hours += seconds / 3600
        return out

    def reaches(self, appid: int, hours: float) -> bool:
        """Will the block be through with the game after one run? Not when ``cap`` ends it before the target."""
        found = self.stage(appid, hours)
        s = self.stages[found] if found >= 0 else None
        return s is not None and s.goal not in (GOAL_ENDLESS,) and (s.cap <= 0 or (s.target(appid) or 0.0) - hours <= s.cap)

    def remembers(self, index: int, last: bool) -> bool:
        """Does this belong into the list of finished games? "Ran once" always, everything else when the game is through."""
        s = self.stages[index] if 0 <= index < len(self.stages) else None
        return s is not None and s.remember and s.goal not in (GOAL_TOUCH, GOAL_ENDLESS) and (last or s.goal == GOAL_EACH)

    def usual_seconds(self, usual_extra: float) -> float:
        """How long a game keeps the run busy that nobody knows yet (the free packages still to come)."""
        hours = total = 0.0
        for s in self.stages:
            if s.games is not None or s.block["games"] == PAID or s.goal in PRICED or s.goal == GOAL_BEAT:
                continue
            if s.goal == GOAL_ENDLESS:
                return total or 0.0
            goal = s.low if s.goal == GOAL_RANDOM else s.hours
            more = s.hours if s.goal == GOAL_EACH else max(0.0, goal - hours + (usual_extra if s.extra is None else s.extra))
            hours, total = hours + more, total + more
        return total * 3600

    def places(self, index: int) -> int:
        """Most games at once in this block, 0 = only the limit of the whole run counts."""
        return self.stages[index].parallel if 0 <= index < len(self.stages) else 0


def _still_passed(found: Compiled) -> None:
    """The plan was changed while a run is on: a block with another target is not behind anybody any more. A block that only
    moved, or has other games, stays behind those who are through with it."""
    aims = {s.id: s.aim(str(found.plan["id"])) for s in found.stages}
    other = {ident for ident, aim in _aims.items() if aims.get(ident) != aim}
    if other:
        _passed.difference_update([key for key in tuple(_passed) if key[0] in other])
    _aims.clear()
    _aims.update(aims)


def compiled(base: Any) -> Optional[Compiled]:
    """The active plan of these settings, looked up. Kept until one of the things it depends on is another one."""
    global _kept
    ident = getattr(base, "plan_active", "")
    if not ident:
        return None
    objects = (base, base.plans, base.playlists, base.excluded, base.hidden_games, pl.groups(), _done)
    values = (ident, len(base.excluded), len(base.hidden_games), base.hide_alone, base.max_parallel, base.name_filter, base.include_games, base.include_free, base.include_apps, base.include_tools, base.include_demos,
              base.include_extra, base.include_family, len(_done), base.target_mode, base.skip_above_hours, base.hours_per_game, _change)
    kept = _kept
    if kept is not None and kept[1] == values and all(a is b for a, b in zip(kept[0], objects)) \
            and (kept[2].old is None or kept[2].old == _old_goal(base)):
        return kept[2]
    plan = active(base)
    if plan is None:
        return None
    found = Compiled(base, plan)
    _still_passed(found)
    _kept = (objects, values, found)
    return found


# -- words ------------------------------------------------------------------------------------------------------
def games_text(t, block: Mapping[str, Any], settings: Any) -> str:
    if block["games"].startswith(LIST):
        chosen = pl.find(getattr(settings, "playlists", ()) or (), block["games"][len(LIST):])
        text = str(chosen["name"]) if chosen else t("plan_list_gone")
    else:
        text = t("plan_games_" + block["games"])
    return t("plan_share_text", games=text, share=block["share"]) if block["share"] < 100 else text


def _comma(t, text: str) -> str:
    from .i18n import decimal_comma
    return text.replace(".", ",") if decimal_comma(t.language) else text


def number(t, value: float) -> str:
    return _comma(t, f"{round(float(value), 2):.10g}")


def goal_text(t, block: Mapping[str, Any], settings: Any) -> str:
    goal, (low, high) = block["goal"], sorted((block["low"], block["high"]))
    text = t("plan_say_" + goal, hours=number(t, block["hours"]), low=number(t, low), high=number(t, high),
             goal=_comma(t, f"{block['price_goal']:.2f}"), minutes=block["minutes"], factor=block["beat_factor"])
    if goal == GOAL_LIST:
        chosen = pl.find(getattr(settings, "playlists", ()) or (), block["games"][len(LIST):])
        text = pl.goal_text(t, chosen) if chosen else text
    return text


def random_note(t, block: Mapping[str, Any]) -> str:
    """What the dice do between these two numbers: the middle, one game in ten, one in a hundred."""
    net = dice.net()
    usual = sorted(net.usual)[len(net.usual) // 2]
    middle, tenth, rare = (hours_text(t, net.draw(place, block["low"], block["high"], usual)) for place in (0.5, 0.9, 0.99))
    return t("plan_random_note", middle=middle, tenth=tenth, rare=rare)


def hours_text(t, hours: float) -> str:
    return _comma(t, f"{hours:.2f}" if hours < 1 else f"{hours:.1f}" if hours < 100 else f"{hours:.0f}")


def block_text(t, block: Mapping[str, Any], settings: Any) -> str:
    """One line: which games, how long."""
    return f"{games_text(t, block, settings)}: {goal_text(t, block, settings)}"


def name(t, plan: Mapping[str, Any], settings: Any) -> str:
    """The name of the plan; one without a name is called after its first block."""
    if plan["name"]:
        return str(plan["name"])
    if str(plan["id"]).startswith("old"):
        return pl.label(t, settings, str(plan["id"])[3:])
    return block_text(t, plan["blocks"][0], settings) + (" …" if len(plan["blocks"]) > 1 else "")


def warnings(t, plan: Mapping[str, Any], settings: Any) -> dict[str, str]:
    """Block -> why it does not do what somebody may expect."""
    out: dict[str, str] = {}
    endless = False
    for block in plan["blocks"]:
        gone = block["games"].startswith(LIST) and pl.find(getattr(settings, "playlists", ()) or (), block["games"][len(LIST):]) is None
        if gone:
            out[block["id"]] = t("plan_warn_list")
        elif endless and block["wait"]:
            out[block["id"]] = t("plan_warn_never")
        endless = endless or block["goal"] == GOAL_ENDLESS
    return out
