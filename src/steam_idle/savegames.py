"""Savegame manager (checklist item A): back up and restore Steam Cloud saves.

Steam keeps a local copy of every game's cloud saves in
``<Steam>/userdata/<account id>/<appid>/remote``. This module lists those folders,
packs one into a time-stamped ZIP (``<backup dir>/<appid>/<YYYYmmdd-HHMMSS>.zip``,
with a small ``backup.json`` inside) and unpacks a ZIP back into place.

Safety rules:

* A restore first backs up the current files (tag ``before-restore``), so nothing
  is lost. Files that are not in the backup are left where they are.
* ZIP entries with absolute paths or ``..`` are refused (no writing outside the folder).
* Old backups beyond ``keep`` are pruned, but never the ``before-restore`` ones.

The backup folder can live anywhere (USB stick, cloud drive), which is how saves
move to another PC: copy the folder, pick it there, restore.

v1.3.9: besides Steam's cloud folder a backup can hold the save locations the Ludusavi
manifest names (see :mod:`ludusavi`): ``files/<n>/…`` per found file/folder, each recorded in
``backup.json`` with its *portable* path (``<winAppData>/Game``), and on Windows the game's
registry keys as ``registry/<n>.reg``.

v2.5.5: the safety backup holds the registry keys as well, and only keys that the manifest gives to the
game are read or written (see :mod:`reg_saves`). Games that are not from Steam use the same backups.

v3.3.4: backups the program makes by itself (tag ``auto``, see :mod:`save_guard`) are counted apart from the manual ones.

v3.3.6: a file enters a backup only when it was read to its end, and a restore writes only after the whole backup was read
without an error. Backups that are not complete, and those of another Steam account, never push out complete ones.
"""
from __future__ import annotations

import json
import os
import shutil
import tempfile
import threading
import time
import zipfile
import zlib
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterable, Optional

from . import reg_saves

STEAMID64_BASE = 76561197960265728
DEFAULT_KEEP = 10
MANIFEST = "backup.json"
TAG_MANUAL = "manual"
TAG_AUTO = "auto"
TAG_BEFORE_RESTORE = "before-restore"
# userdata folders that are Steam's own, not a game's saves
SKIP_APPIDS = {7, 760, 241100}
SPOOL_BYTES = 32 * 1024 * 1024      # up to here a file waits in memory before it enters the ZIP
READ_TRIES, READ_PAUSE = 3, 0.3     # a file that changes while it is read is read again
# what a broken ZIP can raise while it is read
ZIP_ERRORS = (OSError, zipfile.BadZipFile, zlib.error, EOFError, RuntimeError, ValueError)

_locks: dict[int, Any] = {}
_locks_lock = threading.Lock()


def _lock_of(appid: int) -> Any:
    """One game is never packed and put back at the same time."""
    with _locks_lock:
        return _locks.setdefault(appid, threading.RLock())


@dataclass
class SaveSet:
    account: int
    appid: int
    path: Optional[Path]          # Steam's cloud folder (.../remote); None = only Ludusavi places
    files: int = 0
    size: int = 0
    modified: float = 0.0
    name: str = ""
    locations: list = field(default_factory=list)   # ludusavi.Location
    registry: list = field(default_factory=list)    # ludusavi.RegistryKey
    partial: bool = False         # the other places could not be searched this time

    @property
    def source(self) -> str:
        """"cloud", "ludusavi" or "both" – shown in the list."""
        cloud = self.path is not None
        extra = bool(self.locations or self.registry)
        return "both" if cloud and extra else ("ludusavi" if extra else "cloud")


@dataclass
class Backup:
    path: Path
    appid: int
    created: float
    files: int = 0
    size: int = 0
    tag: str = TAG_MANUAL
    name: str = ""
    locations: list = field(default_factory=list)   # [{"n", "portable", "original", "kind"}]
    registry: list = field(default_factory=list)    # [{"n", "key"}]
    has_remote: bool = True
    missed: list = field(default_factory=list)      # what could not be read while backing up
    account: int = 0
    partial: bool = False                           # made while not every place could be searched

    @property
    def whole(self) -> bool:
        return not self.missed and not self.partial

    @property
    def group(self) -> tuple[int, int, bool]:
        """Only backups of one group replace each other."""
        return self.account, self.appid, self.whole


