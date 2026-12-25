"""Savegames in the Windows registry (v4.9.3): find, back up and put back.

Some games keep progress or settings in the registry instead of in a file (Unity's PlayerPrefs, many old
games). The Ludusavi database says which keys belong to a game; those entries become :class:`Rule`. A key
that no rule covers is never read into a backup and never written, whatever a backup file says.

Values are handled as raw bytes with their type. That matters: Unity stores a float as a "DWORD" of eight
bytes, which ``winreg`` cuts in half without a word.

A backup holds ordinary ``.reg`` files, so they can be read (and, if need be, imported) without this program.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from typing import Any, Iterable, Iterator, Optional

HEADER = "Windows Registry Editor Version 5.00"
MODE_MERGE = "merge"        # write what the backup holds, leave newer values alone
MODE_EXACT = "exact"        # afterwards the key looks exactly as in the backup
MODES = (MODE_MERGE, MODE_EXACT)

REG_SZ, REG_BINARY, REG_DWORD, REG_LINK = 1, 3, 4, 6
USER, MACHINE = "HKEY_CURRENT_USER", "HKEY_LOCAL_MACHINE"
HIVES = {USER: USER, "HKCU": USER, MACHINE: MACHINE, "HKLM": MACHINE}
MAX_DEPTH = 64

# Parts of Windows and of big programs. The database is a download; a mistake in it must not reach these.
_SYSTEM_TOP = {"control panel", "environment", "volatile environment", "console", "keyboard layout", "network",
               "printers", "system", "sam", "security", "hardware", "drivers", "eudc", "appevents", "identities"}
_SHARED = {"microsoft", "classes", "policies", "clients", "odbc", "registeredapplications", "valve", "google",
           "mozilla", "intel", "amd", "ati technologies", "nvidia corporation", "unity", "unity technologies",
           "epic games", "gog.com", "ubisoft", "electronic arts", "wow6432node"}
_SHARED_BELOW = {("microsoft", "windows"), ("microsoft", "windows nt"), ("microsoft", "office"),
                 ("microsoft", "internet explorer"), ("microsoft", "cryptography"), ("microsoft", "directx"),
                 ("microsoft", "systemcertificates"), ("valve", "steam")}


class BadFile(ValueError):
    """Not a registry file this module can read, or one that deletes keys."""


@dataclass(frozen=True)
class Value:
    name: str               # "" = the default value of the key
    type: int
    data: bytes


Section = tuple[str, list[Value]]


def split_key(key: str) -> list[str]:
    """``HKCU\\Software\\Game`` -> ["HKEY_CURRENT_USER", "Software", "Game"]; [] for other hives."""
    parts = [p for p in key.split("\\") if p]
    hive = HIVES.get(parts[0].upper()) if parts else None
    return [hive, *parts[1:]] if hive else []


# -- which keys belong to a game --------------------------------------------------------------------

def _wild(pattern: str) -> re.Pattern:
    return re.compile("".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in pattern.casefold()),
                      re.S)


@dataclass(frozen=True)
class Rule:
    """One entry of the database. Its last part names a key, or a single value of the key above it."""
    parts: tuple[str, ...]
    tags: tuple[str, ...] = ()

    def fits(self, parts: Iterable[str]) -> bool:
        """Do the first parts match, as many as both have?"""
        return all(_wild(want).fullmatch(have.casefold()) for want, have in zip(self.parts, parts))

    def covers(self, key: str, value: Optional[str] = None) -> bool:
        """The key itself or anything below it; with ``value`` also that single value of the key above."""
        parts = split_key(key)
        if len(parts) >= len(self.parts):
            return self.fits(parts)
        return value is not None and len(parts) == len(self.parts) - 1 and self.fits([*parts, value])


def safe(parts: list[str]) -> bool:
    """False for places that are not one game's own."""
    rest = [p.casefold() for p in parts[1:]]
    if not rest or rest[0] in _SYSTEM_TOP:
        return False
    if rest[0] == "software":
        rest = rest[1:]
    if rest and rest[0] == "wow6432node":
        rest = rest[1:]
    if rest[:4] == ["classes", "virtualstore", "machine", "software"]:      # what old games write "for everyone"
        rest = rest[4:]
        if rest and rest[0] == "wow6432node":
            rest = rest[1:]
    if not rest or not rest[0].strip("*? ") or rest[0] == "classes":
        return False
    if len(rest) == 1 and (rest[0] in _SHARED or "*" in rest[0]):
        return False
    if any(_wild(p).fullmatch(s) for p in rest[:1] if "*" in p or "?" in p for s in _SHARED):
        return False
    if len(rest) > 1 and any(rest[0] == a and _wild(rest[1]).fullmatch(b) for a, b in _SHARED_BELOW):
        return False
    return True


