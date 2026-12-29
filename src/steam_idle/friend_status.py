"""Invisible to the Steam friends while games idle, and back again afterwards (v3.2.9).

Whoever idles 32 games shows up in the friends list with a new game every few minutes, and each start may pop up
as "is now playing" on somebody's screen. This module asks Steam for another status before the first game starts and
puts the old one back when the last one is gone. Off by default.

Analogy: a "please do not disturb" sign on the hotel door. Hung up before the vacuum cleaner starts, taken down when
it stops, and left alone if the guest has turned it round meanwhile.

* The status is set with Steam's own link ``steam://friends/status/…``. No password, no cookie, no web request.
* It is read with ``ISteamFriends::GetPersonaState`` by a short-lived worker without an AppID (``--persona``).
* What the status was before is written down first, so that a crash or a power cut cannot leave anybody invisible
  for good: the next start of the program puts it back.
* Steam decides what friends see. The hours and "recently played" on the profile have nothing to do with the status.

``tick`` belongs to the program's thread; reading and setting happen on a thread of their own. ``hold`` is asked by
the threads that start games.
"""
from __future__ import annotations

import threading
import time
from dataclasses import asdict, dataclass, replace
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

from . import safe_store, steam_state
from .debug_log import dlog_info, dlog_warn
from .pc_power import BUSY, ENDING, PAUSED, TEST, in_hours

FILE_NAME = "friend_status.json"
LINK = "steam://friends/status/{}"

ONLINE, AWAY, BUSY_STATUS, INVISIBLE, OFFLINE = "online", "away", "busy", "invisible", "offline"
BEFORE, NOTHING = "before", "nothing"
STATUSES = (INVISIBLE, OFFLINE)                             # while idling
AFTER = (BEFORE, ONLINE, AWAY, BUSY_STATUS, NOTHING)        # afterwards
PARTS = ("playtime", "achievements", "cards")
TELL = ("trouble", "all", "none")

# EPersonaState. Steam turns a person who is not at the PC to "away" or "snooze" by itself. Setting "away" by hand would
# stick even after they came back, so both are put back as "online": Steam finds "away" again on its own.
NAMES = {0: OFFLINE, 1: ONLINE, 2: BUSY_STATUS, 3: ONLINE, 4: ONLINE, 5: "trade", 6: "play", 7: INVISIBLE}
HIDDEN_CODES = (0, 7)

SWITCHES = {
    "inv_on": False,
    "inv_paused": True,             # also while the games are paused
    "inv_own": False,               # visible while the person plays a game of their own
    "inv_respect": True,            # a status changed by hand stays
    "inv_strict": False,            # rather no games than visible ones
    "inv_window": False,            # only between two hours
}
LIMITS = {                          # default, lowest, highest
    "inv_delay": (60, 0, 3600),     # seconds after the last game
    "inv_from": (8, 0, 23),
    "inv_to": (18, 0, 23),
}
CHOICES = {"inv_status": STATUSES, "inv_after": AFTER, "inv_tell": TELL}      # the first one is the default

HOLD_SECONDS = 12.0                 # so long the first game waits for the status
ASKED_SECONDS = 5.0                 # somebody wants to start a game: counts as work for this long
RETRY_SECONDS = 60.0
LOOK_SECONDS = 5.0
CHECKS = 3                          # how often Steam is asked whether it took the status
TRIES = 3                           # how often it is asked to put the old one back
LEAVE_SECONDS = 15.0                # so long another account waits for the old status to come back

IDLE, HIDING, HIDDEN, BACK, SHOWING, FAILED = "", "hiding", "hidden", "back", "showing", "failed"
WHY_UNKNOWN, WHY_REFUSED, WHY_OPEN, WHY_STUCK = "unknown", "refused", "open", "stuck"


def options_from(source: Any) -> dict[str, Any]:
    """All ``inv_*`` settings, checked. ``source`` = Settings or a dict."""
    def get(key: str, default: Any) -> Any:
        return source.get(key, default) if isinstance(source, dict) else getattr(source, key, default)

    out: dict[str, Any] = {}
    for key, default in SWITCHES.items():
        value = get(key, default)
        out[key] = value if isinstance(value, bool) else default
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(high, int(float(get(key, default)))))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    for key, allowed in CHOICES.items():
        value = get(key, allowed[0])
        out[key] = value if value in allowed else allowed[0]
    parts = get("inv_parts", list(PARTS))
    out["inv_parts"] = [p for p in PARTS if p in parts] if isinstance(parts, (list, tuple)) else list(PARTS)
    return out


