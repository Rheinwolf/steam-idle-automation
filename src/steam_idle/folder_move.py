"""Move any folder of the program to another place without losing a file (v1.8.3).

One table of places (:data:`PLACES`): settings and progress, cache database, store pictures,
savegame backups, deleted screenshots, log. The rules are the same for all of them:

1. **copy** every file to ``<name>.sia-part`` at the new place and flush it to the disk,
2. **compare** the copy with the original (the written file is read again, SHA-256 of the whole content),
3. only when *every* file is there does the program switch to the new folder,
4. only then the originals are **deleted**, each one only while it is still the file that was compared.

A crash, a full disk or "Cancel" before step 3 leaves everything as it was. Files the program does
not know are never touched, and a file that already lies at the new place is never overwritten
silently: see :data:`CONFLICTS`.

Settings, caches and store pictures are special: the running program keeps those files open. It copies as
much as possible at once, writes down what it did (:func:`save_journal`) and starts again; the new
program copies what changed meanwhile, switches and cleans up before it opens its window
(:func:`resume`). Backups and logs move while the program runs (:func:`finish_now`).

A folder with data of its own at the new place can also be *connected* (:data:`MERGE`, v2.1.5): both sides
are put together by :mod:`folder_merge`.

Analogy: a removal firm that carries every box over, ticks it off the list with you, and only hands
back the keys of the old flat when the list is complete.

No user interface in here.
"""
from __future__ import annotations

import errno
import hashlib
import os
import re
import shutil
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional

from . import config as cfg, folder_merge, language_files, safe_store
from .debug_log import dlog_info, dlog_warn

DATA, CACHE, PICTURES, SAVES, SHOTS, LOGS = "data", "cache", "pictures", "saves", "shots", "logs"
PLACES = (DATA, CACHE, PICTURES, SAVES, SHOTS, LOGS)
AFTER_RESTART = (DATA, CACHE, PICTURES)
STANDARD, APPDATA, LOCAL = "", ":appdata", ":local"      # targets besides a path; the last two only for DATA
SETTING = {CACHE: "cache_dir", PICTURES: "spic_folder", SAVES: "savegame_dir", SHOTS: "shots_backup_dir",
           LOGS: "log_dir"}
# names of the folders when everything goes below one new folder
SUBFOLDER = {CACHE: "cache", PICTURES: "cache", SAVES: "savegames", SHOTS: "screenshots", LOGS: ""}

COMPARE = ("content", "size")            # setting move_compare
ORIGINALS = ("delete", "keep")           # setting move_originals
ADOPT, REPLACE, MERGE = "adopt", "replace", "merge"      # the new place already holds such files
CONFLICTS = (ADOPT, REPLACE, MERGE)

PART = ".sia-part"
MOVING = threading.Event()                 # folders are on the way: nobody begins a backup in the old one
REPLACED = "_replaced"                   # what lay at the new place before, never deleted by the program
CHUNK = 4 * 1024 * 1024
SPARE = 200 * 1024 * 1024                # leave at least this much room on the new drive
JOURNAL = "folder_move_python.json"

# error codes; texts: "fold_err_<code>"
E_SAME, E_INSIDE, E_REFUSED, E_SPACE, E_WRITE = "same", "inside", "refused", "space", "write"
E_READ, E_DIFFERENT, E_BUSY, E_CANCEL = "read", "different", "busy", "cancel"
E_NOTHING, E_NEWER = "nothing", "newer"                  # connecting: no folder of ours, or of a newer program

# -- which files are ours --------------------------------------------------------------------------
_DATA_JSON = ("config", "done", "achievements_done", "claimed_free", "free_watch", "free_live", "free_dlc",
              "eta_stats", "first_seen",
              "event_helper", "own_games", "own_prices", "tripwire", "net_watch", "market_watch", "giveaways", "release_calendar", "news_marks", "own_times", "rank_hunter", "milestones", "perfect_games", "purchases", "keys_redeemed", "card_drops", "card_watch",
              "licence", "dlc_sets", "ach_sets", "market_log", "morning_report", "rgb_restore", "wishlist_alerts", "wish_prices", "steam_level", "steam_check", "shot_guard", "room_guard", "play_diary", "font_shuffle", "trophies", "shame_pile", "downloads", "gone_games", "addons", "launch_options", "players_now", "cloud_saves", "mod_watch", "jotter", "other_shops", "companions", "phone_push", "messenger", "messenger_post", "resume", "remote_tls", "window_python", "window_qt", "window_flutter",
              "update_auto_python", "update_auto_flutter", "update_watch_python", "update_watch_flutter",
              "update_handoff_python", "update_handoff_flutter", "update_leftovers_python",
              "update_leftovers_flutter", "version_back_python", "version_back_flutter", r"play_history_\d{4}")
# ".bak", ".corrupt", ".corrupt-2" … of a file belong to it; ".lock" and ".tmp" are litter of a running program
_SIDE = r"(?:\.(?:bak|corrupt)[\w.-]*)?"
_DATA_FILE = re.compile(r"(?:" + "|".join(_DATA_JSON) + r")\.json" + _SIDE + r"|remote_tls_(?:cert|key)\.pem"
                        r"|(?:lib)?steam_api(?:64)?\.(?:dll|so|dylib)", re.IGNORECASE)
