"""v1.3.1: every cache in ONE SQLite file, the same format for all.

Before, each cache was a JSON file of its own (``steam_catalog.json`` alone ~50 MB, rewritten
completely at every save). Now they all live in ``steam_cache.db`` next to where the JSON files
were. A cache is a *document* with the same JSON shape as before; its big maps are stored one
entry per row, so a save only writes the rows that changed:

``docs(doc, part, key, value)``
    ``part = ''``  → a top-level key of the document (``key``) with its JSON value,
    ``part = X``   → one entry ``key`` of the top-level map ``X`` (e.g. ``apps`` → ``"620"``).

A top-level value counts as a *map* (split into rows) when it is a JSON object with more than
:data:`SPLIT_MIN` entries. Reading puts the document together again, so the cache classes keep
their JSON shapes – :func:`load` / :func:`save` replace ``safe_store.read_json`` /
``atomic_write_json`` for cache files.

The database file is ``<folder of the cache file>/steam_cache.db``: every folder has its own (the
tests run in temporary folders). :func:`set_memory_only` keeps everything in RAM instead – nothing
is written to disk, and a restart starts from zero.

Old JSON caches are taken over once (:func:`load` finds ``<name>.json`` when the document is
missing) and then deleted.

The schema is pinned by ``tests/test_cache_store.py``.
"""

from __future__ import annotations

import functools
import json
import os
import re
import sqlite3
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

from . import give_way
from .readable_json import natural_key

DB_NAME = "steam_cache.db"
SCHEMA_VERSION = 1
MAP_MARK = '{"__map__":true}'   # stands at the top level where a map is stored one entry per row
SPLIT_MIN = 32            # maps with more entries are stored one entry per row
BUSY_TIMEOUT_MS = 10000
# v2.0.2: only documents up to this size keep their written text in RAM to find changed rows. The whole
# Steam catalog (317,000 rows) took several hundred MB that way; big ones are compared with the file.
KEEP_ROWS = 5000
PAGE_ROWS = 1000          # rows read at once by iter_map
GENTLE_ROWS = 400         # a gentle load pauses for a millisecond after this many rows

_lock = threading.RLock()
_conns: dict[str, sqlite3.Connection] = {}
_keys: dict[str, str] = {}      # folder as it was given -> its key; asked of the system only once
_rows: dict[tuple[str, str], dict[tuple[str, str], str]] = {}   # last written text per row (small documents)
_wiped: dict[tuple[str, str], int] = {}     # how often a document was marked old or deleted in this run
_memory_only = False


def _dumps(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when ``name`` would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):      # v3.6.2: on Windows one of the two can come with a long prefix for a moment
        base = os.path.realpath(os.fspath(folder))
        full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError(f"not a cache file name: {name!r}")
    return full


def _folder_of(folder: Path) -> str:
    """The cache folder itself, reached through a checked file path."""
    return os.path.dirname(_inside(folder, DB_NAME))


def db_path(folder: Path) -> Path:
    return Path(_inside(folder, DB_NAME))


def _folder_key(folder: Path) -> str:
    """The name under which a folder is known here, the same for as long as its database is open.

    Windows can spell a real path in another way while the file is being written (with its long prefix in front). Asked each time, a
    read did not find the open connection under the new name and waited for the save after all (v3.6.2).
    """
    given = os.fspath(folder)
    key = _keys.get(given)
    if key is None:
        key = _keys.setdefault(given, _usual(os.path.realpath(given)))
    return key


def _usual(path: str) -> str:
    """The path without the long form of Windows; only for comparing, never to open anything."""
    for long, short in (("\\\\?\\UNC\\", "\\\\"), ("\\\\?\\", "")):
        if path.startswith(long):
            path = short + path[len(long):]
            break
    return os.path.normcase(path)


def _side_files(folder: Path, doc: str) -> list[str]:
    """``<doc>.json`` and its .bak/.corrupt/.tmp neighbours lying in ``folder``."""
    out = []
    try:
        names = sorted(os.listdir(_folder_of(folder)))
    except OSError:
        return out
    for name in names:
        if name == f"{doc}.json" or name.startswith(f"{doc}.json."):
            out.append(_inside(folder, name))
    return out


def set_memory_only(on: bool) -> None:
    """Keep the caches in RAM only (closes the open databases; the next access starts fresh)."""
    global _memory_only
    with _lock:
        if bool(on) == _memory_only:
            return
        close_all()
        _memory_only = bool(on)


