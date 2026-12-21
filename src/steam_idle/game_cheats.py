"""Plain-text savegame values and cheat menu (v4.0.1).

Pure logic without any window code, so the Tk window, a later Qt window and the Flutter app
(``flutter_preview/lib/core/game_cheats.dart`` mirrors this file) all use the same rules.

Everything a game needs is described in ``game_cheats.json`` (the Flutter app ships an identical copy):
which save files, how to read them (``codec``), the values in plain words, ready-made cheats, and the
codes, console commands and launch options the game has itself. A new game is usually only a new entry
there; people can add their own file with the same layout (option ``cheats_own_file``).

Only offline saves: games with online accounts or anti-cheat are in ``blocked`` and stay locked.
"""
from __future__ import annotations

import base64
import fnmatch
import gzip
import json
import math
import re
import struct
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Optional
from urllib.parse import quote, unquote

from . import save_editor
from .save_editor import EditorError

DEFINITIONS = Path(__file__).with_name("game_cheats.json")
SUGGEST_URL = "https://github.com/rheinwolf/steam-idle-automation/discussions"

DEFAULTS = {
    "cheats_prefer": True,         # „Edit save" opens the plain view first when the game supports it
    "cheats_only_library": False,  # list only games of the own library
    "cheats_confirm": True,        # list the changes and ask before writing
    "cheats_verify": True,         # read the file again after writing and compare every value
    "cheats_clamp": True,          # keep values inside the range the game can handle
    "cheats_check_running": True,  # refuse to write while the game is running
    "cheats_group_digits": True,   # 1.000.000 instead of 1000000
    "cheats_mod_updates": True,    # ask GitHub for the newest mod version when a game is opened
    "cheats_own_file": "",         # own game descriptions (same layout as game_cheats.json)
}


def options_from(obj: Any) -> dict:
    get = obj.get if isinstance(obj, dict) else (lambda k, d=None: getattr(obj, k, d))
    out: dict = {}
    for key, default in DEFAULTS.items():
        value = get(key, default)
        out[key] = str(value or "").strip() if isinstance(default, str) else bool(value)
    return out


# ----------------------------------------------------------------------------- definitions

class Definitions:
    """The parsed ``game_cheats.json`` (plus own games)."""

    def __init__(self, data: dict):
        self.games: list[dict] = list(data.get("games", []))
        self.blocked: dict[int, str] = {int(k): str(v) for k, v in data.get("blocked", {}).items()}
        self.anticheat: list[str] = [str(x).lower() for x in data.get("anticheat_folders", [])]
        self.texts: dict[str, dict[str, str]] = data.get("texts", {})
        self.errors: list[str] = []

    @classmethod
    def load(cls, path: Optional[Path] = None, own: str = "") -> "Definitions":
        d = cls(json.loads(Path(path or DEFINITIONS).read_text(encoding="utf-8")))
        if own:
            d.add_own(Path(own).expanduser())
        return d

    def add_own(self, path: Path) -> int:
        """Add games from an own file; broken entries are skipped and named in ``errors``."""
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            games = data["games"] if isinstance(data, dict) else data
            if not isinstance(games, list):
                raise ValueError("games is not a list")
        except (OSError, ValueError, KeyError) as exc:
            self.errors.append(f"{path.name}: {exc}")
            return 0
        added = 0
        for g in games:
            problem = check_game(g)
            if not problem and any(int(a) in self.blocked for a in g["appids"]):
                problem = "online game (locked)"
            if problem:
                self.errors.append(f"{g.get('name', '?') if isinstance(g, dict) else '?'}: {problem}")
                continue
            g = {k: v for k, v in g.items() if k != "mods"}     # programs only come from the built-in list
            ids = {int(a) for a in g["appids"]}
            self.games = [x for x in self.games if not ids & set(x["appids"])] + [g]
            added += 1
        for key, langs in (data.get("texts", {}) if isinstance(data, dict) else {}).items():
            if isinstance(langs, dict):
                self.texts.setdefault(str(key), {str(k): str(v) for k, v in langs.items()})
        return added

    def game(self, appid: int) -> Optional[dict]:
        return next((g for g in self.games if appid in g["appids"]), None)

    def text(self, key: str, lang: str = "en", **args: Any) -> str:
        """Text in ``lang`` (English as fallback, the key itself when nobody wrote a text)."""
        langs = self.texts.get(key, {})
        s = langs.get(lang) or langs.get(lang.split("-")[0]) or langs.get("en") or key
        for k, v in args.items():
            s = s.replace("{" + k + "}", str(v))
        return s

    def item_text(self, item: dict, key: str, lang: str = "en", group: bool = True) -> str:
        """Text ``item[key]`` with the values from ``item["args"]``: ``{"what": "@f_money", "x": 1000}``."""
        args = {}
        for k, v in {**item.get("args", {}), **item.get(key + "_args", {})}.items():
            if isinstance(v, str) and v.startswith("@"):
                v = self.text(v[1:], lang)
            elif isinstance(v, (int, float)):
                v = format_number(v, lang, group)
            args[k] = v
        return self.text(item.get(key, ""), lang, **args) if item.get(key) else ""

    def lock_reason(self, appid: int, install_dir: Optional[Path] = None) -> str:
        """``"online"`` / ``"anticheat"`` when the saves must not be changed, else ``""``."""
        if appid in self.blocked:
            return self.blocked[appid]
        if install_dir is not None and self.anticheat:
            try:
                names = {p.name.lower() for p in Path(install_dir).iterdir()}
            except OSError:
                return ""
            if any(n.startswith(a) for n in names for a in self.anticheat):
                return "anticheat"
        return ""


