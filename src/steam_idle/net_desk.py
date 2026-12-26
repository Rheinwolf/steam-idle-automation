"""Internet watch behind a window or the server (v4.8.9): notices an outage, and compares with Steam afterwards.

The rules are in :mod:`net_watch`. Only the engine's thread changes anything here; looking for the line and
asking Steam happens on threads of their own.
"""
from __future__ import annotations

import threading
import time
from dataclasses import replace
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, library, net_watch as nw, safe_store
from .debug_log import dlog_debug, dlog_warn
from .eta import format_eta_duration
from .freepackages import internet_available
from .net_history import NetHistory

STATE_FILE = "net_watch.json"
SECOND_LOOK = 10.0          # seconds until a failed look is confirmed
FIRST_ASK = 60.0            # Steam needs a moment after the line is back
ASK_EVERY = 180.0
NUDGE_AFTER = 900.0         # achievements Steam's server does not know by then are sent once more
SAVE_EVERY = 60.0
SHOW_DAYS = 7               # so long the phone may still ask for the last report

Unlocks = dict[int, tuple[str, int]]        # AppID -> name, unlocked achievements


def ask_steam(s: cfg.Settings, appids: Iterable[int]) -> dict[int, tuple[int, int]]:
    """Steam's hours land in :func:`net_watch.note_minutes`; the achievement counts come back."""
    folder = library.find_steam_folder(s.steam_path)
    steam_id = s.steam_id.strip() or library.detect_local_steam_id(folder)
    if not s.api_key.strip() or not steam_id:
        return {}
    library.fetch_owned_games(s.api_key, steam_id, free_sub=True)
    ids = list(appids)
    return library.fetch_achievement_progress(s.api_key, steam_id, ids, steam_path=s.steam_path,
                                              server_only=True) if ids else {}


