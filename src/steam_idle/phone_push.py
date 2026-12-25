"""Messages that reach the phone even when its app is closed (v4.3.1).

An app that was sideloaded with a free Apple ID may not receive real push messages, so the free app
"ntfy" does the last metre: this PC posts to a private channel (a long random name that only the owner
knows) and the ntfy server hands the message to Apple or Google.

* Off until switched on: the text passes through the ntfy server, which also sees this PC's address.
* The offline alarm is a message *scheduled* on the server and pushed back again and again. When the PC
  freezes, loses power or its network, nobody pushes it back any more and it arrives by itself.
* Everything that talks to the network runs on one thread of its own; :meth:`PhonePush.tick` belongs to
  the thread of the program and never waits.
"""
from __future__ import annotations

import collections
import json
import re
import secrets
import socket
import threading
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional
from urllib.parse import quote, urlsplit

from . import safe_store
from .remote_server import EventFeed

DEFAULT_SERVER = "https://ntfy.sh"
STATE_FILE_NAME = "phone_push.json"
APP_STORE = "https://apps.apple.com/us/app/ntfy/id1625396347"
PLAY_STORE = "https://play.google.com/store/apps/details?id=io.heckel.ntfy"
CLICK = "steamidle://open"
ALARM_ID = "sia-offline"

TELL = ("game", "finished", "stopped", "standby", "free", "notice", "offline", "started")
DEFAULT_TELL = TELL[:-1]
OWN_SWITCH = ("morning", "net")       # switched on and off in their own settings, not in "push_tell"
SWITCHES = {"push_enabled": False, "push_offline_running": True, "push_names": True, "push_pc_name": False,
            "push_quiet": False, "push_alarm_loud": False, "push_click": True}
# key: (default, lowest, highest)
LIMITS = {"push_offline_minutes": (30, 20, 1440), "push_collect_minutes": (5, 0, 120), "push_priority": (3, 1, 5),
          "push_quiet_from": (22, 0, 23), "push_quiet_to": (8, 0, 23), "push_day_max": (100, 1, 1000)}
MODES = ("playtime", "achievements", "free")
TAGS = {"game": "video_game", "finished": "white_check_mark", "stopped": "warning", "standby": "hourglass",
        "free": "gift", "notice": "bell", "started": "arrow_forward", "morning": "sunrise", "offline": "rotating_light",
        "back": "satellite", "net": "satellite", "test": "tada"}

LOOK_SECONDS = 10.0         # how often the state of the runs is compared
GRACE_SECONDS = 180.0       # after a start the runs may still be coming back: keep an old alarm that long
MAX_AGE = 6 * 3600.0        # nobody wants yesterday's news
LATE = 15 * 60.0            # from here on the message names the time it belongs to
RETRY = (15.0, 60.0, 300.0, 900.0, 1800.0)
QUOTA_RETRY = 3600.0
TIMEOUT = 15.0
CLOSE_SECONDS = 5.0

_TOPIC = re.compile(r"[-_A-Za-z0-9]{1,64}")
_LETTERS = "abcdefghjkmnpqrstuvwxyz23456789"      # no 0/o, 1/i/l: the name may have to be typed


# -- options --------------------------------------------------------------------------------------
def new_topic() -> str:
    """About 79 random bits: whoever knows the name can read along, so it must not be guessable."""
    return "sia-" + "-".join("".join(secrets.choice(_LETTERS) for _ in range(4)) for _ in range(4))


def valid_topic(text: Any) -> bool:
    return bool(_TOPIC.fullmatch(str(text or "").strip()))


def clean_server(text: Any) -> str:
    """``https://host[:port][/path]`` without a trailing slash; "" = not usable."""
    raw = str(text or "").strip()
    if raw and "://" not in raw:
        raw = "https://" + raw
    try:
        url = urlsplit(raw)
        fine = url.scheme in ("http", "https") and bool(url.hostname) and "@" not in url.netloc \
            and not url.query and not url.fragment and (url.port is None or url.port > 0)
    except ValueError:
        return ""
    return raw.rstrip("/") if fine and not re.search(r"\s", raw) else ""