def memory_only() -> bool:
    return _memory_only


def close_all() -> None:
    with _lock:
        for conn in _conns.values():
            _checkpoint(conn, "TRUNCATE")
            try:
                conn.close()
            except sqlite3.Error:
                pass
        _conns.clear()
        _keys.clear()
        _rows.clear()


def _open(folder: Path, memory: bool) -> sqlite3.Connection:
    if memory:
        conn = sqlite3.connect(":memory:", check_same_thread=False, isolation_level=None)
    else:
        os.makedirs(_folder_of(folder), exist_ok=True)
        conn = sqlite3.connect(_inside(folder, DB_NAME), timeout=BUSY_TIMEOUT_MS / 1000,
                               check_same_thread=False, isolation_level=None)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute(f"PRAGMA busy_timeout={BUSY_TIMEOUT_MS}")
    conn.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
    conn.execute("CREATE TABLE IF NOT EXISTS docs (doc TEXT NOT NULL, part TEXT NOT NULL, "
                 "key TEXT NOT NULL, value TEXT NOT NULL, PRIMARY KEY (doc, part, key)) WITHOUT ROWID")
    conn.execute("CREATE TABLE IF NOT EXISTS doc_info (doc TEXT PRIMARY KEY, updated_at REAL NOT NULL)")
    conn.execute("INSERT OR IGNORE INTO meta (key, value) VALUES ('schema', ?)", (str(SCHEMA_VERSION),))
    if not memory:
        _maintain(conn)
    return conn


def _maintain(conn: sqlite3.Connection) -> None:
    """v1.3.3: once per SQLite version (an app update brings a newer one): check the file
    (``quick_check``), let SQLite tune it (``optimize``) and remember the version. The file
    format itself never needs converting – SQLite stays compatible with files from 2004 on."""
    try:
        row = conn.execute("SELECT value FROM meta WHERE key='sqlite_version'").fetchone()
        if row and row[0] == sqlite3.sqlite_version:
            return
        check = str(conn.execute("PRAGMA quick_check").fetchone()[0])
        conn.execute("PRAGMA optimize")
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('sqlite_version', ?)", (sqlite3.sqlite_version,))
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('sqlite_check', ?)", (check,))
    except sqlite3.Error:
        pass


def versions() -> dict[str, str]:
    """The SQLite library in use and the format version of steam_cache.db (settings, v1.3.3)."""
    return {"sqlite": sqlite3.sqlite_version, "schema": str(SCHEMA_VERSION)}


def _connect(folder: Path) -> sqlite3.Connection:
    key = _folder_key(folder)
    with _lock:
        conn = _conns.get(key)
        if conn is None:
            conn = _open(folder, _memory_only)
            _conns[key] = conn
        return conn


def switch_storage(folder: Path, memory: bool, delete_file: bool = False) -> None:
    """Move the caches of ``folder`` between the file and RAM without losing them (settings switch).

    File → RAM copies the database into memory (``delete_file`` then removes steam_cache.db to free
    the disk); RAM → file writes everything to steam_cache.db. Other folders are simply closed.
    """
    global _memory_only
    with _lock:
        if bool(memory) == _memory_only:
            return
        try:
            src = _connect(folder)
            dst = _open(folder, bool(memory))
            src.backup(dst)
        except sqlite3.Error as exc:
            raise OSError(f"cache database: {exc}") from exc
        close_all()
        _memory_only = bool(memory)
        _conns[_folder_key(folder)] = dst
        if memory and delete_file:
            for suffix in ("", "-wal", "-shm"):
                try:
                    os.remove(_inside(folder, DB_NAME + suffix))
                except OSError:
                    pass


def _doc_rows(payload: dict) -> dict[tuple[str, str], str]:
    rows: dict[tuple[str, str], str] = {}
    for top, value in payload.items():
        if isinstance(value, dict) and len(value) > SPLIT_MIN:
            rows[("", str(top))] = MAP_MARK
            for k, v in value.items():
                rows[(str(top), str(k))] = _dumps(v)
        else:
            rows[("", str(top))] = _dumps(value)
    return rows


def _natural(value: Any) -> Any:
    """Dict keys 0 to infinity, A to Z (json.dumps(sort_keys=True) would put "440" after "1691280")."""
    if isinstance(value, dict):
        return {k: _natural(value[k]) for k in sorted(value, key=natural_key)}
    return value


