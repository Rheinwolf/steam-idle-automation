"""Optional library tidy-up (checklist item D): Steam collections built from rules.

Nothing happens unless the user opens the window and presses *Write to Steam*.
The user's own collections are never touched: the app only writes collections whose
id starts with ``uc-sia`` (``user-collections.uc-sia…``), so re-running replaces only
its own ones and *Remove app collections* deletes only those.

Steam keeps collections in ``userdata/<account>/config/cloudstorage/``:

* ``cloud-storage-namespace-1.json`` – a list of ``[key, entry]`` pairs. A collection
  entry is ``{"key": "user-collections.<id>", "timestamp": <unix>, "value": "<JSON
  string {id, name, added, removed}>", "version": "<n>", "conflictResolutionMethod":
  "custom", "strMethodId": "union-collections"}``; a deleted one is
  ``{"key", "timestamp", "is_deleted": true, "version"}``.
* ``cloud-storage-namespace-1.modified.json`` – keys changed locally that Steam still
  has to upload. Our keys go in there so Steam sends them to the cloud instead of
  replacing them with the cloud copy.
* ``cloud-storage-namespaces.json`` – ``[[namespace, "version"], …]``.

Steam must be closed while writing (it keeps the file in memory and would overwrite
it). Every write first copies the files to a time-stamped backup folder, which
*Restore backup* puts back.
"""
from __future__ import annotations

import filecmp
import hashlib
import json
import os
import shutil
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from .library import KIND_APP, KIND_DEMO, KIND_FAMILY, KIND_FREE, KIND_TOOL, NO_GAMES, Game
from . import cache_store, safe_store

NS_FILE = "cloud-storage-namespace-1.json"
MODIFIED_FILE = "cloud-storage-namespace-1.modified.json"
NAMESPACES_FILE = "cloud-storage-namespaces.json"
KEY_PREFIX = "user-collections."
OWN_ID_PREFIX = "uc-sia"
DEFAULT_PREFIX = "SIA · "
BACKUP_DIR = "collections_backup"
TAGS_CACHE = "store_tags_cache.json"
TAGS_TTL = 30 * 86400
ITEMS_URL = "https://api.steampowered.com/IStoreBrowseService/GetItems/v1/"
TAGLIST_URL = "https://api.steampowered.com/IStoreService/GetTagList/v1/"
BATCH = 50
USER_AGENT = "SteamIdleAutomation (collections)"

RULE_TAG = "tag"              # main store tag (Action, Strategy …)
RULE_PLAYTIME = "playtime"    # never played / < 1 h / 1–10 h / > 10 h
RULE_INSTALLED = "installed"  # installed on this PC
RULE_KIND = "kind"            # free licenses, apps & tools
RULE_DONE = "done"            # all achievements unlocked
RULES = (RULE_TAG, RULE_PLAYTIME, RULE_INSTALLED, RULE_KIND, RULE_DONE)


def normalize_rules(value: Any) -> list[str]:
    items = value if isinstance(value, (list, tuple, set)) else []
    return [r for r in RULES if r in {str(x) for x in items}]


def normalize_prefix(value: Any) -> str:
    text = str(value if value is not None else DEFAULT_PREFIX)
    return text[:40]


@dataclass
class Collection:
    cid: str
    name: str
    added: list[int] = field(default_factory=list)
    own: bool = False


@dataclass
class Plan:
    """What a write would do: collections to create/update and own ones to delete."""
    write: list[Collection]
    delete: list[str]
    same: list[Collection] = field(default_factory=list)   # already in Steam exactly like this (v1.5.3)


def cloud_dir(steam: Path, account: int) -> Path:
    return steam / "userdata" / str(account) / "config" / "cloudstorage"


def own_id(name: str) -> str:
    return OWN_ID_PREFIX + hashlib.sha1(name.encode("utf-8"), usedforsecurity=False).hexdigest()[:10]


def is_own(cid: str) -> bool:
    return cid.startswith(OWN_ID_PREFIX)


def _read_json(path: Path, default: Any) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def read_collections(folder: Path) -> list[Collection]:
    """All live collections (own and the user's), with their names and apps."""
    out: list[Collection] = []
    for pair in _read_json(folder / NS_FILE, []):
        if not (isinstance(pair, list) and len(pair) == 2 and isinstance(pair[1], dict)):
            continue
        key, entry = pair
        if not str(key).startswith(KEY_PREFIX) or entry.get("is_deleted"):
            continue
        try:
            value = json.loads(entry.get("value") or "{}")
        except ValueError:
            continue
        cid = str(key)[len(KEY_PREFIX):]
        added = [int(a) for a in value.get("added", []) if str(a).isdigit()]
        out.append(Collection(cid, str(value.get("name", cid)), added, is_own(cid)))
    return out


