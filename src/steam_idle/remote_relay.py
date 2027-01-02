"""The phone remote on the road, without a VPN (v2.1.6).

At home the phone talks to this PC directly. On the road nobody can call the PC, because the router keeps
strangers out. So both meet at a "letter box" in the user's own free Cloudflare account
(``relay_worker.js``, set up by :mod:`relay_setup`): the PC holds one outgoing line to it, the phone drops
a sealed letter there and gets the PC's sealed answer back.

* Off until it is set up. Every user has a box of their own; there is no server of this project.
* Cloudflare cannot read the letters: AES-256-GCM with keys that only the PC and its paired phones know.
  A new pairing code changes those keys too, so phones that were locked out stay outside.
* From v2.5.7 every phone app seals with a secret of its own (:mod:`phones`) and has a key of its own to the box,
  so one phone can be signed off: the box closes its door and tells it why, and its letters open nothing here.
* From v2.7.2 a phone can also be paired this way (:meth:`Relay.invite`): the QR code holds a key to the box and one
  for sealing, both only for this. The PC answers such a letter with nothing but the pairing.
* A letter is accepted once and only for two minutes, so a copy of it is worth nothing.
* A letter is answered by this program's own web server, asked over 127.0.0.1. So the phone sees exactly
  what it sees at home, minus what the settings hold back.

No cryptography of our own: AES-GCM and HKDF come from the ``cryptography`` package. The phone apps use the
same format (``tests/fixtures/shared/relay_vectors.json``).
"""
from __future__ import annotations

import base64
import collections
import dataclasses
import hashlib
import hmac
import http.client
import json
import os
import random
import re
import secrets
import select
import socket
import ssl
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, NamedTuple, Optional, Union
from urllib.parse import urlsplit

from . import __version__, chat_options, remote_server, remote_tls
from . import phones as ph
from .steam_login import encode_ws_frame
from .steam_stream import StreamError, WebSocketLine

RELAY_VERSION = 4                       # VERSION in relay_worker.js
WINDOW = 120                            # seconds a letter is good for
MAX_ANSWER = 900_000
PING_SECONDS = 30.0
SILENT_SECONDS = 75.0
RETRY_FIRST, RETRY_LAST = 2.0, 60.0
REPLACED_PAUSE = 120.0                  # another program holds the line: do not fight over it
AT_ONCE = 48                            # letters answered at the same time; a phone that is being looked at holds two or three
# v3.7.1: messages on the line in one UTC day -> seconds between two answers of a live page. Cloudflare gives 100,000
# free requests a day and counts twenty messages as one. It does not say whether the free limit counts that way too, so
# this holds even if every message were a whole request.
PACES = ((70_000, 30.0), (50_000, 5.0), (0, 1.0))
API = "/api/v1/"
OLD_BOX_SECONDS = 10.0                  # a box that has not said its version by then is of v2.1.6 to v2.3.6
IN_USE = 90                             # seconds: a phone that asked this lately is connected
USER_AGENT = f"SteamIdleAutomation/{__version__}"

SWITCHES = {"remote_relay": False, "remote_relay_actions": True, "remote_relay_login": True, "remote_relay_log": True}
TEXTS = ("remote_relay_url", "remote_relay_access", "remote_relay_key")
_INFO = b"sia-relay-v1|"


# -- options --------------------------------------------------------------------------------------
def new_key() -> str:
    """256 random bits."""
    return secrets.token_urlsafe(32)


def _key_bytes(text: Any) -> bytes:
    text = str(text or "").strip()
    if not re.fullmatch(r"[-_A-Za-z0-9]{42}[AEIMQUYcgkosw048]", text):
        return b""
    return base64.urlsafe_b64decode(text + "=")


def clean_url(text: Any) -> str:
    """``https://host[:port]``; "" = not usable. Plain http only to this computer (tests)."""
    raw = str(text or "").strip()
    raw = raw[:-1] if raw.endswith("/") else raw
    if raw and "://" not in raw:
        raw = "https://" + raw
    try:
        url = urlsplit(raw)
        fine = bool(url.hostname) and not url.netloc.endswith(":") and not (url.path or url.query or url.fragment or "@" in url.netloc) \
            and (url.port is None or url.port > 0) and re.fullmatch(r"[-.:A-Za-z0-9]+", url.netloc)
    except ValueError:
        return ""
    if not fine or not (url.scheme == "https" or (url.scheme == "http" and url.hostname in ("127.0.0.1", "localhost"))):
        return ""
    return raw.lower()