_DATA_DIRS = ("accounts", "collections_backup", "launch_backups", "own_fonts", "stats_backups", "steam_login_profile", "version_backups")
_CACHE_NAMES = tuple(cfg.CACHE_FILES) + ("workshop_details.json", "market_prices.json", "font_index.json",
                                         "trade_stock.json", "ludusavi_manifest.json")
_CACHE_FILE = re.compile(r"(?:" + "|".join(re.escape(n) for n in _CACHE_NAMES) + r")(?:-wal|" + _SIDE + r")",
                         re.IGNORECASE)
_LANGUAGE_FILE = re.compile(r"[a-z0-9]{2,12}(?:[-_][a-z0-9]{1,12}){0,3}(?:\.(?:own|fetched))?\.json(?:\.mine)?", re.IGNORECASE)      # v3.6.5: also one's own
_COVER = re.compile(r"\d+\.(?:jpg|png|webp)|pictures\.json", re.IGNORECASE)
_TEMPLATE = re.compile(r"\d+\.json", re.IGNORECASE)               # v2.5.4: unlock pace of public profiles
_PICTURE_FILE = re.compile(r"store_pictures\.db(?:-wal)?", re.IGNORECASE)
_SHOT_FILE = re.compile(r"screenshots-[\w.-]+\.zip", re.IGNORECASE)
_LOG_FILE = re.compile(r"steam_idle\.log(?:\.\d+)?", re.IGNORECASE)
_SAVE_DIR = re.compile(r"\d+|editor|registry")
_LITTER = re.compile(r"(.*)(?:\.lock|\.tmp|-shm)", re.IGNORECASE)       # worthless without a running program

Signature = tuple[int, int]


class MoveError(Exception):
    """Nothing was switched, the originals are complete. ``code``: one of the ``E_`` constants."""

    def __init__(self, code: str, path: Any = "", detail: str = "") -> None:
        super().__init__(f"{code}: {path} {detail}".strip())
        self.code, self.path, self.detail = code, str(path), detail


def _names(folder: Path) -> list[os.DirEntry]:
    try:
        with os.scandir(folder) as it:
            return sorted(it, key=lambda e: e.name)
    except OSError:
        return []


def _plain(folder: Path, pattern: re.Pattern) -> Iterator[str]:
    for e in _names(folder):
        if pattern.fullmatch(e.name) and e.is_file(follow_symlinks=False):
            yield e.name


def _tree(folder: Path, name: str) -> Iterator[str]:
    top = folder / name
    if top.is_symlink():
        return
    for here, dirs, files in os.walk(top):
        dirs[:] = sorted(d for d in dirs if not os.path.islink(os.path.join(here, d)))
        for file in sorted(files):
            full = os.path.join(here, file)
            if not os.path.islink(full) and not file.endswith(PART):
                yield os.path.relpath(full, folder)


def _languages(folder: Path) -> Iterator[str]:
    for name in _plain(folder / language_files.FOLDER, _LANGUAGE_FILE):
        yield os.path.join(language_files.FOLDER, name)


def files_of(place: str, folder: Path) -> Iterator[str]:
    """Every file of ``place`` that lies in ``folder``, as a relative path. Unknown files are left out."""
    folder = Path(folder)
    if place == DATA:
        yield from _plain(folder, _DATA_FILE)
        for name in _DATA_DIRS:
            yield from _tree(folder, name)
        beside = language_files.program_dir()       # v3.6.2: languages in the data folder come along, those of a portable program stay
        if beside is None or _key(folder / language_files.FOLDER) != _key(beside):
            yield from _languages(folder)
    elif place == CACHE:
        yield from _plain(folder, _CACHE_FILE)
        for name in _plain(folder / "cover_cache", _COVER):
            yield os.path.join("cover_cache", name)
        for name in _plain(folder / "pace_templates", _TEMPLATE):
            yield os.path.join("pace_templates", name)
    elif place == PICTURES:
        yield from _plain(folder, _PICTURE_FILE)
    elif place == SAVES:
        for e in _names(folder):
            if _SAVE_DIR.fullmatch(e.name) and e.is_dir(follow_symlinks=False):
                yield from _tree(folder, e.name)
    elif place == SHOTS:
        yield from _plain(folder, _SHOT_FILE)
    elif place == LOGS:
        yield from _plain(folder, _LOG_FILE)


# -- where everything lies -------------------------------------------------------------------------
def default(place: str, data: Path, cache: Optional[Path] = None) -> Path:
    """The folder of ``place`` when nothing was chosen: below the data folder, pictures with the caches."""
    if place == PICTURES and cache is not None:
        return Path(cache)
    return Path(data) / SUBFOLDER[place] if SUBFOLDER.get(place) else Path(data)


def _has(folder: Path, name: str) -> bool:
    """A real file of that name lies in the folder; a link that leads out of it does not count."""
    try:
        return os.path.isfile(safe_store.inside(folder, name))
    except OSError:
        return False