@dataclass(frozen=True)
class View:
    """What the window and the phones show."""
    phase: str = IDLE
    status: str = ""                # the status Steam was asked for
    before: str = ""                # what comes back afterwards, "" = nobody knows
    sure: bool = False              # Steam has confirmed it
    why: str = ""                   # FAILED: what went wrong
    until: float = 0.0              # BACK: when, on the clock of :func:`time.monotonic`
    since: float = 0.0              # HIDDEN: Unix time
    skip: bool = False              # the person wants to be seen until this work is over


@dataclass(frozen=True)
class _Result:
    phase: str
    why: str = ""
    status: str = ""
    before: str = ""
    sure: bool = False
    yours: bool = False             # changed by hand: left alone


class Book:
    """What the status was before, per Steam account. Written before anything is changed."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def _all(self) -> dict[str, dict]:
        data = safe_store.read_json(self.path, {})
        rows = data.get("accounts") if isinstance(data, dict) else None
        return {k: v for k, v in rows.items() if isinstance(v, dict)} if isinstance(rows, dict) else {}

    def any(self) -> bool:
        return self.path.exists() and bool(self._all())

    def get(self, account: str) -> Optional[dict]:
        row = self._all().get(account)
        if row is None or row.get("set") not in STATUSES:
            return None
        before = row.get("before")
        return {"before": before if before in NAMES.values() else "", "set": row["set"]}

    def put(self, account: str, before: str, status: str) -> None:
        self._save({**self._all(), account: {"before": before, "set": status, "at": int(time.time())}})

    def drop(self, account: str) -> None:
        rows = self._all()
        if rows.pop(account, None) is not None:
            self._save(rows)

    def _save(self, rows: dict[str, dict]) -> None:
        safe_store.atomic_write_json(self.path, {"version": 1, "accounts": rows}, keep_backup=False)


class InvisibleDesk:
    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]], *, book: Book,
                 work: Callable[[], Mapping[str, str]], read: Callable[[], tuple[Optional[int], str]],
                 send: Callable[[str], None], account: Callable[[], str] = lambda: "",
                 playing: Callable[[], bool] = lambda: False, ready: Callable[[], bool] = lambda: True,
                 log: Callable[[str], None] = lambda _x: None, post: Callable[[Callable[[], None]], None] = lambda fn: fn(),
                 changed: Callable[[View], None] = lambda _v: None, desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None, clock: Callable[[], float] = time.monotonic,
                 hour: Callable[[], int] = lambda: time.localtime().tm_hour, sleep: Callable[[float], None] = time.sleep,
                 spawn: Optional[Callable[[Callable[[], None]], None]] = None) -> None:
        self._settings, self._tr, self._work, self._read, self._send = settings, tr, work, read, send
        self._account, self._playing, self._ready = account, playing, ready
        self.book, self.log, self.post, self.changed, self.desktop, self.phone = book, log, post, changed, desktop, phone
        self._clock, self._hour, self._sleep = clock, hour, sleep
        self._spawn = spawn or (lambda fn: threading.Thread(target=fn, name="friend-status", daemon=True).start())
        self._running = threading.Event()       # a thread talks to Steam right now
        self._free = threading.Event()
        self._free.set()
        self._closed = False
        self._fresh = False                 # HIDDEN was seen by this run of the program and Steam has not been away since
        self._seen_ready = False
        self._retry_at = self._look_at = self._asked_at = self._held_since = 0.0
        self._nobody = False                # no connection to Steam, so nobody sees anything
        self._own = False                   # the person plays something of their own
        self._tries = 0
        self._leaves_at = 0.0               # another account waits since then
        self._told: set[str] = set()        # one message per reason and stretch of work
        # Something is written down: the program ended without putting it back, or an update carries on right now.
        self.view = View(phase=HIDDEN) if book.any() else View()

    # -- when --------------------------------------------------------------------------------------------------
    def _applies(self, o: Mapping[str, Any]) -> bool:
        """Would a game that runs now have to be hidden?"""
        return (o["inv_on"] and not self.view.skip and not (o["inv_own"] and self._own)
                and (not o["inv_window"] or in_hours(self._hour(), o["inv_from"], o["inv_to"])))

    def _works(self, o: Mapping[str, Any], now: float) -> bool:
        counts = {BUSY, ENDING, TEST} | ({PAUSED} if o["inv_paused"] else set())
        return (any(state in counts and part in o["inv_parts"] for part, state in self._work().items())
                or bool(self._asked_at) and now - self._asked_at < ASKED_SECONDS)

    def hold(self, part: str) -> bool:
        """Any thread, before a game starts: True = not yet, the status is still being set."""
        o = options_from(self._settings())
        if (self._closed or part not in o["inv_parts"] or not self._applies(o) or self.view.phase == HIDDEN and self._fresh
                or self._nobody or not self._ready()):
            return False
        now = self._clock()
        self._asked_at = now
        if o["inv_strict"]:
            return True
        if self.view.phase == FAILED and self.view.why != WHY_STUCK:
            return False
        self._held_since = self._held_since or now
        return now - self._held_since < HOLD_SECONDS

    def wait(self, part: str, gone: Callable[[], bool] = lambda: False) -> bool:
        """The same for a thread that starts one game after the other. False = it was called off."""
        while self.hold(part):
            if gone():
                return False
            self._sleep(0.2)
        return not gone()

    # -- once a second -------------------------------------------------------------------------------------------
    def tick(self, now: float, leaving: bool = False) -> None:
        """``leaving``: another account is about to sign in; no waiting, the old status comes back while Steam still runs."""
        if not leaving:
            self._leaves_at = 0.0
        ready = self._ready()
        if not ready:
            self._seen_ready = False
            return                      # the link would start Steam
        if not self._seen_ready:        # Steam is there (again) and may have forgotten the status
            self._seen_ready, self._fresh, self._nobody, self._retry_at = True, False, False, 0.0
            if self.view.phase == IDLE and self.book.any():     # an account that is back again
                self._show(phase=HIDDEN)
        if self._running.is_set() or self._closed:
            return
        o = options_from(self._settings())
        if o["inv_on"] and o["inv_own"]:
            if now >= self._look_at:
                self._look_at, self._own = now + LOOK_SECONDS, self._playing()
        else:
            self._own = False
        works = self._works(o, now)
        if not works:
            self._held_since = 0.0
            self._told.discard(WHY_UNKNOWN)
            self._told.discard(WHY_REFUSED)
            self._told.discard(WHY_OPEN)
            if self.view.skip:
                self._show(skip=False)
        if works and leaving:
            return
        if works and self._applies(o):
            self._hide(now, o)
        else:
            self._come_back(now, o, at_once=works or leaving or not o["inv_on"])

    def returning(self) -> bool:
        """Nothing runs any more and another account wants to sign in: is the old status still on its way back?"""
        if self._closed or self.view.phase in (IDLE, FAILED) or not self._ready():
            return False
        now = self._clock()
        self._leaves_at = self._leaves_at or now
        return now - self._leaves_at < LEAVE_SECONDS

    def _hide(self, now: float, o: dict[str, Any]) -> None:
        self._tries = 0
        if self.view.phase in (HIDDEN, BACK) and self._fresh and self.view.status == o["inv_status"]:
            self._held_since = 0.0
            self._show(phase=HIDDEN, until=0.0)
            return
        if now < self._retry_at:
            return
        again = self.view.phase == FAILED and self.view.why != WHY_STUCK
        kept = self._fresh or self.view.phase == HIDDEN and bool(self.view.status)      # this run wrote the old status down
        self._show(phase=HIDING, status=o["inv_status"], until=0.0)
        if not (again or kept or self._nobody):
            self.log(self._tr()("inv_log_hide", status=self._name(o["inv_status"])))
        self._start(lambda: self._do_hide(o, kept), lambda r: self._hidden(r, o, quiet=kept))

    def _come_back(self, now: float, o: dict[str, Any], at_once: bool) -> None:
        view = self.view
        if view.phase == FAILED and view.why != WHY_STUCK:
            self._retry_at = 0.0
            self._show(phase=IDLE, why="", status="", before="", sure=False)
            return
        if view.phase == HIDDEN:
            self._show(phase=BACK, until=now + (0 if at_once else o["inv_delay"]))
        elif view.phase == BACK and at_once:
            self._show(until=min(view.until, now))
        if self.view.phase == BACK and now >= max(self.view.until, self._retry_at):
            self._show(phase=SHOWING, until=0.0)
            self._start(lambda: self._do_back(o), lambda r: self._shown(r, o))

    def _start(self, job: Callable[[], _Result], then: Callable[[_Result], None]) -> None:
        self._running.set()
        self._free.clear()

        def work() -> None:
            try:
                result = job()
            except Exception as exc:  # noqa: BLE001 - whatever happens with the status, the games go on
                dlog_warn("friends", f"status: {exc.__class__.__name__}: {exc}")
                result = _Result(FAILED, WHY_OPEN)

            def done() -> None:
                self._running.clear()
                then(result)
            self._free.set()
            self.post(done)

        self._spawn(work)

    # -- on a thread of its own ------------------------------------------------------------------------------------
    def _ask(self) -> tuple[Optional[int], str]:
        code, state = self._read()
        for _n in range(2):
            if code != 0:
                break
            self._sleep(1.0)            # right after its start Steam may not have the friends yet and says "offline"
            code, state = self._read()
        return code, state

    def _set(self, status: str, hidden: bool) -> Optional[bool]:
        """Sends the link and looks whether it worked. None = Steam does not tell."""
        self._send(status)
        for _n in range(CHECKS):
            self._sleep(1.0)
            code, _state = self._read()
            if code is None:
                return None
            if (code in HIDDEN_CODES) == hidden:
                return True
        return False

    def _do_hide(self, o: Mapping[str, Any], kept: bool) -> _Result:
        account, status = self._account(), o["inv_status"]
        row = self.book.get(account)
        code, state = self._ask()
        if state not in (*steam_state.READY, steam_state.UNKNOWN):
            return _Result(IDLE)        # no Steam to ask: the next second tries again
        before = row["before"] if row else ""
        if code is not None and code not in HIDDEN_CODES and not (kept and before):
            before = NAMES.get(code, ONLINE)
        if code in HIDDEN_CODES and row is None:
            self.book.put(account, NAMES[code], status)
            return _Result(HIDDEN, status=status, before=NAMES[code], sure=True)      # was hidden before we came
        if not before and o["inv_after"] == BEFORE and code is None:
            return _Result(FAILED, WHY_UNKNOWN)     # nobody could put it back
        self.book.put(account, before, status)      # first the note, then the change
        if code is not None and NAMES.get(code) == status:
            return _Result(HIDDEN, status=status, before=before, sure=True)
        try:
            worked = self._set(status, True)
        except OSError as exc:
            dlog_warn("friends", f"link: {exc}")
            self.book.drop(account)
            return _Result(FAILED, WHY_OPEN)
        if worked is False:
            self.book.drop(account)
            return _Result(FAILED, WHY_REFUSED)
        return _Result(HIDDEN, status=status, before=before, sure=bool(worked))

    def _do_back(self, o: Mapping[str, Any]) -> _Result:
        account = self._account()
        row = self.book.get(account)
        if row is None:
            return _Result(IDLE)        # another account signed in: its status is none of our business
        code, state = self._ask()
        if state not in (*steam_state.READY, steam_state.UNKNOWN):
            return _Result(BACK)
        if o["inv_respect"] and code is not None and code not in HIDDEN_CODES:
            self.book.drop(account)
            return _Result(IDLE, yours=True)
        target = (row["before"] or ONLINE) if o["inv_after"] == BEFORE else o["inv_after"]
        if target == NOTHING or code is not None and NAMES.get(code) == target:
            self.book.drop(account)
            return _Result(IDLE)
        try:
            worked = self._set(target, target in STATUSES)
        except OSError as exc:
            dlog_warn("friends", f"link: {exc}")
            worked = False
        if worked is False:
            return _Result(FAILED, WHY_STUCK, status=target)
        self.book.drop(account)
        return _Result(IDLE, status=target)

    # -- back on the program's thread -------------------------------------------------------------------------------
    def _hidden(self, r: _Result, o: Mapping[str, Any], quiet: bool) -> None:
        t = self._tr()
        self._nobody = r.phase == IDLE
        if r.phase == IDLE:
            self._retry_at = self._clock() + RETRY_SECONDS / 4
        if r.phase == HIDDEN:
            self._fresh, self._held_since = True, 0.0
            dlog_info("friends", f"hidden: {r.status}, before {r.before or '?'}, sure {r.sure}")
            text = t("inv_log_hidden", status=self._name(r.status))
            if not quiet:
                self.log(text if r.sure else f"{text} {t('inv_unsure')}")
                self._note(text, o, trouble=False)
        elif r.phase == FAILED:
            self._retry_at = self._clock() + RETRY_SECONDS
            if r.why not in self._told:
                self._told.add(r.why)
                text = t("inv_why_" + r.why)
                if o["inv_strict"]:
                    text += " " + t("inv_wait")
                self.log("⚠ " + text)
                self._note(text, o, trouble=True)
        self._show(phase=r.phase, why=r.why, before=r.before, sure=r.sure, status=r.status or self.view.status,
                   since=time.time() if r.phase == HIDDEN else 0.0)

    def _shown(self, r: _Result, o: Mapping[str, Any]) -> None:
        t = self._tr()
        if r.phase == BACK:             # Steam is not there: it stays written down
            self._retry_at = self._clock() + RETRY_SECONDS
            self._show(phase=BACK)
            return
        if r.phase == FAILED:
            self._tries += 1
            if self._tries < TRIES:
                self._retry_at = self._clock() + RETRY_SECONDS
                self._show(phase=BACK)
                return
            self.book.drop(self._account())
            text = t("inv_why_stuck", status=self._name(r.status or ONLINE))
            self.log("⚠ " + text)
            self._note(text, o, trouble=True)
            self._tries, self._fresh, self._retry_at = 0, False, 0.0
            self._show(phase=FAILED, why=WHY_STUCK, status=r.status, before="", sure=False, since=0.0)
            return
        self._tries, self._fresh, self._retry_at = 0, False, 0.0
        if r.yours:
            self.log(t("inv_log_yours"))
        elif r.status:
            text = t("inv_log_back", status=self._name(r.status))
            self.log(text)
            self._note(text, o, trouble=False)
        self._show(phase=IDLE, why="", status="", before="", sure=False, since=0.0)

    def _name(self, status: str) -> str:
        return self._tr()("inv_s_" + (status if status in (*STATUSES, AWAY, BUSY_STATUS) else ONLINE))

    def _note(self, text: str, o: Mapping[str, Any], trouble: bool) -> None:
        if o["inv_tell"] == "all" or trouble and o["inv_tell"] == "trouble":
            title = self._tr()("inv_title")
            self.desktop(title, text)
            self.phone(title, text)

    def _show(self, **values: Any) -> None:
        view = replace(self.view, **values)
        if view != self.view:
            self.view = view
            self.changed(view)

    # -- buttons and phones ------------------------------------------------------------------------------------------
    def skip(self, on: bool = True) -> None:
        """Visible again until the work that runs now is over, or hidden again."""
        self._retry_at = 0.0
        self._show(skip=on)

    def options_changed(self) -> None:
        self._look_at = self._retry_at = 0.0
        if self.view.phase == FAILED and self.view.why == WHY_STUCK:
            self._show(phase=IDLE, why="", status="")

    def state_text(self) -> str:
        """One line for the window: am I hidden right now?"""
        t, view = self._tr(), self.view
        if view.phase == FAILED:
            return t("inv_why_" + view.why, **({"status": self._name(view.status)} if view.why == WHY_STUCK else {}))
        if view.phase in (HIDDEN, BACK) and view.status:
            text = t("inv_st_hidden", status=self._name(view.status))
            if view.phase == BACK:
                return f"{text} {t('inv_st_back', seconds=max(0, int(view.until - self._clock() + 0.999)))}"
            return text if view.sure else f"{text} {t('inv_unsure')}"
        if view.phase in (HIDING, HIDDEN, SHOWING, BACK):
            return t("inv_st_busy")
        if view.skip:
            return t("inv_st_skip")
        return t("inv_st_idle" if options_from(self._settings())["inv_on"] else "inv_st_off")

    def for_phone(self) -> dict[str, Any]:
        """The block ``invisible`` of the details."""
        row = asdict(self.view)
        until, since = row.pop("until"), row.pop("since")
        return {"on": options_from(self._settings())["inv_on"], **row, "phase": self.view.phase or "idle", "since": int(since),
                "left": max(0, int(until - self._clock())) if self.view.phase == BACK else 0}

    def action(self, action: str) -> dict:
        """What a phone may ask for: ``inv_show``, ``inv_hide``."""
        if action not in ("inv_show", "inv_hide"):
            return {"ok": False, "error": "unknown action"}
        if not options_from(self._settings())["inv_on"]:
            return {"ok": False, "error": self._tr()("inv_st_off")}
        self.skip(action == "inv_show")
        return {"ok": True, "message": self._tr()("inv_st_skip" if action == "inv_show" else "inv_st_idle")}

    # -- the end -------------------------------------------------------------------------------------------------------
    def close(self, update: bool = False, wait: float = 8.0) -> None:
        """The program ends. After an update the games carry on, and so does the sign on the door."""
        if self._closed:
            return
        self._closed = True
        busy = self._running.is_set()
        if update or not self._ready() or not busy and self.view.phase in (IDLE, FAILED):
            return
        o = options_from(self._settings())

        def work() -> None:
            self._free.wait(wait)
            try:
                self._do_back(o)        # if this does not make it in time, the next start does it
            except Exception as exc:  # noqa: BLE001 - never in the way of the end
                dlog_warn("friends", f"status at the end: {exc.__class__.__name__}: {exc}")

        thread = threading.Thread(target=work, name="friend-status-end", daemon=True)
        thread.start()
        thread.join(wait)