def _breathe(count: int) -> None:
    """Every GENTLE_ROWS rows: let the other threads (the window!) work for a moment."""
    if count % GENTLE_ROWS == 0:
        time.sleep(0.001)
        give_way.breathe()


def _sorted_keys(entries: dict) -> list:
    """0 to infinity, A to Z. App ids only (the big documents): by number, many times faster."""
    if all(k.isdecimal() for k in entries):
        return sorted(entries, key=int)
    return sorted(entries, key=natural_key)


def _rows_to_doc(rows: Iterable[tuple[str, str, str]], gentle: bool = False) -> dict:
    doc: dict[str, Any] = {}
    maps: dict[str, dict] = {}
    for count, (part, key, text) in enumerate(rows, 1):
        if gentle:
            _breathe(count)
        # plain numbers (300,000 achievement counts at every start): no need for the JSON parser
        value = int(text) if text.isdecimal() and text.isascii() else json.loads(text)
        if part == "":
            if value == {"__map__": True}:
                maps.setdefault(key, {})
                doc[key] = maps[key]
            else:
                doc[key] = _natural(value)
        else:
            maps.setdefault(part, {})[key] = value
            doc.setdefault(part, maps[part])
    for name, entries in maps.items():   # 0 to infinity, A to Z – like the JSON files before
        doc[name] = {k: entries[k] for k in _sorted_keys(entries)}
    return doc


def _reader(folder: Path) -> Optional[sqlite3.Connection]:
    """A second connection just for a long read, so nobody waits for the lock meanwhile (v1.5.6).

    The write-ahead log lets it read while the main connection writes. ``None`` in RAM-only
    mode: that database exists only inside the main connection.
    """
    if _memory_only:
        return None
    _connect(folder)   # creates the file and its tables
    return sqlite3.connect(_inside(folder, DB_NAME), timeout=BUSY_TIMEOUT_MS / 1000,
                           check_same_thread=False, isolation_level=None)


def _beside(folder: Path) -> Optional[sqlite3.Connection]:
    """A short connection to a database that is there with its tables. v3.7.0: also when the main connection to it is closed just now."""
    if _memory_only:
        return None
    known, path = _folder_key(folder) in _conns, _inside(folder, DB_NAME)
    if not known and not os.path.isfile(path):
        return None
    conn = sqlite3.connect(path, timeout=BUSY_TIMEOUT_MS / 1000, isolation_level=None)
    if not known:
        try:
            conn.execute("SELECT 1 FROM doc_info, docs LIMIT 1").fetchone()
        except sqlite3.Error:       # only just begun, or not ours: whoever holds the lock puts it right
            conn.close()
            return None
    return conn


@contextmanager
def _reading(folder: Path) -> Iterator[sqlite3.Connection]:
    """A connection to read with, without queueing behind somebody who is writing (v2.3.9).

    A big save holds the lock for seconds, and the window stood still behind it when it only wanted
    the change log. Is the lock taken, the read gets a short connection of its own: it sees what was
    last written completely. Whoever holds the lock reads with the main connection, as before.
    """
    if not _lock.acquire(blocking=False):
        conn = _beside(folder)
        if conn is not None:
            try:
                yield conn
            finally:
                conn.close()
            return
        _lock.acquire()
    try:
        yield _connect(folder)
    finally:
        _lock.release()


def _split(path: Path) -> tuple[Path, str]:
    path = Path(path)
    name = path.name[:-5] if path.name.endswith(".json") else path.name
    return path.parent, name


def exists(path: Path) -> bool:
    folder, doc = _split(path)
    with _reading(folder) as conn:
        return conn.execute("SELECT 1 FROM doc_info WHERE doc=?", (doc,)).fetchone() is not None