def make_rule(text: str, tags: Iterable[str] = (), *, appid: int = 0, user_ids: Iterable[str] = (),
              machine: bool = True) -> list[Rule]:
    """``HKEY_CURRENT_USER/Software/Game`` of the database -> rules; [] when it must not be used."""
    texts = [text.replace("<storeGameId>", str(appid) if appid else "*")]
    if "<storeUserId>" in text:
        texts = [t.replace("<storeUserId>", i) for t in texts for i in (list(user_ids) or ["*"])]
    out = []
    for t in texts:
        parts = split_key(t.replace("/", "\\"))
        if not parts or re.search(r"<[A-Za-z]+>", t) or (parts[0] == MACHINE and not machine) or not safe(parts):
            continue
        out.append(Rule(tuple(parts), tuple(tags)))
    return out


# -- the registry itself -------------------------------------------------------------------------------

class WindowsRegistry:
    """Raw access: every value as type and bytes."""

    def __init__(self) -> None:
        import ctypes
        import winreg
        self.w, self.c = winreg, ctypes
        api, wt = ctypes.WinDLL("advapi32"), ctypes.c_ulong
        self._enum, self._set = api.RegEnumValueW, api.RegSetValueExW
        self._enum.argtypes = [ctypes.c_void_p, wt, ctypes.c_wchar_p, ctypes.POINTER(wt), ctypes.c_void_p,
                               ctypes.POINTER(wt), ctypes.c_char_p, ctypes.POINTER(wt)]
        self._set.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p, wt, wt, ctypes.c_char_p, wt]
        self._enum.restype = self._set.restype = ctypes.c_long

    def _open(self, key: str, write: bool = False) -> Any:
        parts = split_key(key)
        if len(parts) < 2:
            raise FileNotFoundError(key)
        hive, sub = getattr(self.w, parts[0]), "\\".join(parts[1:])
        if write:
            return self.w.CreateKeyEx(hive, sub, 0, self.w.KEY_READ | self.w.KEY_WRITE)
        return self.w.OpenKey(hive, sub, 0, self.w.KEY_READ)

    def subkeys(self, key: str) -> list[str]:
        with self._open(key) as h:
            return [self.w.EnumKey(h, i) for i in range(self.w.QueryInfoKey(h)[0])]

    def values(self, key: str) -> list[Value]:
        c, out = self.c, []
        with self._open(key) as h:
            room, index = 4096, 0
            while True:
                name, chars = c.create_unicode_buffer(16384), c.c_ulong(16384)
                kind, data, size = c.c_ulong(), c.create_string_buffer(room), c.c_ulong(room)
                res = self._enum(int(h), index, name, c.byref(chars), None, c.byref(kind), data, c.byref(size))
                if res == 259:                      # no more items
                    return out
                if res == 234 and size.value > room:        # more data: once more with enough room
                    room = size.value
                    continue
                if res:
                    raise c.WinError(res)
                out.append(Value(name.value, kind.value, data.raw[:size.value]))
                index += 1

    def modified(self, key: str) -> float:
        with self._open(key) as h:
            return max(0.0, self.w.QueryInfoKey(h)[2] / 1e7 - 11644473600)

    def make(self, key: str) -> None:
        self._open(key, write=True).Close()

    def write(self, key: str, value: Value) -> None:
        with self._open(key, write=True) as h:
            res = self._set(int(h), value.name, 0, value.type, value.data, len(value.data))
            if res:
                raise self.c.WinError(res)

    def delete_value(self, key: str, name: str) -> None:
        with self._open(key, write=True) as h:
            self.w.DeleteValue(h, name)

    def delete_key(self, key: str) -> None:
        """The key with everything below it."""
        for sub in self.subkeys(key):
            self.delete_key(f"{key}\\{sub}")
        parts = split_key(key)
        self.w.DeleteKey(getattr(self.w, parts[0]), "\\".join(parts[1:]))


def registry() -> Optional[Any]:
    """The registry of this PC, ``None`` where there is none."""
    if not sys.platform.startswith("win"):
        return None
    try:
        return WindowsRegistry()
    except (ImportError, OSError, AttributeError):
        return None


# -- finding ---------------------------------------------------------------------------------------------

@dataclass
class RegistryKey:
    """A key of a game that exists on this PC."""
    key: str
    tags: tuple[str, ...] = ()
    names: Optional[tuple[str, ...]] = None     # only these values belong to the game; None = the whole key
    count: int = 0
    size: int = 0
    modified: float = 0.0


