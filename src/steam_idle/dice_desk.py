"""What the dice (:mod:`game_dice`) needs to know, gathered on this computer and, where it is missing, from outside.

Store facts come from the catalog and are asked for once per program start, playthrough times and ProtonDB
ratings only for games that fit everything else. :meth:`Desk.load` and :meth:`Desk.fetch` block: never call
them in the window's thread. No window code.
"""
from __future__ import annotations

import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import beat_times, catalog_part, collection_rules as cr, collections_tidy as ct, config as cfg, game_dice as gd, play_history
from .cleanup import installed_appids
from .collection_extras import Extras, Run
from .collection_text import RuleText
from .collections_job import NoCollections, find_folder
from .library import Game, find_steam_folder

NOWHERE = Path("no-steam") / "no-account"       # read_last_played finds nothing there


class Desk:
    """``known``: the catalog's store facts, ``cache``: those asked for earlier (kept by the window)."""

    def __init__(self, settings: cfg.Settings, t: Callable[..., str], games: Iterable[Game], tags: Callable[[], Any],
                 known: Optional[dict] = None, cache: Optional[dict] = None) -> None:
        self.s, self.t, self.tags = settings, t, tags
        self.steam_games = list(games)
        self.known, self.cache = known or {}, cache if cache is not None else {}
        self.text = RuleText(t, tags)
        self.ready = False              # load() is through
        self._asked_store = False
        self._real: tuple[list[Game], dict[int, int]] = ([], {})

    # -- blocking ----------------------------------------------------------------------------------
    def load(self) -> None:
        """Everything that lies on this computer."""
        steam, folder = find_steam_folder(self.s.steam_path), NOWHERE
        mine: dict[str, set[int]] = {}
        try:
            steam, folder = find_folder(self.s, self.t)
            for c in ct.read_collections(folder):
                mine.setdefault(c.name, set()).update(c.added)
        except (NoCollections, OSError, ValueError):
            pass                        # no Steam here: no collections and no "last played", the rest works
        installed = installed_appids(steam) if steam is not None else set()
        store = catalog_part.pick(self.known, [g.appid for g in self.steam_games])
        self.extras = Extras(self.s, self.steam_games, folder)
        self._facts = cr.Facts(store={**store, **self.cache}, installed=installed, mine=mine, now=time.time())
        play_history.flush()            # what was idled a minute ago is not playing either
        self._real = gd.own_play(self.steam_games, self.extras.played,
                                 play_history.load(cfg.DATA_DIR, play_history.account_of(self.s)), time.time())
        self.ready = True

    def fetch(self, opts: Mapping[str, Any], run: Run, language: str, on_progress: Callable[[str], None]) -> None:
        """Ask for what the choices still need. An answer that does not come leaves the game "unknown"."""
        ids = [g.appid for g in self.steam_games]
        if not self._asked_store:
            names, name_language = self.tags(), self.s.store_search_tag_language or language
            if names.is_due(name_language):
                try:
                    names.refresh(name_language)
                except (OSError, ValueError):
                    pass                # genres have a fallback name
            found = cr.load_store(ids, self._facts.store, should_stop=lambda: run.stopped,
                                  on_progress=lambda done, total: on_progress(self.t("cr_loading", done=done, total=total)))
            self.cache.update(found)
            self._facts.store = {**self._facts.store, **found}
            self._asked_store = not run.stopped
        run.todo = {} if run.stopped else self.todo(opts)
        if run.todo:
            # playthrough times come in a few big answers, ProtonDB game by game: only that one counts along
            self.extras.fetch(run, lambda done, total: on_progress(
                self.t("fx_loading", done=done, total=total) if total and cr.PROTON in run.todo else self.t("dice_loading")))
            self.extras.done(run)

    # -- at once -----------------------------------------------------------------------------------
    @property
    def store_missing(self) -> bool:
        return not self._asked_store

    def games(self, opts: Mapping[str, Any]) -> list[Game]:
        return self._real[0] if opts["dice_real"] else self.steam_games

    def facts(self, opts: Mapping[str, Any]) -> cr.Facts:
        facts = self.extras.add_to(self._facts)
        if opts["dice_real"]:
            facts.played = self._real[1]
        return facts

    def todo(self, opts: Mapping[str, Any]) -> dict[str, list[int]]:
        """Playthrough times and ProtonDB ratings that decide something and were not asked for yet."""
        facts, left = self.facts(opts), gd.base(self.games(opts), opts, self._facts)
        found: dict[str, set[int]] = {}
        for rule in gd.rules(opts):
            self.extras.games = left
            for kind, ids in self.extras.todo([rule], facts).items():
                found.setdefault(kind, set()).update(ids)
            left = [g for g in left if gd.fits(rule, g, facts, opts["dice_unknown"])]
        return {kind: sorted(ids) for kind, ids in found.items()}

    def pool(self, opts: Mapping[str, Any]) -> list[Game]:
        return gd.pool(self.games(opts), opts, self.facts(opts))

    def needs_key(self, opts: Mapping[str, Any]) -> bool:
        """The choices ask for playthrough times, but nobody gave a key for them."""
        wants = opts["dice_weight"] == "short" or any(cr.EXTRA_FIELDS.get(c["f"]) == cr.BEAT for r in gd.rules(opts) for c in r["conds"])
        return wants and not beat_times.has_key(self.s)
