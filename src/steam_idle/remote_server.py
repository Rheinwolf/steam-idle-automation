"""Phone remote: a tiny web server that serves the remote page and a JSON API.

The API is documented in ``docs/REMOTE_API.md``.

Security: every API call needs the 8-character pairing code (``Authorization:
Bearer <code>``) or, from v1.2.2, a one-time code made from the pairing secret
(``Authorization: SIA-OTP <8 digits>``, TOTP/RFC 6238, see ``remote_tls``). From v2.5.7 a phone app has a
secret of its own (``Authorization: SIA-PHONE <id> <8 digits>``) and rights of its own, see ``phones``; they are
checked here for every request. After ``max_failures`` wrong codes an address is locked out
for ``lockout_seconds``. With encryption on (the default) the server speaks
HTTPS with a certificate the PC made itself (``remote_tls``); the phone pins its
fingerprint from the QR code. Without it the server speaks plain HTTP.
"""
from __future__ import annotations

import hmac
import json
import re
import secrets
import select
import socket
import ssl
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Collection, NamedTuple, Optional, Protocol
from urllib.parse import parse_qs, quote, urlsplit

from . import hidden_games, ladder_list, log_feed, net_history, os_name, ping_history, remote_details, remote_live, remote_review, remote_settings, remote_tls, voice
from . import phones as ph

API_VERSION = 1
APP_NAME = "Desktop app"
# What a client (the web page today, a native app later) may rely on. Bump
# API_VERSION only for breaking changes; new features go into CAPABILITIES.
CAPABILITIES = (
    "status", "games", "log", "events", "live",
    "action:playtime_start", "action:playtime_stop", "action:achievements_start", "action:achievements_stop",
    "action:free_start", "action:free_stop", "action:library_reload", "action:set_playtime_slots",
    "action:game_toggle", "action:game_hide", "action:game_unhide", "otp", "discover",
    "push", "action:push_on", "action:push_off", "action:push_test",
    "game", "achievements", "details", "review",
    "steam_login", "action:steam_login_start", "action:steam_login_cancel",
    "relay",
    "events_wait", "action:notify_test", "action:notify_when",
    "pings", "net",
    "log_page", "log_live",
    "boom", "action:boom_arm", "action:boom_start", "action:boom_cancel", "action:boom_stop", "action:boom_seen",
    "ladder", "action:ladder_ask", "action:ladder_load",
    "action:inv_show", "action:inv_hide",
    "action:perfect_look", "action:perfect_again", "action:perfect_mute",
    "paid", "action:paid_look",
    "wishes", "action:wish_look", "action:wish_set",
    "saves", "action:saves_look", "action:saves_all", "action:saves_one",
    "level", "action:level_look", "action:level_prices", "action:level_stop",
    "shots", "action:shots_look", "action:shots_save",
    "room", "action:room_look", "action:room_keep",
    "diary", "action:diary_look",
    "trophies", "action:trophy_look", "action:trophy_stop",
    "pile", "action:pile_look", "action:pile_mark",
    "downloads", "action:down_look", "action:down_way",
    "gone", "action:gone_look", "action:gone_stop",
    "addons", "action:addon_look", "action:addon_stop",
    "launch", "action:launch_look",
    "players", "action:players_look", "action:players_stop",
    "cloud", "action:cloud_look", "action:cloud_save", "action:cloud_stop",
    "mods", "action:mods_look", "action:mods_save", "action:mods_stop",
    "jotter", "action:jot_set",
    "shops", "action:shops_look", "action:shops_stop",
    "companions", "action:comp_set",
    "steamcheck", "action:check_look", "action:check_stop",
    "voice", "action:stop_all",
    "cards", "action:cards_start", "action:cards_stop", "action:cards_load",
    "friends", "action:friends_load", "action:friends_stop",
    "friend_ach", "action:friend_ach_load", "action:friend_ach_stop",
    "night", "action:night_load", "action:night_stop", "action:night_save", "action:night_forget",
    "news", "buy",
    "sale", "action:sale_hold", "action:sale_go_on", "action:sale_stop", "action:sale_pace",
)
EVENT_POLL_SECONDS = 5.0
EVENT_WAIT_MAX = 300                    # seconds a phone may wait for news in one request (v2.3.7)
READ_POSTS = {"pings", "net", "phones", "news", "buy"}    # what a phone that may only look can post; the last three check for themselves
CHAT = "chat/"                          # so does the messenger (v2.5.8)
CHAT_MAX = 16384                        # bytes of one of its requests
ACTION_MAX = 12288                      # bytes of one action: a note of 2,000 letters has up to four each (v3.5.5)
EVENT_WAITERS = 48                      # requests that wait at the same time; one more is answered at once
EVENT_WAIT_STEP = 30.0
LOG_WAITERS = 16                        # phones that wait for the next line of the log (v2.7.4)
DEFAULT_PORT = 8765
DISCOVER_MAGIC = b"SIA-DISCOVER/1"
DISCOVER_MIN_BYTES = 64     # a request must be at least as big as the answer (no amplification)
DISCOVER_MAX_PER_SECOND = 5
MAX_TRACKED_ADDRESSES = 4096  # wrong-code bookkeeping is capped at this many addresses
TOKEN_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # no 0/O, 1/I/L
LISTS = ("playtime", "achievements", "free", "hidden")     # "hidden": v3.2.2


def _find_asset(name: str) -> Optional[Path]:
    """The page lives next to this module; the icon in ``assets/`` (source tree or PyInstaller bundle)."""
    import sys
    here = Path(__file__).resolve().parent
    candidates = [here / "remote_web" / name, here.parent.parent / "assets" / name]
    base = getattr(sys, "_MEIPASS", None)
    if base:
        candidates += [Path(base) / "steam_idle" / "remote_web" / name, Path(base) / "assets" / name]
    for c in candidates:
        if c.is_file():
            return c
    return None


def generate_token() -> str:
    return "".join(secrets.choice(TOKEN_ALPHABET) for _ in range(8))


def normalize_token(raw: str) -> str:
    """'abcd-efgh ' -> 'ABCDEFGH': the phone may type the code any way."""
    return re.sub(r"[^A-Z0-9]", "", (raw or "").upper())


def pretty_token(token: str) -> str:
    t = normalize_token(token)
    return f"{t[:4]}-{t[4:]}" if len(t) == 8 else t


def token_matches(given: str, expected: str) -> bool:
    exp = normalize_token(expected)
    if not exp:
        return False
    return hmac.compare_digest(normalize_token(given).encode(), exp.encode())


def address_kind(ip: str) -> str:
    """'home' (private LAN), 'tailscale' (100.64.0.0/10) or 'other'."""
    try:
        p = [int(x) for x in ip.split(".")]
    except ValueError:
        return "other"
    if len(p) != 4:
        return "other"
    if p[0] == 100 and 64 <= p[1] <= 127:
        return "tailscale"
    if p[0] == 192 and p[1] == 168 or p[0] == 10 or (p[0] == 172 and 16 <= p[1] <= 31):
        return "home"
    return "other"


_named: list[str] = []          # what the host name last stood for


def _look_up_name() -> None:
    try:
        ips = [str(info[4][0]) for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)]
    except OSError:
        ips = []
    _named[:] = dict.fromkeys(ips)


def local_addresses(patience: Optional[float] = None) -> list[tuple[str, str]]:
    """The PC's IPv4 addresses a phone can use as (ip, kind), home network first. ``patience``: a Mac can take five
    seconds to look up its own name; after so many seconds the answer from last time has to do."""
    if patience is None:
        _look_up_name()
    else:
        asking = threading.Thread(target=_look_up_name, name="own-addresses", daemon=True)
        asking.start()
        asking.join(patience)
    found = list(_named)
    # The address of the default route (works even when the host name resolves to 127.0.0.1).
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))  # TEST-NET, nothing is sent
            ip = s.getsockname()[0]
            if ip not in found:
                found.insert(0, ip)
    except OSError:
        pass
    order = {"home": 0, "tailscale": 1, "other": 2}
    out = [(ip, address_kind(ip)) for ip in found if not ip.startswith("127.") and not ip.startswith("169.254.")]
    out.sort(key=lambda x: order[x[1]])
    return out


def used_address(addresses: list[tuple[str, str]], wanted: str) -> int:
    """Index of the address for the QR code: the chosen one; while it is gone, one of the same kind,
    else the first. -1 = there is none."""
    kinds = [kind for _ip, kind in addresses]
    for i, (ip, _kind) in enumerate(addresses):
        if ip == wanted:
            return i
    if wanted and address_kind(wanted) in kinds:
        return kinds.index(address_kind(wanted))
    return 0 if addresses else -1


def remote_url(ip: str, port: int, token: str = "", fingerprint: str = "", secret: str = "") -> str:
    """Link for the QR code. With a certificate fingerprint it is ``https`` and carries
    the fingerprint (``fp``, base64url) and the pairing secret (``s``) for pinning."""
    scheme = "https" if fingerprint else "http"
    params = []
    if token:
        params.append(f"t={normalize_token(token)}")
    if fingerprint:
        params.append(f"fp={remote_tls.fingerprint_b64(fingerprint)}")
        if secret:
            params.append(f"s={quote(secret, safe='')}")  # own passwords may hold & = # …
    return f"{scheme}://{ip}:{port}/" + ("?" + "&".join(params) if params else "")


