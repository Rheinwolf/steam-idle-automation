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
"""
from __future__ import annotations

import json
import os
import time
import zipfile
import zlib
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Callable, Iterable, Optional

from . import reg_saves

STEAMID64_BASE = 76561197960265728
DEFAULT_KEEP = 10
MANIFEST = "backup.json"
TAG_MANUAL = "manual"
TAG_AUTO = "auto"
TAG_BEFORE_RESTORE = "before-restore"
# userdata folders that are Steam's own, not a game's saves
SKIP_APPIDS = {7, 760, 241100}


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
    return path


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


def _location_files(loc) -> Iterable[tuple[Path, str]]:
    """(file, path inside files/<n>/) for one Ludusavi location."""
    root = Path(loc.path)
    if loc.kind == "file":
        if root.is_file():
            yield root, root.name
        return
    for p in _iter_files(root):
        yield p, p.relative_to(root).as_posix()


def backup(save: SaveSet, dest_root: Path, *, tag: str = TAG_MANUAL, keep: int = DEFAULT_KEEP,
           now: Optional[float] = None, max_files: int = 0, max_bytes: int = 0,
           registry: bool = True, max_reg_bytes: int = 0) -> Backup:
    """Pack ``save.path`` (+ its Ludusavi places) into ``dest_root/<appid>/<stamp>.zip``.

    What cannot be read is named in ``missed``; a safety backup must be whole, there it raises."""
    now = time.time() if now is None else now
    if max_files and save.files > max_files:
        raise TooBigError(f"{save.files} files > {max_files}")
    if max_bytes and save.size > max_bytes:
        raise TooBigError(f"{save.size} bytes > {max_bytes}")
    reg_size = sum(key.size for key in save.registry) if registry else 0
    if max_reg_bytes and reg_size > max_reg_bytes:
        raise TooBigError(f"registry: {reg_size} bytes > {max_reg_bytes}")
    strict, missed = tag == TAG_BEFORE_RESTORE, []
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
                for p in _iter_files(save.path):
                    rel = p.relative_to(save.path).as_posix()
                    zf.write(p, f"remote/{rel}")
                    files += 1
                    try:
                        size += p.stat().st_size
                    except OSError:
                        pass
            for n, loc in enumerate(save.locations):
                count = 0
                for p, rel in _location_files(loc):
                    try:
                        zf.write(p, f"files/{n}/{rel}")
                    except OSError as exc:
                        if strict:
                            raise
                        missed.append(f"{p}: {exc}")
                        continue
                    count += 1
                    files += 1
                    try:
                        size += p.stat().st_size
                    except OSError:
                        pass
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
            meta = {"appid": save.appid, "name": save.name, "account": save.account, "created": now,
                    "files": files, "size": size, "tag": tag, "tool": "Steam Idle Automation",
                    "remote": save.path is not None}
            if locations:
                meta["locations"] = locations
            if reg_meta:
                meta["registry"] = reg_meta
            zf.writestr(MANIFEST, json.dumps(meta, indent=1, sort_keys=True))
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    tmp.replace(target)
    if keep > 0:
        prune(dest_root, save.appid, keep, TAG_AUTO if tag == TAG_AUTO else TAG_MANUAL)
    return Backup(target, save.appid, now, files, size, tag, save.name, locations, reg_meta,
                  save.path is not None, missed)


def _crc(path: Path) -> int:
    crc = 0
    with open(path, "rb") as f:
        while part := f.read(1 << 20):
            crc = zlib.crc32(part, crc)
    return crc


def same_as(save: SaveSet, old: Backup, *, registry: bool = True) -> bool:
    """Does ``old`` hold exactly what is on the disk now? Compares contents, so a new date alone is no change.

    What cannot be read counts as a change: the backup itself then says what is wrong."""
    portable = {_loc_n(loc): str(loc.get("portable", "")) for loc in old.locations}
    keys = {_loc_n(key): str(key.get("key", "")) for key in old.registry}
    stored: dict[tuple[str, str], tuple[int, int]] = {}
    texts: dict[str, bytes] = {}
    try:
        with zipfile.ZipFile(old.path) as zf:
            for info in zf.infolist():
                head, _, rest = info.filename.partition("/")
                if head == "remote":
                    stored["remote", rest] = info.file_size, info.CRC
                elif head == "files":
                    n, _, rel = rest.partition("/")
                    stored[portable.get(int(n), n), rel] = info.file_size, info.CRC
                elif head == "registry":
                    texts[keys.get(int(rest.partition(".")[0]), rest)] = zf.read(info)
        now: dict[tuple[str, str], Path] = {}
        if save.path is not None:
            now.update((("remote", p.relative_to(save.path).as_posix()), p) for p in _iter_files(save.path))
        for loc in save.locations:
            now.update(((loc.portable, rel), p) for p, rel in _location_files(loc))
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
    except (OSError, ValueError, zipfile.BadZipFile):
        return False


def read_backup(path: Path) -> Optional[Backup]:
    try:
        with zipfile.ZipFile(path) as zf:
            meta = json.loads(zf.read(MANIFEST).decode("utf-8"))
    except (OSError, KeyError, ValueError, zipfile.BadZipFile):
        return None
    try:
        locs = [x for x in (meta.get("locations") or []) if isinstance(x, dict)]
        regs = [x for x in (meta.get("registry") or []) if isinstance(x, dict)]
        return Backup(path, int(meta.get("appid", 0)), float(meta.get("created", 0)),
                      int(meta.get("files", 0)), int(meta.get("size", 0)),
                      str(meta.get("tag", TAG_MANUAL)), str(meta.get("name", "")),
                      locs, regs, bool(meta.get("remote", True)))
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


def prune(dest_root: Path, appid: int, keep: int, tag: str = TAG_MANUAL) -> list[Path]:
    """Delete backups of one game and one kind beyond the newest ``keep``."""
    removed: list[Path] = []
    kind = [b for b in list_backups(dest_root, appid) if b.tag == tag]
    for old in kind[keep:]:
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


def _extract(zf: zipfile.ZipFile, m: zipfile.ZipInfo, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with zf.open(m) as src, open(out, "wb") as dst:
        dst.write(src.read())
    ts = time.mktime(m.date_time + (0, 0, -1))
    try:
        os.utime(out, (ts, ts))
    except (OSError, OverflowError, ValueError):
        pass


def registry_plan(item: Backup, rules: Iterable[reg_saves.Rule]) -> reg_saves.Plan:
    """Which registry keys of a backup may be written. Raises ``OSError``, ``BadZipFile`` or ``BadFile``."""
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
    rules = list(rules)
    reg = reg_saves.registry() if registry and item.registry else None
    todo = reg_saves.Plan()
    if registry and item.registry:
        try:
            todo = registry_plan(item, rules)
        except (OSError, zipfile.BadZipFile, reg_saves.BadFile) as exc:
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
        except OSError as exc:
            return RestoreResult(False, detail=f"safety backup failed: {exc}")
    written = skipped = 0
    try:
        with zipfile.ZipFile(item.path) as zf:
            infos = zf.infolist()
            for m in infos:
                name = m.filename
                if name.endswith("/") or name == MANIFEST:
                    continue
                ok = (_safe_rel(name, "remote/") if name.startswith("remote/") else
                      _safe_rel(name, "files/") if name.startswith("files/") else
                      _safe_rel(name, "registry/") if name.startswith("registry/") else True)
                if ok is None:
                    return RestoreResult(False, safety_backup=safety, detail="unsafe path in backup")
            for m in infos:
                name = m.filename
                if name.endswith("/"):
                    continue
                if name.startswith("remote/"):
                    if target is None:
                        skipped += 1
                        continue
                    rel = _safe_rel(name, "remote/")
                    target.mkdir(parents=True, exist_ok=True)
                    _extract(zf, m, target.joinpath(*rel.parts))
                    written += 1
                elif name.startswith("files/"):
                    rel = _safe_rel(name, "files/")
                    if len(rel.parts) < 2 or not rel.parts[0].isdigit():
                        continue
                    n = int(rel.parts[0])
                    place = places.get(n)
                    if place is None:
                        skipped += 1
                        continue
                    kind = next((str(l.get("kind")) for l in item.locations
                                 if str(l.get("n")) == str(n)), "dir")
                    out = place if kind == "file" else place.joinpath(*rel.parts[1:])
                    _extract(zf, m, out)
                    written += 1
    except (OSError, zipfile.BadZipFile) as exc:
        return RestoreResult(False, written, safety, str(exc), skipped)
    done = reg_saves.apply(todo, rules, reg, registry_mode) if reg is not None else reg_saves.Outcome()
    ok = bool(written or done.written or not done.problems)
    return RestoreResult(ok, written, safety, "; ".join(done.problems) if not ok else "", skipped, done.written,
                         todo.refused, done.problems)


def target_for(steam: Path, account: int, appid: int) -> Path:
    return steam / "userdata" / str(account) / str(appid) / "remote"