def options_from(source: Any) -> dict[str, Any]:
    """All ``remote_relay*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    out["remote_relay_url"] = clean_url(get("remote_relay_url", ""))
    for key in ("remote_relay_access", "remote_relay_key"):
        value = str(get(key, "") or "").strip()
        out[key] = value if _key_bytes(value) else ""
    return out


def is_set_up(o: dict[str, Any]) -> bool:
    return all(o[key] for key in TEXTS)


def way_name(t: Callable[..., str], way: str) -> str:
    return {"tailscale": "Tailscale", "cloudflare": "Cloudflare"}.get(way) or t("rl_way_" + way)


def phone_access(access: str) -> str:
    """The key to the box all phones shared up to v2.5.6. It is made from the PC's, but does not lead back to it."""
    mac = hmac.new(access.encode("ascii"), b"sia-relay-phone-v1", hashlib.sha256).digest()
    return base64.urlsafe_b64encode(mac).decode("ascii").rstrip("=")


# -- sealed letters ---------------------------------------------------------------------------------
class LetterError(Exception):
    """This letter was not sealed with our keys, or somebody changed it."""


class Keys(NamedTuple):
    up: bytes           # phone -> PC
    down: bytes         # PC -> phone


def make_keys(key: str, pair_secret: str) -> Keys:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    raw = _key_bytes(key)
    if not raw or not pair_secret:
        raise LetterError("no key")
    salt = hashlib.sha256(pair_secret.encode("utf-8")).digest()

    def one(name: bytes) -> bytes:
        return HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=_INFO + name).derive(raw)
    return Keys(one(b"up"), one(b"down"))