def menu_label(lang: str = "en") -> str:
    """Name of the button that opens the menu."""
    return Definitions.load().text("menu", lang)


CODECS = ("scs", "cookie", "geometrydash", "godot", "document", "bytes")
KINDS = ("int", "float", "bits")
# only plain web pages: a shared file must not be able to start anything else
_LINK = re.compile(r"^https://[A-Za-z0-9.-]+(/[A-Za-z0-9._~/?=%#-]*)?\Z")


def check_game(g: Any) -> str:
    """``""`` when a description is usable, else what is wrong with it."""
    try:
        if not g["name"] or not g["appids"] or not all(isinstance(a, int) for a in g["appids"]):
            return "name/appids"
        if g.get("fields") or g.get("cheats"):
            if g.get("codec") not in CODECS:
                return f"codec {g.get('codec')!r}"
            if not g.get("files"):
                return "files"
        ids = set()
        for f in g.get("fields", []):
            if f.get("kind", "int") not in KINDS or not isinstance(f["ref"], dict):
                return f"field {f.get('id')!r}"
            ids.add(f["id"])
        for c in g.get("cheats", []):
            for s in c.get("set", []):
                if s["field"] not in ids or s.get("op", "set") not in ("set", "add", "mul", "max"):
                    return f"cheat {c.get('id')!r}"
        if not all(isinstance(u, str) and _LINK.match(u) for u in g.get("links", [])):
            return "links"
        for t in g.get("codes", []):
            if not t["code"] or not t["effect"]:
                return "codes"
    except (KeyError, TypeError, AttributeError) as exc:
        return f"missing {exc}"
    return ""


# ----------------------------------------------------------------------------- numbers

_GROUPED = re.compile(r"^[+-]?\d{1,3}(?:[.,'\u2019\u00a0\u202f ]\d{3})+$")
_UNITS = {"k": 1e3, "m": 1e6, "mio": 1e6, "mio.": 1e6, "mrd": 1e9, "mrd.": 1e9, "b": 1e9}
_COMMA_LANGS = ("en", "ja", "zh-CN", "zh-TW", "ko", "hi", "ar")


def parse_number(text: str, kind: str = "int") -> float | int:
    """What a person types: ``1.000.000``, ``1,5 Mio``, ``2e30``. Raises ValueError."""
    s = str(text).strip().lower()
    unit = 1.0
    m = re.match(r"^(.*?\d)\s*([a-z.]+)$", s)
    if m and m.group(2) in _UNITS:
        s, unit = m.group(1), _UNITS[m.group(2)]
    if _GROUPED.match(s):
        s = re.sub(r"[.,'\u2019\u00a0\u202f ]", "", s)
    s = s.replace(",", ".")
    if not re.match(r"^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?$", s):
        raise ValueError(text)
    if kind != "float" and unit == 1.0 and re.match(r"^[+-]?\d+$", s):
        return int(s)
    value = float(s) * unit
    if not math.isfinite(value):
        raise ValueError(text)
    if kind == "float":
        return value
    if value != int(value):
        raise ValueError(text)
    return int(value)


def format_number(value: float | int, lang: str = "en", group: bool = True) -> str:
    if isinstance(value, float) and abs(value) >= 1e15:
        return f"{value:.4g}".replace("e+", "e")
    if isinstance(value, float) and value != int(value):
        s = f"{value:,.2f}"
    else:
        s = f"{int(value):,}"
    if not group:
        return s.replace(",", "")
    if lang in _COMMA_LANGS:
        return s
    sep = "\u00a0" if lang in ("fr", "pl", "ru", "uk") else "."
    return s.replace(",", "\0").replace(".", ",").replace("\0", sep)


def _js_number(x: float | int) -> str:
    """A number the way JavaScript prints it."""
    if x == int(x) and abs(x) < 1e21:
        return str(int(x))
    return repr(float(x))


# ----------------------------------------------------------------------------- codecs