def nearest(place: str, settings: Any) -> Path:
    """The folder of ``place`` to show, or the first one above it that exists."""
    folder = cfg.check_cache_dir(str(current(place, settings)))
    while folder is not None:                       # every step up is checked again
        if os.path.isdir(folder):
            return folder
        folder = cfg.check_cache_dir(str(folder.parent)) if folder != folder.parent else None
    return Path(cfg.DATA_DIR)


def _own(place: str, settings: Any) -> str:
    return str(getattr(settings, SETTING[place], "") or "").strip()


def current(place: str, settings: Any) -> Path:
    """Where the files of ``place`` lie now."""
    if place == DATA:
        return Path(cfg.DATA_DIR)
    if place == CACHE:
        return Path(cfg.CACHE_DIR)
    if place == LOGS:
        return Path(cfg.LOG_FILE).parent
    own = _own(place, settings)
    if place == PICTURES:
        checked = cfg.check_cache_dir(own) if own else None
        want = checked if checked is not None else Path(cfg.CACHE_DIR)
        last = cfg.check_cache_dir(str(getattr(settings, "spic_place", "") or ""))
        if last is not None and not _has(want, "store_pictures.db") and _has(last, "store_pictures.db"):
            return last
        return want
    return Path(own).expanduser() if own else default(place, cfg.DATA_DIR)


def is_default(place: str, settings: Any) -> bool:
    if place == DATA:
        return _same(cfg.DATA_DIR, cfg.resolve_data_dir(mode=cfg.STORAGE_DOCUMENTS))
    return not _own(place, settings)


def _key(path: Any) -> str:
    return os.path.normcase(os.path.realpath(os.fspath(path)))


def _same(a: Any, b: Any) -> bool:
    return _key(a) == _key(b)


def _below(inner: Any, outer: Any) -> bool:
    return _key(inner).startswith(_key(outer).rstrip(os.sep) + os.sep)


def suggest(place: str, chosen: Any) -> Path:
    """The folder that is really used when ``chosen`` was picked: never spread files among foreign ones."""
    chosen = Path(chosen)
    if next(files_of(place, chosen), None) is not None or not _names(chosen):
        return chosen
    if place == DATA:
        inner = chosen if chosen.name.casefold() == cfg.APP_NAME.casefold() else chosen / cfg.APP_NAME
        return inner
    base = chosen if chosen.name.casefold() == cfg.APP_NAME.casefold() else chosen / cfg.APP_NAME
    return default(place, base) if place != LOGS else base / "logs"


_CLOUD = ("proton drive", "protondrive", "onedrive", "dropbox", "google drive", "googledrive", "my drive",
          "meine ablage", "icloud", "nextcloud", "owncloud", "megasync", "pcloud", "syncthing")


def in_cloud(path: Any) -> bool:
    """A folder some program uploads all the time: bad for a database that changes every minute."""
    return any(word in part for part in re.split(r"[\\/]", str(path).casefold()) for word in _CLOUD)


@dataclass
class Step:
    """Files of one place on their way from ``src`` to ``dst``."""

    place: str
    src: Path
    dst: Path
    conflict: str = ""          # one of CONFLICTS; "" = keep both sides

    def files(self) -> list[str]:
        return [] if self.conflict == ADOPT else list(files_of(self.place, self.src))


@dataclass
class Plan:
    """What :func:`make_plan` worked out: files on their way, and what the settings say afterwards."""

    steps: list[Step]
    changes: dict[str, str]                      # config.json: key -> new value
    mode: str = ""                               # new storage choice of the data folder, "" = stays
    custom: str = ""

    @property
    def restart(self) -> bool:
        return any(s.place in AFTER_RESTART for s in self.steps)

    @property
    def data(self) -> Path:
        return next((s.dst for s in self.steps if s.place == DATA), Path(cfg.DATA_DIR))

    def taken(self) -> list[str]:
        """Places where settings or caches already lie: the person has to say what counts."""
        main = {DATA: "config.json", CACHE: "steam_cache.db", PICTURES: "store_pictures.db"}
        return [s.place for s in self.steps if s.place in main and (s.dst / main[s.place]).is_file()]

    def answer(self, conflict: str) -> None:
        """ADOPT: use what lies there. REPLACE: ours counts, the other files are set aside. MERGE: both."""
        taken = self.taken()
        for step in self.steps:
            if step.place in taken or DATA in taken:
                step.conflict = conflict


def _storage_mode(folder: Path) -> tuple[str, str]:
    for mode in (cfg.STORAGE_DOCUMENTS, cfg.STORAGE_APPDATA, cfg.STORAGE_LOCAL):
        if _same(folder, cfg.resolve_data_dir(mode=mode)):
            return mode, ""
    return cfg.STORAGE_CUSTOM, str(folder)


def _data_target(target: str) -> Path:
    modes = {STANDARD: cfg.STORAGE_DOCUMENTS, APPDATA: cfg.STORAGE_APPDATA, LOCAL: cfg.STORAGE_LOCAL}
    return cfg.resolve_data_dir(mode=modes[target]) if target in modes else _checked(target)


def _checked(folder: Any) -> Path:
    checked = cfg.check_cache_dir(str(folder))
    if checked is None:
        raise MoveError(E_REFUSED, folder)
    return checked


