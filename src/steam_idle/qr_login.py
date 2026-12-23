"""Steam web login that is approved in the Steam mobile app (v4.4.6) – logic only, no UI.

The alternative to the Mini-Browser (:mod:`steam_login`): Steam hands out the address behind a QR
code; the phone remote opens it in the Steam app and the user approves there. No browser, no
password, no Steam Guard code ever passes through this program or the phone remote. The steps are
the ones of Steam's own login page:

1. ``IAuthenticationService/BeginAuthSessionViaQR`` -> the address behind the QR code,
2. ``PollAuthSessionStatus`` every few seconds (Steam swaps the code about every 25 s) until
   the phone approved -> a *refresh token* for this one device,
3. ``login.steampowered.com/jwt/finalizelogin`` + the store's ``settoken`` -> the same
   ``sessionid`` + ``steamLoginSecure`` cookies the Mini-Browser delivers.

The refresh token also renews the 24-hour cookies later (:func:`renew_saved`). It is kept sealed
(``secret_box``) in the folder of the Mini-Browser's own login: so it moves along when the Steam
account is switched and goes away with "forget the saved login".

Security rules of this module: tokens, request ids, cookies and QR addresses never reach a log
line or an error text (only fixed codes and numbers do); requests go to three fixed Steam hosts
over verified HTTPS and never follow a redirect; the device name shown on the phone is ours.

:mod:`phone_login` runs :func:`run_qr_login` in a thread and tells the phone about the events.
"""
from __future__ import annotations

import base64
import binascii
import json
import os
import platform
import re
import secrets
import struct
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

from . import safe_store, secret_box
from .debug_log import dlog_debug, dlog_info, dlog_warn
from .freepackages import USER_AGENT, SteamWebSession, verify_session

API_URL = "https://api.steampowered.com/IAuthenticationService/{method}/v1/"
FINALIZE_URL = "https://login.steampowered.com/jwt/finalizelogin"
STORE_ORIGIN = "https://store.steampowered.com"
STORE_HOST = "store.steampowered.com"
COMMUNITY_HOST = "steamcommunity.com"     # has a login cookie of its own
TOKEN_FILE = "phone_login.json"

PLATFORM_WEB_BROWSER = 2
WEBSITE_ID = "Store"
MAX_RESPONSE_BYTES = 1024 * 1024
DEVICE_NAME_MAX = 60

TIMEOUT_MINUTES_DEFAULT, TIMEOUT_MINUTES_MIN, TIMEOUT_MINUTES_MAX = 5, 1, 30

# Phases handed to on_event
PHASE_CODE = "code"            # a (new) QR code to draw: event.url
PHASE_SCANNED = "scanned"      # scanned, waiting for "approve" on the phone
PHASE_OFFLINE = "offline"      # Steam unreachable right now, still trying
PHASE_FINISHING = "finishing"  # approved, fetching the cookies

# Reasons of a failed login (the UI has a text for each)
ERR_NETWORK = "network"
ERR_DENIED = "denied"
ERR_EXPIRED = "expired"
ERR_TIMEOUT = "timeout"
ERR_CANCELLED = "cancelled"
ERR_RATE_LIMITED = "rate_limited"
ERR_PROTOCOL = "protocol"
ERR_VERIFY = "verify"
ERR_ACCOUNT = "account"         # somebody else approved, not the account of the settings

_ERESULT_CODES = {5: ERR_DENIED, 8: ERR_DENIED, 9: ERR_EXPIRED, 15: ERR_DENIED, 27: ERR_EXPIRED,
                  84: ERR_RATE_LIMITED, 87: ERR_RATE_LIMITED}
_CHALLENGE_RE = re.compile(r"https://s\.team/q/\d{1,4}/\d{1,20}\Z")
_NETWORK_TRIES = 12            # polls in a row that may fail before giving up


class QrLoginError(Exception):
    """``code`` is one of the ERR_* values; the text never holds anything secret."""

    def __init__(self, code: str, eresult: int = 0) -> None:
        super().__init__(f"{code} (EResult {eresult})" if eresult else code)
        self.code = code
        self.eresult = eresult


@dataclass
class QrEvent:
    phase: str
    url: str = field(default="", repr=False)


@dataclass
class QrLoginResult:
    """The fields of the Mini-Browser's result, plus the renewal token and the account behind it."""

    ok: bool
    sessionid: str = field(default="", repr=False)
    steam_login_secure: str = field(default="", repr=False)
    community_secure: str = field(default="", repr=False)
    account_name: str = ""
    reason: str = ""
    cancelled: bool = False
    remembered: bool = True
    refresh_token: str = field(default="", repr=False)
    steamid: int = 0


