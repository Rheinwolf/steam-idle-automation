"""What Steam does not tell the collection rules: playthrough times, ProtonDB ratings, last played (v4.3.3).

Both windows use it. ProtonDB is asked one game at a time, so this runs beside the preview; until
the last answer is in, writing stays locked, because a game without a rating would leave its
collection by mistake. Without an IGDB key the playthrough times are what the person typed in.
"""
from __future__ import annotations

import time
from pathlib import Path
from typing import Callable, Iterable

from . import beat_times, collection_rules as cr, config as cfg, game_facts
from .library import Game, read_last_played

PLAYED_FIELDS = frozenset({"last_days", "beat_pct"})        # idling changes them too
PLAYED_BY = frozenset({"played_new", "played_old"})


class Run:
    """One trip to IGDB and ProtonDB; ``stop()`` ends it after the current question.

    ``halt()`` is "Stop everything": the preview does not ask again by itself afterwards."""

    def __init__(self, todo: dict[str, list[int]]) -> None:
        self.todo, self.stopped, self.halted = todo, False, False
        self.errors: dict[str, str] = {}

    def stop(self) -> None:
        self.stopped = True

    def halt(self) -> None:
        self.stopped = self.halted = True


class Extras:
    """``cloud``: the account's folder with the collection file; Steam's last-played times are next to it."""

    def __init__(self, settings: cfg.Settings, games: Iterable[Game], cloud: Path) -> None:
        self.s, self.games = settings, list(games)
        self.known = game_facts.load(cfg.CACHE_DIR, cfg.DATA_DIR, settings)
        self.played = read_last_played(cloud.parent / "localconfig.vdf")
        self.now = time.time()
        self.tried: dict[str, set[int]] = {cr.BEAT: set(), cr.PROTON: set()}
        self.errors: dict[str, str] = {}

    def add_to(self, facts: cr.Facts) -> cr.Facts:
        facts.beat, facts.proton, facts.played, facts.now = self.known.beat, self.known.proton, self.played, self.now
        return facts

    def todo(self, rules: list[dict], facts: cr.Facts) -> dict[str, list[int]]:
        """What to ask for now: decides something, is missing or old, and was not tried since the last "again"."""
        found = cr.open_facts(rules, self.games, facts, lambda kind, a: not self.known.current(kind, a))
        if not beat_times.has_key(self.s):
            found[cr.BEAT] = []
        return {kind: [a for a in ids if a not in self.tried[kind]] for kind, ids in found.items()
                if any(a not in self.tried[kind] for a in ids)}

    def fetch(self, run: Run, on_progress: Callable[[int, int], None]) -> None:
        """Blocking; the answers are saved as they come."""
        try:
            _facts, run.errors = game_facts.fetch(
                run.todo.get(cr.BEAT, ()), run.todo.get(cr.PROTON, ()), cfg.CACHE_DIR, cfg.DATA_DIR, self.s,
                should_stop=lambda: run.stopped, on_progress=on_progress)
        except Exception as exc:  # noqa: BLE001 - writing stays locked, the text says why
            run.errors = {kind: exc.__class__.__name__ for kind in run.todo}

    def done(self, run: Run) -> None:
        self.known = game_facts.load(cfg.CACHE_DIR, cfg.DATA_DIR, self.s)
        if not run.stopped:
            self.errors = run.errors
        if run.halted or not run.stopped:
            for kind, ids in run.todo.items():
                self.tried[kind].update(ids)

    def again(self) -> None:
        self.tried = {cr.BEAT: set(), cr.PROTON: set()}
        self.errors = {}

    def notes(self, t: Callable[..., str], rules: list[dict], facts: cr.Facts) -> tuple[list[str], str]:
        """(hints, why writing is locked)."""
        lines, locked = [], []
        for kind, ids in cr.open_facts(rules, self.games, facts).items():
            if not ids:
                continue
            if kind == cr.BEAT and not beat_times.has_key(self.s):
                lines.append(f"{t('cr_beat_no_key', n=len(ids))} {t('ss_facts_no_key')}")
                continue
            error = self.errors.get(kind, "")
            if error and kind == cr.BEAT:
                error = t(f"beat_err_{error}") if error in (beat_times.ERR_LOGIN, beat_times.ERR_NETWORK) else error
            locked.append(t(f"cr_{kind}_missing", n=len(ids)) + (f" ({error})" if error else ""))
        if any(r["on"] and (r["limit"] and r["by"] in PLAYED_BY or any(c["f"] in PLAYED_FIELDS for c in r["conds"]))
               for r in rules):
            lines.append(t("cr_idle_note"))
        return lines, "\n".join(locked)

    def waiting(self, rule: dict, facts: cr.Facts) -> int:
        """Games of one rule that cannot be decided yet."""
        return len(set().union(*cr.open_facts([rule], self.games, facts).values()))


def progress_text(t: Callable[..., str], run: Run, done: int, total: int) -> str:
    return t("fx_loading", done=done, total=total or len(run.todo.get(cr.PROTON, ())))