class Codec:
    """Reads one kind of save. ``get``/``set`` work on the ``ref`` of a field, ``dumps`` packs it again."""

    def __init__(self, data: bytes):
        raise NotImplementedError

    def get(self, ref: dict) -> float | int:
        raise NotImplementedError

    def set(self, ref: dict, value: float | int) -> None:
        raise NotImplementedError

    def fill(self, spec: dict) -> int:
        """Set many values at once (``{"units": […], "attrs": […], "value": 0}``) -> how many changed."""
        raise EditorError("not supported")

    def plain(self) -> bytes:
        """The unpacked content (used to check that packing loses nothing)."""
        raise NotImplementedError

    def dumps(self) -> bytes:
        raise NotImplementedError


# -- Euro Truck Simulator 2 / American Truck Simulator

_SCS_KEY = bytes.fromhex("2A5FCB1791D22FB60245B3D8369ED0B2C27371563FBF1F3C9EDF6B11825A5D0A")
_BSII_FIXED = {0x03: 8, 0x05: 4, 0x07: 8, 0x09: 12, 0x11: 12, 0x17: 16, 0x25: 4, 0x27: 4, 0x29: 2, 0x2B: 2,
               0x2F: 4, 0x31: 8, 0x33: 8, 0x35: 1, 0x37: 4}
_BSII_NUMBER = {0x05: "<f", 0x25: "<i", 0x27: "<I", 0x29: "<h", 0x2B: "<H", 0x2F: "<I", 0x31: "<q", 0x33: "<Q"}


def _aes_cbc(data: bytes, iv: bytes, encrypt: bool) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    c = Cipher(algorithms.AES(_SCS_KEY), modes.CBC(iv))
    op = c.encryptor() if encrypt else c.decryptor()
    return op.update(data) + op.finalize()


