"""Every paired phone by itself: who it is, what it may do, and how it is signed off (v2.5.7).

Up to v2.5.6 all phones shared one pairing code. Whoever knew it was in, and the only way to get rid of one
phone was "New code", which threw all of them out. Now the code in the QR code only opens the door:

* A phone app that comes in with it makes a secret of its own (256 random bits) and leaves it here (:meth:`Phones.join`).
  From then on it signs its requests with that one, so it can be told apart, get rights of its own and be
  signed off without touching the others. Phones that were paired before do that by themselves.
* Browsers and older apps go on with the shared code. They are one row of the list, because nobody can tell them apart.
* The rights are checked here for every request, not in the app: ``read`` looks, ``control`` steers this PC,
  ``admin`` manages the other phones as well.
* A phone that was signed off is remembered for a while with its secret, for one purpose only: to tell it so.
* v2.7.2: a phone that cannot reach this PC in the home network (a VPN, or it is somewhere else) comes in with an
  invitation (:meth:`Phones.invite`) through the mailbox. It is a key for joining and for nothing else, only for a few
  minutes and a set number of phones. The shared code is not part of it.
* v2.8.8: an admin phone may make such an invitation too. It says what the new phone may do, but never "admin", and
  it is void as soon as the phone that made it is no admin any more.

Everything is stored in one encrypted setting (``remote_phones``). Fields this version does not know are kept.
"""
from __future__ import annotations

import base64
import datetime
import hashlib
import hmac
import json
import re
import secrets
import threading
import time
from typing import Any, Callable, Iterable, NamedTuple, Optional

from . import remote_tls

READ, CONTROL, ADMIN = ROLES = ("read", "control", "admin")
SHARED = "shared"                       # the row of the shared code; no phone gets this id
WAYS = ("home", "tailscale", "cloudflare", "other")
MAX_PHONES = 32
MAX_OUT = 32
OUT_SECONDS = 90 * 86400
SAVE_SECONDS = 600.0                    # "last seen" alone is not worth a write more often than that
JOIN_PER_MINUTE = 10
NAME_MAX = 40
SWITCHES = {"remote_relay_admin": True, "remote_read_log": True, "remote_control_login": True, "remote_control_settings": True, "remote_sync_phones": True, "remote_phone_note": True,
            "remote_relay_pair": True, "remote_patch_show": True}
AWAY_MAX = 3650
FRIENDS = ("all", "control", "admin", "off")       # which phones see the comparison with friends (v3.2.1)
PAID = "admin"                                      # … and what was paid for the games (v3.3.0): one's own money, so few at first
FRIEND_ACH = ("same", *FRIENDS)                    # … and that of the achievements (v3.2.6); same = as for the hours
NUMBERS = {"remote_away_days": (0, 0, AWAY_MAX), "remote_invite_minutes": (10, 1, 1440), "remote_invite_phones": (1, 1, MAX_PHONES),
           "remote_patch_days": (90, 0, AWAY_MAX)}
_ID_LETTERS = "abcdefghijklmnopqrstuvwxyz0123456789"
_SECRET = re.compile(r"[-_A-Za-z0-9]{42}[AEIMQUYcgkosw048]")       # 32 bytes, base64url


class Who(NamedTuple):
    """Who asks. ``id`` is "" for the shared code."""
    id: str
    role: str
    name: str = ""


class Key(NamedTuple):
    """What the road needs to know about a phone (``remote_relay``)."""
    id: str
    secret: str
    out: bool = False                   # signed off: it only gets told so


class Invite(NamedTuple):
    """What opens the door for a new phone on the road; ``left`` = how many more it lets in."""
    id: str
    key: str
    until: int
    left: int
    role: str = CONTROL                 # what a phone that comes in with it may do
    by: str = ""                        # the admin phone that made it, "" = this PC

    @property
    def road(self) -> str:
        """Its name for :func:`road_name` and :func:`road_access`; no phone has such an id."""
        return "invite|" + self.id