def _bucket_playtime(minutes: int) -> str:
    if minutes <= 0:
        return "never"
    if minutes < 60:
        return "under1"
    if minutes <= 600:
        return "1to10"
    return "over10"


def build(games: Iterable[Game], rules: Iterable[str], *, prefix: str = DEFAULT_PREFIX,
          installed: Optional[set[int]] = None, tags: Optional[dict[int, str]] = None,
          labels: Optional[Callable[[str], str]] = None, min_size: int = 2) -> list[Collection]:
    """Collections the chosen rules produce. ``labels`` turns bucket keys into display names."""
    label = labels or (lambda k: k)
    rules = set(rules)
    groups: dict[str, list[int]] = {}

    def put(name: str, appid: int) -> None:
        groups.setdefault(prefix + name, []).append(appid)

    for g in games:
        if RULE_TAG in rules and tags and tags.get(g.appid):
            put(tags[g.appid], g.appid)
        if RULE_PLAYTIME in rules and g.kind not in NO_GAMES:
            put(label(f"pt_{_bucket_playtime(g.playtime_minutes)}"), g.appid)
        if RULE_INSTALLED in rules and installed and g.appid in installed:
            put(label("installed"), g.appid)
        if RULE_KIND in rules:
            if g.kind == KIND_FREE:
                put(label("kind_free"), g.appid)
            elif g.kind == KIND_APP:
                put(label("kind_app"), g.appid)
            elif g.kind == KIND_TOOL:
                put(label("kind_tool"), g.appid)
            elif g.kind == KIND_DEMO:
                put(label("kind_demo"), g.appid)
            elif g.kind == KIND_FAMILY:
                put(label("kind_family"), g.appid)
        if RULE_DONE in rules and g.achievements_reachable_done:
            put(label("done"), g.appid)
    return [Collection(own_id(name), name, sorted(set(ids)), True)
            for name, ids in sorted(groups.items()) if len(set(ids)) >= min_size]


def plan(existing: list[Collection], wanted: list[Collection]) -> Plan:
    """Only what really changes is written, so Steam has little to sync."""
    keep = {c.cid for c in wanted}
    now = {c.cid: (c.name, set(c.added)) for c in existing if c.own}
    same = [c for c in wanted if now.get(c.cid) == (c.name, set(c.added))]
    done = {c.cid for c in same}
    return Plan([c for c in wanted if c.cid not in done],
                sorted(c.cid for c in existing if c.own and c.cid not in keep), same)


def change(old: Optional[Collection], new: Optional[Collection]) -> tuple[int, int]:
    """(games that come in, games that go out) between the collection in Steam and the wanted one."""
    a, b = set(old.added if old else ()), set(new.added if new else ())
    return len(b - a), len(a - b)


def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when it would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError(f"{name!r} is not inside {base}")
    return full


def backup(folder: Path, dest_root: Path, now: Optional[float] = None) -> Path:
    stamp = time.strftime("%Y%m%d-%H%M%S", time.localtime(time.time() if now is None else now))
    target = dest_root / BACKUP_DIR / stamp
    i = 2
    while target.exists():
        target = dest_root / BACKUP_DIR / f"{stamp}-{i}"
        i += 1
    target.mkdir(parents=True)
    for name in (NS_FILE, MODIFIED_FILE, NAMESPACES_FILE):
        src, copy = _inside(folder, name), _inside(target, name)
        if os.path.isfile(src):
            shutil.copy2(src, copy)
        if name == NS_FILE and not filecmp.cmp(src, copy, shallow=False):
            raise OSError(f"backup {target} is not identical to the original")   # callers then write nothing
    return target


def list_backups(dest_root: Path) -> list[Path]:
    base = dest_root / BACKUP_DIR
    if not base.is_dir():
        return []
    return sorted((p for p in base.iterdir() if (p / NS_FILE).is_file()), reverse=True)


def restore(backup_dir: Path, folder: Path) -> int:
    n = 0
    for name in (NS_FILE, MODIFIED_FILE, NAMESPACES_FILE):
        if (backup_dir / name).is_file():
            shutil.copy2(backup_dir / name, folder / name)
            n += 1
    return n


def _ns_version(folder: Path) -> str:
    for row in _read_json(folder / NAMESPACES_FILE, []):
        if isinstance(row, list) and len(row) == 2 and str(row[0]) == "1":
            return str(row[1])
    return "0"