def options_from(source: Any) -> dict[str, Any]:
    """All ``push_*`` settings, checked. ``source`` = Settings or a dict."""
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
    wanted = get("push_tell", list(DEFAULT_TELL))
    out["push_tell"] = [k for k in TELL if k in wanted] if isinstance(wanted, (list, tuple)) else list(DEFAULT_TELL)
    out["push_server"] = clean_server(get("push_server", DEFAULT_SERVER)) or DEFAULT_SERVER
    topic = str(get("push_topic", "") or "").strip()
    out["push_topic"] = topic if valid_topic(topic) else ""
    token = str(get("push_token", "") or "").strip()
    out["push_token"] = token if token.isascii() and token.isprintable() and " " not in token else ""
    return out


def subscribe_url(server: str, topic: str) -> str:
    """Opens the channel in the ntfy app on Android; iPhones have no such link."""
    url = urlsplit(server)
    return f"ntfy://{url.netloc}{url.path}/{quote(topic)}" + ("?secure=false" if url.scheme == "http" else "")


def quiet_at(o: dict[str, Any], hour: int) -> bool:
    start, end = o["push_quiet_from"], o["push_quiet_to"]
    if not o["push_quiet"] or start == end:
        return False
    return start <= hour < end if start < end else hour >= start or hour < end


def priority_for(kind: str, o: dict[str, Any], when: float) -> int:
    """1 = shows up silently … 5 = urgent."""
    level = max(4, o["push_priority"]) if kind == "offline" else o["push_priority"]
    if kind == "test" or (kind == "offline" and o["push_alarm_loud"]):
        return level
    return min(level, 2) if quiet_at(o, time.localtime(when).tm_hour) else level


def _cut(text: str, limit: int = 3500) -> str:
    """ntfy turns messages above 4096 bytes into an attachment."""
    raw = text.encode("utf-8")
    return text if len(raw) <= limit else raw[:limit].decode("utf-8", "ignore").rstrip() + " …"


def renew_seconds(o: dict[str, Any]) -> float:
    """Pushed back at half time, so one lost attempt does not ring the alarm."""
    return max(600.0, min(240 * 60.0, o["push_offline_minutes"] * 30.0))