def make_plan(targets: Mapping[str, str], settings: Any) -> Plan:
    """``targets``: place -> new folder or :data:`STANDARD`. Nothing is touched yet.

    What lies below the data folder because nobody chose a place for it goes along with the data folder.
    :class:`MoveError` when a folder cannot be used.
    """
    data = Path(os.path.realpath(_data_target(targets[DATA]))) if DATA in targets else Path(cfg.DATA_DIR)
    steps, changes = [], {}
    if not _same(data, cfg.DATA_DIR):
        steps.append(Step(DATA, Path(cfg.DATA_DIR), data))
    cache = data
    for place in PLACES[1:]:
        own, want = _own(place, settings), targets.get(place)
        if want is None:
            want = own
        standard = default(place, data, cache)
        if want and place not in targets and place not in (SAVES, SHOTS) and cfg.check_cache_dir(want) is None:
            want = ""                                         # the program does not use such a folder either
        goal = standard if not want else _checked(want) if place in targets else Path(want).expanduser()
        value = "" if _same(goal, standard) else str(goal)
        if place == CACHE:
            cache = goal
        if value != own and (place in targets or not value):
            changes[SETTING[place]] = value
        src = current(place, settings)
        if not _same(src, goal):
            steps.append(Step(place, src, goal))
            if place == PICTURES and getattr(settings, "spic_place", ""):
                changes["spic_place"] = str(goal)
    check_inside(steps)
    if not steps and not changes:
        raise MoveError(E_SAME, data)
    mode, custom = _storage_mode(data) if steps and steps[0].place == DATA else ("", "")
    return Plan(steps, changes, mode, custom)


def check_inside(steps: list[Step]) -> None:
    """Nobody can carry a box into itself."""
    trees = [s.src / d for s in steps for d in ((*_DATA_DIRS, language_files.FOLDER) if s.place == DATA else ("cover_cache", "pace_templates")
                                                if s.place == CACHE else ())]
    trees += [Path(e.path) for s in steps if s.place == SAVES for e in _names(s.src) if _SAVE_DIR.fullmatch(e.name)]
    for step in steps:
        if any(_same(step.dst, t) or _below(step.dst, t) for t in trees):
            raise MoveError(E_INSIDE, step.dst)


def measure(steps: Iterable[Step]) -> tuple[int, int]:
    """(files, bytes). Not in the window thread: a browser profile has thousands of files."""
    files = size = 0
    for step in steps:
        for rel in step.files():
            try:
                size += os.lstat(step.src / rel).st_size
                files += 1
            except OSError:
                pass
    return files, size


def free_bytes(folder: Path) -> int:
    """Room on the drive, -1 = unknown. The folder need not exist yet."""
    for place in (Path(folder), *Path(folder).parents):
        try:
            return shutil.disk_usage(place).free
        except OSError:
            continue
    return -1


# -- one file --------------------------------------------------------------------------------------
def _signature(path: Path) -> Signature:
    st = os.lstat(path)
    return st.st_size, st.st_mtime_ns


def _long(path: Any) -> str:
    """Browser profiles nest deeply; Windows needs the prefix for more than 260 characters."""
    text = os.path.abspath(os.fspath(path))
    if os.name == "nt" and len(text) > 240 and not text.startswith("\\\\"):
        return "\\\\?\\" + text
    return text


PER_FILE = 64 * 1024     # what opening, naming and deleting one file weighs in the bar, next to its bytes


@dataclass
class Progress:
    files: int = 0
    total_files: int = 0
    size: int = 0
    total_size: int = 0
    name: str = ""
    phase: str = "copy"                      # copy | finish | merge | delete
    work: int = 0                            # v2.1.3: what the bar shows: bytes copied, bytes compared and files
    total_work: int = 0

    @property
    def share(self) -> float:
        return min(1.0, self.work / self.total_work) if self.total_work else 0.0


@dataclass
class Result:
    moved: list[tuple[str, str, str]] = field(default_factory=list)     # (place, old folder, new folder)
    files: int = 0
    size: int = 0
    left: list[str] = field(default_factory=list)      # originals that could not be deleted
    both: list[str] = field(default_factory=list)      # another file of that name lay there: original kept
    replaced: list[str] = field(default_factory=list)  # folders with what lay at the new place before
    adopted: list[str] = field(default_factory=list)   # places that use what already lay there
    merged: list[str] = field(default_factory=list)    # places where both sides were put together
    lost: list[str] = field(default_factory=list)      # config keys of secrets this PC cannot open
    error: Optional[MoveError] = None


