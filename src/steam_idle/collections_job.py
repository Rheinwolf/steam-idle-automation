"""Tidy up collections without a window: what is missing, what would change, write, undo.

The user's own collections are never touched. As long as store facts are missing, writing is locked:
a rule that knows only half of the library would otherwise throw the other half out of its collection.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import catalog, catalog_part, collection_rules as cr, collections_tidy as ct, config as cfg, savegames
from .cleanup import installed_appids
from .collection_extras import Extras
from .collection_text import RuleText
from .library import Game, detect_local_steam_id, find_steam_folder


class NoCollections(Exception):
    """Steam, the account or its collection file is missing; the text says which."""


@dataclass(frozen=True)
class Row:
    before: Optional[ct.Collection]
    after: Optional[ct.Collection]
    what: str                       # text key

    @property
    def col(self) -> ct.Collection:
        found = self.after or self.before
        assert found is not None
        return found

    @property
    def change(self) -> str:
        if self.what == "coll_state_user":
            return ""
        came, went = ct.change(self.before, self.after)
        return "  ".join(x for x in (f"+{came}" if came else "", f"−{went}" if went else "") if x)

    def games(self) -> list[tuple[str, set[int]]]:
        """What comes in, what goes out, what stays: (mark, AppIDs)."""
        now, then = set(self.after.added if self.after else ()), set(self.before.added if self.before else ())
        return [("＋ ", now - then), ("− ", then - now), ("", now & then)] if self.after else [("", then)]


@dataclass
class Review:
    """The preview. ``locked`` says why nothing may be written."""
    plan: ct.Plan
    rows: list[Row] = field(default_factory=list)
    lines: list[str] = field(default_factory=list)
    locked: str = ""
    moves: tuple[int, int] = (0, 0)     # games that come in, games that leave


def find_folder(settings: cfg.Settings, t: Callable[..., str]) -> tuple[Path, Path]:
    """(Steam folder, folder with the collection file) or :class:`NoCollections`."""
    steam = find_steam_folder(settings.steam_path)
    if steam is None:
        raise NoCollections(t("coll_no_steam"))
    steam_id = settings.steam_id.strip()
    if not steam_id.isdigit():
        try:
            steam_id = detect_local_steam_id(steam)
        except Exception:  # noqa: BLE001 - unreadable login file: the only account counts, see below
            steam_id = ""
    account = savegames.account_id(steam_id)
    if not account:
        found = savegames.accounts(steam)
        account = found[0] if len(found) == 1 else 0
    if not account:
        raise NoCollections(t("coll_no_steam"))
    folder = ct.cloud_dir(steam, account)
    if not (folder / ct.NS_FILE).is_file():
        raise NoCollections(t("coll_no_folder", acc=account))
    return steam, folder


class Tidier:
    """``known``: store facts that are already here, ``cache``: those fetched earlier (kept by the window)."""

    def __init__(self, settings: cfg.Settings, t: Callable[..., str], games: Iterable[Game], tags: Callable[[], Any],
                 known: Optional[dict[int, catalog.CatalogApp]] = None,
                 cache: Optional[dict[int, catalog.CatalogApp]] = None) -> None:
        self.s, self.t, self.tag_names = settings, t, tags
        self.games = list(games)
        self.names = {g.appid: g.name for g in self.games}
        self.steam, self.folder = find_folder(settings, t)
        self.installed = installed_appids(self.steam)
        self.known, self.cache = known or {}, cache if cache is not None else {}
        self.text = RuleText(t, tags)
        self.main_tags: Optional[dict[int, str]] = None
        self.store: dict[int, catalog.CatalogApp] = {}
        self.store_loaded = False
        self.existing = ct.read_collections(self.folder)
        self.extras = Extras(settings, self.games, self.folder)

    # -- facts -----------------------------------------------------------------------------------
    def needs(self, rules: Optional[list[dict]] = None) -> tuple[bool, bool]:
        """Still to be fetched: (main genres, store facts). ``rules``: only for these."""
        store = cr.needs_store(self.s.collections_auto_rules if rules is None else rules) and not self.store_loaded
        return rules is None and ct.RULE_TAG in self.s.collections_rules and self.main_tags is None, store

    def fetch(self, tags: bool, store: bool, language: str, *, should_stop: Callable[[], bool],
              on_progress: Callable[[int, int], None]) -> None:
        """Ask Steam (blocking). An unexpected error counts as "nothing found", so writing stays locked."""
        ids = [g.appid for g in self.games]
        if tags:
            self.main_tags = {}
            self.main_tags = ct.main_tags(ids, cfg.CACHE_DIR, language) or {}
        if store:
            self.store_loaded = True
            names, name_language = self.tag_names(), self.s.store_search_tag_language or language
            if names.is_due(name_language):
                try:
                    names.refresh(name_language)
                except (OSError, ValueError):
                    pass                    # genres have a fallback name, other tags show as numbers
            self.store = cr.load_store(ids, {**catalog_part.pick(self.known, ids), **self.cache}, should_stop=should_stop,
                                       on_progress=on_progress)
            self.cache.update(self.store)

    def forget(self) -> None:
        """Ask again for what did not arrive."""
        if not any((self.main_tags or {}).values()):
            self.main_tags = None
        self.store_loaded = False
        self.extras.again()

    def facts(self) -> cr.Facts:
        mine: dict[str, set[int]] = {}
        for c in self.existing:
            if not c.own:
                mine.setdefault(c.name, set()).update(c.added)
        return self.extras.add_to(cr.Facts(store=self.store, installed=self.installed, mine=mine,
                                           label=self.text.label, tag_name=self.text.tag))

    def count(self, rule: dict) -> tuple[int, int, int]:
        """How many games and collections one rule gives right now, and how many games it cannot decide yet."""
        facts = self.facts()
        found = cr.build_auto(self.games, [rule], facts)
        return len({a for c in found for a in c.added}), len(found), self.extras.waiting(rule, facts)

    def todo(self) -> dict[str, list[int]]:
        """Playthrough times and ProtonDB ratings the rules still wait for."""
        return self.extras.todo(self.s.collections_auto_rules, self.facts())

    # -- preview ---------------------------------------------------------------------------------
    def review(self) -> Review:
        t, s, auto = self.t, self.s, self.s.collections_auto_rules
        self.existing = ct.read_collections(self.folder)
        prefix = ct.normalize_prefix(s.collections_prefix)
        wanted = cr.merge(
            ct.build(self.games, s.collections_rules, prefix=prefix, installed=self.installed,
                     tags=self.main_tags or {}, labels=lambda k: t(f"coll_{k}"), min_size=s.collections_min_size),
            cr.build_auto(self.games, auto, self.facts(), prefix=prefix))
        plan = ct.plan(self.existing, wanted)
        old, same = {c.cid: c for c in self.existing if c.own}, {c.cid for c in plan.same}
        rows = [Row(old.get(c.cid), c, "coll_state_new" if c.cid not in old else "cr_state_same" if c.cid in same
                    else "coll_state_update") for c in wanted]
        rows += [Row(old[cid], None, "coll_state_delete") for cid in plan.delete]
        mine = [c for c in self.existing if not c.own]
        rows += [Row(c, None, "coll_state_user") for c in mine]
        lines = [t("coll_summary", w=len(wanted), g=sum(len(c.added) for c in wanted), d=len(plan.delete), u=len(mine))]
        missing = len(cr.missing_store(self.games, self.store)) if cr.needs_store(auto) else 0
        if ct.RULE_TAG in s.collections_rules and not any((self.main_tags or {}).values()):
            missing = len(self.games)
        if not self.tag_names().tags and any(r["on"] and r["split"] == "tag" for r in auto):
            missing = len(self.games)                   # the collections would be called "#19", "#122" …
        locked = t("cr_missing", n=missing) if missing else ""
        hints, open_text = self.extras.notes(t, auto, self.facts()) if not missing else ([], "")
        locked = locked or open_text
        if locked:
            lines.append(locked)
        lines += hints
        if cr.needs_achievements(auto) and cr.missing_achievements(self.games):
            lines.append(t("cr_ach_missing", n=cr.missing_achievements(self.games)))
        moves = [ct.change(old.get(c.cid), c) for c in plan.write] + [ct.change(old[cid], None) for cid in plan.delete]
        return Review(plan, rows, lines, locked, (sum(m[0] for m in moves), sum(m[1] for m in moves)))

    # -- Steam's file ----------------------------------------------------------------------------
    def commit(self, plan: ct.Plan) -> tuple[Path, int, int]:
        """Back up, then write: (backup, written, removed). Raises OSError or ValueError."""
        backup = ct.backup(self.folder, cfg.DATA_DIR)
        return (backup, *ct.apply(self.folder, plan))

    def own_ids(self) -> list[str]:
        return [c.cid for c in ct.read_collections(self.folder) if c.own]
