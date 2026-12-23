"""Auto rules for Steam collections (v3.9.6): "all demos", "100 % achievements", "RPGs rated 90 %+" …

:mod:`collections_tidy` writes Steam's collection file; this module decides *which game goes
where*. A rule is a plain dict (saved in ``config.json`` as ``collections_auto_rules``, shared by
both programs)::

    {"name": "Demos", "on": true, "match": "all",
     "conds": [{"f": "kind", "op": "is", "v": ["demo"]}],
     "split": "", "min": 1, "limit": 0, "by": "name", "skip": [], "add": []}

* ``match`` – ``all`` conditions must hold, or ``any`` of them.
* ``split`` – one collection per genre, review level, type … instead of a single one.
* ``min`` – smaller collections are left out; ``limit`` + ``by`` – only the first N games.
* ``skip`` / ``add`` – AppIDs that never / always belong to the rule.

Facts a game does not have (no store page, no reviews, achievements not loaded yet) never match,
not even a negated condition: a game is only sorted by what is really known about it.
The Flutter app has the same rules in ``lib/core/collection_rules.dart``; both are checked
against ``tests/fixtures/shared/collection_rules.json``.
"""
from __future__ import annotations

import time
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Iterable, Optional

from . import catalog as cat
from .collections_tidy import Collection, own_id
from .library import KIND_FREE, Game
from .protondb import TIERS, Rating

# condition fields -> their type
NUMBER, CHOICE, TEXT, FLAG = "number", "choice", "text", "flag"
FIELDS: dict[str, str] = {
    "kind": CHOICE, "genre": CHOICE, "tag": CHOICE, "cat": CHOICE, "platform": CHOICE, "deck": CHOICE,
    "reviews": NUMBER, "votes": NUMBER,
    "ach_pct": NUMBER, "ach_total": NUMBER, "ach_left": NUMBER,
    "hours": NUMBER, "last_days": NUMBER, "beat": NUMBER, "beat_pct": NUMBER, "year": NUMBER, "price": NUMBER,
    "proton": CHOICE, "proton_total": NUMBER,
    "installed": FLAG, "free_license": FLAG, "f2p": FLAG, "cards": FLAG, "vr": FLAG,
    "name": TEXT, "dev": TEXT, "pub": TEXT, "mine": TEXT,
}
OPS: dict[str, tuple[str, ...]] = {
    # "<|" = less than, or the game has no such number at all (no achievements, never played, no reviews …)
    NUMBER: (">=", "<=", "=", "<|"), CHOICE: ("is", "not"), TEXT: ("has", "hasnot"), FLAG: ("yes", "no"),
}
STORE_FIELDS = frozenset({"kind", "genre", "tag", "cat", "platform", "deck", "reviews", "votes", "year", "price",
                          "f2p", "cards", "vr", "dev", "pub"})
ACH_FIELDS = frozenset({"ach_pct", "ach_total", "ach_left"})
BEAT, PROTON = "beat", "proton"          # facts that somebody else than Steam knows, one question per game
EXTRA_FIELDS = {"beat": BEAT, "beat_pct": BEAT, "proton": PROTON, "proton_total": PROTON}
EXTRA_SPLITS = {"beat": BEAT, "proton": PROTON}
EXTRA_BY = {"beat_short": BEAT, "beat_long": BEAT}
ID_FIELDS = frozenset({"genre", "tag", "cat"})          # their values are Steam's numbers, not words
KIND_VALUES = ("game", "demo", "dlc", "software", "music", "mod", "video", "tool", "no_store")
PLATFORM_VALUES = ("windows", "mac", "linux")
DECK_VALUES = ("verified", "playable", "unsupported", "unknown")
# Steam's genres are tags too; these are the ones the store calls "genre"
GENRES = {19: "Action", 21: "Adventure", 597: "Casual", 492: "Indie", 128: "Massively Multiplayer", 699: "Racing",
          122: "RPG", 599: "Simulation", 701: "Sports", 9: "Strategy", 113: "Free to Play", 493: "Early Access"}
SPLITS = ("", "genre", "tag", "reviews", "ach", "hours", "kind", "year", "decade", "deck", "dev", "beat", "proton")
STORE_SPLITS = frozenset({"genre", "tag", "reviews", "kind", "year", "decade", "deck", "dev"})
BY = ("name", "reviews", "votes", "hours_most", "hours_least", "ach_pct", "newest", "oldest", "beat_short",
      "beat_long", "played_new", "played_old")