class Mover:
    """Copies the files of some steps, compares them and deletes the originals afterwards."""

    def __init__(self, steps: Iterable[Step], *, compare: str = "content", originals: str = "delete",
                 report: Optional[Callable[[Progress], None]] = None,
                 cancel: Optional[threading.Event] = None) -> None:
        self.steps = list(steps)
        self.compare = compare if compare in COMPARE else COMPARE[0]
        self.originals = originals if originals in ORIGINALS else ORIGINALS[0]
        self.cancel = cancel or threading.Event()
        self.progress = Progress()
        self._goal = 0                                        # the bar when the current file is done
        self._report = report or (lambda _p: None)
        self.done: dict[tuple[int, str], Signature] = {}      # compared: this state of the original is over there
        self.wrote: set[tuple[int, str]] = set()              # files at the new place that we made
        self.both: set[tuple[int, str]] = set()
        self.stamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        self.replaced: dict[tuple[int, str], Path] = {}
        self.merge: set[tuple[int, str]] = set()              # both sides have it: folder_merge decides
        self.made: set[tuple[int, str]] = set()               # written by folder_merge
        self.logins: set[tuple[int, str]] = set()             # browser profiles that only we have
        self.prefer = ""                                      # whose settings count when merging
        self.lost: list[str] = []
        self.blank: dict[tuple[int, str], Path] = {}          # stands for "no such file was there"

    # -- copying -----------------------------------------------------------------------------------
    def _paths(self, i: int, rel: str) -> tuple[Path, Path]:
        step = self.steps[i]
        return step.src / rel, Path(safe_store.inside(step.dst, rel))

    def _aside(self, i: int, rel: str) -> Path:
        return Path(safe_store.inside(self.steps[i].dst, os.path.join(self._aside_name(i), rel)))

    def _aside_name(self, i: int) -> str:
        return f"{folder_merge.BEFORE if self.steps[i].conflict == MERGE else REPLACED} {self.stamp}"

    def _watch(self, more: int = 0, work: int = 0) -> None:
        self.progress.size += more
        self.progress.work = min(self.progress.work + more + work, self._goal)
        self._report(self.progress)
        if self.cancel.is_set():
            raise MoveError(E_CANCEL)

    def _digest(self, path: Path) -> str:
        digest = hashlib.sha256()
        with open(_long(path), "rb") as fh:
            while block := fh.read(CHUNK):
                digest.update(block)
                self._watch(work=len(block))
        return digest.hexdigest()

    def _equal(self, a: Path, b: Path) -> bool:
        return os.stat(_long(a)).st_size == os.stat(_long(b)).st_size and self._digest(a) == self._digest(b)

    def _make_room(self, i: int, rel: str, src: Path, dst: Path) -> bool:
        """Something lies there already. False: nothing to copy (the same file, or both are kept)."""
        key = (i, rel)
        if key in self.wrote or not os.path.lexists(_long(dst)):
            return True
        if dst.is_file() and not dst.is_symlink() and self._equal(src, dst):
            self.done[key] = _signature(src)
            return False
        if self.steps[i].conflict != REPLACE:
            self.both.add(key)
            return False
        self._set_aside(i, rel)
        return True

    def _set_aside(self, i: int, rel: str) -> None:
        dst, away = self._paths(i, rel)[1], self._aside(i, rel)
        os.makedirs(_long(away.parent), exist_ok=True)
        if self.steps[i].conflict == MERGE and os.path.lexists(_long(away)):
            os.unlink(_long(dst))                             # a second try after a crash: the first one counts
        else:
            os.replace(_long(dst), _long(away))
        self.replaced[(i, rel)] = away

    def _clear(self) -> None:
        """REPLACE: settings or caches of both sides must not mix, so everything of theirs goes aside.

        And a write-ahead log without its database would be played into ours by SQLite.
        """
        for i, step in enumerate(self.steps):
            if step.conflict == ADOPT or step.place not in AFTER_RESTART:
                continue
            for rel in list(files_of(step.place, step.dst)):
                if (i, rel) not in self.wrote and (i, rel) not in self.done and \
                        (step.conflict == REPLACE or rel.endswith(".db-wal") and not _has(step.dst, rel[:-4])):
                    self._set_aside(i, rel)
            for name in ("steam_cache.db-shm", "market_history.db-shm", "store_pictures.db-shm"):
                if step.place in (CACHE, PICTURES) and (step.dst / name).is_file() and not _has(step.dst, name[:-4]):
                    try:
                        (step.dst / name).unlink()
                    except OSError:
                        pass

    def _copy(self, i: int, rel: str, final: bool) -> None:
        src, dst = self._paths(i, rel)
        self.progress.name = rel
        for attempt in range(4 if final else 1):
            try:
                before = _signature(src)
            except FileNotFoundError:
                return                                        # gone meanwhile (rotated log, old backup)
            if self.done.get((i, rel)) == before:
                return
            try:
                if not self._make_room(i, rel, src, dst):
                    return
                part = dst.with_name(dst.name + PART)
                os.makedirs(_long(dst.parent), exist_ok=True)
                digest, size = hashlib.sha256(), 0
                try:
                    with open(_long(src), "rb") as fh, open(_long(part), "wb") as out:
                        while block := fh.read(CHUNK):
                            digest.update(block)
                            out.write(block)
                            size += len(block)
                            self._watch(len(block) if attempt == 0 else 0)
                        out.flush()
                        os.fsync(out.fileno())
                    if _signature(src) != before or size != before[0]:
                        continue                              # it was written to while we read it
                    if os.stat(_long(part)).st_size != size or \
                            self.compare == "content" and self._digest(part) != digest.hexdigest():
                        raise MoveError(E_DIFFERENT, dst)
                    shutil.copystat(_long(src), _long(part))
                    os.replace(_long(part), _long(dst))
                finally:
                    try:
                        os.unlink(_long(part))
                    except OSError:
                        pass
                self.wrote.add((i, rel))
                self.done[(i, rel)] = before
                return
            except FileNotFoundError:
                if src.exists():
                    raise
                return
        raise MoveError(E_BUSY, src)

    def _all(self) -> list[tuple[int, str]]:
        return [(i, rel) for i, step in enumerate(self.steps) for rel in step.files()]

    def copy(self, final: bool = True, rounds: int = 4) -> None:
        """Bring every file over. ``final=False``: the program still runs, a busy file is left for later.

        :class:`MoveError` = not everything is over there; call :meth:`undo`.
        """
        for step in self.steps:
            if step.conflict != ADOPT and not step.src.is_dir() and any(self.steps[i] is step for i, _r in self.done):
                raise MoveError(E_READ, step.src)             # the drive was unplugged
            if not cfg._is_writable(step.dst):
                raise MoveError(E_WRITE, step.dst)
        self._drop_vanished()
        try:
            self._clear()
        except OSError as exc:                                # another program has it open
            raise MoveError(E_WRITE, exc.filename or self.steps[0].dst, str(exc)) from exc
        self.logins |= {(i, folder_merge._login(rel)) for i, rel in self.wrote if folder_merge._login(rel)}
        self.merge = {(i, rel) for i, rel in self._all()
                      if self.steps[i].conflict == MERGE and folder_merge.claims(self, i, rel)}
        open_, room = [], {}
        for i, rel in self._all():
            try:
                sig = _signature(self.steps[i].src / rel)
            except OSError:
                continue
            if self.done.get((i, rel)) != sig:
                if (i, rel) not in self.merge:
                    open_.append((i, rel, sig[0]))
                room[i] = room.get(i, 0) + sig[0]
        size = sum(room.values()) - sum(self._size(i, rel) for i, rel in self.merge)
        self.progress = Progress(total_files=len(open_), total_size=size, phase="finish" if self.done else "copy")
        passes = 2 if self.compare == "content" else 1        # every byte is written, then read again
        self.progress.total_work = size * passes + len(open_) * PER_FILE
        self._goal = 0
        self._space(room)
        for i, rel, bytes_ in open_:
            self._goal += bytes_ * passes + PER_FILE
            try:
                self._copy(i, rel, final)
            except MoveError as exc:
                if final or exc.code != E_BUSY:
                    raise
            except OSError as exc:
                if exc.errno in (errno.ENOSPC, errno.EDQUOT):
                    raise MoveError(E_SPACE, self.steps[i].dst, str(SPARE)) from exc
                if final or not self.steps[i].dst.is_dir():
                    raise MoveError(E_READ, self.steps[i].src / rel, str(exc)) from exc
                dlog_info("folders", f"later: {rel}: {exc}")
            self.progress.files += 1
            self.progress.work = self._goal                   # also when there was nothing to copy
            self._watch()
        changed = [(i, rel) for i, rel in self._all() if self._stale(i, rel)] if final else []
        if changed:                                           # written to while we were busy with the others
            if rounds <= 0:
                raise MoveError(E_BUSY, self.steps[changed[0][0]].src / changed[0][1])
            self.copy(final=True, rounds=rounds - 1)

    def _size(self, i: int, rel: str) -> int:
        try:
            return os.lstat(self.steps[i].src / rel).st_size
        except OSError:
            return 0

    def _stale(self, i: int, rel: str) -> bool:
        if (i, rel) in self.both or (i, rel) in self.merge:
            return False
        try:
            return self.done.get((i, rel)) != _signature(self.steps[i].src / rel)
        except OSError:
            return False

    def _space(self, room: Mapping[int, int]) -> None:
        drives: dict[Any, list] = {}
        for i, size in room.items():
            dst = self.steps[i].dst
            drives.setdefault(os.stat(dst).st_dev, [dst, 0])[1] += size
        for dst, size in drives.values():
            free = free_bytes(dst)
            if 0 <= free < size + SPARE:
                raise MoveError(E_SPACE, dst, str(size + SPARE - free))

    def _drop_vanished(self) -> None:
        """A file that we copied and that the program deleted meanwhile must not come back to life."""
        for i, rel in list(self.wrote):
            src, dst = self._paths(i, rel)
            if not os.path.lexists(_long(src)):
                try:
                    os.unlink(_long(dst))
                except OSError:
                    pass
                self.wrote.discard((i, rel))
                self.done.pop((i, rel), None)

    # -- afterwards --------------------------------------------------------------------------------
    def undo(self) -> None:
        """Take back what we made at the new place; what lay there before comes back."""
        for i, rel in sorted(self.wrote):
            src, dst = self._paths(i, rel)
            if not os.path.lexists(_long(src)):
                continue                                      # never delete the only copy
            try:
                os.unlink(_long(dst))
            except OSError:
                pass
        for i, rel in sorted(self.made):                      # merged files: the version from before counts again
            dst, away = self._paths(i, rel)[1], self.replaced.get((i, rel))
            if (i, rel) in self.blank:
                self.replaced.pop((i, rel), None)
                away.unlink(missing_ok=True)
                away = None
            try:
                os.replace(_long(away), _long(dst)) if away is not None else os.unlink(_long(dst))
            except OSError:
                pass
        for (i, rel), away in self.replaced.items():
            dst = self._paths(i, rel)[1]
            try:
                if not os.path.lexists(_long(dst)):
                    os.replace(_long(away), _long(dst))
            except OSError:
                pass
        for i, step in enumerate(self.steps):
            _prune([step.dst / rel for j, rel in (*self.wrote, *self.made, *self.replaced) if j == i], step.dst)
            _prune([a for (j, _r), a in (*self.replaced.items(), *self.blank.items()) if j == i], step.dst)
        self.wrote.clear()
        self.made.clear()
        self.blank.clear()
        self.replaced.clear()
        self.done.clear()

    def clean(self) -> list[str]:
        """The program uses the new place now: delete the originals. Returns what had to stay."""
        left: list[str] = []
        if self.originals == "keep":
            return left
        self.progress = Progress(total_files=len(self.done), phase="delete", total_work=len(self.done))
        for (i, rel), sig in sorted(self.done.items()):
            src, dst = self._paths(i, rel)
            self.progress.files += 1
            self.progress.work += 1
            self.progress.name = rel
            self._report(self.progress)
            try:
                if _signature(src) != sig or (i, rel) not in self.merge and not os.path.isfile(_long(dst)):
                    left.append(str(src))                     # changed since it was compared: keep it
                    continue
                os.unlink(_long(src))
            except FileNotFoundError:
                pass
            except OSError as exc:
                dlog_warn("folders", f"could not delete {src}: {exc}")
                left.append(str(src))
        for i, step in enumerate(self.steps):
            _prune([step.src / rel for j, rel in self.done if j == i], step.src)
            if step.conflict != ADOPT and not _same(step.src, step.dst):
                _drop_empty_trees(step)
        for i, step in enumerate(self.steps):                 # litter of the old program, then the empty folder
            ours = {os.path.basename(rel) for j, rel in self.done if j == i}
            for e in _names(step.src):
                litter = _LITTER.fullmatch(e.name)
                if litter and (litter[1] in ours or any(litter[1].startswith(o + ".") for o in ours)):
                    try:
                        os.unlink(e.path)
                    except OSError:
                        pass
            if not _same(step.src, step.dst) and not _below(step.dst, step.src):
                try:
                    os.rmdir(step.src)
                except OSError:
                    pass
        return left

    def result(self, left: Iterable[str] = ()) -> Result:
        size = sum(sig[0] for sig in self.done.values())
        replaced = sorted({str(self.steps[i].dst / self._aside_name(i)) for i, _rel in self.replaced})
        return Result([(s.place, str(s.src), str(s.dst)) for s in self.steps], len(self.done), size, list(left),
                      [str(self.steps[i].src / rel) for i, rel in sorted(self.both)], replaced,
                      adopted=[s.place for s in self.steps if s.conflict == ADOPT],
                      merged=[s.place for s in self.steps if s.conflict == MERGE], lost=list(self.lost))