class NetDesk:
    """``running()``: AppID -> name of all games Steam has accepted; ``unlocks()``: achievements as the app knows
    them; ``waiting()``: Free Packages has something to do. ``gone()``/``back()`` tell the owner about the line,
    ``again(minutes, appids)`` lets it catch up on what did not arrive and returns whether it does."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 running: Callable[[], Mapping[int, str]], unlocks: Callable[[], Unlocks] = dict,
                 waiting: Callable[[], bool] = lambda: False,
                 gone: Callable[[], None] = lambda: None, back: Callable[[], None] = lambda: None,
                 again: Callable[[Mapping[int, int], list[int]], bool] = lambda _m, _a: False,
                 changed: Callable[[], None] = lambda: None, desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str], None] = lambda _t, _x: None, blocked: Callable[[], bool] = lambda: False,
                 history: Optional[NetHistory] = None, probe: Optional[Callable[[], bool]] = None, ask: Callable[..., Any] = ask_steam,
                 clock: Callable[[], float] = time.time, sleep: Callable[[float], None] = time.sleep) -> None:
        self._settings, self._tr, self.log, self.post = settings, tr, log, post
        self._running, self._unlocks, self._waiting = running, unlocks, waiting
        self._gone_hook, self._back_hook, self._again, self.changed = gone, back, again, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._probe = probe or (lambda: internet_available())
        self._ask, self.clock, self._sleep = ask, clock, sleep
        self.history = history
        self.meter = nw.Meter()
        self.report: Optional[nw.Report] = None
        self.offline = False
        self.checked = 0.0
        self.busy = False               # looking for the line
        self._asking = False
        self._gone_at = 0.0
        self._before: Unlocks = {}
        self._waiters: list[tuple[Callable[[], None], Callable[[], None]]] = []
        self._last: Optional[tuple[float, float]] = None
        self._next = self._next_ask = self._next_save = 0.0
        self._path: Any = None

    # -- questions ---------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return nw.options_from(self._settings())

    @property
    def watching(self) -> bool:
        """During an outage and until the comparison is through, Steam's numbers are late for a known reason."""
        return self.offline or (self.report is not None and self.report.state == nw.CHECKING)

    def seconds(self) -> float:
        """Length of the outage so far."""
        done = self.report.seconds if self.report is not None else 0.0
        return done + (max(0.0, self.clock() - self._gone_at) if self.offline else 0.0)

    def lines(self) -> list[str]:
        """For the settings."""
        t = self._tr()
        if not self.options()["net_watch"]:
            return [t("net_state_off")]
        if self.offline:
            return [t("net_state_offline", clock=format_eta_duration(t, self.seconds()))]
        when = time.strftime("%H:%M", time.localtime(self.checked))
        out = [t("net_state_online", time=when) if self.checked else t("net_state_wait")]
        if self.report is not None and not self.report.seen:
            numbers = self.report.numbers()
            out += ["", f"{t(numbers['title'])} ({time.strftime('%d.%m. %H:%M', time.localtime(self.report.start))})",
                    *self._list(numbers)]
        return out

    def _list(self, numbers: Mapping[str, Any]) -> list[str]:
        t, marks = self._tr(), {"ok": "✓", nw.WAITING: "…", nw.MISSING: "✗", nw.UNSURE: "?", "info": "•"}
        return ["• " + t("net_off_for", clock=format_eta_duration(t, numbers["seconds"])),
                *(f"{marks.get(mark, '•')} " + t(key, games=n, count=n, minutes=n) for mark, key, n in numbers["lines"])]

    def status(self) -> dict[str, Any]:
        """For the phone and the AI interface."""
        opts, r = self.options(), self.report
        state = "off" if not opts["net_watch"] else "offline" if self.offline else \
            "checking" if self.watching else "online"
        fresh = r is not None and not r.seen and (r.state != nw.DONE or self.clock() - r.end < SHOW_DAYS * 86400)
        return {"state": state, "seconds": int(self.seconds()) if self.offline else 0, "checked": int(self.checked),
                "check_minutes": opts["net_check_minutes"], "board": opts["net_board"],
                "report": r.numbers() if r is not None and fresh and not self.offline else None}

    # -- on the owner's thread ---------------------------------------------------------------
    def tick(self, now: float) -> None:
        """``now``: monotonic seconds. The wall clock is looked at as well: one of them runs on while the PC sleeps."""
        self._load()
        opts, wall = self.options(), self.clock()
        last, self._last = self._last, (now, wall)
        gap = max(now - last[0], wall - last[1]) if last is not None else 0.0
        if not opts["net_watch"]:
            if self.offline:
                self._over()
            self.report = None
            return
        if self.blocked():
            return
        running = self._running()
        self.meter.tick(running, gap)
        self._drain()
        if self.offline and self.report is not None:
            self.report.ran(running, gap)
            if now >= self._next_save:
                self._next_save = now + SAVE_EVERY
                self._save()
        if now >= self._next or gap > nw.GAP_SECONDS:       # after sleeping, the network needs a look first
            self.check(now)
        if self.report is not None and self.report.state == nw.CHECKING and not self.offline and now >= self._next_ask:
            self._compare(now)

    @property
    def unread(self) -> bool:
        """There is a finished report nobody has marked as read."""
        return self.report is not None and self.report.state == nw.DONE and not self.report.seen

    def mark_read(self, ident: int = 0) -> bool:
        """The message about an outage goes away, here and on every phone. ``ident``: the one that was read, 0 = the last."""
        if self.report is None or not self.unread or ident not in (0, self.report.id):
            return False
        self.report.seen = True
        self._save()
        self.changed()
        return True

    def open_parts(self) -> list[int]:
        """Outages of the history whose comparison is not through."""
        r = self.report
        return list(r.parts) if r is not None and r.state != nw.DONE else []

    def options_changed(self) -> None:
        self._next = 0.0
        self.changed()

    def forget(self) -> None:
        """Another Steam account: nothing measured so far belongs to it."""
        self.meter, self.report = nw.Meter(), None
        if self.offline:
            self._over()
        self._save()
        self.changed()

    def explain(self, online: Callable[[], None], offline: Callable[[], None]) -> None:
        """Something could not reach a server. ``offline`` runs when that is the PC's own line, else ``online``."""
        if not self.options()["net_watch"] or self.blocked():
            online()
        elif self.offline:
            offline()
        else:
            self._waiters.append((online, offline))
            self.check()

    def check(self, now: Optional[float] = None) -> bool:
        """Look for the internet once, on its own thread."""
        if self.busy:
            return False
        self._next = (time.monotonic() if now is None else now) + self.options()["net_check_minutes"] * 60
        self.busy = True
        since, sure = self.clock(), self.offline

        def look() -> bool:
            try:
                return bool(self._probe())
            except Exception as exc:  # noqa: BLE001 - no answer is an answer here
                dlog_warn("net", f"look failed: {exc.__class__.__name__}")
                return False

        def work() -> None:
            ok = look()
            if not ok and not sure:             # one hiccup is no outage
                self._sleep(SECOND_LOOK)
                ok = look()
            self.post(lambda: self._looked(ok, since))

        threading.Thread(target=work, name="net-watch", daemon=True).start()
        return True

    def _looked(self, ok: bool, since: float) -> None:
        self.busy = False
        self.checked = self.clock()
        if not self.options()["net_watch"]:
            ok = True
        elif ok and self.offline:
            self._returned()
        elif not ok and not self.offline:
            self._lost_line(since)
        waiters, self._waiters = self._waiters, []
        for online, offline in waiters:
            (online if ok else offline)()
        self.changed()

    # -- the outage --------------------------------------------------------------------------
    def _lost_line(self, since: float) -> None:
        opts, t, running = self.options(), self._tr(), self._running()
        self.offline, self._gone_at = True, since
        if self.report is None or self.report.state != nw.CHECKING:     # else: the same story goes on
            self.report = nw.Report(id=int(since), start=int(since))
        self.report.state = nw.OFFLINE
        self.report.key = bool(self._settings().api_key.strip())
        self.report.free = self.report.free or bool(self._waiting())
        self._before = self._unlocks()
        self.log(t("net_log_gone", games=len(running), minutes=opts["net_check_minutes"]))
        self._save()
        self._gone_hook()

    def _over(self) -> None:
        self.offline, self._before = False, {}
        self._back_hook()

    def _returned(self) -> None:
        opts, t, now, r = self.options(), self._tr(), self.clock(), self.report
        assert r is not None
        r.seconds += max(0.0, now - self._gone_at)
        r.end = int(now)
        for appid, (name, count) in self._unlocks().items():
            had = self._before.get(appid)
            if had is not None and count > had[1]:
                r.unlocked(appid, name, count - had[1], count)
        clock = format_eta_duration(t, r.seconds)
        self.log(t("net_log_short", clock=clock))
        short = r.seconds < opts["net_min_minutes"] * 60
        if self.history is not None and self.history.add(self._gone_at, now, seconds=now - self._gone_at, games=len(r.games), short=short):
            r.parts.append(int(self._gone_at))
        self._over()
        if short:
            self.report = None
        else:
            compare = opts["net_compare"]
            if opts["net_note_back"]:
                self._note(t("net_back_title"), t("net_back_text" if compare else "net_back_plain", clock=clock,
                                                  games=len(r.games)), opts)
            if compare:
                r.begin(self.meter)
                r.state, r.deadline = nw.CHECKING, now + opts["net_compare_minutes"] * 60
                self._next_ask = time.monotonic() + FIRST_ASK if self._last is None else self._last[0] + FIRST_ASK
            else:
                self.report = None
        self._save()

    # -- the comparison ----------------------------------------------------------------------
    def _drain(self) -> None:
        answers = nw.take_minutes()
        if not answers:
            return
        s, now = self._settings(), self.clock()
        own = {s.steam_id.strip()}
        if any(steam_id not in own for steam_id, _m in answers):
            own.add(library.detect_local_steam_id(library.find_steam_folder(s.steam_path)) or "")
        for steam_id, minutes in answers:
            if steam_id and steam_id in own:
                self.meter.answer(minutes, now)

    def _compare(self, now: float) -> None:
        r = self.report
        if self._asking or r is None:
            return
        self._next_ask, self._asking = now + ASK_EVERY, True
        s, ids = replace(self._settings()), list(r.ach)

        def work() -> None:
            try:
                counts: Any = self._ask(s, ids)
            except Exception as exc:  # noqa: BLE001 - a failed look must not stop later ones
                dlog_warn("net", f"Steam did not answer: {exc.__class__.__name__}")
                counts = {}
            self.post(lambda: self._answered(r, counts))

        threading.Thread(target=work, name="net-compare", daemon=True).start()

    def _answered(self, r: nw.Report, counts: Mapping[int, tuple[int, int]]) -> None:
        self._asking = False
        if r is not self.report or r.state != nw.CHECKING or self.offline:
            return
        self._drain()
        now, opts = self.clock(), self.options()
        r.key = bool(self._settings().api_key.strip())
        r.steam_hours(self.meter, r.end)
        r.steam_unlocks(counts)
        if not r.judge(now):
            late = r.lost_unlocks()
            if late and opts["net_catch_up"] and not r.nudged and now - r.end >= NUDGE_AFTER:
                r.nudged = True
                self._again({}, late)
            self._save()
            self.changed()
            return
        lost, late = r.lost(), [a for a in r.lost_unlocks() if r.ach[a].state == nw.MISSING]
        if opts["net_catch_up"] and (lost or late):
            r.caught_up = bool(self._again(lost, late))
        r.state = nw.DONE
        self._judged(r)
        dlog_debug("net", "compared: " + ", ".join(
            f"{a}:{g.state}/{g.missing} before={g.before} after={g.after} n={g.moves}" for a, g in r.games.items()))
        t, numbers = self._tr(), r.numbers()
        rows = self._list(numbers)
        self.log("📶 " + t(numbers["title"]) + ": " + " · ".join(rows))
        if opts["net_note_result"]:
            self._note(t(numbers["title"]), "\n".join(rows), opts)
        self._save()
        self.changed()

    def _judged(self, r: nw.Report) -> None:
        if self.history is not None and r.parts:
            self.history.judged(r.parts, r.verdict, r.numbers()["missing_minutes"])

    def _note(self, title: str, text: str, opts: Mapping[str, Any]) -> None:
        if opts["net_desktop"]:
            self.desktop(title, text)
        if opts["net_phone"]:
            self.phone(title, text)
        self.out(title, text)

    # -- net_watch.json ----------------------------------------------------------------------
    def _load(self) -> None:
        path = cfg.DATA_DIR / STATE_FILE
        if path == self._path:
            return
        first, self._path = self._path is None, path
        if not first:                   # only the data folder moved
            return
        data = safe_store.read_json(path, {}, expect=dict) or {}
        self.report = nw.Report.load(data.get("report"))
        if self.report is None:
            return
        if self.report.state != nw.DONE:
            self.meter.load(data.get("meter"))
        if self.history is not None and self.report.state != nw.OFFLINE and not self.report.parts and self.report.end:
            r = self.report                 # from before v5.2.3: the history starts with it
            if self.history.add(r.start, r.end, seconds=r.seconds, games=len(r.games)):
                r.parts = [int(r.start)]
                if r.state == nw.DONE:
                    self._judged(r)
                self._save()
        if self.report.state == nw.OFFLINE:     # the program ended meanwhile; the next look tells
            try:
                self._gone_at = float(data["gone_at"])
            except (TypeError, ValueError, KeyError):
                self._gone_at = float(self.report.start)
            self.offline = True

    def _save(self) -> None:
        r = self.report
        data = {"report": r.data() if r is not None else None, "gone_at": self._gone_at if self.offline else 0,
                "meter": self.meter.state(r.games) if r is not None and r.state != nw.DONE else {}}
        try:
            safe_store.atomic_write_json(cfg.DATA_DIR / STATE_FILE, data)
        except OSError as exc:
            dlog_warn("net", f"state not saved: {exc.__class__.__name__}")
