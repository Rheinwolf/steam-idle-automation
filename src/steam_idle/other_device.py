"""Pause while you play on another device (v3.9.5, idea 5 of the checklist).

:mod:`play_detect` sees games on this PC only. This module asks Steam what the
account plays elsewhere (Steam Deck, laptop, second PC), from two sources:

``profile``
    ``ISteamUser/GetPlayerSummaries`` with the Web API key: the one game the
    Steam profile shows. The games this tool idles show up there as well, so a
    game counts only when neither this tool nor this PC ran it recently.
``devices``
    ``IClientCommService`` with the Steam login the app already has: every
    signed-in Steam client with its name and running games. This PC is left
    out, so even a game that is idled here counts when it runs on the Deck.

No answer is never read as "not playing": an error neither pauses nor resumes
until ``error_minutes`` are over.
"""

from __future__ import annotations

import base64
import json
import os
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import play_detect, safe_store
from .debug_log import dlog_debug

SUMMARY_URL = "https://api.steampowered.com/ISteamUser/GetPlayerSummaries/v2/"
CLIENT_COMM_URL = "https://api.steampowered.com/IClientCommService/{method}/v1/"
TOKEN_URL = "https://steamcommunity.com/pointssummary/ajaxgetasyncconfig"

SOURCES = ("profile", "devices")
MODES = ("playtime", "achievements", "cards")
ACTIONS = ("pause", "notify")
OWN_GRACE_SECONDS = 300.0  # the Steam profile lags behind a stopped game
OWN_FILE_NAME = "own_games.json"   # shared with the Flutter app
CHECK_MIN, CHECK_MAX, CHECK_DEFAULT = 30, 1800, 60
MAX_DEVICES = 10
TIMEOUT = 15.0

# Source states shown by the "Check now" button.
OK, OFF, NO_KEY, NO_LOGIN, HIDDEN, DENIED, ERROR = "ok", "off", "no_key", "no_login", "hidden", "denied", "error"


@dataclass(frozen=True)
class Hit:
    appid: int          # 0 = a non-Steam game
    name: str = ""
    device: str = ""    # "" = only the profile knows
    source: str = "profile"


@dataclass
class Device:
    name: str
    os: str = ""
    here: bool = False
    reachable: bool = True
    games: list[tuple[int, str]] = field(default_factory=list)


@dataclass
class Result:
    hits: list[Hit] = field(default_factory=list)
    states: dict[str, str] = field(default_factory=dict)
    devices: list[Device] = field(default_factory=list)
    partial: bool = False  # a device that counts did not say what it runs

    @property
    def answered(self) -> set[str]:
        return {s for s, state in self.states.items()
                if state == OK and not (s == "devices" and self.partial)}


class Denied(Exception):
    """Steam refused the login or key."""


# -- options -----------------------------------------------------------------
def _clamp(value: object, low: int, high: int, default: int) -> int:
    try:
        return max(low, min(high, int(float(str(value).replace(",", ".")))))
    except (TypeError, ValueError, OverflowError):
        return default


def parse_names(value: object) -> list[str]:
    parts = value if isinstance(value, (list, tuple)) else str(value or "").replace(";", ",").split(",")
    out: list[str] = []
    for part in parts:
        name = str(part).strip()
        if name and name.casefold() not in {n.casefold() for n in out}:
            out.append(name)
    return out[:50]


def options_from(settings: Any) -> dict[str, Any]:
    """The config.json values, cleaned (same keys and limits as in the Flutter app)."""
    modes = getattr(settings, "other_device_modes", None)
    action = getattr(settings, "other_device_action", "pause")
    return {
        "other_device_enabled": getattr(settings, "other_device_enabled", True) is not False,
        "other_device_action": action if action in ACTIONS else "pause",
        "other_device_modes": [m for m in MODES if m in modes] if isinstance(modes, (list, tuple)) else list(MODES),
        "other_device_profile": getattr(settings, "other_device_profile", True) is not False,
        "other_device_devices": getattr(settings, "other_device_devices", True) is not False,
        "other_device_check_seconds": _clamp(getattr(settings, "other_device_check_seconds", CHECK_DEFAULT),
                                             CHECK_MIN, CHECK_MAX, CHECK_DEFAULT),
        "other_device_resume_minutes": _clamp(getattr(settings, "other_device_resume_minutes", 2), 0, 240, 2),
        "other_device_error_minutes": _clamp(getattr(settings, "other_device_error_minutes", 15), 0, 1440, 15),
        "other_device_nonsteam": getattr(settings, "other_device_nonsteam", False) is True,
        "other_device_skip_devices": parse_names(getattr(settings, "other_device_skip_devices", [])),
    }