@dataclass
class RestoreResult:
    ok: bool
    files: int = 0
    safety_backup: Optional[Path] = None
    detail: str = ""
    skipped: int = 0              # files whose place has no meaning on this PC
    registry: int = 0             # registry keys written
    registry_left: list = field(default_factory=list)     # keys that do not belong to the game (or no registry here)
    registry_failed: list = field(default_factory=list)   # keys Windows did not let us write


class TooBigError(OSError):
    """A game's saves are larger than the safety brake allows."""


def normalize_keep(value) -> int:
    try:
        n = int(str(value).strip())
    except (TypeError, ValueError):
        return DEFAULT_KEEP
    return max(0, min(n, 999))


def account_id(steam_id: str) -> int:
    """SteamID64 or bare account id -> account id (0 if unknown)."""
    text = str(steam_id or "").strip()
    if not text.isdigit():
        return 0
    n = int(text)
    return n - STEAMID64_BASE if n >= STEAMID64_BASE else n


def _iter_files(root: Path) -> Iterable[Path]:
    try:
        for p in sorted(root.rglob("*")):
            if p.is_file():
                yield p
    except OSError:
        return


def _stats(root: Path) -> tuple[int, int, float]:
    files = size = 0
    newest = 0.0
    for p in _iter_files(root):
        try:
            st = p.stat()
        except OSError:
            continue
        files += 1
        size += st.st_size
        newest = max(newest, st.st_mtime)
    return files, size, newest


def accounts(steam: Optional[Path]) -> list[int]:
    base = (steam / "userdata") if steam else None
    if base is None or not base.is_dir():
        return []
    try:
        return sorted(int(e.name) for e in base.iterdir() if e.is_dir() and e.name.isdigit() and int(e.name) > 0)
    except OSError:
        return []


def scan(steam: Optional[Path], account: int = 0,
         names: Optional[Callable[[int], str]] = None, only: Optional[set[int]] = None) -> list[SaveSet]:
    """All cloud-save folders with at least one file; account 0 = every account, ``only``: just these games."""
    result: list[SaveSet] = []
    if steam is None:
        return result
    for acc in ([account] if account else accounts(steam)):
        base = steam / "userdata" / str(acc)
        try:
            entries = list(base.iterdir())
        except OSError:
            continue
        for entry in entries:
            if not entry.name.isdigit() or int(entry.name) in SKIP_APPIDS or (only is not None and int(entry.name) not in only):
                continue
            remote = entry / "remote"
            if not remote.is_dir():
                continue
            files, size, newest = _stats(remote)
            if files == 0:
                continue
            appid = int(entry.name)
            result.append(SaveSet(acc, appid, remote, files, size, newest,
                                  names(appid) if names else f"App {appid}"))
    result.sort(key=lambda s: (s.name.lower(), s.account))
    return result


def _stamp(now: float) -> str:
    return time.strftime("%Y%m%d-%H%M%S", time.localtime(now))


def _unique(path: Path) -> Path:
    if not path.exists():
        return path
    for i in range(2, 1000):
        cand = path.with_name(f"{path.stem}-{i}{path.suffix}")
        if not cand.exists():
            return cand
    raise FileExistsError(str(path))


def merge(saves: list[SaveSet], found: Iterable, account: int = 0) -> list[SaveSet]:
    """Add the Ludusavi finds (``ludusavi.Found``) to the cloud folders, one row per game."""
    by_app: dict[int, SaveSet] = {}
    out = list(saves)
    for s in out:
        by_app.setdefault(s.appid, s)
    for f in found:
        s = by_app.get(f.appid)
        if s is None:
            s = SaveSet(account, f.appid, None, name=f.name)
            by_app[f.appid] = s
            out.append(s)
        s.locations = list(f.locations)
        s.registry = list(f.registry)
        s.files += f.files
        s.size += f.size
        s.modified = max(s.modified, f.modified)
        if (not s.name or s.name.startswith("App ")) and f.name:
            s.name = f.name
    out.sort(key=lambda s: (s.name.lower(), s.account))
    return out