def _drop_empty_trees(step: Step) -> None:
    """v2.1.3: a browser profile has folders that never held a file; they stayed behind as an empty skeleton."""
    if step.place == DATA:
        tops = [step.src / name for name in (*_DATA_DIRS, language_files.FOLDER)]
    elif step.place == SAVES:
        tops = [step.src / e.name for e in _names(step.src) if _SAVE_DIR.fullmatch(e.name)]
    else:
        return
    for top in tops:
        if top.is_symlink():
            continue
        for here, _dirs, _files in os.walk(_long(top), topdown=False):
            try:
                os.rmdir(here)                                # only works when nothing is in it
            except OSError:
                pass


def _prune(files: Iterable[Path], top: Path) -> None:
    """Remove folders that became empty, up to (not including) ``top``."""
    folders = set()
    for file in files:
        here = file.parent
        while _below(here, top):
            folders.add(here)
            here = here.parent
    for folder in sorted(folders, key=lambda p: len(p.parts), reverse=True):
        try:
            os.rmdir(_long(folder))
        except OSError:
            pass


# -- the switch ------------------------------------------------------------------------------------
def mover_for(plan: Plan, settings: Any, **more: Any) -> Mover:
    if any(s.conflict not in CONFLICTS for s in plan.steps if s.place in plan.taken()):
        raise ValueError("Plan.answer() first: settings or caches already lie there")
    mover = Mover(plan.steps, compare=getattr(settings, "move_compare", ""),
                  originals=getattr(settings, "move_originals", ""), **more)
    mover.prefer = str(getattr(settings, "connect_settings", "") or folder_merge.OLD)
    return mover