def load(path: Path, default: Any = None, *, gentle: bool = False) -> Any:
    """The document for the cache file ``path`` (``…/steam_catalog.json``), or ``default``.

    A JSON file left from before v1.3.1 is taken over once and then deleted.
    ``gentle`` (v1.5.6, for background threads): read with a connection of its own and pause
    briefly again and again. The whole Steam catalog is more than 300,000 rows; read in one
    go it froze the window for seconds.
    """
    folder, doc = _split(path)
    rows: list[tuple[str, str, str]] = []
    with _reading(folder) as conn:
        known = conn.execute("SELECT 1 FROM doc_info WHERE doc=?", (doc,)).fetchone() is not None
        if known and not gentle:
            rows = _all_rows(conn, folder, doc)
    if not known:
        with _lock:
            conn = _connect(folder)
            legacy = _inside(folder, f"{doc}.json")
            if not (os.path.isfile(legacy) and _import_legacy(conn, folder, doc, legacy)):
                return default
            if not gentle:
                rows = _all_rows(conn, folder, doc)
    if gentle:
        with _lock:
            reader = _reader(folder)
            if reader is None:
                rows = _all_rows(_connect(folder), folder, doc)
        if reader is not None:
            return _load_gently(reader, folder, doc, default)
    try:
        return _rows_to_doc(rows)       # after the lock: nobody has to wait for the parsing (v2.3.9)
    except ValueError:
        return default


def _all_rows(conn: sqlite3.Connection, folder: Path, doc: str) -> list[tuple[str, str, str]]:
    """Every row of a document. Only the main connection, that is under the lock, remembers the texts:
    what another one read may be older than the last save."""
    rows = conn.execute("SELECT part, key, value FROM docs WHERE doc=? ORDER BY part, key", (doc,)).fetchall()
    if conn is _conns.get(_folder_key(folder)):
        _remember(folder, doc, {(p, k): v for p, k, v in rows} if len(rows) <= KEEP_ROWS else {}, len(rows))
    return rows


def _load_gently(reader: sqlite3.Connection, folder: Path, doc: str, default: Any) -> Any:
    texts: dict[tuple[str, str], str] = {}
    count = 0

    def rows():
        nonlocal count
        for part, key, value in reader.execute("SELECT part, key, value FROM docs WHERE doc=? ORDER BY part, key",
                                               (doc,)):
            count += 1
            if count <= KEEP_ROWS:
                texts[(part, key)] = value
            elif texts:
                texts.clear()
            yield part, key, value

    try:
        result = _rows_to_doc(rows(), gentle=True)
    except (ValueError, sqlite3.Error):
        return default
    finally:
        reader.close()
    with _lock:
        if (_folder_key(folder), doc) not in _rows:   # a save meanwhile knows better
            _remember(folder, doc, texts, count)
    return result


def _remember(folder: Path, doc: str, texts: dict[tuple[str, str], str], count: int) -> None:
    """Keep the written text of a small document; a big one is read from the file when it is saved."""
    key = (_folder_key(folder), doc)
    if count <= KEEP_ROWS:
        _rows[key] = texts
    else:
        _rows.pop(key, None)


def _is_map(conn: sqlite3.Connection, doc: str, part: str) -> bool:
    row = conn.execute("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", (doc, part)).fetchone()
    return row is not None and json.loads(row[0]) == {"__map__": True}


def iter_map(path: Path, part: str) -> Iterator[tuple[str, str]]:
    """v2.0.2: ``(key, JSON text)`` of a big map, page by page: nobody waits long for the lock and
    never more than a page lies in memory. A map that is still small comes at once."""
    folder, doc = _split(path)
    with _reading(folder) as conn:
        split = _is_map(conn, doc, part)
    if not split:   # one row, nothing at all, or a JSON file from before v1.3.1
        raw = load(path, {})
        entries = raw.get(part) if isinstance(raw, dict) else None
        yield from ((k, _dumps(v)) for k, v in (entries.items() if isinstance(entries, dict) else ()))
        return
    last = ""
    while True:
        with _reading(folder) as conn:
            rows = conn.execute(
                "SELECT key, value FROM docs WHERE doc=? AND part=? AND key>? ORDER BY key LIMIT ?",
                (doc, part, last, PAGE_ROWS)).fetchall()
        yield from rows
        if len(rows) < PAGE_ROWS:
            return
        last = rows[-1][0]


def load_map(path: Path, part: str, make: Callable[[Any], Any], *, key_of: Callable[[str], Any] = str,
             gentle: bool = False) -> tuple[dict, dict]:
    """v2.0.2: a big map row by row: ``(the other top-level values, {key_of(key): make(value)})``.

    :func:`load` builds the whole document first. For the Steam catalog that was a million
    small objects which were thrown away again right after, and Python kept their RAM.
    ``make`` returns ``None`` to leave an entry out. The entries come in the order of the file.
    """
    folder, doc = _split(path)
    out: dict[Any, Any] = {}
    for count, (key, text) in enumerate(iter_map(path, part), 1):
        if gentle:
            _breathe(count)
        made = make(json.loads(text))
        if made is not None:
            out[key_of(key)] = made
    with _reading(folder) as conn:
        head = {key: json.loads(text) for key, text in conn.execute(
            "SELECT key, value FROM docs WHERE doc=? AND part='' AND key<>?", (doc, part))}
    return head, out