# -- Steam answers -----------------------------------------------------------
def _split_gameid(raw: object) -> Optional[int]:
    """AppID of a ``gameid``; 0 for non-Steam shortcuts, ``None`` when nothing runs."""
    try:
        gid = int(str(raw))
    except (TypeError, ValueError):
        return None
    if gid <= 0:
        return None
    return gid if gid < 0x80000000 else 0


def parse_summary(payload: Any, steam_id: str) -> tuple[str, Optional[tuple[int, str]]]:
    """``(state, game)`` from GetPlayerSummaries. A private profile is ``HIDDEN``, not "no game"."""
    try:
        players = payload["response"]["players"]
        player = next(p for p in players if str(p.get("steamid")) == str(steam_id))
    except (KeyError, TypeError, StopIteration, AttributeError):
        return ERROR, None
    appid = _split_gameid(player.get("gameid"))
    if appid is not None:
        return OK, (appid, str(player.get("gameextrainfo") or ""))
    return (OK if player.get("communityvisibilitystate") == 3 else HIDDEN), None


def parse_sessions(payload: Any) -> list[tuple[str, str, str]]:
    """``(instance id, machine name, OS)`` of every signed-in Steam client."""
    body = payload.get("response") if isinstance(payload, dict) else None
    rows = body.get("sessions") if isinstance(body, dict) else None
    out = []
    for row in rows if isinstance(rows, list) else []:
        if isinstance(row, dict) and row.get("client_instanceid"):
            out.append((str(row["client_instanceid"]), str(row.get("machine_name") or ""),
                        str(row.get("os_name") or "")))
    return out


def parse_running(payload: Any) -> Optional[list[tuple[int, str]]]:
    """Running games in a GetClientInfo answer; ``None`` when the client did not answer."""
    body = payload.get("response") if isinstance(payload, dict) else None
    info = body.get("client_info") if isinstance(body, dict) else None
    if not isinstance(info, dict) or not info:
        return None
    rows = info.get("running_games")
    out = []
    for row in rows if isinstance(rows, list) else []:
        appid = _split_gameid(row.get("appid")) if isinstance(row, dict) else None
        if appid is not None:
            out.append((appid, str(row.get("extra_info") or "")))
    return out


def token_from_login(value: str, now: Optional[float] = None) -> str:
    """The access token inside ``steamLoginSecure`` (``steamid||token``), "" when missing or expired."""
    raw = urllib.parse.unquote((value or "").strip())
    token = raw.split("||", 1)[1] if "||" in raw else ""
    parts = token.split(".")
    if len(parts) != 3:
        return ""
    try:
        claims = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
        expires = float(claims.get("exp", 0))
    except (ValueError, TypeError, AttributeError):
        return ""
    return token if not expires or expires > (time.time() if now is None else now) else ""