def seal(key: bytes, content: dict[str, Any], bound: bytes, nonce: Optional[bytes] = None) -> bytes:
    """1 byte version + 12 bytes nonce + AES-256-GCM."""
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    nonce = nonce or os.urandom(12)
    data = json.dumps(content, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return b"\x01" + nonce + AESGCM(key).encrypt(nonce, data, _INFO + bound)


def unseal(key: bytes, letter: bytes, bound: bytes) -> dict[str, Any]:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    if len(letter) < 29 or letter[0] != 1:
        raise LetterError("not a letter")
    try:
        content = json.loads(AESGCM(key).decrypt(letter[1:13], letter[13:], _INFO + bound))
    except (InvalidTag, ValueError) as exc:
        raise LetterError("wrong key") from exc
    if not isinstance(content, dict):
        raise LetterError("not a letter")
    return content


ASK = b"ask"


def _reply_to(letter: bytes) -> bytes:
    """An answer only fits the letter it belongs to."""
    return b"answer|" + letter[1:13]


# -- this program's own web server ---------------------------------------------------------------------
@dataclass(frozen=True)
class Home:
    """Where a letter is answered: the running, encrypted phone remote."""
    port: int
    pair_secret: str
    cert_file: Path
    phones: tuple[ph.Key, ...] = ()     # those with a secret of their own
    who: Optional[ph.Key] = None        # the one who asks, None = somebody with the shared code
    invite: Optional[ph.Invite] = None  # for a phone that is not paired yet


def home_of(server: Any) -> Optional[Home]:
    """``server`` = :class:`remote_server.RemoteServer` or None."""
    if server is None or not server.running or not server.encrypted or server.tls is None or not server.pair_secret:
        return None
    phones = getattr(server, "phones", None)
    return Home(server.port, server.pair_secret, Path(server.tls.cert_file), phones.keys() if phones is not None else (),
                invite=phones.invited() if phones is not None else None)


def ask_home(home: Home, method: str, path: str, body: Any = None, timeout: float = 15.0) -> tuple[int, Any]:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.check_hostname = False                          # its name is not 127.0.0.1 …
    context.load_verify_locations(cafile=str(home.cert_file))    # … but it must be exactly this certificate
    line = http.client.HTTPSConnection("127.0.0.1", home.port, timeout=timeout, context=context)
    try:
        # letters as they are: with escapes, six bytes for a Cyrillic letter and twelve for an emoji, a long note is too long for the server
        data = json.dumps(body, ensure_ascii=False).encode("utf-8", "replace") if method == "POST" else None
        who = home.who              # the server looks at the rights of that phone, the same as at home
        headers = {"Authorization": f"SIA-PHONE {who.id} {remote_tls.otp_code(who.secret)}" if who is not None
                   else "SIA-OTP " + remote_tls.otp_code(home.pair_secret), "X-SIA-Way": "cloudflare"}
        if data is not None:
            headers["Content-Type"] = "application/json"
        waits = re.search(r"[?&]wait=(\d{1,3})(?:&|$)", path)
        if waits and line.timeout is not None:      # it may be told to wait for news (v3.7.1)
            line.timeout += int(waits[1])
        line.request(method, path, body=data, headers=headers)
        answer = line.getresponse()
        raw = answer.read(MAX_ANSWER + 1)
        if len(raw) > MAX_ANSWER:
            return 413, {"error": "too large"}
        return answer.status, json.loads(raw)
    finally:
        line.close()


def refused(o: dict[str, Any], method: str, path: str, body: Any) -> str:
    """Name of the setting that holds this back on the road, "" = fine."""
    url = urlsplit(path)
    endpoint = url.path[len(API):]
    action = str(body.get("action") or "") if method == "POST" and isinstance(body, dict) else ""
    if endpoint == "steam_login" or action.startswith("steam_login"):
        return "" if o["remote_relay_login"] else "login"
    if endpoint == "phones":            # joining and leaving is about the phone itself
        own = method == "POST" and isinstance(body, dict) and body.get("do") in ("join", "leave")
        return "" if own or o.get("remote_relay_admin", True) else "admin"
    if endpoint.startswith("chat/"):      # letters nobody on the way can read, a switch of their own
        return "" if o.get("chat_road", True) else "chat"
    if method == "POST" and endpoint not in ("pings", "net") and not o["remote_relay_actions"]:    # these change nothing
        return "actions"
    return "log" if endpoint == "log" and not o["remote_relay_log"] else ""


class Postman:
    """Opens the letters, has them answered and seals the answers. Any thread."""

    def __init__(self, tr: Callable[[], Callable[..., str]], *, clock: Callable[[], float] = time.time,
                 ask: Callable[..., tuple[int, Any]] = ask_home,
                 welcome: Callable[[str, dict[str, Any]], tuple[int, Any]] = lambda _id, _body: (410, {"ok": False})) -> None:
        self._tr, self._clock, self._ask, self._welcome = tr, clock, ask, welcome
        self._lock = threading.Lock()
        self._seen: dict[bytes, float] = {}
        self._cache: dict[tuple[str, str], Keys] = {}
        self.last = 0.0                 # when a phone was served last

    def _keys(self, key: str, secret: str) -> Keys:
        with self._lock:
            found = self._cache.get((key, secret))
            if found is None:
                if len(self._cache) > 2 * (ph.MAX_PHONES + ph.MAX_OUT):
                    self._cache.clear()
                found = self._cache[(key, secret)] = make_keys(key, secret)
            return found

    def _open(self, letter: bytes, o: dict[str, Any], home: Home
              ) -> Optional[tuple[Keys, dict[str, Any], Union[ph.Key, ph.Invite, None]]]:
        """Nothing on the letter says who it is from: the key that opens it does. None = nobody's key."""
        for who in (None, *home.phones, *([home.invite] if home.invite else [])):
            try:
                keys = self._keys(who.key, ph.road_access(o["remote_relay_access"], who.road)) if isinstance(who, ph.Invite) \
                    else self._keys(o["remote_relay_key"], who.secret if who else home.pair_secret)
                return keys, unseal(keys.up, letter, ASK), who
            except LetterError:
                continue
        return None

    def _again(self, nonce: bytes, now: float) -> bool:
        with self._lock:
            for old in [n for n, until in self._seen.items() if until < now]:
                del self._seen[old]
            if nonce in self._seen:
                return True
            self._seen[nonce] = now + 2 * WINDOW + 10
            return False

    def answer(self, letter: bytes, o: dict[str, Any], home: Optional[Home]) -> Optional[bytes]:
        """The sealed answer; None = not our key."""
        if home is None:
            return None
        opened = self._open(letter, o, home)
        if opened is None:
            return None
        keys, asked, who = opened
        if isinstance(who, ph.Invite):
            status, content = self._handle(asked, letter[1:13], o, home, who)
        elif who is not None and who.out:
            status, content = 401, {"error": "signed out", "signed_out": True, "phones": True}
        else:
            status, content = self._handle(asked, letter[1:13], o, dataclasses.replace(home, who=who))
        out = {"v": 1, "t": int(self._clock()), "s": status, "b": content}
        return seal(keys.down, out, _reply_to(letter))

    def _handle(self, asked: dict[str, Any], nonce: bytes, o: dict[str, Any], home: Home,
                guest: Optional[ph.Invite] = None) -> tuple[int, Any]:
        now = self._clock()
        try:
            late = abs(now - float(asked.get("t") or 0)) > WINDOW
        except (TypeError, ValueError, OverflowError):
            late = True
        if late:
            return 408, {"error": "clock"}          # the phone sets its clock by "t" and asks again
        if self._again(nonce, now):
            return 409, {"error": "seen"}
        method, path, body = asked.get("m"), asked.get("p"), asked.get("b")
        if method not in ("GET", "POST") or not isinstance(path, str) or not path.startswith(API) \
                or not re.fullmatch(r"[!-~]{1,2000}", path) or ".." in path.split("?")[0]:
            return 400, {"error": "bad request"}
        if guest is not None:           # not paired yet: it may do that and nothing else
            if method != "POST" or path != API + "phones" or not isinstance(body, dict) or body.get("do") != "join":
                return 403, {"ok": False, "error": "pair first"}
            self.last = now
            return self._welcome(guest.id, body)
        held = refused(o, method, path, body)
        if held:
            return 403, {"ok": False, "error": self._tr()("rl_held_" + held)}
        if path != API + "ping":        # the test button, not a phone
            self.last = now
        try:
            return self._ask(home, method, path, body)
        except (OSError, ValueError, http.client.HTTPException):
            return 502, {"error": "internal error"}


# -- the phone's side, for the test button and the tests ------------------------------------------------
class RelayError(Exception):
    """code: net | gone | limit | offline | silent | key | replaced | http"""

    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code, self.detail = code, detail


def _http_code(status: int) -> str:
    return {401: "gone", 404: "gone", 410: "gone", 409: "key", 429: "limit", 503: "offline", 504: "silent"}.get(
        status, "net" if status >= 500 else "http")


def request(url: str, access: str, path: str, data: Optional[bytes] = None, timeout: float = 25.0) -> bytes:
    """One request to the box; raises :class:`RelayError`."""
    headers = {"Authorization": "Bearer " + access, "User-Agent": USER_AGENT, "Content-Type": "application/octet-stream"}
    try:
        with urllib.request.urlopen(urllib.request.Request(url + path, data=data, headers=headers), timeout=timeout) as got:
            return got.read(MAX_ANSWER + 200_000)
    except urllib.error.HTTPError as exc:
        with exc:
            raise RelayError(_http_code(exc.code), f"HTTP {exc.code}") from exc
    except (OSError, http.client.HTTPException) as exc:
        reason = getattr(exc, "reason", None)
        raise RelayError("net", type(reason if isinstance(reason, Exception) else exc).__name__) from exc


def call_as_phone(url: str, access: str, key: str, pair_secret: str, method: str, path: str,
                  body: Any = None, *, clock: Callable[[], float] = time.time) -> tuple[int, Any]:
    keys = make_keys(key, pair_secret)
    asked: dict[str, Any] = {"v": 1, "t": int(clock()), "m": method, "p": path}
    if body is not None:
        asked["b"] = body
    letter = seal(keys.up, asked, ASK)
    try:
        got = unseal(keys.down, request(url, access, "/call", letter), _reply_to(letter))
    except LetterError as exc:
        raise RelayError("key", str(exc)) from exc
    return int(got.get("s") or 0), got.get("b")


# -- the line to the box -----------------------------------------------------------------------------------
class RelayLine(WebSocketLine):
    """One thread owns it. Other threads hand their messages to :meth:`post`."""

    def __init__(self, url: str, access: str, timeout: float = 20.0) -> None:
        way = urlsplit(url)
        tls = way.scheme == "https"
        try:
            super().__init__(str(way.hostname), way.port or (443 if tls else 80), timeout, path="/pc", tls=tls,
                             headers=f"Authorization: Bearer {access}\r\nUser-Agent: {USER_AGENT}\r\n")
        except StreamError as exc:
            code = re.fullmatch(r"HTTP (\d{3})", str(exc))
            raise RelayError(_http_code(int(code[1])) if code else "net", str(exc)) from exc
        except OSError as exc:
            raise RelayError("net", type(exc).__name__) from exc
        self.count: Callable[[], None] = lambda: None       # called for every message that counts at Cloudflare
        self._wake_in, self._wake_out = socket.socketpair()
        self._wake_in.setblocking(False)
        self._out: collections.deque[tuple[bytes, int]] = collections.deque()
        self.version = 1                # the box says it when it is newer than that
        self._closed = threading.Event()

    def post(self, frame: bytes) -> None:
        self._out.append((frame, 0x2))
        self.wake()

    def ring(self, kinds: Iterable[str] = (), to: Optional[Iterable[str]] = None) -> None:
        """There is news (v2.3.7): the box rings at the phones that listen, and at iPhones that want these kinds.
        It learns the kinds of news, never what they say. ``to`` = only at these (``phones.road_name``)."""
        words = ["ring", ",".join(sorted(set(kinds)))]
        if to is not None and self.version >= 3:
            words += ["to", ",".join(sorted(set(to)))]
        self._out.append((" ".join(words).strip().encode(), 0x1))
        self.wake()

    def tell_phones(self, phones: dict[str, list[str]]) -> None:
        """v2.5.7: whom the box lets in from now on."""
        self._out.append((b"phones " + json.dumps(phones, separators=(",", ":")).encode(), 0x1))
        self.wake()

    def wake(self) -> None:
        try:
            self._wake_out.send(b"x")
        except OSError:
            pass

    def _pending(self) -> bool:
        return bool(self._buffer) or (isinstance(self._sock, ssl.SSLSocket) and self._sock.pending() > 0)

    def serve(self, on_letter: Callable[[bytes], None], stop: threading.Event) -> None:
        """Until ``stop`` or a :class:`RelayError`."""
        parts = b""
        heard, ping_at = time.monotonic(), time.monotonic() + PING_SECONDS
        self._sock.settimeout(20.0)
        try:
            while not stop.is_set():
                while self._out:
                    frame, kind = self._out.popleft()
                    self._sock.sendall(encode_ws_frame(frame, opcode=kind))
                    self.count()
                now = time.monotonic()
                if now >= ping_at:
                    self._sock.sendall(encode_ws_frame(b"ping"))
                    ping_at = now + PING_SECONDS
                if now - heard > SILENT_SECONDS:
                    raise RelayError("net", "silent line")
                if not self._pending():
                    ready = select.select([self._sock, self._wake_in], [], [], 1.0)[0]
                    if self._wake_in in ready:
                        self._wake_in.recv(4096)
                    if self._sock not in ready:
                        continue
                first, data = self._frame(len(parts))
                heard, code = time.monotonic(), first & 0x0F
                if code == 0x8:
                    raise RelayError("replaced" if data[:2] == (4001).to_bytes(2, "big") else "net", "closed")
                if code == 0x9:
                    self._sock.sendall(encode_ws_frame(data, opcode=0xA))
                elif code == 0x1:
                    if re.fullmatch(rb"v[1-9][0-9]{0,3}", data):
                        self.version = int(data[1:])
                elif code in (0x0, 0x2):
                    parts += data
                    if first & 0x80:
                        whole, parts = parts, b""
                        self.count()        # the box got it from a phone first
                        on_letter(whole)
        except (StreamError, OSError, ValueError) as exc:
            raise RelayError("net", type(exc).__name__) from exc

    def close(self) -> None:
        super().close()
        for sock in (getattr(self, "_wake_in", None), getattr(self, "_wake_out", None)):
            if sock is not None:
                sock.close()


# -- the part the programs use --------------------------------------------------------------------------------
class Relay:
    """``server()`` = the running web server of the phone remote or None, ``log`` is only called from :meth:`tick`."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]],
                 server: Callable[[], Any], log: Callable[[str], None], *,
                 line: Callable[[str, str], RelayLine] = RelayLine) -> None:
        self._settings, self._tr, self._server, self._log, self._line = settings, tr, server, log, line
        self.postman = Postman(tr, welcome=self._welcome)
        self._lock, self._list_lock = threading.Lock(), threading.Lock()
        self._o = options_from({})
        self._where = ("", "")              # address and key of the running thread
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None
        self._open: Optional[RelayLine] = None
        self._since = 0.0
        self._error, self._detail = "", ""
        self._notes: collections.deque[str] = collections.deque(maxlen=20)
        self._told = ""
        self._busy = threading.BoundedSemaphore(AT_ONCE)
        self._testing = False
        self._tested = ""                   # what the last test said
        self._day, self._sent = 0, 0        # messages of this UTC day, see PACES
        self._rung: tuple[Any, int] = (None, 0)     # news up to here is known at the box
        self._listed: tuple[Any, Any] = (None, None)    # the box knows this list of phones

    # -- from the program
    def tick(self, _now: float = 0.0) -> None:
        """Once a second."""
        o, home = self._options(), home_of(self._server())
        with self._lock:
            self._o = o
        wanted = (o["remote_relay_url"], o["remote_relay_access"]) if o["remote_relay"] and is_set_up(o) and home else ("", "")
        if wanted != self._where:
            self._end()
            self._where = wanted
            if wanted[0]:
                self._stop = threading.Event()
                self._thread = threading.Thread(target=self._work, args=(*wanted, self._stop), name="phone-relay", daemon=True)
                self._thread.start()
        server = self._server()
        if server is not None:
            server.road_pace = self.pace()
        self._list()
        self._ring()
        while self._notes:
            self._log(self._notes.popleft())

    def _count(self) -> None:
        day = int(time.time() // 86400)     # Cloudflare's day begins at 00:00 UTC
        self._day, self._sent = day, self._sent + 1 if day == self._day else 1

    def pace(self) -> float:
        """Seconds between two answers of a live page on the road (v3.7.1)."""
        sent = self._sent if self._day == int(time.time() // 86400) else 0
        return next(pace for most, pace in PACES if sent >= most)

    def _options(self) -> dict[str, Any]:
        s = self._settings()
        return {**options_from(s), "remote_relay_admin": ph.rights_from(s)["remote_relay_admin"],
                "chat_road": chat_options.options_from(s)["chat_road"]}

    @property
    def _phones(self) -> Optional[ph.Phones]:
        return getattr(self._server(), "phones", None)

    def _list(self) -> None:
        """After every new line and every change the box learns whom to let in."""
        with self._lock:
            line = self._open
        phones = self._phones
        if line is None or phones is None or line.version < 2:
            return
        phones.box_version(line.version)
        if line.version < 3:
            return
        with self._list_lock:               # the newest list has to be the last one
            names = phones.road_list()
            if self._listed != (line, names):
                self._listed = (line, names)
                line.tell_phones(names)

    def _ring(self) -> None:
        """Once a second at most, however much happened."""
        feed = getattr(self._server(), "feed", None)
        if feed is None:
            return
        now, before = (feed, feed.seq), self._rung
        with self._lock:
            line = self._open
        if line is None or now == before:
            return                      # without a line the phones ask by themselves once it is back
        self._rung = now
        if before[0] is feed or feed.seq:
            news = feed.newer(before[1] if before[0] is feed else 0)
            if news and all(e.get("again") for e in news):
                return                  # v4.0.2: told before the restart already, nobody has to be woken for it
            if any("to" not in e for e in news) or not news:
                line.ring(e["kind"] for e in news if "to" not in e)
            groups: dict[tuple[str, ...], set[str]] = {}
            for e in news:
                if "to" in e:
                    groups.setdefault(tuple(e["to"]), set()).add(e["kind"])
            for ids, kinds in groups.items():
                line.ring(kinds, [ph.road_name(i) for i in ids])

    def _end(self) -> None:
        self._stop.set()
        with self._lock:
            line, self._open, self._since, self._error, self._detail, self._told = self._open, None, 0.0, "", "", ""
        if line is not None:
            line.wake()

    def close(self) -> None:
        """The program ends."""
        self._end()
        self._where = ("", "")
        thread, self._thread = self._thread, None
        if thread is not None:
            thread.join(timeout=2.0)

    def access_of(self, o: dict[str, Any], phone: str = "") -> str:
        """The key to the box for this phone, "" = everybody with the shared code."""
        phones = self._phones
        return phone_access(o["remote_relay_access"]) if phones is None \
            else phones.road_access(o["remote_relay_access"], phone, phone_access)

    def road(self, phone: str) -> str:
        """A few digits that change together with :meth:`answer`, so the phone knows when to fetch it again."""
        got = self.answer(True, phone)
        return hashlib.sha256("|".join((got["url"], got["access"], got["key"])).encode()).hexdigest()[:12] if got["enabled"] else ""

    def answer(self, encrypted: bool, phone: str = "") -> dict[str, Any]:
        """What a phone gets at home, so it knows the way on the road. Without encryption it gets nothing."""
        o = options_from(self._settings())
        on = bool(encrypted and o["remote_relay"] and is_set_up(o))
        return {"enabled": on, "encrypted": encrypted, "url": o["remote_relay_url"] if on else "",
                "access": self.access_of(o, phone) if on else "", "key": o["remote_relay_key"] if on else ""}

    # -- pairing on the road (v2.7.2)
    def can_invite(self) -> str:
        """"" = yes, else why not, in the user's language."""
        t, s = self._tr(), self.state()
        phones = self._phones
        if phones is None or not phones.options()["remote_relay_pair"]:
            return t("rl_pair_off")
        with self._lock:
            old = self._open is not None and self._open.version < 3
        return "" if s["state"] == "on" and not old else t("rl_box_old") if s["state"] == "on" else self.line()

    def invite(self, role: str = "", minutes: Any = None, count: Any = None, by: str = "") -> str:
        """A new invitation; the answer is its link for the QR code. Raises :class:`RelayError` ("off") when it cannot be.
        ``by`` = the admin phone that asks for it (v2.8.8)."""
        why, phones = self.can_invite(), self._phones
        if why or phones is None:
            raise RelayError("off", why)
        phones.invite(role, minutes, count, by)
        self._list()                        # the box has to know it before the phone comes
        return self.invite_link()

    def invite_link(self) -> str:
        """"" = there is no valid invitation. The keys stand behind the "#", which a browser never sends anywhere."""
        phones, o = self._phones, options_from(self._settings())
        found = phones.invited() if phones is not None else None
        if found is None or not is_set_up(o):
            return ""
        return f"{o['remote_relay_url']}/#a={ph.road_access(o['remote_relay_access'], found.road)}&i={found.key}"

    def invitation(self) -> dict[str, Any]:
        """What an admin phone sees of it (v2.8.8). ``why`` = why there can be none, "" = there can."""
        phones, link = self._phones, self.invite_link()
        found = phones.invited() if phones is not None else None
        o = phones.options() if phones is not None else {}
        out = {"why": self.can_invite(), "link": "", "role": o.get("remote_new_role", ph.CONTROL),
               "minutes": o.get("remote_invite_minutes", 10), "count": o.get("remote_invite_phones", 1)}
        return out if found is None or not link else {**out, "link": link, "role": found.role, "until": found.until, "left": found.left}

    def invite_for(self, phone: str, body: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        """The answer to an admin phone that wants to let another one in (v2.8.8)."""
        try:
            self.invite(str(body.get("role") or ""), body.get("minutes"), body.get("count"), by=phone)
        except RelayError as exc:               # there is no way for it; the text says why
            return 409, {"ok": False, "error": str(exc), "code": "road"}
        except ph.PhoneError as exc:
            return exc.status, {"ok": False, "error": self._tr()("ph_err_" + exc.code), "code": exc.code}
        return 200, {"ok": True, "invite": self.invitation()}

    def _welcome(self, ident: str, body: dict[str, Any]) -> tuple[int, Any]:
        """Any thread: a phone wants in with an invitation. It gets what it would have learned at home, but not the
        shared code: it has a key of its own from the first second."""
        phones, server = self._phones, self._server()
        try:
            if phones is None or server is None or server.tls is None:
                raise ph.PhoneError("invite", 410)
            row = phones.redeem(ident, body)
        except ph.PhoneError as exc:
            return exc.status, {"ok": False, "error": self._tr()("ph_err_" + exc.code), "code": exc.code}
        phones.touch(row["id"], "cloudflare")
        self._list()                        # before the answer, on the same line: its next letter gets through
        places = remote_server.local_addresses(patience=1.5)     # the phone is waiting
        i = remote_server.used_address(places, str(getattr(self._settings(), "remote_address", "") or ""))
        return 200, {"ok": True, "phone": row, "pc": {
            "name": socket.gethostname(), "host": places[i][0] if i >= 0 else "", "port": server.port,
            "fp": server.tls.fingerprint, "relay": self.answer(True, row["id"]), "road": self.road(row["id"])}}

    def state(self) -> dict[str, Any]:
        o, home = options_from(self._settings()), home_of(self._server())
        with self._lock:
            code = "setup" if not is_set_up(o) else "off" if not o["remote_relay"] else "home" if home is None \
                else "on" if self._since else "error" if self._error else "connecting"
            return {"state": code, "error": self._error if code == "error" else "", "detail": self._detail,
                    "since": int(self._since), "old_box": code == "on" and self._open is not None
                    and self._open.version < RELAY_VERSION and time.time() - self._since > OLD_BOX_SECONDS, "phone": int(self.postman.last), "testing": self._testing,
                    "tested": self._tested}

    def line(self) -> str:
        """The state in one or two sentences."""
        t, s = self._tr(), self.state()
        if s["state"] == "error":
            return t("rl_err_" + s["error"], error=s["detail"])
        text = t("rl_state_" + s["state"])
        if s["state"] == "on" and s["phone"]:
            text += " · " + t("rl_state_phone", time=time.strftime("%H:%M", time.localtime(s["phone"])))
        return text + ("\n" + t("rl_box_old") if s["old_box"] else "")

    def way_line(self) -> str:
        """Which way phones use at this moment: Wi-Fi, Tailscale or Cloudflare."""
        t, server, now = self._tr(), self._server(), time.time()
        seen = dict(server.seen) if server is not None else {}
        if self.postman.last:
            seen["cloudflare"] = self.postman.last
        if not seen:
            return t("rl_now_never")
        ways = sorted(seen, key=lambda way: -seen[way])

        using = [way_name(t, way) for way in ways if now - seen[way] < IN_USE]
        if using:
            return t("rl_now", ways=" + ".join(using))
        return t("rl_now_last", way=way_name(t, ways[0]), time=time.strftime("%H:%M", time.localtime(seen[ways[0]])))

    def needs_setup(self) -> bool:
        """Whether the steps of the setup are of use: not done yet, an old box, or it is gone or belongs to others."""
        s = self.state()
        return s["state"] == "setup" or s["old_box"] or s["error"] in ("gone", "key", "replaced")

    def keys_to_keep(self) -> tuple[str, str]:
        """An old box is renewed with the keys it has, so the phones need not come home first."""
        o = options_from(self._settings())
        return (o["remote_relay_access"], o["remote_relay_key"]) if self.state()["old_box"] else ("", "")

    def test(self) -> None:
        """Sends a letter the way a phone on the road does and waits for the answer; result in ``state``."""
        with self._lock:
            if self._testing:
                return
            self._testing, self._tested = True, ""
        threading.Thread(target=self._test, name="phone-relay-test", daemon=True).start()

    def _test(self) -> None:
        t = self._tr()
        try:
            text = t("rl_test_ok", ms=self.check())
        except RelayError as exc:
            text = t("rl_state_home" if exc.code == "home" else "rl_err_" + exc.code, error=exc.detail)
        except Exception as exc:  # noqa: BLE001 - the button must come back
            text = t("rl_err_http", error=type(exc).__name__)
        with self._lock:
            self._testing, self._tested = False, text

    def check(self) -> int:
        """Milliseconds of one round trip; raises :class:`RelayError`."""
        o, home = options_from(self._settings()), home_of(self._server())
        if not is_set_up(o):
            raise RelayError("gone")
        if home is None:
            raise RelayError("home")
        access = self.access_of(o)
        begin = time.monotonic()
        status, content = call_as_phone(o["remote_relay_url"], access, o["remote_relay_key"], home.pair_secret,
                                        "GET", API + "ping")
        if status != 200 or not isinstance(content, dict) or "api" not in content:
            raise RelayError("http", f"HTTP {status}")
        return max(1, round((time.monotonic() - begin) * 1000))

    # -- the thread of the line
    def _work(self, url: str, access: str, stop: threading.Event) -> None:
        pause = RETRY_FIRST
        while not stop.is_set():
            line, begin = None, time.monotonic()
            try:
                line = self._line(url, access)
                line.count = self._count
                with self._lock:
                    if stop.is_set():
                        return
                    self._open, self._since, self._error = line, time.time(), ""
                    self._tell("rl_log_on")
                line.serve(lambda data, line=line: self._letter(line, data), stop)
                error = RelayError("net")
            except RelayError as exc:
                error = exc
            except Exception as exc:  # noqa: BLE001 - a surprise must not end the thread for good
                error = RelayError("http", type(exc).__name__)
            finally:
                if line is not None:
                    line.close()
            with self._lock:
                if stop.is_set():
                    return
                self._open, self._since, self._error, self._detail = None, 0.0, error.code, error.detail
                if error.code != "net":
                    self._tell("rl_err_" + error.code, error=error.detail)
            if time.monotonic() - begin > 120:
                pause = RETRY_FIRST
            slow = error.code in ("replaced", "gone", "limit")
            stop.wait(REPLACED_PAUSE if slow else pause * random.uniform(0.8, 1.3))
            pause = min(RETRY_LAST, pause * 2)

    def _tell(self, key: str, **values: Any) -> None:
        """Caller holds the lock. The same line is not repeated at every attempt."""
        if self._told != key:
            self._told = key
            self._notes.append(self._tr()(key, **values))

    def _letter(self, line: RelayLine, data: bytes) -> None:
        if len(data) <= 16 or not self._busy.acquire(blocking=False):
            return

        def work() -> None:
            try:
                with self._lock:
                    o = self._o
                # not the one of the last tick: a phone that has just joined writes at once
                got = self.postman.answer(data[16:], o, home_of(self._server()))
                line.post(data[:16] + (b"\x01" if got is None else b"\x00" + got))
            finally:
                self._busy.release()
        threading.Thread(target=work, name="phone-relay-letter", daemon=True).start()