def load_entries(path: Path, part: str, keys: Iterable[Any]) -> dict[str, Any]:
    """Only the entries ``keys`` of the big map ``part``: 3,000 of 160,000 prices in milliseconds."""
    folder, doc = _split(path)
    wanted = [str(k) for k in keys]
    with _reading(folder) as conn:
        row = conn.execute("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", (doc, part)).fetchone()
        if row is not None and json.loads(row[0]) == {"__map__": True}:
            out: dict[str, Any] = {}
            for start in range(0, len(wanted), 500):
                chunk = wanted[start:start + 500]
                marks = ",".join("?" * len(chunk))
                for key, value in conn.execute(
                        f"SELECT key, value FROM docs WHERE doc=? AND part=? AND key IN ({marks})",
                        (doc, part, *chunk)):
                    out[key] = json.loads(value)
            return out
    whole = load(path, {})   # a small document (one row), or a JSON file from before v1.3.1
    entries = whole.get(part) if isinstance(whole, dict) else None
    return {k: entries[k] for k in wanted if k in entries} if isinstance(entries, dict) else {}


def _import_legacy(conn: sqlite3.Connection, folder: Path, doc: str, legacy: str) -> bool:
    try:
        with open(legacy, encoding="utf-8") as fh:
            raw = json.load(fh)
    except (OSError, ValueError):
        return False
    if not isinstance(raw, dict):
        return False
    _write(conn, folder, doc, raw)
    if _memory_only:
        return True   # RAM only: never touch the files on disk
    for extra in _side_files(folder, doc):   # the file itself, .bak, .corrupt, stray .tmp
        try:
            os.remove(extra)
        except OSError:
            pass
    return True


def _write(conn: sqlite3.Connection, folder: Path, doc: str, payload: dict,
           new: Optional[dict[tuple[str, str], str]] = None) -> int:
    key = (_folder_key(folder), doc)
    new = _doc_rows(payload) if new is None else new
    old = _rows.get(key)
    rows = ((p, k, v) for (p, k), v in old.items()) if old is not None else \
        conn.execute("SELECT part, key, value FROM docs WHERE doc=?", (doc,))
    gone, same = [], set()
    for p, k, v in rows:   # one row at a time: the old text of a big document never lies in RAM (v2.0.2)
        text = new.get((p, k))
        if text is None:
            gone.append((doc, p, k))
        elif text == v:
            same.add((p, k))
    changed = [(doc, p, k, v) for (p, k), v in new.items() if (p, k) not in same]
    conn.execute("BEGIN IMMEDIATE")
    try:
        if gone:
            conn.executemany("DELETE FROM docs WHERE doc=? AND part=? AND key=?", gone)
        if changed:
            conn.executemany("INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)", changed)
        conn.execute("INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)", (doc, time.time()))
        conn.execute("COMMIT")
    except sqlite3.Error:
        conn.execute("ROLLBACK")
        _rows.pop(key, None)
        raise
    _remember(folder, doc, new, len(new))
    _checkpoint(conn, "PASSIVE")
    return len(gone) + len(changed)


def save_entries(path: Path, part: str, entries: dict[Any, Any], head: Optional[dict[str, Any]] = None) -> bool:
    """v1.8.4: write only these ``entries`` of the big map ``part``; everything else stays.

    ``head`` (v2.0.2): plain top-level values to write along with them, in the same step.
    False when the document is not stored that way (missing or still small): then :func:`save` all of it.
    """
    folder, doc = _split(path)
    rows = {(part, str(k)): _dumps(v) for k, v in entries.items()}
    rows.update({("", str(k)): _dumps(v) for k, v in (head or {}).items()})
    try:
        with _lock:
            conn = _connect(folder)
            mark = conn.execute("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", (doc, part)).fetchone()
            if mark is None or json.loads(mark[0]) != {"__map__": True}:
                return False
            conn.execute("BEGIN IMMEDIATE")
            try:
                conn.executemany("INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)",
                                 [(doc, p, k, v) for (p, k), v in rows.items()])
                conn.execute("INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)", (doc, time.time()))
                conn.execute("COMMIT")
            except sqlite3.Error:
                conn.execute("ROLLBACK")
                raise
            known = _rows.get((_folder_key(folder), doc))
            if known is not None:
                known.update(rows)
                _remember(folder, doc, known, len(known))
            _checkpoint(conn, "PASSIVE")
            return True
    except sqlite3.Error as exc:
        raise OSError(f"cache database: {exc}") from exc


