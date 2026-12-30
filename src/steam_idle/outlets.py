"""The news of this program on Discord, Telegram, Home Assistant or an address of the user's own (v2.6.0).

* Everybody enters an account of their own; there is no shared service in between and all four are off at first.
* Every target picks its own kinds of news and works on a thread of its own: when one hangs, the others go on.
* The addresses and tokens are secrets (``secret_box``). They are never part of an error text or of the log.
* A target may be a foreign server, so a message without names says nothing about the games (``out_…_names``).
"""
from __future__ import annotations

import collections
import datetime as dt
import ipaddress
import json
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any, Callable, Optional
from urllib.parse import quote, urlsplit

from . import __version__
from .phone_push import LATE, MAX_AGE, News, RETRY, TIMEOUT, clean_server, _NoRedirect

DISCORD, TELEGRAM, HOME, WEB = TARGETS = ("discord", "telegram", "home", "web")
# kind: the text that names it in the settings
KINDS = {"game": "pp_tell_game", "finished": "pp_tell_finished", "stopped": "pp_tell_stopped",
         "standby": "pp_tell_standby", "free": "pp_tell_free", "event": "pp_tell_notice", "check": "tw_title",
         "limit": "lw_title", "net": "net_title", "morning": "mr_title", "price": "mw_title", "giveaway": "gw_title", "release": "cal_title", "news": "gn_title", "party": "pty_section", "perfect": "perfect_title", "paid": "paid_title", "cards": "cw_title", "wish": "wish_title", "saves": "asv_title", "level": "lv_title", "steam": "sc_title", "shots": "ssg_title", "room": "room_title", "diary": "diary_title", "trophy": "trophy_title", "pile": "pile_title", "download": "dl_title", "gone": "gone_title", "addon": "addon_title", "players": "players_title", "cloud": "cl_title", "mods": "mods_title", "shops": "shops_title",
         "power": "pw_title",
         "started": "pp_tell_started"}
DEFAULT_KINDS = tuple(KINDS)[:-1]
ICONS = {"game": "🎮", "finished": "✅", "stopped": "⚠️", "standby": "⏳", "free": "🎁", "event": "🔔", "check": "🪤",
         "limit": "🚦", "net": "📶", "morning": "🌅", "price": "🏷️", "giveaway": "🎁", "release": "📅", "news": "📰", "party": "🎉", "perfect": "💯", "paid": "🧾", "cards": "🃏", "wish": "💝", "saves": "💾", "level": "🏅", "steam": "🩺", "shots": "📸", "room": "💽", "diary": "📔", "trophy": "🏆", "pile": "📚", "download": "⬇️", "gone": "🪦", "addon": "🧩", "players": "👥", "cloud": "☁️", "mods": "🔧", "shops": "🛍️", "power": "🌙", "started": "▶️", "test": "🎉"}
COLOURS = {"finished": 0x2ECC71, "party": 0xF1C40F, "level": 0xF1C40F, "perfect": 0xE67E22, "game": 0x2ECC71, "test": 0x2ECC71, "free": 0x9B59B6, "giveaway": 0x9B59B6, "stopped": 0xE67E22,
           "check": 0xE67E22, "steam": 0xE67E22, "room": 0xE67E22, "limit": 0xE67E22, "net": 0xE67E22}
BLUE = 0x3498DB

HOME_WAYS = ("panel", "notify", "event", "webhook")
WEB_FORMS = ("json", "slack", "text")
HOME_EVENT = "steam_idle_message"
SECRETS = ("out_discord_url", "out_telegram_token", "out_telegram_chat", "out_home_token", "out_home_hook",
           "out_web_url", "out_web_token")
# key: (default, lowest, highest)
LIMITS = {"out_collect_minutes": (5, 0, 120), "out_quiet_from": (22, 0, 23), "out_quiet_to": (8, 0, 23),
          "out_day_max": (200, 1, 2000), "out_telegram_topic": (0, 0, 2_147_483_647),
          "out_home_alive": (0, 0, 1440), "out_web_alive": (0, 0, 1440)}
