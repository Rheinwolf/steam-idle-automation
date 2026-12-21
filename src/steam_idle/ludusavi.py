"""v3.8.2: savegame locations from the open Ludusavi manifest.

Steam Cloud only covers games that use it, and only the folder Steam syncs. Many games keep
their saves somewhere else (``%APPDATA%``, ``Documents/My Games``, the install folder …). The
**Ludusavi manifest** (https://github.com/mtkennerly/ludusavi-manifest) lists those places for
tens of thousands of games, compiled from PCGamingWiki.

Licences (named in the savegame window, the README and THIRD_PARTY_NOTICES.md):

* the manifest project: MIT licence, © Matthew T. Kennerly (mtkennerly),
* the data inside it: from PCGamingWiki, CC BY-NC-SA 3.0.

The file is **not** shipped with the app: it is downloaded on demand (about 18 MB of YAML),
boiled down to the Steam games that name files or registry keys, and kept in the cache
database (document :data:`DOC`, one row per AppID). Updates use the ``ETag`` header, so an
unchanged manifest costs one tiny request (HTTP 304).

Paths in the manifest use placeholders (``<base>``, ``<winAppData>``, ``<home>`` …). They are
filled in for this computer, then evaluated as globs. A backup stores every found path in a
*portable* form (``<winAppData>/Game/save1.dat``) so it can be restored on another PC.

The same rules are in ``flutter_preview/lib/core/ludusavi.dart``.
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

DOC = "ludusavi_manifest"
MANIFEST_URL = "https://raw.githubusercontent.com/mtkennerly/ludusavi-manifest/refs/heads/data/data/manifest.yaml"
PROJECT_URL = "https://github.com/mtkennerly/ludusavi-manifest"
DATA_SOURCE_URL = "https://www.pcgamingwiki.com/"
LICENSE_TEXT = "Ludusavi Manifest (MIT, Matthew T. Kennerly) · data: PCGamingWiki (CC BY-NC-SA 3.0)"
USER_AGENT = "SteamIdleAutomation (savegame paths)"
FORMAT = 1                      # layout of the boiled-down entries in the cache
AUTO_DAYS = 7                   # rule "auto": look for a new manifest once a week (ETag → mostly 304)

TAG_SAVE = "save"
TAG_CONFIG = "config"
OS_WINDOWS, OS_LINUX, OS_MAC = "windows", "linux", "mac"
STORE_STEAM = "steam"

SCOPE_INSTALLED = "installed"   # only installed games
SCOPE_LIBRARY = "library"       # every game of the library (installed or not – saves can outlive a game)
SCOPE_OFF = "cloud"             # only the Steam Cloud folders (Ludusavi off for the scan)
SCOPES = (SCOPE_LIBRARY, SCOPE_INSTALLED, SCOPE_OFF)

# placeholders that are turned back into portable form, longest/most specific first
PORTABLE_ORDER = ("<base>", "<winLocalAppDataLow>", "<winLocalAppData>", "<winAppData>", "<winDocuments>",
                  "<winPublic>", "<winProgramData>", "<winDir>", "<xdgData>", "<xdgConfig>", "<root>", "<home>")
GLOB_CHARS = re.compile(r"[*?\[]")


# -- options -----------------------------------------------------------------------------------

@dataclass
class Options:
    enabled: bool = True
    scope: str = SCOPE_LIBRARY
    tag_save: bool = True
    tag_config: bool = True
    untagged: bool = True          # entries without tags (the manifest leaves some untagged)
    other_os: bool = False         # also check entries the manifest marks for another system
    proton: bool = True            # Linux: look inside Proton prefixes (compatdata/<appid>/pfx)
    registry: bool = True          # Windows: export/import the game's registry keys (reg.exe)
    include_cloud: bool = True     # keep backing up Steam's own cloud folder too
    max_files: int = 20000         # per game: refuse to back up more files (safety brake)
    max_mb: int = 4096             # per game: refuse to back up more megabytes (safety brake)
    extra_roots: tuple[str, ...] = ()   # more game folders (<root>) besides the Steam libraries
    url: str = MANIFEST_URL


def options_from(settings: Any) -> Options:
    """Options from the settings object (attributes ``savegame_ludusavi*``)."""
    g = lambda name, default: getattr(settings, name, default)  # noqa: E731
    roots = g("savegame_ludusavi_extra_roots", ()) or ()
    if isinstance(roots, str):
        roots = [r for r in re.split(r"[;\n]", roots)]
    return Options(
        enabled=bool(g("savegame_ludusavi", True)),
        scope=normalize_scope(g("savegame_ludusavi_scope", SCOPE_LIBRARY)),
        tag_save=bool(g("savegame_ludusavi_save", True)),
        tag_config=bool(g("savegame_ludusavi_config", True)),
        untagged=bool(g("savegame_ludusavi_untagged", True)),
        other_os=bool(g("savegame_ludusavi_other_os", False)),
        proton=bool(g("savegame_ludusavi_proton", True)),
        registry=bool(g("savegame_ludusavi_registry", True)),
        include_cloud=bool(g("savegame_ludusavi_cloud", True)),
        max_files=normalize_int(g("savegame_ludusavi_max_files", 20000), 20000, 1, 1_000_000),
        max_mb=normalize_int(g("savegame_ludusavi_max_mb", 4096), 4096, 1, 1_000_000),
        extra_roots=tuple(str(r).strip() for r in roots if str(r).strip()),
        url=normalize_url(g("savegame_ludusavi_url", MANIFEST_URL)),
    )


def normalize_scope(value: object) -> str:
    text = str(value or "").strip().lower()
    return text if text in SCOPES else SCOPE_LIBRARY


def normalize_int(value: object, default: int, low: int, high: int) -> int:
    try:
        n = int(float(str(value).strip()))
    except (TypeError, ValueError):
        return default
    return max(low, min(n, high))


def normalize_url(value: object) -> str:
    text = str(value or "").strip()
    return text if text.startswith("https://") else MANIFEST_URL


def normalize_roots(value: object) -> list[str]:
    if isinstance(value, str):
        items: Iterable[Any] = re.split(r"[;\n]", value)
    elif isinstance(value, (list, tuple)):
        items = value
    else:
        items = ()
    out: list[str] = []
    for item in items:
        text = str(item or "").strip()
        if text and text not in out:
            out.append(text)
    return out


# -- parsing the manifest ---------------------------------------------------------------------

def _unquote(text: str) -> str:
    text = text.strip()
    if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
        try:
            return json.loads(text)
        except ValueError:
            return text[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(text) >= 2 and text[0] == "'" and text[-1] == "'":
        return text[1:-1].replace("''", "'")
    return text


def _split_key(s: str) -> tuple[str, str]:
    """``key: value`` / ``"quoted key": value`` / ``key:`` → (key, raw value)."""
    if s.startswith('"'):
        i, n = 1, len(s)
        while i < n:
            c = s[i]
            if c == "\\":
                i += 2
                continue
            if c == '"':
                break
            i += 1
        key = _unquote(s[:i + 1])
        rest = s[i + 1:]
        rest = rest[1:] if rest.startswith(":") else rest
        return key, rest.strip()
    if s.startswith("'"):
        end = s.find("':", 1)
        while end != -1 and s[end - 1] == "'" and s[end - 2:end] == "''":
            end = s.find("':", end + 1)
        if end != -1:
            return _unquote(s[:end + 1]), s[end + 2:].strip()
    pos = s.find(": ")
    if pos == -1:
        return (s[:-1], "") if s.endswith(":") else (s, "")
    return s[:pos], s[pos + 2:].strip()


def _scalar(raw: str) -> Any:
    raw = raw.strip()
    if raw in ("{}", "[]", ""):
        return None
    if raw in ("true", "false"):
        return raw == "true"
    value = _unquote(raw)
    if value is raw and re.fullmatch(r"-?\d+", raw):
        return int(raw)
    return value


def parse_manifest(text: str) -> dict[int, dict]:
    """The manifest YAML → ``{appid: entry}`` for every Steam game with files or registry keys.

    ``entry = {"name", "dirs": [installDir …], "files": [[path, [tags], [[os, store] …]] …],
    "registry": [[key, [tags], [[os, store] …]] …], "cloud": bool}``.
    Only the block layout the manifest generator writes is understood (2 spaces per level).
    """
    games: dict[int, dict] = {}
    cur: Optional[dict] = None
    section = ""
    sub = ""             # second-level key inside a section (files: path, id: steamExtra …)
    field_ = ""          # third level (tags / when)
    item: Optional[list] = None
    when: Optional[list] = None

    def finish(entry: Optional[dict]) -> None:
        if not entry:
            return
        ids = entry.pop("_ids")
        if not ids or not (entry["files"] or entry["registry"]):
            return
        for appid in ids:
            if appid > 0 and appid not in games:
                games[appid] = entry

    for line in text.splitlines():
        if not line or line.startswith("---") or line.startswith("#"):
            continue
        s = line.lstrip(" ")
        if not s or s.startswith("#"):
            continue
        ind = len(line) - len(s)
        if ind == 0:
            finish(cur)
            name, _ = _split_key(s)
            cur = {"name": name, "dirs": [], "files": [], "registry": [], "cloud": False, "_ids": []}
            section = sub = field_ = ""
            item = when = None
            continue
        if cur is None:
            continue
        if ind == 2:
            section, raw = _split_key(s)
            sub = field_ = ""
            item = when = None
            if section == "alias":
                pass
            continue
        if ind == 4:
            key, raw = _split_key(s)
            sub, field_ = key, ""
            when = None
            if section in ("files", "registry"):
                item = [key, [], []]
                cur[section].append(item)
            elif section == "installDir":
                cur["dirs"].append(key)
            elif section == "steam" and key == "id":
                v = _scalar(raw)
                if isinstance(v, int):
                    cur["_ids"].insert(0, v)
            elif section == "cloud" and key == "steam":
                cur["cloud"] = _scalar(raw) is True
            continue
        if ind == 6:
            if section in ("files", "registry") and item is not None:
                field_, _ = _split_key(s)
                when = None
            elif section == "id" and sub == "steamExtra" and s.startswith("- "):
                v = _scalar(s[2:])
                if isinstance(v, int):
                    cur["_ids"].append(v)
            continue
        if ind == 8 and item is not None and s.startswith("- "):
            body = s[2:]
            if field_ == "tags":
                v = _scalar(body)
                if isinstance(v, str):
                    item[1].append(v)
            elif field_ == "when":
                when = ["", ""]
                item[2].append(when)
                if body.strip() not in ("{}", ""):
                    k, v = _split_key(body)
                    _set_when(when, k, v)
            continue
        if ind == 10 and item is not None and field_ == "when" and when is not None:
            k, v = _split_key(s)
            _set_when(when, k, v)
    finish(cur)
    return games


def _set_when(when: list, key: str, raw: str) -> None:
    v = _scalar(raw)
    if key == "os" and isinstance(v, str):
        when[0] = v
    elif key == "store" and isinstance(v, str):
        when[1] = v


# -- download + cache -------------------------------------------------------------------------

@dataclass
class FetchResult:
    changed: bool
    games: int = 0
    etag: str = ""
    detail: str = ""
    error: bool = False


def fetch(url: str = MANIFEST_URL, etag: str = "", *, opener: Callable[..., Any] = urllib.request.urlopen,
          timeout: float = 120) -> tuple[int, str, bytes]:
    """GET with ``If-None-Match`` → (status, new etag, body). 304 → (304, etag, b"")."""
    headers = {"User-Agent": USER_AGENT}
    if etag:
        headers["If-None-Match"] = etag
    req = urllib.request.Request(url, headers=headers)
    try:
        with opener(req, timeout=timeout) as answer:
            status = int(getattr(answer, "status", 200) or 200)
            new_etag = (answer.headers.get("ETag") if getattr(answer, "headers", None) else "") or ""
            return status, new_etag, answer.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 304:
            return 304, etag, b""
        raise


def to_doc(games: Mapping[int, dict], etag: str, url: str, now: float) -> dict:
    return {"format": FORMAT, "etag": etag, "url": url, "fetched": now, "checked": now,
            "count": len(games), "games": {str(k): v for k, v in games.items()}}


class Manifest:
    """The boiled-down manifest in the cache database (``<cache dir>/steam_cache.db``)."""

    def __init__(self, cache_dir: Path):
        self.path = Path(cache_dir) / f"{DOC}.json"
        self._games: Optional[dict[int, dict]] = None
        self._meta: dict = {}

    def _load(self) -> None:
        if self._games is not None:
            return
        from . import cache_store
        try:
            doc = cache_store.load(self.path, None)
        except Exception:  # noqa: BLE001 – a broken cache simply means "not downloaded yet"
            doc = None
        games: dict[int, dict] = {}
        meta: dict = {}
        if isinstance(doc, dict) and doc.get("format") == FORMAT:
            for key, value in (doc.get("games") or {}).items():
                if str(key).isdigit() and isinstance(value, dict):
                    games[int(key)] = value
            meta = {k: v for k, v in doc.items() if k != "games"}
        self._games, self._meta = games, meta

    def reload(self) -> None:
        self._games = None
        self._load()

    @property
    def count(self) -> int:
        self._load()
        return len(self._games or {})

    @property
    def fetched(self) -> float:
        self._load()
        return float(self._meta.get("fetched") or 0)

    @property
    def checked(self) -> float:
        self._load()
        return float(self._meta.get("checked") or 0)

    @property
    def etag(self) -> str:
        self._load()
        return str(self._meta.get("etag") or "")

    def get(self, appid: int) -> Optional[dict]:
        self._load()
        return (self._games or {}).get(int(appid))

    def appids(self) -> list[int]:
        self._load()
        return sorted(self._games or {})

    def due(self, now: Optional[float] = None, days: int = AUTO_DAYS) -> bool:
        now = time.time() if now is None else now
        return self.count == 0 or now - self.checked >= days * 86400

    def update(self, url: str = MANIFEST_URL, *, force: bool = False,
               opener: Callable[..., Any] = urllib.request.urlopen, now: Optional[float] = None) -> FetchResult:
        """Download a new manifest when there is one (ETag). Never empties a filled cache on errors."""
        from . import cache_store
        now = time.time() if now is None else now
        self._load()
        etag = "" if force or not self._games else self.etag
        try:
            status, new_etag, body = fetch(url, etag, opener=opener)
        except (OSError, ValueError, urllib.error.URLError) as exc:
            return FetchResult(False, self.count, etag, str(exc), True)
        if status == 304:
            self._meta["checked"] = now
            payload = {**self._meta, "games": {str(k): v for k, v in (self._games or {}).items()}}
            cache_store.save(self.path, payload)
            return FetchResult(False, self.count, etag)
        if status != 200:
            return FetchResult(False, self.count, etag, f"HTTP {status}", True)
        try:
            games = parse_manifest(body.decode("utf-8", errors="replace"))
        except Exception as exc:  # noqa: BLE001 – keep the old data on any parser problem
            return FetchResult(False, self.count, etag, f"parse error: {exc}", True)
        if not games:
            return FetchResult(False, self.count, etag, "empty manifest", True)
        cache_store.save(self.path, to_doc(games, new_etag, url, now))
        self._games = None
        self._load()
        return FetchResult(True, len(games), new_etag)

    def import_text(self, text: str, now: Optional[float] = None) -> int:
        """Take a manifest file the user picked (offline use)."""
        from . import cache_store
        games = parse_manifest(text)
        if games:
            cache_store.save(self.path, to_doc(games, "", "file", time.time() if now is None else now))
            self._games = None
            self._load()
        return len(games)


# -- placeholders → paths ----------------------------------------------------------------------

def current_os(platform: Optional[str] = None) -> str:
    p = platform or sys.platform
    if p.startswith("win"):
        return OS_WINDOWS
    if p == "darwin":
        return OS_MAC
    return OS_LINUX


def _windows_documents() -> str:
    """The real Documents folder (OneDrive moves it), via SHGetFolderPathW; "" elsewhere."""
    if not sys.platform.startswith("win"):
        return ""
    try:
        import ctypes
        from ctypes import wintypes
        buf = ctypes.create_unicode_buffer(wintypes.MAX_PATH)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf) == 0:  # CSIDL_PERSONAL
            return buf.value
    except Exception:  # noqa: BLE001
        pass
    return ""


@dataclass
class Context:
    """What the placeholders mean on this computer (or inside one Proton prefix)."""
    os: str
    home: str
    values: dict[str, str] = field(default_factory=dict)
    roots: list[str] = field(default_factory=list)        # Steam libraries + extra game folders
    store_user_ids: list[str] = field(default_factory=list)
    prefix: str = ""                                      # Proton prefix root ("" = the real system)


def system_context(steam_roots: Iterable[Path] = (), extra_roots: Iterable[str] = (), *,
                   account: int = 0, platform: Optional[str] = None,
                   env: Optional[Mapping[str, str]] = None, home: Optional[str] = None) -> Context:
    env = os.environ if env is None else env
    osname = current_os(platform)
    home = home or str(Path.home())
    user = env.get("USERNAME") or env.get("USER") or Path(home).name
    v: dict[str, str] = {"<home>": home, "<osUserName>": user}
    if osname == OS_WINDOWS:
        v["<winAppData>"] = env.get("APPDATA") or os.path.join(home, "AppData", "Roaming")
        v["<winLocalAppData>"] = env.get("LOCALAPPDATA") or os.path.join(home, "AppData", "Local")
        v["<winLocalAppDataLow>"] = os.path.join(home, "AppData", "LocalLow")
        v["<winDocuments>"] = (_windows_documents() if platform is None else "") or os.path.join(home, "Documents")
        v["<winPublic>"] = env.get("PUBLIC") or "C:\\Users\\Public"
        v["<winProgramData>"] = env.get("PROGRAMDATA") or "C:\\ProgramData"
        v["<winDir>"] = env.get("WINDIR") or "C:\\Windows"
    else:
        v["<xdgData>"] = env.get("XDG_DATA_HOME") or os.path.join(home, ".local", "share")
        v["<xdgConfig>"] = env.get("XDG_CONFIG_HOME") or os.path.join(home, ".config")
    ids = [str(account), str(account + 76561197960265728)] if account else []
    roots = [str(r) for r in steam_roots] + [str(r) for r in extra_roots]
    return Context(osname, home, v, roots, ids)


def proton_context(steam_root: Path, appid: int, account: int = 0) -> Optional[Context]:
    """Windows placeholders inside ``<library>/steamapps/compatdata/<appid>/pfx`` (Linux/Proton)."""
    pfx = Path(steam_root) / "steamapps" / "compatdata" / str(appid) / "pfx"
    if not pfx.is_dir():
        return None
    users = pfx / "drive_c" / "users" / "steamuser"
    home = str(users)
    v = {"<home>": home, "<osUserName>": "steamuser",
         "<winAppData>": str(users / "AppData" / "Roaming"),
         "<winLocalAppData>": str(users / "AppData" / "Local"),
         "<winLocalAppDataLow>": str(users / "AppData" / "LocalLow"),
         "<winDocuments>": str(users / "Documents"),
         "<winPublic>": str(pfx / "drive_c" / "users" / "Public"),
         "<winProgramData>": str(pfx / "drive_c" / "ProgramData"),
         "<winDir>": str(pfx / "drive_c" / "windows")}
    ids = [str(account), str(account + 76561197960265728)] if account else []
    return Context(OS_WINDOWS, home, v, [str(steam_root)], ids, prefix=str(pfx))


def wanted_tags(tags: Iterable[str], opts: Options) -> bool:
    tags = list(tags)
    if not tags:
        return opts.untagged
    return (opts.tag_save and TAG_SAVE in tags) or (opts.tag_config and TAG_CONFIG in tags)


def applies(whens: Iterable[Iterable[str]], osname: str, opts: Options) -> bool:
    """A ``when`` list matches when one of its conditions fits this OS (or other_os) and Steam."""
    whens = [list(w) for w in whens]
    if not whens:
        return True
    for w in whens:
        os_ok = not w[0] or w[0] == osname or opts.other_os
        store_ok = not w[1] or w[1] == STORE_STEAM
        if os_ok and store_ok:
            return True
    return False


def _expand(template: str, ctx: Context, game_dirs: list[str], base_dirs: list[str]) -> list[str]:
    """Every glob pattern a template stands for (several roots/game folders → several patterns)."""
    def esc(text: str) -> str:
        return glob.escape(text)

    patterns = [template.replace("\\", "/")]
    if "<storeUserId>" in patterns[0]:
        ids = ctx.store_user_ids or ["*"]
        patterns = [p.replace("<storeUserId>", i) for p in patterns for i in ids]
    for key, value in ctx.values.items():
        if key in patterns[0]:
            patterns = [p.replace(key, esc(value.replace("\\", "/"))) for p in patterns]
    if "<base>" in patterns[0]:
        patterns = [p.replace("<base>", esc(b.replace("\\", "/"))) for p in patterns for b in base_dirs]
    if "<root>" in (patterns[0] if patterns else ""):
        patterns = [p.replace("<root>", esc(r.replace("\\", "/"))) for p in patterns for r in ctx.roots]
    if patterns and "<game>" in patterns[0]:
        patterns = [p.replace("<game>", esc(g)) for p in patterns for g in game_dirs]
    return [p for p in patterns if "<" not in p or not re.search(r"<[A-Za-z]+>", p)]


def base_dirs_for(appid: int, entry: dict, ctx: Context, installdirs: Mapping[int, str]) -> tuple[list[str], list[str]]:
    """(game folder names, full ``<base>`` folders) for one game."""
    names: list[str] = []
    real = installdirs.get(appid, "")
    if real:
        names.append(real)
    for d in entry.get("dirs") or []:
        if d not in names:
            names.append(d)
    if not names and entry.get("name"):
        names.append(str(entry.get("name")))
    names = [n for n in names if n and n.strip(" ./\\") and "/" not in n and "\\" not in n and n != ".."]
    bases: list[str] = []
    for root in ctx.roots:
        for n in names:
            for cand in (os.path.join(root, "steamapps", "common", n), os.path.join(root, n)):
                if os.path.isdir(cand) and cand not in bases:
                    bases.append(cand)
    return names, bases


@dataclass
class Location:
    """One found file or folder (a match of a manifest path)."""
    path: str          # absolute, on this PC
    portable: str      # with placeholders, for another PC
    kind: str          # "file" | "dir"
    files: int = 0
    size: int = 0
    tags: tuple[str, ...] = ()


@dataclass
class RegistryKey:
    key: str
    tags: tuple[str, ...] = ()


@dataclass
class Found:
    appid: int
    name: str
    locations: list[Location] = field(default_factory=list)
    registry: list[RegistryKey] = field(default_factory=list)

    @property
    def files(self) -> int:
        return sum(loc.files for loc in self.locations)

    @property
    def size(self) -> int:
        return sum(loc.size for loc in self.locations)

    @property
    def modified(self) -> float:
        best = 0.0
        for loc in self.locations:
            for p in _walk(Path(loc.path)):
                try:
                    best = max(best, p.stat().st_mtime)
                except OSError:
                    pass
        return best


def _walk(path: Path) -> Iterable[Path]:
    if path.is_file():
        yield path
        return
    try:
        for p in sorted(path.rglob("*")):
            if p.is_file():
                yield p
    except OSError:
        return


def _stats(path: Path) -> tuple[int, int]:
    files = size = 0
    for p in _walk(path):
        try:
            size += p.stat().st_size
            files += 1
        except OSError:
            pass
    return files, size


def to_portable(path: str, ctx: Context, bases: list[str]) -> str:
    """``C:/Users/x/AppData/Roaming/Game/a.sav`` → ``<winAppData>/Game/a.sav`` (best effort)."""
    norm = path.replace("\\", "/")
    values = dict(ctx.values)
    if bases:
        values["<base>"] = bases[0]
    for key in PORTABLE_ORDER:
        if key == "<root>":
            for root in ctx.roots:
                r = root.replace("\\", "/").rstrip("/")
                if norm.lower().startswith(r.lower() + "/"):
                    return "<root>" + norm[len(r):]
            continue
        val = values.get(key)
        if not val:
            continue
        v = val.replace("\\", "/").rstrip("/")
        if norm == v or norm.lower().startswith(v.lower() + "/"):
            return key + norm[len(v):]
    return norm


def from_portable(portable: str, ctx: Context, bases: list[str]) -> Optional[str]:
    """The reverse of :func:`to_portable` on this PC; None when a placeholder has no value here."""
    text = portable.replace("\\", "/")
    m = re.match(r"^(<[A-Za-z]+>)(.*)$", text)
    if not m:
        return text if os.path.isabs(text) else None
    key, rest = m.group(1), m.group(2)
    if key == "<base>":
        val = bases[0] if bases else ""
    elif key == "<root>":
        val = ctx.roots[0] if ctx.roots else ""
    else:
        val = ctx.values.get(key, "")
    if not val:
        return None
    full = val.replace("\\", "/").rstrip("/") + rest
    return os.path.normpath(full)


def locate(appid: int, entry: dict, ctx: Context, opts: Options,
           installdirs: Mapping[int, str] | None = None, *, skip: Iterable[str] = ()) -> Found:
    """Every existing file/folder the manifest names for one game, on this PC (or Proton prefix)."""
    installdirs = installdirs or {}
    names, bases = base_dirs_for(appid, entry, ctx, installdirs)
    found = Found(appid, str(entry.get("name") or f"App {appid}"))
    seen: set[str] = {os.path.normcase(os.path.normpath(s)) for s in skip}
    for raw in entry.get("files") or []:
        if not isinstance(raw, (list, tuple)) or not raw:
            continue
        template = str(raw[0])
        tags = [str(t) for t in (raw[1] if len(raw) > 1 else [])]
        whens = raw[2] if len(raw) > 2 else []
        if template.startswith("./") or template.startswith("../"):
            continue
        if not wanted_tags(tags, opts):
            continue
        # entries for Windows are checked inside a Proton prefix too (ctx.os == windows there)
        if not applies(whens, ctx.os, opts):
            continue
        template = template.replace("<storeGameId>", str(appid))
        for pattern in _expand(template, ctx, names, bases):
            for hit in sorted(glob.glob(pattern, recursive=True)):
                norm = os.path.normcase(os.path.normpath(hit))
                if norm in seen or any(norm.startswith(s + os.sep) for s in seen):
                    continue
                if not os.path.exists(hit) or _too_broad(hit, ctx):
                    continue
                seen.add(norm)
                kind = "dir" if os.path.isdir(hit) else "file"
                files, size = _stats(Path(hit))
                if kind == "dir" and files == 0:
                    continue
                found.locations.append(Location(os.path.normpath(hit), to_portable(hit, ctx, bases),
                                                kind, files, size, tuple(tags)))
    if ctx.os == OS_WINDOWS and not ctx.prefix:
        for raw in entry.get("registry") or []:
            if not isinstance(raw, (list, tuple)) or not raw:
                continue
            tags = [str(t) for t in (raw[1] if len(raw) > 1 else [])]
            whens = raw[2] if len(raw) > 2 else []
            if wanted_tags(tags, opts) and applies(whens, OS_WINDOWS, opts):
                found.registry.append(RegistryKey(str(raw[0]), tuple(tags)))
    # nested matches: keep only the outermost folder
    found.locations = _outermost(found.locations)
    return found


def _outermost(locs: list[Location]) -> list[Location]:
    out: list[Location] = []
    for loc in sorted(locs, key=lambda l: len(l.path)):
        p = os.path.normcase(loc.path)
        if any(p == os.path.normcase(o.path) or p.startswith(os.path.normcase(o.path) + os.sep)
               for o in out if o.kind == "dir"):
            continue
        out.append(loc)
    return sorted(out, key=lambda l: l.path.lower())


def _too_broad(path: str, ctx: Context) -> bool:
    """Never take a whole well-known folder (home, AppData, Documents, a library root …)."""
    norm = os.path.normcase(os.path.normpath(path))
    protected = {os.path.normcase(os.path.normpath(v)) for v in ctx.values.values() if v and os.path.isabs(v)}
    protected |= {os.path.normcase(os.path.normpath(r)) for r in ctx.roots}
    for r in ctx.roots:
        protected.add(os.path.normcase(os.path.normpath(os.path.join(r, "steamapps"))))
        protected.add(os.path.normcase(os.path.normpath(os.path.join(r, "steamapps", "common"))))
    anchor = os.path.normcase(os.path.splitdrive(norm)[0] + os.sep)
    return norm in protected or norm == anchor


def find(appids: Iterable[int], manifest: Manifest, opts: Options, *, steam: Optional[Path],
         steam_roots: Iterable[Path] = (), installdirs: Mapping[int, str] | None = None,
         account: int = 0, names: Optional[Callable[[int], str]] = None,
         skip: Iterable[str] = (), progress: Optional[Callable[[int, int], None]] = None,
         platform: Optional[str] = None) -> list[Found]:
    """Look up every game of ``appids`` that the manifest knows and return those with something found."""
    roots = list(steam_roots)
    ctx = system_context(roots, opts.extra_roots, account=account, platform=platform)
    skip = list(skip)
    out: list[Found] = []
    ids = [a for a in appids if manifest.get(a) is not None]
    for i, appid in enumerate(ids):
        entry = manifest.get(appid) or {}
        found = locate(appid, entry, ctx, opts, installdirs, skip=skip)
        if opts.proton and ctx.os == OS_LINUX:
            for root in roots:
                pctx = proton_context(root, appid, account)
                if pctx is None:
                    continue
                more = locate(appid, entry, pctx, opts, installdirs, skip=skip + [l.path for l in found.locations])
                for loc in more.locations:
                    loc.portable = "<proton>" + loc.portable if loc.portable.startswith("<") else loc.portable
                found.locations.extend(more.locations)
        if names is not None:
            label = names(appid)
            if label and not label.startswith("App "):
                found.name = label
        if found.locations or found.registry:
            out.append(found)
        if progress is not None and (i % 50 == 0 or i == len(ids) - 1):
            progress(i + 1, len(ids))
    return out


def installdirs_of(steam_roots: Iterable[Path]) -> dict[int, str]:
    """AppID → real install folder name from every ``appmanifest_*.acf``."""
    out: dict[int, str] = {}
    pat_id = re.compile(r'"appid"\s+"(\d+)"', re.I)
    pat_dir = re.compile(r'"installdir"\s+"([^"]+)"', re.I)
    for root in steam_roots:
        try:
            manifests = sorted((Path(root) / "steamapps").glob("appmanifest_*.acf"))
        except OSError:
            continue
        for m in manifests:
            try:
                text = m.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            a, d = pat_id.search(text), pat_dir.search(text)
            if a and d:
                out[int(a.group(1))] = d.group(1)
    return out


def resolver(appid: int, manifest: Optional[Manifest], *, steam_roots: Iterable[Path] = (),
             extra_roots: Iterable[str] = (), account: int = 0, platform: Optional[str] = None,
             installdirs: Mapping[int, str] | None = None, env: Optional[Mapping[str, str]] = None,
             home: Optional[str] = None) -> Callable[[dict], Optional[Path]]:
    """For :func:`savegames.restore`: a recorded location → its place on this PC (None = skip).

    The portable path is filled in for this computer first (another user name, another drive,
    a moved Documents folder all work); only when a placeholder has no meaning here (a Windows
    path on Linux without a Proton prefix …) the original absolute path is tried, and only on
    the same kind of system.
    """
    roots = list(steam_roots)
    ctx = system_context(roots, extra_roots, account=account, platform=platform, env=env, home=home)
    entry = (manifest.get(appid) if manifest is not None else None) or {"name": "", "dirs": []}
    _, bases = base_dirs_for(appid, entry, ctx, installdirs or {})

    def resolve(loc: dict) -> Optional[Path]:
        portable = str(loc.get("portable") or "")
        if portable.startswith("<proton>"):
            for root in roots:
                pctx = proton_context(root, appid, account)
                if pctx is not None:
                    _, pbases = base_dirs_for(appid, entry, pctx, installdirs or {})
                    place = from_portable(portable[len("<proton>"):], pctx, pbases)
                    if place:
                        return Path(place)
            return None
        place = from_portable(portable, ctx, bases) if portable else None
        if place:
            return Path(place)
        orig = str(loc.get("original") or "")
        win_path = bool(re.match(r"^[A-Za-z]:[\\/]", orig))
        if orig and win_path == (ctx.os == OS_WINDOWS) and os.path.isabs(orig):
            return Path(orig)
        return None
    return resolve