class ScsCodec(Codec):
    """``game.sii``: encrypted (``ScsC``), binary (``BSII``) or text (``SiiNunit``); kept in the form it had."""

    def __init__(self, data: bytes):
        self.head = b""
        if data[:4] == b"ScsC":
            if len(data) < 72 or (len(data) - 56) % 16:
                raise EditorError("damaged save")
            self.head = data[:56]
            packed = _aes_cbc(data[56:], data[36:52], False)
            data = zlib.decompressobj().decompress(packed)
            if len(data) != struct.unpack_from("<I", self.head, 52)[0]:
                raise EditorError("damaged save")
        self.buf = bytearray(data)
        self.units: list[tuple[str, dict[str, tuple[int, int, int]]]] = []
        self.binary = data[:4] == b"BSII"
        if self.binary:
            try:
                self._parse()
            except (struct.error, IndexError, KeyError, UnicodeDecodeError) as exc:
                raise EditorError(f"unknown save layout ({exc})") from exc
        elif not data.lstrip(b"\xef\xbb\xbf")[:8] == b"SiiNunit":
            raise EditorError("not a truck simulator save")

    # binary layout: struct definitions (type 0) followed by data blocks; numbers have a fixed size
    def _u32(self, p: int) -> int:
        return struct.unpack_from("<I", self.buf, p)[0]

    def _name(self, p: int) -> tuple[str, int]:
        n = self._u32(p)
        return self.buf[p + 4:p + 4 + n].decode("utf-8"), p + 4 + n

    def _id(self, p: int) -> int:
        n = self.buf[p]
        return p + 1 + (8 if n == 255 else 8 * n)

    def _skip(self, p: int, t: int) -> int:
        place = 32 if self.version >= 2 else 28
        if t == 0x01:
            return p + 4 + self._u32(p)
        if t in (0x39, 0x3B, 0x3D):
            return self._id(p)
        if t == 0x19:
            return p + place
        if t in _BSII_FIXED:
            return p + _BSII_FIXED[t]
        n, p = self._u32(p), p + 4
        if t == 0x02:
            for _ in range(n):
                p += 4 + self._u32(p)
            return p
        if t in (0x3A, 0x3C, 0x3E):
            for _ in range(n):
                p = self._id(p)
            return p
        if t == 0x1A:
            return p + n * place
        return p + n * _BSII_FIXED[t - 1]     # KeyError = a type this reader does not know

    def _parse(self) -> None:
        self.version = self._u32(4)
        p, defs = 8, {}
        while p < len(self.buf):
            block, p = self._u32(p), p + 4
            if block == 0:
                valid, p = self.buf[p], p + 1
                if not valid:
                    break
                sid = self._u32(p)
                name, p = self._name(p + 4)
                fields = []
                while True:
                    t, p = self._u32(p), p + 4
                    if t == 0:
                        break
                    fname, p = self._name(p)
                    if t == 0x37:                         # enum: value + name list
                        n, p = self._u32(p), p + 4
                        for _ in range(n):
                            p += 8 + self._u32(p + 4)
                    fields.append((t, fname))
                defs[sid] = (name, fields)
            else:
                name, fields = defs[block]
                p = self._id(p)
                attrs = {}
                for t, fname in fields:
                    end = self._skip(p, t)
                    attrs[fname] = (t, p, end)
                    p = end
                self.units.append((name, attrs))
        if p > len(self.buf):
            raise IndexError("past the end")

    # text layout
    def _text_units(self, unit: str) -> list[tuple[int, int]]:
        return [(m.start(1), m.end(1)) for m in
                re.finditer(rb"(?m)^\s*" + re.escape(unit.encode()) + rb"\s*:\s*[^\s{]+\s*\{([^}]*)\}", bytes(self.buf))]

    @staticmethod
    def _text_number(raw: bytes) -> float | int:
        s = raw.decode("ascii")
        if s.startswith("&"):
            return struct.unpack(">f", bytes.fromhex(s[1:]))[0]
        return float(s) if re.search(r"[.eE]", s) else int(s)

    _VALUE = rb"\s*:\s*(&[0-9a-fA-F]{8}|[-+0-9.eE]+)[ \t]*(?=\r?$)"

    def _numbers(self, unit: str, attr: str) -> list[tuple[str, int, int]]:
        """(format, start, end) of every number ``unit.attr`` (arrays: every element)."""
        out: list[tuple[str, int, int]] = []
        if self.binary:
            for name, attrs in self.units:
                if name != unit or attr not in attrs:
                    continue
                t, a, b = attrs[attr]
                if t in _BSII_NUMBER:
                    out.append((_BSII_NUMBER[t], a, b))
                elif t - 1 in _BSII_NUMBER:
                    size = _BSII_FIXED[t - 1]
                    out += [(_BSII_NUMBER[t - 1], q, q + size) for q in range(a + 4, b, size)]
            return out
        for a, b in self._text_units(unit):
            body = bytes(self.buf[a:b])
            items = list(re.finditer(rb"(?m)^\s*" + re.escape(attr.encode()) + rb"\[\d+\]" + self._VALUE, body)) or \
                list(re.finditer(rb"(?m)^\s*" + re.escape(attr.encode()) + self._VALUE, body))
            out += [("text", a + m.start(1), a + m.end(1)) for m in items]
        return out

    def _read(self, fmt: str, a: int, b: int) -> float | int:
        raw = bytes(self.buf[a:b])
        return self._text_number(raw) if fmt == "text" else struct.unpack(fmt, raw)[0]

    def _write(self, fmt: str, a: int, b: int, value: float | int) -> None:
        if fmt == "text":
            old = bytes(self.buf[a:b])
            if old.startswith(b"&"):
                new = b"&" + struct.pack(">f", float(value)).hex().encode()
            else:
                new = str(int(value)).encode() if value == int(value) else repr(float(value)).encode()
        else:
            new = struct.pack(fmt, float(value) if fmt == "<f" else int(value))
        self.buf[a:b] = new

    def get(self, ref: dict) -> float | int:
        spots = self._numbers(ref["unit"], ref["attr"])
        if not spots:
            raise KeyError(ref["attr"])
        return self._read(*spots[0])

    def set(self, ref: dict, value: float | int) -> None:
        spots = self._numbers(ref["unit"], ref["attr"])
        if not spots:
            raise KeyError(ref["attr"])
        self._write(*spots[0], value)

    def fill(self, spec: dict) -> int:
        spots = sorted({s for u in spec["units"] for a in spec["attrs"] for s in self._numbers(u, a)},
                       key=lambda s: -s[1])
        n = 0
        for s in spots:                                   # back to front: text numbers may change length
            if self._read(*s) != spec["value"]:
                self._write(*s, spec["value"])
                n += 1
        return n

    def plain(self) -> bytes:
        return bytes(self.buf)

    def dumps(self) -> bytes:
        if not self.head:
            return bytes(self.buf)
        packed = zlib.compress(bytes(self.buf))
        pad = 16 - len(packed) % 16
        packed += bytes([pad]) * pad
        head = self.head[:52] + struct.pack("<I", len(self.buf))
        return head + _aes_cbc(packed, head[36:52], True)


# -- Cookie Clicker

class CookieCodec(Codec):
    """``save.txt``: base64 with ``!END!``, sections split by ``|``, values by ``;``."""

    END = "!END!"

    def __init__(self, data: bytes):
        raw = data.decode("ascii").strip()
        self.escaped = "%" in raw
        text = unquote(raw) if self.escaped else raw
        if not text.endswith(self.END):
            raise EditorError("not a Cookie Clicker save")
        self.sections = base64.b64decode(text[:-len(self.END)], validate=True).decode("utf-8").split("|")
        if len(self.sections) < 6 or len(self.sections[4].split(";")) < 44:
            raise EditorError("unknown Cookie Clicker version")
        float(self.sections[4].split(";")[0])

    def get(self, ref: dict) -> float | int:
        return float(self.sections[ref["section"]].split(";")[ref["index"]] or 0)

    def set(self, ref: dict, value: float | int) -> None:
        parts = self.sections[ref["section"]].split(";")
        parts[ref["index"]] = _js_number(value)
        self.sections[ref["section"]] = ";".join(parts)

    def plain(self) -> bytes:
        return "|".join(self.sections).encode("utf-8")

    def dumps(self) -> bytes:
        text = base64.b64encode(self.plain()).decode("ascii") + self.END
        return (quote(text, safe="@*_+-./") if self.escaped else text).encode("ascii")


