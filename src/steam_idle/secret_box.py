"""Secrets as ``sia1:`` AES-256-GCM, on every system (v3.7.9).

Until v3.6.4 the secrets of ``config.json`` were plain text, v3.6.5–v3.7.8 sealed
them with Windows DPAPI only (``dpapi1:``, other systems kept plain text) and the
Steam login cookies sat in the Windows Credential Manager.

Since v3.7.9 every secret is ``sia1:<base64(nonce 12 bytes | ciphertext | tag 16 bytes)>``:
AES-256-GCM (``cryptography``, no own crypto) under the master key of
:mod:`key_vault`, whose only copy is guarded by the vault of the system. Day to
day nobody types a password. ``dpapi1:`` values and plain text of older versions
are opened and quietly sealed again as ``sia1:`` on the next save.

A sealed value is cached per plain text, so saving an unchanged secret writes the same text again
(every encryption uses a new random nonce, which would otherwise look like a change to the three-way
merge).
"""
from __future__ import annotations

import base64
import os
import sys
import threading
from typing import Iterable, Optional, Protocol

PREFIX = "sia1:"
LEGACY_PREFIX = "dpapi1:"
AAD = b"SteamIdleAutomation/sia1"
NONCE_BYTES = 12
ENTROPY = b"SteamIdleAutomation/config-secrets/v1"  # DPAPI extra entropy (dpapi1: values, master key)
# Keys of config.json that hold secrets (v3.7.9: the Steam login cookies too).
SECRET_KEYS = ("api_key", "itad_key", "igdb_client_secret", "remote_token", "remote_pair_secret", "ai_key", "sgdb_key",
               "free_sessionid", "free_steam_login_secure", "push_topic", "push_token", "ladder_key",
               "remote_relay_access", "remote_relay_key",
               "out_discord_url", "out_telegram_token", "out_telegram_chat", "out_home_token", "out_home_hook",
               "out_web_url", "out_web_token")

CRYPTPROTECT_UI_FORBIDDEN = 0x1


def values_of(settings: object) -> list[str]:
    """Every secret of these settings, for the log to black out."""
    return [str(getattr(settings, key, "") or "") for key in SECRET_KEYS]


class Backend(Protocol):
    def protect(self, data: bytes) -> bytes: ...
    def unprotect(self, blob: bytes) -> bytes: ...


class _WinDpapi:
    """``crypt32`` CryptProtectData / CryptUnprotectData via ctypes."""

    def __init__(self) -> None:
        import ctypes
        from ctypes import wintypes

        class DATA_BLOB(ctypes.Structure):  # noqa: N801 - Windows name
            _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_ubyte))]

        self._ct = ctypes
        self._BLOB = DATA_BLOB
        crypt = ctypes.WinDLL("crypt32", use_last_error=True)
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        self._protect = crypt.CryptProtectData
        self._protect.argtypes = [ctypes.POINTER(DATA_BLOB), wintypes.LPCWSTR, ctypes.POINTER(DATA_BLOB),
                                  ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DATA_BLOB)]
        self._protect.restype = wintypes.BOOL
        self._unprotect = crypt.CryptUnprotectData
        self._unprotect.argtypes = [ctypes.POINTER(DATA_BLOB), ctypes.c_void_p, ctypes.POINTER(DATA_BLOB),
                                    ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(DATA_BLOB)]
        self._unprotect.restype = wintypes.BOOL
        self._local_free = k32.LocalFree
        self._local_free.argtypes = [ctypes.c_void_p]
        self._local_free.restype = ctypes.c_void_p

    def _blob(self, data: bytes):
        ct = self._ct
        buf = (ct.c_ubyte * max(1, len(data))).from_buffer_copy(data or b"\0")
        return self._BLOB(len(data), ct.cast(buf, ct.POINTER(ct.c_ubyte))), buf

    def _run(self, fn, data: bytes) -> bytes:
        ct = self._ct
        inp, _keep1 = self._blob(data)
        ent, _keep2 = self._blob(ENTROPY)
        out = self._BLOB()
        if fn is self._protect:
            ok = fn(ct.byref(inp), "SteamIdleAutomation", ct.byref(ent), None, None,
                    CRYPTPROTECT_UI_FORBIDDEN, ct.byref(out))
        else:
            ok = fn(ct.byref(inp), None, ct.byref(ent), None, None, CRYPTPROTECT_UI_FORBIDDEN, ct.byref(out))
        if not ok:
            raise OSError(ct.get_last_error(), "DPAPI call failed")
        try:
            return ct.string_at(out.pbData, out.cbData)
        finally:
            self._local_free(out.pbData)

    def protect(self, data: bytes) -> bytes:
        return self._run(self._protect, data)

    def unprotect(self, blob: bytes) -> bytes:
        return self._run(self._unprotect, blob)


_backend: Optional[Backend] = None
_backend_checked = False
_lock = threading.Lock()
_cache: dict[str, str] = {}  # plain text -> sealed value (stable ciphertext, see module doc)


