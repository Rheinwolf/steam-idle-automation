"""Encryption for the phone remote: a self-made TLS certificate and its pinning.

The PC makes its own certificate (ECDSA P-256), the phone remembers the
certificate's SHA-256 fingerprint from the QR code ("pinning"). Nobody in the
middle can then pretend to be the PC, even though no certificate authority was
asked. A new certificate (renewal) is accepted by the phone without scanning
again: the PC proves it with an HMAC made with the pairing secret that only
paired phones know (``GET /api/v1/cert``).

No cryptography of our own: the key and the certificate come from the
``cryptography`` package (OpenSSL), the TLS connections from Python's ``ssl``
(OpenSSL), SHA-256 and HMAC from ``hashlib``/``hmac``. Without ``cryptography``
installed the remote falls back to plain HTTP (``available()`` says why). The
Flutter edition (``flutter_preview/lib/core/remote_tls.dart``) writes the same
files, so the fingerprint stays the same when you switch programs.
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
SAN_NAME = "steam-idle-automation.local"
MISSING_HINT = "TLS needs the Python package 'cryptography' (pip install cryptography)"


def available() -> bool:
    """Whether certificates can be made here (the ``cryptography`` package is installed)."""
    try:
        import cryptography.x509  # noqa: F401
    except ImportError:
        return False
    return True


def build_certificate(common_name: str, now: Optional[float] = None,
                      valid_days: int = VALID_DAYS) -> tuple[bytes, bytes]:
    """A new P-256 key and a self-signed X.509 v3 certificate for it.

    Returns ``(certificate DER, PKCS#8 private key DER)``. Raises ``RuntimeError``
    when the ``cryptography`` package is missing.
    """
    try:
        import datetime
        from cryptography import x509
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import ec
        from cryptography.x509.oid import NameOID
    except ImportError as exc:
        raise RuntimeError(MISSING_HINT) from exc
    now = time.time() if now is None else now
    start = datetime.datetime.fromtimestamp(now - 3600, datetime.timezone.utc)
    key = ec.generate_private_key(ec.SECP256R1())
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, common_name)])
    cert = (x509.CertificateBuilder()
            .subject_name(name).issuer_name(name)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(start)
            .not_valid_after(start + datetime.timedelta(days=valid_days, hours=1))
            .add_extension(x509.SubjectAlternativeName([x509.DNSName(SAN_NAME)]), critical=False)
            .sign(key, hashes.SHA256()))
    key_der = key.private_bytes(serialization.Encoding.DER, serialization.PrivateFormat.PKCS8,
                                serialization.NoEncryption())
    return cert.public_bytes(serialization.Encoding.DER), key_der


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


# v3.6.5: the pairing secret is also the key of the one-time codes. Besides the generated
# one, the user may set an own password (16 to 128 visible ASCII characters, no spaces).
SECRET_MIN, SECRET_MAX = 16, 128
PASSWORD_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789-_.~"  # URL-safe, no look-alikes


def generate_password(length: int = SECRET_MAX) -> str:
    """Random password for the one-time codes (default 128 characters, about 760 bits)."""
    length = max(SECRET_MIN, min(int(length), SECRET_MAX))
    return "".join(secrets.choice(PASSWORD_ALPHABET) for _ in range(length))


def new_pair_secret() -> str:
    """Secret for a new pairing. Since v3.6.5 a 128-character password (it is also the
    key of the one-time codes); older 43-character secrets stay valid."""
    return generate_password()


def secret_problem(text: str) -> str:
    """'' when ``text`` can be the pairing secret, else 'short', 'long' or 'chars'."""
    if len(text) < SECRET_MIN:
        return "short"
    if len(text) > SECRET_MAX:
        return "long"
    if any(not (33 <= ord(ch) <= 126) for ch in text):
        return "chars"
    return ""


def cert_proof(secret: str, fp_hex: str) -> str:
    """HMAC-SHA256 that proves a new certificate comes from the PC the phone paired with."""
    return hmac.new(secret.encode("utf-8"), (PROOF_PREFIX + fp_hex.lower()).encode("ascii"),
                    hashlib.sha256).hexdigest()


# -- one-time codes (v3.6.5) ------------------------------------------------
# TOTP as in RFC 6238 (the standard of authenticator apps) with HMAC-SHA256,
# 30-second steps and 8 digits. The key is the 256-bit pairing secret: the paired
# app sends a fresh code with every request instead of the 8-character pairing code.
OTP_STEP = 30
OTP_DIGITS = 8
PC_ID_LABEL = b"sia-pc-id-v1"


def otp_code(secret: str, at: Optional[float] = None, *, step_offset: int = 0) -> str:
    """The one-time code of the 30-second step at ``at`` (default: now)."""
    counter = int((time.time() if at is None else at) // OTP_STEP) + step_offset
    mac = hmac.new(secret.encode("utf-8"), counter.to_bytes(8, "big"), hashlib.sha256).digest()
    offset = mac[-1] & 0x0F
    value = int.from_bytes(mac[offset:offset + 4], "big") & 0x7FFFFFFF
    return str(value % (10 ** OTP_DIGITS)).zfill(OTP_DIGITS)


def otp_matches(given: str, secret: str, at: Optional[float] = None, *, window: int = 1) -> bool:
    """True when ``given`` is the code of now or of ``window`` steps before/after (clock drift)."""
    given = "".join(ch for ch in (given or "") if ch.isdigit())
    if not secret or len(given) != OTP_DIGITS:
        return False
    ok = False
    for off in range(-window, window + 1):  # no early exit: same time for every guess
        ok |= hmac.compare_digest(given.encode(), otp_code(secret, at, step_offset=off).encode())
    return ok


def pc_id(secret: str) -> str:
    """Stable, secret-derived ID the phone uses to find its PC again after an address change.
    Reveals nothing about the secret (HMAC), and only phones that know the secret can compare."""
    return hmac.new(secret.encode("utf-8"), PC_ID_LABEL, hashlib.sha256).hexdigest()[:16]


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
        der, key_der = build_certificate(common_name, now=now)
        self.folder.mkdir(parents=True, exist_ok=True)
        _write_private(self.key_file, pem("PRIVATE KEY", key_der))
        from . import safe_store
        # Atomic: a crash can never leave half a certificate that both apps would reject.
        safe_store.atomic_write_text(self.cert_file, pem("CERTIFICATE", der), keep_backup=False)
        fp = fingerprint(der)
        safe_store.atomic_write_json(self.meta_file, {"created": now, "fingerprint": fp}, indent=None,
                                     keep_backup=False)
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
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
