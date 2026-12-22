"""Screenshots and Workshop files of this PC (checklist item I, v4.0.6). No window, no Qt.

Screenshots live in ``<Steam>/userdata/<account>/760/remote/<game>/screenshots`` with small
copies in ``thumbnails`` and one index per account, ``760/screenshots.vdf``. Workshop files live in
``steamapps/workshop/content/<appid>/<item>`` and are listed in ``appworkshop_<appid>.acf``.

Safety rules:

* The index belongs to Steam, and Steam overwrites it from memory. Everything that changes it
  (:func:`delete`, :func:`restore`, :func:`add_pictures`) refuses to work while Steam runs.
* Pictures are only deleted after a ZIP with them, their small copies and their index entries was
  written *and* read back. :func:`restore` puts such a ZIP back.
* A copy of the old index is kept beside the backups before every change.
* Nothing here uploads, publishes or unsubscribes. For that the window opens Steam's own pages.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterable, Optional

from . import safe_store, storage
from .library import library_folders
from .savegames import accounts

SHOT_SUFFIXES = (".jpg", ".jpeg", ".png")
PICTURE_SUFFIXES = (*SHOT_SUFFIXES, ".bmp", ".webp")
MANIFEST = "media.json"
NOT_UPLOADED = "18446744073709551615"       # Steam's "no handle yet"
THUMB_WIDTH = 200
STEAM_MAX_SIDE = 16000                      # larger pictures are refused by Steam's uploader
STEAM_MAX_PIXELS = 26_210_175

SHOW_ALL, SHOW_LOCAL, SHOW_UPLOADED, SHOW_UNLISTED = "all", "local", "uploaded", "unlisted"
SHOWS = (SHOW_ALL, SHOW_LOCAL, SHOW_UPLOADED, SHOW_UNLISTED)
SORTS = ("newest", "oldest", "largest", "smallest")
SHOT_DOUBLE = ("open", "folder", "steam")
EXPORT_KINDS = ("zip", "folder")
IMPORT_DATES = ("file", "now")

W_OK, W_OUTDATED, W_GONE, W_MISSING, W_UNLISTED, W_ORPHAN = (
    "ok", "outdated", "gone", "missing", "unlisted", "orphan")
W_SHOWS = ("all", "outdated", "problems", "orphan")
W_DOUBLE = ("web", "steam", "folder")

DEFAULTS: dict[str, Any] = {
    "shots_show": SHOW_ALL, "shots_sort": "newest", "shots_double": "open", "shots_thumb_size": 160,
    "shots_autoscan": True, "shots_all_accounts": False,
    "shots_export_kind": "zip", "shots_export_readable": True, "shots_export_folders": True,
    "shots_add_date": "file", "shots_add_quality": 90, "shots_add_max_side": 0,
    "shots_backup_dir": "", "shots_backup_keep": 20,
    "workshop_show": "all", "workshop_double": "web", "workshop_titles": True,
}
CHOICES = {"shots_show": SHOWS, "shots_sort": SORTS, "shots_double": SHOT_DOUBLE, "shots_export_kind": EXPORT_KINDS,
           "shots_add_date": IMPORT_DATES, "workshop_show": W_SHOWS, "workshop_double": W_DOUBLE}
LIMITS = {"shots_thumb_size": (80, 400), "shots_add_quality": (50, 100), "shots_add_max_side": (0, STEAM_MAX_SIDE),
          "shots_backup_keep": (0, 999)}


def options_from(source: Any) -> dict[str, Any]:
    """The options of this page from settings or a plain dict; whatever makes no sense becomes the default."""
    out: dict[str, Any] = {}
    for key, default in DEFAULTS.items():
        value = source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)
        if key in CHOICES:
            value = value if value in CHOICES[key] else default
        elif key in LIMITS:
            low, high = LIMITS[key]
            try:
                value = max(low, min(high, int(value)))
            except (TypeError, ValueError, OverflowError):
                value = default
        elif isinstance(default, bool):
            value = value if isinstance(value, bool) else default
        else:
            value = str(value or "").strip()
        out[key] = value
    return out


DETAILS_URL = "https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/"
DETAILS_BATCH = 100
STEAM_SHOTS_URL = "steam://open/screenshots"


class MediaError(Exception):
    """``key`` is the text for the person, ``args`` its placeholders."""

    def __init__(self, key: str, **values: Any) -> None:
        super().__init__(key)
        self.key, self.values = key, values


# -- Valve's text format -------------------------------------------------------------------------------
_TOKEN = re.compile(r'\s*(?://[^\n]*\n\s*)*(?:"((?:[^"\\]|\\.)*)"|([{}])|([^\s"{}]+))', re.S)
_UNESCAPE = {"n": "\n", "t": "\t", "\\": "\\", '"': '"'}
Pairs = list      # [(key, text or Pairs), …]: order and double keys survive


def parse_vdf(text: str) -> Pairs:
    root: Pairs = []
    stack, key, pos = [root], None, 0
    text = text.lstrip("\ufeff")
    end = len(text.rstrip())
    while pos < end:
        m = _TOKEN.match(text, pos)
        if m is None:
            raise ValueError(f"unexpected text at {pos}")
        pos = m.end()
        if m[2] == "{":
            if key is None:
                raise ValueError("block without a name")
            block: Pairs = []
            stack[-1].append((key, block))
            stack.append(block)
            key = None
        elif m[2] == "}":
            if key is not None or len(stack) == 1:
                raise ValueError("block closed too early")
            stack.pop()
        else:
            word = re.sub(r"\\(.)", lambda e: _UNESCAPE.get(e[1], e[0]), m[1], flags=re.S) if m[1] is not None else m[3]
            if key is None:
                key = word
            else:
                stack[-1].append((key, word))
                key = None
    if key is not None or len(stack) != 1:
        raise ValueError("the file ends too early")
    return root


def dump_vdf(pairs: Pairs, depth: int = 0) -> str:
    def quoted(text: str) -> str:
        for raw, safe in (("\\", "\\\\"), ('"', '\\"'), ("\n", "\\n"), ("\t", "\\t")):
            text = text.replace(raw, safe)
        return f'"{text}"'

    tab, out = "\t" * depth, []
    for key, value in pairs:
        if isinstance(value, list):
            out.append(f"{tab}{quoted(key)}\n{tab}{{\n{dump_vdf(value, depth + 1)}{tab}}}\n")
        else:
            out.append(f"{tab}{quoted(key)}\t\t{quoted(value)}\n")
    return "".join(out)


def get(pairs: Any, name: str, default: Any = "") -> Any:
    """First value of a key; upper and lower case do not matter to Steam either."""
    if isinstance(pairs, list):
        for key, value in pairs:
            if key.casefold() == name.casefold():
                return value
    return default


def _int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


# -- screenshots -----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Shot:
    account: int
    game: str               # folder name: an AppID, or the long number of a shortcut
    path: Path
    size: int
    taken: float
    thumb: Optional[Path] = None
    width: int = 0
    height: int = 0
    caption: str = ""
    listed: bool = False    # Steam's index knows it
    uploaded: bool = False

    @property
    def rel(self) -> str:
        """The name in Steam's index."""
        return f"{self.game}/screenshots/{self.path.name}"