# -- sending --------------------------------------------------------------------------------------
class PushError(Exception):
    def __init__(self, code: str, detail: str = "") -> None:
        super().__init__(detail or code)
        self.code, self.detail = code, detail        # code: net | quota | login | http


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect would carry the token to another address and turn the POST into a GET."""

    def redirect_request(self, *_args: Any) -> None:
        return None


def _open(request: urllib.request.Request, timeout: float) -> bytes:
    with urllib.request.build_opener(_NoRedirect()).open(request, timeout=timeout) as answer:
        return answer.read(65_536)


def _problem(exc: Exception) -> PushError:
    if isinstance(exc, urllib.error.HTTPError):
        with exc:
            code = exc.code
        if code in (401, 403):
            return PushError("login", str(code))
        if code == 429:
            return PushError("quota", str(code))
        return PushError("net" if code >= 500 or code == 408 else "http", f"HTTP {code}")
    reason = getattr(exc, "reason", None)
    return PushError("net", type(reason if isinstance(reason, Exception) else exc).__name__)


def call(o: dict[str, Any], method: str, path: str = "", body: Optional[dict] = None, *,
         opener: Callable[[urllib.request.Request, float], bytes] = _open, timeout: float = TIMEOUT) -> None:
    """One request to the ntfy server; raises :class:`PushError`."""
    headers = {"User-Agent": "SteamIdleAutomation", "Content-Type": "application/json"}
    if o["push_token"]:
        headers["Authorization"] = "Bearer " + o["push_token"]
    data = json.dumps(body, ensure_ascii=False).encode("utf-8") if body is not None else None
    try:
        raw = opener(urllib.request.Request(o["push_server"] + "/" + path, data=data, headers=headers, method=method),
                     timeout)
    except (OSError, ValueError) as exc:             # URLError, HTTPError and time-outs are OSErrors
        raise _problem(exc) from exc
    if body is None:
        return
    try:
        fine = "id" in json.loads(raw)
    except (ValueError, TypeError):
        fine = False
    if not fine:            # some other web page answered with "200 OK"
        raise PushError("http", "no ntfy server")


@dataclass(eq=False)
class Message:
    kind: str
    text: str
    title: str = ""
    at: float = 0.0
    done: Optional[Callable[[bool], None]] = None


class News:
    """Turns successive states of the runs into sentences; finished games wait a little and come together.

    ``put(kind, text)`` takes them. Used by :class:`PhonePush` and by every target of :mod:`outlets`."""

    MODES = MODES

    def __init__(self, tr: Callable[[], Callable[..., str]], clock: Callable[[], float],
                 put: Callable[[str, str], None]) -> None:
        self._tr, self._clock, self._put = tr, clock, put
        self.reset()

    def reset(self) -> None:
        self._feed = EventFeed(maxlen=1)
        self._games: list[str] = []         # finished games that wait to be told together
        self._free = 0
        self._flush_at = 0.0

    def look(self, status: dict, tell: list[str], collect_minutes: int, names: bool) -> None:
        single = ("game_finished", "free_claimed")      # the last game belongs before "all done"
        for event in sorted(self._feed.observe(status), key=lambda e: e["kind"] not in single):
            self._event(event, tell, collect_minutes, names)

    def tick(self, names: bool) -> None:
        if self._flush_at and self._clock() >= self._flush_at:
            self.flush(names)

    def _event(self, event: dict, tell: list[str], collect_minutes: int, names: bool) -> None:
        t, kind = self._tr(), event["kind"]
        if kind == "game_finished":
            if "game" in tell:
                self._games.append(str(event.get("name") or event.get("appid") or ""))
                self._flush_at = self._flush_at or self._clock() + collect_minutes * 60
            return
        if kind == "free_claimed":
            if "free" in tell:
                self._free += int(event.get("count") or 0)
                self._flush_at = self._flush_at or self._clock() + collect_minutes * 60
            return
        mode, _sep, what = kind.partition("_")
        if mode in MODES and what in tell:
            self.flush(names)       # first the last games, then "all done"
            name = t("view_free") if mode == "free" else t("autostart_mode_" + mode)
            self._put(what, t("pp_msg_" + what, mode=re.sub(r"^\W+", "", name)))

    def flush(self, names: bool) -> None:
        games, free, self._games, self._free, self._flush_at = self._games, self._free, [], 0, 0.0
        t = self._tr()
        if games:
            if not names:
                text = t("pp_msg_count", count=len(games))
            elif len(games) == 1:
                text = t("pp_msg_game", name=games[0])
            else:
                listed = ", ".join(games[:8]) + (" …" if len(games) > 8 else "")
                text = t("pp_msg_games", count=len(games), names=listed)
            self._put("game", text)
        if free:
            self._put("free", t("pp_msg_free", count=free))


# -- the part the programs use ----------------------------------------------------------------------
class PhonePush:
    """``settings()``/``tr()`` = current settings and translator, ``status()`` = ``remote_status`` of the
    program, ``save(**values)`` stores settings, ``log`` is only called from :meth:`tick`."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]],
                 status: Callable[[], dict], save: Callable[..., None], log: Callable[[str], None],
                 folder: Callable[[], Path], *, opener: Callable[..., bytes] = _open,
                 clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self._status, self._save, self._log = settings, tr, status, save, log
        self._folder, self._opener, self._clock = folder, opener, clock
        self._news = News(tr, clock, lambda kind, text: self._put(Message(kind, text)))
        self._next_look = 0.0
        self._running = False
        self._started = clock()
        self._cond = threading.Condition()
        # everything below is shared with the sending thread
        self._queue: collections.deque[Message] = collections.deque()
        self._notes: collections.deque[str] = collections.deque(maxlen=50)
        self._o: dict[str, Any] = options_from({})
        self._alarm_want: Optional[bool] = None     # None = leave it as it is
        self._alarm_at = 0.0
        self._alarm_next = 0.0
        self._alarm_home: dict[str, Any] = {}       # the channel the alarm was scheduled on
        self._day, self._sent, self._last = "", 0, 0.0
        self._error, self._error_detail = "", ""
        self._failures, self._retry_at = 0, 0.0
        self._sending = self._closing = False
        self._thread: Optional[threading.Thread] = None
        self._loaded = False

    # -- from the program ---------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        """Once a second, ``now`` = monotonic."""
        o = options_from(self._settings())
        if o["push_enabled"] and not o["push_topic"]:
            o["push_topic"] = new_topic()
            self._save(push_topic=o["push_topic"])
        if not self._loaded:
            self._load(o)
        self._take(o)
        while self._notes:
            self._log(self._notes.popleft())
        if not o["push_enabled"]:
            self._news.reset()
            return
        if now >= self._next_look:
            begin = time.monotonic()
            self._look(o)
            self._next_look = now + max(LOOK_SECONDS, 50 * (time.monotonic() - begin))
        self._news.tick(o["push_names"])

    def options_changed(self) -> None:
        self._take(options_from(self._settings()))
        with self._cond:
            self._retry_at, self._failures, self._alarm_next = 0.0, 0, 0.0
            self._cond.notify_all()

    def notice(self, title: str, text: str) -> None:
        """A message of the program itself, such as a Steam event."""
        self.send("notice", title, text)

    def send(self, kind: str, title: str, text: str, done: Optional[Callable[[bool], None]] = None) -> bool:
        """One message of another part of the program. ``kind`` = an entry of ``TELL`` or ``OWN_SWITCH``.

        False = not wanted (push or this kind is switched off), nothing happens and ``done`` stays silent.
        Otherwise ``done`` is called once from the sending thread: True = the server has taken it,
        False = given up (refused, too old, daily limit, program closing)."""
        o = options_from(self._settings())
        if not o["push_enabled"] or kind not in (*OWN_SWITCH, *o["push_tell"]):
            return False
        self._put(Message(kind, text, title, done=done))
        return True

    def test(self) -> None:
        """At once, whatever is switched off."""
        o = options_from(self._settings())
        if not o["push_topic"]:
            o["push_topic"] = new_topic()
            self._save(push_topic=o["push_topic"])
        with self._cond:
            self._o = o
            self._retry_at, self._error = 0.0, ""
            self._queue.appendleft(Message("test", self._tr()("pp_test_text"), at=self._clock()))
            self._sending = True
            self._begin()

    def close(self, *, update: bool = False, wait: float = CLOSE_SECONDS) -> None:
        """The program ends. For an update the alarm stays: it rings when the new version never comes up."""
        o = options_from(self._settings())
        if o["push_enabled"]:
            self._news.flush(o["push_names"])
        with self._cond:
            self._closing = True
            self._alarm_want = None if update or not self._alarm_at else False
            self._alarm_next = self._retry_at = 0.0
            if self._queue or self._alarm_want is False:
                self._begin()
            thread = self._thread
            self._cond.notify_all()
        if thread is not None:
            thread.join(timeout=wait)

    def state(self) -> dict[str, Any]:
        with self._cond:
            return {"enabled": self._o["push_enabled"], "server": self._o["push_server"], "topic": self._o["push_topic"],
                    "sending": self._sending, "sent_today": self._sent if self._day == self._today() else 0,
                    "last": int(self._last), "error": self._error, "detail": self._error_detail,
                    "alarm_at": int(self._alarm_at)}

    def line(self) -> str:
        """The state in one or two sentences."""
        t, s = self._tr(), self.state()

        def clock(at: float) -> str:
            return time.strftime("%H:%M", time.localtime(at))

        if s["sending"]:
            return t("pp_state_sending")
        if s["error"]:
            return t("pp_err_" + s["error"], error=s["detail"]) if s["error"] in ("net", "http") \
                else t("pp_err_" + s["error"])
        parts = [t("pp_state_last", time=clock(s["last"]), count=s["sent_today"])] if s["last"] else []
        if not s["enabled"]:
            return parts[0] if parts else t("pp_state_off")
        if s["alarm_at"] > self._clock():
            parts.append(t("pp_state_alarm", time=clock(s["alarm_at"])))
        return " · ".join(parts) or t("pp_state_wait")

    def answer(self, encrypted: bool) -> dict[str, Any]:
        """What the phone app may know; the channel name only travels over an encrypted line."""
        s = self.state()
        out = {"enabled": s["enabled"], "server": s["server"], "state": self.line(), "error": s["error"],
               "encrypted": encrypted, "topic": s["topic"] if encrypted else ""}
        out["subscribe"] = subscribe_url(s["server"], s["topic"]) if out["topic"] else ""
        return out

    def action(self, name: str) -> Optional[dict]:
        """``push_on`` / ``push_off`` / ``push_test`` of the phone app; None = not ours."""
        if name in ("push_on", "push_off"):
            self._save(push_enabled=name == "push_on")
            if name == "push_on" and not options_from(self._settings())["push_topic"]:
                self._save(push_topic=new_topic())
            self.options_changed()
            return {"ok": True, "message": self.line()}
        if name == "push_test":
            self.test()
            return {"ok": True, "message": self._tr()("pp_state_sending")}
        return None

    # -- what is worth a message ----------------------------------------------------------------------
    def _look(self, o: dict[str, Any]) -> None:
        status = self._status()
        self._running = any(bool((status.get(m) or {}).get("running")) for m in MODES)
        self._news.look(status, o["push_tell"], o["push_collect_minutes"], o["push_names"])
        want = "offline" in o["push_tell"] and (self._running or not o["push_offline_running"])
        with self._cond:
            if want:
                self._alarm_want = True
            elif self._clock() - self._started > GRACE_SECONDS or self._alarm_next:
                self._alarm_want = False if self._alarm_at else None
            if self._alarm_want is not None:
                self._begin()

    def _put(self, message: Message) -> None:
        message.at = self._clock()
        with self._cond:
            if len(self._queue) >= 100:
                self._drop(self._queue[0])
            self._queue.append(message)
            self._begin()

    # -- the sending thread ------------------------------------------------------------------------------
    def _take(self, o: dict[str, Any]) -> None:
        with self._cond:
            home = {k: o[k] for k in ("push_server", "push_topic", "push_token")}
            moved = self._alarm_at > 0 and (home["push_server"], home["push_topic"]) != (
                self._alarm_home.get("push_server"), self._alarm_home.get("push_topic"))
            self._o = o
            if self._alarm_at and (moved or not o["push_enabled"]):
                self._alarm_want = False
                self._begin()
            if not o["push_enabled"]:
                for m in [m for m in self._queue if m.kind != "test"]:
                    self._drop(m)
                self._error = self._error if self._queue else ""

    def _begin(self) -> None:
        """Caller holds the lock."""
        if self._thread is None or not self._thread.is_alive():
            self._thread = threading.Thread(target=self._work, name="phone-push", daemon=True)
            self._thread.start()
        self._cond.notify_all()

    def _today(self) -> str:
        return time.strftime("%Y-%m-%d", time.localtime(self._clock()))

    def _alarm_due(self, now: float) -> bool:
        if self._alarm_want is None:
            return False
        return now >= self._alarm_next if self._alarm_want else self._alarm_at > 0

    def _work(self) -> None:
        idle = 0
        while True:
            with self._cond:
                now = self._clock()
                blocked = now < self._retry_at
                job = "" if blocked else "alarm" if self._alarm_due(now) else "message" if self._queue else ""
                if not job:
                    idle += 1
                    if self._closing or (idle > 60 and not self._queue and self._alarm_want is not True):
                        self._thread = None
                        return
                    self._cond.wait(1.0)
                    continue
                idle = 0
                o = dict(self._o)
                want, home = self._alarm_want, dict(self._alarm_home)
                message = self._queue[0] if job == "message" else None
            try:
                if message is not None:
                    self._send(message, o)
                elif want:
                    self._arm(o)
                else:
                    self._disarm({**o, **home})
            except PushError as exc:
                self._failed(exc, message)
            except Exception as exc:  # noqa: BLE001 - a surprise must not end the thread for good
                self._failed(PushError("http", type(exc).__name__), message)

    def _call(self, o: dict[str, Any], method: str, path: str = "", body: Optional[dict] = None) -> None:
        call(o, method, path, body, opener=self._opener, timeout=4.0 if self._closing else TIMEOUT)

    def _body(self, kind: str, text: str, o: dict[str, Any], when: float, title: str = "") -> dict[str, Any]:
        name = f"Steam Idle · {socket.gethostname()}" if o["push_pc_name"] else "Steam Idle"
        body: dict[str, Any] = {"topic": o["push_topic"], "title": (f"{name}: {title}" if title else name)[:200],
                                "message": _cut(text), "priority": priority_for(kind, o, when), "tags": [TAGS[kind]]}
        if o["push_click"]:
            body["click"] = CLICK
        return body

    def _send(self, m: Message, o: dict[str, Any]) -> None:
        now = self._clock()
        with self._cond:
            if self._day != self._today():
                self._day, self._sent = self._today(), 0
            full = self._sent >= o["push_day_max"]
            if m.kind != "test" and (now - m.at > MAX_AGE or full):
                self._drop(m)
                if full and self._error != "limit":
                    self._error, self._error_detail = "limit", ""
                    self._notes.append(self._tr()("pp_err_limit"))
                return
        text = m.text
        if m.kind != "test" and now - m.at > LATE:
            text += time.strftime(" (%H:%M)", time.localtime(m.at))
        self._call(o, "POST", body=self._body(m.kind, text, o, now, m.title))
        with self._cond:
            self._drop(m, True)
            self._sent += 1
            self._last = now
            self._good()
            self._store()

    def _arm(self, o: dict[str, Any]) -> None:
        now, minutes = self._clock(), o["push_offline_minutes"]
        rang = 0 < self._alarm_at <= now
        at = now + minutes * 60
        body = self._body("offline", self._tr()("pp_msg_offline", minutes=minutes), o, at)
        self._call(o, "POST", body={**body, "delay": f"{minutes}m", "sequence_id": ALARM_ID})
        with self._cond:
            self._alarm_at, self._alarm_next = at, now + renew_seconds(o)
            self._alarm_home = {k: o[k] for k in ("push_server", "push_topic", "push_token")}
            self._good()
            self._store()
            if rang:
                self._queue.appendleft(Message("back", self._tr()("pp_msg_back"), at=now))

    def _disarm(self, o: dict[str, Any]) -> None:
        now = self._clock()
        rang = 0 < self._alarm_at <= now
        if not rang and o["push_topic"]:
            self._call(o, "DELETE", f"{quote(o['push_topic'])}/{ALARM_ID}")
        with self._cond:
            self._alarm_at = self._alarm_next = 0.0
            self._alarm_want = None
            self._good()
            self._store()
            if rang and self._o["push_enabled"] and not self._closing:
                self._queue.appendleft(Message("back", self._tr()("pp_msg_back"), at=now))

    def _good(self) -> None:
        self._failures, self._retry_at = 0, 0.0
        self._error = self._error_detail = ""

    def _drop(self, m: Message, sent: bool = False) -> None:
        """Caller holds the lock."""
        if m in self._queue:
            self._queue.remove(m)
        if m.kind == "test":
            self._sending = False
        done, m.done = m.done, None
        if done is not None:
            try:
                done(sent)
            except Exception:  # noqa: BLE001 - its problem, not ours
                pass

    def _failed(self, exc: PushError, message: Optional[Message]) -> None:
        t = self._tr()
        with self._cond:
            fresh = self._error != exc.code
            self._error, self._error_detail = exc.code, exc.detail
            if message is not None and (message.kind == "test" or exc.code == "http"):
                self._drop(message)         # a test answers now; a refused message stays refused
            wait = QUOTA_RETRY if exc.code in ("quota", "login") else RETRY[min(self._failures, len(RETRY) - 1)]
            self._failures += 1
            self._retry_at = self._clock() + wait
            if self._closing:               # one attempt has to do
                for m in list(self._queue):
                    self._drop(m)
                self._alarm_want = None
            if fresh:
                self._notes.append(t("pp_title") + ": " + (t("pp_err_" + exc.code, error=exc.detail)
                                                           if exc.code in ("net", "http") else t("pp_err_" + exc.code)))

    # -- what outlives the program -------------------------------------------------------------------------
    def _file(self) -> str:
        """The state file; refused if a link leads out of the data folder."""
        return safe_store.inside(self._folder(), STATE_FILE_NAME)

    def _load(self, o: dict[str, Any]) -> None:
        self._loaded = True
        try:
            data = json.loads(Path(self._file()).read_text(encoding="utf-8"))
            alarm, day, sent = float(data.get("alarm_at") or 0), str(data.get("day") or ""), int(data.get("sent") or 0)
        except (OSError, ValueError, TypeError, AttributeError):
            return
        with self._cond:
            self._day, self._sent = day, max(0, sent)
            if alarm > 0 and o["push_topic"]:
                self._alarm_at = alarm
                self._alarm_home = {k: o[k] for k in ("push_server", "push_topic", "push_token")}

    def _store(self) -> None:
        try:
            safe_store.atomic_write_json(Path(self._file()),
                                  {"alarm_at": round(self._alarm_at), "day": self._day, "sent": self._sent}, keep_backup=False)
        except (OSError, RuntimeError, ValueError):
            pass            # then a restart counts from zero
