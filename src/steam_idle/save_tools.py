"""Savegames without a window: find them, back them up, put them back.

The rules live in :mod:`savegames`, :mod:`ludusavi` and :mod:`save_editor`; this class joins them with the
settings and the library of the running program. Every method may run on a helper thread.
"""
from __future__ import annotations

import os
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import config as cfg, ludusavi, nonsteam, reg_saves, safe_store, savegames
from .library import detect_local_steam_id, find_steam_folder, library_folders

EDITOR_FOLDER = "editor"      # inside the backup folder: what the savegame editor put aside


class NoSteam(Exception):
    """There is no Steam folder on this PC."""


def install_folder(steam: Optional[Path], appid: int) -> Optional[Path]:
    """The Steam folder of an installed game."""
    if steam is None:
        return None
    for root in library_folders(steam):
        name = ludusavi.installdirs_of([root]).get(appid)
        if name:
            path = Path(root) / "steamapps" / "common" / name
            if path.is_dir():
                return path
    return None


def folder_of(save: Any) -> Optional[Path]:
    """The folder a person means by "open the save folder"."""
    places = [save.path] if save.path is not None else [Path(loc.path) for loc in save.locations]
    for place in places:
        if place.exists():
            return place if place.is_dir() else place.parent
    return None


@dataclass
class Saves:
    saves: list = field(default_factory=list)        # savegames.SaveSet
    backups: list = field(default_factory=list)      # savegames.Backup
    others: list = field(default_factory=list)       # nonsteam.Game: listed even without a save


@dataclass
class BackupRun:
    done: int = 0
    size: int = 0
    problems: list[str] = field(default_factory=list)


