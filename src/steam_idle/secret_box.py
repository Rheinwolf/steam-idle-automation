"""Secrets in ``config.json`` encrypted with the Windows login (DPAPI), v3.6.5.

Until v3.6.4 the Steam Web API key, the phone pairing code and secret, the AI
key and the IsThereAnyDeal key were written into ``config.json`` in plain text.
On Windows both apps now store them as ``dpapi1:<base64>``: the value is
encrypted with ``CryptProtectData`` (the same Windows vault Edge and Chrome use
for passwords), bound to the Windows user account. Nobody needs to type a
password, and a copy of the file on another PC or account cannot be opened.
Other systems keep plain text (there is no comparable built-in vault).

Both apps use the same prefix, the same extra entropy and standard base64, so a
value sealed by one app opens in the other. Same rules as ``secret_box.dart``.

A sealed value is cached per plain text, so saving an unchanged secret writes the
same ciphertext again: DPAPI output is random, and a new ciphertext on every save
would look like a change to the three-way merge of ``config.json``.
"""
from __future__ import annotations

import base64
import sys
import threading
from typing import Iterable, Optional, Protocol

PREFIX = "dpapi1:"
ENTROPY = b"SteamIdleAutomation/config-secrets/v1"
# Keys of config.json that hold secrets. Steam cookies live in the Credential Manager (credstore).
SECRET_KEYS = ("api_key", "itad_key", "remote_token", "remote_pair_secret", "ai_key")

CRYPTPROTECT_UI_FORBIDDEN = 0x1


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
    """Tests (and other platforms) can plug in their own vault; None = automatic."""
    global _backend, _backend_checked
    with _lock:
        _backend = backend
        _backend_checked = backend is not None
        _cache.clear()


def _get_backend() -> Optional[Backend]:
    global _backend, _backend_checked
    if not _backend_checked:
        _backend_checked = True
        if sys.platform == "win32":
            try:
                _backend = _WinDpapi()
            except (OSError, AttributeError, ImportError):
                _backend = None
    return _backend


def available() -> bool:
    return _get_backend() is not None


def is_sealed(value: object) -> bool:
    return isinstance(value, str) and value.startswith(PREFIX)


def seal(plain: str) -> str:
    """Plain text -> ``dpapi1:…``. Empty, already sealed or no vault: returned unchanged."""
    if not isinstance(plain, str) or not plain or is_sealed(plain):
        return plain
    backend = _get_backend()
    if backend is None:
        return plain
    with _lock:
        hit = _cache.get(plain)
    if hit is not None:
        return hit
    try:
        sealed = PREFIX + base64.b64encode(backend.protect(plain.encode("utf-8"))).decode("ascii")
    except OSError:
        return plain
    with _lock:
        _cache[plain] = sealed
    return sealed


def open_value(value: object) -> tuple[str, bool]:
    """``(plain text, ok)``. Plain text passes through. ``ok`` is False when a sealed value
    cannot be opened (other PC or Windows account, damaged, no vault): the text is then empty."""
    if not isinstance(value, str):
        return ("", True) if value is None else (str(value), True)
    if not is_sealed(value):
        return value, True
    backend = _get_backend()
    if backend is None:
        return "", False
    try:
        plain = backend.unprotect(base64.b64decode(value[len(PREFIX):], validate=True)).decode("utf-8")
    except (OSError, ValueError, UnicodeDecodeError):
        return "", False
    with _lock:
        _cache[plain] = value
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
    """Seals the plain-text secret keys of a config map in place (and returns it)."""
    for key in keys:
        value = data.get(key)
        if isinstance(value, str) and value and not is_sealed(value):
            data[key] = seal(value.strip())
    return data


def has_plain(data: dict, keys: Iterable[str] = SECRET_KEYS) -> bool:
    """True when a secret key holds plain text that the vault could seal."""
    return available() and any(isinstance(data.get(k), str) and data.get(k) and not is_sealed(data.get(k))
                               for k in keys)
