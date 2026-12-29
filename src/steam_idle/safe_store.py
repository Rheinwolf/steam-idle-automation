"""Crash-safe, merge-aware JSON storage for every file in the data folder.

Several windows, the server mode and an installed Flutter program (until v2.2.8) may read and write
the SAME files (``config.json``, ``done.json`` …) at the same time. This module makes those writes safe:

* **Atomic replace** – data is written to a uniquely named temporary file in the same folder
  (``<name>.<pid>.<random>.tmp``), flushed to disk (``fsync``), read back and validated, and only
  then swapped over the real file with ``os.replace``. A crash, power cut or full disk can leave a
  stray ``.tmp`` file behind, never a half-written ``config.json``.
* **One rolling backup** – before replacing, the previous file is copied to ``<name>.bak`` – but
  only if it is itself valid, so a damaged file never overwrites the last good backup. There is
  exactly one ``.bak`` per file: nothing grows without limit.
* **Recovery on load** – an empty or damaged file is kept as ``<name>.corrupt`` (for inspection)
  and the ``.bak`` copy is used instead. A file that is only in use (virus scanner, cloud sync) is
  not damaged: it is read again after a moment, and never overwritten while it cannot be read.
* **Cross-process lock** – ``<name>.lock`` is created exclusively (works the same on Windows,
  Linux and macOS, and in the Flutter program). A lock older than :data:`LOCK_STALE_SECONDS` is treated as
  left over from a crash and taken over.
* **Three-way merge** – each process remembers the values it last loaded/saved (the *baseline*).
  On save, a key this process did not change keeps whatever is on disk now, so a setting changed
  in another window (or with the phone remote) is not overwritten by stale values.
  If both changed the same key, the later save wins (documented, deterministic).

The merge rules are pinned by ``tests/fixtures/shared/merge_cases.json``, which the tests run.
"""

from __future__ import annotations

import json
import os
import secrets
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from .readable_json import dumps_readable

LOCK_SUFFIX = ".lock"
BACKUP_SUFFIX = ".bak"
CORRUPT_SUFFIX = ".corrupt"
TMP_SUFFIX = ".tmp"
LOCK_STALE_SECONDS = 30.0
LOCK_WAIT_SECONDS = 5.0
REPLACE_RETRIES = 8
READ_RETRIES = 6                # about 1.5 s; a virus scanner lets go of a file much sooner

STATUS_OK = "ok"
STATUS_MISSING = "missing"
STATUS_RECOVERED = "recovered"
STATUS_CORRUPT = "corrupt"
STATUS_LOCKED = "locked"        # there, but another program did not let us read it

_baselines: dict[str, Any] = {}
_baseline_lock = threading.Lock()
_thread_locks: dict[str, threading.RLock] = {}
_last_status: dict[str, str] = {}
_lock_depth: dict[str, int] = {}
_lock_owned: dict[str, bool] = {}


class StoreError(OSError):
    """A save could not be completed. The previous file is still intact."""


def _log(level: str, message: str) -> None:
    try:
        from . import debug_log
        {"warn": debug_log.dlog_warn, "error": debug_log.dlog_error}.get(level, debug_log.dlog_info)("store", message)
    except Exception:  # noqa: BLE001 - logging must never break saving
        pass


def inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path; refused if ``..`` or a link leads out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(os.path.join(base, "")):      # the whole drive ("E:\\") already ends with its separator
        raise OSError(f"{name!r} leads out of {base}")
    return full


def _key(path: Path) -> str:
    try:
        return str(Path(path).resolve())
    except OSError:
        return str(Path(path).absolute())


# ----------------------------------------------------------------------------- equality / merge

