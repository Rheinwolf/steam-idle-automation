"""Savegame editor (v3.8.4): open a game's save files and change values in them.

Builds on the savegame manager (:mod:`savegames`) and the Ludusavi places (:mod:`ludusavi`):
the editor lists every file of a game's save places, recognises its format and shows it as a
flat list of *entries* (path, type, value) that can be searched, filtered and changed.

Formats (all read **and** written back in their own format):

* ``json``     – keeps key order, indentation style, ``ensure_ascii`` and the final newline
* ``ini``      – INI/CFG/CONF, edited line by line: comments, blank lines, spacing stay as they are
* ``xml``      – element texts and attributes (also Unity ``prefs`` files on Linux), comments kept
* ``plist``    – Apple property lists, XML *and* binary
* ``sqlite``   – every table, one entry per cell; changes are ``UPDATE … WHERE rowid = ?``
* ``registry`` – Windows registry keys a game uses (Unity PlayerPrefs live there)
* ``text``     – any other readable text, one entry per line
* ``hex``      – the fallback for everything else: hex view, byte edits, typed value search

Compressed saves (gzip, zlib) are unpacked transparently and packed again when saving.

Safety rules:

* Nothing is written until :meth:`Document.save` – edits stay in memory.
* Before every write a copy of the file goes to ``<backup root>/<appid>/<stamp>-<name>``
  (plus ``.json`` sidecar with the original path); :func:`restore_last` undoes a save.
* If the file changed on disk since it was opened, saving stops with :class:`ChangedOnDisk`.
* Values keep their type unless ``keep_types`` is off (``"12"`` stays a number, ``true`` a bool).
* Writes are atomic (temp file + replace); a failed write leaves the old file untouched.
"""
from __future__ import annotations

import base64
import binascii
import datetime as _dt
import gzip
import hashlib
import io
import json
import os
import plistlib
import re
import shutil
import sqlite3
import struct
import sys
import time
import zlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import reg_saves

FORMATS = ("json", "ini", "xml", "plist", "sqlite", "registry", "text", "hex")
KINDS = ("str", "int", "float", "bool", "null", "bytes", "date")
INDENTS = ("auto", "0", "2", "4", "tab")
ENCODINGS = ("auto", "utf-8", "utf-16", "cp1252", "latin-1")
ENDIANS = ("little", "big")
HEX_TYPES = ("auto", "int8", "int16", "int32", "int64", "float", "double", "utf8", "utf16", "hex")
SIDE = ".json"

EXTENSIONS = {
    ".json": "json", ".jsn": "json",
    ".ini": "ini", ".cfg": "ini", ".conf": "ini", ".inf": "ini", ".properties": "ini",
    ".xml": "xml", ".config": "xml",
    ".plist": "plist",
    ".db": "sqlite", ".sqlite": "sqlite", ".sqlite3": "sqlite", ".db3": "sqlite",
    ".txt": "text", ".log": "text", ".csv": "text", ".lua": "text", ".yaml": "text", ".yml": "text",
}
SQLITE_MAGIC = b"SQLite format 3\x00"
BPLIST_MAGIC = b"bplist00"


class EditorError(Exception):
    """A value cannot be used or a file cannot be handled."""


class ChangedOnDisk(EditorError):
    """The file changed on disk after it was opened (the game probably saved meanwhile)."""


class TypeMismatch(EditorError):
    """The new value does not fit the type of the old one (and ``keep_types`` is on)."""


# ----------------------------------------------------------------------------- options

@dataclass
class Options:
    backup: bool = True             # copy the file before every save (strongly recommended)
    backup_keep: int = 20           # copies kept per game (0 = all)
    full_backup: bool = False       # additionally a full ZIP of the game's saves before the first edit
    confirm: bool = True            # show the list of changes and ask before writing
    keep_types: bool = True         # a number stays a number, a bool a bool
    check_changed: bool = True      # refuse to save when the file changed on disk meanwhile
    decompress: bool = True         # unpack gzip/zlib saves and pack them again
    hex_fallback: bool = True       # open unknown files in the hex view instead of refusing
    max_mb: int = 64                # bigger files open read-only
    sqlite_rows: int = 5000         # rows per table shown
    case: bool = False              # search: match case
    regex: bool = False             # search: regular expression
    keys: bool = True               # search in names/paths
    values: bool = True             # search in values
    whole: bool = False             # search: whole value only
    hex_width: int = 16             # bytes per hex row
    endian: str = "little"          # hex search/edit of numbers
    json_indent: str = "auto"       # auto | 0 | 2 | 4 | tab
    encoding: str = "auto"          # text files
    registry: bool = True           # Windows: edit the game's registry keys
    list_all: bool = False          # list every file, not only the ones with a known format
    format_map: str = ""            # own rules "sav=json; dat=hex"


def _int(value: object, default: int, low: int, high: int) -> int:
    try:
        n = int(str(value).strip())
    except (TypeError, ValueError):
        return default
    return max(low, min(n, high))


def parse_format_map(text: object) -> dict[str, str]:
    """``"sav=json; .dat = hex"`` -> ``{".sav": "json", ".dat": "hex"}`` (unknown formats dropped)."""
    out: dict[str, str] = {}
    for part in re.split(r"[;,\n]", str(text or "")):
        if "=" not in part:
            continue
        ext, fmt = (p.strip().lower() for p in part.split("=", 1))
        if not ext or fmt not in FORMATS or fmt == "registry":
            continue
        out[ext if ext.startswith(".") else "." + ext] = fmt
    return out


def normalize_format_map(text: object) -> str:
    return "; ".join(f"{k[1:]}={v}" for k, v in sorted(parse_format_map(text).items()))


def options_from(settings: Any) -> Options:
    """Options from the settings object (attributes ``save_editor_*``)."""
    g = lambda name, default: getattr(settings, "save_editor_" + name, default)  # noqa: E731
    indent = str(g("json_indent", "auto"))
    enc = str(g("encoding", "auto")).lower()
    endian = str(g("endian", "little")).lower()
    return Options(
        backup=bool(g("backup", True)), backup_keep=_int(g("backup_keep", 20), 20, 0, 999),
        full_backup=bool(g("full_backup", False)), confirm=bool(g("confirm", True)),
        keep_types=bool(g("keep_types", True)), check_changed=bool(g("check_changed", True)),
        decompress=bool(g("decompress", True)), hex_fallback=bool(g("hex_fallback", True)),
        max_mb=_int(g("max_mb", 64), 64, 1, 4096), sqlite_rows=_int(g("sqlite_rows", 5000), 5000, 10, 1_000_000),
        case=bool(g("case", False)), regex=bool(g("regex", False)), keys=bool(g("keys", True)),
        values=bool(g("values", True)), whole=bool(g("whole", False)),
        hex_width=_int(g("hex_width", 16), 16, 4, 64),
        endian=endian if endian in ENDIANS else "little",
        json_indent=indent if indent in INDENTS else "auto",
        encoding=enc if enc in ENCODINGS else "auto",
        registry=bool(g("registry", True)), list_all=bool(g("list_all", False)),
        format_map=normalize_format_map(g("format_map", "")),
    )


# ----------------------------------------------------------------------------- entries

@dataclass
class Entry:
    path: str           # shown path, e.g. ``player.stats[0].hp`` or ``[Graphics] Width``
    key: str            # last name
    value: Any          # current value (Python type, ``bytes`` for blobs)
    kind: str           # one of KINDS
    ref: Any = None     # format-specific locator
    editable: bool = True

    def text(self) -> str:
        return value_text(self.value, self.kind)