def _get_json(opener: Callable[..., Any], url: str, params: dict[str, str]) -> Any:
    req = urllib.request.Request(url + ("?" + urllib.parse.urlencode(params) if params else ""),
                                 headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    try:
        with opener(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            raise Denied(str(exc.code)) from None
        raise


# -- asking ------------------------------------------------------------------
def is_this_pc(name: str, host: str) -> bool:
    """Steam reports the computer name; Windows may cut it to 15 characters."""
    a, b = name.strip().casefold(), host.strip().casefold().split(".")[0]
    return bool(a and b) and (a.split(".")[0] == b or (len(b) > 15 and a == b[:15]) or (len(a) > 15 and b == a[:15]))


def host_name() -> str:
    return os.environ.get("COMPUTERNAME", "") or socket.gethostname()


class OwnMemory:
    """AppIDs this tool or this PC ran within the last ``OWN_GRACE_SECONDS``.

    With ``path`` the list survives a restart (v4.1.5): right after an update or a change of the window
    the Steam profile still shows a game the previous program ran. Without this note the new program
    took it for a game on another device and stopped everything.
    """

    def __init__(self, clock: Optional[Callable[[], float]] = None, path: Optional[Callable[[], Path]] = None) -> None:
        self.clock = clock or (time.time if path else time.monotonic)
        self._path = path
        self._seen: dict[int, float] = {}
        self._lock = threading.Lock()

    def add(self, appids: Iterable[int]) -> None:
        now = self.clock()
        with self._lock:
            self._seen.update((appid, now) for appid in appids)

    def current(self) -> set[int]:
        stored, now = self._stored(), self.clock()
        with self._lock:
            for appid, at in stored.items():
                self._seen[appid] = max(at, self._seen.get(appid, at))
            self._seen = {a: t for a, t in self._seen.items() if 0 <= now - t <= OWN_GRACE_SECONDS}
            return set(self._seen)

    def _stored(self) -> dict[int, float]:
        if self._path is None:
            return {}
        raw = safe_store.read_json(self._path(), {}, expect=dict, recover=False)
        return {int(a): float(t) for a, t in raw.items()
                if a.isdigit() and isinstance(t, (int, float)) and not isinstance(t, bool)}

    def save(self) -> None:
        """For the next start; what the other program noted meanwhile stays."""
        if self._path is None:
            return
        self.current()
        with self._lock:
            data = {str(a): round(t, 1) for a, t in sorted(self._seen.items())}
        try:
            safe_store.atomic_write_json(self._path(), data, keep_backup=False)
        except (OSError, safe_store.StoreError) as exc:
            dlog_debug("app", f"other device: own games could not be noted ({exc.__class__.__name__})")


class Prober:
    """Asks both sources once. Runs on a worker thread; never raises."""

    def __init__(self, opener: Callable[..., Any] = urllib.request.urlopen,
                 community: Optional[Callable[[str, str], Callable[..., Any]]] = None,
                 local: Callable[[], set[int]] = play_detect.running_appids,
                 host: Optional[str] = None, memory: Optional[OwnMemory] = None) -> None:
        self.opener = opener
        self.community = community
        self.local = local
        self.host = host_name() if host is None else host
        self.memory = memory or OwnMemory()

    def probe(self, opts: dict[str, Any], *, api_key: str, steam_id: str, sessionid: str = "",
              login_secure: str = "", ours: Iterable[int] = (), ignored: Iterable[int] = ()) -> Result:
        res = Result()
        self.memory.add(ours)
        skip = set(play_detect.DEFAULT_IGNORED) | set(ignored)
        nonsteam = opts["other_device_nonsteam"]
        profile_game: Optional[tuple[int, str]] = None

        if not opts["other_device_profile"]:
            res.states["profile"] = OFF
        elif len(api_key.strip()) != 32 or not steam_id.strip().isdigit():
            res.states["profile"] = NO_KEY
        else:
            res.states["profile"], profile_game = self._guard(
                lambda: parse_summary(_get_json(self.opener, SUMMARY_URL,
                                                {"key": api_key.strip(), "steamids": steam_id.strip()}),
                                      steam_id.strip()), "profile")

        if not opts["other_device_devices"]:
            res.states["devices"] = OFF
        elif not login_secure.strip():
            res.states["devices"] = NO_LOGIN
        else:
            res.states["devices"], devices = self._guard(lambda: self._devices(sessionid, login_secure), "devices")
            res.devices = devices or []

        # Read this PC last: a game started here a second ago must not look like another device.
        try:
            self.memory.add(self.local())
        except Exception:  # noqa: BLE001 - registry trouble: nothing to report
            pass
        self.memory.save()
        own = self.memory.current()

        if profile_game is not None:
            appid, name = profile_game
            # The profile does not say where a non-Steam game runs; only the device list does.
            if appid and appid not in own and appid not in skip:
                res.hits.append(Hit(appid, name))

        self._mark_here(res.devices, own)
        known_here = any(d.here for d in res.devices)
        skip_names = {n.casefold() for n in opts["other_device_skip_devices"]}
        skipped_games: set[int] = set()
        for dev in res.devices:
            if dev.here:
                continue
            if dev.name.casefold() in skip_names:
                skipped_games |= {a for a, _ in dev.games}
                continue
            for appid, name in dev.games:
                if appid in skip or (appid == 0 and not nonsteam) or (not known_here and appid in own):
                    continue
                res.hits.append(Hit(appid, name, dev.name, "devices"))
        # A game on a device that does not count must not come back through the profile.
        res.hits = [h for h in res.hits if h.source != "profile" or h.appid not in skipped_games]
        named = {h.appid for h in res.hits if h.source == "devices"}
        res.hits = [h for h in res.hits if h.source == "devices" or h.appid not in named]
        res.partial = any(not d.reachable and not d.here and d.name.casefold() not in skip_names
                          for d in res.devices)
        return res

    @staticmethod
    def _guard(fn: Callable[[], tuple[str, Any]], source: str) -> tuple[str, Any]:
        try:
            return fn()
        except Denied:
            return DENIED, None
        except Exception as exc:  # noqa: BLE001 - network, proxy, broken JSON
            # Never the exception text: it may contain the address with the key.
            dlog_debug("app", f"other device: {source} gave no answer ({exc.__class__.__name__})")
            return ERROR, None

    def _mark_here(self, devices: list[Device], own: set[int]) -> None:
        for dev in devices:
            dev.here = is_this_pc(dev.name, self.host)
        if not any(d.here for d in devices):
            match = [d for d in devices if own & {a for a, _ in d.games}]
            if len(match) == 1 and len(own & {a for a, _ in match[0].games}) > 1:
                match[0].here = True  # renamed PC: the client that runs several of our games

    def _devices(self, sessionid: str, login_secure: str) -> tuple[str, list[Device]]:
        token = token_from_login(login_secure)
        try:
            if not token:
                raise Denied("no token")
            payload = self._comm("GetAllClientLogonInfo", token)
        except Denied:
            token = self._community_token(sessionid, login_secure)
            payload = self._comm("GetAllClientLogonInfo", token)
        devices = []
        for instance, name, os_name in parse_sessions(payload)[:MAX_DEVICES]:
            dev = Device(name or "?", os_name)
            try:
                games = parse_running(self._comm("GetClientInfo", token, client_instanceid=instance))
            except (Denied, OSError, ValueError):
                games = None
            dev.reachable = games is not None
            dev.games = games or []
            devices.append(dev)
        return OK, devices

    def _comm(self, method: str, token: str, **params: str) -> Any:
        return _get_json(self.opener, CLIENT_COMM_URL.format(method=method), {"access_token": token, **params})

    def _community_token(self, sessionid: str, login_secure: str) -> str:
        """A fresh web token from the community site, for logins whose own token the API refuses."""
        if self.community is None:
            raise Denied("no community session")
        try:
            data = _get_json(self.community(sessionid, login_secure), TOKEN_URL, {})
        except ValueError:  # the sign-in page instead of JSON: the login has expired
            raise Denied("signed out") from None
        token = data.get("data", {}).get("webapi_token") if isinstance(data, dict) and isinstance(
            data.get("data"), dict) else ""
        if not token:
            raise Denied("no token")
        return str(token)


# -- deciding ----------------------------------------------------------------
class Watcher:
    """Turns answers into ``"pause"``, ``"resume"``, ``"give_up"`` or ``""``."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self.clock = clock
        self.reset()

    def reset(self) -> None:
        self.active = False
        self.hits: list[Hit] = []
        self._triggers: set[str] = set()
        self._quiet_since: Optional[float] = None
        self._silent_since: Optional[float] = None

    def update(self, res: Result, resume_minutes: int, error_minutes: int) -> str:
        now = self.clock()
        if res.hits:
            self._quiet_since = self._silent_since = None
            self.hits = list(res.hits)
            self._triggers = {h.source for h in res.hits}
            if not self.active:
                self.active = True
                return "pause"
            return ""
        if not self.active:
            return ""
        if self._triggers <= res.answered:
            self._silent_since = None
            if self._quiet_since is None:
                self._quiet_since = now
            if now - self._quiet_since >= resume_minutes * 60:
                self.reset()
                return "resume"
            return ""
        # the source that saw the game does not answer: unknown, so keep waiting
        self._quiet_since = None
        if self._silent_since is None:
            self._silent_since = now
        if error_minutes and now - self._silent_since >= error_minutes * 60:
            self.reset()
            return "give_up"
        return ""