def write_rows(path: Path, parts: dict[str, dict[Any, Any]], gone: Optional[dict[str, Iterable[Any]]] = None,
               head: Optional[dict[str, Any]] = None) -> None:
    """v2.1.9: write and remove single entries of big maps without ever reading the document.

    The document and its maps come into being with the first row, however few there are.
    """
    folder, doc = _split(path)
    fresh = [(doc, part, str(k), _dumps(v)) for part, entries in parts.items() for k, v in entries.items()]
    fresh += [(doc, "", str(k), _dumps(v)) for k, v in (head or {}).items()]
    old = [(doc, part, str(k)) for part, keys in (gone or {}).items() for k in keys]
    try:
        with _lock:
            conn = _connect(folder)
            for part in parts:
                row = conn.execute("SELECT value FROM docs WHERE doc=? AND part='' AND key=?", (doc, part)).fetchone()
                if row is None or row[0] != MAP_MARK:
                    small = json.loads(row[0]) if row is not None else {}
                    fresh = [*((doc, part, str(k), _dumps(v)) for k, v in small.items()), *fresh,
                             (doc, "", part, MAP_MARK)] if isinstance(small, dict) else [*fresh, (doc, "", part, MAP_MARK)]
            conn.execute("BEGIN IMMEDIATE")
            try:
                conn.executemany("DELETE FROM docs WHERE doc=? AND part=? AND key=?", old)
                conn.executemany("INSERT OR REPLACE INTO docs (doc, part, key, value) VALUES (?, ?, ?, ?)", fresh)
                conn.execute("INSERT OR REPLACE INTO doc_info (doc, updated_at) VALUES (?, ?)", (doc, time.time()))
                conn.execute("COMMIT")
            except sqlite3.Error:
                conn.execute("ROLLBACK")
                raise
            _rows.pop((_folder_key(folder), doc), None)
            _checkpoint(conn, "PASSIVE")
    except sqlite3.Error as exc:
        raise OSError(f"cache database: {exc}") from exc


def load_head(path: Path) -> dict[str, Any]:
    """v2.1.9: the plain top-level values of a document, without its maps."""
    folder, doc = _split(path)
    with _lock:
        rows = _connect(folder).execute("SELECT key, value FROM docs WHERE doc=? AND part=''", (doc,)).fetchall()
    return {k: json.loads(v) for k, v in rows if v != MAP_MARK}


def iter_keys(path: Path, part: str) -> Iterator[str]:
    """v2.1.9: only the keys of a big map, page by page."""
    folder, doc = _split(path)
    last = ""
    while True:
        with _lock:
            rows = _connect(folder).execute("SELECT key FROM docs WHERE doc=? AND part=? AND key>? ORDER BY key LIMIT ?",
                                            (doc, part, last, PAGE_ROWS)).fetchall()
        yield from (k for (k,) in rows)
        if len(rows) < PAGE_ROWS:
            return
        last = rows[-1][0]


def find_rows(path: Path, part: str, words: Iterable[str], order: str, limit: int, *, prefix: bool = False,
              ) -> tuple[list[tuple[str, str, str]], int]:
    """v2.3.8: ``(part, key, JSON text)`` of the entries that have every word in their key or value, and how
    many there are. ``prefix``: in every map whose name begins with ``part``. ``order`` is SQL of the program's
    own, never something typed. Goes through every row: call it from a thread."""
    folder, doc = _split(path)
    marks, args = ["doc=?"], [doc]
    if prefix:
        marks += ["part>=?", "part<?"]
        args += [part, part + "\U0010ffff"]
    else:
        marks.append("part=?")
        args.append(part)
    for word in words:
        marks.append("(key LIKE ? ESCAPE '\\' OR value LIKE ? ESCAPE '\\')")
        args += ["%" + re.sub(r"([\\%_])", r"\\\1", word) + "%"] * 2
    where = " AND ".join(marks)
    with _lock:
        conn = _reader(folder)
        if conn is None:                # RAM only: there is no second connection
            return _find(_connect(folder), where, args, order, limit)
    try:
        return _find(conn, where, args, order, limit)
    finally:
        conn.close()


