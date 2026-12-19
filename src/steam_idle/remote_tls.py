"""Encryption for the phone remote: a self-made TLS certificate and its pinning.

The PC makes its own certificate (ECDSA P-256), the phone remembers the
certificate's SHA-256 fingerprint from the QR code ("pinning"). Nobody in the
middle can then pretend to be the PC, even though no certificate authority was
asked. A new certificate (renewal) is accepted by the phone without scanning
again: the PC proves it with an HMAC made with the pairing secret that only
paired phones know (``GET /api/v1/cert``).

Only the Python standard library is used. ``ssl`` cannot create certificates,
so the certificate is built here (DER) and signed with ECDSA P-256 + SHA-256
using deterministic nonces (RFC 6979) – no random nonce can leak the key. The
private key itself is used by OpenSSL for the TLS connections. The Flutter
edition has the same code (``flutter_preview/lib/core/remote_tls.dart``) and
both write the same files, so the fingerprint stays the same when you switch
programs.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

CERT_FILE = "remote_tls_cert.pem"
KEY_FILE = "remote_tls_key.pem"
META_FILE = "remote_tls.json"
PROOF_PREFIX = "sia-cert-v1|"

RENEW_NEVER = "never"
RENEW_START = "start"
RENEW_INTERVAL = "interval"
RENEW_MODES = (RENEW_NEVER, RENEW_START, RENEW_INTERVAL)
RENEW_UNITS = ("days", "weeks")
VALID_DAYS = 3650  # the phone pins the fingerprint, expiry is not what protects you

# -- P-256 (secp256r1) ----------------------------------------------------------
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
N = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
A = P - 3
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
     0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)

Point = Optional[tuple[int, int]]


def _add(p1: Point, p2: Point) -> Point:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    return x3, (lam * (x1 - x3) - y1) % P


def _mul(k: int, point: Point = G) -> Point:
    result: Point = None
    addend = point
    while k:
        if k & 1:
            result = _add(result, addend)
        addend = _add(addend, addend)
        k >>= 1
    return result


def public_key(d: int) -> tuple[int, int]:
    q = _mul(d)
    assert q is not None
    return q


def _rfc6979_k(d: int, h1: bytes) -> int:
    """Deterministic nonce (RFC 6979 3.2) for P-256 with SHA-256."""
    x = d.to_bytes(32, "big")
    h = (int.from_bytes(h1, "big") % N).to_bytes(32, "big")
    v = b"\x01" * 32
    k = b"\x00" * 32
    k = hmac.new(k, v + b"\x00" + x + h, hashlib.sha256).digest()
    v = hmac.new(k, v, hashlib.sha256).digest()
    k = hmac.new(k, v + b"\x01" + x + h, hashlib.sha256).digest()
    v = hmac.new(k, v, hashlib.sha256).digest()
    while True:
        v = hmac.new(k, v, hashlib.sha256).digest()
        cand = int.from_bytes(v, "big")
        if 1 <= cand < N:
            return cand
        k = hmac.new(k, v + b"\x00", hashlib.sha256).digest()
        v = hmac.new(k, v, hashlib.sha256).digest()


def sign(d: int, message: bytes) -> tuple[int, int]:
    """ECDSA P-256 / SHA-256 signature (r, s) with an RFC 6979 nonce."""
    h1 = hashlib.sha256(message).digest()
    e = int.from_bytes(h1, "big")
    k = _rfc6979_k(d, h1)
    point = _mul(k)
    assert point is not None
    r = point[0] % N
    s = pow(k, -1, N) * (e + r * d) % N
    if r == 0 or s == 0:  # practically impossible; RFC 6979 would continue the loop
        raise ValueError("bad nonce")
    return r, s


def verify(q: tuple[int, int], message: bytes, sig: tuple[int, int]) -> bool:
    r, s = sig
    if not (1 <= r < N and 1 <= s < N):
        return False
    e = int.from_bytes(hashlib.sha256(message).digest(), "big")
    w = pow(s, -1, N)
    point = _add(_mul(e * w % N), _mul(r * w % N, q))
    return point is not None and point[0] % N == r


# -- DER --------------------------------------------------------------------------
def _len(n: int) -> bytes:
    if n < 0x80:
        return bytes([n])
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(raw)]) + raw


def _tlv(tag: int, body: bytes) -> bytes:
    return bytes([tag]) + _len(len(body)) + body


def _seq(*items: bytes) -> bytes:
    return _tlv(0x30, b"".join(items))


def _int(v: int) -> bytes:
    raw = v.to_bytes(max(1, (v.bit_length() + 7) // 8), "big")
    if raw[0] & 0x80:
        raw = b"\x00" + raw
    return _tlv(0x02, raw)


def _oid(dotted: str) -> bytes:
    parts = [int(p) for p in dotted.split(".")]
    out = bytearray([40 * parts[0] + parts[1]])
    for p in parts[2:]:
        chunk = [p & 0x7F]
        p >>= 7
        while p:
            chunk.append(0x80 | (p & 0x7F))
            p >>= 7
        out += bytes(reversed(chunk))
    return _tlv(0x06, bytes(out))


def _time(epoch: float) -> bytes:
    t = time.gmtime(epoch)
    if t.tm_year < 2050:
        return _tlv(0x17, time.strftime("%y%m%d%H%M%SZ", t).encode())
    return _tlv(0x18, time.strftime("%Y%m%d%H%M%SZ", t).encode())


OID_EC_PUBLIC_KEY = "1.2.840.10045.2.1"
OID_P256 = "1.2.840.10045.3.1.7"
OID_ECDSA_SHA256 = "1.2.840.10045.4.3.2"
OID_CN = "2.5.4.3"
OID_SAN = "2.5.29.17"


def _point_bytes(q: tuple[int, int]) -> bytes:
    return b"\x04" + q[0].to_bytes(32, "big") + q[1].to_bytes(32, "big")


def build_certificate(d: int, common_name: str, now: Optional[float] = None,
                      serial: Optional[int] = None, valid_days: int = VALID_DAYS) -> bytes:
    """Self-signed X.509 v3 certificate (DER) for the key ``d``."""
    now = time.time() if now is None else now
    serial = serial if serial is not None else (secrets.randbits(127) | 1)
    q = public_key(d)
    alg = _seq(_oid(OID_ECDSA_SHA256))
    name = _seq(_tlv(0x31, _seq(_oid(OID_CN), _tlv(0x0C, common_name.encode("utf-8")))))
    validity = _seq(_time(now - 3600), _time(now + valid_days * 86400))
    spki = _seq(_seq(_oid(OID_EC_PUBLIC_KEY), _oid(OID_P256)), _tlv(0x03, b"\x00" + _point_bytes(q)))
    san = _seq(_oid(OID_SAN), _tlv(0x04, _seq(_tlv(0x82, b"steam-idle-automation.local"))))
    extensions = _tlv(0xA3, _seq(san))
    tbs = _seq(_tlv(0xA0, _int(2)), _int(serial), alg, name, validity, name, spki, extensions)
    r, s = sign(d, tbs)
    return _seq(tbs, alg, _tlv(0x03, b"\x00" + _seq(_int(r), _int(s))))


def private_key_der(d: int) -> bytes:
    """PKCS#8 ``PRIVATE KEY`` (what OpenSSL and BoringSSL read)."""
    q = public_key(d)
    sec1 = _seq(_int(1), _tlv(0x04, d.to_bytes(32, "big")), _tlv(0xA1, _tlv(0x03, b"\x00" + _point_bytes(q))))
    return _seq(_int(0), _seq(_oid(OID_EC_PUBLIC_KEY), _oid(OID_P256)), _tlv(0x04, sec1))