def value_text(value: Any, kind: str) -> str:
    if kind == "null" or value is None:
        return "null"
    if kind == "bool":
        return "true" if value else "false"
    if kind == "bytes":
        return bytes(value).hex(" ")
    if kind == "date" and isinstance(value, _dt.datetime):
        return value.isoformat()
    if kind == "float" and isinstance(value, float):
        return repr(value)
    return str(value)


def kind_of(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, (bytes, bytearray)):
        return "bytes"
    if isinstance(value, _dt.datetime):
        return "date"
    return "str"


_TRUE = {"true", "yes", "on"}
_FALSE = {"false", "no", "off"}
_INT_RE = re.compile(r"^[+-]?\d+$")
_FLOAT_RE = re.compile(r"^[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?$")


def infer_kind(text: str) -> str:
    """Kind of a value that is stored as text (INI, XML)."""
    s = text.strip()
    if _INT_RE.match(s):
        return "int"
    if _FLOAT_RE.match(s):
        return "float"
    if s.lower() in _TRUE | _FALSE:
        return "bool"
    return "str"


def parse_value(text: str, kind: str, *, keep_types: bool = True) -> tuple[Any, str]:
    """Turn what the user typed into a value of ``kind`` -> (value, kind).

    With ``keep_types`` off a value that does not fit becomes the kind it looks like.
    """
    s = str(text)
    try:
        if kind == "int":
            return int(s.strip(), 0) if s.strip().lower().startswith(("0x", "-0x")) else int(s.strip()), "int"
        if kind == "float":
            return float(s.strip().replace(",", ".")), "float"
        if kind == "bool":
            low = s.strip().lower()
            if low in _TRUE | {"1"}:
                return True, "bool"
            if low in _FALSE | {"0"}:
                return False, "bool"
            raise ValueError(s)
        if kind == "null":
            if s.strip().lower() in ("", "null", "none"):
                return None, "null"
            raise ValueError(s)
        if kind == "bytes":
            return bytes.fromhex(re.sub(r"[\s:]", "", s)), "bytes"
        if kind == "date":
            return _dt.datetime.fromisoformat(s.strip()), "date"
        return s, "str"
    except (ValueError, TypeError) as exc:
        if keep_types:
            raise TypeMismatch(f"{s!r} is not {kind}") from exc
    guess = infer_kind(s)
    if s.strip().lower() == "null":
        return None, "null"
    return parse_value(s, guess, keep_types=True) if guess != "str" else (s, "str")


def _key_part(key: Any) -> str:
    if isinstance(key, int):
        return f"[{key}]"
    k = str(key)
    if re.match(r"^[A-Za-z_][A-Za-z0-9_\-]*$", k):
        return "." + k
    return "[" + json.dumps(k, ensure_ascii=False) + "]"


def join_path(parts: Iterable[Any]) -> str:
    text = "".join(_key_part(p) for p in parts)
    return text[1:] if text.startswith(".") else text


def _flatten(node: Any, prefix: tuple) -> Iterable[Entry]:
    if isinstance(node, dict):
        if not node:
            yield Entry(join_path(prefix) or "{}", str(prefix[-1]) if prefix else "", "{}", "str", prefix, False)
        for k, v in node.items():
            yield from _flatten(v, prefix + (k,))
    elif isinstance(node, list):
        if not node:
            yield Entry(join_path(prefix) or "[]", str(prefix[-1]) if prefix else "", "[]", "str", prefix, False)
        for i, v in enumerate(node):
            yield from _flatten(v, prefix + (i,))
    else:
        yield Entry(join_path(prefix), str(prefix[-1]) if prefix else "", node, kind_of(node), prefix)


def _tree_set(root: Any, ref: tuple, value: Any) -> Any:
    if not ref:
        return value
    node = root
    for k in ref[:-1]:
        node = node[k]
    node[ref[-1]] = value
    return root


# ----------------------------------------------------------------------------- text helpers

def decode_text(data: bytes, encoding: str = "auto") -> tuple[str, str]:
    """bytes -> (text, encoding used). Raises UnicodeDecodeError when it is not text."""
    if encoding != "auto":
        enc = "utf-16" if encoding == "utf-16" else encoding
        return data.decode(enc), encoding
    if data.startswith(b"\xef\xbb\xbf"):
        return data[3:].decode("utf-8"), "utf-8-sig"
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16"), "utf-16"
    return data.decode("utf-8"), "utf-8"


def encode_text(text: str, encoding: str) -> bytes:
    if encoding == "utf-8-sig":
        return b"\xef\xbb\xbf" + text.encode("utf-8")
    return text.encode(encoding)