# -- Geometry Dash

class GeometryDashCodec(Codec):
    """``CCGameManager.dat``: every byte XOR 11, URL-safe base64, gzip, then a small XML dialect."""

    def __init__(self, data: bytes):
        text = bytes(b ^ 11 for b in data).rstrip(b"\x00")
        self.pad = text.endswith(b"=")
        try:
            raw = base64.urlsafe_b64decode(text + b"=" * (-len(text) % 4))
            self.xml = zlib.decompressobj(47).decompress(raw).decode("utf-8", "surrogateescape")
        except (ValueError, zlib.error) as exc:
            raise EditorError("not a Geometry Dash save (Windows format)") from exc
        if "<k>GS_value</k>" not in self.xml:
            raise EditorError("no player values in this save")

    def _find(self, ref: dict) -> tuple[Optional[re.Match], int]:
        m = re.search(r"<k>" + re.escape(ref["dict"]) + r"</k>\s*<d>", self.xml)
        if not m:
            raise KeyError(ref["dict"])
        end = self.xml.find("</d>", m.end())
        hit = re.compile(r"<k>" + re.escape(ref["key"]) + r"</k>\s*<([a-z])>([^<]*)</\1>").search(
            self.xml, m.end(), end)
        return hit, m.end()

    def get(self, ref: dict) -> float | int:
        hit, _ = self._find(ref)
        return int(hit.group(2)) if hit else 0

    def set(self, ref: dict, value: float | int) -> None:
        hit, start = self._find(ref)
        if hit:
            self.xml = self.xml[:hit.start(2)] + str(int(value)) + self.xml[hit.end(2):]
        else:
            self.xml = f"{self.xml[:start]}<k>{ref['key']}</k><s>{int(value)}</s>{self.xml[start:]}"

    def plain(self) -> bytes:
        return self.xml.encode("utf-8", "surrogateescape")

    def dumps(self) -> bytes:
        text = base64.urlsafe_b64encode(gzip.compress(self.plain(), mtime=0))
        if not self.pad:
            text = text.rstrip(b"=")
        return bytes(b ^ 11 for b in text)


# -- Godot: FileAccess.store_var of a dictionary

class GodotCodec(Codec):
    """A stored Godot dictionary; numbers are changed in place, so everything else stays byte for byte."""

    def __init__(self, data: bytes):
        self.buf = bytearray(data)
        try:
            if struct.unpack_from("<I", data, 0)[0] + 4 != len(data) or data[4] != 0x1B:
                raise EditorError("not a Godot save")
            self.spots: dict[str, tuple[str, int]] = {}
            n = struct.unpack_from("<I", data, 8)[0] & 0x7FFFFFFF
            p = 12
            for _ in range(n):
                key, p = self._value(p)
                start = p
                _, p = self._value(p)
                t = struct.unpack_from("<I", data, start)[0]
                fmt = {(2, 0): "<i", (2, 1): "<q", (3, 0): "<f", (3, 1): "<d"}.get((t & 0xFF, t >> 16 & 1))
                if fmt and isinstance(key, str):
                    self.spots[key] = (fmt, start + 4)
        except (struct.error, UnicodeDecodeError) as exc:
            raise EditorError(f"unknown save layout ({exc})") from exc

    def _value(self, p: int) -> tuple[Any, int]:
        t = struct.unpack_from("<I", self.buf, p)[0]
        kind, wide = t & 0xFF, t >> 16 & 1
        p += 4
        if kind == 0:
            return None, p
        if kind == 1:
            return bool(self.buf[p]), p + 4
        if kind in (2, 3):
            return 0, p + (8 if wide else 4)
        if kind in (4, 21):
            n = struct.unpack_from("<I", self.buf, p)[0]
            return self.buf[p + 4:p + 4 + n].decode("utf-8"), p + 4 + (n + 3 & ~3)
        if kind in (0x1B, 0x1C):
            n, p = struct.unpack_from("<I", self.buf, p)[0] & 0x7FFFFFFF, p + 4
            for _ in range(n * (2 if kind == 0x1B else 1)):
                _, p = self._value(p)
            return None, p
        raise EditorError(f"unknown value type {kind}")

    def get(self, ref: dict) -> float | int:
        fmt, p = self.spots[ref["key"]]
        return struct.unpack_from(fmt, self.buf, p)[0]

    def set(self, ref: dict, value: float | int) -> None:
        fmt, p = self.spots[ref["key"]]
        struct.pack_into(fmt, self.buf, p, float(value) if fmt in ("<f", "<d") else int(value))

    def plain(self) -> bytes:
        return bytes(self.buf)

    dumps = plain