def _find(conn: sqlite3.Connection, where: str, args: list, order: str, limit: int) -> tuple[list, int]:
    total = int(conn.execute(f"SELECT COUNT(*) FROM docs WHERE {where}", args).fetchone()[0])
    return conn.execute(f"SELECT part, key, value FROM docs WHERE {where} ORDER BY {order} LIMIT ?",
                        (*args, limit)).fetchall(), total


def count_rows(path: Path, part: str) -> int:
    folder, doc = _split(path)
    with _lock:
        return int(_connect(folder).execute("SELECT COUNT(*) FROM docs WHERE doc=? AND part=?", (doc, part)).fetchone()[0])


def _checkpoint(conn: sqlite3.Connection, mode: str) -> None:
    """v1.3.4: move the write-ahead log into steam_cache.db right away, so other programs
    (DB Browser for SQLite …) see the data in the file itself, not only in steam_cache.db-wal."""
    if _memory_only:
        return
    try:
        conn.execute(f"PRAGMA wal_checkpoint({mode})")
    except sqlite3.Error:
        pass   # busy (a reader): the next save or the close does it


def save(path: Path, payload: dict) -> int:
    """Store ``payload`` as the document of the cache file ``path``. Returns how many rows changed."""
    folder, doc = _split(path)
    try:
        new = _doc_rows(payload)   # seconds for the whole catalog: before the lock (v1.5.6)
        with _lock:
            return _write(_connect(folder), folder, doc, payload, new)
    except sqlite3.Error as exc:
        raise OSError(f"cache database: {exc}") from exc


# v1.3.4: "refresh" keeps a cache and only makes every entry old, so its next use asks Steam
# again entry by entry (Tobias: refresh goes over what is there, only "delete" empties).
STAMP_KEYS = ("t", "checked_at", "fetched", "fetched_at", "details_at", "names_time", "time", "orders_time")


def _expired(node):
    if isinstance(node, dict):
        return {k: (0 if k in STAMP_KEYS and isinstance(v, (int, float)) and not isinstance(v, bool)
                    else _expired(v)) for k, v in node.items()}
    if (isinstance(node, list) and len(node) == 2 and isinstance(node[1], (int, float))
            and not isinstance(node[1], bool) and node[1] > 1e9):
        return [_expired(node[0]), 0]   # [value, unix time] pairs (store tags)
    if isinstance(node, list):
        return [_expired(v) for v in node]
    return node


def expire(path: Path) -> bool:
    """Keep every entry of a self-filling cache but mark it old. True when there was one."""
    payload = load(path)
    if not isinstance(payload, dict) or not payload:
        return False
    save(path, _expired(payload))
    _wipe(path)
    return True


def _wipe(path: Path) -> None:
    folder, doc = _split(path)
    key = (_folder_key(folder), doc)
    _wiped[key] = _wiped.get(key, 0) + 1
    _doc_key.cache_clear()          # a folder that is new has its real name only now


def generation(path: Path) -> int:
    """v2.1.4: changes when the cache was refreshed or deleted by hand. An object that keeps the document in
    memory reads it again then, instead of writing its old state back."""
    return _wiped.get(_doc_key(os.fspath(path)), 0) if _wiped else 0


@functools.lru_cache(maxsize=256)
def _doc_key(path: str) -> tuple[str, str]:
    """v2.4.2: lists ask for the generation once per line, and looking up the real folder means asking the disk."""
    folder, doc = _split(Path(path))
    return _folder_key(folder), doc


def delete(path: Path) -> bool:
    """Forget one cache. True when there was something to forget (the old JSON file counts too)."""
    folder, doc = _split(path)
    removed = False
    _wipe(path)
    with _lock:
        conn = _connect(folder)
        cur = conn.execute("DELETE FROM docs WHERE doc=?", (doc,))
        info = conn.execute("DELETE FROM doc_info WHERE doc=?", (doc,))
        removed = bool(cur.rowcount or info.rowcount)
        _rows.pop((_folder_key(folder), doc), None)
    if not _memory_only:
        for extra in _side_files(folder, doc):
            try:
                os.remove(extra)
                removed = True
            except OSError:
                pass
    return removed