STORE_BY = frozenset({"reviews", "votes", "newest", "oldest"})
MAX_RULES = 200
MAX_CONDS = 30

# ready-made rules; the names come from the texts "cr_tpl_<key>"
TEMPLATES: dict[str, dict] = {
    "demos": {"conds": [{"f": "kind", "op": "is", "v": ["demo"]}]},
    "ach100": {"conds": [{"f": "ach_pct", "op": ">=", "v": 100}]},
    "ach80": {"conds": [{"f": "ach_pct", "op": ">=", "v": 80}, {"f": "ach_left", "op": ">=", "v": 1}]},
    "mastered": {"conds": [{"f": "ach_pct", "op": ">=", "v": 85}]},
    "beaten": {"conds": [{"f": "beat_pct", "op": ">=", "v": 100}]},
    "abandoned": {"conds": [{"f": "last_days", "op": ">=", "v": 365}, {"f": "hours", "op": ">=", "v": 0.1},
                            {"f": "ach_pct", "op": "<|", "v": 85}, {"f": "kind", "op": "is", "v": ["game"]}]},
    "genres": {"split": "genre", "min": 2, "conds": [{"f": "kind", "op": "is", "v": ["game"]}]},
    "levels": {"split": "reviews", "conds": [{"f": "kind", "op": "is", "v": ["game"]}]},
    "gems": {"conds": [{"f": "reviews", "op": ">=", "v": 90}, {"f": "votes", "op": ">=", "v": 500},
                       {"f": "hours", "op": "=", "v": 0}, {"f": "kind", "op": "is", "v": ["game"]}]},
    "bad": {"conds": [{"f": "reviews", "op": "<=", "v": 40}]},
    "coop": {"conds": [{"f": "cat", "op": "is", "v": [9, 38, 39, 48]}]},
    "deck": {"conds": [{"f": "deck", "op": "is", "v": ["verified"]}]},
    "deck_short": {"conds": [{"f": "deck", "op": "is", "v": ["verified"]}, {"f": "beat", "op": "<=", "v": 10},
                             {"f": "kind", "op": "is", "v": ["game"]}]},
    "proton": {"split": "proton", "conds": [{"f": "kind", "op": "is", "v": ["game"]}]},
    "extras": {"split": "kind", "conds": [{"f": "kind", "op": "is",
                                           "v": ["software", "music", "video", "tool", "mod", "dlc"]}]},
    "unsorted": {"conds": [{"f": "mine", "op": "hasnot", "v": ""}]},
}


# -- rules as saved ------------------------------------------------------------------------------
def _number(value: Any) -> Optional[float]:
    if isinstance(value, bool):
        return None
    try:
        num = float(str(value).strip().replace(",", "."))
    except ValueError:
        return None
    if num != num or num in (float("inf"), float("-inf")):
        return None
    return int(num) if num == int(num) else num


def _whole(value: Any, low: int, high: int, default: int) -> int:
    num = _number(value)
    return default if num is None else max(low, min(int(num), high))


def _appids(value: Any) -> list[int]:
    out = {int(x) for x in (value if isinstance(value, (list, tuple)) else []) if str(x).isdigit() and int(x) > 0}
    return sorted(out)


def normalize_cond(raw: Any) -> Optional[dict]:
    """One condition, or ``None`` when it makes no sense (unknown field, no value …)."""
    if not isinstance(raw, dict) or raw.get("f") not in FIELDS:
        return None
    name = raw["f"]
    typ = FIELDS[name]
    op = raw.get("op") if raw.get("op") in OPS[typ] else OPS[typ][0]
    value: Any = raw.get("v")
    if typ == NUMBER:
        value = _number(value)
        if value is None:
            return None
    elif typ == CHOICE:
        items = value if isinstance(value, (list, tuple)) else [value]
        if name in ID_FIELDS:
            value = _appids(list(items))
        else:
            allowed = {"kind": KIND_VALUES, "platform": PLATFORM_VALUES, "deck": DECK_VALUES,
                       "proton": TIERS}[name]
            value = [v for v in allowed if v in items]
        if not value:
            return None
    elif typ == TEXT:
        value = str(value or "").strip()[:200]
        if not value and name != "mine":
            return None
    else:
        value = None
    return {"f": name, "op": op, "v": value}