def _listed(root: Path, failed: Callable[[OSError], None]) -> list[Path]:
    """Every file below ``root``; a folder that cannot be opened is told to ``failed`` instead of being left out silently."""
    return sorted(Path(base, name) for base, _dirs, names in os.walk(root, onerror=failed)
                  for name in names if os.path.isfile(os.path.join(base, name)))


def _location_files(loc, failed: Callable[[OSError], None] = lambda _exc: None) -> Iterable[tuple[Path, str]]:
    """(file, path inside files/<n>/) for one Ludusavi location."""
    root = Path(loc.path)
    if loc.kind == "file":
        if root.is_file():
            yield root, root.name
        return
    for p in _listed(root, failed):
        yield p, p.relative_to(root).as_posix()


class _Unreadable(OSError):
    """The file itself could not be read; nothing of it is in the ZIP."""


def _pack(zf: zipfile.ZipFile, path: Path, name: str) -> int:
    """Puts one file into the ZIP, all of it or nothing. Its size."""
    with tempfile.SpooledTemporaryFile(SPOOL_BYTES) as copy:
        try:
            name.encode("utf-8")
            for attempt in range(1, READ_TRIES + 1):
                before = path.stat()
                copy.seek(0)
                copy.truncate()
                with open(path, "rb") as src:
                    shutil.copyfileobj(src, copy, 1 << 20)
                after = path.stat()
                if (before.st_size, before.st_mtime_ns) == (after.st_size, after.st_mtime_ns):
                    break
                if attempt < READ_TRIES:            # the game is writing it at this moment
                    time.sleep(READ_PAUSE)
            info = zipfile.ZipInfo.from_file(path, name, strict_timestamps=False)     # a ZIP knows no date before 1980
        except (OSError, ValueError) as exc:
            raise _Unreadable(f"{path}: {exc}") from exc
        info.compress_type, info.file_size = zipfile.ZIP_DEFLATED, copy.tell()
        copy.seek(0)
        with zf.open(info, "w") as dst:
            shutil.copyfileobj(copy, dst, 1 << 20)
        return info.file_size


def _check(zf: zipfile.ZipFile) -> None:
    """Reads everything once. Raises one of ``ZIP_ERRORS`` when a byte is wrong."""
    bad = zf.testzip()
    if bad is not None:
        raise zipfile.BadZipFile(f"damaged: {bad}")


def backup(save: SaveSet, dest_root: Path, *, tag: str = TAG_MANUAL, keep: int = DEFAULT_KEEP,
           now: Optional[float] = None, max_files: int = 0, max_bytes: int = 0,
           registry: bool = True, max_reg_bytes: int = 0) -> Backup:
    """Pack ``save.path`` (+ its Ludusavi places) into ``dest_root/<appid>/<stamp>.zip``.

    What cannot be read is named in ``missed``; a safety backup must be whole, there it raises."""
    with _lock_of(save.appid):
        return _backup(save, dest_root, tag, keep, now, max_files, max_bytes, registry, max_reg_bytes)