@dataclass
class GameShots:
    game: str
    name: str
    shots: list[Shot] = field(default_factory=list)

    @property
    def count(self) -> int:
        return len(self.shots)

    @property
    def size(self) -> int:
        return sum(s.size for s in self.shots)

    @property
    def newest(self) -> float:
        return max((s.taken for s in self.shots), default=0.0)

    @property
    def uploaded(self) -> int:
        return sum(s.uploaded for s in self.shots)


@dataclass
class ShotReport:
    shots: list[Shot] = field(default_factory=list)
    shortcuts: dict[str, str] = field(default_factory=dict)     # names of games that are not from Steam
    problems: list[str] = field(default_factory=list)           # unreadable index files

    @property
    def size(self) -> int:
        return sum(s.size for s in self.shots)


def index_path(steam: Path, account: int) -> Path:
    return Path(steam) / "userdata" / str(account) / "760" / "screenshots.vdf"


def remote_path(steam: Path, account: int) -> Path:
    return Path(steam) / "userdata" / str(account) / "760" / "remote"


def read_index(path: Path) -> Pairs:
    if not path.exists():
        return [("screenshots", [])]
    pairs = parse_vdf(path.read_text(encoding="utf-8"))
    if len(pairs) != 1 or not isinstance(pairs[0][1], list):
        raise ValueError("not a list of screenshots")
    return pairs