def normalize_rule(raw: Any) -> Optional[dict]:
    """A complete rule with every key, or ``None`` when it has no name."""
    if not isinstance(raw, dict):
        return None
    name = str(raw.get("name") or "").strip()[:80]
    if not name:
        return None
    conds = raw.get("conds") if isinstance(raw.get("conds"), list) else []
    kept = [c for c in (normalize_cond(c) for c in conds[:MAX_CONDS]) if c is not None]
    return {
        "name": name,
        # a rule whose conditions were all unreadable would match everything: switch it off instead
        "on": raw.get("on") is not False and not (conds and len(kept) < len(conds)),
        "match": "any" if raw.get("match") == "any" else "all",
        "conds": kept,
        "split": raw.get("split") if raw.get("split") in SPLITS else "",
        "min": _whole(raw.get("min"), 1, 9999, 1),
        "limit": _whole(raw.get("limit"), 0, 99999, 0),
        "by": raw.get("by") if raw.get("by") in BY else "name",
        "skip": _appids(raw.get("skip")),
        "add": _appids(raw.get("add")),
    }


def normalize_auto_rules(raw: Any) -> list[dict]:
    items = raw if isinstance(raw, list) else []
    return [r for r in (normalize_rule(x) for x in items[:MAX_RULES]) if r is not None]


def template(key: str, name: str) -> dict:
    rule = normalize_rule({**TEMPLATES[key], "name": name})
    assert rule is not None
    return rule


def needs_store(rules: Iterable[dict]) -> bool:
    """Does any active rule look at store facts (type, genre, reviews …)?"""
    return any(r["on"] and (r["split"] in STORE_SPLITS or (r["limit"] and r["by"] in STORE_BY)
                            or any(c["f"] in STORE_FIELDS for c in r["conds"])) for r in rules)


def needs_achievements(rules: Iterable[dict]) -> bool:
    return any(r["on"] and (r["split"] == "ach" or (r["limit"] and r["by"] == "ach_pct")
                            or any(c["f"] in ACH_FIELDS for c in r["conds"])) for r in rules)


def _complete(app: Optional[cat.CatalogApp]) -> bool:
    """Steam has told everything about it (an app without a store page has nothing more to tell)."""
    return app is not None and app.kind is not None and (app.kind == cat.KIND_NO_STORE or app.dv >= cat.DETAILS_VERSION)


# -- facts ---------------------------------------------------------------------------------------
@dataclass
class Facts:
    """What the rules know besides the games themselves."""
    store: dict[int, cat.CatalogApp] = field(default_factory=dict)
    installed: set[int] = field(default_factory=set)
    mine: dict[str, set[int]] = field(default_factory=dict)   # the user's own collections: name -> AppIDs
    label: Callable[[str], str] = lambda key: key             # "lvl_mixed", "kind_demo" … -> shown text
    tag_name: Callable[[int], str] = lambda tid: f"#{tid}"
    beat: dict[int, Optional[float]] = field(default_factory=dict)   # playthrough hours; None = nobody knows them
    proton: dict[int, Rating] = field(default_factory=dict)
    played: dict[int, int] = field(default_factory=dict)      # last started (Unix time)
    now: float = field(default_factory=time.time)

    def lacks(self, kind: str, appid: int) -> bool:
        """Never asked for (that is not the same as "has none")."""
        return appid not in (self.beat if kind == BEAT else self.proton)

    def known(self, appid: int) -> Optional[cat.CatalogApp]:
        app = self.store.get(appid)
        return app if _complete(app) else None


def missing_store(games: Iterable[Game], store: dict[int, cat.CatalogApp]) -> list[int]:
    """AppIDs whose store facts are not there yet."""
    facts = Facts(store)
    return sorted({g.appid for g in games if facts.known(g.appid) is None})


def missing_achievements(games: Iterable[Game]) -> int:
    return sum(1 for g in games if g.has_stats and g.achievements_total is None)