def looks_textual(data: bytes) -> bool:
    if not data:
        return True
    if b"\x00" in data[:4096] and not data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return False
    try:
        text, _ = decode_text(data[:65536] if len(data) <= 65536 else data[:65536].rsplit(b"\n", 1)[0])
    except UnicodeDecodeError:
        return False
    bad = sum(1 for ch in text if ord(ch) < 32 and ch not in "\r\n\t\f")
    return bad <= max(1, len(text) // 200)


# ----------------------------------------------------------------------------- documents

class Document:
    """One opened save. Subclasses implement :meth:`entries`, :meth:`_set` and :meth:`dumps`."""

    fmt = "text"

    def __init__(self, path: Optional[Path], options: Optional[Options] = None):
        self.path = Path(path) if path is not None else None
        self.options = options or Options()
        self.changes: list[tuple[str, str, str]] = []   # (path, old text, new text)
        self.wrap = ""                 # "", "gzip", "zlib"
        self.readonly = False
        self.stamp: tuple[int, int, str] = (0, 0, "")
        self.label = ""               # e.g. registry key

    # -- reading
    def entries(self) -> list[Entry]:
        raise NotImplementedError

    @property
    def dirty(self) -> bool:
        return bool(self.changes)

    # -- editing
    def set(self, entry: Entry, text: str, kind: Optional[str] = None) -> Entry:
        """Change ``entry`` to what the user typed; ``kind`` may pick another type (keep_types off)."""
        if self.readonly:
            raise EditorError("read-only")
        if not entry.editable:
            raise EditorError("not editable")
        want = kind or entry.kind
        if kind and kind != entry.kind and self.options.keep_types:
            raise TypeMismatch(f"{entry.kind} -> {kind}")
        value, new_kind = parse_value(text, want, keep_types=self.options.keep_types)
        old = entry.text()
        self._set(entry, value, new_kind)
        new = Entry(entry.path, entry.key, value, new_kind, entry.ref, True)
        if old != new.text() or entry.kind != new_kind:
            self.changes.append((entry.path, old, new.text()))
        return new

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        raise NotImplementedError

    # -- writing
    def dumps(self) -> bytes:
        raise NotImplementedError

    def save(self, backup_root: Optional[Path] = None, *, appid: int = 0, now: Optional[float] = None) -> Optional[Path]:
        """Write the changes back. Returns the backup made first (or None)."""
        if self.readonly:
            raise EditorError("read-only")
        if self.path is None:
            raise EditorError("no file")
        if self.options.check_changed and self.stamp != (0, 0, "") and file_stamp(self.path) != self.stamp:
            raise ChangedOnDisk(str(self.path))
        made = None
        if self.options.backup and backup_root is not None:
            made = backup_file(self.path, backup_root, appid=appid, keep=self.options.backup_keep, now=now)
        self._write()
        self.stamp = file_stamp(self.path)
        self.changes.clear()
        return made

    def _write(self) -> None:
        data = self.dumps()
        if self.wrap == "gzip":
            data = gzip.compress(data, mtime=0)
        elif self.wrap == "zlib":
            data = zlib.compress(data)
        atomic_write_bytes(self.path, data)


class TreeDocument(Document):
    """Shared by JSON and plist: a nested dict/list tree."""

    def __init__(self, path, options=None):
        super().__init__(path, options)
        self.root: Any = None

    def entries(self) -> list[Entry]:
        return list(_flatten(self.root, ()))

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        self.root = _tree_set(self.root, tuple(entry.ref), value)


class JsonDocument(TreeDocument):
    """JSON. With indent "auto" only the changed values are spliced into the original text,
    so the layout (inline arrays, spacing, key order, escapes) stays exactly as the game wrote it."""

    fmt = "json"

    def load(self, data: bytes) -> "JsonDocument":
        text, self.encoding = decode_text(data, self.options.encoding)
        self.text = text
        self.root = json.loads(text)
        self.spans = json_spans(text)
        self.edits: dict[tuple, Any] = {}
        stripped = text.lstrip("\ufeff")
        self.trailing_nl = text.endswith("\n")
        self.crlf = "\r\n" in text
        self.ensure_ascii = bool(re.search(r"\\u[0-9a-fA-F]{4}", text)) and not any(ord(c) > 127 for c in text)
        self.indent = _detect_indent(stripped)
        self.compact = self.indent is None and not re.search(r'":\s', stripped)
        return self

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        super()._set(entry, value, kind)
        self.edits[tuple(entry.ref)] = value

    def dumps(self) -> bytes:
        choice = self.options.json_indent
        if choice == "auto":
            if all(ref in self.spans for ref in self.edits):
                out = self.text
                for ref in sorted(self.edits, key=lambda r: self.spans[r][0], reverse=True):
                    a, b = self.spans[ref]
                    lit = json.dumps(self.edits[ref], ensure_ascii=self.ensure_ascii)
                    out = out[:a] + lit + out[b:]
                return encode_text(out, self.encoding)
            indent, compact = self.indent, self.compact
        else:
            indent = None if choice == "0" else ("\t" if choice == "tab" else int(choice))
            compact = choice == "0"
        seps = (",", ":") if compact else ((",", ": ") if indent is not None else (", ", ": "))
        text = json.dumps(self.root, indent=indent, ensure_ascii=self.ensure_ascii, separators=seps)
        if self.crlf:
            text = text.replace("\n", "\r\n")
        if self.trailing_nl:
            text += "\r\n" if self.crlf else "\n"
        return encode_text(text, self.encoding)

    def save(self, *a, **kw):
        made = super().save(*a, **kw)
        if self.path is not None:
            self.load(unwrap(self.path.read_bytes())[0] if self.wrap else self.path.read_bytes())
        return made


_WS = " \t\r\n\ufeff"


def json_spans(text: str) -> dict[tuple, tuple[int, int]]:
    """Path -> (start, end) of every scalar value in a JSON text (for in-place edits)."""
    spans: dict[tuple, tuple[int, int]] = {}
    n = len(text)

    def ws(i: int) -> int:
        while i < n and text[i] in _WS:
            i += 1
        return i

    def string_end(i: int) -> int:
        i += 1
        while i < n:
            c = text[i]
            if c == "\\":
                i += 2
                continue
            if c == '"':
                return i + 1
            i += 1
        raise ValueError("unterminated string")

    def value(i: int, path: tuple) -> int:
        i = ws(i)
        c = text[i]
        if c == "{":
            i = ws(i + 1)
            if text[i] == "}":
                return i + 1
            while True:
                i = ws(i)
                end = string_end(i)
                key = json.loads(text[i:end])
                i = ws(end)
                i = value(i + 1, path + (key,))      # skip ':'
                i = ws(i)
                if text[i] == ",":
                    i += 1
                    continue
                return i + 1
        if c == "[":
            i = ws(i + 1)
            if text[i] == "]":
                return i + 1
            k = 0
            while True:
                i = value(i, path + (k,))
                k += 1
                i = ws(i)
                if text[i] == ",":
                    i += 1
                    continue
                return i + 1
        if c == '"':
            end = string_end(i)
        else:
            m = re.compile(r"-?(?:\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?|true|false|null").match(text, i)
            if not m:
                raise ValueError(f"bad JSON at {i}")
            end = m.end()
        spans[path] = (i, end)
        return end
    value(0, ())
    return spans


def _detect_indent(text: str) -> Any:
    m = re.search(r"[\[{]\r?\n([ \t]+)\S", text)
    if not m:
        return None
    ws = m.group(1)
    return "\t" if ws.startswith("\t") else len(ws)


class PlistDocument(TreeDocument):
    fmt = "plist"

    def load(self, data: bytes) -> "PlistDocument":
        self.binary = data.startswith(BPLIST_MAGIC)
        self.root = plistlib.loads(data)
        return self

    def dumps(self) -> bytes:
        fmt = plistlib.FMT_BINARY if self.binary else plistlib.FMT_XML
        return plistlib.dumps(self.root, fmt=fmt, sort_keys=False)


_SECTION_RE = re.compile(r"^\s*\[([^\]]*)\]\s*$")


class IniDocument(Document):
    """INI/CFG edited line by line, so comments and spacing survive untouched."""

    fmt = "ini"
    COMMENTS = (";", "#", "//")

    def load(self, data: bytes) -> "IniDocument":
        text, self.encoding = decode_text(data, self.options.encoding)
        self.nl = "\r\n" if "\r\n" in text else "\n"
        self.lines = text.split(self.nl)
        return self

    def _parse(self) -> Iterable[tuple[int, str, str, str, str, str]]:
        """(line no, section, key, before value, value, after value)."""
        section = ""
        for i, line in enumerate(self.lines):
            m = _SECTION_RE.match(line)
            if m:
                section = m.group(1).strip()
                continue
            s = line.strip()
            if not s or s.startswith(self.COMMENTS):
                continue
            pos = [p for p in (line.find("="), line.find(":")) if p > 0]
            if not pos:
                continue
            cut = min(pos)
            key = line[:cut].strip()
            if not key:
                continue
            rest = line[cut + 1:]
            value = rest.strip()
            lead = rest[:len(rest) - len(rest.lstrip())]
            trail = rest[len(rest.rstrip()):]
            quote = ""
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                quote, value = value[0], value[1:-1]
            yield i, section, key, line[:cut + 1] + lead + quote, value, quote + trail

    def entries(self) -> list[Entry]:
        out = []
        for i, section, key, _b, value, _a in self._parse():
            path = f"[{section}] {key}" if section else key
            kind = infer_kind(value)
            shown: Any = value
            if kind == "int":
                shown = int(value)
            elif kind == "float":
                shown = float(value)
            elif kind == "bool":
                shown = value.strip().lower() in _TRUE
            out.append(Entry(path, key, shown, kind, (i, value)))
        return out

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        line_no = entry.ref[0]
        old_raw = entry.ref[1]
        for i, _s, _k, before, raw, after in self._parse():
            if i == line_no:
                self.lines[i] = before + _stored_text(value, kind, old_raw) + after
                return
        raise EditorError("line vanished")

    def dumps(self) -> bytes:
        return encode_text(self.nl.join(self.lines), self.encoding)


def _stored_text(value: Any, kind: str, old_raw: str = "") -> str:
    """How a value is written into a text format (INI/XML), keeping the old spelling of bools."""
    if kind == "bool":
        old = old_raw.strip()
        pairs = {"true": "false", "yes": "no", "on": "off"}
        for t_word, f_word in pairs.items():
            if old.lower() in (t_word, f_word):
                word = t_word if value else f_word
                if old.isupper():
                    return word.upper()
                if old[:1].isupper():
                    return word.capitalize()
                return word
        return "true" if value else "false"
    if kind == "null":
        return ""
    if kind == "float":
        return repr(float(value)) if not str(old_raw).strip().isdigit() else str(value)
    return str(value)


class XmlNode:
    __slots__ = ("tag", "parent", "attrs", "children", "text", "has_elements")

    def __init__(self, tag: str, parent: Optional["XmlNode"]):
        self.tag = tag
        self.parent = parent
        self.attrs: dict[str, tuple[str, int, int]] = {}   # name -> (raw value, start, end) inside the quotes
        self.children: list[XmlNode] = []
        self.text: Optional[tuple[int, int]] = None        # first text run (start, end)
        self.has_elements = False


_ATTR_RE = re.compile(r"""([^\s=/>]+)\s*=\s*("([^"]*)"|'([^']*)')""")


def _tag_end(text: str, lt: int) -> int:
    q = ""
    for j in range(lt + 1, len(text)):
        c = text[j]
        if q:
            if c == q:
                q = ""
        elif c in "\"'":
            q = c
        elif c == ">":
            return j
    return -1


def xml_scan(text: str) -> XmlNode:
    """Tiny XML scanner that records where every text and attribute value sits, so edits are spliced
    into the original text and everything else stays byte for byte."""
    n, i = len(text), 0
    root: Optional[XmlNode] = None
    cur: Optional[XmlNode] = None
    while i < n:
        lt = text.find("<", i)
        if lt < 0:
            break
        if cur is not None and lt > i and cur.text is None and text[i:lt].strip():
            cur.text = (i, lt)
        elif cur is not None and lt > i and cur.text is None and not cur.children and text.startswith("</", lt):
            cur.text = (i, lt)
        for opener, closer in (("<!--", "-->"), ("<![CDATA[", "]]>"), ("<?", "?>")):
            if text.startswith(opener, lt):
                e = text.find(closer, lt)
                if e < 0:
                    raise ValueError("unclosed " + opener)
                i = e + len(closer)
                break
        else:
            if text.startswith("<!", lt):
                e = text.find(">", lt)
                if e < 0:
                    raise ValueError("doctype")
                i = e + 1
                continue
            gt = _tag_end(text, lt)
            if gt < 0:
                raise ValueError("tag")
            inner = text[lt + 1:gt]
            if inner.startswith("/"):
                name = inner[1:].strip()
                if cur is None or cur.tag != name:
                    raise ValueError(f"mismatched </{name}>")
                if cur.text is None and not cur.has_elements and i == lt:
                    cur.text = (lt, lt)
                cur = cur.parent
                i = gt + 1
                if cur is None:
                    break
                continue
            self_close = inner.endswith("/")
            body = inner[:-1] if self_close else inner
            name = re.split(r"\s", body, maxsplit=1)[0]
            if not name:
                raise ValueError("empty tag")
            node = XmlNode(name, cur)
            for m in _ATTR_RE.finditer(body):
                q = m.group(2)
                start = lt + 1 + m.start() + m.group(0).index(q) + 1
                node.attrs[m.group(1)] = (q[1:-1], start, start + len(q) - 2)
            if cur is None:
                if root is not None:
                    raise ValueError("two roots")
                root = node
            else:
                cur.children.append(node)
                cur.has_elements = True
            i = gt + 1
            if not self_close:
                cur = node
            elif cur is None:
                break
            continue
    if root is None or cur is not None:
        raise ValueError("unclosed")
    rest = text[i:].strip()
    if rest and not rest.startswith("<!--"):
        raise ValueError("junk after root")
    return root


def xml_unescape(s: str) -> str:
    s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
    s = re.sub(r"&#(x?)([0-9a-fA-F]+);", lambda m: chr(int(m.group(2), 16 if m.group(1) else 10)), s)
    return s.replace("&amp;", "&")


def xml_escape(s: str, attr: bool = False) -> str:
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if attr else s


class XmlDocument(Document):
    """XML: texts and attributes are spliced into the original text (comments, layout, quotes stay)."""

    fmt = "xml"

    def load(self, data: bytes) -> "XmlDocument":
        self.head = b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b""
        raw = data[len(self.head):]
        m = re.match(rb"\s*<\?xml[^>]*encoding=[\"']([^\"']+)", raw[:200])
        self.encoding = m.group(1).decode("ascii", "replace") if m else "utf-8"
        try:
            self.text = raw.decode(self.encoding)
        except (LookupError, UnicodeDecodeError):
            self.encoding = "utf-8"
            self.text = raw.decode("utf-8", errors="replace")
        self.root = xml_scan(self.text)
        self.edits: dict[tuple[int, int], str] = {}
        return self

    @staticmethod
    def _label(el: XmlNode, idx: int, count: int) -> str:
        name = next((el.attrs[k][0] for k in ("name", "key", "id") if k in el.attrs), None)
        if name is not None:
            return f"{el.tag}[{name}]"
        return f"{el.tag}[{idx}]" if count > 1 else el.tag

    def entries(self) -> list[Entry]:
        out: list[Entry] = []

        def rec(el: XmlNode, path: str) -> None:
            for name, (raw, a, b) in el.attrs.items():
                val = xml_unescape(self.edits.get((a, b), raw))
                if name in ("name", "key", "id") and path.endswith(f"[{val}]"):
                    continue
                kind = infer_kind(val)
                out.append(Entry(f"{path}@{name}", name, _shown(val, kind), kind, (a, b, True, raw)))
            if el.text is not None:
                a, b = el.text
                val = xml_unescape(self.edits.get((a, b), self.text[a:b]))
                if not el.has_elements or val.strip():
                    kind = infer_kind(val)
                    key = next((el.attrs[k][0] for k in ("name", "key") if k in el.attrs), el.tag)
                    out.append(Entry(path, key if not el.has_elements else el.tag,
                                     _shown(val if kind == "str" else val.strip(), kind), kind, (a, b, False, val)))
            counts: dict[str, int] = {}
            for c in el.children:
                counts[c.tag] = counts.get(c.tag, 0) + 1
            seen: dict[str, int] = {}
            for c in el.children:
                seen[c.tag] = seen.get(c.tag, 0) + 1
                rec(c, f"{path}/{self._label(c, seen[c.tag], counts[c.tag])}")
        rec(self.root, self.root.tag)
        return out

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        a, b, is_attr, raw = entry.ref
        text = _stored_text(value, kind, raw)
        if is_attr:
            self.edits[(a, b)] = xml_escape(text, attr=True)
        else:
            lead = raw[:len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            self.edits[(a, b)] = lead + xml_escape(text) + trail

    def dumps(self) -> bytes:
        out = self.text
        for (a, b) in sorted(self.edits, reverse=True):
            out = out[:a] + self.edits[(a, b)] + out[b:]
        return self.head + out.encode(self.encoding, errors="xmlcharrefreplace")

    def save(self, *a, **kw):
        made = super().save(*a, **kw)
        self.load(self.path.read_bytes())
        return made


def _shown(text: str, kind: str) -> Any:
    s = text.strip()
    if kind == "int":
        return int(s)
    if kind == "float":
        return float(s)
    if kind == "bool":
        return s.lower() in _TRUE
    return text


class TextDocument(Document):
    fmt = "text"

    def load(self, data: bytes) -> "TextDocument":
        text, self.encoding = decode_text(data, self.options.encoding)
        self.nl = "\r\n" if "\r\n" in text else "\n"
        self.lines = text.split(self.nl)
        return self

    def entries(self) -> list[Entry]:
        return [Entry(f"#{i + 1}", str(i + 1), line, "str", i) for i, line in enumerate(self.lines)]

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        self.lines[entry.ref] = "" if value is None else str(value)

    def dumps(self) -> bytes:
        return encode_text(self.nl.join(self.lines), self.encoding)


class HexDocument(Document):
    """Bytes with offset edits and typed value search (int/float/string patterns)."""

    fmt = "hex"

    def load(self, data: bytes) -> "HexDocument":
        self.data = bytearray(data)
        return self

    def entries(self) -> list[Entry]:
        w = self.options.hex_width
        return [Entry(f"{off:08X}", f"{off:08X}", bytes(self.data[off:off + w]), "bytes", off)
                for off in range(0, len(self.data), w)]

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        off = int(entry.ref)
        old = self.data[off:off + self.options.hex_width]
        if len(value) != len(old):
            raise EditorError("length")
        self.data[off:off + len(value)] = value

    def patch(self, offset: int, raw: bytes) -> None:
        if offset < 0 or offset + len(raw) > len(self.data):
            raise EditorError("offset")
        old = bytes(self.data[offset:offset + len(raw)])
        if old == raw:
            return
        self.data[offset:offset + len(raw)] = raw
        self.changes.append((f"{offset:08X}", old.hex(" "), raw.hex(" ")))

    def dump_rows(self, start: int = 0, rows: int = 64) -> list[tuple[int, str, str]]:
        """(offset, hex, ascii) for the classic three-column view."""
        w = self.options.hex_width
        out = []
        for off in range(start, min(len(self.data), start + rows * w), w):
            chunk = bytes(self.data[off:off + w])
            out.append((off, chunk.hex(" "), "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)))
        return out

    def dumps(self) -> bytes:
        return bytes(self.data)


class SqliteDocument(Document):
    """SQLite save: one entry per cell; saving runs UPDATEs in one transaction on the real file."""

    fmt = "sqlite"

    def load(self, path: Path) -> "SqliteDocument":
        self.pending: dict[tuple[str, int, str], Any] = {}
        self._entries: list[Entry] = []
        uri = Path(path).resolve().as_uri() + "?mode=ro"
        con = sqlite3.connect(uri, uri=True)
        try:
            con.text_factory = lambda b: b.decode("utf-8", "replace")
            tables = [r[0] for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
            for table in tables:
                q = '"' + table.replace('"', '""') + '"'
                try:
                    cur = con.execute(f"SELECT rowid, * FROM {q} LIMIT ?", (self.options.sqlite_rows,))
                except sqlite3.DatabaseError:
                    # WITHOUT ROWID table: show, but read-only
                    cur = con.execute(f"SELECT NULL, * FROM {q} LIMIT ?", (self.options.sqlite_rows,))
                cols = [d[0] for d in cur.description][1:]
                for row in cur:
                    rowid = row[0]
                    for col, val in zip(cols, row[1:]):
                        path = f"{table}[{rowid if rowid is not None else '?'}].{col}"
                        self._entries.append(Entry(path, col, val, kind_of(val), (table, rowid, col),
                                                   rowid is not None))
        finally:
            con.close()
        self.tables = sorted({e.ref[0] for e in self._entries})
        return self

    def entries(self) -> list[Entry]:
        return list(self._entries)

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        if isinstance(value, _dt.datetime):
            value = value.isoformat()
        if isinstance(value, bool):
            value = int(value)
        self.pending[tuple(entry.ref)] = value
        for i, e in enumerate(self._entries):
            if e.ref == entry.ref:
                self._entries[i] = Entry(e.path, e.key, value, kind_of(value), e.ref, True)
                break

    def _write(self) -> None:
        con = sqlite3.connect(str(self.path), timeout=5)
        try:
            with con:
                for (table, rowid, col), value in self.pending.items():
                    q = '"' + table.replace('"', '""') + '"'
                    c = '"' + col.replace('"', '""') + '"'
                    con.execute(f"UPDATE {q} SET {c} = ? WHERE rowid = ?", (value, rowid))
        finally:
            con.close()
        self.pending.clear()

    def dumps(self) -> bytes:   # not used: SQLite is changed in place
        return Path(self.path).read_bytes()


# ----------------------------------------------------------------------------- registry

REG_SZ, REG_EXPAND_SZ, REG_BINARY, REG_DWORD, REG_MULTI_SZ, REG_QWORD = 1, 2, 3, 4, 7, 11


@dataclass
class RegValue:
    key: str
    name: str
    type: int
    data: Any


class WinRegBackend:
    """Real registry access via ``winreg`` (Windows only)."""

    ROOTS = {"HKEY_CURRENT_USER": "HKEY_CURRENT_USER", "HKCU": "HKEY_CURRENT_USER",
             "HKEY_LOCAL_MACHINE": "HKEY_LOCAL_MACHINE", "HKLM": "HKEY_LOCAL_MACHINE"}

    def __init__(self):
        import winreg  # noqa: F401  (raises ImportError elsewhere)
        self.winreg = winreg

    def _open(self, key: str, write: bool = False):
        root, _, sub = key.replace("/", "\\").partition("\\")
        hive = getattr(self.winreg, self.ROOTS.get(root.upper(), root.upper()))
        access = self.winreg.KEY_READ | (self.winreg.KEY_SET_VALUE if write else 0)
        return self.winreg.OpenKey(hive, sub, 0, access)

    def values(self, key: str, depth: int = 4) -> list[RegValue]:
        out: list[RegValue] = []
        try:
            h = self._open(key)
        except OSError:
            return out
        with h:
            i = 0
            while True:
                try:
                    name, data, typ = self.winreg.EnumValue(h, i)
                except OSError:
                    break
                if typ == REG_DWORD:
                    data = self._float(h, name, data)
                out.append(RegValue(key, name, typ, data))
                i += 1
            if depth > 0:
                j = 0
                subs = []
                while True:
                    try:
                        subs.append(self.winreg.EnumKey(h, j))
                    except OSError:
                        break
                    j += 1
                for s in subs:
                    out.extend(self.values(key.rstrip("\\/") + "\\" + s, depth - 1))
        return out

    def _float(self, handle: Any, name: str, data: int) -> Any:
        """v4.9.4: Unity keeps floats as a DWORD of eight bytes; ``winreg`` only reads the first four."""
        import ctypes
        raw, size = ctypes.create_string_buffer(8), ctypes.c_ulong(8)
        res = ctypes.windll.advapi32.RegQueryValueExW(ctypes.c_void_p(int(handle)), ctypes.c_wchar_p(name), None,
                                                      None, raw, ctypes.byref(size))
        return raw.raw if res == 0 and size.value == 8 else data

    def set(self, value: RegValue) -> None:
        if isinstance(value.data, bytes) and value.type == REG_DWORD:
            reg_saves.WindowsRegistry().write(value.key.replace("/", "\\"),
                                              reg_saves.Value(value.name, value.type, value.data))
            return
        with self._open(value.key, write=True) as h:
            self.winreg.SetValueEx(h, value.name, 0, value.type, value.data)


def registry_backend() -> Optional[Any]:
    if not sys.platform.startswith("win"):
        return None
    try:
        return WinRegBackend()
    except ImportError:
        return None


class RegistryDocument(Document):
    """The values below a registry key (Unity PlayerPrefs: strings are REG_BINARY ending in \\0)."""

    fmt = "registry"

    def __init__(self, key: str, backend: Any, options: Optional[Options] = None):
        super().__init__(None, options)
        self.key = key
        self.label = key
        self.backend = backend
        self.values = backend.values(key)
        self.pending: dict[tuple[str, str], RegValue] = {}

    @staticmethod
    def _decode(v: RegValue) -> tuple[Any, str]:
        if v.type == REG_DWORD and isinstance(v.data, bytes):
            return struct.unpack("<d", v.data)[0], "float"
        if v.type in (REG_DWORD, REG_QWORD):
            return int(v.data), "int"
        if v.type in (REG_SZ, REG_EXPAND_SZ):
            return str(v.data), "str"
        if v.type == REG_MULTI_SZ:
            return "\n".join(v.data or []), "str"
        if v.type == REG_BINARY and isinstance(v.data, (bytes, bytearray)):
            raw = bytes(v.data)
            if raw.endswith(b"\x00") and b"\x00" not in raw[:-1]:
                try:
                    return raw[:-1].decode("utf-8"), "str"     # Unity PlayerPrefs string
                except UnicodeDecodeError:
                    pass
            return raw, "bytes"
        return v.data, kind_of(v.data)

    def entries(self) -> list[Entry]:
        out = []
        base = self.key.rstrip("\\/")
        for v in self.values:
            cur = self.pending.get((v.key, v.name), v)
            value, kind = self._decode(cur)
            sub = v.key[len(base):].lstrip("\\/")
            name = v.name or "(Default)"
            path = (sub + "\\" + name) if sub else name
            out.append(Entry(path, name, value, kind, (v.key, v.name, v.type, v.data)))
        return out

    def _set(self, entry: Entry, value: Any, kind: str) -> None:
        key, name, typ, old = entry.ref
        if typ == REG_DWORD and isinstance(old, bytes):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeMismatch("float")
            data: Any = struct.pack("<d", float(value))
        elif typ == REG_DWORD:
            if not isinstance(value, int) or not 0 <= value <= 0xFFFFFFFF:
                if isinstance(value, int) and -0x80000000 <= value < 0:
                    value &= 0xFFFFFFFF
                else:
                    raise TypeMismatch("DWORD")
            data = value
        elif typ == REG_QWORD:
            if not isinstance(value, int):
                raise TypeMismatch("QWORD")
            data = value & 0xFFFFFFFFFFFFFFFF
        elif typ == REG_BINARY:
            if isinstance(value, (bytes, bytearray)):
                data = bytes(value)
            else:
                data = str(value).encode("utf-8") + b"\x00"
        elif typ == REG_MULTI_SZ:
            data = str(value).split("\n")
        else:
            data = "" if value is None else str(value)
        self.pending[(key, name)] = RegValue(key, name, typ, data)

    def save(self, backup_root: Optional[Path] = None, *, appid: int = 0, now: Optional[float] = None) -> Optional[Path]:
        made = None
        if self.options.backup and backup_root is not None:
            made = backup_registry(self.key, self.values, backup_root, appid=appid, keep=self.options.backup_keep,
                                   now=now)
        for v in self.pending.values():
            self.backend.set(v)
        self.values = self.backend.values(self.key)
        self.pending.clear()
        self.changes.clear()
        return made

    def dumps(self) -> bytes:
        return export_reg(self.key, self.values).encode("utf-16")


def export_reg(key: str, values: list[RegValue]) -> str:
    """The values as a ``.reg`` file (what ``reg import`` reads)."""
    lines = ["Windows Registry Editor Version 5.00", ""]
    by_key: dict[str, list[RegValue]] = {}
    for v in values:
        by_key.setdefault(v.key, []).append(v)
    for k in sorted(by_key) or [key]:
        lines.append(f"[{k}]")
        for v in by_key.get(k, []):
            name = "@" if not v.name else json.dumps(v.name, ensure_ascii=False)
            if v.type == REG_DWORD and not isinstance(v.data, bytes):
                lines.append(f"{name}=dword:{int(v.data) & 0xFFFFFFFF:08x}")
            elif v.type in (REG_SZ,):
                lines.append(f"{name}={json.dumps(str(v.data), ensure_ascii=False)}")
            else:
                if v.type == REG_QWORD:
                    raw = struct.pack("<Q", int(v.data) & 0xFFFFFFFFFFFFFFFF)
                elif v.type in (REG_EXPAND_SZ,):
                    raw = (str(v.data) + "\x00").encode("utf-16-le")
                elif v.type == REG_MULTI_SZ:
                    raw = ("\x00".join(v.data or []) + "\x00\x00").encode("utf-16-le")
                else:
                    raw = bytes(v.data or b"")
                tag = "hex" if v.type == REG_BINARY else f"hex({v.type:x})"
                lines.append(f"{name}={tag}:" + ",".join(f"{b:02x}" for b in raw))
        lines.append("")
    return "\r\n".join(lines)


# ----------------------------------------------------------------------------- opening

def file_stamp(path: Path) -> tuple[int, int, str]:
    try:
        st = Path(path).stat()
        with open(path, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        return int(st.st_size), int(st.st_mtime_ns), digest
    except OSError:
        return 0, 0, ""


def unwrap(data: bytes) -> tuple[bytes, str]:
    """gzip/zlib-packed save -> (unpacked bytes, "gzip"|"zlib"); anything else unchanged."""
    if data[:2] == b"\x1f\x8b":
        try:
            return gzip.decompress(data), "gzip"
        except (OSError, EOFError, zlib.error):
            return data, ""
    if len(data) > 2 and data[0] == 0x78 and data[1] in (0x01, 0x5E, 0x9C, 0xDA):
        try:
            return zlib.decompress(data), "zlib"
        except zlib.error:
            return data, ""
    return data, ""


def detect_format(path: Optional[Path], data: bytes, options: Optional[Options] = None) -> str:
    """Pick the format: own rules, then file extension (checked against the content), then sniffing."""
    options = options or Options()
    ext = Path(path).suffix.lower() if path is not None else ""
    own = parse_format_map(options.format_map).get(ext)
    if own:
        return own
    if data.startswith(SQLITE_MAGIC):
        return "sqlite"
    if data.startswith(BPLIST_MAGIC):
        return "plist"
    by_ext = EXTENSIONS.get(ext)
    if not looks_textual(data):
        return "hex"
    try:
        text, _ = decode_text(data, options.encoding)
    except (UnicodeDecodeError, LookupError):
        return "hex"
    s = text.lstrip("\ufeff \t\r\n")
    if by_ext == "plist" or (s.startswith("<?xml") and "<plist" in s[:400]) or s.startswith("<plist"):
        try:
            plistlib.loads(data)
            return "plist"
        except Exception:  # noqa: BLE001 - not a plist after all
            pass
    if s[:1] in "{[" or by_ext == "json":
        try:
            json.loads(text)
            return "json"
        except ValueError:
            pass
    if s.startswith("<"):
        try:
            xml_scan(text)
            return "xml"
        except ValueError:
            pass
    if by_ext in ("ini", "text"):
        return by_ext
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if lines:
        kv = sum(1 for ln in lines if _SECTION_RE.match(ln) or ("=" in ln and not ln.startswith(IniDocument.COMMENTS))
                 or ln.startswith(IniDocument.COMMENTS))
        if kv >= max(1, int(len(lines) * 0.8)) and any("=" in ln for ln in lines):
            return "ini"
    return "text"


def open_file(path: Path, options: Optional[Options] = None, *, fmt: str = "") -> Document:
    """Open a save file. ``fmt`` forces a format (``"hex"`` for the raw view)."""
    options = options or Options()
    path = Path(path)
    size = path.stat().st_size
    readonly = size > options.max_mb * 1024 * 1024
    raw = path.read_bytes()
    data, wrap = unwrap(raw) if options.decompress and fmt != "hex" else (raw, "")
    fmt = fmt or detect_format(path, data, options)
    if fmt == "sqlite" and wrap:
        fmt = "hex" if options.hex_fallback else ""
    doc: Document
    try:
        if fmt == "sqlite":
            doc = SqliteDocument(path, options).load(path)
        elif fmt == "json":
            doc = JsonDocument(path, options).load(data)
        elif fmt == "plist":
            doc = PlistDocument(path, options).load(data)
        elif fmt == "xml":
            doc = XmlDocument(path, options).load(data)
        elif fmt == "ini":
            doc = IniDocument(path, options).load(data)
        elif fmt == "text":
            doc = TextDocument(path, options).load(data)
        elif fmt == "hex" or (options.hex_fallback and fmt not in FORMATS):
            doc = HexDocument(path, options).load(data)
            fmt = "hex"
        else:
            raise EditorError(f"unknown format {fmt!r}")
    except (ValueError, UnicodeDecodeError, plistlib.InvalidFileException, sqlite3.DatabaseError) as exc:
        if not options.hex_fallback or fmt == "hex":
            raise EditorError(str(exc)) from exc
        doc = HexDocument(path, options).load(data)
    doc.wrap = wrap if doc.fmt != "sqlite" else ""
    doc.readonly = readonly
    doc.stamp = file_stamp(path)
    return doc


def open_registry(key: str, options: Optional[Options] = None, backend: Any = None) -> RegistryDocument:
    backend = backend or registry_backend()
    if backend is None:
        raise EditorError("registry only on Windows")
    return RegistryDocument(key, backend, options)


# ----------------------------------------------------------------------------- files of a game

@dataclass
class SaveFile:
    path: Path
    root: str          # the place it belongs to (shown as group)
    rel: str
    size: int = 0
    modified: float = 0.0
    fmt: str = ""      # guessed from the extension / first bytes ("" = unknown)


def guess_format(path: Path, options: Optional[Options] = None, sniff: int = 4096) -> str:
    """Cheap guess for the file list (does not parse the whole file)."""
    options = options or Options()
    ext = path.suffix.lower()
    own = parse_format_map(options.format_map).get(ext)
    if own:
        return own
    try:
        with open(path, "rb") as fh:
            head = fh.read(sniff)
    except OSError:
        return ""
    if head.startswith(SQLITE_MAGIC):
        return "sqlite"
    if head.startswith(BPLIST_MAGIC):
        return "plist"
    if head[:2] == b"\x1f\x8b" or (len(head) > 1 and head[0] == 0x78 and head[1] in (0x01, 0x5E, 0x9C, 0xDA)):
        return "gzip" if head[:2] == b"\x1f\x8b" else "zlib"
    if ext in EXTENSIONS:
        return EXTENSIONS[ext]
    if not looks_textual(head):
        return "hex"
    s = head.lstrip(b"\xef\xbb\xbf \t\r\n")[:1]
    if s in (b"{", b"["):
        return "json"
    if s == b"<":
        return "xml"
    return "text"


def list_files(save: Any, options: Optional[Options] = None, limit: int = 20000) -> list[SaveFile]:
    """Every file of a :class:`savegames.SaveSet` (cloud folder + Ludusavi places)."""
    options = options or Options()
    out: list[SaveFile] = []
    places: list[tuple[str, Path, str]] = []
    if getattr(save, "path", None) is not None:
        places.append(("Steam Cloud", Path(save.path), "dir"))
    for loc in getattr(save, "locations", []) or []:
        places.append((loc.portable or loc.path, Path(loc.path), loc.kind))
    seen: set[str] = set()
    for label, root, kind in places:
        if kind == "file" or root.is_file():
            items = [(root, root.name)] if root.is_file() else []
        else:
            items = []
            for dirpath, _dirs, files in os.walk(root):
                for f in files:
                    p = Path(dirpath) / f
                    items.append((p, p.relative_to(root).as_posix()))
        for p, rel in sorted(items, key=lambda x: x[1].lower()):
            key = str(p.resolve()) if p.exists() else str(p)
            if key in seen:
                continue
            seen.add(key)
            fmt = guess_format(p, options)
            if not options.list_all and fmt in ("", "hex") and p.suffix.lower() not in (".sav", ".save", ".dat"):
                if fmt == "":
                    continue
            try:
                st = p.stat()
            except OSError:
                continue
            out.append(SaveFile(p, label, rel, st.st_size, st.st_mtime, fmt))
            if len(out) >= limit:
                return out
    return out


# ----------------------------------------------------------------------------- search & replace

@dataclass
class Match:
    entry: Entry
    where: str          # "key" | "value"


def _matcher(query: str, options: Options) -> Callable[[str], bool]:
    flags = 0 if options.case else re.IGNORECASE
    if options.regex:
        rx = re.compile(query, flags)
        return (lambda s: rx.fullmatch(s) is not None) if options.whole else (lambda s: rx.search(s) is not None)
    if options.whole:
        return (lambda s: s == query) if options.case else (lambda s: s.lower() == query.lower())
    q = query if options.case else query.lower()
    return (lambda s: q in s) if options.case else (lambda s: q in s.lower())


def search(entries: Iterable[Entry], query: str, options: Optional[Options] = None) -> list[Match]:
    options = options or Options()
    if not query:
        return []
    try:
        ok = _matcher(query, options)
    except re.error as exc:
        raise EditorError(str(exc)) from exc
    out = []
    for e in entries:
        if options.keys and ok(e.path):
            out.append(Match(e, "key"))
        elif options.values and ok(e.text()):
            out.append(Match(e, "value"))
    return out


def replace_text(old: str, query: str, new: str, options: Options) -> str:
    flags = 0 if options.case else re.IGNORECASE
    if options.whole:
        return new
    if options.regex:
        return re.sub(query, new, old, flags=flags)
    return re.sub(re.escape(query), lambda _m: new, old, flags=flags)


def replace_all(doc: Document, query: str, new: str, options: Optional[Options] = None) -> tuple[int, list[str]]:
    """Replace in every matching *value*. Returns (changed, errors)."""
    options = options or doc.options
    if not query:
        return 0, []
    only_values = Options(**{**options.__dict__, "keys": False, "values": True})
    changed, errors = 0, []
    for m in search(doc.entries(), query, only_values):
        e = m.entry
        if not e.editable:
            continue
        text = replace_text(e.text(), query, new, options)
        if text == e.text():
            continue
        try:
            doc.set(e, text)
            changed += 1
        except EditorError as exc:
            errors.append(f"{e.path}: {exc}")
    return changed, errors


# ----------------------------------------------------------------------------- hex value search

def encode_needle(text: str, typ: str = "auto", endian: str = "little") -> list[tuple[str, bytes]]:
    """What a typed value looks like in bytes -> [(label, bytes)]. ``auto`` tries every fitting type."""
    e = "<" if endian == "little" else ">"
    s = text.strip()
    out: list[tuple[str, bytes]] = []

    def add(label: str, fmt: str, value: Any) -> None:
        try:
            out.append((label, struct.pack(e + fmt, value)))
        except struct.error:
            pass
    if typ == "hex":
        return [("hex", bytes.fromhex(re.sub(r"[\s:]", "", s)))]
    if typ in ("auto", "utf8"):
        if typ == "utf8" or not _INT_RE.match(s):
            out.append(("utf8", s.encode("utf-8")))
    if typ in ("auto", "utf16") and (typ == "utf16" or not _INT_RE.match(s)):
        out.append(("utf16", s.encode("utf-16-le" if endian == "little" else "utf-16-be")))
    if _INT_RE.match(s):
        n = int(s)
        for label, fmt, lo, hi in (("int8", "b", -128, 255), ("int16", "h", -32768, 65535),
                                   ("int32", "i", -2**31, 2**32 - 1), ("int64", "q", -2**63, 2**64 - 1)):
            if typ in ("auto", label) and lo <= n <= hi:
                add(label, fmt.upper() if n > {"b": 127, "h": 32767, "i": 2**31 - 1, "q": 2**63 - 1}[fmt] else fmt, n)
    if _FLOAT_RE.match(s.replace(",", ".")):
        f = float(s.replace(",", "."))
        if typ in ("auto", "float"):
            add("float", "f", f)
        if typ in ("auto", "double"):
            add("double", "d", f)
    if typ not in ("auto",) and not out:
        raise EditorError(f"{s!r} is not {typ}")
    return out


def find_bytes(data: bytes, needle: bytes, limit: int = 10000) -> list[int]:
    out, start = [], 0
    if not needle:
        return out
    while len(out) < limit:
        i = data.find(needle, start)
        if i < 0:
            break
        out.append(i)
        start = i + 1
    return out


def hex_search(doc: HexDocument, text: str, typ: str = "auto") -> list[tuple[int, str, bytes]]:
    """(offset, type label, bytes) for every place the value occurs."""
    hits = []
    for label, needle in encode_needle(text, typ, doc.options.endian):
        for off in find_bytes(bytes(doc.data), needle):
            hits.append((off, label, needle))
    hits.sort()
    return hits


def hex_replace(doc: HexDocument, offset: int, label: str, new_text: str) -> bytes:
    """Write ``new_text`` encoded like ``label`` at ``offset`` (same byte length for strings)."""
    enc = dict(encode_needle(new_text, label, doc.options.endian))
    raw = enc.get(label)
    if raw is None:
        raise EditorError(label)
    old_len = {"int8": 1, "int16": 2, "int32": 4, "int64": 8, "float": 4, "double": 8}.get(label)
    if old_len and len(raw) != old_len:
        raise EditorError("length")
    doc.patch(offset, raw)
    return raw


def compare_snapshots(before: bytes, after: bytes, limit: int = 5000) -> list[tuple[int, int, int]]:
    """Bytes that differ between two copies of a save: (offset, old, new) – find where a value lives."""
    out = []
    for i, (a, b) in enumerate(zip(before, after)):
        if a != b:
            out.append((i, a, b))
            if len(out) >= limit:
                break
    return out


# ----------------------------------------------------------------------------- backups

def _stamp(now: float) -> str:
    return time.strftime("%Y%m%d-%H%M%S", time.localtime(now))


def _safe_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name)[:80] or "file"


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path = Path(path)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.edit.tmp")
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        try:
            shutil.copymode(path, tmp)
        except OSError:
            pass
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def backup_file(path: Path, root: Path, *, appid: int = 0, keep: int = 20, now: Optional[float] = None) -> Path:
    """Copy ``path`` to ``root/<appid>/<stamp>-<name>`` (+ sidecar ``.json``); prune to ``keep``."""
    now = time.time() if now is None else now
    folder = Path(root) / (str(appid) if appid else "files")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{_stamp(now)}-{_safe_name(Path(path).name)}"
    n = 1
    while target.exists() or target.with_name(target.name + SIDE).exists():
        n += 1
        target = folder / f"{_stamp(now)}-{n}-{_safe_name(Path(path).name)}"
    shutil.copy2(path, target)
    extra = []
    for suffix in ("-wal", "-shm"):
        side = Path(str(path) + suffix)
        if side.is_file():
            shutil.copy2(side, Path(str(target) + suffix))
            extra.append(suffix)
    meta = {"original": str(Path(path).resolve()), "appid": appid, "created": now, "size": target.stat().st_size,
            "tool": "Steam Idle Automation save editor", "kind": "file"}
    if extra:
        meta["sidecars"] = extra
    (target.with_name(target.name + SIDE)).write_text(json.dumps(meta, indent=1, sort_keys=True), encoding="utf-8")
    if keep > 0:
        prune(folder, keep)
    return target


def backup_registry(key: str, values: list[RegValue], root: Path, *, appid: int = 0, keep: int = 20,
                    now: Optional[float] = None) -> Path:
    now = time.time() if now is None else now
    folder = Path(root) / (str(appid) if appid else "files")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{_stamp(now)}-registry.reg"
    n = 1
    while target.exists():
        n += 1
        target = folder / f"{_stamp(now)}-{n}-registry.reg"
    target.write_bytes(export_reg(key, values).encode("utf-16"))
    meta = {"original": key, "appid": appid, "created": now, "kind": "registry",
            "tool": "Steam Idle Automation save editor"}
    target.with_name(target.name + SIDE).write_text(json.dumps(meta, indent=1, sort_keys=True), encoding="utf-8")
    if keep > 0:
        prune(folder, keep)
    return target


@dataclass
class EditBackup:
    path: Path
    original: str
    created: float
    kind: str = "file"
    size: int = 0


def list_edit_backups(root: Path, appid: int = 0) -> list[EditBackup]:
    folder = Path(root) / (str(appid) if appid else "files")
    out = []
    if not folder.is_dir():
        return out
    for side in folder.glob("*" + SIDE):
        try:
            meta = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        target = side.with_name(side.name[:-len(SIDE)])
        if not target.is_file():
            continue
        out.append(EditBackup(target, str(meta.get("original", "")), float(meta.get("created", 0) or 0),
                              str(meta.get("kind", "file")), int(meta.get("size", 0) or 0)))
    out.sort(key=lambda b: (b.created, b.path.name), reverse=True)
    return out


def prune(folder: Path, keep: int) -> list[Path]:
    items = list_edit_backups(folder.parent, int(folder.name) if folder.name.isdigit() else 0)
    gone = []
    for b in items[keep:]:
        for p in (b.path, b.path.with_name(b.path.name + SIDE), Path(str(b.path) + "-wal"), Path(str(b.path) + "-shm")):
            try:
                p.unlink()
                if p == b.path:
                    gone.append(p)
            except OSError:
                pass
    return gone


def restore_backup(item: EditBackup, *, target: Optional[Path] = None) -> Path:
    """Copy a file backup back to where it came from (registry backups: only the key they were made of)."""
    if item.kind == "registry":
        reg, parts = reg_saves.registry(), reg_saves.split_key(item.original.replace("/", "\\"))
        if reg is None or not parts:
            raise EditorError("no registry")
        rules = [reg_saves.Rule(tuple(parts))]
        try:
            done = reg_saves.apply(reg_saves.plan([item.path.read_bytes()], rules), rules, reg)
        except (OSError, reg_saves.BadFile) as exc:
            raise EditorError(str(exc)) from exc
        if done.problems:
            raise EditorError("; ".join(done.problems))
        return item.path
    dest = Path(target or item.original)
    if not str(dest):
        raise EditorError("no original path")
    dest.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_bytes(dest, item.path.read_bytes())
    for suffix in ("-wal", "-shm"):
        side = Path(str(item.path) + suffix)
        live = Path(str(dest) + suffix)
        if side.is_file():
            shutil.copy2(side, live)
        elif live.exists():
            try:
                live.unlink()
            except OSError:
                pass
    return dest


def restore_last(root: Path, original: Path, appid: int = 0) -> Optional[Path]:
    """Undo the last save of ``original`` (newest backup of exactly that file)."""
    want = str(Path(original).resolve())
    for b in list_edit_backups(root, appid):
        if b.kind == "file" and b.original == want:
            return restore_backup(b)
    return None


# ----------------------------------------------------------------------------- diff for the confirm dialog

def describe_changes(doc: Document, limit: int = 200) -> str:
    lines = []
    for path, old, new in doc.changes[:limit]:
        lines.append(f"{path}: {old}  →  {new}")
    if len(doc.changes) > limit:
        lines.append(f"… +{len(doc.changes) - limit}")
    return "\n".join(lines)


def b64_view(value: str) -> Optional[str]:
    """Many saves hide JSON in base64 – show the decoded text when it is readable."""
    s = str(value).strip()
    if len(s) < 8 or len(s) % 4 or not re.fullmatch(r"[A-Za-z0-9+/=]+", s):
        return None
    try:
        raw = base64.b64decode(s, validate=True)
    except (binascii.Error, ValueError):
        return None
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None
    return text if looks_textual(raw) else None


__all__ = [n for n in dir() if not n.startswith("_") and n not in ("annotations",)]
_unused = io  # keep import for type checkers of older versions