def pem(kind: str, der: bytes) -> str:
    b64 = base64.b64encode(der).decode()
    lines = [b64[i:i + 64] for i in range(0, len(b64), 64)]
    return f"-----BEGIN {kind}-----\n" + "\n".join(lines) + f"\n-----END {kind}-----\n"


def pem_to_der(text: str) -> bytes:
    body = "".join(line for line in text.strip().splitlines() if not line.startswith("-----"))
    return base64.b64decode(body)


def fingerprint(cert_der: bytes) -> str:
    """SHA-256 of the certificate, lower-case hex (64 characters)."""
    return hashlib.sha256(cert_der).hexdigest()


def fingerprint_b64(fp_hex: str) -> str:
    """Short form for the QR code: base64url without padding (43 characters)."""
    return base64.urlsafe_b64encode(bytes.fromhex(fp_hex)).decode().rstrip("=")


def pretty_fingerprint(fp_hex: str, groups: int = 8) -> str:
    """``AB12 CD34 …`` – the start of the fingerprint, to compare by eye."""
    up = fp_hex.upper()
    return " ".join(up[i:i + 4] for i in range(0, min(len(up), groups * 4), 4))


def new_pair_secret() -> str:
    return base64.urlsafe_b64encode(secrets.token_bytes(32)).decode().rstrip("=")