def _backup(save: SaveSet, dest_root: Path, tag: str, keep: int, now: Optional[float], max_files: int, max_bytes: int,
            registry: bool, max_reg_bytes: int) -> Backup:
    now = time.time() if now is None else now
    if max_files and save.files > max_files:
        raise TooBigError(f"{save.files} files > {max_files}")
    if max_bytes and save.size > max_bytes:
        raise TooBigError(f"{save.size} bytes > {max_bytes}")
    reg_size = sum(key.size for key in save.registry) if registry else 0
    if max_reg_bytes and reg_size > max_reg_bytes:
        raise TooBigError(f"registry: {reg_size} bytes > {max_reg_bytes}")
    strict, missed = tag == TAG_BEFORE_RESTORE, []

    def failed(exc: OSError) -> None:
        if strict:
            raise exc
        if not isinstance(exc, FileNotFoundError):  # deleted since it was found: nothing is missing
            missed.append(str(exc))

    folder = dest_root / str(save.appid)
    folder.mkdir(parents=True, exist_ok=True)
    suffix = "" if tag == TAG_MANUAL else f"-{tag}"
    target = _unique(folder / f"{_stamp(now)}{suffix}.zip")
    files = size = 0
    locations: list[dict] = []
    reg_meta: list[dict] = []
    tmp = target.with_suffix(".part")
    try:
        with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            if save.path is not None:
                for p in _listed(save.path, failed):
                    try:
                        size += _pack(zf, p, f"remote/{p.relative_to(save.path).as_posix()}")
                    except _Unreadable:
                        if strict or p.exists():
                            raise
                        continue                    # deleted since the folder was listed
                    files += 1
            for n, loc in enumerate(save.locations):
                count = 0
                for p, rel in _location_files(loc, failed):
                    try:
                        size += _pack(zf, p, f"files/{n}/{rel}")
                    except _Unreadable as exc:
                        if strict or p.exists():
                            failed(exc)
                        continue
                    count += 1
                    files += 1
                locations.append({"n": n, "portable": loc.portable, "original": loc.path,
                                  "kind": loc.kind, "files": count})
            if registry and save.registry:
                reg = reg_saves.registry()
                for n, key in enumerate(save.registry if reg is not None else ()):
                    try:
                        parts = reg_saves.sections(reg, key)
                    except OSError as exc:
                        if strict:
                            raise
                        missed.append(f"{key.key}: {exc}")
                        continue
                    zf.writestr(f"registry/{n}.reg", reg_saves.to_reg(parts))
                    reg_meta.append({"n": n, "key": key.key, "values": sum(len(v) for _k, v in parts)})
            if not (files or reg_meta or strict):
                raise OSError(missed[0] if missed else "the files are gone")
            meta = {"appid": save.appid, "name": save.name, "account": save.account, "created": now,
                    "files": files, "size": size, "tag": tag, "tool": "Steam Idle Automation",
                    "remote": save.path is not None}
            if locations:
                meta["locations"] = locations
            if reg_meta:
                meta["registry"] = reg_meta
            if missed:
                meta["missed"] = missed[:20]
            if save.partial:
                meta["partial"] = True
            zf.writestr(MANIFEST, json.dumps(meta, indent=1, sort_keys=True))
        with open(tmp, "rb+") as done:              # really on the disk before an older one may go
            os.fsync(done.fileno())
        with zipfile.ZipFile(tmp) as zf:
            _check(zf)
        tmp.replace(target)
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    if keep > 0:
        prune(dest_root, save.appid, keep, TAG_AUTO if tag == TAG_AUTO else TAG_MANUAL, made=target)
    return Backup(target, save.appid, now, files, size, tag, save.name, locations, reg_meta,
                  save.path is not None, missed, save.account, save.partial)


def _crc(path: Path) -> int:
    crc = 0
    with open(path, "rb") as f:
        while part := f.read(1 << 20):
            crc = zlib.crc32(part, crc)
    return crc


def _counted(places: Iterable[tuple[int, str]]) -> dict[int, tuple[str, int]]:
    """Two places can have the same portable path (a game in two Steam libraries), so the how-manieth it is belongs to it."""
    seen: dict[str, int] = {}
    out = {}
    for n, portable in places:
        seen[portable] = seen.get(portable, 0) + 1
        out[n] = portable, seen[portable]
    return out