SWITCHES = {"out_quiet": False, "out_pc_name": False, "out_discord_card": True,
            **{f"out_{t}_on": False for t in TARGETS}, **{f"out_{t}_names": True for t in TARGETS},
            **{f"out_{t}_silent": False for t in TARGETS}}

LOOK_SECONDS = 10.0
QUEUE_MAX = 100
TEXT_MAX = 1800             # Discord takes 2000 characters, Telegram 4096
LONGEST_WAIT = 3600.0
CLOSE_SECONDS = 5.0

_DISCORD_HOSTS = ("discord.com", "discordapp.com", "ptb.discord.com", "canary.discord.com")
_DISCORD_PATH = re.compile(r"/api(?:/v\d+)?/webhooks/\d+/[\w-]+/?")
_BOT_TOKEN = re.compile(r"\d{5,20}:[A-Za-z0-9_-]{20,100}")
_CHAT = re.compile(r"-?\d{1,20}|@[A-Za-z]\w{3,63}")
_HOOK = re.compile(r"[\w.~-]{1,200}")
_SERVICE = re.compile(r"(?:notify\.)?([a-z0-9_]{1,100})")
_HOME_NAMES = (".local", ".lan", ".home", ".internal", ".home.arpa", ".fritz.box", ".ts.net")


# -- options --------------------------------------------------------------------------------------
def at_home(host: str) -> bool:
    """Does this address stay in the own network? Only there a token may travel without encryption."""
    host = host.lower().rstrip(".")
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return "." not in host or host.endswith(_HOME_NAMES)
    return ip.is_private or ip.is_loopback or ip.is_link_local \
        or (ip.version == 4 and ip in ipaddress.ip_network("100.64.0.0/10"))      # Tailscale


def _safe(url: str) -> bool:
    parts = urlsplit(url)
    return parts.scheme == "https" or at_home(parts.hostname or "")


def clean_home(text: Any) -> str:
    """Address of Home Assistant; "" = not usable."""
    raw = str(text or "").strip()
    if raw and "://" not in raw:
        host = raw.split("/")[0].rsplit(":", 1)[0].strip("[]")
        raw = ("http://" if at_home(host) else "https://") + raw
    url = clean_server(raw)
    return url if url and _safe(url) else ""


def clean_web(text: Any) -> str:
    raw = str(text or "").strip()
    if raw and "://" not in raw:
        raw = "https://" + raw
    try:
        url = urlsplit(raw)
        fine = url.scheme in ("http", "https") and bool(url.hostname) and "@" not in url.netloc \
            and (url.port is None or url.port > 0) and raw.isascii() and raw.isprintable() and " " not in raw
        return raw.partition("#")[0] if fine and _safe(raw) else ""
    except ValueError:
        return ""


def clean_discord(text: Any) -> str:
    """Only a real Discord webhook: a mistyped address must not get the news. ``?thread_id=`` may follow."""
    raw = clean_web(text)
    url = urlsplit(raw)
    if url.scheme != "https" or url.netloc.lower() not in _DISCORD_HOSTS or not _DISCORD_PATH.fullmatch(url.path):
        return ""
    thread = re.fullmatch(r"(?:.*&)?thread_id=(\d+)(?:&.*)?", url.query)
    return f"https://{url.netloc.lower()}{url.path.rstrip('/')}" + (f"?thread_id={thread[1]}" if thread else "")


def _matching(pattern: re.Pattern[str], group: int = 0) -> Callable[[Any], str]:
    def clean(text: Any) -> str:
        found = pattern.fullmatch(str(text or "").strip())
        return found[group] if found else ""
    return clean


clean_bot = _matching(_BOT_TOKEN)
clean_chat = _matching(_CHAT)
clean_hook = _matching(_HOOK)
clean_service = _matching(_SERVICE, 1)