def finish_now(plan: Plan, mover: Mover, settings: Any, save: Callable[[Any], None]) -> Result:
    """Backups and logs: copy the rest, switch, delete the originals. The program goes on running."""
    from .debug_log import get_logger
    if plan.restart:
        raise ValueError("this move needs a restart")
    logger = get_logger()
    old = {key: getattr(settings, key) for key in plan.changes}
    with logger._lock:                                        # nobody writes to the log meanwhile
        try:
            mover.copy(final=True)
            for key, value in plan.changes.items():
                setattr(settings, key, value)
            save(settings)
        except (MoveError, OSError) as exc:
            for key, value in old.items():
                setattr(settings, key, value)
            mover.undo()
            raise exc if isinstance(exc, MoveError) else MoveError(E_WRITE, plan.data, str(exc)) from exc
        if SETTING[LOGS] in plan.changes:
            cfg.set_log_dir(plan.changes[SETTING[LOGS]])
            if logger._path is not None:
                logger._path = Path(cfg.LOG_FILE)             # the same log goes on, no new header
    return mover.result(mover.clean())


# -- across a restart ------------------------------------------------------------------------------
def _journal_file() -> Path:
    return Path(safe_store.inside(cfg.location_pointer_file().parent, JOURNAL))


def save_journal(plan: Plan, mover: Mover, settings: Any) -> None:
    """Everything the next start of the program needs to finish the move."""
    safe_store.atomic_write_json(_journal_file(), {
        "version": 1, "mode": plan.mode, "custom_dir": plan.custom, "changes": plan.changes,
        "before": {"data": str(cfg.DATA_DIR), "settings": {k: getattr(settings, k, "") for k in plan.changes}},
        "steps": [[s.place, str(s.src), str(s.dst), s.conflict] for s in plan.steps],
        "compare": mover.compare, "originals": mover.originals, "stamp": mover.stamp, "prefer": mover.prefer,
        "done": [[i, rel, *sig] for (i, rel), sig in sorted(mover.done.items())],
        "wrote": [list(k) for k in sorted(mover.wrote)],
        "replaced": [list(k) for k in sorted(mover.replaced)],
    }, keep_backup=False)