def same_as(save: SaveSet, old: Backup, *, registry: bool = True) -> bool:
    """Does ``old`` hold exactly what is on the disk now? Compares contents, so a new date alone is no change.

    What cannot be read counts as a change: the backup itself then says what is wrong."""
    places = _counted((_loc_n(loc), str(loc.get("portable", ""))) for loc in old.locations)
    keys = {_loc_n(key): str(key.get("key", "")) for key in old.registry}
    stored: dict[tuple[Any, str], tuple[int, int]] = {}
    texts: dict[str, bytes] = {}
    try:
        with zipfile.ZipFile(old.path) as zf:
            for info in zf.infolist():
                head, _, rest = info.filename.partition("/")
                if head == "remote":
                    stored["remote", rest] = info.file_size, info.CRC
                elif head == "files":
                    n, _, rel = rest.partition("/")
                    stored[places.get(int(n), n), rel] = info.file_size, info.CRC
                elif head == "registry":
                    texts[keys.get(int(rest.partition(".")[0]), rest)] = zf.read(info)
        now: dict[tuple[Any, str], Path] = {}
        if save.path is not None:
            now.update((("remote", p.relative_to(save.path).as_posix()), p) for p in _iter_files(save.path))
        here = _counted((n, loc.portable) for n, loc in enumerate(save.locations))
        for n, loc in enumerate(save.locations):
            now.update(((here[n], rel), p) for p, rel in _location_files(loc))
        if now.keys() != stored.keys() or any(p.stat().st_size != stored[k][0] for k, p in now.items()):
            return False
        reg = reg_saves.registry() if registry else None
        if reg is not None:
            if {key.key for key in save.registry} != texts.keys():
                return False
            for key in save.registry:
                if reg_saves.to_reg(reg_saves.sections(reg, key)) != texts[key.key]:
                    return False
        return all(_crc(p) == stored[k][1] for k, p in now.items())
    except ZIP_ERRORS:
        return False


def read_backup(path: Path) -> Optional[Backup]:
    try:
        with zipfile.ZipFile(path) as zf:
            meta = json.loads(zf.read(MANIFEST).decode("utf-8"))
    except (KeyError, *ZIP_ERRORS):
        return None
    if not isinstance(meta, dict):
        return None
    missed = meta.get("missed")
    try:
        locs = [x for x in (meta.get("locations") or []) if isinstance(x, dict)]
        regs = [x for x in (meta.get("registry") or []) if isinstance(x, dict)]
        return Backup(path, int(meta.get("appid", 0)), float(meta.get("created", 0)),
                      int(meta.get("files", 0)), int(meta.get("size", 0)),
                      str(meta.get("tag", TAG_MANUAL)), str(meta.get("name", "")),
                      locs, regs, bool(meta.get("remote", True)), [str(x) for x in missed] if isinstance(missed, list) else [],
                      int(meta.get("account") or 0), bool(meta.get("partial", False)))
    except (TypeError, ValueError):
        return None


def list_backups(dest_root: Path, appid: int = 0) -> list[Backup]:
    """Backups newest first; appid 0 = all games."""
    found: list[Backup] = []
    if not dest_root.is_dir():
        return found
    folders = [dest_root / str(appid)] if appid else [d for d in dest_root.iterdir() if d.is_dir()]
    for folder in folders:
        if not folder.is_dir():
            continue
        for p in folder.glob("*.zip"):
            b = read_backup(p)
            if b is not None:
                found.append(b)
    found.sort(key=lambda b: b.created, reverse=True)
    return found


def prune(dest_root: Path, appid: int, keep: int, tag: str = TAG_MANUAL, made: Optional[Path] = None) -> list[Path]:
    """Delete backups of one game and one kind beyond the newest ``keep``, counted apart for every Steam account and for those
    that are not complete. ``made`` is the one just written: it stays even if the clock of the PC went back."""
    removed: list[Path] = []
    seen: dict[tuple, int] = {}
    for old in sorted((b for b in list_backups(dest_root, appid) if b.tag == tag), key=lambda b: (b.path == made, b.created), reverse=True):
        seen[old.group] = seen.get(old.group, 0) + 1
        if seen[old.group] <= keep:
            continue
        try:
            old.path.unlink()
            removed.append(old.path)
        except OSError:
            pass
    return removed