def load_store(appids: list[int], known: Optional[dict[int, cat.CatalogApp]] = None, *,
               opener: Callable[..., Any] = urllib.request.urlopen, sleep: Callable[[float], None] = time.sleep,
               should_stop: Callable[[], bool] = lambda: False,
               on_progress: Callable[[int, int], None] = lambda done, total: None) -> dict[int, cat.CatalogApp]:
    """Store facts of ``appids``: from the cached catalog where it has them, the rest from Steam (no key).

    Asks for 200 apps at a time. After three failures in a row it returns what it has –
    :func:`missing_store` tells the rest.
    """
    own = cat.SteamCatalog(None)          # private copy: the catalog itself belongs to its own updater
    for appid in appids:
        app = (known or {}).get(appid)
        if app is not None and _complete(app):
            own.apps[appid] = app
    todo = [a for a in dict.fromkeys(appids) if a not in own.apps]
    pos = failures = 0
    while pos < len(todo) and not should_stop():
        chunk = todo[pos:pos + cat.DETAILS_BATCH]
        try:
            answers = cat.fetch_store_items(chunk, opener)
            if all(item == {"success": 0} for item in answers.values()):
                raise cat.CatalogError("empty answer")      # Steam names even unknown apps: this is a hiccup
        except cat.CatalogError:
            failures += 1
            if failures >= 3:
                break
            sleep(3.0 * failures)
            continue
        failures = 0
        for appid, item in answers.items():
            own.set_details(appid, item, time.time())
        pos += len(chunk)
        on_progress(pos, len(todo))
        if pos < len(todo):
            sleep(cat.DETAILS_DELAY_SECONDS)
    return dict(own.apps)


# -- matching ------------------------------------------------------------------------------------
def ach_percent(g: Game) -> Optional[float]:
    """Unlocked share in percent; protected achievements (nobody can unlock them here) count as done."""
    if not g.achievements_total:
        return None
    if g.achievements_reachable_done:
        return 100.0
    return 100.0 * g.achievements_unlocked / g.achievements_total


def ach_left(g: Game) -> Optional[int]:
    if g.achievements_total is None:
        return None
    return max(0, g.achievements_total - g.achievements_unlocked - g.achievements_protected)


def review_level(app: cat.CatalogApp) -> str:
    """Steam's own words for a share of positive reviews ("" = no reviews)."""
    if app.rv_pct < 0:
        return ""
    if app.rv_pct >= 95 and app.rv_count >= 500:
        return "overwhelming"
    if app.rv_pct >= 80:
        return "very" if app.rv_count >= 50 else "positive"
    if app.rv_pct >= 70:
        return "mostly"
    return "mixed" if app.rv_pct >= 40 else "negative"


def _deck(app: cat.CatalogApp) -> str:
    return {1: "unsupported", 2: "playable", 3: "verified"}.get(app.deck, "unknown")


def _year(app: Optional[cat.CatalogApp]) -> Optional[int]:
    if app is None or app.released <= 0:
        return None
    return datetime.fromtimestamp(app.released, tz=timezone.utc).year