def values_equal(a: Any, b: Any) -> bool:
    """JSON-value equality where 1 == 1.0 (the Flutter program wrote numbers differently)."""
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return float(a) == float(b)
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(values_equal(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(values_equal(x, y) for x, y in zip(a, b))
    return a == b


def merge_dict(base: Optional[dict], ours: dict, disk: Optional[dict]) -> dict:
    """Three-way merge of a settings object.

    * keys only on disk are kept (unknown keys of the other app survive);
    * a key we did not change since ``base`` keeps the disk value (the other side may have changed it);
    * a key we changed (or one we never had a baseline for) gets our value.
    """
    merged = dict(disk or {})
    base = base or {}
    for key, value in ours.items():
        if key in base and key in merged and values_equal(base[key], value):
            continue  # untouched here -> keep what is on disk now
        merged[key] = value
    return merged


def merge_id_set(base: Optional[Iterable[int]], ours: Iterable[int], disk: Optional[Iterable[int]]) -> list[int]:
    """Three-way merge of an ID list (done lists): our additions and removals on top of the disk state."""
    ours_set = {int(x) for x in ours}
    if base is None:
        return sorted(ours_set)
    base_set = {int(x) for x in base}
    disk_set = {int(x) for x in (disk or [])}
    added = ours_set - base_set
    removed = base_set - ours_set
    return sorted((disk_set | added) - removed)


# ----------------------------------------------------------------------------- baselines

def remember(path: Path, data: Any) -> None:
    """Record what this process believes is stored in ``path`` (after load or save)."""
    snapshot = json.loads(json.dumps(data))  # deep copy, JSON types only
    with _baseline_lock:
        _baselines[_key(path)] = snapshot


def baseline(path: Path) -> Any:
    with _baseline_lock:
        value = _baselines.get(_key(path))
    return None if value is None else json.loads(json.dumps(value))


def forget(path: Path) -> None:
    with _baseline_lock:
        _baselines.pop(_key(path), None)


def not_from_backup(path: Path) -> None:
    """Raises ``OSError`` when :func:`read_json` could not read ``path`` itself because another program holds it. What came back is the older
    backup then, and mixed with it and written it would replace what another PC has added since. The caller keeps its part and tries again."""
    if last_status(path) == STATUS_LOCKED:
        raise OSError("in use")


def last_status(path: Path) -> str:
    """Result of the last :func:`read_json` for ``path`` (``ok``/``missing``/``recovered``/``corrupt``/``locked``)."""
    return _last_status.get(_key(path), STATUS_MISSING)


# ----------------------------------------------------------------------------- lock

class FileLock:
    """Exclusive ``<file>.lock`` that every program uses. Re-entrant within one process."""

    def __init__(self, path: Path, wait: float = LOCK_WAIT_SECONDS, stale: float = LOCK_STALE_SECONDS):
        self.target = Path(path)
        self.lock_path = self.target.with_name(self.target.name + LOCK_SUFFIX)
        self.wait = wait
        self.stale = stale
        self._k = _key(self.target)
        with _baseline_lock:
            self._rlock = _thread_locks.setdefault(self._k, threading.RLock())

    def __enter__(self) -> "FileLock":
        self._rlock.acquire()
        depth = _lock_depth.get(self._k, 0)
        _lock_depth[self._k] = depth + 1
        if depth:
            return self  # already held by this thread
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        deadline = time.monotonic() + self.wait
        delay = 0.02
        while True:
            try:
                fd = os.open(str(self.lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                with os.fdopen(fd, "w", encoding="ascii") as fh:
                    fh.write(f"python {os.getpid()} {time.time():.3f}\n")
                _lock_owned[self._k] = True
                return self
            except FileExistsError:
                try:
                    age = time.time() - self.lock_path.stat().st_mtime
                    if age > self.stale:
                        _log("warn", f"Taking over stale lock {self.lock_path.name} ({age:.0f} s old)")
                        self.lock_path.unlink()
                        continue
                except FileNotFoundError:
                    continue
                except OSError:
                    pass
            except OSError as exc:  # read-only folder etc. -> work without the lock, but say so
                _log("warn", f"Could not create lock {self.lock_path.name}: {exc.__class__.__name__}")
                _lock_owned[self._k] = False
                return self
            if time.monotonic() >= deadline:
                _log("warn", f"Lock {self.lock_path.name} still held after {self.wait:.0f} s; saving anyway")
                _lock_owned[self._k] = False
                return self
            time.sleep(delay)
            delay = min(delay * 2, 0.25)

    def __exit__(self, *exc) -> None:
        try:
            depth = _lock_depth.get(self._k, 1) - 1
            _lock_depth[self._k] = depth
            if depth == 0 and _lock_owned.pop(self._k, False):
                try:
                    self.lock_path.unlink()
                except FileNotFoundError:
                    pass
                except OSError as err:
                    _log("warn", f"Could not remove lock {self.lock_path.name}: {err.__class__.__name__}")
        finally:
            self._rlock.release()


# ----------------------------------------------------------------------------- write

def _replace_with_retry(src: Path, dst: Path) -> None:
    """``os.replace`` with short retries: on Windows a virus scanner or cloud-sync client
    (OneDrive, Proton Drive …) can hold the target open for a moment."""
    delay = 0.05
    for attempt in range(REPLACE_RETRIES):
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            if attempt == REPLACE_RETRIES - 1:
                raise
            time.sleep(delay)
            delay = min(delay * 2, 1.0)


def _patiently(read: Callable[[], Any], retries: int = READ_RETRIES) -> Any:
    """What ``read()`` returns; waits a moment while another program holds the file open (``PermissionError``)."""
    delay = 0.05
    for _ in range(retries - 1):
        try:
            return read()
        except PermissionError:
            time.sleep(delay)
            delay = min(delay * 2, 1.0)
    return read()


def _fsync_dir(folder: Path) -> None:
    if os.name != "posix":
        return
    try:
        fd = os.open(str(folder), os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass  # some file systems (network/FUSE) do not support it; the data itself is synced
    finally:
        os.close(fd)


def _is_valid(path: Path, validate: Optional[Callable[[str], Any]]) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    if not text.strip():
        return False
    try:
        (validate or json.loads)(text)
        return True
    except (ValueError, TypeError):
        return False


def _refresh_backup(path: Path, validate: Optional[Callable[[str], Any]]) -> None:
    if not path.exists() or not _is_valid(path, validate):
        return  # never replace a good backup with a damaged/empty file
    bak = path.with_name(path.name + BACKUP_SUFFIX)
    tmp = path.with_name(f"{bak.name}.{os.getpid()}.{secrets.token_hex(4)}{TMP_SUFFIX}")
    try:
        tmp.write_bytes(path.read_bytes())
        _replace_with_retry(tmp, bak)
    except OSError as exc:
        _log("warn", f"Backup of {path.name} not refreshed: {exc.__class__.__name__}")
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def atomic_write_text(path: Path, text: str, *, validate: Optional[Callable[[str], Any]] = None,
                      keep_backup: bool = True) -> None:
    """Write ``text`` crash-safely. Raises :class:`StoreError`; the old file stays untouched then."""
    path = Path(path)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.{secrets.token_hex(4)}{TMP_SUFFIX}")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        if validate is not None:
            validate(tmp.read_text(encoding="utf-8"))  # read back what really landed on disk
        if keep_backup:
            _refresh_backup(path, validate)
        _replace_with_retry(tmp, path)
        _fsync_dir(path.parent)
    except (OSError, ValueError, TypeError) as exc:
        _log("error", f"Saving {path.name} failed ({exc.__class__.__name__}: {exc}); previous file kept")
        raise StoreError(f"Could not save {path.name}: {exc}") from exc
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def dumps(data: Any, indent: Optional[int] = 2) -> str:
    """Every JSON file of the app: readable, keys A to Z / 0 to infinity (v1.1.7, ``indent`` is ignored)."""
    return dumps_readable(data)


def atomic_write_json(path: Path, data: Any, *, indent: Optional[int] = 2, keep_backup: bool = True) -> None:
    """Write JSON crash-safely, always in the readable sorted layout of :func:`dumps_readable`."""
    atomic_write_text(path, dumps(data, indent), validate=json.loads, keep_backup=keep_backup)


# ----------------------------------------------------------------------------- read

def _keep_corrupt_copy(path: Path) -> None:
    corrupt = path.with_name(path.name + CORRUPT_SUFFIX)
    try:
        corrupt.write_bytes(path.read_bytes())
    except OSError as exc:
        _log("warn", f"Could not keep a copy of damaged {path.name}: {exc.__class__.__name__}")


def _read_backup_of_locked(path: Path, key: str, exc: OSError, parse: Optional[Callable[[Path], Any]],
                           default: Any) -> Any:
    first = _last_status.get(key) != STATUS_LOCKED
    _last_status[key] = STATUS_LOCKED
    if parse is not None:
        bak = path.with_name(path.name + BACKUP_SUFFIX)
        try:
            value = parse(bak)
            if first:
                _log("warn", f"{path.name} is in use ({exc.__class__.__name__}); read {bak.name} for now, "
                             "the file itself is untouched")
            return value
        except (OSError, ValueError, UnicodeDecodeError):
            pass
    if first:
        _log("warn", f"{path.name} is in use ({exc.__class__.__name__}) and could not be read")
    return default


def _refuse_locked(path: Path) -> None:
    """Merging with an old backup would bring back what was changed since: rather save nothing now."""
    if last_status(path) == STATUS_LOCKED:
        _log("error", f"Saving {path.name} failed (the file is in use); previous file kept")
        raise StoreError(f"Could not save {path.name}: it is in use by another program")


def read_json(path: Path, default: Any = None, *, expect: Optional[type] = None, recover: bool = True) -> Any:
    """Load JSON; on an empty/damaged file fall back to ``<name>.bak`` (status ``recovered``).

    Never raises for missing or damaged files – returns ``default`` then (status ``missing`` or
    ``corrupt``). A file that stays unreadable because it is in use counts as ``locked``: the backup
    answers, but nothing is called damaged. :func:`last_status` tells callers what happened.
    """
    path = Path(path)
    key = _key(path)

    # Still held since the last try: do not wait the full time again on every single read.
    retries = 1 if _last_status.get(key) == STATUS_LOCKED else READ_RETRIES

    def parse(p: Path) -> Any:
        value = json.loads(p.read_text(encoding="utf-8"))
        if expect is not None and not isinstance(value, expect):
            raise ValueError(f"expected {expect.__name__}")
        return value

    if not path.exists():
        bak = path.with_name(path.name + BACKUP_SUFFIX)
        if recover and bak.exists():
            try:
                value = _patiently(lambda: parse(bak), retries)
                _last_status[key] = STATUS_RECOVERED
                _log("warn", f"{path.name} was missing; restored the values from {bak.name}")
                return value
            except (OSError, ValueError, UnicodeDecodeError):
                pass
        _last_status[key] = STATUS_MISSING
        return default
    try:
        value = _patiently(lambda: parse(path), retries)
        _last_status[key] = STATUS_OK
        return value
    except FileNotFoundError:           # taken away between the look and the reading
        return read_json(path, default, expect=expect, recover=recover)
    except OSError as exc:
        return _read_backup_of_locked(path, key, exc, parse if recover else None, default)
    except (ValueError, UnicodeDecodeError) as exc:
        reason = f"{exc.__class__.__name__}"
    _keep_corrupt_copy(path)
    if recover:
        bak = path.with_name(path.name + BACKUP_SUFFIX)
        try:
            value = _patiently(lambda: parse(bak), retries)
            _last_status[key] = STATUS_RECOVERED
            _log("warn", f"{path.name} was damaged ({reason}); kept it as {path.name}{CORRUPT_SUFFIX} "
                         f"and used the last good backup {bak.name}")
            return value
        except (OSError, ValueError, UnicodeDecodeError):
            pass
    _last_status[key] = STATUS_CORRUPT
    _log("error", f"{path.name} is damaged ({reason}) and no usable backup exists; "
                  f"kept it as {path.name}{CORRUPT_SUFFIX}")
    return default


# ----------------------------------------------------------------------------- merged saves

def save_json_merged(path: Path, ours: dict, *, transform: Optional[Callable[[dict], dict]] = None,
                     indent: Optional[int] = 2) -> dict:
    """Lock, re-read, three-way merge ``ours`` into the current file, write atomically. Returns the result."""
    path = Path(path)
    with FileLock(path):
        disk = read_json(path, default={}, expect=dict)
        _refuse_locked(path)
        if last_status(path) == STATUS_CORRUPT:
            disk = {}
        base = baseline(path)
        merged = merge_dict(base if isinstance(base, dict) else None, ours, disk)
        if transform is not None:
            merged = transform(merged)
        atomic_write_json(path, merged, indent=indent)
        new_base = dict(base) if isinstance(base, dict) else {}
        new_base.update(ours)
        remember(path, new_base)
        return merged


def save_id_set_merged(path: Path, ours: Iterable[int], *, indent: Optional[int] = 2) -> list[int]:
    """Lock, re-read, merge our additions/removals into the ID list on disk, write atomically."""
    path = Path(path)
    ours_list = sorted({int(x) for x in ours})
    with FileLock(path):
        disk = read_json(path, default=[], expect=list)
        _refuse_locked(path)
        try:
            disk_ids = [int(x) for x in disk]
        except (TypeError, ValueError):
            disk_ids = []
        base = baseline(path)
        merged = merge_id_set(base if isinstance(base, list) else None, ours_list, disk_ids)
        atomic_write_json(path, merged, indent=indent)
        remember(path, merged)
        return merged


def cleanup_stray_temp_files(folder: Path, older_than: float = 3600.0) -> int:
    """Remove ``*.tmp`` leftovers of crashed saves (only ours: ``<name>.<pid>.<hex>.tmp``)."""
    removed = 0
    now = time.time()
    try:
        entries = list(Path(folder).glob("*" + TMP_SUFFIX))
    except OSError:
        return 0
    for entry in entries:
        parts = entry.name.split(".")
        if len(parts) < 4 or not parts[-3].isdigit():
            continue
        try:
            if now - entry.stat().st_mtime > older_than:
                entry.unlink()
                removed += 1
        except OSError:
            continue
    return removed