def _children(reg: Any, key: str) -> list[str]:
    try:
        return reg.subkeys(key)
    except OSError:
        return []


def _expand(reg: Any, parts: Iterable[str]) -> list[str]:
    """Existing keys (in the spelling of the registry) that match the parts."""
    parts = list(parts)
    found = [parts[0]]
    for i, part in enumerate(parts[1:]):
        if "*" in part or "?" in part:
            found = [f"{k}\\{s}" for k in found if i for s in _children(reg, k) if _wild(part).fullmatch(s.casefold())]
        else:
            found = [f"{k}\\{part}" for k in found]
    return [k for k in found if _exists(reg, k)]


def _exists(reg: Any, key: str) -> bool:
    try:
        reg.values(key)
    except FileNotFoundError:
        return False
    except OSError:             # it is there, but closed to this user
        return True
    return True


def tree(reg: Any, key: str, depth: int = MAX_DEPTH) -> Iterator[Section]:
    """The key and everything below it. An unreadable part raises, half a backup would be worse than none."""
    yield key, reg.values(key)
    for sub in reg.subkeys(key):
        if depth <= 0:
            raise OSError(f"too deep: {key}")
        yield from tree(reg, f"{key}\\{sub}", depth - 1)


def sections(reg: Any, item: RegistryKey) -> list[Section]:
    """What a backup of ``item`` holds."""
    if item.names is None:
        return list(tree(reg, item.key))
    wanted = {n.casefold() for n in item.names}
    return [(item.key, [v for v in reg.values(item.key) if v.name.casefold() in wanted])]


def find(rules: Iterable[Rule], reg: Any) -> list[RegistryKey]:
    """Every key (or single value) of the rules that exists and holds something."""
    whole: dict[str, RegistryKey] = {}
    single: dict[str, RegistryKey] = {}
    for rule in rules:
        for key in _expand(reg, rule.parts):
            whole.setdefault(key.casefold(), RegistryKey(key, rule.tags))
        if len(rule.parts) < 3:
            continue
        for key in _expand(reg, rule.parts[:-1]):
            try:
                names = [v.name for v in reg.values(key) if v.name and _wild(rule.parts[-1]).fullmatch(v.name.casefold())]
            except OSError:
                continue
            if names:
                item = single.setdefault(key.casefold(), RegistryKey(key, rule.tags, ()))
                item.names = tuple(dict.fromkeys((*item.names, *names)))
    out = []
    for low, item in [*whole.items(), *single.items()]:
        if any(low.startswith(k + "\\") or (item.names is not None and low == k) for k in whole):
            continue                                    # already part of a key further up
        try:
            for key, values in sections(reg, item):
                item.count += len(values)
                item.size += sum(len(v.data) + 2 * len(v.name) for v in values)
                item.modified = max(item.modified, reg.modified(key))
        except OSError:
            item.count = item.count or 1                # it exists; the backup will say that it is closed
        if item.count:
            out.append(item)
    return sorted(out, key=lambda k: k.key.casefold())


# -- .reg files ---------------------------------------------------------------------------------------------