# -- protobuf wire format (only what these three messages need) ------------------

def _varint(value: int) -> bytes:
    out = bytearray()
    while True:
        low, value = value & 0x7F, value >> 7
        out.append(low | (0x80 if value else 0))
        if not value:
            return bytes(out)


def pb_uint(number: int, value: int) -> bytes:
    return _varint(number << 3) + _varint(value)


def pb_bytes(number: int, value: bytes) -> bytes:
    return _varint(number << 3 | 2) + _varint(len(value)) + value


def pb_decode(data: bytes) -> dict[int, object]:
    """Field number -> last value (int, bytes or float); broken input raises ``ValueError``."""
    fields: dict[int, object] = {}
    pos = 0

    def read_varint() -> int:
        nonlocal pos
        value = shift = 0
        while True:
            if pos >= len(data) or shift > 63:
                raise ValueError("broken varint")
            byte = data[pos]
            pos += 1
            value |= (byte & 0x7F) << shift
            shift += 7
            if byte < 0x80:
                return value

    def take(n: int) -> bytes:
        nonlocal pos
        if n > len(data) - pos:
            raise ValueError("field longer than the message")
        chunk = data[pos:pos + n]
        pos += n
        return chunk

    while pos < len(data):
        tag = read_varint()
        kind = tag & 7
        if kind == 0:
            value: object = read_varint()
        elif kind == 1:
            value = int.from_bytes(take(8), "little")
        elif kind == 2:
            value = take(read_varint())
        elif kind == 5:
            value = struct.unpack("<f", take(4))[0]
        else:
            raise ValueError("unknown wire type")
        fields[tag >> 3] = value
    return fields


def _text(value: object) -> str:
    return value.decode("utf-8", errors="replace") if isinstance(value, bytes) else ""


# -- HTTP ----------------------------------------------------------------------

@dataclass
class HttpReply:
    status: int
    headers: dict[str, str]
    cookies: list[str] = field(repr=False)
    body: bytes = field(repr=False)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):  # noqa: D102 - a token must never travel on
        return None


def _http_post(url: str, form: dict[str, str], headers: dict[str, str], timeout: float = 20.0) -> HttpReply:
    req = urllib.request.Request(url, data=urllib.parse.urlencode(form).encode("ascii"),
                                 headers={"User-Agent": USER_AGENT, **headers})
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=timeout) as resp:
            return HttpReply(resp.status, {k.lower(): v for k, v in resp.headers.items()},
                             resp.headers.get_all("Set-Cookie") or [], resp.read(MAX_RESPONSE_BYTES))
    except urllib.error.HTTPError as exc:
        with exc:
            raise QrLoginError(ERR_RATE_LIMITED if exc.code == 429 else
                               ERR_NETWORK if exc.code >= 500 else ERR_PROTOCOL) from None
    except (OSError, ValueError) as exc:  # URLError, TimeoutError, ssl … are OSErrors
        dlog_debug("login", f"phone login: request failed ({exc.__class__.__name__})")
        raise QrLoginError(ERR_NETWORK) from None


PostFn = Callable[[str, dict, dict], HttpReply]


def _error_for(eresult: int) -> QrLoginError:
    return QrLoginError(_ERESULT_CODES.get(eresult, ERR_PROTOCOL), eresult)


def _call_api(post: PostFn, method: str, message: bytes) -> dict[int, object]:
    reply = post(API_URL.format(method=method),
                 {"input_protobuf_encoded": base64.b64encode(message).decode("ascii")},
                 {"Origin": STORE_ORIGIN, "Referer": STORE_ORIGIN + "/"})
    eresult = reply.headers.get("x-eresult", "1")
    if eresult != "1":
        raise _error_for(int(eresult) if eresult.isdigit() else 0)
    try:
        return pb_decode(reply.body)
    except ValueError:
        raise QrLoginError(ERR_PROTOCOL) from None


# -- small helpers the UI uses too -----------------------------------------------

def default_device_name() -> str:
    host = re.sub(r"\s+", " ", platform.node() or "").strip()
    return f"Steam Idle Automation ({host})" if host else "Steam Idle Automation"


def device_name(custom: str = "") -> str:
    """The name the phone and Steam's list of authorized devices show for this login."""
    clean = re.sub(r"[\x00-\x1f\x7f]+", " ", str(custom or "")).strip()
    return (clean or default_device_name())[:DEVICE_NAME_MAX].strip()