def set_backend(backend: Optional[Backend]) -> None:
    """Tests (and other platforms) can plug in their own DPAPI; None = automatic."""
    global _backend, _backend_checked
    with _lock:
        _backend = backend
        _backend_checked = backend is not None
        _cache.clear()


def clear_cache() -> None:
    with _lock:
        _cache.clear()


def legacy_backend() -> Optional[Backend]:
    """Windows DPAPI (opens ``dpapi1:`` values and guards the master key), None elsewhere."""
    global _backend, _backend_checked
    if not _backend_checked:
        _backend_checked = True
        if sys.platform == "win32":
            try:
                _backend = _WinDpapi()
            except (OSError, AttributeError, ImportError):
                _backend = None
    return _backend


def _key() -> Optional[bytes]:
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM  # noqa: F401
    except ImportError:  # source start without "cryptography": secrets stay as they are
        return None
    from . import key_vault
    return key_vault.master_key()


def available() -> bool:
    """True when new secrets can be sealed (the master key is at hand)."""
    return _key() is not None


def is_sealed(value: object) -> bool:
    return isinstance(value, str) and (value.startswith(PREFIX) or value.startswith(LEGACY_PREFIX))


def needs_seal(value: object) -> bool:
    """Plain text or an old ``dpapi1:`` value: to be sealed as ``sia1:``."""
    return isinstance(value, str) and bool(value) and not value.startswith(PREFIX)


def encrypt(plain: str, key: bytes) -> str:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    nonce = os.urandom(NONCE_BYTES)
    return PREFIX + base64.b64encode(nonce + AESGCM(key).encrypt(nonce, plain.encode("utf-8"), AAD)).decode("ascii")


def decrypt(value: str, key: bytes) -> str:
    """Raises ValueError when the value is damaged or sealed with another key."""
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    raw = base64.b64decode(value[len(PREFIX):], validate=True)
    if len(raw) < NONCE_BYTES + 16:
        raise ValueError("too short")
    try:
        return AESGCM(key).decrypt(raw[:NONCE_BYTES], raw[NONCE_BYTES:], AAD).decode("utf-8")
    except InvalidTag as exc:
        raise ValueError("wrong key or damaged") from exc


def seal(plain: str) -> str:
    """Plain text (or ``dpapi1:``) -> ``sia1:…``. Empty, already ``sia1:`` or no key: unchanged."""
    if not isinstance(plain, str) or not plain or plain.startswith(PREFIX):
        return plain
    original = plain
    if plain.startswith(LEGACY_PREFIX):
        opened, ok = open_value(plain)
        if not ok:
            return plain  # keep what cannot be opened here untouched
        plain = opened
        if not plain:
            return ""
    key = _key()
    if key is None:
        return original  # never turn a dpapi1: value into plain text
    with _lock:
        hit = _cache.get(plain)
    if hit is not None:
        return hit
    sealed = encrypt(plain, key)
    with _lock:
        _cache[plain] = sealed
    return sealed


def open_value(value: object) -> tuple[str, bool]:
    """``(plain text, ok)``. Plain text passes through. ``ok`` is False when a sealed value
    cannot be opened (other PC or account, damaged, vault locked): the text is then empty."""
    if not isinstance(value, str):
        return ("", True) if value is None else (str(value), True)
    if value.startswith(PREFIX):
        key = _key()
        if key is None:
            return "", False
        try:
            plain = decrypt(value, key)
        except (ValueError, UnicodeDecodeError):
            return "", False
        with _lock:
            _cache[plain] = value
        return plain, True
    if not value.startswith(LEGACY_PREFIX):
        return value, True
    backend = legacy_backend()
    if backend is None:
        return "", False
    try:
        plain = backend.unprotect(base64.b64decode(value[len(LEGACY_PREFIX):], validate=True)).decode("utf-8")
    except (OSError, ValueError, UnicodeDecodeError):
        return "", False
    return plain, True


def open_dict(data: dict, keys: Iterable[str] = SECRET_KEYS) -> list[str]:
    """Opens the secret keys of a config map in place. Returns the keys that could not be opened."""
    failed = []
    for key in keys:
        if key in data:
            plain, ok = open_value(data.get(key))
            data[key] = plain
            if not ok:
                failed.append(key)
    return failed


def seal_dict(data: dict, keys: Iterable[str] = SECRET_KEYS) -> dict:
    """Seals plain-text and ``dpapi1:`` secret keys of a config map in place (and returns it)."""
    for key in keys:
        value = data.get(key)
        if needs_seal(value):
            data[key] = seal(value if value.startswith(LEGACY_PREFIX) else value.strip())
    return data


def has_plain(data: dict, keys: Iterable[str] = SECRET_KEYS) -> bool:
    """True when a secret key holds plain text or ``dpapi1:`` that can be sealed as ``sia1:`` now."""
    if not any(needs_seal(data.get(k)) for k in keys):
        return False
    return available()
