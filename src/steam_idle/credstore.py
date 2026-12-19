"""Steam web cookies in the Windows Credential Manager instead of ``config.json``.

The Free Packages feature needs two Steam cookies (``sessionid`` and
``steamLoginSecure``). Before v3.0.7 "Save cookies" wrote them in plain text
into ``config.json``. On Windows both apps now keep them in the Credential
Manager (*Anmeldeinformationsverwaltung* › Windows credentials), encrypted with
the user's Windows login, and leave empty strings in the file. Other systems
keep the old behaviour.

Both apps use the same entry (``TARGET``) and the same JSON blob, so a login
made in one app works in the other. Same rules as ``credential_store.dart``.
"""
from __future__ import annotations

import json
import sys
from typing import Optional, Protocol

TARGET = "SteamIdleAutomation/FreePackagesCookies"
USER_NAME = "steam"
# CRED_MAX_CREDENTIAL_BLOB_SIZE = 5 * 512 bytes.
MAX_BLOB = 2560

CRED_TYPE_GENERIC = 1
CRED_PERSIST_LOCAL_MACHINE = 2


class Backend(Protocol):
    def read(self, target: str) -> Optional[bytes]: ...
    def write(self, target: str, blob: bytes) -> bool: ...
    def delete(self, target: str) -> bool: ...


class _WinCredBackend:
    """``advapi32`` CredReadW / CredWriteW / CredDeleteW via ctypes."""

    def __init__(self) -> None:
        import ctypes
        from ctypes import wintypes

        class FILETIME(ctypes.Structure):
            _fields_ = [("dwLowDateTime", wintypes.DWORD), ("dwHighDateTime", wintypes.DWORD)]

        class CREDENTIALW(ctypes.Structure):
            _fields_ = [
                ("Flags", wintypes.DWORD),
                ("Type", wintypes.DWORD),
                ("TargetName", wintypes.LPWSTR),
                ("Comment", wintypes.LPWSTR),
                ("LastWritten", FILETIME),
                ("CredentialBlobSize", wintypes.DWORD),
                ("CredentialBlob", ctypes.POINTER(ctypes.c_ubyte)),
                ("Persist", wintypes.DWORD),
                ("AttributeCount", wintypes.DWORD),
                ("Attributes", ctypes.c_void_p),
                ("TargetAlias", wintypes.LPWSTR),
                ("UserName", wintypes.LPWSTR),
            ]

        self._ctypes = ctypes
        self._CRED = CREDENTIALW
        adv = ctypes.WinDLL("advapi32", use_last_error=True)
        self._read = adv.CredReadW
        self._read.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                               ctypes.POINTER(ctypes.POINTER(CREDENTIALW))]
        self._read.restype = wintypes.BOOL
        self._write = adv.CredWriteW
        self._write.argtypes = [ctypes.POINTER(CREDENTIALW), wintypes.DWORD]
        self._write.restype = wintypes.BOOL
        self._delete = adv.CredDeleteW
        self._delete.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD]
        self._delete.restype = wintypes.BOOL
        self._free = adv.CredFree
        self._free.argtypes = [ctypes.c_void_p]
        self._free.restype = None

    def read(self, target: str) -> Optional[bytes]:
        ct = self._ctypes
        out = ct.POINTER(self._CRED)()
        if not self._read(target, CRED_TYPE_GENERIC, 0, ct.byref(out)):
            return None
        try:
            c = out.contents
            return ct.string_at(c.CredentialBlob, c.CredentialBlobSize) if c.CredentialBlobSize else b""
        finally:
            self._free(out)

    def write(self, target: str, blob: bytes) -> bool:
        ct = self._ctypes
        buf = (ct.c_ubyte * len(blob)).from_buffer_copy(blob) if blob else None
        cred = self._CRED()
        cred.Type = CRED_TYPE_GENERIC
        cred.TargetName = target
        cred.Comment = "Steam Idle Automation - Free Packages login cookies"
        cred.CredentialBlobSize = len(blob)
        cred.CredentialBlob = ct.cast(buf, ct.POINTER(ct.c_ubyte)) if buf is not None else None
        cred.Persist = CRED_PERSIST_LOCAL_MACHINE
        cred.UserName = USER_NAME
        return bool(self._write(ct.byref(cred), 0))

    def delete(self, target: str) -> bool:
        return bool(self._delete(target, CRED_TYPE_GENERIC, 0))


_backend: Optional[Backend] = None
_backend_checked = False


def set_backend(backend: Optional[Backend]) -> None:
    """Tests (and other platforms) can plug in their own store; None = automatic."""
    global _backend, _backend_checked
    _backend = backend
    _backend_checked = backend is not None


def _get_backend() -> Optional[Backend]:
    global _backend, _backend_checked
    if not _backend_checked:
        _backend_checked = True
        if sys.platform == "win32":
            try:
                _backend = _WinCredBackend()
            except (OSError, AttributeError, ImportError):
                _backend = None
    return _backend


def available() -> bool:
    return _get_backend() is not None


def encode(sessionid: str, steam_login_secure: str) -> bytes:
    return json.dumps({"version": 1, "sessionid": sessionid, "steamLoginSecure": steam_login_secure},
                      separators=(",", ":")).encode("utf-8")


def decode(blob: Optional[bytes]) -> tuple[str, str]:
    if not blob:
        return "", ""
    try:
        raw = json.loads(blob.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return "", ""
    if not isinstance(raw, dict):
        return "", ""
    return str(raw.get("sessionid") or "").strip(), str(raw.get("steamLoginSecure") or "").strip()


def load_cookies() -> tuple[str, str]:
    """``(sessionid, steamLoginSecure)``; empty strings when nothing is stored."""
    b = _get_backend()
    if b is None:
        return "", ""
    try:
        return decode(b.read(TARGET))
    except OSError:
        return "", ""


def save_cookies(sessionid: str, steam_login_secure: str) -> bool:
    """Stores both cookies (deletes the entry when both are empty). False = not stored."""
    b = _get_backend()
    if b is None:
        return False
    sessionid, steam_login_secure = (sessionid or "").strip(), (steam_login_secure or "").strip()
    try:
        if not sessionid and not steam_login_secure:
            b.delete(TARGET)
            return True
        blob = encode(sessionid, steam_login_secure)
        if len(blob) > MAX_BLOB:
            return False
        return b.write(TARGET, blob)
    except OSError:
        return False


def clear_cookies() -> None:
    save_cookies("", "")