# -- everything the expert editor can already open (JSON, XML, INI, …)

class DocumentCodec(Codec):
    """Values by path in a JSON/XML/INI/… file: ``{"path": "player.money"}`` or ``{"end": "/money"}``."""

    def __init__(self, data: bytes, name: str = ""):
        fmt = save_editor.detect_format(Path(name) if name else None, data)
        cls = {"json": save_editor.JsonDocument, "xml": save_editor.XmlDocument, "ini": save_editor.IniDocument,
               "plist": save_editor.PlistDocument}.get(fmt)
        if cls is None:
            raise EditorError(f"unexpected format {fmt}")
        self.doc = cls(None).load(data)
        self.source = data

    def _entry(self, ref: dict) -> "save_editor.Entry":
        hits = [e for e in self.doc.entries()
                if (e.path == ref["path"] if "path" in ref else e.path.endswith(ref["end"]))]
        if len(hits) != 1:
            raise KeyError(ref.get("path") or ref.get("end"))
        return hits[0]

    def get(self, ref: dict) -> float | int:
        v = self._entry(ref).value
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise KeyError("no number")
        return v

    def set(self, ref: dict, value: float | int) -> None:
        e = self._entry(ref)
        self.doc.set(e, str(int(value)) if e.kind == "int" else repr(float(value)))

    def plain(self) -> bytes:
        return self.doc.dumps()

    dumps = plain


# -- fixed places in a binary file

class BytesCodec(Codec):
    """``{"at": 64, "type": "u32"}`` or ``{"after": "ceeb2087", "skip": 0, "type": "u32"}`` (pattern must be unique)."""

    TYPES = {"u8": "B", "i8": "b", "u16": "H", "i16": "h", "u32": "I", "i32": "i", "u64": "Q", "i64": "q",
             "f32": "f", "f64": "d"}

    def __init__(self, data: bytes):
        self.buf = bytearray(data)

    def _spot(self, ref: dict) -> tuple[str, int]:
        fmt = (">" if ref.get("big") else "<") + self.TYPES[ref.get("type", "u32")]
        if "at" in ref:
            p = int(ref["at"])
        else:
            pat = bytes.fromhex(ref["after"])
            i = self.buf.find(pat)
            if i < 0 or self.buf.find(pat, i + 1) >= 0:
                raise KeyError(ref["after"])
            p = i + len(pat) + int(ref.get("skip", 0))
        if p < 0 or p + struct.calcsize(fmt) > len(self.buf):
            raise KeyError(p)
        return fmt, p

    def get(self, ref: dict) -> float | int:
        fmt, p = self._spot(ref)
        return struct.unpack_from(fmt, self.buf, p)[0]

    def set(self, ref: dict, value: float | int) -> None:
        fmt, p = self._spot(ref)
        struct.pack_into(fmt, self.buf, p, float(value) if fmt[1] in "fd" else int(value))

    def plain(self) -> bytes:
        return bytes(self.buf)

    dumps = plain


def make_codec(name: str, data: bytes, file_name: str = "") -> Codec:
    if name == "document":
        return DocumentCodec(data, file_name)
    return {"scs": ScsCodec, "cookie": CookieCodec, "geometrydash": GeometryDashCodec, "godot": GodotCodec,
            "bytes": BytesCodec}[name](data)


# ----------------------------------------------------------------------------- one opened save

