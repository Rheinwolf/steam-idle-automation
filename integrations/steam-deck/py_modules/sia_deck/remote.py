"""Talks to the PC program: the same remote API, encryption and one-time codes as the phone app.

The rules are in ``docs/REMOTE_API.md``: HTTPS with the PC's own certificate, accepted by its fingerprint only
(pinning), an 8-digit one-time code per request (TOTP, HMAC-SHA256), a proof for a renewed certificate and a
broadcast that finds the PC at a new address. Nothing here needs a cloud or an account.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import http.client
import json
import re
import socket
import ssl
import time
from typing import Any, Callable, Optional
from urllib.parse import parse_qs, quote, urlsplit

API_VERSION = 1
DEFAULT_PORT = 8765
TIMEOUT = 6.0
MAX_ANSWER = 4 * 1024 * 1024
DISCOVER_REQUEST = b"SIA-DISCOVER/1".ljust(64)
DISCOVER_EVERY = 60.0       # look for a lost PC at most once a minute
_NO_CONNECTION = (OSError, http.client.HTTPException)


class RemoteError(Exception):
    """``code`` is language-neutral, the user interface translates it."""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code
        self.detail = detail


class NotReached(OSError):
    """No connection at all: the request surely never arrived."""


class CertificateChanged(Exception):
    def __init__(self, fingerprint: str) -> None:
        super().__init__("another certificate")
        self.fingerprint = fingerprint


# -- small helpers, each the counterpart of the PC program ----------------------------
def normalize_code(raw: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", (raw or "").upper())


def otp_code(secret: str, at: float) -> str:
    mac = hmac.new(secret.encode("utf-8"), int(at // 30).to_bytes(8, "big"), hashlib.sha256).digest()
    offset = mac[-1] & 0x0F
    return str((int.from_bytes(mac[offset:offset + 4], "big") & 0x7FFFFFFF) % 10 ** 8).zfill(8)


def pc_id(secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), b"sia-pc-id-v1", hashlib.sha256).hexdigest()[:16]


def cert_proof(secret: str, fingerprint: str) -> str:
    return hmac.new(secret.encode("utf-8"), ("sia-cert-v1|" + fingerprint.lower()).encode("ascii"),
                    hashlib.sha256).hexdigest()


def pretty_fingerprint(fingerprint: str, groups: int = 8) -> str:
    """``AB12 CD34 …``: the same groups the PC shows."""
    up = fingerprint.upper()
    return " ".join(up[i:i + 4] for i in range(0, min(len(up), groups * 4), 4))


def _fingerprint_from_link(text: str) -> str:
    try:
        raw = base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
    except ValueError:
        return ""
    return raw.hex() if len(raw) == 32 else ""


def parse_address(text: str) -> dict:
    """``192.168.1.5``, ``pc-name:8765`` or the whole pairing link of the PC."""
    raw = (text or "").strip()
    has_scheme = "://" in raw
    try:
        url = urlsplit(raw if has_scheme else "//" + raw)
        host, port = url.hostname or "", url.port or DEFAULT_PORT
    except ValueError:
        raise RemoteError("bad_address") from None
    if not host or re.search(r"[\s/\\?#@]", host) or (has_scheme and url.scheme not in ("http", "https")):
        raise RemoteError("bad_address")
    query = parse_qs(url.query)
    fingerprint = _fingerprint_from_link((query.get("fp") or [""])[0])
    return {"host": host, "port": port, "code": normalize_code((query.get("t") or [""])[0]), "fp": fingerprint}


# -- one request ---------------------------------------------------------------------
def _context() -> ssl.SSLContext:
    """No certificate authority is involved: ``_PinnedConnection`` compares the fingerprint instead."""
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


class _PinnedConnection(http.client.HTTPSConnection):
    """HTTPS that checks the PC's certificate before the first byte of the request is sent.
    ``pinned`` None: accept any certificate and only note it (for ``ping`` and ``cert``, which carry no code)."""

    def __init__(self, host: str, port: int, pinned: Optional[str], timeout: float) -> None:
        super().__init__(host, port, timeout=timeout, context=_context())
        self.pinned = pinned
        self.seen = ""

    def connect(self) -> None:
        super().connect()
        self.seen = hashlib.sha256(self.sock.getpeercert(binary_form=True) or b"").hexdigest()
        if self.pinned is not None and not hmac.compare_digest(self.seen, self.pinned.lower()):
            self.close()
            raise CertificateChanged(self.seen)


def request(host: str, port: int, tls: bool, method: str, path: str, *, pinned: Optional[str] = None,
            auth: str = "", body: Optional[dict] = None, timeout: float = TIMEOUT) -> tuple[int, dict, str]:
    """(HTTP status, JSON answer, fingerprint of the certificate)."""
    if tls and auth and not pinned:
        raise RemoteError("cert_changed")       # a code never goes to a PC that was not checked
    conn: Any = (_PinnedConnection(host, port, pinned, timeout) if tls
                 else http.client.HTTPConnection(host, port, timeout=timeout))
    headers = {"Accept": "application/json"}
    if auth:
        headers["Authorization"] = auth
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    try:
        try:
            conn.connect()
        except OSError as exc:
            raise NotReached(exc.__class__.__name__) from exc
        conn.request(method, path, body=data, headers=headers)
        answer = conn.getresponse()
        raw = answer.read(MAX_ANSWER + 1)
        if len(raw) > MAX_ANSWER:
            raise RemoteError("not_sia")
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except ValueError:
            parsed = None
        return answer.status, parsed if isinstance(parsed, dict) else {}, getattr(conn, "seen", "")
    finally:
        conn.close()


# -- finding PCs ---------------------------------------------------------------------
def broadcast(port: int = DEFAULT_PORT, wait: float = 2.0, targets: tuple[str, ...] = ("255.255.255.255",)) -> list[dict]:
    """Every PC in the home network that answers: ``{host, port, id, tls}``."""
    found: dict[tuple[str, int], dict] = {}
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        for target in targets:
            try:
                sock.sendto(DISCOVER_REQUEST, (target, port))
            except OSError:
                continue        # no network
        end = time.monotonic() + wait
        while (left := end - time.monotonic()) > 0 and len(found) < 32:
            sock.settimeout(left)
            try:
                raw, (host, _port) = sock.recvfrom(512)
                answer = json.loads(raw.decode("ascii"))
                if answer.get("sia") == 1 and 0 < int(answer["port"]) < 65536:
                    found[host, int(answer["port"])] = {"host": host, "port": int(answer["port"]),
                                                        "id": str(answer.get("id") or ""), "tls": answer.get("tls") is True}
            except (socket.timeout, OSError):
                break
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
    return list(found.values())


def look(host: str, port: int, tls: Optional[bool] = None) -> dict:
    """Who answers there? Nothing secret is sent. Encrypted is tried first."""
    for encrypted in ((True, False) if tls is None else (tls,)):
        try:
            status, info, fingerprint = request(host, port, encrypted, "GET", "/api/v1/ping")
        except _NO_CONNECTION as exc:
            if isinstance(exc.__cause__, (ssl.SSLError, ConnectionResetError, ConnectionAbortedError)):
                continue        # somebody is there, but does not speak HTTPS
            break
        if status != 200 or info.get("app") not in ("python", "flutter"):
            raise RemoteError("not_sia")
        if info.get("api") != API_VERSION:
            raise RemoteError("api_new", str(info.get("version") or ""))
        return {"host": host, "port": port, "tls": encrypted, "fp": fingerprint, "app": info["app"],
                "fp_pretty": pretty_fingerprint(fingerprint), "name": str(info.get("name") or host)[:64],
                "version": str(info.get("version") or "")[:20]}
    raise RemoteError("offline")


def pair(host: str, port: int, tls: bool, fingerprint: str, code: str) -> dict:
    """Checks the code, fetches the password for the one-time codes and returns the record that is saved."""
    info = look(host, port, tls)
    if tls and not hmac.compare_digest(info["fp"], (fingerprint or "").lower()):
        raise RemoteError("cert_changed")
    pc = {"name": info["name"], "host": host, "port": port, "tls": tls, "fp": info["fp"] if tls else "",
          "secret": "", "code": normalize_code(code), "app": info["app"], "offset": 0}
    if len(pc["code"]) != 8:
        raise RemoteError("wrong_code")
    answer = Link(pc).call("GET", "/api/v1/pairing", renew=False)
    if tls and isinstance(answer.get("secret"), str) and answer["secret"]:
        pc["secret"] = answer["secret"]
    return pc


class Link:
    """One paired PC. Changes ``pc`` (address, certificate, clock) and reports that through ``changed``."""

    def __init__(self, pc: dict, changed: Callable[[], None] = lambda: None,
                 find: Callable[..., list[dict]] = broadcast) -> None:
        self.pc = pc
        self.changed = changed
        self.find = find
        self._next_search = 0.0

    def _auth(self) -> str:
        if self.pc.get("secret"):
            return "SIA-OTP " + otp_code(self.pc["secret"], time.time() + self.pc.get("offset", 0))
        return "Bearer " + self.pc.get("code", "")

    def _once(self, method: str, path: str, body: Optional[dict]) -> dict:
        pc = self.pc
        for attempt in (1, 2):
            status, answer, _fp = request(pc["host"], pc["port"], pc["tls"], method, path,
                                          pinned=pc["fp"] if pc["tls"] else None, auth=self._auth(), body=body)
            if status == 401 and attempt == 1 and pc.get("secret") and isinstance(answer.get("time"), int):
                offset = answer["time"] - int(time.time())
                if offset != pc.get("offset", 0):
                    pc["offset"] = offset           # the clocks differ: one more try with the PC's time
                    self.changed()
                    continue
            break
        if status == 401:
            raise RemoteError("wrong_code")
        if status == 429:
            raise RemoteError("locked")
        if status == 400 and answer.get("error"):
            raise RemoteError("refused", str(answer["error"])[:300])
        if status != 200:
            raise RemoteError("busy" if status == 500 else "not_sia", str(status))
        return answer

    def _renew(self, seen: str) -> None:
        """The PC has a new certificate: take it only with the proof made from the pairing password."""
        pc = self.pc
        if not pc.get("secret"):
            raise RemoteError("cert_changed")
        status, answer, now = request(pc["host"], pc["port"], True, "GET", "/api/v1/cert")
        proof = str(answer.get("proof") or "")
        if (status != 200 or now != seen or str(answer.get("fingerprint") or "").lower() != seen
                or not hmac.compare_digest(proof.encode("utf-8"), cert_proof(pc["secret"], seen).encode("utf-8"))):
            raise RemoteError("cert_changed")
        pc["fp"] = seen
        self.changed()

    def _search(self) -> bool:
        """The PC does not answer: does it have another address now? The encryption stays as it was paired."""
        pc, now = self.pc, time.monotonic()
        if not pc.get("secret") or now < self._next_search:
            return False
        self._next_search = now + DISCOVER_EVERY
        want = pc_id(pc["secret"])
        for hit in self.find(pc["port"]):
            if hmac.compare_digest(hit["id"].encode("utf-8"), want.encode("ascii")) and hit["tls"] == pc["tls"] and \
                    (hit["host"], hit["port"]) != (pc["host"], pc["port"]):
                pc["host"], pc["port"] = hit["host"], hit["port"]
                self.changed()
                return True
        return False

    def call(self, method: str, path: str, body: Optional[dict] = None, *, renew: bool = True) -> dict:
        searched = False
        while True:
            try:
                return self._once(method, path, body)
            except CertificateChanged as new:
                if not renew:
                    raise RemoteError("cert_changed") from None
                renew = False
                try:
                    self._renew(new.fingerprint)
                except (CertificateChanged, *_NO_CONNECTION):
                    raise RemoteError("offline") from None
            except _NO_CONNECTION as exc:
                # A command that may have arrived is not sent again: it must not run twice.
                if searched or not (method == "GET" or isinstance(exc, NotReached)) or not self._search():
                    raise RemoteError("offline", exc.__class__.__name__) from None
                searched = True

    # -- what the panel asks for --------------------------------------------------
    def status(self) -> dict:
        return self.call("GET", "/api/v1/status")

    def events(self, since: int) -> dict:
        return self.call("GET", f"/api/v1/events?since={int(since)}")

    def games(self, name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        return self.call("GET", f"/api/v1/games?list={quote(name)}&filter={quote(flt)}&q={quote(query)}"
                                f"&offset={int(offset)}&limit={int(limit)}")

    def action(self, name: str, extra: Optional[dict] = None) -> dict:
        return self.call("POST", "/api/v1/action", {**(extra or {}), "action": name})