def _quote(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _plain_text(data: bytes) -> Optional[str]:
    """The text of a REG_SZ that survives the quoted form unchanged, else ``None``."""
    if len(data) < 2 or len(data) % 2 or data[-2:] != b"\0\0":
        return None
    try:
        text = data[:-2].decode("utf-16-le")
    except UnicodeDecodeError:
        return None
    return None if any(c in text for c in "\0\r\n") else text


def to_reg(parts: Iterable[Section]) -> bytes:
    lines = [HEADER, ""]
    for key, values in parts:
        lines.append(f"[{key}]")
        for v in values:
            text = _plain_text(v.data) if v.type == REG_SZ else None
            if text is not None:
                data = _quote(text)
            elif v.type == REG_DWORD and len(v.data) == 4:
                data = f"dword:{int.from_bytes(v.data, 'little'):08x}"
            else:
                data = ("hex:" if v.type == REG_BINARY else f"hex({v.type:x}):") + v.data.hex(",")
            lines.append(f"{_quote(v.name) if v.name else '@'}={data}")
        lines.append("")
    return b"\xff\xfe" + "\r\n".join(lines).encode("utf-16-le", "surrogatepass")


def _text_of(raw: bytes) -> str:
    if raw[:2] == b"\xff\xfe":
        return raw[2:].decode("utf-16-le", "surrogatepass")
    return raw.decode("utf-8-sig")


_STRING = re.compile(r'"((?:[^"\\]|\\.)*)"', re.S)
_HEX = re.compile(r"hex(?:\(([0-9a-f]{1,8})\))?:((?:[0-9a-f]{2}|,|\\[ \t]*\r?\n|[ \t])*)", re.I)
_DWORD = re.compile(r"dword:([0-9a-f]{1,8})", re.I)
_KEY = re.compile(r"\[([^\r\n]+)\][ \t]*(?=\r?\n|$)")


def from_reg(raw: bytes) -> list[Section]:
    """Read a ``.reg`` file. Everything unexpected, deletions included, makes the whole file invalid."""
    try:
        text = _text_of(raw)
    except UnicodeDecodeError as exc:
        raise BadFile(str(exc)) from exc
    if not text.startswith(HEADER):
        raise BadFile("header")
    out: list[Section] = []
    pos = len(HEADER)
    while True:
        while pos < len(text) and text[pos] in " \t\r\n":
            pos += 1
        if pos >= len(text):
            return out
        m = _KEY.match(text, pos)
        if m:
            if m[1].startswith("-"):
                raise BadFile("deletes a key")
            out.append((m[1], []))
            pos = m.end()
            continue
        name = ""
        if text[pos] == "@":
            pos += 1
        else:
            m = _STRING.match(text, pos)
            if not m:
                raise BadFile(f"position {pos}")
            name, pos = re.sub(r"\\(.)", r"\1", m[1], flags=re.S), m.end()
        if not out or text[pos:pos + 1] != "=":
            raise BadFile(f"position {pos}")
        pos += 1
        if m := _STRING.match(text, pos):
            data = re.sub(r"\\(.)", r"\1", m[1], flags=re.S).encode("utf-16-le", "surrogatepass") + b"\0\0"
            value = Value(name, REG_SZ, data)
        elif m := _DWORD.match(text, pos):
            value = Value(name, REG_DWORD, int(m[1], 16).to_bytes(4, "little"))
        elif m := _HEX.match(text, pos):
            value = Value(name, int(m[1], 16) if m[1] else REG_BINARY,
                          bytes(int(b, 16) for b in re.findall(r"[0-9a-fA-F]{2}", m[2])))
        else:
            raise BadFile(f"value {name!r}")
        out[-1][1].append(value)
        pos = m.end()


# -- putting back ---------------------------------------------------------------------------------------------

@dataclass
class Plan:
    parts: list[Section] = field(default_factory=list)
    refused: list[str] = field(default_factory=list)        # keys that do not belong to the game


@dataclass
class Outcome:
    written: int = 0                                        # keys
    removed: int = 0                                        # values and keys that the backup does not know
    problems: list[str] = field(default_factory=list)


def plan(files: Iterable[bytes], rules: Iterable[Rule]) -> Plan:
    """What of these ``.reg`` files may be written. Raises :class:`BadFile`."""
    rules, out = list(rules), Plan()
    for raw in files:
        for key, values in from_reg(raw):
            name = "\\".join(split_key(key))
            whole = bool(name) and any(r.covers(name) for r in rules)
            keep = values if whole else [v for v in values if name and any(r.covers(name, v.name) for r in rules)]
            if not whole and (len(keep) < len(values) or not values):
                out.refused.append(key)
            keep = [v for v in keep if v.type != REG_LINK]
            if keep or whole:
                out.parts.append((name, keep))
    return out


def apply(todo: Plan, rules: Iterable[Rule], reg: Any, mode: str = MODE_MERGE) -> Outcome:
    out, rules = Outcome(), list(rules)
    for key, values in todo.parts:
        try:
            reg.make(key)
            for value in values:
                reg.write(key, value)
            out.written += 1
        except OSError as exc:
            out.problems.append(f"{key}: {exc}")
    if mode == MODE_EXACT and not out.problems and not todo.refused:
        _remove_newer(todo, rules, reg, out)
    return out


def _remove_newer(todo: Plan, rules: list[Rule], reg: Any, out: Outcome) -> None:
    """Take away what came after the backup, only in keys the backup knows."""
    known = {key.casefold(): {v.name.casefold() for v in values} for key, values in todo.parts}
    for key, _values in todo.parts:
        whole = any(r.covers(key) for r in rules)
        try:
            for v in reg.values(key):
                if v.name.casefold() not in known[key.casefold()] and any(r.covers(key, v.name) for r in rules):
                    reg.delete_value(key, v.name)
                    out.removed += 1
            for sub in reg.subkeys(key) if whole else ():
                if f"{key}\\{sub}".casefold() not in known:
                    reg.delete_key(f"{key}\\{sub}")
                    out.removed += 1
        except OSError as exc:
            out.problems.append(f"{key}: {exc}")