def clean_token(text: Any) -> str:
    token = str(text or "").strip()
    return token if token.isascii() and token.isprintable() and " " not in token else ""


CLEAN = {"out_discord_url": clean_discord, "out_telegram_token": clean_bot, "out_telegram_chat": clean_chat,
         "out_home_url": clean_home, "out_home_token": clean_token, "out_home_hook": clean_hook,
         "out_home_service": clean_service, "out_web_url": clean_web, "out_web_token": clean_token}


def options_from(source: Any) -> dict[str, Any]:
    """All ``out_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            value = int(float(get(key, default)))
        except (TypeError, ValueError, OverflowError):
            value = default
        out[key] = max(low, min(high, value))
    for key, clean in CLEAN.items():
        out[key] = clean(get(key, ""))
    for target in TARGETS:
        wanted = get(f"out_{target}_tell", list(DEFAULT_KINDS))
        out[f"out_{target}_tell"] = [k for k in KINDS if k in wanted] if isinstance(wanted, (list, tuple)) \
            else list(DEFAULT_KINDS)
    for key, allowed in (("out_home_way", HOME_WAYS), ("out_web_form", WEB_FORMS)):
        value = get(key, allowed[0])
        out[key] = value if value in allowed else allowed[0]
    return out


def ready(target: str, o: dict[str, Any]) -> bool:
    """Is everything filled in that this target needs?"""
    needs = {DISCORD: ("out_discord_url",), TELEGRAM: ("out_telegram_token", "out_telegram_chat"),
             HOME: ("out_home_url", "out_home_hook") if o["out_home_way"] == "webhook" else
             ("out_home_url", "out_home_token") + (("out_home_service",) if o["out_home_way"] == "notify" else ()),
             WEB: ("out_web_url",)}[target]
    return all(o[key] for key in needs)


def alive_minutes(target: str, o: dict[str, Any]) -> int:
    """Every how many minutes a sign of life goes out; 0 = none. Only machines get one, no chat."""
    if target == HOME and o["out_home_way"] in ("event", "webhook"):
        return o["out_home_alive"]
    return o["out_web_alive"] if target == WEB and o["out_web_form"] == "json" else 0


def quiet_at(o: dict[str, Any], hour: int) -> bool:
    start, end = o["out_quiet_from"], o["out_quiet_to"]
    if not o["out_quiet"] or start == end:
        return False
    return start <= hour < end if start < end else hour >= start or hour < end


# -- what goes over the line ------------------------------------------------------------------------
@dataclass(eq=False)
class Letter:
    kind: str
    title: str
    text: str
    at: float
    running: bool = False


@dataclass(frozen=True)
class Post:
    url: str
    body: bytes
    headers: dict[str, str]


def _cut(text: str, limit: int = TEXT_MAX) -> str:
    return text if len(text) <= limit else text[:limit - 2].rstrip() + " …"


def _units(text: str) -> int:
    """Telegram counts UTF-16 code units."""
    return len(text.encode("utf-16-le")) // 2


def _discord_text(text: str) -> str:
    """Names of games may contain what Discord takes for formatting; links stay whole."""
    return "".join(p if p.startswith("http") else re.sub(r"([\\*_~`|>#\[\]])", r"\\\1", p)
                   for p in re.split(r"(https?://\S+)", text))


def _bearer(token: str) -> dict[str, str]:
    return {"Authorization": "Bearer " + token} if token else {}


def make(target: str, o: dict[str, Any], letter: Letter) -> Post:
    """The request that carries ``letter`` to ``target``."""
    kind, now = letter.kind, time.localtime(letter.at)
    text = _cut(letter.text)
    host = socket.gethostname() if o["out_pc_name"] else ""
    silent = kind != "test" and (o[f"out_{target}_silent"] or quiet_at(o, now.tm_hour))
    title = _cut(" · ".join(x for x in ("Steam Idle", host, letter.title) if x), 200)
    headed = f"{ICONS.get(kind, '🔔')} {title}"
    machine = {"app": "Steam Idle Automation", "version": __version__, "kind": kind, "title": letter.title,
               "text": text, "time": dt.datetime.fromtimestamp(int(letter.at)).astimezone().isoformat(),
               "silent": silent, "running": letter.running, **({"pc": host} if host else {})}
    headers: dict[str, str] = {}
    if target == DISCORD:
        url = o["out_discord_url"]
        body: Any = {"allowed_mentions": {"parse": []}, "flags": 4096 if silent else 0}     # nobody is pinged by a name
        if o["out_discord_card"]:
            body["embeds"] = [{"title": _discord_text(headed), "description": _cut(_discord_text(text), 4000),
                               "color": COLOURS.get(kind, BLUE), "timestamp": machine["time"]}]
        else:
            body["content"] = _cut(f"**{_discord_text(headed)}**\n{_discord_text(text)}", 1990)
    elif target == TELEGRAM:
        url = f"https://api.telegram.org/bot{o['out_telegram_token']}/sendMessage"
        chat = o["out_telegram_chat"]
        body = {"chat_id": chat if chat.startswith("@") else int(chat), "text": f"{headed}\n{text}",
                "entities": [{"type": "bold", "offset": 0, "length": _units(headed)}],
                "link_preview_options": {"is_disabled": True}, "disable_notification": silent}
        if o["out_telegram_topic"]:
            body["message_thread_id"] = o["out_telegram_topic"]
    elif target == HOME:
        url, way = o["out_home_url"], o["out_home_way"]
        body = machine
        if way == "webhook":
            url += "/api/webhook/" + quote(o["out_home_hook"], safe="")
        else:
            headers = _bearer(o["out_home_token"])
            if way == "event":
                url += "/api/events/" + HOME_EVENT
            elif way == "notify":
                url += "/api/services/notify/" + o["out_home_service"]
                body = {"title": headed, "message": text}
            else:       # a newer message of the same kind takes the place of the old one
                url += "/api/services/persistent_notification/create"
                body = {"title": headed, "message": text, "notification_id": "steam_idle_" + kind}
    else:
        url, headers = o["out_web_url"], _bearer(o["out_web_token"])
        if o["out_web_form"] == "slack":
            plain = f"{headed}\n{text}".replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            body = {"text": plain}
        elif o["out_web_form"] == "text":
            return Post(url, f"{headed}\n{text}".encode("utf-8"), {**headers, "Content-Type": "text/plain; charset=utf-8"})
        else:
            body = machine
    return Post(url, json.dumps(body, ensure_ascii=False).encode("utf-8"), {**headers, "Content-Type": "application/json"})


# -- sending --------------------------------------------------------------------------------------
class OutletError(Exception):
    """``code``: net | limit | login | place | cert | http. The text never holds an address or a token."""

    def __init__(self, code: str, detail: str = "", wait: float = 0.0) -> None:
        super().__init__(detail or code)
        self.code, self.detail, self.wait = code, detail, wait


Opener = Callable[[urllib.request.Request, float], bytes]
FOR_GOOD = ("login", "place", "cert", "http")       # asking again changes nothing until somebody repairs it


def _open(request: urllib.request.Request, timeout: float) -> bytes:
    with urllib.request.build_opener(_NoRedirect()).open(request, timeout=timeout) as answer:
        return answer.read(1_000_000)


def _wait_from(headers: Any, raw: bytes) -> float:
    """How long a server that is asked too often wants to be left alone."""
    try:
        told = json.loads(raw)
        value = (told.get("parameters") or {}).get("retry_after") or told.get("retry_after")
    except (ValueError, AttributeError):
        value = None
    try:
        seconds = float(value or headers.get("Retry-After") or 60)
    except (TypeError, ValueError):
        seconds = 60.0
    return max(1.0, min(LONGEST_WAIT, seconds)) if seconds == seconds else 60.0


def _problem(target: str, exc: Exception) -> OutletError:
    if isinstance(exc, urllib.error.HTTPError):
        with exc:
            code, headers = exc.code, exc.headers
            try:
                raw = exc.read(65_536)
            except (OSError, ValueError):
                raw = b""
        told = f"HTTP {code}"
        if code == 429:
            return OutletError("limit", told, _wait_from(headers, raw))
        if code >= 500 or code == 408:
            return OutletError("net", told)
        if target == TELEGRAM:      # a wrong token is "404 Not Found", a wrong chat is 400 or 403
            return OutletError("login" if code in (401, 404) else "place" if code in (400, 403) else "http", told)
        if code == 401 or (code == 403 and target != DISCORD):
            return OutletError("login", told)
        if code in (403, 404) or (code == 400 and target == HOME):
            return OutletError("place", told)
        return OutletError("http", told)
    reason = getattr(exc, "reason", None)
    inner = reason if isinstance(reason, Exception) else exc
    return OutletError("cert" if isinstance(inner, ssl.SSLCertVerificationError) else "net", type(inner).__name__)


def send(target: str, post: Post, *, opener: Opener = _open, timeout: float = TIMEOUT) -> bytes:
    """One request; raises :class:`OutletError`."""
    try:
        return opener(urllib.request.Request(post.url, data=post.body, method="POST",
                                             headers={"User-Agent": "SteamIdleAutomation", **post.headers}), timeout)
    except (OSError, ValueError) as exc:                # URLError, HTTPError and time-outs are OSErrors
        raise _problem(target, exc) from None           # the original names the address


def send_test(target: str, o: dict[str, Any], tr: Callable[..., str], *, opener: Opener = _open) -> None:
    """At once and without a queue (command line)."""
    send(target, make(target, o, Letter("test", "", tr("pp_test_text"), time.time())), opener=opener)


def find_chat(token: str, *, opener: Opener = _open) -> Optional[tuple[str, str]]:
    """(id, name) of the chat that wrote to the bot last; None = nobody has written yet."""
    raw = send(TELEGRAM, Post(f"https://api.telegram.org/bot{token}/getUpdates", b"{}",
                              {"Content-Type": "application/json"}), opener=opener)
    try:
        updates = json.loads(raw)["result"]
        for update in reversed(updates):
            for part in update.values():
                chat = part.get("chat") if isinstance(part, dict) else None
                if isinstance(chat, dict) and clean_chat(chat.get("id")):
                    name = chat.get("title") or chat.get("first_name") or chat.get("username") or ""
                    return str(chat["id"]), str(name)
    except (ValueError, KeyError, TypeError, AttributeError):
        raise OutletError("http", "no Telegram answer") from None
    return None


# -- one target ----------------------------------------------------------------------------------------
class Outlet:
    """Queue, thread and state of one target. ``tick`` belongs to the thread of the program and never waits."""

    def __init__(self, target: str, tr: Callable[[], Callable[..., str]], opener: Opener,
                 clock: Callable[[], float]) -> None:
        self.target, self._tr, self._opener, self._clock = target, tr, opener, clock
        self.news = News(tr, clock, lambda kind, text: self.put(Letter(kind, "", text, clock())))
        self.next_alive = 0.0
        self._cond = threading.Condition()
        # everything below is shared with the sending thread
        self._o = options_from({})
        self._queue: collections.deque[Letter] = collections.deque()
        self.notes: collections.deque[str] = collections.deque(maxlen=20)
        self._thread: Optional[threading.Thread] = None
        self._day, self._sent, self._last = "", 0, 0.0
        self._error, self._detail = "", ""
        self._failures, self._retry_at = 0, 0.0
        self._closing = False

    @property
    def on(self) -> bool:
        return self._o[f"out_{self.target}_on"] and ready(self.target, self._o)

    def take(self, o: dict[str, Any], *, again: bool = False) -> None:
        """New settings; ``again`` = somebody changed something, so try at once."""
        with self._cond:
            self._o = o
            if again:
                self._retry_at, self._failures, self._error = 0.0, 0, ""
            if not self.on:
                for letter in [x for x in self._queue if x.kind != "test"]:
                    self._queue.remove(letter)
            self._cond.notify_all()
        if not self.on:
            self.news.reset()

    def put(self, letter: Letter) -> None:
        with self._cond:
            if letter.kind == "test":
                self._retry_at, self._error = 0.0, ""
                self._queue.appendleft(letter)
            else:
                if len(self._queue) >= QUEUE_MAX:
                    self._queue.popleft()
                self._queue.append(letter)
            if self._thread is None:
                self._thread = threading.Thread(target=self._work, name="outlet-" + self.target, daemon=True)
                self._thread.start()
            self._cond.notify_all()

    def alive(self, now: float, running: bool) -> None:
        minutes = alive_minutes(self.target, self._o)
        if not minutes:
            self.next_alive = 0.0
        elif now >= self.next_alive:
            self.next_alive = now + minutes * 60
            with self._cond:
                waiting = any(x.kind == "alive" for x in self._queue)
            if not waiting:
                self.put(Letter("alive", "", "", self._clock(), running))

    def close(self) -> Optional[threading.Thread]:
        """What is left gets one more attempt."""
        self.news.flush(self._o[f"out_{self.target}_names"])
        with self._cond:
            self._closing, self._retry_at = True, 0.0
            self._cond.notify_all()
            return self._thread

    # -- the sending thread ---------------------------------------------------------------------------
    def _today(self) -> str:
        return time.strftime("%Y-%m-%d", time.localtime(self._clock()))

    def _work(self) -> None:
        while True:
            with self._cond:
                if not self._queue:
                    self._thread = None
                    return
                wait = self._retry_at - self._clock()
                if wait > 0:
                    self._cond.wait(min(wait, 30.0))
                    continue
                letter, o = self._queue[0], self._o
                if not self._fits(letter):
                    self._queue.popleft()
                    continue
            problem: Optional[OutletError] = None
            try:
                late = letter.kind not in ("test", "alive") and self._clock() - letter.at > LATE
                told = Letter(letter.kind, letter.title, letter.text + time.strftime(
                    " (%H:%M)", time.localtime(letter.at)), letter.at, letter.running) if late else letter
                send(self.target, make(self.target, o, told), opener=self._opener,
                     timeout=4.0 if self._closing else TIMEOUT)
            except OutletError as exc:
                problem = exc
            except Exception as exc:  # noqa: BLE001 - a surprise must not end the thread for good
                problem = OutletError("http", type(exc).__name__)
            with self._cond:
                self._done(letter, problem)

    def _fits(self, letter: Letter) -> bool:
        """Caller holds the lock."""
        if self._day != self._today():
            self._day, self._sent = self._today(), 0
        if letter.kind in ("test", "alive"):
            return True
        if self._sent >= self._o["out_day_max"]:
            if self._error != "day":
                self._error, self._detail = "day", ""
                self._note()
            return False
        return self._clock() - letter.at <= MAX_AGE

    def _done(self, letter: Letter, problem: Optional[OutletError]) -> None:
        """Caller holds the lock."""
        if problem is None or problem.code in FOR_GOOD or letter.kind in ("test", "alive"):
            if letter in self._queue:       # the queue may have been cleared meanwhile
                self._queue.remove(letter)
        if problem is None:
            self._failures, self._retry_at = 0, 0.0
            self._error = self._detail = ""
            if letter.kind != "alive":
                self._sent += 1
                self._last = self._clock()
            return
        fresh = self._error != problem.code
        self._error, self._detail = problem.code, problem.detail
        if problem.code not in FOR_GOOD:
            self._retry_at = self._clock() + (problem.wait or RETRY[min(self._failures, len(RETRY) - 1)])
            self._failures += 1
        if self._closing:
            self._queue.clear()
        if fresh:
            self._note()

    def _note(self) -> None:
        self.notes.append(self._tr()("out_" + self.target) + ": " + self._error_text())

    def _error_text(self) -> str:
        t = self._tr()
        return t("pp_err_limit") if self._error == "day" else t("out_err_" + self._error, error=self._detail)

    def state(self) -> dict[str, Any]:
        with self._cond:
            return {"on": self._o[f"out_{self.target}_on"], "ready": ready(self.target, self._o),
                    "sending": any(x.kind == "test" for x in self._queue), "last": int(self._last),
                    "sent_today": self._sent if self._day == self._today() else 0, "error": self._error}

    def line(self) -> str:
        """The state in one sentence."""
        t, s = self._tr(), self.state()
        if s["sending"]:
            return t("pp_state_sending")
        if not s["ready"]:
            return t("out_missing")
        if s["error"]:
            return self._error_text()
        if s["last"]:
            return t("pp_state_last", time=time.strftime("%H:%M", time.localtime(s["last"])), count=s["sent_today"])
        return t("pp_state_wait" if s["on"] else "pp_state_off")


# -- the part the program uses ----------------------------------------------------------------------------
class Outlets:
    """``status()`` = ``remote_status`` of the program, ``log`` is only called from :meth:`tick`."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]], status: Callable[[], dict],
                 log: Callable[[str], None], *, opener: Opener = _open, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._status, self._log, self._clock = settings, tr, status, log, clock
        self.opener = opener
        self.of = {target: Outlet(target, tr, opener, clock) for target in TARGETS}
        self._next_look = 0.0

    def tick(self, now: float) -> None:
        """Once a second, ``now`` = monotonic."""
        o = options_from(self._settings())
        for outlet in self.of.values():
            outlet.take(o)
            while outlet.notes:
                self._log(outlet.notes.popleft())
        active = [x for x in self.of.values() if x.on]
        if active and now >= self._next_look:
            begin = time.monotonic()
            status = self._status()
            running = any(bool((status.get(mode) or {}).get("running")) for mode in News.MODES)
            for outlet in active:
                outlet.news.look(status, o[f"out_{outlet.target}_tell"], o["out_collect_minutes"],
                                 o[f"out_{outlet.target}_names"])
                outlet.alive(now, running)
            self._next_look = now + max(LOOK_SECONDS, 50 * (time.monotonic() - begin))
        for outlet in active:
            outlet.news.tick(o[f"out_{outlet.target}_names"])

    def options_changed(self) -> None:
        o = options_from(self._settings())
        for outlet in self.of.values():
            outlet.take(o, again=True)

    def send(self, kind: str, title: str, text: str, plain: Optional[str] = None) -> None:
        """News of another part of the program. ``plain`` = the text without names of games, None = it has none."""
        o = options_from(self._settings())
        for target, outlet in self.of.items():
            outlet.take(o)          # somebody may have changed something since the last tick
            if outlet.on and kind in o[f"out_{target}_tell"]:
                named = plain is None or o[f"out_{target}_names"]
                outlet.put(Letter(kind, title, text if named else plain or "", self._clock()))

    def test(self, target: str) -> bool:
        """At once, also while the target is switched off. False = something is not filled in yet."""
        o = options_from(self._settings())
        outlet = self.of[target]
        outlet.take(o)
        if not ready(target, o):
            return False
        outlet.put(Letter("test", "", self._tr()("pp_test_text"), self._clock()))
        return True

    def close(self, wait: float = CLOSE_SECONDS) -> None:
        end = time.monotonic() + wait
        for thread in [x.close() for x in self.of.values()]:
            if thread is not None:
                thread.join(timeout=max(0.0, end - time.monotonic()))
