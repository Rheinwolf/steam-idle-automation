"""Letters of the messenger (v4.9.5): sealed on one device, opened on one other, unreadable in between.

No cryptography of our own, only known building blocks from the ``cryptography`` package:

* HPKE (RFC 9180, base mode, X25519 / HKDF-SHA256 / AES-256-GCM) seals every letter for exactly one device.
* Ed25519 signs it, so the reader knows who wrote it. The signature covers both devices and the letter key:
  a letter passed on to somebody else, or under another name, does not open.
* The letter key changes regularly and old ones are thrown away. Whoever steals a device later cannot open
  letters that were caught before.

The phone apps do the same with Bouncy Castle and Apple's CryptoKit; all three are checked against
``tests/fixtures/shared/chat_vectors.json``. The format is described in ``docs/REMOTE_API.md``, "Messenger".
"""
from __future__ import annotations

import base64
import binascii
import hashlib
import json
from dataclasses import dataclass
from typing import Any, Optional

INFO = b"sia-chat-v1|"
PAD = 256                   # the length of a letter says little about the length of the text
MAX_LETTER = 9000           # bytes; with base64 and the mailbox's own seal it stays under 16 KB


class LetterError(Exception):
    """Not for this device, not from this sender, or changed on the way."""


def b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def unb64(text: Any, size: Optional[int] = None) -> bytes:
    if not isinstance(text, str):
        raise LetterError("not text")
    try:
        data = base64.b64decode(text + "=" * (-len(text) % 4), altchars=b"-_", validate=True)
    except (binascii.Error, ValueError) as exc:
        raise LetterError("not base64url") from exc
    if b64(data) != text or (size is not None and len(data) != size):
        raise LetterError("wrong length")
    return data


def _suite():
    from cryptography.hazmat.primitives import hpke
    return hpke.Suite(hpke.KEM.X25519, hpke.KDF.HKDF_SHA256, hpke.AEAD.AES_256_GCM)


def _raw(key: Any) -> bytes:
    return key.public_key().public_bytes_raw()


def new_seed() -> str:
    """A private key, for signing or for letters."""
    import secrets
    return b64(secrets.token_bytes(32))


def sign_public(seed: str) -> str:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    return b64(_raw(Ed25519PrivateKey.from_private_bytes(unb64(seed, 32))))


def letter_public(seed: str) -> str:
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    return b64(_raw(X25519PrivateKey.from_private_bytes(unb64(seed, 32))))


def _sign(seed: str, data: bytes) -> bytes:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    return Ed25519PrivateKey.from_private_bytes(unb64(seed, 32)).sign(data)


def _signed_by(public: bytes, signature: bytes, data: bytes) -> bool:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    try:
        Ed25519PublicKey.from_public_bytes(public).verify(signature, data)
        return True
    except (InvalidSignature, ValueError):
        return False


# -- the card a device hands out ------------------------------------------------------------------
@dataclass(frozen=True)
class Card:
    """``s`` who it is (never changes), ``k`` the key for letters to it, ``t`` since when, ``g`` signed by ``s``."""
    s: str
    k: str
    t: int
    g: str

    def json(self) -> dict[str, Any]:
        return {"s": self.s, "k": self.k, "t": self.t, "g": self.g}


def _card_text(k: bytes, t: int) -> bytes:
    return INFO + b"key|" + k + str(t).encode("ascii")


def make_card(sign_seed: str, letter_seed: str, t: int) -> Card:
    k = letter_public(letter_seed)
    return Card(sign_public(sign_seed), k, t, b64(_sign(sign_seed, _card_text(unb64(k, 32), t))))


def read_card(raw: Any) -> Card:
    if not isinstance(raw, dict) or type(raw.get("t")) is not int or not 0 < raw["t"] < 1 << 40:
        raise LetterError("not a card")
    s, k, g = unb64(raw.get("s"), 32), unb64(raw.get("k"), 32), unb64(raw.get("g"), 64)
    if not _signed_by(s, g, _card_text(k, raw["t"])):
        raise LetterError("card not signed")
    return Card(raw["s"], raw["k"], raw["t"], raw["g"])


def number(a: str, b: str) -> str:
    """60 digits both devices show: the same on both means that nobody swapped a key in between."""
    both = b"".join(sorted((unb64(a, 32), unb64(b, 32))))
    digest = hashlib.sha512(INFO + b"number|" + both).digest()
    return " ".join(f"{int.from_bytes(digest[i:i + 5], 'big') % 100000:05d}" for i in range(0, 60, 5))


# -- letters ------------------------------------------------------------------------------------------
def _key_id(k: bytes) -> bytes:
    return hashlib.sha256(k).digest()[:8]


def _info(sender: bytes, reader: bytes) -> bytes:
    return INFO + b"letter|" + sender + reader


def seal(sign_seed: str, to: Card, content: dict[str, Any]) -> str:
    """``0x01 | key id (8) | HPKE enc (32) | ciphertext`` of ``signature (64) | JSON, filled up with spaces``."""
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PublicKey
    me, reader, k = unb64(sign_public(sign_seed), 32), unb64(to.s, 32), unb64(to.k, 32)
    text = json.dumps(content, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    text += b" " * (-len(text) % PAD)
    signature = _sign(sign_seed, _info(me, reader) + k + text)
    letter = b"\x01" + _key_id(k) + _suite().encrypt(signature + text, X25519PublicKey.from_public_bytes(k), info=_info(me, reader))
    if len(letter) > MAX_LETTER:
        raise LetterError("too long")
    return b64(letter)


def unseal(sign_seed: str, letter_seeds: list[str], sender: str, letter: str) -> dict[str, Any]:
    """``sender`` = the key ``s`` this device knows of the one who is said to have written it."""
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    raw, writer, me = unb64(letter), unb64(sender, 32), unb64(sign_public(sign_seed), 32)
    if len(raw) > MAX_LETTER or raw[:1] != b"\x01":
        raise LetterError("not a letter")
    for seed in letter_seeds:
        k = unb64(letter_public(seed), 32)
        if _key_id(k) == raw[1:9]:
            break
    else:
        raise LetterError("key is gone")
    try:
        plain = _suite().decrypt(raw[9:], X25519PrivateKey.from_private_bytes(unb64(seed, 32)), info=_info(writer, me))
    except (InvalidTag, ValueError) as exc:
        raise LetterError("does not open") from exc
    if not _signed_by(writer, plain[:64], _info(writer, me) + k + plain[64:]):
        raise LetterError("not signed by the sender")
    try:
        content = json.loads(plain[64:])
    except ValueError as exc:
        raise LetterError("not a letter") from exc
    if not isinstance(content, dict):
        raise LetterError("not a letter")
    return content