def _number_of(name: str, g: Game, app: Optional[cat.CatalogApp], facts: Facts) -> Optional[float]:
    if name == "hours":
        return g.playtime_minutes / 60
    if name == "beat":
        return facts.beat.get(g.appid)
    if name == "beat_pct":
        hours = facts.beat.get(g.appid)
        return 100 * g.playtime_minutes / 60 / hours if hours else None
    if name == "last_days":
        when = facts.played.get(g.appid)
        return None if when is None else max(0, int((facts.now - when) // 86400))
    if name == "proton_total":
        rating = facts.proton.get(g.appid)
        return None if rating is None else rating.reports
    if name == "ach_pct":
        return ach_percent(g)
    if name == "ach_total":
        return g.achievements_total
    if name == "ach_left":
        return ach_left(g)
    if app is None:
        return None
    if name == "reviews":
        return app.rv_pct if app.rv_pct >= 0 else None
    if name == "votes":
        return app.rv_count
    if name == "year":
        return _year(app)
    if app.free:                                     # price
        return 0
    return app.price / 100 if app.price >= 0 else None


def _has_none(name: str, g: Game, facts: Facts) -> bool:
    """No number: is that certain, or is it only not known yet? (Store facts are known at this point.)"""
    if name in EXTRA_FIELDS:
        return not facts.lacks(EXTRA_FIELDS[name], g.appid)
    if name in ACH_FIELDS:
        return g.achievements_total == 0 or not g.has_stats
    return name in STORE_FIELDS or (name == "last_days" and g.playtime_minutes <= 0)


def _choices_of(name: str, app: cat.CatalogApp) -> set:
    if name == "kind":
        return {app.kind_name}
    if name in ("genre", "tag"):
        return set(app.tags)
    if name == "cat":
        return set(app.cats)
    if name == "deck":
        return {_deck(app)}
    bits = {"windows": cat.PLATFORM_WINDOWS, "mac": cat.PLATFORM_MAC, "linux": cat.PLATFORM_LINUX}
    return {k for k, bit in bits.items() if app.platforms & bit}


def matches(cond: dict, g: Game, facts: Facts) -> bool:
    name, op, value = cond["f"], cond["op"], cond["v"]
    typ = FIELDS[name]
    app = facts.known(g.appid)
    if name in STORE_FIELDS and app is None:
        return False
    if typ == NUMBER:
        num = _number_of(name, g, app, facts)
        if num is None:
            return op == "<|" and _has_none(name, g, facts)
        if op == ">=":
            return num >= value
        if op == "<|":
            return num < value
        return num <= value if op == "<=" else num == value
    if name == "proton":
        rating = facts.proton.get(g.appid)
        return rating is not None and (rating.tier in value) == (op == "is")
    if typ == CHOICE:
        assert app is not None
        return bool(_choices_of(name, app) & set(value)) == (op == "is")
    if typ == FLAG:
        if name == "installed":
            flag = g.appid in facts.installed
        elif name == "free_license":
            flag = g.kind == KIND_FREE
        else:
            assert app is not None
            flag = {"f2p": app.free, "cards": app.cards, "vr": bool(app.platforms & cat.PLATFORM_VR)}[name]
        return flag == (op == "yes")
    word = value.lower()
    if name == "mine":                               # empty = in any collection of the user
        found = any(g.appid in ids for cname, ids in facts.mine.items() if word in cname.lower())
    else:
        text = g.name if name == "name" else getattr(app, name)
        found = word in text.lower()
    return found == (op == "has")


def rule_matches(rule: dict, g: Game, facts: Facts) -> bool:
    """A rule without conditions takes every game (useful together with ``split``)."""
    if g.appid in rule["skip"]:
        return False
    if g.appid in rule["add"] or not rule["conds"]:
        return True
    check = any if rule["match"] == "any" else all
    return check(matches(c, g, facts) for c in rule["conds"])


def open_facts(rules: Iterable[dict], games: Iterable[Game], facts: Facts,
               lacks: Optional[Callable[[str, int], bool]] = None) -> dict[str, list[int]]:
    """Playthrough times and ProtonDB ratings that decide something but are not here: kind -> AppIDs.

    ProtonDB answers one game at a time. So a game that already fails another condition is not
    asked for. Needs the store facts first. ``lacks`` replaces :meth:`Facts.lacks`.
    """
    lacks = lacks or facts.lacks
    pool = list({g.appid: g for g in games}.values())
    found: dict[str, set[int]] = {BEAT: set(), PROTON: set()}
    for rule in rules:
        if not rule["on"]:
            continue
        later = {EXTRA_SPLITS.get(rule["split"]), EXTRA_BY.get(rule["by"]) if rule["limit"] else None} - {None}
        if not later and not any(c["f"] in EXTRA_FIELDS for c in rule["conds"]):
            continue
        for g in pool:
            if g.appid in rule["skip"]:
                continue
            wants: set[str] = set()
            if g.appid not in rule["add"] and rule["conds"]:
                sure = []
                for c in rule["conds"]:
                    kind = EXTRA_FIELDS.get(c["f"])
                    if kind and lacks(kind, g.appid):
                        wants.add(kind)
                    else:
                        sure.append(matches(c, g, facts))
                if rule["match"] == "any":
                    if any(sure):
                        wants.clear()
                    elif not wants:
                        continue
                elif not all(sure):
                    continue
            for kind in (*wants, *(k for k in later if k and lacks(k, g.appid))):
                found[kind].add(g.appid)
    return {kind: sorted(ids) for kind, ids in found.items()}


def split_keys(split: str, g: Game, facts: Facts) -> list[str]:
    """The names of the part collections a game goes into (a game can have several genres)."""
    app = facts.known(g.appid)
    if split == "hours":
        m = g.playtime_minutes
        return [facts.label("pt_" + ("never" if m <= 0 else "under1" if m < 60 else "1to10" if m <= 600 else "over10"))]
    if split == "ach":
        pct = ach_percent(g)
        if pct is None:
            return []
        return [facts.label("ach_" + ("100" if pct >= 100 else "50" if pct >= 50 else "1" if pct > 0 else "0"))]
    if split == "proton":
        rating = facts.proton.get(g.appid)
        return [facts.label("proton_" + rating.tier)] if rating else []
    if split == "beat":
        hours = facts.beat.get(g.appid)
        if not hours:
            return []
        return [facts.label("beat_" + ("5" if hours < 5 else "15" if hours < 15 else "40" if hours <= 40 else "more"))]
    if app is None:
        return []
    if split == "genre":
        return [facts.tag_name(t) for t in app.tags if t in GENRES]
    if split == "tag":
        return [facts.tag_name(app.tags[0])] if app.tags else []
    if split == "reviews":
        level = review_level(app)
        return [facts.label("lvl_" + level)] if level else []
    if split == "kind":
        return [facts.label("kind_" + (app.kind_name if app.kind_name in KIND_VALUES else "other"))]
    if split == "deck":
        return [facts.label("deck_" + _deck(app))]
    if split == "dev":
        return [d for d in app.dev.split(", ")[:1] if d]
    year = _year(app)
    if year is None:
        return []
    return [str(year) if split == "year" else f"{year // 10 * 10}–{year // 10 * 10 + 9}"]


def _order(by: str, g: Game, facts: Facts) -> tuple:
    app = facts.known(g.appid)
    num: Optional[float]
    if by == "name":
        num = 0
    elif by in ("hours_most", "hours_least"):
        num = g.playtime_minutes if by == "hours_least" else -g.playtime_minutes
    elif by == "ach_pct":
        pct = ach_percent(g)
        num = None if pct is None else -pct
    elif by in ("beat_short", "beat_long"):
        hours = facts.beat.get(g.appid)
        num = None if not hours else hours if by == "beat_short" else -hours
    elif by in ("played_new", "played_old"):
        when = facts.played.get(g.appid)
        num = None if when is None else when if by == "played_old" else -when
    elif app is None:
        num = None
    elif by == "reviews":
        num = -app.rv_pct if app.rv_pct >= 0 else None
    elif by == "votes":
        num = -app.rv_count
    else:
        num = None if app.released <= 0 else app.released if by == "oldest" else -app.released
    return (num is None, num or 0, g.name.lower(), g.appid)      # unknown values go last


def build_auto(games: Iterable[Game], rules: Iterable[dict], facts: Facts, *, prefix: str = "") -> list[Collection]:
    """The collections the active rules produce, sorted by name. Equal names are joined."""
    pool = list({g.appid: g for g in games}.values())
    groups: dict[str, set[int]] = {}
    for rule in rules:
        if not rule["on"]:
            continue
        parts: dict[str, list[Game]] = {}
        for g in pool:
            if not rule_matches(rule, g, facts):
                continue
            names = [rule["name"]] if not rule["split"] else [
                f"{rule['name']} – {part}" for part in dict.fromkeys(split_keys(rule["split"], g, facts))]
            for name in names:
                parts.setdefault(name, []).append(g)
        for name, members in parts.items():
            if rule["limit"]:
                members = sorted(members, key=lambda g: _order(rule["by"], g, facts))[:rule["limit"]]
            if len(members) >= rule["min"]:
                groups.setdefault(prefix + name, set()).update(g.appid for g in members)
    return [Collection(own_id(name), name, sorted(ids), True) for name, ids in sorted(groups.items())]


def merge(*lists: Iterable[Collection]) -> list[Collection]:
    """Built-in and auto collections together; the same name means the same collection."""
    out: dict[str, Collection] = {}
    for col in (c for part in lists for c in part):
        if col.cid in out:
            out[col.cid] = Collection(col.cid, col.name, sorted({*out[col.cid].added, *col.added}), True)
        else:
            out[col.cid] = col
    return sorted(out.values(), key=lambda c: c.name)