def _safe_rel(name: str, prefix: str) -> Optional[PurePosixPath]:
    if not name.startswith(prefix) or name.endswith("/"):
        return None
    rel = PurePosixPath(name[len(prefix):])
    if rel.is_absolute() or ".." in rel.parts or not rel.parts or ":" in rel.parts[0] or "\\" in name:
        return None
    return rel


def _loc_n(loc: dict) -> int:
    try:
        return int(loc.get("n", -1))
    except (TypeError, ValueError):
        return -1


def _safe_member(name: str) -> Optional[PurePosixPath]:
    return _safe_rel(name, "remote/")


def _unpack(zf: zipfile.ZipFile, m: zipfile.ZipInfo, out: Path, n: int) -> tuple[Path, Path]:
    """Writes one file next to its place: (that file, its place). The one that is there stays untouched until then."""
    out = Path(os.path.realpath(out))               # a link stays a link
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(f".sia-{os.getpid()}-{n}.part")
    try:
        with zf.open(m) as src, open(tmp, "wb") as dst:
            shutil.copyfileobj(src, dst, 1 << 20)
        try:
            if out.exists():
                shutil.copymode(out, tmp)
            ts = time.mktime(m.date_time + (0, 0, -1))
            os.utime(tmp, (ts, ts))
        except (OSError, OverflowError, ValueError):
            pass
    except BaseException:
        _remove(tmp)
        raise
    return tmp, out


def _remove(path: Path) -> None:
    try:
        path.unlink()
    except OSError:
        pass


def _own_places(item: Backup, places: dict[int, Optional[Path]]) -> None:
    """Two recorded places can lead to the same folder here (a game in two Steam libraries). Then each goes back to where it came
    from; what has no place of its own is left out, because an old copy would overwrite the real one."""
    groups: dict[str, list[tuple[bool, int, Path]]] = {}
    for loc in item.locations:
        n = _loc_n(loc)
        place = places.get(n)
        if place is None:
            continue
        original = str(loc.get("original") or "")
        known = os.path.isabs(original) and os.path.exists(original)
        groups.setdefault(os.path.normcase(place), []).append((not known, n, Path(original) if known else place))
    for group in groups.values():
        if len(group) < 2:
            continue
        used: set[str] = set()
        for _unknown, n, place in sorted(group, key=lambda x: x[:2]):
            key = os.path.normcase(place)
            places[n] = None if key in used else place
            used.add(key)


def registry_plan(item: Backup, rules: Iterable[reg_saves.Rule]) -> reg_saves.Plan:
    """Which registry keys of a backup may be written. Raises one of ``ZIP_ERRORS`` or ``BadFile``."""
    with zipfile.ZipFile(item.path) as zf:
        return reg_saves.plan([zf.read(n) for n in sorted(zf.namelist())
                               if n.startswith("registry/") and n.endswith(".reg")], rules)


def restore(item: Backup, target: Optional[Path], dest_root: Path, *, account: int = 0,
            now: Optional[float] = None, resolve: Optional[Callable[[dict], Optional[Path]]] = None,
            registry: bool = True, rules: Iterable[reg_saves.Rule] = (),
            registry_mode: str = reg_saves.MODE_MERGE) -> RestoreResult:
    """Unpack ``item`` after a safety backup of everything it will overwrite.

    ``target`` is the ``.../remote`` folder for Steam's cloud files. ``resolve`` turns one
    recorded Ludusavi location (``{"portable", "original", "kind"}``) into its place on this PC;
    without it the original path is used. Locations it cannot place are skipped and counted.
    ``rules`` name the registry keys of the game; keys outside of them stay untouched. Nothing at all is
    written while a file of the backup is broken or the safety backup is not complete.
    """
    with _lock_of(item.appid):
        return _restore(item, target, dest_root, account, now, resolve, registry, list(rules), registry_mode)