def delete_all(folder: Path) -> int:
    """Forget every cache in ``folder`` and shrink the database file. Returns how many there were."""
    with _lock:
        conn = _connect(folder)
        docs = [r[0] for r in conn.execute("SELECT doc FROM doc_info").fetchall()]
        conn.execute("DELETE FROM docs")
        conn.execute("DELETE FROM doc_info")
        for doc in docs:
            _rows.pop((_folder_key(folder), doc), None)
            _wipe(Path(folder) / doc)
        vacuum(folder)
    return len(docs)


def vacuum(folder: Path) -> None:
    """Give the space of deleted rows back to the disk."""
    with _lock:
        conn = _connect(folder)
        if not _memory_only:
            try:
                conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                conn.execute("VACUUM")
            except sqlite3.Error:
                pass


def export_json(path: Path, target: Path) -> bool:
    """Write one cache as a readable JSON file (for DB-less tools, sharing, a quick look)."""
    data = load(path)
    if data is None:
        return False
    from . import safe_store
    safe_store.atomic_write_json(Path(target), data, keep_backup=False)
    return True


def info(folder: Path) -> dict[str, dict]:
    """``{doc: {"rows": n, "bytes": size of the values, "updated_at": t}}`` for the settings.

    Reads every row of the file (more than 100 MB for a full catalog): call it from a thread.
    """
    with _lock:
        conn = _reader(folder)
        if conn is None:
            return _info(_connect(folder))
    try:
        return _info(conn)
    finally:
        conn.close()


def _info(conn: sqlite3.Connection) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for doc, updated in conn.execute("SELECT doc, updated_at FROM doc_info").fetchall():
        out[doc] = {"rows": 0, "bytes": 0, "updated_at": float(updated)}
    # v1.3.4: size = every row of the document; entries = the rows of its main list
    # ("items" where there is one), not e.g. the achievement counts next to it.
    main: set[str] = set()
    for doc, part, rows, size in conn.execute(
            "SELECT doc, part, COUNT(*), SUM(LENGTH(value)) FROM docs GROUP BY doc, part").fetchall():
        if doc not in out:
            continue
        out[doc]["bytes"] += int(size or 0)
        if not part:
            continue
        if part == "items":
            out[doc]["rows"] = int(rows)
            main.add(doc)
        elif doc not in main:
            out[doc]["rows"] += int(rows)
    # v2.1.4: a list that is still small lies in one row; its entries count all the same
    for doc, row in out.items():
        if row["rows"] == 0:
            row["rows"] = _small_entries(v for (v,) in conn.execute(
                "SELECT value FROM docs WHERE doc=? AND part=''", (doc,)))
    return out


def _small_entries(values: Iterable[str]) -> int:
    """The entries of the longest map or list among the top-level values. A map of whole lists
    (``{"badges": {"rows": [...]}, ...}``, the inventory) counts what is in them."""
    longest = 0
    for text in values:
        if text[:1] in "{[":
            try:
                value = json.loads(text)
            except ValueError:
                continue
            lists = [v["rows"] for v in value.values() if isinstance(v, dict) and isinstance(v.get("rows"), list)] \
                if isinstance(value, dict) else []
            longest = max(longest, sum(map(len, lists)) if lists else len(value))
    return longest


def file_size(folder: Path) -> int:
    """Bytes the database takes on disk (with its write-ahead log); 0 in RAM-only mode."""
    if _memory_only:
        return 0
    total = 0
    for suffix in ("", "-wal", "-shm"):
        try:
            total += os.path.getsize(_inside(folder, DB_NAME + suffix))
        except OSError:
            pass
    return total


def legacy_json_files(folder: Path, names: Iterable[str]) -> list[str]:
    """Old JSON caches still lying in ``folder`` (taken over at their first use)."""
    out = []
    for n in names:
        try:
            if os.path.isfile(_inside(folder, n)):
                out.append(n)
        except ValueError:
            pass
    return out


def get_meta(folder: Path, key: str, default: str = "") -> str:
    """A small note stored with the caches (e.g. when a cache was last refreshed by its rule)."""
    with _lock:
        row = _connect(folder).execute("SELECT value FROM meta WHERE key=?", (str(key),)).fetchone()
        return str(row[0]) if row else default


def set_meta(folder: Path, key: str, value: str) -> None:
    try:
        with _lock:
            _connect(folder).execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", (str(key), str(value)))
    except sqlite3.Error as exc:
        raise OSError(f"cache database: {exc}") from exc
