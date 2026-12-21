"""The master key of the ``sia1:`` secrets and the system vault that guards it, v3.7.9.

Envelope principle: every secret of both apps (Steam Web API key, phone pairing,
AI key, IsThereAnyDeal key, the remembered Steam login cookies) is encrypted
with AES-256-GCM under ONE random 256-bit master key. Only that master key is
handed to the vault of the operating system:

* Windows: DPAPI (bound to the Windows account, the vault Edge and Chrome use),
* macOS: the login keychain (``security`` tool, the key travels over stdin),
* Linux: the Secret Service (GNOME keyring / KWallet via ``secret-tool``, stdin),
* anywhere else (or when that vault is missing): a key file only the user may
  read (mode 0600). The settings say so, because that file is only as safe as
  the user account.

The key lives per user outside the data folder (switching the data folder keeps
it), described by ``master_key.json``:

    {"format": "sia-master-key", "version": 1, "vault": "dpapi", "kid": "…", "key": "dpapi1:…"}

``key`` exists only for ``dpapi`` (the DPAPI-sealed key) and ``file`` (base64);
``kid`` is a short fingerprint so a wrong key is never used. Same file, names and
rules as ``master_key.dart``: a value sealed by one app opens in the other.

A new key is only made while no ``master_key.json`` exists. When the file is
there but the vault does not hand out the key (keychain locked, other account),
nothing new is made: the sealed values stay on disk untouched until the vault
answers again.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import shutil
import subprocess  # nosec B404 - only fixed system tools (security / secret-tool), no shell
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable, Optional

FILE_NAME = "master_key.json"
FORMAT = "sia-master-key"
SERVICE = "SteamIdleAutomation"
ACCOUNT = "master-key"
KEY_BYTES = 32
VAULTS = ("dpapi", "keychain", "secret-service", "file")

_lock = threading.Lock()
_key: Optional[bytes] = None
_vault: str = ""
_error: str = ""
_dir_override: Optional[Path] = None
# Tests replace the system vaults: name -> (store(key) -> bool, load() -> key | None).
_vault_override: Optional[dict[str, tuple[Callable[[bytes], bool], Callable[[], Optional[bytes]]]]] = None


def kid_of(key: bytes) -> str:
    return hashlib.sha256(b"sia1-kid" + key).hexdigest()[:16]


def default_dir() -> Path:
    if sys.platform == "win32":
        base = os.environ.get("LOCALAPPDATA") or os.path.join(Path.home(), "AppData", "Local")
        return Path(base) / SERVICE
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / SERVICE
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(Path.home(), ".config")
    return Path(base) / SERVICE


def key_dir() -> Path:
    """Where ``master_key.json`` lives. ``SIA_KEY_DIR`` (CI self test) only counts inside the temp folder."""
    if _dir_override is not None:
        return _dir_override
    env = os.environ.get("SIA_KEY_DIR", "").strip()
    if env:
        real = os.path.realpath(env)
        tmp = os.path.realpath(tempfile.gettempdir()).rstrip(os.sep)
        if real.startswith(tmp + os.sep):
            return Path(real)
    return default_dir()


def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when ``name`` would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError(f"not a key file name: {name!r}")
    return full


def key_file() -> Path:
    return Path(_inside(key_dir(), FILE_NAME))


def set_key_dir(path: Optional[Path]) -> None:
    """Tests: another folder for ``master_key.json`` (None = default). Forgets the loaded key."""
    global _dir_override
    _dir_override = Path(path) if path is not None else None
    reset()


def set_vaults(vaults) -> None:
    """Tests: replace the system vaults (dict name -> (store, load)); None = real ones."""
    global _vault_override
    _vault_override = vaults
    reset()


def reset() -> None:
    global _key, _vault, _error
    with _lock:
        _key, _vault, _error = None, "", ""


# ---- system vaults ------------------------------------------------------------

def _run(args: list[str], stdin: str = "") -> Optional[str]:
    exe = shutil.which(args[0])
    if not exe:
        return None
    try:
        res = subprocess.run([exe] + args[1:], input=stdin, capture_output=True, text=True,  # nosec B603
                             timeout=20, check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    return res.stdout if res.returncode == 0 else None


def _keychain_store(key: bytes) -> bool:
    # "security -i" reads its command from stdin: the key never shows up in the process list.
    cmd = f"add-generic-password -U -a {ACCOUNT} -s {SERVICE} -w {key.hex()}\n"
    return _run(["security", "-i"], cmd) is not None


def _keychain_load() -> Optional[bytes]:
    out = _run(["security", "find-generic-password", "-a", ACCOUNT, "-s", SERVICE, "-w"])
    return _hex(out)


def _secret_service_store(key: bytes) -> bool:
    return _run(["secret-tool", "store", "--label=Steam Idle Automation", "service", SERVICE,
                 "account", ACCOUNT], key.hex()) is not None


def _secret_service_load() -> Optional[bytes]:
    return _hex(_run(["secret-tool", "lookup", "service", SERVICE, "account", ACCOUNT]))


def _hex(out: Optional[str]) -> Optional[bytes]:
    if not out:
        return None
    try:
        raw = bytes.fromhex(out.strip())
    except ValueError:
        return None
    return raw if len(raw) == KEY_BYTES else None


def _isolated() -> bool:
    """``SIA_KEY_DIR`` in use (tests, CI): keychain / Secret Service are left alone, DPAPI still counts."""
    return _dir_override is None and key_dir() != default_dir()


def _system_vaults():
    if _vault_override is not None:
        return _vault_override
    vaults = {}
    if _isolated():
        return vaults
    if sys.platform == "darwin" and shutil.which("security"):
        vaults["keychain"] = (_keychain_store, _keychain_load)
    if sys.platform.startswith("linux") and shutil.which("secret-tool"):
        vaults["secret-service"] = (_secret_service_store, _secret_service_load)
    return vaults


def _dpapi():
    from . import secret_box
    return secret_box.legacy_backend()


# ---- master_key.json ------------------------------------------------------------

def _read_file(path: Path) -> Optional[dict]:
    """The parsed file; {} while another process is still writing it; None when missing."""
    try:
        with open(_inside(path.parent, path.name), encoding="utf-8") as fh:
            text = fh.read()
    except FileNotFoundError:
        return None
    except OSError:
        return {}
    try:
        data = json.loads(text)
    except ValueError:
        return {}
    return data if isinstance(data, dict) and data.get("format") == FORMAT else {}


def _open_entry(data: dict) -> tuple[Optional[bytes], str]:
    vault = str(data.get("vault") or "")
    kid = str(data.get("kid") or "")
    key: Optional[bytes] = None
    if vault == "dpapi":
        backend = _dpapi()
        if backend is None:
            return None, "DPAPI is not available"
        try:
            raw = str(data.get("key") or "")
            key = backend.unprotect(base64.b64decode(raw.split(":", 1)[-1], validate=True))
        except (OSError, ValueError):
            return None, "DPAPI could not open the master key (other Windows account?)"
    elif vault == "file":
        try:
            key = base64.b64decode(str(data.get("key") or ""), validate=True)
        except ValueError:
            key = None
    elif vault in ("keychain", "secret-service"):
        pair = _system_vaults().get(vault)
        if pair is None:
            return None, f"{vault} is not available"
        key = pair[1]()
        if key is None:
            return None, f"{vault} did not hand out the master key (locked?)"
    else:
        return None, f"unknown vault {vault!r}"
    if not key or len(key) != KEY_BYTES or kid_of(key) != kid:
        return None, "the master key does not match master_key.json"
    return key, ""


def _create(path: Path) -> tuple[Optional[bytes], str, str]:
    """Makes a new key. Returns (key, vault, error); (None, "", "") = someone else was faster."""
    os.makedirs(os.path.dirname(_inside(path.parent, path.name)), exist_ok=True)
    try:
        fd = os.open(_inside(path.parent, path.name), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        return None, "", ""
    key = os.urandom(KEY_BYTES)
    entry: dict = {"format": FORMAT, "version": 1, "kid": kid_of(key)}
    backend = _dpapi() if sys.platform == "win32" else None
    if backend is not None:
        try:
            entry["vault"] = "dpapi"
            entry["key"] = "dpapi1:" + base64.b64encode(backend.protect(key)).decode("ascii")
        except OSError:
            backend = None
    if backend is None:
        for name, (store, load) in _system_vaults().items():
            if store(key) and load() == key:
                entry["vault"] = name
                break
        else:
            entry["vault"] = "file"
            entry["key"] = base64.b64encode(key).decode("ascii")
    data = json.dumps(entry, indent=2, sort_keys=True).encode("utf-8")
    try:
        os.write(fd, data)
        os.fsync(fd)
    finally:
        os.close(fd)
    return key, entry["vault"], ""


def master_key() -> Optional[bytes]:
    """The master key (made on first use). None = the vault does not hand it out right now."""
    global _key, _vault, _error
    with _lock:
        if _key is not None:
            return _key
        path = key_file()
        for attempt in range(40):  # another process may be writing the file right now (~2 s)
            data = _read_file(path)
            if data is None:
                key, vault, err = _create(path)
                if key is not None:
                    _key, _vault, _error = key, vault, ""
                    return key
                continue  # lost the race: read what the winner wrote
            if data:
                key, err = _open_entry(data)
                if key is not None:
                    _key, _vault, _error = key, str(data.get("vault")), ""
                    return key
                _vault, _error = str(data.get("vault") or ""), err
                return None
            if _stale(path):
                # Empty/broken for a long time: nothing was ever sealed with it -> start over.
                try:
                    os.replace(_inside(path.parent, FILE_NAME), _inside(path.parent, FILE_NAME + ".broken"))
                except OSError:
                    break
                continue
            time.sleep(0.05)
        _error = _error or "master_key.json could not be read"
        return None


def _stale(path: Path) -> bool:
    try:
        return time.time() - os.stat(_inside(path.parent, path.name)).st_mtime > 30
    except OSError:
        return False


def vault_name() -> str:
    """``dpapi`` / ``keychain`` / ``secret-service`` / ``file`` ('' before the first use)."""
    master_key()
    return _vault


def last_error() -> str:
    return _error