class SaveTools:
    """``engine`` needs ``settings``, ``t``, ``log``, ``games`` and ``ludusavi_manifest()``."""

    def __init__(self, engine: Any) -> None:
        self.engine = engine

    @property
    def s(self) -> cfg.Settings:
        return self.engine.settings

    # -- where things are --------------------------------------------------------------------------
    def steam(self) -> Path:
        steam = find_steam_folder(self.s.steam_path)
        if steam is None:
            raise NoSteam(self.engine.t("save_no_steam"))
        return steam

    def account(self, steam: Path) -> int:
        steam_id = self.s.steam_id.strip()
        if not steam_id.isdigit():
            try:
                steam_id = detect_local_steam_id(steam)
            except Exception:  # noqa: BLE001 - unreadable login file: every account is searched
                return 0
        return savegames.account_id(steam_id)

    def folder(self) -> Path:
        own = (self.s.savegame_dir or "").strip()
        return Path(own).expanduser() if own else cfg.DATA_DIR / "savegames"

    def editor_folder(self) -> Path:
        return self.folder() / EDITOR_FOLDER

    def make_folder(self, name: str) -> Path:
        """The folder ``name`` inside the backup folder, created if nothing was saved there yet."""
        path = safe_store.inside(self.folder(), name)
        os.makedirs(path, exist_ok=True)
        return Path(path)

    def namer(self) -> Callable[[int], str]:
        """Names for AppIDs: library first, then the Steam catalog if it is in memory."""
        names = {g.appid: g.name for g in self.engine.games or []}
        apps = getattr(getattr(self.engine, "catalog", None), "apps", None) or {}

        def name(appid: int) -> str:
            app = apps.get(appid)
            return names.get(appid) or (app.name if app is not None else "") or f"App {appid}"

        return name

    # -- searching -----------------------------------------------------------------------------------
    def find(self, progress: Optional[Callable[[int, int], None]] = None) -> Saves:
        """Steam Cloud folders and the places the Ludusavi database knows, plus all backups."""
        steam = self.steam()
        account, name, opts = self.account(steam), self.namer(), ludusavi.options_from(self.s)
        saves = savegames.scan(steam, account, name)
        if opts.enabled and opts.scope != ludusavi.SCOPE_OFF:
            saves = self._with_places(saves, steam, account, opts, name, progress)
        others, found = self._others(steam, account, opts)
        return Saves(savegames.merge(saves, found), savegames.list_backups(self.folder()), others)

    def find_only(self, appids: Iterable[int]) -> list:
        """The saves of single Steam games, without looking at all the others."""
        wanted = set(appids)
        steam = self.steam()
        account, name, opts = self.account(steam), self.namer(), ludusavi.options_from(self.s)
        saves = savegames.scan(steam, account, name, wanted)
        if not opts.enabled or opts.scope == ludusavi.SCOPE_OFF:
            return saves
        return self._with_places(saves, steam, account, opts, name, None, wanted)

    def _with_places(self, saves: list, steam: Path, account: int, opts: ludusavi.Options, name: Callable[[int], str],
                     progress: Optional[Callable[[int, int], None]], only: Optional[set[int]] = None) -> list:
        """The cloud folders and what the database knows. Without the database they are marked: such a backup may lack something."""
        found = None
        try:
            found = self._places(steam, account, opts, name, progress, only)
        except Exception as exc:  # noqa: BLE001 - the cloud saves are still worth showing and a backup
            self.engine.log(self.engine.t("lud_update_failed", detail=str(exc)))
        if found is None:
            for save in saves:
                save.partial = True
        return savegames.merge(saves if opts.include_cloud or found is None else [], found or [], account)

    def _other_games(self, steam: Path, account: int) -> dict[int, nonsteam.Game]:
        return nonsteam.collect(nonsteam.options_from(self.s), steam, [account] if account else savegames.accounts(steam),
                                lambda text: self.engine.log(self.engine.t("nst_unreadable", detail=text)))

    def _others(self, steam: Path, account: int, opts: ludusavi.Options) -> tuple[list, list]:
        """(games to list, their saves) of everything that is not from Steam."""
        games = self._other_games(steam, account)
        found = nonsteam.find(games.values(), self.engine.ludusavi_manifest(), opts, nonsteam.options_from(self.s),
                              problem=lambda text: self.engine.log(self.engine.t("nst_too_broad", detail=text)))
        return [g for g in games.values() if g.shown], found

    def _places(self, steam: Path, account: int, opts: ludusavi.Options, name: Callable[[int], str],
                progress: Optional[Callable[[int, int], None]], only: Optional[set[int]] = None) -> Optional[list]:
        """``None`` = there is no database to ask."""
        manifest = self.engine.ludusavi_manifest()
        if manifest.count == 0 or manifest.due():
            try:
                manifest.update(opts.url)     # first use: download; later once a week
            except Exception as exc:  # noqa: BLE001 - an older database still helps
                self.engine.log(self.engine.t("lud_update_failed", detail=str(exc)))
        if manifest.count == 0:
            return None
        roots = library_folders(steam)
        installed = ludusavi.installdirs_of(roots)
        appids = set(installed)
        if opts.scope == ludusavi.SCOPE_LIBRARY:
            appids |= {g.appid for g in self.engine.games or []}
        if only is not None:
            appids = only
        skip = []
        if opts.include_cloud:
            skip = [str(steam / "userdata" / str(a)) for a in ([account] if account else savegames.accounts(steam))]
        return ludusavi.find(sorted(appids), manifest, opts, steam=steam, steam_roots=roots, installdirs=installed,
                             account=account, names=name, skip=skip, progress=progress)

    # -- backups ----------------------------------------------------------------------------------------
    def back_up(self, saves: Iterable[Any], tag: str = savegames.TAG_MANUAL, *, keep: Optional[int] = None, max_mb: int = 0) -> BackupRun:
        """``keep`` and ``max_mb`` replace what the settings say for backups made by hand."""
        t, log, opts, run = self.engine.t, self.engine.log, ludusavi.options_from(self.s), BackupRun()
        keep, limit = self.s.savegame_keep if keep is None else keep, min(max_mb or opts.max_mb, opts.max_mb)
        for save in saves:
            try:
                made = savegames.backup(save, self.folder(), tag=tag, keep=keep, registry=opts.registry,
                                        max_reg_bytes=opts.registry_max_kb * 1024, max_files=opts.max_files, max_bytes=limit * 1024 * 1024)
            except savegames.TooBigError as exc:
                run.problems.append(t("lud_too_big", name=save.name, appid=save.appid, detail=str(exc)))
            except (*savegames.ZIP_ERRORS, zipfile.LargeZipFile) as exc:       # one game must not keep the others from their backup
                run.problems.append(t("save_backup_failed", name=save.name, appid=save.appid, detail=str(exc)))
            else:
                run.done += 1
                run.size += made.size
                if made.missed:
                    run.problems.append(t("save_missed", name=save.name, n=len(made.missed), detail=made.missed[0]))
                log(t("save_backup_log", name=save.name, appid=save.appid, path=str(made.path)))
        for problem in run.problems:
            log(problem)
        return run

    def target_account(self, backup: savegames.Backup, saves: Iterable[Any]) -> int:
        """Whose folder a backup goes back to; 0 = not clear."""
        steam = self.steam()
        account = self.account(steam) or next((s.account for s in saves if s.appid == backup.appid), 0)
        if not account:
            every = savegames.accounts(steam)
            account = every[0] if len(every) == 1 else 0
        return account

    def _places_of(self, backup: savegames.Backup, steam: Path, account: int,
                   opts: ludusavi.Options) -> tuple[Callable, list[reg_saves.Rule]]:
        """Where the files of a backup belong on this PC, and which registry keys are the game's own."""
        manifest = self.engine.ludusavi_manifest()
        if manifest.count == 0 and backup.registry and opts.registry:
            manifest.update(opts.url)           # without it nobody knows whose keys these are
        if ludusavi.is_own(backup.appid):
            other = nonsteam.options_from(self.s)
            game = self._other_games(steam, account).get(backup.appid) or nonsteam.Game(backup.appid, backup.name)
            bases = nonsteam.bases_of(game, nonsteam.entry_of(game, manifest, other), nonsteam.context())
            return (ludusavi.resolver(backup.appid, None, bases=bases),
                    nonsteam.rules_of(game, manifest, opts, other))
        roots = library_folders(steam)
        ctx = ludusavi.system_context(roots, opts.extra_roots, account=account)
        return (ludusavi.resolver(backup.appid, manifest, steam_roots=roots, extra_roots=opts.extra_roots,
                                  account=account, installdirs=ludusavi.installdirs_of(roots)),
                ludusavi.registry_rules(backup.appid, manifest.get(backup.appid), ctx, opts))

    def registry_keys(self, backup: savegames.Backup, account: int) -> list[str]:
        """The keys a restore would write, for the question before it."""
        opts = ludusavi.options_from(self.s)
        if not backup.registry or not opts.registry or reg_saves.registry() is None:
            return []
        try:
            parts = savegames.registry_plan(backup, self._places_of(backup, self.steam(), account, opts)[1]).parts
        except (*savegames.ZIP_ERRORS, reg_saves.BadFile):
            return []                   # the restore itself says what is wrong
        out: list[str] = []
        for key, _values in parts:
            if not any(key.casefold().startswith(k.casefold() + "\\") for k in out):
                out.append(key)
        return out

    def restore(self, backup: savegames.Backup, account: int) -> tuple[bool, str]:
        """Put a backup back; the present files are backed up before. Answer: worked?, text for the person."""
        t, steam, opts = self.engine.t, self.steam(), ludusavi.options_from(self.s)
        resolve, rules = self._places_of(backup, steam, account, opts)
        target = savegames.target_for(steam, account, backup.appid) if backup.has_remote else None
        res = savegames.restore(backup, target, self.folder(), account=account, resolve=resolve,
                                registry=opts.registry, rules=rules, registry_mode=opts.registry_mode)
        if not res.ok:
            text = t("save_restore_failed", detail=res.detail)
        else:
            text = t("save_restored", files=res.files, name=backup.name or self.namer()(backup.appid),
                     safety=str(res.safety_backup or "–"))
            if res.skipped:
                text += " " + t("lud_restore_skipped", n=res.skipped)
            if res.registry:
                text += " " + t("reg_restored", n=res.registry)
            if res.registry_left:
                text += " " + t("reg_left", n=len(res.registry_left), detail=res.registry_left[0])
            if res.registry_failed:
                text += " " + t("reg_failed", n=len(res.registry_failed), detail=res.registry_failed[0])
        self.engine.log(text)
        return res.ok, text