def page(rows: list[dict], offset: int, limit: int) -> dict:
    total = len(rows)
    start = min(max(0, offset), total)
    return {"total": total, "offset": start, "items": rows[start:start + limit]}


def pause_reason(mode: str, *, own_play: bool, other: Collection[str], schedule: Collection[str],
                 steam_down: bool = False, cards: Collection[str] = (), downloads: bool = False) -> str:
    """``paused`` of a mode in the status (v1.9.2): why its games wait, "" when they do not."""
    if steam_down:
        return "steam"
    if own_play:
        return "own_play"
    if mode in other:
        return "other_device"
    if mode in schedule:
        return "schedule"
    if downloads:
        return "downloads"
    return "cards" if mode in cards else ""


def app_label() -> str:
    """The name for the status answer. Phone apps up to v2.4.0 show it as it is (they only turn "python"
    into "Python/Tkinter"), newer ones make their own from ``os``. The ping keeps "python": programs look for it."""
    system = os_name.os_name()
    return f"{APP_NAME} ({system})" if system else APP_NAME


def ping_info(app_kind: str, version: str, tls: bool = False, phones: bool = False, chat: bool = False, settings: bool = False) -> dict:
    """Unauthenticated hello: lets a client recognise the PC before pairing.
    ``time`` lets a phone correct its clock for the one-time codes."""
    caps = list(CAPABILITIES) + (["tls"] if tls else []) + (["phones"] if tls and phones else []) \
        + (["chat"] if tls and phones and chat else []) + (["settings"] if tls and settings else [])
    return {"app": app_kind, "version": version, "api": API_VERSION, "name": socket.gethostname(),
            "tls": tls, "capabilities": caps, "time": int(time.time())}


def discover_answer(request: bytes, port: int, pair_secret: str, tls: bool,
                    secrets_: Collection[str] = ()) -> Optional[bytes]:
    """Answer to a UDP broadcast of the phone app looking for its PC at a new address.
    Only the port and a secret-derived ID (``remote_tls.pc_id``) – no name, no code.
    v2.5.7: a phone with a secret of its own (one of ``secrets_``) names the ID it is looking for."""
    if not pair_secret or len(request) < DISCOVER_MIN_BYTES or not request.startswith(DISCOVER_MAGIC):
        return None
    wanted = re.match(rb" ([0-9a-f]{16})(?![0-9a-f])", request[len(DISCOVER_MAGIC):])
    ids = {remote_tls.pc_id(secret) for secret in secrets_} if wanted else set()
    mine = wanted[1].decode() if wanted and wanted[1].decode() in ids else remote_tls.pc_id(pair_secret)
    body = json.dumps({"sia": 1, "port": int(port), "id": mine, "tls": bool(tls)},
                      separators=(",", ":")).encode("ascii")
    return body if len(body) <= len(request) else None


class DiscoveryResponder:
    """Listens for the phone's broadcast on UDP ``port`` (the same number as the web server)."""

    def __init__(self, server: "RemoteServer") -> None:
        self.server = server
        self._sock: Optional[socket.socket] = None
        self._stop = threading.Event()
        self._thread: Optional[threading.Thread] = None

    def start(self, port: int, host: str = "0.0.0.0") -> bool:
        self.stop()
        sock = None
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            if sys.platform == "win32" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            sock.bind((host, port))
            sock.settimeout(1.0)
        except OSError:
            if sock is not None:
                sock.close()
            return False  # the phone then simply cannot find a moved PC by itself
        self._sock = sock
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._loop, args=(sock, self._stop), name="remote-discover",
                                        daemon=True)
        self._thread.start()
        return True

    def _loop(self, sock: socket.socket, stop: threading.Event) -> None:
        window, count = 0, 0
        while not stop.is_set():
            try:
                data, addr = sock.recvfrom(512)
            except socket.timeout:
                continue
            except OSError:
                if stop.is_set():
                    return
                continue
            now = int(time.monotonic())
            if now != window:
                window, count = now, 0
            count += 1
            if count > DISCOVER_MAX_PER_SECOND:
                continue
            srv = self.server
            answer = discover_answer(data, srv.port, srv.pair_secret, srv.encrypted,
                                     [k.secret for k in srv.phones.keys()] if srv.phones else ())
            if answer is not None:
                try:
                    sock.sendto(answer, addr)
                except OSError:
                    pass

    def stop(self) -> None:
        self._stop.set()
        sock, self._sock = self._sock, None
        if sock is not None:
            try:
                sock.close()
            except OSError:
                pass
        self._thread = None


def manifest() -> dict:
    return {
        "name": "Steam Idle Remote",
        "short_name": "Steam Idle",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0e141b",
        "theme_color": "#0e141b",
        "icons": [{"src": "/icon.png", "sizes": "256x256", "type": "image/png"}],
    }


class EventFeed:
    """Turns successive status snapshots into events (run started/finished/stopped,
    game finished, packages added). Clients fetch them with ``GET /api/v1/events?since=N``
    and can show them as notifications. Kinds and fields are language-neutral."""

    MODES = ("playtime", "achievements", "free")

    def __init__(self, maxlen: int = 500) -> None:
        self.maxlen = maxlen
        self.events: list[dict] = []
        self.seq = 0
        self._last: Optional[dict] = None
        self._lock = threading.Condition()
        self._round, self._waiting = 0, 0

    def emit(self, kind: str, to: Optional[Collection[str]] = None, **data: Any) -> dict:
        """``to`` = ids of the phones this is for (``phones``), None = everybody."""
        if to is not None:
            data["to"] = sorted(to)
        with self._lock:
            self.seq += 1
            ev = {"seq": self.seq, "time": int(time.time()), "kind": kind, **data}
            self.events.append(ev)
            if len(self.events) > self.maxlen:
                del self.events[: len(self.events) - self.maxlen]
            self._lock.notify_all()
            return ev

    def wait(self, seq: int, seconds: float, still_here: Callable[[], None] = lambda: None) -> bool:
        """Until there is something else than ``seq``, at most ``seconds``. False = did not wait, too many do already.
        ``still_here`` is called every now and then meanwhile."""
        end = time.monotonic() + seconds
        with self._lock:
            if self._waiting >= EVENT_WAITERS:
                return False
            self._waiting += 1
            begun = self._round
            try:
                while self.seq == seq and self._round == begun:
                    left = end - time.monotonic()
                    if left <= 0:
                        break
                    self._lock.wait(min(left, EVENT_WAIT_STEP))
                    still_here()
            finally:
                self._waiting -= 1
        return True

    def release(self) -> None:
        """Everybody who waits gets an answer now."""
        with self._lock:
            self._round += 1
            self._lock.notify_all()

    def newer(self, seq: int) -> list[dict]:
        with self._lock:
            return [e for e in self.events if e["seq"] > seq]

    def since(self, seq: int, phone: str = "") -> dict:
        """What ``phone`` gets to see; news for other phones are left out."""
        with self._lock:
            return {"seq": self.seq, "events": [{k: v for k, v in e.items() if k != "to"} for e in self.events
                                                if e["seq"] > seq and ("to" not in e or phone in e["to"])]}

    def observe(self, status: dict) -> list[dict]:
        """Compares with the previous snapshot and records what changed."""
        out: list[dict] = []
        prev = self._last
        self._last = status
        if prev is None:
            return out
        for mode in self.MODES:
            was = bool((prev.get(mode) or {}).get("running"))
            now = bool((status.get(mode) or {}).get("running"))
            if now and not was:
                out.append(self.emit(f"{mode}_started"))
            elif was and not now:
                left = (status.get(mode) or {}).get("open_games" if mode == "achievements" else "open", 1)
                if mode == "free":
                    left = (status.get(mode) or {}).get("waiting", 1)
                out.append(self.emit(f"{mode}_finished" if not left else f"{mode}_stopped"))
            if mode != "free":
                was_sb = bool((prev.get(mode) or {}).get("standby"))
                now_sb = bool((status.get(mode) or {}).get("standby"))
                if now_sb and not was_sb:
                    out.append(self.emit(f"{mode}_standby"))
        before = {(g.get("mode"), g.get("appid")): g for g in prev.get("active") or []}
        after = {(g.get("mode"), g.get("appid")) for g in status.get("active") or []}
        for key, g in before.items():
            if key not in after and key[0] == "playtime" and float(g.get("progress") or 0) >= 0.98:
                out.append(self.emit("game_finished", appid=g.get("appid"), name=g.get("name"), mode=key[0]))
        c0 = int((prev.get("free") or {}).get("claimed_session") or 0)
        c1 = int((status.get("free") or {}).get("claimed_session") or 0)
        if c1 > c0:
            out.append(self.emit("free_claimed", count=c1 - c0, total=c1))
        return out