def clamp_timeout(value: object) -> int:
    try:
        return max(TIMEOUT_MINUTES_MIN, min(int(float(str(value))), TIMEOUT_MINUTES_MAX))
    except (TypeError, ValueError, OverflowError):
        return TIMEOUT_MINUTES_DEFAULT


def token_claims(token: str) -> dict:
    """The readable part of a Steam token (``{}`` when it is none). Not a signature check."""
    parts = str(token or "").split(".")
    if len(parts) != 3:
        return {}
    try:
        data = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
    except (ValueError, binascii.Error):
        return {}
    return data if isinstance(data, dict) else {}


def token_steamid(token: str) -> int:
    sub = str(token_claims(token).get("sub", ""))
    return int(sub) if re.fullmatch(r"7656\d{13}", sub) else 0


def token_expires(token: str) -> float:
    """Unix time the token ends, 0 when unknown."""
    exp = token_claims(token).get("exp", 0)
    return float(exp) if isinstance(exp, (int, float)) and not isinstance(exp, bool) else 0.0


def cookie_steamid(steam_login_secure: str) -> int:
    m = re.match(r"(7656\d{13})(?:%7C%7C|\|\|)", str(steam_login_secure or ""), re.I)
    return int(m.group(1)) if m else 0


def token_fits_cookie(token: str, steam_login_secure: str) -> bool:
    """False when both name an account and the accounts differ (never renew into another one)."""
    a, b = token_steamid(token), cookie_steamid(steam_login_secure)
    return not (a and b and a != b)


def other_account(steamid: int, configured: str) -> bool:
    """True when Settings name a SteamID64 and somebody else approved the code."""
    text = str(configured or "").strip()
    return bool(steamid and re.fullmatch(r"7656\d{13}", text) and int(text) != steamid)


# -- the login --------------------------------------------------------------------

class QrAuthSession:
    """One running QR login: :meth:`begin`, then :meth:`poll` until a token arrives."""

    def __init__(self, name: str, post: Optional[PostFn] = None) -> None:
        self.name = device_name(name)
        self.url = ""
        self.interval = 5.0
        self.scanned = False
        self._post = post or _http_post
        self._client_id = 0
        self._request_id = b""

    def begin(self) -> str:
        details = pb_bytes(1, self.name.encode("utf-8")) + pb_uint(2, PLATFORM_WEB_BROWSER)
        message = (pb_bytes(1, self.name.encode("utf-8")) + pb_uint(2, PLATFORM_WEB_BROWSER)
                   + pb_bytes(3, details) + pb_bytes(4, WEBSITE_ID.encode("ascii")))
        reply = _call_api(self._post, "BeginAuthSessionViaQR", message)
        client, request = reply.get(1), reply.get(3)
        if not isinstance(client, int) or not isinstance(request, bytes) or not client or not request:
            raise QrLoginError(ERR_PROTOCOL)
        self._client_id, self._request_id = client, request
        interval = reply.get(4)
        if isinstance(interval, float) and 1.0 <= interval <= 30.0:
            self.interval = interval
        self._set_url(_text(reply.get(2)))
        return self.url

    def _set_url(self, url: str) -> None:
        if not _CHALLENGE_RE.match(url):
            raise QrLoginError(ERR_PROTOCOL)  # never draw a code that leads anywhere else
        self.url = url

    def poll(self) -> str:
        """The refresh token once approved, else ``""``. Updates :attr:`url` and :attr:`scanned`."""
        reply = _call_api(self._post, "PollAuthSessionStatus",
                          pb_uint(1, self._client_id) + pb_bytes(2, self._request_id))
        new_client = reply.get(1)
        if isinstance(new_client, int) and new_client:
            self._client_id = new_client
        if reply.get(2):
            self._set_url(_text(reply.get(2)))
        self.scanned = self.scanned or bool(reply.get(5))
        return _text(reply.get(3))


def _cookie_value(cookies: list[str], name: str) -> str:
    for line in cookies:
        first = line.split(";", 1)[0]
        key, _, value = first.partition("=")
        if key.strip() == name:
            return value.strip()
    return ""


def _transfer(post: PostFn, entry: object, host: str, steamid: int, headers: dict) -> str:
    """Hands the login over to one of Steam's sites; ``""`` when the entry is for another one."""
    url = entry.get("url") if isinstance(entry, dict) else None
    params = entry.get("params") if isinstance(entry, dict) else None
    if not isinstance(url, str) or not isinstance(params, dict):
        return ""
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return ""
    if parts.scheme != "https" or parts.netloc != host:
        return ""
    done = post(url, {"steamID": str(steamid), **{str(k): str(v) for k, v in params.items()}}, headers)
    login = _cookie_value(done.cookies, "steamLoginSecure")
    if cookie_steamid(login) != steamid:
        raise QrLoginError(ERR_PROTOCOL)
    return login