def _restore(item: Backup, target: Optional[Path], dest_root: Path, account: int, now: Optional[float],
             resolve: Optional[Callable[[dict], Optional[Path]]], registry: bool, rules: list[reg_saves.Rule],
             registry_mode: str) -> RestoreResult:
    try:
        with zipfile.ZipFile(item.path) as zf:
            for name in zf.namelist():
                head = name.partition("/")[0] + "/"
                if not name.endswith("/") and head in ("remote/", "files/", "registry/") and _safe_rel(name, head) is None:
                    return RestoreResult(False, detail="unsafe path in backup")
            _check(zf)
    except ZIP_ERRORS as exc:
        return RestoreResult(False, detail=str(exc))
    reg = reg_saves.registry() if registry and item.registry else None
    todo = reg_saves.Plan()
    if registry and item.registry:
        try:
            todo = registry_plan(item, rules)
        except (*ZIP_ERRORS, reg_saves.BadFile) as exc:
            return RestoreResult(False, detail=f"registry: {exc}")
        if reg is None:
            todo = reg_saves.Plan(refused=[*todo.refused, *(key for key, _values in todo.parts)])
    places: dict[int, Optional[Path]] = {}
    for loc in item.locations:
        n = _loc_n(loc)
        if n < 0:
            continue
        place = resolve(loc) if resolve else None
        if place is None and not resolve:
            orig = str(loc.get("original") or "")
            place = Path(orig) if orig and os.path.isabs(orig) else None
        places[n] = place
    _own_places(item, places)
    safety: Optional[Path] = None
    current = SaveSet(account, item.appid, target if (target is not None and target.is_dir()
                                                      and any(_iter_files(target))) else None, name=item.name)
    from .ludusavi import Location
    for loc in item.locations:
        place = places.get(_loc_n(loc))
        if place is not None and place.exists():
            current.locations.append(Location(str(place), str(loc.get("portable") or ""),
                                              "dir" if place.is_dir() else "file"))
    if reg is not None and todo.parts:
        current.registry = reg_saves.find(rules, reg)
    if current.path is not None or current.locations or current.registry:
        try:
            safety = backup(current, dest_root, tag=TAG_BEFORE_RESTORE, keep=0, now=now).path
        except ZIP_ERRORS as exc:
            return RestoreResult(False, detail=f"safety backup failed: {exc}")
    written = skipped = 0
    ready: list[tuple[Path, Path]] = []             # everything is written next to its place first, so a full disk changes nothing
    try:
        with zipfile.ZipFile(item.path) as zf:
            for m in zf.infolist():
                name, out = m.filename, None
                if name.endswith("/"):
                    continue
                if name.startswith("remote/"):
                    if target is not None:
                        out = target.joinpath(*_safe_rel(name, "remote/").parts)
                elif name.startswith("files/"):
                    rel = _safe_rel(name, "files/")
                    if len(rel.parts) < 2 or not rel.parts[0].isdigit():
                        continue
                    n = int(rel.parts[0])
                    place = places.get(n)
                    if place is not None:
                        kind = next((str(l.get("kind")) for l in item.locations if str(l.get("n")) == str(n)), "dir")
                        out = place if kind == "file" else place.joinpath(*rel.parts[1:])
                else:
                    continue
                if out is None:
                    skipped += 1
                    continue
                ready.append(_unpack(zf, m, out, len(ready)))
        while ready:
            os.replace(*ready[0])
            ready.pop(0)
            written += 1
    except ZIP_ERRORS as exc:
        return RestoreResult(False, written, safety, str(exc), skipped)
    finally:
        for tmp, _out in ready:
            _remove(tmp)
    done = reg_saves.apply(todo, rules, reg, registry_mode) if reg is not None else reg_saves.Outcome()
    ok = bool(written or done.written or not done.problems)
    return RestoreResult(ok, written, safety, "; ".join(done.problems) if not ok else "", skipped, done.written,
                         todo.refused, done.problems)


def target_for(steam: Path, account: int, appid: int) -> Path:
    return steam / "userdata" / str(account) / str(appid) / "remote"