def _entries(index: Pairs) -> Iterable[tuple[str, Pairs]]:
    """(game, entry) of every screenshot in an index."""
    for game, block in index[0][1]:
        if isinstance(block, list) and game.isdigit():
            for _number, entry in block:
                if isinstance(entry, list):
                    yield game, entry


def _name_time(name: str) -> float:
    """``20261221234510_1.jpg`` -> time stamp, 0 if the name says nothing."""
    m = re.match(r"(\d{14})_\d+\.", name)
    try:
        return time.mktime(time.strptime(m[1], "%Y%m%d%H%M%S")) if m else 0.0
    except (ValueError, OverflowError):
        return 0.0


def scan_shots(steam: Optional[Path], account: int = 0) -> ShotReport:
    """Every screenshot on the disk; ``account`` 0 = all accounts of this PC."""
    report = ShotReport()
    if steam is None:
        return report
    for acc in ([account] if account else accounts(steam)):
        known: dict[str, Pairs] = {}
        try:
            index = read_index(index_path(steam, acc))
        except (OSError, ValueError) as exc:
            report.problems.append(f"{index_path(steam, acc)}: {exc}")
        else:
            known = {str(get(e, "filename")).replace("\\", "/").casefold(): e for _g, e in _entries(index)}
            names = get(index[0][1], "shortcutnames", [])
            if isinstance(names, list):
                report.shortcuts.update({k: v for k, v in names if isinstance(v, str) and v})
        try:
            games = [g for g in remote_path(steam, acc).iterdir() if g.name.isdigit()]
        except OSError:
            continue
        for game in games:
            folder = game / "screenshots"
            try:
                files = [f for f in folder.iterdir() if f.suffix.lower() in SHOT_SUFFIXES and f.is_file()]
            except OSError:
                continue
            for file in files:
                try:
                    st = file.stat()
                except OSError:
                    continue
                entry = known.get(f"{game.name}/screenshots/{file.name}".casefold())
                thumb = folder / "thumbnails" / file.name
                report.shots.append(Shot(
                    acc, game.name, file, st.st_size,
                    float(_int(get(entry, "creation"))) or _name_time(file.name) or st.st_mtime,
                    thumb if thumb.is_file() else None, _int(get(entry, "width")), _int(get(entry, "height")),
                    str(get(entry, "caption")), entry is not None, _int(get(entry, "publishedfileid")) > 0))
    return report


def pick(shots: Iterable[Shot], show: str = SHOW_ALL, sort: str = "newest") -> list[Shot]:
    wanted = {SHOW_LOCAL: lambda s: not s.uploaded, SHOW_UPLOADED: lambda s: s.uploaded,
              SHOW_UNLISTED: lambda s: not s.listed}.get(show, lambda s: True)
    key = (lambda s: s.size) if sort in ("largest", "smallest") else (lambda s: s.taken)
    return sorted(filter(wanted, shots), key=key, reverse=sort not in ("oldest", "smallest"))


def by_game(shots: Iterable[Shot], name: Callable[[str], str]) -> list[GameShots]:
    rows: dict[str, GameShots] = {}
    for shot in shots:
        if shot.game not in rows:
            rows[shot.game] = GameShots(shot.game, name(shot.game))
        rows[shot.game].shots.append(shot)
    return sorted(rows.values(), key=lambda r: (-r.newest, r.name.casefold()))


def is_shot(path: Path, steam: Path) -> bool:
    """Only pictures directly in ``userdata/<n>/760/remote/<n>/screenshots`` may be changed."""
    try:
        parts = Path(path).resolve().relative_to(Path(steam).resolve() / "userdata").parts
    except (ValueError, OSError):
        return False
    return (len(parts) == 6 and parts[0].isdigit() and parts[1:3] == ("760", "remote") and parts[3].isdigit()
            and parts[4] == "screenshots" and Path(parts[5]).suffix.lower() in SHOT_SUFFIXES)