@dataclass
class Cookies:
    sessionid: str = field(repr=False)
    store: str = field(repr=False)
    community: str = field(repr=False)     # "" when Steam's community did not answer
    refresh_token: str = field(repr=False)  # a newer one if Steam sent it


def cookies_from_refresh_token(token: str, post: Optional[PostFn] = None) -> Cookies:
    post = post or _http_post
    steamid = token_steamid(token)
    if not steamid:
        raise QrLoginError(ERR_PROTOCOL)
    sessionid = secrets.token_hex(12)
    headers = {"Origin": STORE_ORIGIN, "Referer": STORE_ORIGIN + "/"}
    reply = post(FINALIZE_URL, {"nonce": token, "sessionid": sessionid,
                                "redir": STORE_ORIGIN + "/login/?redir="}, headers)
    try:
        data = json.loads(reply.body)
    except ValueError:
        raise QrLoginError(ERR_PROTOCOL) from None
    if not isinstance(data, dict):
        raise QrLoginError(ERR_PROTOCOL)
    if data.get("error"):
        raise _error_for(data["error"] if isinstance(data["error"], int) else 0)
    transfers = data.get("transfer_info")
    transfers = transfers if isinstance(transfers, list) else []
    store = next(filter(None, (_transfer(post, e, STORE_HOST, steamid, headers) for e in transfers)), "")
    if not store:
        raise QrLoginError(ERR_PROTOCOL)
    try:
        community = next(filter(None, (_transfer(post, e, COMMUNITY_HOST, steamid, headers) for e in transfers)), "")
    except QrLoginError as exc:         # badges and market can wait, the store login is what counts
        dlog_debug("login", f"phone login: no community cookie ({exc.code})")
        community = ""
    newer = urllib.parse.unquote(_cookie_value(reply.cookies, "steamRefresh_steam")).rpartition("||")[2]
    if token_steamid(newer) != steamid or token_expires(newer) <= token_expires(token):
        newer = token
    return Cookies(sessionid, store, community, newer)


def _finish(token: str, post: Optional[PostFn], verify_fn) -> QrLoginResult:
    got = cookies_from_refresh_token(token, post)
    session = SteamWebSession(got.sessionid, got.store)
    ok, info = verify_fn(session)
    if not ok:
        raise QrLoginError(ERR_VERIFY)
    return QrLoginResult(ok=True, sessionid=session.current_sessionid() or got.sessionid, steam_login_secure=got.store,
                         community_secure=got.community, account_name=info, refresh_token=got.refresh_token,
                         steamid=token_steamid(token))


def _failed(code: str) -> QrLoginResult:
    return QrLoginResult(ok=False, reason=code, cancelled=code == ERR_CANCELLED)


def _finish_with_retries(token: str, post: Optional[PostFn], verify_fn, stop: threading.Event,
                         tries: int = 3) -> QrLoginResult:
    """A hiccup after the approval must not cost the user a second scan."""
    for attempt in range(1, tries + 1):
        try:
            return _finish(token, post, verify_fn)
        except QrLoginError as exc:
            if exc.code not in (ERR_NETWORK, ERR_VERIFY) or attempt == tries or stop.wait(2.0):
                raise
    raise QrLoginError(ERR_NETWORK)