class RemoteBridge(Protocol):
    def remote_status(self) -> dict: ...
    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict: ...
    def remote_log(self, n: int) -> list[str]: ...
    def remote_action(self, action: str, body: dict) -> dict: ...


class Checked(NamedTuple):
    """``status`` 200 = ok, 401 = wrong code, 429 = locked out."""
    status: int
    who: ph.Who = ph.Who("", ph.READ)
    signed_out: bool = False


def _may_compare(server: Any, who: ph.Who, answers: str, allowed: str) -> bool:
    return server.encrypted and hasattr(server.bridge, answers) and allowed != "off" and ph.may(who.role, ph.READ if allowed == "all" else allowed)


class RemoteServer:
    """Runs the HTTP server in a background thread. ``bridge`` methods are called
    from that thread: the Tk app wraps them so they run on the UI thread."""

    def __init__(self, bridge: RemoteBridge, *, version: str, app_kind: str = "python",
                 max_failures: int = 10, lockout_seconds: float = 60.0,
                 phones: Optional[ph.Phones] = None, tr: Optional[Callable[..., str]] = None,
                 feed: Optional[EventFeed] = None) -> None:
        self.bridge = bridge
        self.phones = phones            # None = only the shared code, which may do everything but manage phones
        self.tr = tr
        self.version = version
        self.app_kind = app_kind
        self.max_failures = max_failures
        self.lockout_seconds = lockout_seconds
        self.token = ""
        self._httpd: Optional[ThreadingHTTPServer] = None
        self._thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._failures: dict[str, int] = {}
        self._locked_until: dict[str, float] = {}
        self.feed = feed or EventFeed()
        self.live_waiters = threading.BoundedSemaphore(remote_live.WAITERS)
        self.live_turn: dict[tuple[str, str], object] = {}      # the newest question of a phone for a page; the one before it ends
        self.road_pace = remote_live.PACE       # the way through the mailbox has a daily limit, ``remote_relay`` says how fast it may be
        self.log_waiters = threading.BoundedSemaphore(LOG_WAITERS)
        self._watch_stop = threading.Event()
        self._watch_thread: Optional[threading.Thread] = None
        self.tls: Optional[remote_tls.CertInfo] = None
        self.pair_secret = ""
        self._ssl: Optional[ssl.SSLContext] = None
        self.discovery = DiscoveryResponder(self)
        self.seen: dict[str, float] = {}        # kind of address -> when a phone with the right code asked last

    @property
    def running(self) -> bool:
        return self._httpd is not None

    @property
    def port(self) -> int:
        return self._httpd.server_address[1] if self._httpd else 0

    def start(self, port: int, token: str, host: str = "0.0.0.0",
              tls: Optional[remote_tls.CertInfo] = None, pair_secret: str = "") -> None:
        """Starts listening (restarts when running). Raises OSError when the port is taken,
        ``ssl.SSLError`` when the certificate files cannot be used."""
        self.stop()
        self.token = token
        self.pair_secret = pair_secret
        self._failures.clear()
        self._locked_until.clear()
        self.tls = tls
        self._ssl = None
        if tls is not None:
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.minimum_version = ssl.TLSVersion.TLSv1_2
            ctx.load_cert_chain(str(tls.cert_file), str(tls.key_file))
            self._ssl = ctx
        handler = _make_handler(self)
        httpd = _RemoteHTTPServer((host, port), handler)
        httpd.ssl_context = self._ssl
        httpd.daemon_threads = True
        self._httpd = httpd
        self._thread = threading.Thread(target=httpd.serve_forever, name="remote-server", daemon=True)
        self._thread.start()
        self._watch_stop = threading.Event()
        self._watch_thread = threading.Thread(target=self._watch, args=(self._watch_stop,),
                                              name="remote-events", daemon=True)
        self._watch_thread.start()
        self.discovery.start(self.port, host)

    @property
    def encrypted(self) -> bool:
        return self._ssl is not None

    def reload_tls(self, tls: remote_tls.CertInfo) -> None:
        """Switches to a renewed certificate; new connections use it right away."""
        if self._ssl is not None:
            self._ssl.load_cert_chain(str(tls.cert_file), str(tls.key_file))
            self.tls = tls

    def _watch(self, stop: threading.Event) -> None:
        """Feeds the event list from a status snapshot every few seconds."""
        last_logged = 0.0
        while not stop.wait(EVENT_POLL_SECONDS):
            try:
                self.feed.observe(self.bridge.remote_status())
            except Exception as exc:  # noqa: BLE001 - next tick tries again (e.g. UI busy)
                if time.monotonic() - last_logged > 60:
                    last_logged = time.monotonic()
                    try:
                        from .debug_log import dlog_debug
                        dlog_debug("remote", f"event feed status failed: {exc.__class__.__name__}")
                    except Exception:  # noqa: BLE001
                        pass

    def stop(self) -> None:
        self._watch_stop.set()
        self.feed.release()
        self.discovery.stop()
        httpd, self._httpd = self._httpd, None
        if httpd is not None:
            httpd.shutdown()
            httpd.server_close()
        self._thread = None

    def renew(self, token: str, pair_secret: str) -> None:
        """A new shared code while the server runs. Whoever waits for news has to show who they are again."""
        self.token, self.pair_secret = token, pair_secret
        self.feed.release()

    def note_phone(self, ip: str, ident: str = "", way: str = "") -> None:
        """Letters from the road come from this PC itself; the letter box counts those."""
        local = ip.startswith("127.")
        if not local:
            self.seen[address_kind(ip)] = time.time()
        if self.phones is not None and (way or not local):
            self.phones.touch(ident, way if local else address_kind(ip))

    def say(self, key: str, plain: str) -> str:
        """The answer in the language of the PC."""
        return self.tr(key) if self.tr is not None else plain

    def chat_on(self) -> bool:
        """v2.5.8: the messenger. Only over the encrypted line and for phones with a key of their own."""
        on = getattr(self.bridge, "remote_chat_on", None)
        return bool(self.encrypted and self.phones is not None and on is not None and on())

    # -- rights (v2.5.7) --------------------------------------------------------
    def _option(self, key: str) -> bool:
        return self.phones is None or bool(self.phones.options()[key])

    def may_login(self, who: ph.Who) -> bool:
        return ph.may(who.role, ph.CONTROL if self._option("remote_control_login") else ph.ADMIN)

    def may_set(self, who: ph.Who) -> bool:
        return ph.may(who.role, ph.CONTROL if self._option("remote_control_settings") else ph.ADMIN)

    def may_log(self, who: ph.Who) -> bool:
        return ph.may(who.role, ph.CONTROL) or self._option("remote_read_log")

    def may_friends(self, who: ph.Who) -> bool:
        """v3.2.1: names and hours of other people, so never over an open line and only for whom the PC allows it."""
        allowed = self.phones.options()["remote_friends"] if self.phones is not None else "all"
        return _may_compare(self, who, "remote_friends", allowed)

    def may_friend_ach(self, who: ph.Who) -> bool:
        """v3.2.6: the same for their achievements, with a choice of its own."""
        opts = self.phones.options() if self.phones is not None else {}
        allowed = opts.get("remote_friend_achievements", "same")
        return _may_compare(self, who, "remote_friend_ach", opts.get("remote_friends", "all") if allowed == "same" else allowed)

    def may_night(self, who: ph.Who) -> bool:
        """v3.6.7: which games the friends have, for a game night."""
        opts = self.phones.options() if self.phones is not None else {}
        allowed = opts.get("remote_night", "same")
        return _may_compare(self, who, "remote_night", opts.get("remote_friends", "all") if allowed == "same" else allowed)

    def may_paid(self, who: ph.Who) -> bool:
        """v3.3.0: what the games have cost."""
        return _may_compare(self, who, "remote_paid", self.phones.options().get("remote_paid", ph.PAID) if self.phones is not None else ph.PAID)

    def may_wishes(self, who: ph.Who) -> bool:
        """v3.3.3: the wishlist with its prices."""
        return _may_compare(self, who, "remote_wishes", self.phones.options().get("remote_wishes", "all") if self.phones is not None else "all")

    def may_level(self, who: ph.Who) -> bool:
        """v3.3.5: the Steam level and the way to the next one."""
        return _may_compare(self, who, "remote_level", self.phones.options().get("remote_level", "all") if self.phones is not None else "all")

    def may_check(self, who: ph.Who) -> bool:
        """v3.3.7: whether Steam still answers as expected."""
        return _may_compare(self, who, "remote_steam_check", self.phones.options().get("remote_steam_check", "all") if self.phones is not None else "all")

    def may_shots(self, who: ph.Who) -> bool:
        """v3.3.8: which games have screenshots."""
        return _may_compare(self, who, "remote_shots", self.phones.options().get("remote_shots", "all") if self.phones is not None else "all")

    def may_shot_pics(self, who: ph.Who) -> bool:
        """v3.3.8: … and small pictures of them, a switch of its own that is off until somebody wants it."""
        return self.may_shots(who) and _may_compare(self, who, "remote_shots", self.phones.options().get("remote_shot_pics", "off") if self.phones is not None else "off")

    def may_room(self, who: ph.Who) -> bool:
        """v3.4.0: how full the drives are and what is installed there."""
        return _may_compare(self, who, "remote_room", self.phones.options().get("remote_room", "all") if self.phones is not None else "all")

    def may_diary(self, who: ph.Who) -> bool:
        """v3.4.1: what the person really played, and when."""
        return _may_compare(self, who, "remote_diary", self.phones.options().get("remote_diary", "all") if self.phones is not None else "all")

    def may_trophies(self, who: ph.Who) -> bool:
        """v3.4.3: the rarest achievements."""
        return _may_compare(self, who, "remote_trophies", self.phones.options().get("remote_trophies", "all") if self.phones is not None else "all")

    def may_gone(self, who: ph.Who) -> bool:
        """v3.4.7: which games can no longer be bought."""
        return _may_compare(self, who, "remote_gone", self.phones.options().get("remote_gone", "all") if self.phones is not None else "all")

    def may_players(self, who: ph.Who) -> bool:
        """v3.5.2: how many people are playing the own games."""
        return _may_compare(self, who, "remote_players", self.phones.options().get("remote_players", "all") if self.phones is not None else "all")

    def may_jotter(self, who: ph.Who) -> bool:
        """v3.5.5: the own notes about the games."""
        return _may_compare(self, who, "remote_jotter", self.phones.options().get("remote_jotter", "control") if self.phones is not None else "control")

    def may_companions(self, who: ph.Who) -> bool:
        """v3.5.8: the programs that start with the games."""
        return _may_compare(self, who, "remote_companions", self.phones.options().get("remote_companions", "control") if self.phones is not None else "control")

    def may_shops(self, who: ph.Who) -> bool:
        """v3.5.6: the games from other shops."""
        return _may_compare(self, who, "remote_shops", self.phones.options().get("remote_shops", "all") if self.phones is not None else "all")

    def may_addons(self, who: ph.Who) -> bool:
        """v3.4.9: which DLCs the own games are missing."""
        return _may_compare(self, who, "remote_addons", self.phones.options().get("remote_addons", "all") if self.phones is not None else "all")

    def may_launch(self, who: ph.Who) -> bool:
        """v3.5.0: Steam's launch options, only to read."""
        return _may_compare(self, who, "remote_launch", self.phones.options().get("remote_launch", "control") if self.phones is not None else "control")

    def may_cloud(self, who: ph.Who) -> bool:
        """v3.5.3: which games have files in the Steam Cloud."""
        return _may_compare(self, who, "remote_cloud", self.phones.options().get("remote_cloud", "all") if self.phones is not None else "all")

    def may_mods(self, who: ph.Who) -> bool:
        """v3.5.9: the mods from the Workshop."""
        return _may_compare(self, who, "remote_mods", self.phones.options().get("remote_mods", "all") if self.phones is not None else "all")

    def may_pile(self, who: ph.Who) -> bool:
        """v3.4.4: which games were never played or never finished."""
        return _may_compare(self, who, "remote_pile", self.phones.options().get("remote_pile", "all") if self.phones is not None else "all")

    def may_downloads(self, who: ph.Who) -> bool:
        """v3.4.6: what Steam is downloading on this PC."""
        return _may_compare(self, who, "remote_downloads", self.phones.options().get("remote_downloads", "all") if self.phones is not None else "all")

    def may_saves(self, who: ph.Who) -> bool:
        """v3.3.4: which games have savegame backups."""
        return _may_compare(self, who, "remote_saves", self.phones.options().get("remote_saves", "all") if self.phones is not None else "all")

    def me(self, who: ph.Who) -> dict:
        """What this phone may do, so the app can show only that. ``road`` changes with its key to the mailbox."""
        road = getattr(self.bridge, "remote_road", None)
        return {"id": who.id, "name": who.name, "role": who.role, "login": self.may_login(who), "log": self.may_log(who),
                "settings": self.may_set(who), "friends": self.may_friends(who),
                "friend_ach": self.may_friend_ach(who), "night": self.may_night(who), "paid": self.may_paid(who), "wishes": self.may_wishes(who), "saves": self.may_saves(who), "level": self.may_level(who), "steam_check": self.may_check(who),
                "shots": self.may_shots(who), "shot_pics": self.may_shot_pics(who), "room": self.may_room(who), "diary": self.may_diary(who), "trophies": self.may_trophies(who), "pile": self.may_pile(who), "downloads": self.may_downloads(who), "gone": self.may_gone(who), "addons": self.may_addons(who), "launch": self.may_launch(who), "players": self.may_players(who), "cloud": self.may_cloud(who), "mods": self.may_mods(who), "jotter": self.may_jotter(who), "companions": self.may_companions(who), "shops": self.may_shops(who), "road": road(who.id) if road is not None else ""}

    # -- auth -----------------------------------------------------------------
    def check_auth(self, ip: str, header: str) -> Checked:
        now = time.monotonic()
        with self._lock:
            until = self._locked_until.get(ip)
            if until is not None:
                if now < until:
                    return Checked(429)
                self._locked_until.pop(ip, None)
                self._failures.pop(ip, None)
            who, gone = self._who(header)
            if who is not None or gone:         # a phone that was signed off is told so, that is no guessing
                self._failures.pop(ip, None)
                return Checked(200, who) if who is not None else Checked(401, signed_out=True)
            n = self._failures.get(ip, 0) + 1
            self._failures[ip] = n
            if n >= self.max_failures:
                self._locked_until[ip] = now + self.lockout_seconds
            # Bounded memory: many addresses guessing cannot grow these tables forever.
            for table in (self._failures, self._locked_until):
                while len(table) > MAX_TRACKED_ADDRESSES:
                    table.pop(next(iter(table)))
            return Checked(401)

    def _who(self, header: str) -> tuple[Optional[ph.Who], bool]:
        kind, _, given = header.strip().partition(" ")
        kind = kind.lower()
        if kind == "sia-phone":
            ident, _, code = given.strip().partition(" ")
            # only over the encrypted line, like the secret itself
            return self.phones.check(ident, code) if self.phones is not None and self.encrypted else (None, False)
        ok = remote_tls.otp_matches(given, self.pair_secret) if kind == "sia-otp" \
            else token_matches(given if kind == "bearer" else "", self.token)
        if not ok:
            return None, False
        return self.phones.shared() if self.phones is not None else ph.Who("", ph.CONTROL), False