def drop_journal() -> None:
    try:
        _journal_file().unlink()
    except OSError:
        pass


def pending() -> bool:
    return _has(cfg.location_pointer_file().parent, JOURNAL)


def _read_journal() -> Optional[tuple[Plan, Mover]]:
    data = safe_store.read_json(_journal_file(), default=None, expect=dict, recover=False)
    try:
        before, changes = data["before"], {str(k): str(v) for k, v in data["changes"].items()}
        config = safe_store.read_json(cfg.CONFIG_FILE, default={}, expect=dict, recover=False) or {}
        if not _same(before["data"], cfg.DATA_DIR) or not set(changes) <= {*SETTING.values(), "spic_place"} or \
                any(str(config.get(k) or "") != str(v or "") for k, v in before["settings"].items()):
            return None                                       # the folders were changed another way by now
        steps = []
        for place, src, dst, conflict in data["steps"]:
            standard = cfg.resolve_data_dir(mode=cfg.STORAGE_DOCUMENTS)
            goal = Path(dst) if _same(dst, standard) or _below(dst, standard) else cfg.check_cache_dir(dst)
            if place not in PLACES or goal is None:
                return None
            steps.append(Step(place, Path(src), goal, conflict))
        if data["mode"] and data["mode"] not in cfg.STORAGE_MODES:
            return None
        mover = Mover(steps, compare=data["compare"], originals=data["originals"])
        mover.stamp = re.sub(r"[^\d_-]", "", str(data["stamp"])) or mover.stamp
        mover.prefer = str(data.get("prefer") or folder_merge.OLD)
        mover.done = {(int(i), str(rel)): (int(a), int(b)) for i, rel, a, b in data["done"]}
        mover.wrote = {(int(i), str(rel)) for i, rel in data["wrote"]}
        mover.replaced = {(int(i), str(rel)): mover._aside(int(i), str(rel)) for i, rel in data["replaced"]}
        return Plan(steps, changes, str(data["mode"]), str(data["custom_dir"])), mover
    except (KeyError, TypeError, ValueError, IndexError, AttributeError, OSError):
        return None


def _change_settings(data: Path, changes: Mapping[str, str]) -> None:
    if not changes:
        return
    path = Path(data) / "config.json"
    config = safe_store.read_json(path, default={}, expect=dict) or {}
    config.update(changes)
    safe_store.atomic_write_json(path, config)


def _bring_baton(old: Path, new: Path) -> None:
    """The games that run on while the program starts again; they belong to the program, not to a folder."""
    baton = "update_handoff_python.json"
    if _has(old, baton):
        source = safe_store.inside(old, baton)
        shutil.copy2(source, safe_store.inside(new, baton))
        os.unlink(source)


def resume(report: Optional[Callable[[Progress], None]] = None) -> Optional[Result]:
    """Finish a move at the start of the program, before any of its files is opened. ``None``: nothing to do."""
    if not pending():
        return None
    found = _read_journal()
    if found is None:
        drop_journal()
        return None
    plan, mover = found
    if report is not None:
        mover._report = report
    old, new = Path(cfg.DATA_DIR), plan.data
    try:
        mover.copy(final=True)
        if mover.merge:
            mover.lost = folder_merge.run(mover, mover.prefer, plan.changes)
        _change_settings(new, plan.changes)                   # in the copy when the data folder moves
        if plan.mode:
            if plan.steps[0].conflict == ADOPT:
                _bring_baton(old, new)
            cfg.save_storage_choice(plan.mode, plan.custom)   # from here on the new folder counts
    except (MoveError, OSError) as exc:
        error = exc if isinstance(exc, MoveError) else MoveError(E_WRITE, new, str(exc))
        mover.undo()
        drop_journal()
        result = mover.result()
        result.error = error
        return result
    drop_journal()
    if plan.mode:
        cfg.set_data_dir(new)
    return mover.result(mover.clean())
