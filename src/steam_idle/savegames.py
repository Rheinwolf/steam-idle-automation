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
"""
from __future__ import annotations

import json
import os
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Callable, Iterable, Optional

STEAMID64_BASE = 76561197960265728
DEFAULT_KEEP = 10
MANIFEST = "backup.json"
TAG_MANUAL = "manual"
TAG_BEFORE_RESTORE = "before-restore"
# userdata folders that are Steam's own, not a game's saves
SKIP_APPIDS = {7, 760, 241100}


@dataclass
class SaveSet:
    account: int
    appid: int
    path: Path
    files: int = 0
    size: int = 0
    modified: float = 0.0
    name: str = ""


@dataclass
class Backup:
    path: Path
    appid: int
    created: float
    files: int = 0
    size: int = 0
    tag: str = TAG_MANUAL
    name: str = ""


@dataclass
class RestoreResult:
    ok: bool
    files: int = 0
    safety_backup: Optional[Path] = None
    detail: str = ""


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
         names: Optional[Callable[[int], str]] = None) -> list[SaveSet]:
    """All cloud-save folders with at least one file; account 0 = every account."""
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
            if not entry.name.isdigit() or int(entry.name) in SKIP_APPIDS:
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


def backup(save: SaveSet, dest_root: Path, *, tag: str = TAG_MANUAL, keep: int = DEFAULT_KEEP,
           now: Optional[float] = None) -> Backup:
    """Pack ``save.path`` into ``dest_root/<appid>/<stamp>.zip``."""
    now = time.time() if now is None else now
    folder = dest_root / str(save.appid)
    folder.mkdir(parents=True, exist_ok=True)
    suffix = "" if tag == TAG_MANUAL else f"-{tag}"
    target = _unique(folder / f"{_stamp(now)}{suffix}.zip")
    files = size = 0
    tmp = target.with_suffix(".part")
    with zipfile.ZipFile(tmp, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in _iter_files(save.path):
            rel = p.relative_to(save.path).as_posix()
            zf.write(p, f"remote/{rel}")
            files += 1
            try:
                size += p.stat().st_size
            except OSError:
                pass
        zf.writestr(MANIFEST, json.dumps({
            "appid": save.appid, "name": save.name, "account": save.account, "created": now,
            "files": files, "size": size, "tag": tag, "tool": "Steam Idle Automation"}, indent=1))
    tmp.replace(target)
    if keep > 0:
        prune(dest_root, save.appid, keep)
    return Backup(target, save.appid, now, files, size, tag, save.name)


def read_backup(path: Path) -> Optional[Backup]:
    try:
        with zipfile.ZipFile(path) as zf:
            meta = json.loads(zf.read(MANIFEST).decode("utf-8"))
    except (OSError, KeyError, ValueError, zipfile.BadZipFile):
        return None
    try:
        return Backup(path, int(meta.get("appid", 0)), float(meta.get("created", 0)),
                      int(meta.get("files", 0)), int(meta.get("size", 0)),
                      str(meta.get("tag", TAG_MANUAL)), str(meta.get("name", "")))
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


def prune(dest_root: Path, appid: int, keep: int) -> list[Path]:
    """Delete manual backups of one game beyond the newest ``keep``."""
    removed: list[Path] = []
    manual = [b for b in list_backups(dest_root, appid) if b.tag == TAG_MANUAL]
    for old in manual[keep:]:
        try:
            old.path.unlink()
            removed.append(old.path)
        except OSError:
            pass
    return removed


def _safe_member(name: str) -> Optional[PurePosixPath]:
    if not name.startswith("remote/") or name.endswith("/"):
        return None
    rel = PurePosixPath(name[len("remote/"):])
    if rel.is_absolute() or ".." in rel.parts or not rel.parts or ":" in rel.parts[0]:
        return None
    return rel


def restore(item: Backup, target: Path, dest_root: Path, *, account: int = 0,
            now: Optional[float] = None) -> RestoreResult:
    """Unpack ``item`` into ``target`` (a ``.../remote`` folder) after a safety backup."""
    safety: Optional[Path] = None
    if target.is_dir() and any(_iter_files(target)):
        current = SaveSet(account, item.appid, target, name=item.name)
        try:
            safety = backup(current, dest_root, tag=TAG_BEFORE_RESTORE, keep=0, now=now).path
        except OSError as exc:
            return RestoreResult(False, detail=f"safety backup failed: {exc}")
    written = 0
    try:
        with zipfile.ZipFile(item.path) as zf:
            members = [(m, _safe_member(m.filename)) for m in zf.infolist()]
            if any(rel is None and m.filename.startswith("remote/") and not m.filename.endswith("/")
                   for m, rel in members):
                return RestoreResult(False, safety_backup=safety, detail="unsafe path in backup")
            target.mkdir(parents=True, exist_ok=True)
            for m, rel in members:
                if rel is None:
                    continue
                out = target.joinpath(*rel.parts)
                out.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(m) as src, open(out, "wb") as dst:
                    dst.write(src.read())
                ts = time.mktime(m.date_time + (0, 0, -1))
                try:
                    os.utime(out, (ts, ts))
                except (OSError, OverflowError, ValueError):
                    pass
                written += 1
    except (OSError, zipfile.BadZipFile) as exc:
        return RestoreResult(False, written, safety, str(exc))
    return RestoreResult(True, written, safety)


def target_for(steam: Path, account: int, appid: int) -> Path:
    return steam / "userdata" / str(account) / str(appid) / "remote"
