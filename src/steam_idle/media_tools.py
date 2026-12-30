"""Joins :mod:`media_library` with the settings and the library of the running program.

Like :class:`save_tools.SaveTools`: no window, every method may run on a helper thread.
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import cache_manager, cache_store, config as cfg, media_library as ml, safe_store, savegames, storage
from .cleanup import steam_is_running
from .library import find_steam_folder, installed_apps, library_folders
from .save_tools import NoSteam, SaveTools

CACHE = "workshop_details"
DEFAULT_AGE_DAYS = 7


def post_form(url: str, form: dict, opener: Optional[Callable[..., Any]] = None) -> Any:
    request = urllib.request.Request(url, urllib.parse.urlencode(form).encode("ascii"),
                                     {"User-Agent": "SteamIdleAutomation"})
    with (opener or urllib.request.urlopen)(request, timeout=20) as answer:  # noqa: S310 - fixed https address
        return json.loads(answer.read(32 * 1024 * 1024).decode("utf-8"))


@dataclass
class Workshop:
    items: list[ml.WorkshopItem] = field(default_factory=list)
    problem: str = ""               # why names may be missing


class MediaTools:
    """``engine`` needs ``settings``, ``t``, ``log`` and ``games``."""

    def __init__(self, engine: Any) -> None:
        self.engine = engine
        self._saves = SaveTools(engine)
        self.shortcuts: dict[str, str] = {}
        self._installed: dict[int, str] = {}

    @property
    def s(self) -> cfg.Settings:
        return self.engine.settings

    def steam(self) -> Path:
        steam = find_steam_folder(self.s.steam_path)
        if steam is None:
            raise NoSteam(self.engine.t("save_no_steam"))
        return steam

    def account(self, steam: Path) -> int:
        """The own account; 0 = not clear."""
        account = self._saves.account(steam)
        if account:
            return account
        every = savegames.accounts(steam)
        return every[0] if len(every) == 1 else 0

    def folder(self) -> Path:
        own = self.s.shots_backup_dir.strip()
        return Path(own).expanduser() if own else Path(safe_store.inside(cfg.DATA_DIR, "screenshots"))

    def namer(self) -> Callable[[Any], str]:
        """Name of a game by its folder: library, what is installed, the catalog, then Steam's list of shortcuts."""
        name = self._saves.namer()

        def find(game: Any) -> str:
            text = str(game)
            if text in self.shortcuts:
                return self.shortcuts[text]
            found = name(int(text))
            return self._installed.get(int(text), found) if found == f"App {text}" else found

        return find

    def _read_installed(self, steam: Path) -> None:
        self._installed = {g.appid: g.name for g in installed_apps(steam)}

    # -- screenshots -----------------------------------------------------------------------------------
    def shots(self) -> ml.ShotReport:
        steam = self.steam()
        report = self.look(steam, 0 if self.s.shots_all_accounts else self.account(steam))
        for problem in report.problems:
            self.engine.log(problem)
        return report

    def look(self, steam: Path, account: int) -> ml.ShotReport:
        """Every screenshot of this account (0 = of all), and the names of their games."""
        report = ml.scan_shots(steam, account)
        self.shortcuts = dict(report.shortcuts)
        self._read_installed(steam)
        return report

    def targets(self) -> list[tuple[str, str]]:
        """(folder, name) of every game own pictures can go to."""
        steam = self.steam()
        self._read_installed(steam)
        found = {str(g.appid): g.name for g in self.engine.games or []}
        found.update({str(a): n for a, n in self._installed.items() if str(a) not in found})
        found.update(self.shortcuts)
        return sorted(found.items(), key=lambda g: g[1].casefold())

    def delete(self, shots: Iterable[ml.Shot]) -> ml.Outcome:
        out = ml.delete(shots, self.steam(), self.folder(), running=steam_is_running, keep=self.s.shots_backup_keep)
        self._report("med_deleted", out, n=out.done, size=storage.human_size(out.size), path=out.backup or "–")
        return out

    def restore(self, backup: ml.Backup) -> ml.Outcome:
        out = ml.restore(backup.path, self.steam(), self.folder(), running=steam_is_running)
        self._report("med_restored", out, n=out.done, s=out.skipped)
        return out

    def export(self, shots: Iterable[ml.Shot], target: Path,
               progress: Optional[Callable[[int, int], None]] = None) -> ml.Outcome:
        out = ml.export(shots, target, self.namer(), kind=self.s.shots_export_kind,
                        readable=self.s.shots_export_readable, folders=self.s.shots_export_folders, progress=progress)
        self._report("med_exported", out, n=out.done, size=storage.human_size(out.size), path=target)
        return out

    def add(self, pictures: Iterable[Path], game: str, encode: ml.Encoder) -> ml.Outcome:
        steam, s = self.steam(), self.s
        out = ml.add_pictures(pictures, steam, self.account(steam), game, self.folder(), encode,
                              running=steam_is_running, quality=s.shots_add_quality, max_side=s.shots_add_max_side,
                              date=s.shots_add_date, shortcut=self.shortcuts.get(game, ""))
        self._report("med_added", out, n=out.done)
        return out

    def _report(self, key: str, out: ml.Outcome, **values: Any) -> None:
        self.engine.log(self.engine.t(key, **values))
        for problem in out.problems:
            self.engine.log(problem)

    def explain(self, exc: Exception) -> str:
        return self.engine.t(exc.key, **exc.values) if isinstance(exc, ml.MediaError) else str(exc)

    # -- Workshop --------------------------------------------------------------------------------------------
    def workshop(self, post: Callable[[str, dict], Any] = post_form) -> Workshop:
        steam = self.steam()
        self._read_installed(steam)
        found = Workshop(ml.scan_workshop(steam))
        path = cfg.CACHE_DIR / f"{CACHE}.json"
        cache = cache_store.load(path, {}) or {}
        known = cache.get("items") if isinstance(cache.get("items"), dict) else {}
        if self.s.workshop_titles and found.items:
            age = cache_manager.max_age_for(cache_manager.rule_for(self.s.cache_refresh, CACHE), CACHE)
            days = DEFAULT_AGE_DAYS if age is None else age / 86400
            try:
                asked = ml.fetch_details([i.item for i in found.items], known, post=post, days=days)
            except (OSError, ValueError) as exc:
                found.problem = self.engine.t("med_names_failed", detail=exc)
                self.engine.log(found.problem)
                asked = len(known)          # what came before the error counts
            if asked:
                cache_store.save(path, {"items": known})
        ml.apply_details(found.items, known if self.s.workshop_titles else {})
        return found

    def clean(self, items: Iterable[ml.WorkshopItem]) -> ml.Outcome:
        """Files of games that are not installed go to the recycle bin, one folder per game."""
        out, folders = ml.Outcome(), {}
        libraries = library_folders(self.steam())
        for item in items:
            if item.state == ml.W_ORPHAN:
                size, _lib = folders.get(item.folder.parent, (0, item.library))
                folders[item.folder.parent] = (size + item.size, item.library)
        for folder, (size, library) in folders.items():
            if any((lib / "steamapps" / f"appmanifest_{folder.name}.acf").exists() for lib in libraries):
                continue                    # installed since the list was made
            if not storage.is_safe_leftover(folder, library):
                out.problems.append(str(folder))
                continue
            ok, detail = storage.move_to_trash(folder)
            if ok:
                out.done += 1
                out.size += size
            else:
                out.problems.append(f"{folder}: {detail}")
        self._report("med_cleaned", out, n=out.done, size=storage.human_size(out.size))
        return out