class PhoneError(Exception):
    """``code`` is the end of a text key ``ph_err_…``, ``status`` the HTTP answer."""

    def __init__(self, code: str, status: int = 400) -> None:
        super().__init__(code)
        self.code, self.status = code, status


def may(role: str, need: str) -> bool:
    return role in ROLES and ROLES.index(role) >= ROLES.index(need)


def rights_from(source: Any) -> dict[str, Any]:
    """The settings of the phone list without the list, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    out["remote_friends"] = who if (who := get("remote_friends", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_wishes"] = who if (who := get("remote_wishes", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_saves"] = who if (who := get("remote_saves", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_level"] = who if (who := get("remote_level", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_steam_check"] = who if (who := get("remote_steam_check", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_room"] = who if (who := get("remote_room", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_diary"] = who if (who := get("remote_diary", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_trophies"] = who if (who := get("remote_trophies", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_pile"] = who if (who := get("remote_pile", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_downloads"] = who if (who := get("remote_downloads", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_gone"] = who if (who := get("remote_gone", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_addons"] = who if (who := get("remote_addons", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_cloud"] = who if (who := get("remote_cloud", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_mods"] = who if (who := get("remote_mods", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_launch"] = who if (who := get("remote_launch", FRIENDS[1])) in FRIENDS else FRIENDS[1]
    out["remote_players"] = who if (who := get("remote_players", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_jotter"] = who if (who := get("remote_jotter", FRIENDS[1])) in FRIENDS else FRIENDS[1]
    out["remote_shops"] = who if (who := get("remote_shops", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_companions"] = who if (who := get("remote_companions", FRIENDS[1])) in FRIENDS else FRIENDS[1]
    out["remote_shots"] = who if (who := get("remote_shots", FRIENDS[0])) in FRIENDS else FRIENDS[0]
    out["remote_shot_pics"] = who if (who := get("remote_shot_pics", FRIENDS[-1])) in FRIENDS else FRIENDS[-1]
    out["remote_paid"] = who if (who := get("remote_paid", PAID)) in FRIENDS else PAID
    out["remote_friend_achievements"] = who if (who := get("remote_friend_achievements", FRIEND_ACH[0])) in FRIEND_ACH else FRIEND_ACH[0]
    out["remote_night"] = who if (who := get("remote_night", FRIEND_ACH[0])) in FRIEND_ACH else FRIEND_ACH[0]
    out["remote_new_role"] = READ if get("remote_new_role", CONTROL) == READ else CONTROL
    for key, (default, low, high) in NUMBERS.items():
        try:
            out[key] = max(low, min(int(get(key, default)), high))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    return out


def options_from(source: Any) -> dict[str, Any]:
    """All settings of this module, checked, for ``config``."""
    text = source.get("remote_phones", "") if isinstance(source, dict) else getattr(source, "remote_phones", "")
    return {**rights_from(source), "remote_phones": dump(parse(text)) if text else ""}


JOINERS = "\u200c\u200d"  # not "printable" to Python, but part of 👨‍👩‍👧 and of می‌خواهم


def clean_name(text: Any, limit: int = NAME_MAX) -> str:
    """One line without control characters or direction marks. The joiners stay: they hold an emoji family together and
    shape Persian words, and only at the ends they would be invisible."""
    words = re.sub(r"\s+", " ", str(text or ""))
    ends = " " + JOINERS
    return "".join(ch for ch in words if ch.isprintable() or ch in JOINERS).strip(ends)[:limit].strip(ends)


def clean_patch(text: Any) -> str:
    """The day of Android's security update as Android writes it ("2026-12-05"), "" = none or no such day (v2.9.4)."""
    if not isinstance(text, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return ""
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return ""
    return text


def patch_of(row: dict[str, Any], options: dict[str, Any], today: Optional[datetime.date] = None) -> tuple[str, bool]:
    """What the list shows: the day ("" = nothing to show) and whether it is so long ago that it should catch the eye."""
    day = clean_patch(row.get("patch")) if options["remote_patch_show"] else ""
    if not day:
        return "", False
    age = ((today or datetime.date.today()) - datetime.date.fromisoformat(day)).days
    return day, 0 < options["remote_patch_days"] < age


def valid_secret(text: Any) -> bool:
    return isinstance(text, str) and bool(_SECRET.fullmatch(text))


# -- the key to the mailbox, one for each phone --------------------------------------------------------------
def road_name(ident: str) -> str:
    """16 hex digits under which the mailbox knows a phone; they say nothing about it."""
    return hashlib.sha256(b"sia-relay-name|" + ident.encode("utf-8")).hexdigest()[:16]


def road_access(access: str, ident: str) -> str:
    """The phone's key to the mailbox: its name there and a proof the mailbox can check by itself."""
    name = bytes.fromhex(road_name(ident))
    proof = hmac.new(access.encode("ascii"), b"sia-relay-phone-v2|" + name, hashlib.sha256).digest()[:24]
    return base64.urlsafe_b64encode(name + proof).decode("ascii")[:43]


# -- storage -------------------------------------------------------------------------------------------------
def _empty() -> dict[str, Any]:
    return {"v": 1, "phones": [], "out": [], "salt": "", "box": 0, "shared": {}, "invite": {}}


def _times(raw: Any) -> dict[str, int]:
    if not isinstance(raw, dict):
        return {}
    return {way: int(raw[way]) for way in WAYS if isinstance(raw.get(way), (int, float)) and 0 < raw[way] < 1e11}


def _invitation(raw: Any) -> dict[str, Any]:
    """The stored invitation, {} = none or broken."""
    if not isinstance(raw, dict) or not re.fullmatch(r"[a-z0-9]{12}", str(raw.get("id"))) or not valid_secret(raw.get("key")) \
            or any(type(raw.get(key)) is not int or not 0 < raw[key] < 1e11 for key in ("until", "max")):
        return {}
    used = raw.get("used")
    raw = {key: value for key, value in raw.items() if key != "role" or value in (READ, CONTROL)}
    return {**raw, "used": [u for u in used if isinstance(u, str)] if isinstance(used, list) else []}


def parse(text: Any) -> dict[str, Any]:
    """The stored list; whatever is broken in it is left out."""
    try:
        raw = json.loads(text) if text else {}
    except (TypeError, ValueError, RecursionError):
        raw = {}
    raw = raw if isinstance(raw, dict) else {}
    data = {**raw, **_empty()}
    seen: set[str] = {"", SHARED}
    for part in ("phones", "out"):
        rows = raw.get(part)
        for row in rows if isinstance(rows, list) else []:
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or row["id"] in seen \
                    or not re.fullmatch(r"[a-z0-9]{8,32}", row["id"]) or not valid_secret(row.get("secret")):
                continue
            seen.add(row["id"])
            row = dict(row)
            if part == "phones":
                row["role"] = row.get("role") if row.get("role") in ROLES else READ
                row["seen"] = _times(row.get("seen"))
                row["paired"] = int(row["paired"]) if isinstance(row.get("paired"), (int, float)) else 0
                for key in ("name", "alias", "model", "os", "app"):
                    row[key] = clean_name(row.get(key))
                row["patch"] = clean_patch(row.get("patch"))
            else:
                row["time"] = int(row["time"]) if isinstance(row.get("time"), (int, float)) else 0
            data[part].append(row)
    del data["phones"][MAX_PHONES:], data["out"][:-MAX_OUT]
    data["salt"] = raw["salt"] if isinstance(raw.get("salt"), str) and re.fullmatch(r"[0-9a-f]{32}", raw["salt"]) else ""
    data["box"] = raw["box"] if isinstance(raw.get("box"), int) and 0 < raw["box"] < 10000 else 0
    shared = raw.get("shared")
    data["shared"] = {**shared, "seen": _times(shared.get("seen"))} if isinstance(shared, dict) else {"seen": {}}
    data["invite"] = _invitation(raw.get("invite"))
    return data


def dump(data: dict[str, Any]) -> str:
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def secrets_in(text: Any) -> list[str]:
    """For the log, which blacks them out."""
    data = parse(text)
    return [p["secret"] for p in data["phones"] + data["out"]] + ([data["invite"]["key"]] if data["invite"] else [])


# -- the list ------------------------------------------------------------------------------------------------
class Phones:
    """Asked by the web server's threads, changed from anywhere, stored by :meth:`tick` in the program's own thread.

    ``save`` takes the settings to store. ``renew`` is called with a new pairing code and pairing secret when the
    shared code has to go; the program stores them and gives them to the running server.
    ``on_out`` holds functions that are told the ids of phones that were just signed off.
    """

    def __init__(self, settings: Callable[[], Any], save: Callable[..., None],
                 renew: Callable[[], None] = lambda: None, *, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._save, self._renew, self._clock = settings, save, renew, clock
        self._lock = threading.RLock()
        self._text = str(getattr(settings(), "remote_phones", "") or "")
        self._data = parse(self._text)
        self._dirty, self._touched, self._saved = False, False, 0.0
        self._joins: list[float] = []
        self.on_out: list[Callable[[list[str]], None]] = []
        self.on_new: list[Callable[[dict[str, Any]], None]] = []
        self.version = 0                # grows with every change except "last seen"

    # -- the program's thread
    def tick(self, now: Optional[float] = None) -> None:
        """Once a second: takes over a list from outside, stores what changed."""
        now = self._clock() if now is None else now
        days = self.options()["remote_away_days"]
        if days:
            with self._lock:
                late = [p["id"] for p in self._data["phones"] if self._last(p) < now - days * 86400]
            if late:
                self.sign_off(late)
        self._shared_role()
        with self._lock:
            if self._data["invite"] and self._data["invite"]["until"] <= now:
                self._data["invite"] = {}
                self._changed()
            text = str(getattr(self._settings(), "remote_phones", "") or "")
            if not self._dirty and text != self._text:
                self._text, self._data, self._touched = text, parse(text), False
                self.version += 1
                return
            if not self._dirty and not (self._touched and now - self._saved >= SAVE_SECONDS):
                return
            self._text, self._dirty, self._touched, self._saved = dump(self._data), False, False, now
            text = self._text
        self._save(remote_phones=text)

    def _shared_role(self) -> None:
        """The shared code may do more than before: phones with fewer rights know it, so it has to be a new one."""
        role = self.role_of_shared()
        with self._lock:
            before = self._data["shared"].get("role")
            if role == before:
                return
            self._data["shared"]["role"] = role
            self._changed()
            around = before in ROLES and not may(before, role) and any(not may(p["role"], role) for p in self._data["phones"])
        if around:
            self.renew_shared()

    def close(self) -> None:
        with self._lock:
            self._dirty = self._dirty or self._touched
        self.tick()

    def _changed(self) -> None:
        self._dirty = True
        self.version += 1

    # -- who is asking
    def options(self) -> dict[str, Any]:
        return rights_from(self._settings())

    def known(self, ident: str) -> bool:
        with self._lock:
            return self._find(ident) is not None

    def role_of_shared(self) -> str:
        return str(self.options()["remote_new_role"])

    def shared(self) -> Who:
        return Who("", self.role_of_shared())

    def who(self, ident: str) -> Optional[Who]:
        """The phone as it is now, None = it was signed off."""
        with self._lock:
            phone = self._find(ident)
        return Who(phone["id"], phone["role"], phone["alias"] or phone["name"]) if phone is not None else None

    def check(self, ident: str, code: str) -> tuple[Optional[Who], bool]:
        """(who, False) = fine, (None, True) = it is that phone, but it was signed off, (None, False) = wrong."""
        with self._lock:
            phone, gone = self._find(ident), self._find(ident, "out")
        if phone is not None and remote_tls.otp_matches(code, phone["secret"]):
            return Who(phone["id"], phone["role"], phone["alias"] or phone["name"]), False
        return None, gone is not None and remote_tls.otp_matches(code, gone["secret"])

    def _find(self, ident: str, part: str = "phones") -> Optional[dict[str, Any]]:
        return next((p for p in self._data[part] if p["id"] == ident), None)

    def secret_of(self, ident: str) -> str:
        """Also of a phone that was signed off: it may still check that it talks to the right PC."""
        with self._lock:
            found = self._find(ident) or self._find(ident, "out")
            return str(found["secret"]) if found else ""

    def keys(self) -> tuple[Key, ...]:
        with self._lock:
            return tuple(Key(p["id"], p["secret"]) for p in self._data["phones"]) \
                + tuple(Key(p["id"], p["secret"], True) for p in self._data["out"])

    def touch(self, ident: str, way: str) -> None:
        """A phone (or, with "", somebody with the shared code) has just asked."""
        if way not in WAYS:
            return
        with self._lock:
            row = self._find(ident) if ident else self._data["shared"]
            if row is not None:
                row.setdefault("seen", {})[way] = int(self._clock())
                self._touched = True

    # -- joining
    def join(self, body: dict[str, Any], who: Who) -> dict[str, Any]:
        """A phone leaves its own secret; the answer is its row. The same secret again is the same phone."""
        secret = body.get("secret")
        if not valid_secret(secret):
            raise PhoneError("invalid")
        facts = {key: clean_name(body.get(key)) for key in ("name", "model", "os", "app")}
        facts["patch"] = clean_patch(body.get("patch"))
        with self._lock:
            now = self._clock()
            same = next((p for p in self._data["phones"] if hmac.compare_digest(p["secret"], str(secret))), None)
            if who.id and (same is None or same["id"] != who.id):
                raise PhoneError("invalid", 403)            # a phone with a key of its own cannot bring in others
            if same is None:
                self._joins = [t for t in self._joins if now - 60 < t <= now]
                if len(self._joins) >= JOIN_PER_MINUTE:
                    raise PhoneError("busy", 429)
                if len(self._data["phones"]) >= MAX_PHONES:
                    raise PhoneError("full", 409)
                self._joins.append(now)
                # a phone that comes back with the right code is a new one, its old entry has done its job
                self._data["out"] = [p for p in self._data["out"] if p["secret"] != secret]
                same = {"id": self._new_id(), "secret": secret, "alias": "", "role": who.role if who.role != ADMIN else CONTROL,
                        "paired": int(now), "seen": {}}
                self._data["phones"].append(same)
                fresh = True
            else:
                fresh = False
            if fresh or any(same.get(key) != value for key, value in facts.items() if value):
                same.update({key: value or same.get(key, "") for key, value in facts.items()})
                self._changed()
            row = self._row(same)
        if fresh:
            for fn in list(self.on_new):
                fn(row)
        return row

    # -- joining on the road (v2.7.2)
    def invite(self, role: str = "", minutes: Any = None, count: Any = None, by: str = "") -> Invite:
        """A new invitation; the one before is void. What is not said comes from the settings."""
        if role not in ("", READ, CONTROL):     # a photo of the QR code must not make anybody an admin
            raise PhoneError("invalid")
        given = {key: value for key, value in (("remote_invite_minutes", minutes), ("remote_invite_phones", count)) if value is not None}
        o = {**self.options(), **{key: rights_from(given)[key] for key in given}}
        with self._lock:
            if by and not may(str((self._find(by) or {}).get("role")), ADMIN):
                raise PhoneError("unknown", 404)        # signed off a moment ago
            self._data["invite"] = {"id": self._new_id(), "key": secrets.token_urlsafe(32), "max": o["remote_invite_phones"],
                                    "until": int(self._clock()) + 60 * o["remote_invite_minutes"], "used": [], "role": role, "by": by}
            self._changed()
        found = self.invited()
        if found is None:
            raise PhoneError("invite", 410)
        return found

    def invited(self) -> Optional[Invite]:
        """The invitation that is valid now. It stays until its time is over even when nobody else may come in with
        it: the answer to a phone can get lost on the way, and then it asks again."""
        with self._lock:
            i = self._data["invite"]
            if not i or not self.options()["remote_relay_pair"] or self._clock() >= i["until"]:
                return None
            return Invite(i["id"], i["key"], i["until"], max(0, i["max"] - len(i["used"])),
                          i.get("role") or self.role_of_shared(), str(i.get("by") or ""))

    def end_invite(self) -> None:
        with self._lock:
            if self._data["invite"]:
                self._data["invite"] = {}
                self._changed()

    def _end_invite_of(self, idents: Iterable[str]) -> None:
        """The phones that made it may not do so any more."""
        if self._data["invite"].get("by") and self._data["invite"]["by"] in idents:
            self._data["invite"] = {}

    def redeem(self, ident: str, body: dict[str, Any]) -> dict[str, Any]:
        """:meth:`join` with an invitation. The same phone may repeat it, another one only while there is room."""
        if not valid_secret(body.get("secret")):
            raise PhoneError("invalid")
        mark = hashlib.sha256(b"sia-invite|" + body["secret"].encode("ascii")).hexdigest()[:16]
        with self._lock:
            found, used = self.invited(), self._data["invite"].get("used", [])
            if found is None or found.id != ident or (mark not in used and not found.left):
                raise PhoneError("invite", 410)
            row = self.join(body, Who("", found.role))
            if mark not in used:
                used.append(mark)
                self._changed()
        return row

    def _new_id(self) -> str:
        while True:
            ident = "".join(secrets.choice(_ID_LETTERS) for _ in range(12))
            if self._find(ident) is None and self._find(ident, "out") is None:
                return ident

    # -- managing
    @staticmethod
    def _last(phone: dict[str, Any]) -> int:
        return max([phone.get("paired") or 0, *(phone.get("seen") or {}).values()])

    def _row(self, p: dict[str, Any]) -> dict[str, Any]:
        seen = dict(p.get("seen") or {})
        way = max(seen, key=lambda w: seen[w]) if seen else ""
        return {"id": p["id"], "name": p["alias"] or p["name"] or p["model"] or "?", "own_name": p["name"], "model": p["model"],
                "os": p["os"], "patch": p["patch"], "app": p["app"], "role": p["role"], "paired": p["paired"], "seen": seen.get(way, 0), "way": way}

    def rows(self) -> list[dict[str, Any]]:
        """All phones with a key of their own, the one that asked last first."""
        with self._lock:
            return sorted((self._row(p) for p in self._data["phones"]), key=lambda r: (-r["seen"], r["name"].lower()))

    def shared_row(self) -> dict[str, Any]:
        """Browsers and older apps; ``seen`` 0 = nobody used the shared code since it exists."""
        with self._lock:
            seen = dict(self._data["shared"].get("seen") or {})
        way = max(seen, key=lambda w: seen[w]) if seen else ""
        return {"id": SHARED, "role": self.role_of_shared(), "seen": seen.get(way, 0), "way": way}

    def rename(self, ident: str, name: str) -> None:
        with self._lock:
            phone = self._need(ident)
            name = clean_name(name)
            phone["alias"] = "" if name == phone["name"] else name
            self._changed()

    def set_role(self, ident: str, role: str) -> bool:
        """True = the shared code was renewed: this phone came in with it and could go around its new rights."""
        if role not in ROLES:
            raise PhoneError("invalid")
        with self._lock:
            phone = self._need(ident)
            if phone["role"] == role:
                return False
            around = not may(role, phone["role"]) and not may(role, self.role_of_shared())
            phone["role"] = role
            if role != ADMIN:
                self._end_invite_of([ident])
            self._changed()
        if around:
            self.renew_shared()
        return around

    def _need(self, ident: str) -> dict[str, Any]:
        phone = self._find(ident)
        if phone is None:
            raise PhoneError("unknown", 404)
        return phone

    def sign_off(self, idents: Iterable[str], *, renew: bool = True) -> list[str]:
        """Signs phones off and renews the shared code, which they know as well. All others stay."""
        wanted, now = set(idents), int(self._clock())
        with self._lock:
            gone = [p for p in self._data["phones"] if p["id"] in wanted]
            if gone:
                self._data["phones"] = [p for p in self._data["phones"] if p["id"] not in wanted]
                old = [p for p in self._data["out"] if p["time"] > now - OUT_SECONDS]
                self._data["out"] = (old + [{"id": p["id"], "secret": p["secret"], "time": now} for p in gone])[-MAX_OUT:]
                self._end_invite_of([p["id"] for p in gone])
                self._changed()
        ids = [p["id"] for p in gone]
        if ids:
            if renew:
                self.renew_shared()
            for fn in list(self.on_out):
                fn(ids)
        return ids

    def renew_shared(self) -> None:
        """A new shared code: browsers and older apps have to be paired again, phones with a key of their own do not."""
        self._forget_shared()
        self._renew()

    def _forget_shared(self) -> None:
        with self._lock:
            self._data["salt"] = secrets.token_hex(16)
            self._data["shared"] = {**self._data["shared"], "seen": {}}
            self._data["invite"] = {}       # whoever has to stay outside may have seen it
            self._changed()

    def sign_off_all(self, *, renew: bool = True) -> list[str]:
        """"New code": everybody has to be paired again. ``renew`` False = the caller sets the new code itself."""
        with self._lock:
            ids = [p["id"] for p in self._data["phones"]]
        out = self.sign_off(ids, renew=False)
        self._forget_shared()
        if renew:
            self._renew()
        return out

    def manage(self, do: str, ident: str, body: dict[str, Any]) -> None:
        """What the window, the command line and an admin phone may ask for; raises :class:`PhoneError`."""
        if do == "rename":
            self.rename(ident, str(body.get("name") or ""))
        elif do == "role":
            self.set_role(ident, str(body.get("role") or ""))
        elif do != "remove":
            raise PhoneError("invalid")
        elif ident == SHARED:
            self.renew_shared()
        elif not self.sign_off([ident]):
            raise PhoneError("unknown", 404)

    # -- the way on the road
    def box_version(self, version: int) -> None:
        """What the mailbox said about itself."""
        with self._lock:
            if version != self._data["box"]:
                self._data["box"] = version
                self._changed()

    def road_access(self, access: str, ident: str, legacy: Callable[[str], str]) -> str:
        """The key to the mailbox for this phone. A mailbox before version 3 only knows one for all."""
        with self._lock:
            box, salt = self._data["box"], self._data["salt"]
        if box < 3 or (not ident and not salt):
            return legacy(access)
        return road_access(access, ident or SHARED + "|" + salt)

    def road_list(self) -> dict[str, list[str]]:
        """Whom the mailbox lets in, and whom it tells that they were signed off."""
        with self._lock:
            salt, invite = self._data["salt"], self.invited()
            return {"ok": [road_name(p["id"]) for p in self._data["phones"]]
                    + [road_name(SHARED + "|" + salt) if salt else "legacy"] + ([road_name(invite.road)] if invite else []),
                    "out": [road_name(p["id"]) for p in self._data["out"]]}