def run_qr_login(
    name: str = "",
    *,
    timeout_minutes: object = TIMEOUT_MINUTES_DEFAULT,
    stop_event: Optional[threading.Event] = None,
    on_event: Optional[Callable[[QrEvent], None]] = None,
    post: Optional[PostFn] = None,
    verify_fn: Callable[[SteamWebSession], tuple[bool, str]] = verify_session,
    clock: Callable[[], float] = time.monotonic,
    steam_id: Callable[[], str] = lambda: "",
) -> QrLoginResult:
    """Run one login from QR code to verified cookies (blocking; call it in a thread).

    ``steam_id`` = the SteamID64 of the settings, asked at the end: nobody else's login is taken.
    """
    stop = stop_event or threading.Event()
    notify = on_event or (lambda _event: None)
    deadline = clock() + clamp_timeout(timeout_minutes) * 60
    session = QrAuthSession(name, post)
    dlog_info("login", "phone login started – waiting for the Steam mobile app")
    try:
        drawn = session.begin()
        notify(QrEvent(PHASE_CODE, drawn))
        scanned = offline = False
        misses = 0
        while True:
            if stop.wait(session.interval):
                raise QrLoginError(ERR_CANCELLED)
            if clock() >= deadline:
                raise QrLoginError(ERR_TIMEOUT)
            try:
                token = session.poll()
            except QrLoginError as exc:
                misses += 1
                if exc.code != ERR_NETWORK or misses >= _NETWORK_TRIES:
                    raise
                if not offline:
                    offline = True
                    notify(QrEvent(PHASE_OFFLINE))
                continue
            misses = 0
            if stop.is_set():
                raise QrLoginError(ERR_CANCELLED)
            if token:
                if other_account(token_steamid(token), steam_id()):
                    raise QrLoginError(ERR_ACCOUNT)
                notify(QrEvent(PHASE_FINISHING))
                result = _finish_with_retries(token, post, verify_fn, stop)
                dlog_info("login", "phone login approved and verified")
                return result
            if session.url != drawn or (offline and not session.scanned):
                drawn = session.url
                notify(QrEvent(PHASE_CODE, drawn))
            if session.scanned and (offline or not scanned):
                scanned = True
                notify(QrEvent(PHASE_SCANNED))
            offline = False
    except QrLoginError as exc:
        (dlog_info if exc.code in (ERR_CANCELLED, ERR_TIMEOUT) else dlog_warn)("login", f"phone login ended: {exc}")
        return _failed(exc.code)


def renew_with_refresh_token(
    token: str,
    *,
    post: Optional[PostFn] = None,
    verify_fn: Callable[[SteamWebSession], tuple[bool, str]] = verify_session,
    now: Callable[[], float] = time.time,
) -> QrLoginResult:
    """Fresh 24-hour cookies without the phone. ``denied``/``expired`` = the token is dead."""
    if not token_steamid(token):
        return _failed(ERR_DENIED)
    ends = token_expires(token)
    if ends and ends <= now():
        dlog_info("login", "phone login: the saved login has run out")
        return _failed(ERR_EXPIRED)
    try:
        result = _finish(token, post, verify_fn)
    except QrLoginError as exc:
        dlog_warn("login", f"phone login: silent renewal failed: {exc}")
        return _failed(exc.code)
    dlog_info("login", "phone login: cookies renewed silently")
    return result


# -- the saved login ---------------------------------------------------------------

def _token_file(profile_dir: Path) -> str:
    return safe_store.inside(profile_dir, TOKEN_FILE)


def save_token(profile_dir: Path, token: str) -> bool:
    """Only ever sealed; without the master key nothing is written and the phone is asked again later."""
    sealed = secret_box.seal(token)
    if not token or not sealed.startswith(secret_box.PREFIX):
        dlog_info("login", "phone login: not kept, the key for secrets is missing")
        return False
    try:
        file = _token_file(profile_dir)
        os.makedirs(os.path.dirname(file), exist_ok=True)
        # No backup copy: a second file would keep a login that was meant to go away.
        safe_store.atomic_write_json(Path(file), {"token": sealed}, keep_backup=False)
    except OSError as exc:
        dlog_warn("login", f"phone login: could not be kept ({exc.__class__.__name__})")
        return False
    return True


def load_token(profile_dir: Path) -> str:
    try:
        file = _token_file(profile_dir)
    except OSError:
        return ""
    data = safe_store.read_json(Path(file), default={}, expect=dict)
    sealed = data.get("token")
    if not isinstance(sealed, str) or not sealed.startswith(secret_box.PREFIX):
        return ""
    return secret_box.open_value(sealed)[0]


def drop_token(profile_dir: Path) -> None:
    try:
        file = _token_file(profile_dir)
        if os.path.exists(file):
            os.unlink(file)
    except OSError as exc:
        dlog_warn("login", f"phone login: could not be removed ({exc.__class__.__name__})")


def drop_other_token(profile_dir: Path, steam_login_secure: str) -> None:
    """Somebody signed in by hand with another account: the kept login must not bring back the old one."""
    token = load_token(profile_dir)
    if token and not token_fits_cookie(token, steam_login_secure):
        drop_token(profile_dir)


def renew_saved(profile_dir: Path, steam_login_secure: str = "", **kwargs) -> Optional[QrLoginResult]:
    """Fresh cookies from the kept login; ``None`` = there is none for the account of that cookie."""
    token = load_token(profile_dir)
    if not token or not token_fits_cookie(token, steam_login_secure):
        return None
    result = renew_with_refresh_token(token, **kwargs)
    if result.ok and result.refresh_token != token:
        save_token(profile_dir, result.refresh_token)
    elif result.reason in (ERR_DENIED, ERR_EXPIRED):
        drop_token(profile_dir)
    return result