def cert_proof(secret: str, fp_hex: str) -> str:
    """HMAC-SHA256 that proves a new certificate comes from the PC the phone paired with."""
    return hmac.new(secret.encode("utf-8"), (PROOF_PREFIX + fp_hex.lower()).encode("ascii"),
                    hashlib.sha256).hexdigest()


def renew_due(mode: str, created: float, every: int, unit: str, *, starting: bool,
              now: Optional[float] = None) -> bool:
    """Whether a working certificate should be replaced now."""
    if mode == RENEW_START:
        return starting
    if mode == RENEW_INTERVAL:
        days = max(1, int(every)) * (7 if unit == "weeks" else 1)
        now = time.time() if now is None else now
        return now - created >= days * 86400
    return False


@dataclass
class CertInfo:
    cert_file: Path
    key_file: Path
    fingerprint: str
    created: float
    renewed: bool = False


class CertStore:
    """The certificate files in the data folder (shared with the Flutter edition)."""

    def __init__(self, folder: Path) -> None:
        self.folder = Path(folder)

    @property
    def cert_file(self) -> Path:
        return self.folder / CERT_FILE

    @property
    def key_file(self) -> Path:
        return self.folder / KEY_FILE

    @property
    def meta_file(self) -> Path:
        return self.folder / META_FILE

    def load(self) -> Optional[CertInfo]:
        try:
            der = pem_to_der(self.cert_file.read_text(encoding="ascii"))
            if not self.key_file.is_file() or not der:
                return None
            created = 0.0
            try:
                created = float(json.loads(self.meta_file.read_text(encoding="utf-8")).get("created") or 0)
            except (OSError, ValueError, AttributeError):
                created = self.cert_file.stat().st_mtime
            return CertInfo(self.cert_file, self.key_file, fingerprint(der), created)
        except (OSError, ValueError):
            return None

    def create(self, common_name: str = "Steam Idle Automation", now: Optional[float] = None) -> CertInfo:
        now = time.time() if now is None else now
        d = secrets.randbelow(N - 1) + 1
        der = build_certificate(d, common_name, now=now)
        self.folder.mkdir(parents=True, exist_ok=True)
        _write_private(self.key_file, pem("PRIVATE KEY", private_key_der(d)))
        self.cert_file.write_text(pem("CERTIFICATE", der), encoding="ascii")
        fp = fingerprint(der)
        self.meta_file.write_text(json.dumps({"created": now, "fingerprint": fp}), encoding="utf-8")
        return CertInfo(self.cert_file, self.key_file, fp, now, renewed=True)

    def ensure(self, mode: str, every: int, unit: str, *, starting: bool,
               now: Optional[float] = None) -> CertInfo:
        info = self.load()
        if info is None or renew_due(mode, info.created, every, unit, starting=starting, now=now):
            return self.create(now=now)
        return info


def _write_private(path: Path, text: str) -> None:
    """Writes the key readable only for the current user where the OS supports it."""
    import os
    tmp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="ascii") as fh:
        fh.write(text)
    os.replace(tmp, path)