class PlainDocument(save_editor.Document):
    """A save shown in plain words. Backup, changed-on-disk check and safe writing come from the save editor."""

    fmt = "plain"

    def __init__(self, path: Path, game: dict, options: Optional[save_editor.Options] = None,
                 opts: Optional[dict] = None):
        super().__init__(path, options)
        self.game = game
        self.opts = opts or dict(DEFAULTS)
        self.fields: dict[str, dict] = {}
        self.actions: list[str] = []          # cheats without a field (repair …), for the list of changes

    def load(self, data: bytes) -> "PlainDocument":
        name, codec = self.path.name, self.game["codec"]
        self.codec = make_codec(codec, data, name)
        # packing the untouched save again must give the same content, else we do not understand it
        if make_codec(codec, self.codec.dumps(), name).plain() != self.codec.plain():
            raise EditorError("self-check failed")
        self.fields = {}
        for f in self.game.get("fields", []):
            try:
                value = self.codec.get(f["ref"])
            except (KeyError, IndexError, ValueError):
                continue                       # not in this version of the game
            if value < 0 and f.get("hide_negative"):
                continue
            self.fields[f["id"]] = f
        if not self.fields:
            raise EditorError("no known values in this save")
        self.changes.clear()
        return self

    def value(self, fid: str) -> float | int:
        f = self.fields[fid]
        v = self.codec.get(f["ref"])
        if f.get("kind") == "bits":
            return bin(int(v)).count("1")
        return float(v) if f.get("kind") == "float" else v

    def limits(self, fid: str) -> tuple[float | int, float | int]:
        f = self.fields[fid]
        hard = f.get("hard_max", f["max"])
        return f.get("min", 0), f["max"] if self.opts.get("cheats_clamp", True) else hard

    def set_value(self, fid: str, value: float | int) -> float | int:
        """Set one value (raises EditorError outside the range). Linked totals move along."""
        if self.readonly:
            raise EditorError("read-only")
        f = self.fields[fid]
        low, high = self.limits(fid)
        if not low <= value <= high:
            raise EditorError(f"{low}–{high}")
        old = self.value(fid)
        if value == old:
            return old
        raw = (1 << int(value)) - 1 if f.get("kind") == "bits" else value
        self.codec.set(f["ref"], raw)
        if value > old:
            for ref in f.get("raise_with", []):          # e.g. „cookies ever baked" next to „cookies"
                self.codec.set(ref, self.codec.get(ref) + (value - old))
        self._note(fid, old, self.value(fid))
        return self.value(fid)

    def _note(self, fid: str, old: Any, new: Any) -> None:
        first = next((c[1] for c in self.changes if c[0] == fid), None)
        self.changes = [c for c in self.changes if c[0] != fid]
        was = old if first is None else first
        if was != new:
            self.changes.append((fid, was, new))

    def change(self, fid: str, op: str, amount: float | int = 0) -> float | int:
        """A quick button: ``add``, ``mul``, ``set`` or ``max``; the result stays inside the range."""
        low, high = self.limits(fid)
        cur = self.value(fid)
        new = {"add": lambda: cur + amount, "mul": lambda: cur * amount, "set": lambda: amount,
               "max": lambda: self.fields[fid]["max"]}[op]()
        if self.fields[fid].get("kind") != "float":
            new = int(new)
        new = max(low, min(new, high))
        if op != "set" and new < cur:                     # already above the range: never take something away
            return cur
        return self.set_value(fid, new)

    def cheats(self) -> list[dict]:
        """The ready-made cheats that work with this save."""
        return [c for c in self.game.get("cheats", [])
                if (c.get("set") or c.get("fill")) and all(s["field"] in self.fields for s in c.get("set", []))]

    def apply(self, cheat: dict) -> int:
        """Run a ready-made cheat -> number of changed values."""
        if self.readonly:
            raise EditorError("read-only")
        n = 0
        for s in cheat.get("set", []):
            before = self.value(s["field"])
            n += self.change(s["field"], s.get("op", "set"), s.get("value", 0)) != before
        for spec in cheat.get("fill", []):
            hit = self.codec.fill(spec)
            n += hit
            if hit and not any(c[0] == "cheat:" + cheat["id"] for c in self.changes):
                self.changes.append(("cheat:" + cheat["id"], "", hit))
        return n

    def dumps(self) -> bytes:
        return self.codec.dumps()

    def save(self, backup_root: Optional[Path] = None, *, appid: int = 0, now: Optional[float] = None) -> Optional[Path]:
        original = self.path.read_bytes()
        want = self.codec.plain()
        made = super().save(backup_root, appid=appid, now=now)
        if self.opts.get("cheats_verify", True):
            try:
                data, _ = save_editor.unwrap(self.path.read_bytes()) if self.wrap else (self.path.read_bytes(), "")
                ok = make_codec(self.game["codec"], data, self.path.name).plain() == want
            except (OSError, ValueError, KeyError, EditorError, struct.error):
                ok = False
            if not ok:
                save_editor.atomic_write_bytes(self.path, original)
                self.stamp = save_editor.file_stamp(self.path)
                raise EditorError("verify")
        return made


def open_plain(path: Path, game: dict, options: Optional[save_editor.Options] = None,
               opts: Optional[dict] = None) -> PlainDocument:
    """Open a save of ``game``. Raises EditorError when it is not understood completely."""
    options = options or save_editor.Options()
    path = Path(path)
    if path.stat().st_size > options.max_mb * 1024 * 1024:
        raise EditorError(f"> {options.max_mb} MB")
    doc = PlainDocument(path, game, options, opts)
    data, wrap = path.read_bytes(), ""
    if game["codec"] in ("document", "bytes"):
        data, wrap = save_editor.unwrap(data)
    try:
        doc.load(data)
    except EditorError:
        raise
    except (ValueError, KeyError, IndexError, TypeError, zlib.error, struct.error) as exc:
        raise EditorError(str(exc) or type(exc).__name__) from exc
    doc.wrap = wrap
    doc.stamp = save_editor.file_stamp(path)
    return doc