def apply(folder: Path, p: Plan, now: Optional[float] = None) -> tuple[int, int]:
    """Write own collections into Steam's file; returns (written, deleted)."""
    ts = int(time.time() if now is None else now)
    path = folder / NS_FILE
    data = _read_json(path, None)
    if not isinstance(data, list):
        raise ValueError(f"{path} is missing or unreadable")
    version = _ns_version(folder)
    index = {str(pair[0]): i for i, pair in enumerate(data) if isinstance(pair, list) and len(pair) == 2}
    changed: list[str] = []
    for c in p.write:
        key = KEY_PREFIX + c.cid
        entry = {"key": key, "timestamp": ts,
                 "value": json.dumps({"id": c.cid, "name": c.name, "added": c.added, "removed": []},
                                     ensure_ascii=False, separators=(",", ":")),
                 "version": version, "conflictResolutionMethod": "custom", "strMethodId": "union-collections"}
        if key in index:
            data[index[key]] = [key, entry]
        else:
            data.append([key, entry])
        changed.append(key)
    for cid in p.delete:
        if not is_own(cid):        # never delete the user's collections
            continue
        key = KEY_PREFIX + cid
        entry = {"key": key, "timestamp": ts, "is_deleted": True, "version": version}
        if key in index:
            data[index[key]] = [key, entry]
            changed.append(key)
    tmp = path.with_suffix(".sia-tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tmp.replace(path)
    modified = _read_json(folder / MODIFIED_FILE, [])
    if not isinstance(modified, list):
        modified = []
    for key in changed:
        if key not in modified:
            modified.append(key)
    (folder / MODIFIED_FILE).write_text(json.dumps(modified, separators=(",", ":")), encoding="utf-8")
    return len(p.write), len(p.delete)


# -- store tags (rule "tag") -----------------------------------------------------
def _get_json(url: str, opener: Callable[..., Any], timeout: int = 25) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with opener(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def fetch_tag_names(language: str, opener: Callable[..., Any] = urllib.request.urlopen) -> dict[int, str]:
    try:
        data = _get_json(TAGLIST_URL + "?" + urllib.parse.urlencode({"language": language}), opener)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        return {}
    return {int(t["tagid"]): str(t["name"]) for t in (data.get("response") or {}).get("tags", [])
            if isinstance(t, dict) and "tagid" in t and "name" in t}


def fetch_main_tags(appids: list[int], opener: Callable[..., Any] = urllib.request.urlopen,
                    sleep: Callable[[float], None] = time.sleep) -> dict[int, int]:
    """AppID -> id of its heaviest store tag."""
    out: dict[int, int] = {}
    for i in range(0, len(appids), BATCH):
        chunk = appids[i:i + BATCH]
        body = {"ids": [{"appid": a} for a in chunk], "context": {"language": "english", "country_code": "US"},
                "data_request": {"include_tag_count": 1}}
        url = ITEMS_URL + "?" + urllib.parse.urlencode({"input_json": json.dumps(body)})
        try:
            items = (_get_json(url, opener).get("response") or {}).get("store_items", [])
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            items = []
        for it in items:
            tags = it.get("tagids") or [t.get("tagid") for t in it.get("tags", []) if isinstance(t, dict)]
            if it.get("appid") and tags:
                out[int(it["appid"])] = int(tags[0])
        if i + BATCH < len(appids):
            sleep(0.4)
    return out


def main_tags(appids: list[int], data_dir: Path, language: str, *,
              opener: Callable[..., Any] = urllib.request.urlopen,
              sleep: Callable[[float], None] = time.sleep, now: Optional[float] = None) -> dict[int, str]:
    """AppID -> main tag name, using a 30-day cache (``store_tags_cache.json``)."""
    now = time.time() if now is None else now
    path = data_dir / TAGS_CACHE
    cache = cache_store.load(path, {}) or {}
    if not isinstance(cache, dict):
        cache = {}
    apps = cache.get("apps", {}) if isinstance(cache.get("apps"), dict) else {}
    fresh = {int(k): v for k, v in apps.items() if isinstance(v, list) and len(v) == 2 and now - v[1] < TAGS_TTL}
    missing = [a for a in appids if a not in fresh]
    if missing:
        got_tags = fetch_main_tags(missing, opener, sleep)
        for appid, tid in got_tags.items():
            fresh[appid] = [tid, now]
        if got_tags:                       # Steam answered: remember "no tag" too (not after a network error)
            for appid in missing:
                fresh.setdefault(appid, [0, now])
    names = cache.get("names", {}) if cache.get("lang") == language else {}
    if not names or now - float(cache.get("names_time", 0)) > TAGS_TTL:
        got = fetch_tag_names(language, opener)
        if got:
            names = {str(k): v for k, v in got.items()}
            cache["names_time"] = now
    cache.update(apps={str(k): v for k, v in fresh.items()}, names=names, lang=language)
    try:
        cache_store.save(path, cache)
    except OSError:
        pass  # tag cache only; logged by safe_store
    return {a: names.get(str(fresh[a][0]), "") for a in appids if a in fresh and fresh[a][0]}