# -- changing the index ------------------------------------------------------------------------------------
def _write_index(path: Path, index: Pairs, safety: Path) -> None:
    text = dump_vdf(index)
    if parse_vdf(text) != index:
        raise MediaError("med_err_index", detail=str(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        start = f"screenshots-{path.parent.parent.name}-"
        old = _unique(safety / f"{start}{_stamp(time.time())}.vdf")
        os.makedirs(old.parent, exist_ok=True)
        shutil.copy2(path, old)
        for stale in sorted(n for n in os.listdir(old.parent) if n.startswith(start) and n.endswith(".vdf"))[:-20]:
            os.remove(safe_store.inside(old.parent, stale))
    safe_store.atomic_write_text(path, text, keep_backup=False)


def _load_index(path: Path) -> Pairs:
    try:
        return read_index(path)
    except (OSError, ValueError) as exc:
        raise MediaError("med_err_index", detail=f"{path}: {exc}") from exc


def _put(index: Pairs, game: str, entries: Iterable[Pairs]) -> None:
    """Add entries to a game's block, numbered on like Steam does it."""
    root = index[0][1]
    block = get(root, game, None)
    if not isinstance(block, list):
        block = []
        at = next((i for i, (k, _v) in enumerate(root) if k.casefold() == "shortcutnames"), len(root))
        root.insert(at, (game, block))
    for entry in entries:
        block.append((str(max((_int(k) for k, _v in block), default=-1) + 1), entry))


def _drop(index: Pairs, names: set[str]) -> list[tuple[str, Pairs]]:
    """Take the entries with these file names out; the rest of each game is numbered again from 0."""
    taken = []
    for game, block in index[0][1]:
        if not isinstance(block, list) or not game.isdigit():
            continue
        rest = []
        for _number, entry in block:
            if isinstance(entry, list) and str(get(entry, "filename")).replace("\\", "/").casefold() in names:
                taken.append((game, entry))
            else:
                rest.append(entry)
        if len(rest) != len(block):
            block[:] = [(str(i), e) for i, e in enumerate(rest)]
    return taken


def _stamp(now: float) -> str:
    return time.strftime("%Y%m%d-%H%M%S", time.localtime(now))


def _unique(path: Path) -> Path:
    """A free name next to ``path``; a link that leads out of the folder is refused."""
    i, cand = 2, safe_store.inside(path.parent, path.name)
    while os.path.exists(cand):
        cand = safe_store.inside(path.parent, f"{path.stem}-{i}{path.suffix}")
        i += 1
    return Path(cand)


def _need_steam_closed(running: Callable[[], bool]) -> None:
    if running():
        raise MediaError("med_err_steam_runs")


# -- delete and put back --------------------------------------------------------------------------------------
@dataclass
class Backup:
    path: Path
    created: float
    files: int
    size: int
    games: list[str]


@dataclass
class Outcome:
    done: int = 0
    size: int = 0
    skipped: int = 0
    backup: Optional[Path] = None
    problems: list[str] = field(default_factory=list)


def delete(shots: Iterable[Shot], steam: Path, folder: Path, *, running: Callable[[], bool], keep: int = 20,
           now: Optional[float] = None) -> Outcome:
    """Move screenshots into a ZIP in ``folder``. Uploaded copies on the Steam profile stay."""
    shots = [s for s in shots if s.path.exists()]
    out = Outcome()
    if not shots:
        return out
    for shot in shots:
        if not is_shot(shot.path, steam):
            raise MediaError("med_err_place", path=str(shot.path))
    _need_steam_closed(running)
    now = time.time() if now is None else now
    by_account: dict[int, set[str]] = {}
    for s in shots:
        by_account.setdefault(s.account, set()).add(s.rel.casefold())
    indexes, entries = {}, []
    for acc, names in by_account.items():
        path = index_path(steam, acc)
        if path.exists():
            index = _load_index(path)
            entries += [{"account": acc, "game": g, "entry": e} for g, e in _drop(index, names)]
            indexes[path] = index
    out.backup = _unique(folder / f"screenshots-{_stamp(now)}.zip")
    os.makedirs(out.backup.parent, exist_ok=True)
    files: dict[str, Path] = {}
    for s in shots:
        base = f"{s.account}/{s.game}/screenshots"
        files[f"{base}/{s.path.name}"] = s.path
        if s.thumb is not None and s.thumb.is_file():
            files[f"{base}/thumbnails/{s.path.name}"] = s.thumb
    info = {"created": now, "files": len(shots), "size": sum(s.size for s in shots),
            "games": sorted({s.game for s in shots}), "entries": entries}
    try:
        with zipfile.ZipFile(out.backup, "w", zipfile.ZIP_STORED) as z:      # JPG does not get smaller
            z.writestr(MANIFEST, json.dumps(info, ensure_ascii=False, indent=1))
            for name, path in files.items():
                z.write(path, name)
        with zipfile.ZipFile(out.backup) as z:
            sizes = {i.filename: i.file_size for i in z.infolist()}
            if z.testzip() is not None or any(sizes.get(n) != p.stat().st_size for n, p in files.items()):
                raise OSError("the backup could not be read back")
    except (OSError, zipfile.BadZipFile) as exc:
        out.backup.unlink(missing_ok=True)
        raise MediaError("med_err_backup", detail=str(exc)) from exc
    _need_steam_closed(running)         # a large backup takes a while
    for path, index in indexes.items():
        _write_index(path, index, folder / "index")
    for s in shots:
        try:
            s.path.unlink()
            if s.thumb is not None:
                s.thumb.unlink(missing_ok=True)
        except OSError as exc:
            out.problems.append(f"{s.path.name}: {exc}")
        else:
            out.done += 1
            out.size += s.size
    prune(folder, keep, spare=out.backup)
    return out


def list_backups(folder: Path) -> list[Backup]:
    found = []
    for path in Path(folder).glob("screenshots-*.zip"):
        try:
            with zipfile.ZipFile(path) as z:
                info = json.loads(z.read(MANIFEST))
            found.append(Backup(path, float(info["created"]), int(info["files"]), int(info["size"]),
                                [str(g) for g in info["games"]]))
        except (OSError, zipfile.BadZipFile, KeyError, TypeError, ValueError):
            continue
    return sorted(found, key=lambda b: b.created, reverse=True)


def prune(folder: Path, keep: int, spare: Optional[Path] = None) -> list[Path]:
    """Drop the oldest backups beyond ``keep``; 0 keeps all of them."""
    if keep <= 0:
        return []
    gone = [b.path for b in list_backups(folder)[keep:] if b.path != spare]
    for path in gone:
        path.unlink(missing_ok=True)
    return gone


def _member(name: str) -> Optional[tuple[int, str, bool, str]]:
    """``7/220/screenshots/[thumbnails/]x.jpg`` -> (account, game, small copy?, file name); None = not ours."""
    parts = PurePosixPath(name).parts
    small = len(parts) == 5 and parts[3] == "thumbnails"
    if (len(parts) != 4 and not small) or not (parts[0].isdigit() and parts[1].isdigit()) or parts[2] != "screenshots":
        return None
    file = parts[-1]
    if "\\" in name or ":" in name or file in ("..", ".") or Path(file).suffix.lower() not in SHOT_SUFFIXES:
        return None
    return int(parts[0]), parts[1], small, file


def restore(backup: Path, steam: Path, folder: Path, *, running: Callable[[], bool]) -> Outcome:
    """Put a backup back. Pictures that exist again meanwhile are left alone."""
    _need_steam_closed(running)
    out = Outcome(backup=backup)
    try:
        with zipfile.ZipFile(backup) as z:
            info = json.loads(z.read(MANIFEST))
            saved: dict[int, list] = {}
            for item in info["entries"]:
                saved.setdefault(int(item["account"]), []).append((str(item["game"]), _pairs(item["entry"])))
            indexes = {acc: _load_index(index_path(steam, acc)) for acc in saved}
            for member in z.infolist():
                place = _member(member.filename)
                if place is None:
                    continue
                acc, game, small, file = place
                target = remote_path(steam, acc) / game / "screenshots"
                target = target / "thumbnails" / file if small else target / file
                if target.exists():
                    out.skipped += not small
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with z.open(member) as src, open(target, "xb") as dst:
                    shutil.copyfileobj(src, dst)
                stamp = _name_time(file) or info["created"]
                os.utime(target, (stamp, stamp))
                if not small:
                    out.done += 1
                    out.size += member.file_size
    except MediaError:
        raise
    except (OSError, zipfile.BadZipFile, KeyError, TypeError, ValueError) as exc:
        raise MediaError("med_err_restore", detail=str(exc)) from exc
    for acc, entries in saved.items():
        index = indexes[acc]
        have = {str(get(e, "filename")).casefold() for _g, e in _entries(index)}
        fresh = [(g, e) for g, e in entries if g.isdigit() and str(get(e, "filename")).casefold() not in have]
        for game, entry in fresh:
            _put(index, game, [entry])
        if fresh:
            _write_index(index_path(steam, acc), index, folder / "index")
    return out


def _pairs(value: Any) -> Pairs:
    """JSON made lists of the pairs."""
    return [(str(k), _pairs(v) if isinstance(v, list) else str(v)) for k, v in value]


# -- own pictures into Steam -----------------------------------------------------------------------------------
Encoder = Callable[[Path, Path, Path, int, int, int], tuple[int, int]]
"""(picture, JPG to write, small JPG to write, quality, longest side, most pixels) -> (width, height)"""


def add_pictures(pictures: Iterable[Path], steam: Path, account: int, game: str, folder: Path, encode: Encoder, *,
                 running: Callable[[], bool], quality: int = 90, max_side: int = 0, date: str = "file",
                 shortcut: str = "", now: Optional[float] = None) -> Outcome:
    """Copy pictures as JPG into a game's screenshots, so that Steam's own manager offers them for upload."""
    if not game.isdigit() or account <= 0:
        raise MediaError("med_err_target")
    _need_steam_closed(running)
    now = time.time() if now is None else now
    path, out = index_path(steam, account), Outcome()
    index = _load_index(path)
    target = remote_path(steam, account) / game / "screenshots"
    (target / "thumbnails").mkdir(parents=True, exist_ok=True)
    side = min(max_side, STEAM_MAX_SIDE) if max_side > 0 else STEAM_MAX_SIDE
    entries, made = [], []
    for picture in pictures:
        files: tuple[Path, ...] = ()
        try:
            stamp = int(picture.stat().st_mtime if date == "file" else now)
            i = 1
            while (target / (name := f"{time.strftime('%Y%m%d%H%M%S', time.localtime(stamp))}_{i}.jpg")).exists():
                i += 1
            files = (target / name, target / "thumbnails" / name)
            width, height = encode(picture, *files, quality, side, STEAM_MAX_PIXELS)
            os.utime(files[0], (stamp, stamp))
        except (OSError, ValueError) as exc:
            for file in files:          # only what this picture left behind
                file.unlink(missing_ok=True)
            out.problems.append(f"{picture.name}: {exc}")
            continue
        made += files
        rel = f"{game}/screenshots/{name}"
        entries.append([("type", "1"), ("filename", rel), ("thumbnail", f"{game}/screenshots/thumbnails/{name}"),
                        ("vrfilename", ""), ("imported", "0"), ("width", str(width)), ("height", str(height)),
                        ("gameid", game), ("creation", str(stamp)), ("caption", ""), ("Permissions", "2"),
                        ("hscreenshot", NOT_UPLOADED)])
        out.done += 1
        out.size += files[0].stat().st_size
    if not entries:
        return out
    try:
        _need_steam_closed(running)
        _put(index, game, entries)
        if shortcut:
            names = get(index[0][1], "shortcutnames", None)
            if not isinstance(names, list):
                names = []
                index[0][1].append(("shortcutnames", names))
            if not get(names, game):
                names.append((game, shortcut))
        _write_index(path, index, folder / "index")
    except (MediaError, OSError):
        for file in made:
            file.unlink(missing_ok=True)
        raise
    return out


# -- export -------------------------------------------------------------------------------------------------------
def safe_name(text: str, fallback: str = "Steam") -> str:
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', " ", text)
    text = re.sub(r"\s+", " ", text).strip(" .")[:80].strip(" .")
    if re.fullmatch(r"(?i)con|prn|aux|nul|com\d|lpt\d", text):
        text += "_"
    return text or fallback


def export_names(shots: Iterable[Shot], name: Callable[[str], str], *, readable: bool = True,
                 folders: bool = True) -> list[tuple[Shot, str]]:
    """Where every picture goes, with "/" between folders. No name appears twice."""
    used: set[str] = set()
    plan = []
    for shot in shots:
        title = safe_name(name(shot.game), shot.game)
        stem = f"{title} {time.strftime('%Y-%m-%d %H-%M-%S', time.localtime(shot.taken))}" if readable else shot.path.stem
        base = f"{title}/{stem}" if folders else stem
        full, i = f"{base}{shot.path.suffix.lower()}", 2
        while full.casefold() in used:
            full, i = f"{base} ({i}){shot.path.suffix.lower()}", i + 1
        used.add(full.casefold())
        plan.append((shot, full))
    return plan


def export(shots: Iterable[Shot], target: Path, name: Callable[[str], str], *, kind: str = "zip", readable: bool = True,
           folders: bool = True, progress: Optional[Callable[[int, int], None]] = None) -> Outcome:
    """Copy pictures into a ZIP file or a folder. Files that are already there are never overwritten."""
    plan, out = export_names(shots, name, readable=readable, folders=folders), Outcome()
    if not plan:
        return out

    def run(put: Callable[[Shot, str], None]) -> None:
        for i, (shot, rel) in enumerate(plan, 1):
            try:
                put(shot, rel)
            except OSError as exc:
                if not shot.path.exists():
                    out.problems.append(f"{shot.path.name}: {exc}")
                    continue
                raise
            out.done += 1
            out.size += shot.size
            if progress is not None:
                progress(i, len(plan))

    if kind != "zip":
        def copy(shot: Shot, rel: str) -> None:
            file = target.joinpath(*rel.split("/"))
            file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(shot.path, _unique(file))

        run(copy)
        return out
    target.parent.mkdir(parents=True, exist_ok=True)
    handle, part = tempfile.mkstemp(".part", target.stem, target.parent)
    os.close(handle)
    try:
        with zipfile.ZipFile(part, "w", zipfile.ZIP_STORED, strict_timestamps=False) as z:
            run(lambda shot, rel: z.write(shot.path, rel))
        os.replace(part, target)
    finally:
        Path(part).unlink(missing_ok=True)
    return out


# -- Workshop ------------------------------------------------------------------------------------------------------
@dataclass
class WorkshopItem:
    appid: int
    item: str
    library: Path
    size: int = 0
    updated: int = 0            # version on this PC
    state: str = W_OK
    title: str = ""
    latest: int = 0             # version in the Workshop, 0 = not asked
    subscribers: int = 0

    @property
    def folder(self) -> Path:
        return self.library / "steamapps" / "workshop" / "content" / str(self.appid) / self.item

    @property
    def url(self) -> str:
        return f"https://steamcommunity.com/sharedfiles/filedetails/?id={self.item}"

    @property
    def steam_url(self) -> str:
        return f"steam://url/CommunityFilePage/{self.item}"


def subscriptions_url(appid: int) -> str:
    return f"https://steamcommunity.com/my/myworkshopfiles/?appid={int(appid)}&browsefilter=mysubscriptions"


def own_items_url(appid: int = 0) -> str:
    return "https://steamcommunity.com/my/myworkshopfiles/" + (f"?appid={int(appid)}" if appid else "")


def scan_workshop(steam: Optional[Path], size_of: Callable[[Path], int] = storage.folder_size) -> list[WorkshopItem]:
    """Every Workshop item on the disk or in Steam's lists."""
    items: list[WorkshopItem] = []
    libraries = library_folders(steam) if steam is not None else []
    installed = {int(m[1]) for lib in libraries for f in (lib / "steamapps").glob("appmanifest_*.acf")
                 if (m := re.search(r"_(\d+)\.acf$", f.name))}       # in any library, the files may lie in another one
    for library in libraries:
        steamapps = library / "steamapps"
        listed: dict[int, dict[str, Pairs]] = {}
        for file in (steamapps / "workshop").glob("appworkshop_*.acf"):
            m = re.search(r"_(\d+)\.acf$", file.name)
            try:
                root = get(parse_vdf(file.read_text(encoding="utf-8", errors="replace")), "AppWorkshop", [])
            except (OSError, ValueError):
                continue
            block = get(root, "WorkshopItemsInstalled", [])
            if m and isinstance(block, list):
                listed[int(m[1])] = {k: v for k, v in block if k.isdigit() and isinstance(v, list)}
        on_disk: dict[int, set[str]] = {}
        for appid, folder in storage._numbered_dirs(steamapps / "workshop" / "content"):
            on_disk[appid] = {str(n) for n, _p in storage._numbered_dirs(folder)}
        for appid in sorted(set(listed) | set(on_disk)):
            known, there = listed.get(appid, {}), on_disk.get(appid, set())
            for number in sorted(set(known) | there, key=int):
                entry = known.get(number, [])
                item = WorkshopItem(appid, number, library, _int(get(entry, "size")), _int(get(entry, "timeupdated")))
                if number in there and not item.size:
                    item.size = size_of(item.folder)
                item.state = (W_ORPHAN if appid not in installed and number in there else W_MISSING if number not in there
                              else W_UNLISTED if number not in known else W_OK)
                if item.state == W_MISSING:
                    item.size = 0
                items.append(item)
    return items


def parse_details(payload: Any) -> dict[str, dict]:
    """Answer of Steam's public item service: id -> title, newest version, subscribers; ``gone`` if withdrawn."""
    found: dict[str, dict] = {}
    try:
        rows = payload["response"]["publishedfiledetails"]
    except (KeyError, TypeError):
        return found
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict) or not str(row.get("publishedfileid", "")).isdigit():
            continue
        result = _int(row.get("result"))
        if result == 1:
            found[str(row["publishedfileid"])] = {
                "title": str(row.get("title") or "")[:300], "latest": _int(row.get("time_updated")),
                "subs": _int(row.get("subscriptions")), "gone": bool(_int(row.get("banned")))}
        elif result == 9:       # k_EResultFileNotFound: deleted or hidden
            found[str(row["publishedfileid"])] = {"title": "", "latest": 0, "subs": 0, "gone": True}
    return found


def fetch_details(ids: Iterable[str], cache: dict, *, post: Callable[[str, dict], Any], days: float = 7,
                  now: Optional[float] = None) -> int:
    """Ask for items the cache does not know or that are older than ``days``. Returns how many were asked."""
    now = time.time() if now is None else now
    due = [i for i in dict.fromkeys(ids)
           if not isinstance(cache.get(i), dict) or now - float(cache[i].get("at") or 0) >= days * 86400]
    for start in range(0, len(due), DETAILS_BATCH):
        part = due[start:start + DETAILS_BATCH]
        form = {"itemcount": str(len(part)), **{f"publishedfileids[{n}]": i for n, i in enumerate(part)}}
        for number, facts in parse_details(post(DETAILS_URL, form)).items():
            old = cache.get(number)
            if facts["gone"] and not facts["title"] and isinstance(old, dict):
                facts["title"] = old.get("title", "")       # still tell the person what it was
            cache[number] = {**facts, "at": int(now)}
    return len(due)


def apply_details(items: Iterable[WorkshopItem], cache: dict) -> None:
    for item in items:
        facts = cache.get(item.item)
        if not isinstance(facts, dict):
            continue
        item.title, item.latest = str(facts.get("title") or ""), _int(facts.get("latest"))
        item.subscribers = _int(facts.get("subs"))
        if item.state in (W_OK, W_OUTDATED, W_GONE):
            item.state = (W_GONE if facts.get("gone") else
                          W_OUTDATED if item.updated and item.latest > item.updated else W_OK)


def pick_items(items: Iterable[WorkshopItem], show: str = "all") -> list[WorkshopItem]:
    wanted = {"outdated": (W_OUTDATED,), "problems": (W_GONE, W_MISSING, W_UNLISTED, W_ORPHAN), "orphan": (W_ORPHAN,)}
    return [i for i in items if show not in wanted or i.state in wanted[show]]