class _RemoteHTTPServer(ThreadingHTTPServer):
    """On Windows SO_REUSEADDR lets a second program bind the same port and steal
    requests, so a taken port must fail there: exclusive use instead."""

    allow_reuse_address = sys.platform != "win32"
    ssl_context: Optional[ssl.SSLContext] = None

    def get_request(self):  # type: ignore[override]
        sock, addr = super().get_request()
        ctx = self.ssl_context
        if ctx is not None:
            # The handshake runs in the request thread (first read), so one slow
            # or broken client cannot block the others.
            sock = ctx.wrap_socket(sock, server_side=True, do_handshake_on_connect=False)
        return sock, addr

    def handle_error(self, request: Any, client_address: Any) -> None:
        return  # a phone that drops the connection or rejects the certificate is not an error

    def server_bind(self) -> None:
        if sys.platform == "win32" and hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def _make_handler(server: RemoteServer) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        server_version = "SteamIdleRemote"
        ends = False  # True = the body of this request was not read, so nothing may follow on this connection
        caught: Optional[list[tuple[int, Any]]] = None      # answers stay here while a live page is looked at
        timeout = 30  # also bounds the TLS handshake

        def log_message(self, *_args: Any) -> None:  # keep the console quiet
            return

        def _send(self, status: int, body: bytes, ctype: str, cache: str = "no-store") -> None:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", cache)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            if self.ends:
                self.send_header("Connection", "close")
            if self.path.startswith("/api/"):
                # A future native app built on web technology calls from its own origin.
                # Safe: there are no cookies, every call needs the pairing code.
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
                self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _json(self, status: int, obj: Any) -> None:
            if self.caught is not None:
                self.caught.append((status, obj))
                return
            self._send(status, json.dumps(obj).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self) -> None:  # noqa: N802
            self._dispatch("GET")

        def do_POST(self) -> None:  # noqa: N802
            self._dispatch("POST")

        def do_OPTIONS(self) -> None:  # noqa: N802
            self._dispatch("OPTIONS")

        def _dispatch(self, method: str) -> None:
            try:
                url = urlsplit(self.path)
                path = url.path
                if method == "GET" and path in ("/", "/index.html"):
                    f = _find_asset("index.html")
                    if f is None:
                        self._json(500, {"error": "remote page missing"})
                    else:
                        self._send(200, f.read_bytes(), "text/html; charset=utf-8")
                elif method == "GET" and path in ("/icon.png", "/apple-touch-icon.png"):
                    f = _find_asset("icon.png")
                    if f is None:
                        self._json(404, {"error": "not found"})
                    else:
                        self._send(200, f.read_bytes(), "image/png", cache="max-age=86400")
                elif method == "GET" and path == "/manifest.webmanifest":
                    self._send(200, json.dumps(manifest()).encode(), "application/manifest+json; charset=utf-8")
                elif method == "OPTIONS" and path.startswith("/api/"):
                    self._send(204, b"", "text/plain")
                elif method == "GET" and path == "/api/v1/ping":
                    self._json(200, ping_info(server.app_kind, server.version, server.encrypted,
                                              server.phones is not None, server.chat_on(),
                                              hasattr(server.bridge, "remote_settings")))
                elif method == "GET" and path == "/api/v1/cert":
                    # No code needed: the phone checks the proof before it sends its code.
                    phone = (parse_qs(url.query).get("phone") or [""])[0]
                    secret = server.pair_secret if not phone else server.phones.secret_of(phone) if server.phones else ""
                    if server.tls is None or not server.pair_secret:
                        self._json(404, {"error": "not encrypted"})
                    elif not secret:
                        self._json(404, {"error": "unknown phone"})
                    else:
                        fp = server.tls.fingerprint
                        self._json(200, {"fingerprint": fp, "proof": remote_tls.cert_proof(secret, fp)})
                elif path.startswith("/api/v1/"):
                    self._api(method, path[len("/api/v1/"):], parse_qs(url.query))
                else:
                    self._json(404, {"error": "not found"})
            except Exception:  # never kill the server thread
                try:
                    # No exception text: it can name files and folders on the PC.
                    self._json(500, {"error": "internal error"})
                except Exception:
                    pass

        def _body(self, length: int) -> dict:
            """The JSON object a phone sent, ``{}`` for anything else."""
            raw = self.rfile.read(length) if length > 0 else b""
            try:
                body = json.loads(raw.decode("utf-8") or "{}")
            except (ValueError, UnicodeDecodeError):
                return {}
            return body if isinstance(body, dict) else {}

        def _wrong(self, signed_out: bool) -> None:
            """Server time: a phone whose clock is off can correct its one-time codes."""
            self.ends = self.command == "POST"
            body = {"error": "signed out" if signed_out else "wrong code", "time": int(time.time()),
                    "otp": bool(server.pair_secret)}
            self._json(401, {**body, "phones": server.phones is not None and server.encrypted, "signed_out": signed_out})

        def _denied(self, who: ph.Who, key: str, plain: str) -> None:
            self.ends = self.command == "POST"
            self._json(403, {"ok": False, "error": server.say(key, plain), "role": who.role, "denied": key[3:]})

        def _phones(self, method: str, who: ph.Who, phones: ph.Phones) -> None:
            """v2.5.7: a phone brings its own key ("join") or goes ("leave"); an admin phone manages the others."""
            admin = ph.may(who.role, ph.ADMIN)
            inviting = server.encrypted and bool(who.id) and hasattr(server.bridge, "remote_invitation")   # v2.8.8
            if method == "GET":
                if not admin:
                    self._denied(who, "ph_only_admin", "only an admin phone may do that")
                    return
                out = {"phones": phones.rows(), "shared": phones.shared_row(), "me": who.id, "max": ph.MAX_PHONES}
                if inviting:
                    out["invite"] = server.bridge.remote_invitation()
                self._json(200, out)
                return
            length = _int(self.headers.get("Content-Length", "0"), 0)
            if method != "POST" or length > 4096:
                self._json(413 if method == "POST" else 404, {"error": "too large" if method == "POST" else "not found"})
                return
            body = self._body(length)
            do, ident = str(body.get("do") or ""), str(body.get("id") or "")
            try:
                if do == "join":
                    if not server.encrypted:            # its secret would be readable on the way
                        raise ph.PhoneError("invalid", 409)
                    self._json(200, {"ok": True, "phone": phones.join(body, who)})
                    return
                if do == "leave" and who.id:
                    phones.sign_off([who.id], renew=False)
                elif do not in ("leave", "rename", "role", "remove", *(("invite", "invite_end") if inviting else ())):
                    raise ph.PhoneError("invalid")
                elif not admin:
                    self._denied(who, "ph_only_admin", "only an admin phone may do that")
                    return
                elif do == "invite":
                    self._json(*server.bridge.remote_invite(who.id, body))
                    return
                elif do == "invite_end":
                    phones.end_invite()
                else:
                    phones.manage(do, ident, body)
                self._json(200, {"ok": True})
            except ph.PhoneError as exc:
                self._json(exc.status, {"ok": False, "error": server.say("ph_err_" + exc.code, exc.code), "code": exc.code})

        def _settings(self, method: str, query: dict, who: ph.Who, way: str) -> None:
            """v2.9.8: the settings of the program, described by ``remote_settings``."""
            length = _int(self.headers.get("Content-Length", "0"), 0) if method == "POST" else 0
            if not 0 <= length <= remote_settings.BODY_MAX:
                if 0 < length <= 4 * remote_settings.BODY_MAX:
                    self.rfile.read(length)     # else the phone may see a broken line instead of the answer
                self.ends = True
                self._json(413, {"error": "too large"})
                return
            body = self._body(length) if method == "POST" else None
            if not server.encrypted:
                self._json(403, {"ok": False, "error": "encrypted line only", "denied": "settings"})
                return
            lang, group, words = ((query.get(k) or [""])[0] for k in ("lang", "group", "q"))
            if way and not server._option("remote_relay_admin"):
                who = who._replace(role=min(who.role, ph.CONTROL, key=ph.ROLES.index))     # no admin on the road
            parts = body.get("parts") is True if body is not None else (query.get("parts") or [""])[0] == "1"
            saves = body.get("saves") is True if body is not None else (query.get("saves") or [""])[0] == "1"     # v3.1.6
            steps = body.get("steps") is True if body is not None else (query.get("steps") or [""])[0] == "1"     # v3.1.7
            asker = remote_settings.Asker(who.role, server.may_set(who), who.name, parts, saves, steps)
            try:
                desk = server.bridge.remote_settings(str(body.get("lang") or "") if body is not None else lang)
                self._json(200, desk.answer(group, words, asker) if body is None else desk.change(body, asker))
            except remote_settings.Refused as exc:
                self._json(exc.status, {"ok": False, "error": str(exc), "code": exc.code,
                                        **({"role": who.role, "denied": exc.code} if exc.status == 403 else {})})

        def _chat(self, method: str, what: str, who: ph.Who) -> None:
            """v2.5.8: sealed letters. Who may write is decided by the post office (``chat_post``)."""
            length = _int(self.headers.get("Content-Length", "0"), 0) if method == "POST" else 0
            if not 0 <= length <= CHAT_MAX:
                if 0 < length <= 4 * CHAT_MAX:
                    self.rfile.read(length)     # else the phone may see a broken line instead of the answer (v2.6.3)
                self.ends = True
                self._json(413, {"error": "too large"})
            elif not server.encrypted:
                self.ends = method == "POST"
                self._json(403, {"ok": False, "error": "encrypted line only", "denied": "chat"})
            else:
                self._json(*server.bridge.remote_chat(who.id, method, what, self._body(length) if method == "POST" else {}))

        def _gone(self) -> bool:
            """Whether the phone has hung up: it has nothing more to say, so a line with something to read is a closed one."""
            try:
                return bool(select.select([self.connection], [], [], 0)[0])
            except (OSError, ValueError):
                return True

        def _follow(self, endpoint: str, query: dict, ip: str, who: ph.Who, way: str) -> bool:
            """v3.7.1: a live page, see ``remote_live``. False = no place to wait, it is answered as always."""
            wait = min(remote_live.WAIT_MAX, max(0, _int((query.get("wait") or ["0"])[0], 0)))
            known = (query.get("known") or ["0"])[0]
            if any(k in query for k in remote_live.ONCE):
                known, wait = "0", 0
            if not server.live_waiters.acquire(blocking=False):
                return False
            turn, mine = (who.id, endpoint), object()
            if who.id and wait:
                server.live_turn[turn] = mine
            asker = [who]

            def alive() -> bool:
                return server.running and not (who.id and wait and server.live_turn.get(turn) is not mine) and not self._gone()

            def look() -> tuple[int, Any]:
                if who.id and server.phones is not None:
                    now = server.phones.who(who.id)         # its rights may have changed while it waited
                    if now is None:
                        return -1, None
                    asker[0] = now
                self.caught = []
                try:
                    self._answer("GET", endpoint, query, ip, asker[0], way)
                    return self.caught[0]
                finally:
                    self.caught = None

            try:
                status, answer = remote_live.follow(look, known, wait, server.road_pace if way else remote_live.PACE, alive)
            finally:
                server.live_waiters.release()
                if server.live_turn.get(turn) is mine:
                    server.live_turn.pop(turn, None)
            server.note_phone(ip, who.id, way)
            if status == -1:
                self._wrong(True)           # signed off while it waited
            else:
                self._json(status, answer)
            return True

        def _api(self, method: str, endpoint: str, query: dict) -> None:
            ip = self.client_address[0]
            status, who, signed_out = server.check_auth(ip, self.headers.get("Authorization", ""))
            if status == 429:
                self._json(429, {"error": "too many wrong codes, wait a minute"})
                return
            if status != 200:
                self._wrong(signed_out)
                return
            way = self.headers.get("X-SIA-Way", "") if ip.startswith("127.") else ""      # only the letter box says it
            server.note_phone(ip, who.id, way)
            if method == "GET" and "known" in query and endpoint in remote_live.PAGES and self._follow(endpoint, query, ip, who, way):
                return
            self._answer(method, endpoint, query, ip, who, way)

        def _answer(self, method: str, endpoint: str, query: dict, ip: str, who: ph.Who, way: str) -> None:
            def q(name: str, default: str = "") -> str:
                return (query.get(name) or [default])[0]

            bridge = server.bridge
            if endpoint == "phones" and server.phones is not None:
                self._phones(method, who, server.phones)
                return
            if endpoint.startswith(CHAT) and hasattr(bridge, "remote_chat"):
                self._chat(method, endpoint[len(CHAT):], who)
                return
            if endpoint == "settings" and method in ("GET", "POST") and hasattr(bridge, "remote_settings"):
                self._settings(method, query, who, way)      # checks the rights of every single option
                return
            if method == "POST" and endpoint not in READ_POSTS and not ph.may(who.role, ph.CONTROL):
                self._denied(who, "ph_only_read", "this phone may only look")
                return
            if method == "GET" and endpoint == "status":
                s = dict(bridge.remote_status())
                s.update({"api": API_VERSION, "app": app_label(), "os": os_name.os_name(), "version": server.version,
                          "host": socket.gethostname(), "time": int(time.time()),
                          "me": server.me(who)})
                self._json(200, s)
            elif method == "GET" and endpoint == "games":
                name = q("list", "playtime")
                if name not in LISTS:
                    self._json(400, {"error": "unknown list"})
                    return
                offset = max(0, _int(q("offset"), 0))
                limit = min(200, max(1, _int(q("limit"), 50)))
                flt = q("filter", "all") or "all"
                self._json(200, bridge.remote_list(name, "all" if flt == hidden_games.EVERY else flt, q("q"), offset, limit))
            elif method == "GET" and endpoint == "pairing" and who.id:
                # The shared code is not for phones with a key of their own: they could go around their rights with it.
                self._json(200, {"fingerprint": server.tls.fingerprint if server.tls else "", "secret": ""})
            elif method == "GET" and endpoint == "pairing":
                # Lets a phone that was paired by typing learn the secret for later renewals.
                self._json(200, {"fingerprint": server.tls.fingerprint if server.tls else "",
                                 "secret": server.pair_secret if server.tls else ""})
            elif method == "GET" and endpoint == "push" and hasattr(bridge, "remote_push"):
                # v1.8.8: the channel name of the push messages is a secret, so it needs the encrypted line.
                self._json(200, bridge.remote_push(server.encrypted))
            elif method == "GET" and endpoint == "relay" and hasattr(bridge, "remote_relay"):
                # v2.1.6: the way on the road, with its keys: encrypted line only
                self._json(200, bridge.remote_relay(server.encrypted, who.id))
            elif method == "GET" and endpoint == "details" and hasattr(bridge, "remote_details"):
                self._json(200, bridge.remote_details())
            elif method == "GET" and endpoint == "ladder" and hasattr(bridge, "remote_ladder"):
                self._json(200, bridge.remote_ladder({k: v[0][:200] for k, v in query.items() if v}))      # v4.0.7
            elif method == "GET" and endpoint == "review" and hasattr(bridge, "remote_review"):
                self._json(200, bridge.remote_review(_int(q("year"), 0)))       # v2.7.7
            elif method == "GET" and endpoint in ("game", "achievements") and hasattr(bridge, "remote_details"):
                # v2.0.5: what the phone shows when a game is tapped
                appid = _int(q("appid"), 0)
                found = bridge.remote_game(appid) if endpoint == "game" else bridge.remote_achievements(appid)
                self._json(200 if found is not None else 404, found or {"error": "unknown game"})
            elif endpoint == "friends" and not server.may_friends(who):
                self._denied(who, "ph_no_friends", "this phone may not see the comparison with friends")
            elif method == "GET" and endpoint == "friends":
                self._json(200, bridge.remote_friends({k: v[0][:200] for k, v in query.items() if v}))     # v3.2.1
            elif endpoint == "friend_ach" and not server.may_friend_ach(who):
                self._denied(who, "ph_no_friends", "this phone may not see the comparison with friends")
            elif method == "GET" and endpoint == "friend_ach":
                self._json(200, bridge.remote_friend_ach({k: v[0][:200] for k, v in query.items() if v}))      # v3.2.6
            elif endpoint == "night" and not server.may_night(who):
                self._denied(who, "ph_no_night", "this phone may not see the game night")
            elif method == "GET" and endpoint == "night":
                self._json(200, bridge.remote_night({k: v[0][:400 if k == "with" else 200] for k, v in query.items() if v}))      # v3.6.7
            elif endpoint == "paid" and not server.may_paid(who):
                self._denied(who, "ph_no_paid", "this phone may not see what the games have cost")
            elif method == "GET" and endpoint == "paid":
                self._json(200, bridge.remote_paid({k: v[0][:200] for k, v in query.items() if v}))     # v3.3.0
            elif endpoint == "wishes" and not server.may_wishes(who):
                self._denied(who, "ph_no_wishes", "this phone may not see the wishlist")
            elif method == "GET" and endpoint == "wishes":
                self._json(200, bridge.remote_wishes({k: v[0][:200] for k, v in query.items() if v}))   # v3.3.3
            elif endpoint == "level" and not server.may_level(who):
                self._denied(who, "ph_no_level", "this phone may not see the Steam level")
            elif method == "GET" and endpoint == "level":
                self._json(200, bridge.remote_level({k: v[0][:200] for k, v in query.items() if v}))    # v3.3.5
            elif endpoint == "shots" and not server.may_shots(who):
                self._denied(who, "ph_no_shots", "this phone may not see the screenshots")
            elif method == "GET" and endpoint == "shots":
                self._json(200, bridge.remote_shots({k: v[0][:200] for k, v in query.items() if v}, server.may_shot_pics(who)))    # v3.3.8
            elif endpoint == "room" and not server.may_room(who):
                self._denied(who, "ph_no_room", "this phone may not see the drives")
            elif method == "GET" and endpoint == "room":
                self._json(200, bridge.remote_room({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.0
            elif endpoint == "diary" and not server.may_diary(who):
                self._denied(who, "ph_no_diary", "this phone may not see the play diary")
            elif method == "GET" and endpoint == "diary":
                self._json(200, bridge.remote_diary({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.1
            elif endpoint == "trophies" and not server.may_trophies(who):
                self._denied(who, "ph_no_trophies", "this phone may not see the trophy cabinet")
            elif method == "GET" and endpoint == "trophies":
                self._json(200, bridge.remote_trophies({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.3
            elif endpoint == "gone" and not server.may_gone(who):
                self._denied(who, "ph_no_gone", "this phone may not see the games that are no longer for sale")
            elif method == "GET" and endpoint == "gone":
                self._json(200, bridge.remote_gone({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.7
            elif endpoint == "players" and not server.may_players(who):
                self._denied(who, "ph_no_players", "this phone may not see the player numbers")
            elif method == "GET" and endpoint == "players":
                self._json(200, bridge.remote_players({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.2
            elif endpoint == "jotter" and not server.may_jotter(who):
                self._denied(who, "ph_no_jotter", "this phone may not see the game notes")
            elif method == "GET" and endpoint == "jotter":
                self._json(200, bridge.remote_jotter({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.5
            elif endpoint == "companions" and not server.may_companions(who):
                self._denied(who, "ph_no_companions", "this phone may not see the programs for the games")
            elif method == "GET" and endpoint == "companions":
                self._json(200, bridge.remote_companions())    # v3.5.8
            elif endpoint == "shops" and not server.may_shops(who):
                self._denied(who, "ph_no_shops", "this phone may not see the games from other shops")
            elif method == "GET" and endpoint == "shops":
                self._json(200, bridge.remote_shops({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.6
            elif endpoint == "addons" and not server.may_addons(who):
                self._denied(who, "ph_no_addons", "this phone may not see the DLCs of the games")
            elif method == "GET" and endpoint == "addons":
                self._json(200, bridge.remote_addons({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.9
            elif endpoint == "launch" and not server.may_launch(who):
                self._denied(who, "ph_no_launch", "this phone may not see the launch options")
            elif method == "GET" and endpoint == "launch":
                self._json(200, bridge.remote_launch({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.0
            elif endpoint == "cloud" and not server.may_cloud(who):
                self._denied(who, "ph_no_cloud", "this phone may not see the Steam Cloud")
            elif method == "GET" and endpoint == "cloud":
                self._json(200, bridge.remote_cloud({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.3
            elif endpoint == "mods" and not server.may_mods(who):
                self._denied(who, "ph_no_mods", "this phone may not see the Workshop mods")
            elif method == "GET" and endpoint == "mods":
                self._json(200, bridge.remote_mods({k: v[0][:200] for k, v in query.items() if v}))    # v3.5.9
            elif endpoint == "pile" and not server.may_pile(who):
                self._denied(who, "ph_no_pile", "this phone may not see the pile of shame")
            elif method == "GET" and endpoint == "pile":
                self._json(200, bridge.remote_pile({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.4
            elif endpoint == "downloads" and not server.may_downloads(who):
                self._denied(who, "ph_no_downloads", "this phone may not see Steam's downloads")
            elif method == "GET" and endpoint == "downloads":
                self._json(200, bridge.remote_downloads({k: v[0][:200] for k, v in query.items() if v}))    # v3.4.6
            elif endpoint == "steamcheck" and not server.may_check(who):
                self._denied(who, "ph_no_check", "this phone may not see the Steam check")
            elif method == "GET" and endpoint == "steamcheck":
                self._json(200, bridge.remote_steam_check({k: v[0][:200] for k, v in query.items() if v}))    # v3.3.7
            elif endpoint == "saves" and not server.may_saves(who):
                self._denied(who, "ph_no_saves", "this phone may not see the savegame backups")
            elif method == "GET" and endpoint == "saves":
                self._json(200, bridge.remote_saves({k: v[0][:200] for k, v in query.items() if v}))    # v3.3.4
            elif method == "GET" and endpoint == "voice" and hasattr(bridge, "remote_voice"):
                self._json(200, bridge.remote_voice(q("q")[:1000], q("lang")[:20]))     # v3.1.1: only understands, starts nothing
            elif endpoint == "steam_login" and not server.may_login(who):
                self._denied(who, "ph_no_login", "this phone may not sign in to Steam")
            elif method == "GET" and endpoint == "steam_login" and hasattr(bridge, "remote_steam_login"):
                # v2.0.3: whoever has this address could offer their own login to the PC, so encrypted only.
                self._json(200, bridge.remote_steam_login(server.encrypted))
            elif method == "GET" and endpoint == "events":
                # v2.3.7: with "wait" the answer comes as soon as there is news, so the phone hears it at once.
                since, wait = max(0, _int(q("since"), 0)), min(EVENT_WAIT_MAX, max(0, _int(q("wait"), 0)))
                waited = bool(wait) and server.feed.wait(since, wait, lambda: server.note_phone(ip, who.id, way))
                if waited and who.id and server.phones is not None and not server.phones.known(who.id):
                    self._wrong(True)           # signed off while it waited
                    return
                self._json(200, {**server.feed.since(since, who.id), "wait": wait if waited else 0})
            elif endpoint == "log" and not server.may_log(who):
                self._denied(who, "ph_no_log", "this phone may not see the log")
            elif method == "GET" and endpoint == "log":
                n = max(1, _int(q("n"), 100))
                if q("page") == "1" and hasattr(bridge, "remote_log_page"):
                    # v2.4.8: numbered, so a phone can load it in pieces and then only ask for what is new
                    after, src = max(0, _int(q("after"), 0)) if q("after") else None, q("src")
                    wait = min(log_feed.WAIT_MAX, max(0, _int(q("wait"), 0)))
                    if wait and after is not None and hasattr(bridge, "remote_log_wait") \
                            and server.log_waiters.acquire(blocking=False):
                        # v2.7.4: the answer comes with the next line, so the phone shows it at once
                        try:
                            bridge.remote_log_wait(after, src, wait, lambda: server.running)
                        finally:
                            server.log_waiters.release()
                        if who.id and server.phones is not None and not server.phones.known(who.id):
                            self._wrong(True)           # signed off while it waited
                            return
                        if not server.may_log(who):
                            self._denied(who, "ph_no_log", "this phone may not see the log")
                            return
                    self._json(200, bridge.remote_log_page(min(log_feed.MAX_PAGE, n), after, **({"src": src} if src else {})))
                    return
                self._json(200, {"lines": bridge.remote_log(min(1000, n))})
            elif endpoint == "pings" and method in ("GET", "POST") and hasattr(bridge, "remote_pings"):
                # v2.3.3: straight to the history, the window's thread would only add its own waiting time
                if method == "GET":
                    self._json(200, bridge.remote_pings().read(phone=q("phone"), since=max(0, _int(q("since"), 0)),
                                                               limit=_int(q("limit"), 200)))
                    return
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 4096:
                    self._json(413, {"error": "too large"})
                    return
                res = bridge.remote_pings().post(self._body(length))
                self._json(200 if res["ok"] else 400, res)
            elif endpoint == "net" and method in ("GET", "POST") and hasattr(bridge, "remote_net"):
                # v2.8.5: outages and addresses; the history has its own lock and the public address may take a moment
                if method == "GET":
                    self._json(200, bridge.remote_net().answer(_int(q("limit"), 100), max(0, _int(q("since"), 0))))
                    return
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 4096:
                    self._json(413, {"error": "too large"})
                    return
                res = bridge.remote_net().post(who.id, self._body(length))
                self._json(200 if res["ok"] else 400, res)
            elif endpoint == "news" and method in ("GET", "POST") and hasattr(bridge, "remote_news"):
                # v3.2.4: news of the own games; the desk has its own lock and may ask Steam here
                desk = bridge.remote_news()
                if method == "GET" and q("id"):
                    self._json(*desk.answer_article(_int(q("appid"), 0), q("id")[:40]))
                    return
                if method == "GET":
                    res = desk.answer(q("view", "all"), q("q")[:200], _int(q("offset"), 0), _int(q("limit"), 40),
                                      _int(q("appid"), 0), q("unread") == "1", q("stars") == "1")
                    self._json(200 if res["ok"] else 404, res)
                    return
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 4096:
                    self._json(413, {"error": "too large"})
                    return
                body = self._body(length)
                if body.get("do") not in ("read", "unread") and not ph.may(who.role, ph.CONTROL):     # stars decide what is asked
                    self._denied(who, "ph_only_read", "this phone may only look")
                    return
                res = desk.change(body)
                self._json(200 if res["ok"] else 400, res)
            elif endpoint == "buy" and method in ("GET", "POST") and hasattr(bridge, "remote_buy"):
                # v3.2.7: missing trading cards; the seat has its own lock, Steam is asked on a thread of its own
                control = ph.may(who.role, ph.CONTROL)
                if method == "GET":
                    ask = {k: q(k)[:200] for k in ("q", "offset", "limit", "key", "open", "goal", "order")}
                    ask["xp"] = "1" if server.may_level(who) else ""        # v4.0.1: the own level has a right of its own
                    self._json(200, bridge.remote_buy().answer(ask if control else {**ask, "open": ""}))
                    return
                if not control:
                    self._denied(who, "ph_only_read", "this phone may only look")
                    return
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > 8192:                   # the keys of up to 500 sets
                    self._json(413, {"error": "too large"})
                    return
                res = bridge.remote_buy().change(self._body(length))
                self._json(200 if res["ok"] else 400, res)
            elif method == "POST" and endpoint == "action":
                length = _int(self.headers.get("Content-Length", "0"), 0)
                if length > ACTION_MAX:
                    self._json(413, {"error": "too large"})
                    return
                body = self._body(length)
                action = str(body.get("action") or "")
                if not action:
                    self._json(400, {"ok": False, "error": "missing action"})
                    return
                if action.startswith("steam_login") and not server.may_login(who):
                    self._denied(who, "ph_no_login", "this phone may not sign in to Steam")
                    return
                if action.startswith("friends_") and not server.may_friends(who) \
                        or action.startswith("friend_ach_") and not server.may_friend_ach(who):
                    self._denied(who, "ph_no_friends", "this phone may not see the comparison with friends")
                    return
                for start, may, key, plain in (         # v3.4.2: who may not see a page may not press its buttons either
                        ("night_", server.may_night, "ph_no_night", "this phone may not see the game night"),
                        ("paid_", server.may_paid, "ph_no_paid", "this phone may not see what the games have cost"),
                        ("wish_", server.may_wishes, "ph_no_wishes", "this phone may not see the wishlist"),
                        ("saves_", server.may_saves, "ph_no_saves", "this phone may not see the savegame backups"),
                        ("level_", server.may_level, "ph_no_level", "this phone may not see the Steam level"),
                        ("check_", server.may_check, "ph_no_check", "this phone may not see the Steam check"),
                        ("shots_", server.may_shots, "ph_no_shots", "this phone may not see the screenshots"),
                        ("room_", server.may_room, "ph_no_room", "this phone may not see the drives"),
                        ("trophy_", server.may_trophies, "ph_no_trophies", "this phone may not see the trophy cabinet"),
                        ("diary_", server.may_diary, "ph_no_diary", "this phone may not see the play diary"),
                        ("pile_", server.may_pile, "ph_no_pile", "this phone may not see the pile of shame"),
                        ("down_", server.may_downloads, "ph_no_downloads", "this phone may not see Steam's downloads"),
                        ("gone_", server.may_gone, "ph_no_gone", "this phone may not see the games that are no longer for sale"),
                        ("players_", server.may_players, "ph_no_players", "this phone may not see the player numbers"),
                        ("jot_", server.may_jotter, "ph_no_jotter", "this phone may not see the game notes"),
                        ("comp_", server.may_companions, "ph_no_companions", "this phone may not see the programs for the games"),
                        ("shops_", server.may_shops, "ph_no_shops", "this phone may not see the games from other shops"),
                        ("addon_", server.may_addons, "ph_no_addons", "this phone may not see the DLCs of the games"),
                        ("launch_", server.may_launch, "ph_no_launch", "this phone may not see the launch options"),
                        ("mods_", server.may_mods, "ph_no_mods", "this phone may not see the Workshop mods"),
                        ("cloud_", server.may_cloud, "ph_no_cloud", "this phone may not see the Steam Cloud")):
                    if action.startswith(start) and not may(who):
                        self._denied(who, key, plain)
                        return
                if action.startswith("steam_login"):
                    body = {**body, "encrypted": server.encrypted}      # ours to say, not the phone's
                if action.startswith("boom_"):
                    body = {**body, "phone": who.name}                  # the window says who wants to press the button
                try:
                    res = bridge.remote_action(action, body)
                except remote_settings.Refused as exc:      # an action that changes a setting, while the account changes
                    self._json(exc.status, {"ok": False, "error": str(exc), "code": exc.code})
                    return
                self._json(400 if res.get("ok") is False else 200, res)
            else:
                self._json(404, {"error": "not found"})

    return Handler


def _int(raw: Any, default: int) -> int:
    try:
        return int(str(raw).strip())
    except (TypeError, ValueError):
        return default


class UiThreadBridge:
    """Wraps a bridge so its methods run on the Tk thread (via ``schedule``) and
    the server thread waits for the answer."""

    def __init__(self, inner: RemoteBridge, schedule: Callable[[Callable[[], None]], None],
                 timeout: float = 8.0) -> None:
        self.inner = inner
        self.schedule = schedule
        self.timeout = timeout

    def _call(self, fn: Callable[[], Any]) -> Any:
        done = threading.Event()
        box: dict[str, Any] = {}

        def run() -> None:
            try:
                box["value"] = fn()
            except Exception as exc:  # report, never hang the phone
                box["error"] = exc
            finally:
                done.set()

        self.schedule(run)
        if not done.wait(self.timeout):
            raise TimeoutError("the app is busy, try again")
        if "error" in box:
            raise box["error"]
        return box.get("value")

    def remote_status(self) -> dict:
        return self._call(self.inner.remote_status)

    def remote_list(self, list_name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        return self._call(lambda: self.inner.remote_list(list_name, flt, query, offset, limit))

    def remote_log(self, n: int) -> list[str]:
        return self._call(lambda: self.inner.remote_log(n))

    def remote_log_page(self, n: int, after: Optional[int] = None, src: str = "") -> dict:
        return self.inner.remote_log_page(n, after, src)  # type: ignore[attr-defined]    # it has its own lock

    def remote_log_wait(self, after: int, src: str, seconds: float, alive: Callable[[], bool]) -> None:
        self.inner.remote_log_wait(after, src, seconds, alive)  # type: ignore[attr-defined]

    def remote_action(self, action: str, body: dict) -> dict:
        if action == "boom_stop" and hasattr(self.inner, "boom_action"):
            return self.inner.boom_action(action, body)     # any thread: must work while the engine gasps for air
        if action == "stop_all" and getattr(self.inner, "boom_phase", ""):
            self.inner.boom_stop("stopped")     # type: ignore[attr-defined]    # the same; the rest follows on its turn
        return self._call(lambda: self.inner.remote_action(action, body))

    def remote_push(self, encrypted: bool) -> dict:
        return self._call(lambda: self.inner.remote_push(encrypted))

    def remote_relay(self, encrypted: bool, phone: str = "") -> dict:
        return self._call(lambda: self.inner.remote_relay(encrypted, phone))  # type: ignore[attr-defined]

    def remote_invitation(self) -> dict:
        return self.inner.remote_invitation()  # type: ignore[attr-defined]    # it has its own lock

    def remote_invite(self, phone: str, body: dict) -> tuple[int, dict]:
        return self.inner.remote_invite(phone, body)  # type: ignore[attr-defined]

    def remote_road(self, phone: str) -> str:
        return self.inner.remote_road(phone)  # type: ignore[attr-defined]    # only reads

    def remote_settings(self, language: str) -> "remote_settings.Desk":
        return self.inner.remote_settings(language)  # type: ignore[attr-defined]    # only reads; a change waits by itself

    def remote_chat_on(self) -> bool:
        on = getattr(self.inner, "remote_chat_on", None)
        return bool(on is not None and on())

    def remote_chat(self, phone: str, method: str, what: str, body: dict) -> tuple[int, dict]:
        return self.inner.remote_chat(phone, method, what, body)  # type: ignore[attr-defined]    # it has its own lock

    def remote_pings(self) -> ping_history.PingHistory:
        return self.inner.remote_pings()  # type: ignore[attr-defined]    # it has its own lock

    def remote_news(self) -> Any:
        return self.inner.remote_news()  # type: ignore[attr-defined]    # it has its own lock

    def remote_buy(self) -> Any:
        return self.inner.remote_buy()  # type: ignore[attr-defined]    # it has its own lock

    def remote_net(self) -> net_history.NetHistory:
        return self.inner.remote_net()  # type: ignore[attr-defined]    # it has its own lock

    # v2.0.5: the window's thread only copies what it knows, the reading happens here
    def _snapshot(self, appid: int = 0) -> remote_details.Snapshot:
        return self._call(lambda: self.inner.remote_snapshot(appid))  # type: ignore[attr-defined]

    def remote_details(self) -> dict:
        return remote_details.overview(self._snapshot())

    def remote_ladder(self, ask: dict[str, str]) -> dict:
        return ladder_list.answer(self._snapshot(), ask)

    def remote_review(self, year: int) -> dict:
        return remote_review.answer(self._snapshot(), year)

    def remote_friends(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_friends(ask)  # type: ignore[attr-defined]    # its desk may be used from any thread

    def remote_night(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_night(ask)  # type: ignore[attr-defined]    # its desk may be used from any thread

    def remote_paid(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_paid(ask)  # type: ignore[attr-defined]    # its view never changes, so any thread may read it

    def remote_wishes(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_wishes(ask)  # type: ignore[attr-defined]    # the same here

    def remote_level(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_level(ask)  # type: ignore[attr-defined]    # and here

    def remote_shots(self, ask: dict[str, str], pictures: bool = False) -> dict:
        return self.inner.remote_shots(ask, pictures)  # type: ignore[attr-defined]    # and here

    def remote_room(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_room(ask)  # type: ignore[attr-defined]    # and here

    def remote_diary(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_diary(ask)  # type: ignore[attr-defined]    # and here

    def remote_trophies(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_trophies(ask)  # type: ignore[attr-defined]    # and here

    def remote_gone(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_gone(ask)  # type: ignore[attr-defined]    # and here

    def remote_players(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_players(ask)  # type: ignore[attr-defined]    # and here

    def remote_jotter(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_jotter(ask)  # type: ignore[attr-defined]    # and here

    def remote_companions(self) -> dict:
        return self.inner.remote_companions()  # type: ignore[attr-defined]    # and here

    def remote_shops(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_shops(ask)  # type: ignore[attr-defined]    # and here

    def remote_addons(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_addons(ask)  # type: ignore[attr-defined]    # and here

    def remote_launch(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_launch(ask)  # type: ignore[attr-defined]    # and here

    def remote_cloud(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_cloud(ask)  # type: ignore[attr-defined]    # and here

    def remote_mods(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_mods(ask)  # type: ignore[attr-defined]    # and here

    def remote_pile(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_pile(ask)  # type: ignore[attr-defined]    # and here

    def remote_downloads(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_downloads(ask)  # type: ignore[attr-defined]    # and here

    def remote_steam_check(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_steam_check(ask)  # type: ignore[attr-defined]    # and here

    def remote_saves(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_saves(ask)  # type: ignore[attr-defined]    # and here

    def remote_friend_ach(self, ask: dict[str, str]) -> dict:
        return self.inner.remote_friend_ach(ask)  # type: ignore[attr-defined]    # so may this one

    def remote_game(self, appid: int) -> Optional[dict]:
        return remote_details.game(self._snapshot(appid), appid)

    def remote_achievements(self, appid: int) -> Optional[dict]:
        return remote_details.achievements(self._snapshot(appid), appid)

    def remote_voice(self, heard: str, lang: str) -> dict:
        return voice.answer(self._snapshot(), heard, lang)

    def remote_steam_login(self, encrypted: bool) -> dict:
        return self._call(lambda: self.inner.remote_steam_login(encrypted))
