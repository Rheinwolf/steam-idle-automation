"""Transfer package: take the secrets to another PC or account with ONE password, v3.7.9.

Day to day the secrets are sealed with the master key of this PC (see
:mod:`key_vault`), so a copied ``config.json`` cannot open them anywhere else.
For a move, both apps write a transfer file protected by a password the user
picks once:

* key: Argon2id (RFC 9106, ``cryptography``; 64 MiB, 3 passes, 4 lanes by default),
* encryption: AES-256-GCM over the JSON content, the header as associated data.

File (JSON, ``.siapack``)::

    {"format": "sia-transfer", "version": 1,
     "kdf": {"name": "argon2id", "m": 65536, "t": 3, "p": 4, "salt": "<b64 16>"},
     "cipher": "aes-256-gcm", "nonce": "<b64 12>", "data": "<b64 ciphertext|tag>"}

Content: ``{"secrets": {key: plain text, …}, "files": {name: text, …}, "created": …, "app": …}``.
``files`` carries the phone remote's certificate, so the paired phone keeps working.
Same format as ``transfer_pack.dart``; a file written by one app opens in the other.
"""
from __future__ import annotations

import base64
import json
import os
import time
from pathlib import Path
from typing import Optional

FORMAT = "sia-transfer"
VERSION = 1
SUFFIX = ".siapack"
MIN_PASSWORD = 12
DEFAULT_KDF = {"m": 65536, "t": 3, "p": 4}
# Limits for files from outside: no absurd memory or time, never weaker than Argon2 allows.
MAX_M = 1 << 20   # 1 GiB
MAX_T = 10
MAX_P = 16
FILE_NAMES = ("remote_tls_cert.pem", "remote_tls_key.pem", "remote_tls.json")
MAX_FILE = 64 * 1024


class TransferError(Exception):
    """Wrong password, damaged or foreign file. ``code`` is ``password`` / ``format`` / ``short``."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


def aad(m: int, t: int, p: int) -> bytes:
    return f"sia-transfer/{VERSION}/argon2id/{m}/{t}/{p}".encode("ascii")


def supported() -> bool:
    """Argon2id needs ``cryptography`` 44 or newer (the program files always have it)."""
    try:
        from cryptography.hazmat.primitives.kdf.argon2 import Argon2id  # noqa: F401
    except ImportError:
        return False
    return True


def derive(password: str, salt: bytes, m: int, t: int, p: int) -> bytes:
    try:
        from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
    except ImportError as exc:
        raise TransferError("missing", "Argon2id needs the package cryptography >= 44 "
                                       "(pip install --upgrade cryptography)") from exc
    return Argon2id(salt=salt, length=32, iterations=t, lanes=p, memory_cost=m).derive(password.encode("utf-8"))


def seal(content: dict, password: str, kdf: Optional[dict] = None) -> dict:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if len(password or "") < MIN_PASSWORD:
        raise TransferError("short", f"password needs at least {MIN_PASSWORD} characters")
    params = dict(DEFAULT_KDF, **(kdf or {}))
    m, t, p = int(params["m"]), int(params["t"]), int(params["p"])
    salt, nonce = os.urandom(16), os.urandom(12)
    key = derive(password, salt, m, t, p)
    body = json.dumps(content, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return {
        "format": FORMAT, "version": VERSION, "cipher": "aes-256-gcm",
        "kdf": {"name": "argon2id", "m": m, "t": t, "p": p, "salt": base64.b64encode(salt).decode("ascii")},
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "data": base64.b64encode(AESGCM(key).encrypt(nonce, body, aad(m, t, p))).decode("ascii"),
    }


def open_pack(pack: object, password: str) -> dict:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    try:
        if not isinstance(pack, dict) or pack.get("format") != FORMAT or pack.get("version") != VERSION \
                or pack.get("cipher") != "aes-256-gcm":
            raise ValueError("not a transfer package")
        kdf = pack["kdf"]
        if kdf.get("name") != "argon2id":
            raise ValueError("unknown key derivation")
        m, t, p = int(kdf["m"]), int(kdf["t"]), int(kdf["p"])
        if not (1 <= p <= MAX_P and 8 * p <= m <= MAX_M and 1 <= t <= MAX_T):
            raise ValueError("key derivation out of range")
        salt = base64.b64decode(kdf["salt"], validate=True)
        nonce = base64.b64decode(pack["nonce"], validate=True)
        data = base64.b64decode(pack["data"], validate=True)
        if len(salt) < 8 or len(nonce) != 12 or len(data) < 16:
            raise ValueError("damaged")
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise TransferError("format", str(exc)) from exc
    key = derive(password or "", salt, m, t, p)
    try:
        body = AESGCM(key).decrypt(nonce, data, aad(m, t, p))
    except InvalidTag as exc:
        raise TransferError("password", "wrong password or damaged file") from exc
    try:
        content = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise TransferError("format", "damaged content") from exc
    if not isinstance(content, dict):
        raise TransferError("format", "damaged content")
    return content


def _inside(folder: Path, name: str) -> str:
    """``folder/name`` as a real path, refused when ``name`` would lead out of the folder."""
    base = os.path.realpath(os.fspath(folder))
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError(f"not a data file name: {name!r}")
    return full


def build_content(secrets: dict, data_dir: Optional[Path], app: str) -> dict:
    """Only non-empty secrets; the remote's certificate files from the data folder when present."""
    from . import secret_box
    clean = {k: str(v).strip() for k, v in secrets.items()
             if k in secret_box.SECRET_KEYS and isinstance(v, str) and v.strip()}
    files = {}
    if data_dir is not None:
        for name in FILE_NAMES:
            try:
                path = Path(_inside(Path(data_dir), name))
                if path.is_file() and not path.is_symlink() and path.stat().st_size <= MAX_FILE:
                    files[name] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError, ValueError):
                pass
    return {"secrets": clean, "files": files, "app": app,
            "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def write_file(path: Path, content: dict, password: str, kdf: Optional[dict] = None) -> None:
    from . import safe_store
    safe_store.atomic_write_json(Path(path), seal(content, password, kdf))


def read_file(path: Path, password: str) -> dict:
    try:
        raw = Path(path).read_text(encoding="utf-8")
        pack = json.loads(raw)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise TransferError("format", str(exc)) from exc
    return open_pack(pack, password)


def secrets_of(content: dict) -> dict:
    from . import secret_box
    raw = content.get("secrets")
    if not isinstance(raw, dict):
        return {}
    return {k: v.strip() for k, v in raw.items() if k in secret_box.SECRET_KEYS and isinstance(v, str) and v.strip()}


def restore_files(content: dict, data_dir: Path) -> list[str]:
    """Writes the remote's certificate files (only the known names) into the data folder."""
    from . import remote_tls, safe_store
    raw = content.get("files")
    written: list[str] = []
    if not isinstance(raw, dict):
        return written
    for name in FILE_NAMES:
        text = raw.get(name)
        if not isinstance(text, str) or not text or len(text) > MAX_FILE:
            continue
        target = Path(data_dir) / name
        if name == remote_tls.KEY_FILE:
            remote_tls._write_private(target, text)  # readable only for this user
        else:
            safe_store.atomic_write_text(target, text, keep_backup=False)
        written.append(name)
    return written


def default_name() -> str:
    return "SteamIdleAutomation-transfer-" + time.strftime("%Y-%m-%d") + SUFFIX