# ----------------------------------------------------------------------------- files of a game

@dataclass
class Slot:
    path: Path
    label: str
    modified: float = 0.0


def file_matches(path: str, patterns: Iterable[str]) -> bool:
    p = "/" + path.replace("\\", "/").lower()
    return any(fnmatch.fnmatchcase(p, "*/" + g.lower()) for g in patterns)


def slot_label(game: dict, path: Path) -> str:
    """Readable name of a save: ``Tobias · autosave`` instead of ``546F62696173/save/autosave/game.sii``."""
    parts = Path(path).parts
    if game.get("codec") == "scs" and len(parts) >= 4:
        profile = parts[-4]
        try:
            name = bytes.fromhex(profile).decode("utf-8")
        except ValueError:
            name = profile
        return f"{name} · {parts[-2]}"
    return "/".join(parts[-2:]) if "*" in "".join(game.get("files", [])) and len(parts) > 1 else parts[-1]


def slots(save: Any, game: dict, *, key: str = "files") -> list[Slot]:
    """The save files of ``game`` in a :class:`savegames.SaveSet`, newest first."""
    patterns = game.get(key) or []
    if save is None or not patterns:
        return []
    found = save_editor.list_files(save, save_editor.Options(list_all=True))
    out = [Slot(f.path, slot_label(game, f.path), f.modified) for f in found if file_matches(str(f.path), patterns)]
    return sorted(out, key=lambda s: (-s.modified, s.label))


def import_file(source: Path, target: Path, *, backup_root: Optional[Path] = None, appid: int = 0, keep: int = 20,
                now: Optional[float] = None) -> Optional[Path]:
    """Put a finished save (e.g. a 100 % save) in place of ``target``; the old one is copied first."""
    source, target = Path(source), Path(target)
    data = source.read_bytes()
    if not data:
        raise EditorError("empty file")
    if source.resolve() == target.resolve():
        raise EditorError("same file")
    if data[:2] == b"PK" or data[:4] in (b"Rar!", b"7z\xbc\xaf"):
        raise EditorError("archive")
    made = None
    if backup_root is not None and target.exists():
        made = save_editor.backup_file(target, backup_root, appid=appid, keep=keep, now=now)
    save_editor.atomic_write_bytes(target, data)
    return made


# ----------------------------------------------------------------------------- list for the window

@dataclass
class MenuRow:
    game: dict
    appid: int
    in_library: bool
    has_save: bool
    locked: str = ""

    @property
    def offers(self) -> str:
        """``locked`` | ``values`` | ``cheats``"""
        return "locked" if self.locked else ("values" if self.game.get("fields") else "cheats")


def menu_rows(defs: Definitions, library: Iterable[int] = (), saves: Iterable[Any] = (), *, query: str = "",
              only_library: bool = False) -> list[MenuRow]:
    """Every described game, own ones with a save first."""
    lib = set(library)
    with_save = {int(getattr(s, "appid", 0) or 0) for s in saves}
    words = query.casefold().split()
    rows = []
    for g in defs.games:
        appid = next((a for a in g["appids"] if a in with_save), None) or \
            next((a for a in g["appids"] if a in lib), g["appids"][0])
        mine = any(a in lib or a in with_save for a in g["appids"])
        if only_library and not mine:
            continue
        hay = f"{g['name'].casefold()} {' '.join(map(str, g['appids']))}"
        if not all(w in hay for w in words):
            continue
        rows.append(MenuRow(g, appid, mine, appid in with_save, defs.lock_reason(appid)))
    return sorted(rows, key=lambda r: (bool(r.locked), not r.has_save, not r.in_library, r.game["name"].casefold()))


def quick_label(q: dict, text: Callable[[str], str], lang: str = "en", group: bool = True) -> str:
    """Label of a quick button: ``+1.000.000``, ``×10``, ``Max``."""
    op = q["op"]
    if op == "max":
        return text("max")
    return {"add": "+", "mul": "×", "set": "= "}[op] + format_number(q["value"], lang, group)


def describe_changes(doc: PlainDocument, defs: Definitions, lang: str = "en", group: bool = True) -> str:
    """The list shown before saving: ``Money: 12.500 → 1.012.500``."""
    lines = []
    for key, old, new in doc.changes:
        if key.startswith("cheat:"):
            cheat = next(c for c in doc.game["cheats"] if c["id"] == key[6:])
            lines.append(f"• {defs.item_text(cheat, 'label', lang, group)} ({new})")
        else:
            lines.append(f"• {defs.text(doc.fields[key]['label'], lang)}: {format_number(old, lang, group)} → "
                         f"{format_number(new, lang, group)}")
    return "\n".join(lines)
