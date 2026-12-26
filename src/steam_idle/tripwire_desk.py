"""Tripwire behind a window or the server (v4.3.7): asks Steam now and then, tells what :mod:`tripwire` finds."""
from __future__ import annotations

import threading
import time
from dataclasses import replace
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, library, problems, safe_store, tripwire as tw
from .debug_log import dlog_debug, dlog_warn
from .eta import format_eta_duration

STATE_FILE = "tripwire.json"
MAX_NAMES = 5
FIXED = 20                                  # repairs to look back on
WORTH_IT = 5                                # minutes; less is only Steam's delay
NEAR_OUTAGE = 900                           # seconds between an outage and the moment Steam stopped counting
Answer = tuple[str, dict[int, int]]         # SteamID64, AppID -> minutes


ACTIONS = ("tripwire_fix", "tripwire_check", "tripwire_auto", "tripwire_ignore")


class NoKey(Exception):
    """Without a Web API key there is nothing to compare with."""


def ask_steam(s: cfg.Settings) -> Answer:
    """Steam's own minutes. The numbers of the local client count as well: a rise in either is a counted minute."""
    if not s.api_key.strip():
        raise NoKey
    folder = library.find_steam_folder(s.steam_path)
    steam_id = s.steam_id.strip() or library.detect_local_steam_id(folder)
    if not steam_id:
        raise NoKey
    minutes = {g.appid: g.playtime_minutes for g in library.fetch_owned_games(s.api_key, steam_id, free_sub=True)}
    for appid, local in library.read_local_playtimes(folder, steam_id).items():
        if appid in minutes:
            minutes[appid] = max(minutes[appid], local)
    return steam_id, minutes


class TripwireDesk:
    """``running()``: playtime games Steam has accepted; ``shown()``: AppID -> (name, hours in the app);
    ``restart(appids)`` starts games again and returns how many; ``catch_up({appid: Steam's minutes})`` counts from
    there and returns the games that now play the rest; ``store(key=value)`` saves settings. All but ``ask`` run on the owner's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 running: Callable[[], Iterable[int]], shown: Callable[[], Mapping[int, tuple[str, float]]],
                 restart: Callable[[list[int]], int],
                 catch_up: Callable[[dict[int, int]], set[int]] = lambda _m: set(),
                 outages: Callable[[], list[dict[str, Any]]] = list, store: Callable[..., None] = lambda **_v: None,
                 changed: Callable[[], None] = lambda: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str], None] = lambda _t, _x: None,
                 blocked: Callable[[], bool] = lambda: False, paused: Callable[[], bool] = lambda: False,
                 ask: Callable[[cfg.Settings], Answer] = ask_steam, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post = settings, tr, log, post
        self._running, self._shown, self._restart, self.changed = running, shown, restart, changed
        self._catch_up, self._outages, self._store = catch_up, outages, store
        self.desktop, self.phone, self.blocked, self._ask, self.clock = desktop, phone, blocked, ask, clock
        self.out = out              # Discord and the others (v4.9.8), with a switch of their own
        self.paused = paused                # v4.8.9: an outage explains late numbers, net_desk.py looks after them
        self.watch: Optional[tw.Watch] = None
        self.state = "idle"                 # off | idle | wait | no_key | error | ok | bad
        self.checked = 0.0
        self.games = 0
        self.problems: tuple[int, ...] = ()
        self.busy = False
        self.running_now: set[int] = set()
        self._account = ""
        self._path = None
        self._last: Optional[tuple[float, float]] = None
        self._next = 0.0
        self.fixed: list[dict[str, Any]] = []       # newest first: appid, name, minutes, at, restart, ok
        self.unknown: list[str] = []        # running games Steam has no number for (tools, some free games)
        self._names: dict[int, str] = {}
        self.view: dict[str, Any] = self.status()       # for a window on another thread

    def _news(self) -> None:
        self.view = self.status()
        self.changed()

    # -- questions ---------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return tw.options_from(self._settings())

    def lines(self) -> list[str]:
        t = self._tr()
        state = self.state if self.options()["tripwire"] else "off"
        when = time.strftime("%H:%M", time.localtime(self.checked))
        out = [t("tw_state_" + state, time=when, games=self.games, count=len(self.problems))]
        if self.watch is not None and self.watch.learned >= 1:
            out.append(t("tw_learned", minutes=round(self.watch.learned)))
        return out

    def status(self) -> dict[str, Any]:
        """For the phone and the AI interface."""
        opts, cases = self.options(), self.cases()
        return {"state": self.state if opts["tripwire"] else "off", "checked": int(self.checked),
                "games": self.games, "problems": list(self.problems),
                "learned_minutes": round(self.watch.learned) if self.watch is not None else 0,
                # v5.2.4
                "wait_minutes": round(self.watch.limit(opts)) if self.watch is not None else opts["tripwire_minutes"],
                "missing": sum(max(0, c["missing"]) for c in cases), "cases": cases, "unknown": list(self.unknown),
                "fixed": list(self.fixed), "auto": {"restart": opts["tripwire_restart"], "catch_up": opts["tripwire_catch_up"]},
                "tries": opts["tripwire_tries"], "actions": list(ACTIONS)}

    def name(self, appid: int) -> str:
        return self._names.get(appid) or f"App {appid}"

    def cases(self) -> list[dict[str, Any]]:
        """Every open problem: which game, how much is missing, since when, probably why, and what comes next."""
        if self.watch is None or not self.problems:
            return []
        opts, tries = self.options(), self.watch.tries
        outages = self._outages()
        out = []
        for c in self.watch.cases(self.running_now):
            cut = next((o for o in outages if c.stopped and o["start"] - NEAR_OUTAGE <= c.stopped <= o["end"] + NEAR_OUTAGE), None)
            why = "ahead" if c.missing < 0 else "outage" if cut else "all" if c.kind == tw.ALL else "one"
            can = c.missing >= WORTH_IT or (c.running and c.kind != tw.DIFF)
            tried = tries.get(c.appid, 0)
            auto = opts["tripwire_restart"] if c.kind == tw.STALL else opts["tripwire_catch_up"] and c.kind == tw.DIFF
            out.append({"appid": c.appid, "name": self.name(c.appid), "kind": c.kind, "running": c.running, "app": c.app,
                        "steam": c.steam, "missing": c.missing, "stopped": c.stopped, "why": why,
                        "outage": [int(cut["start"]), int(cut["end"])] if cut else None, "tries": tried, "can_fix": can,
                        "next": "" if not can else "gave_up" if tried >= opts["tripwire_tries"] else "auto" if auto else "you"})
        return out

    # -- on the owner's thread ---------------------------------------------------------------
    def tick(self, now: float) -> None:
        """``now``: monotonic seconds. The wall clock is looked at as well: one of them runs on while the PC sleeps."""
        watch, wall = self._load(), self.clock()
        last, self._last = self._last, (now, wall)
        if self.paused():
            watch.restart()
            self._next = 0.0
            return
        running = set(self._running())
        watch.tick(running, max(now - last[0], wall - last[1]) if last is not None else 0.0)
        if not self.options()["tripwire"] or self.blocked():
            self._next = 0.0
            return
        if not running and not (watch.reached and self.options()["tripwire_diff"]):    # the last ones are still looked at
            self._next = 0.0
            if self.state != "idle" and not self.busy:
                self.state, self.games = "idle", 0
                self._news()
        elif now >= self._next:
            self.check(now)

    def options_changed(self) -> None:
        self._next = 0.0
        self._news()

    def check(self, now: Optional[float] = None) -> bool:
        """Ask Steam once, on its own thread."""
        if self.busy or self.blocked():
            return False
        self._next = (time.monotonic() if now is None else now) + self.options()["tripwire_check_minutes"] * 60
        self.busy = True
        if not self.checked:
            self.state = "wait"
        s = replace(self._settings())       # the window may change its own object meanwhile

        def work() -> None:
            try:
                answer: Any = self._ask(s)
            except (NoKey, library.LibraryError) as exc:
                answer = exc
            except Exception as exc:  # noqa: BLE001 - a failed look must not stop later ones
                dlog_warn("tripwire", f"check failed: {exc.__class__.__name__}")
                answer = exc
            self.post(lambda: self._done(answer))

        threading.Thread(target=work, name="tripwire", daemon=True).start()
        self._news()
        return True

    def _done(self, answer: Any) -> None:
        self.busy = False
        watch, opts = self._load(), self.options()
        if self.blocked() or self.paused() or not opts["tripwire"]:
            return
        if isinstance(answer, Exception):
            self.state = "no_key" if isinstance(answer, NoKey) else "error"
            watch.no_answer()
            self._news()
            return
        account, steam = answer
        if account != self._account:        # another Steam account: nothing of the old one counts
            watch = self.watch = tw.Watch(learned=watch.learned)
            self.fixed = []
            self._account = account
        running = self.running_now = set(self._running())
        shown = self._shown()
        self._names = {a: n for a, (n, _h) in shown.items()}
        self.unknown = sorted(self.name(a) for a in running if a not in steam)
        s = self._settings()
        refreshed = 0 < s.auto_refresh_minutes <= opts["tripwire_check_minutes"] * opts["tripwire_confirm"]
        found = watch.answer(running, steam, {a: hours for a, (_n, hours) in shown.items()}, opts, self.clock(),
                             too_low=refreshed)
        for f in self.fixed:
            f["ok"] = f["ok"] or f["appid"] in watch.moved
        self.checked, self.games = self.clock(), len(running)
        texts = self._texts(found, opts) + self._repair(running, opts)
        self._look(running)
        dlog_debug("tripwire", f"games={len(running)} known={sum(a in steam for a in running)} "
                               f"quiet={watch.quiet / 60:.0f}min learned={watch.learned:g}min "
                               f"found={[(f.kind, len(f.appids)) for f in found]}")
        self._save()                        # every time: an update must not start the wait again
        self._tell(texts, opts)
        self._news()

    def _look(self, running: set[int]) -> None:
        self.problems = self._load().problems(running)
        self.state = "bad" if self.problems else "ok"

    # -- repair (v5.2.4) ---------------------------------------------------------------------
    def _repair(self, running: set[int], opts: Mapping[str, Any]) -> list[str]:
        """What Steam stopped counting starts again, what is missing is played again. Not when Steam counts nothing
        at all: then the cause is not one game."""
        watch, most = self._load(), opts["tripwire_tries"]
        silent = [a for a, kind in watch.open.items() if kind == tw.STALL and opts["tripwire_restart"]]
        short = [a for a, kind in watch.open.items() if kind == tw.DIFF and opts["tripwire_catch_up"]]
        todo = [a for a in (*silent, *short) if watch.tries.get(a, 0) < most]
        texts = self._fix(todo, running, set(silent), opts["tripwire_catch_up"])
        lost = watch.gave_up([a for a in (*silent, *short) if watch.tries.get(a, 0) >= most and a not in todo], opts, self.clock())
        if lost:
            texts.append(self._tr()("tw_msg_gave_up", names=self._listed([self.name(a) for a in lost]), count=most))
        return texts

    def _fix(self, appids: Iterable[int], running: set[int], again: set[int], catch_up: bool) -> list[str]:
        """``again``: these are stopped and started once. Returns what to say about it."""
        watch, t = self._load(), self._tr()
        ids = list(dict.fromkeys(appids))
        gaps = {a: round(watch.last[a][0] * 60) - watch.last[a][1] for a in ids if a in watch.last}
        short = {a: watch.last[a][1] for a, gap in gaps.items() if gap >= WORTH_IT} if catch_up else {}
        later = self._catch_up(short) if short else set()
        cycled = [a for a in ids if a in again and a in running and self._restart([a])]
        for a in ids:
            if a not in short and a not in cycled:
                continue
            watch.tries[a] = watch.tries.get(a, 0) + 1
            if a in short:
                watch.corrected(a, short[a])
            self.fixed.insert(0, {"appid": a, "name": self.name(a), "minutes": gaps[a] if a in short else 0,
                                  "at": int(self.clock()), "restart": a in cycled, "ok": False})
        del self.fixed[FIXED:]
        texts = [t("tw_msg_restart", names=self._listed([self.name(a) for a in cycled]))] if cycled else []
        for key, part in (("tw_msg_catch_up", [a for a in short if a in later]), ("tw_msg_later", [a for a in short if a not in later])):
            if part:
                texts.append(t(key, names=self._listed([f"{self.name(a)} ({format_eta_duration(t, gaps[a] * 60)})" for a in part])))
        return texts

    def taken_back(self, minutes: Mapping[int, int]) -> None:
        """The look after an outage already corrected these games (net_desk.py)."""
        watch = self._load()
        for a, less in minutes.items():
            if a in watch.reached:
                hours, at = watch.reached[a]
                watch.reached[a] = (max(0.0, hours - less / 60), at)

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """A button in the window or on the phone. ``tripwire_fix`` without an AppID = every open problem."""
        t = self._tr()
        if action not in ACTIONS:
            return {"ok": False, "error": "unknown action"}
        if action == "tripwire_check":
            asked = self.options()["tripwire"] and self.check()
            return {"ok": True, "message": t("tw_checking")} if asked or self.busy else {"ok": False, "error": t("tw_state_off")}
        if action == "tripwire_auto":
            if not isinstance(body.get("value"), bool):
                return {"ok": False, "error": "value"}
            self._store(tripwire_restart=body["value"], tripwire_catch_up=body["value"])
            self._news()
            return {"ok": True, "message": t("tw_auto_on" if body["value"] else "tw_auto_off")}
        appid = body.get("appid")
        if appid is None and action == "tripwire_ignore" or appid is not None and (isinstance(appid, bool) or not isinstance(appid, int)):
            return {"ok": False, "error": "appid"}
        watch, running = self._load(), set(self._running())
        if action == "tripwire_ignore":
            self._store(tripwire_ignore=sorted({*self.options()["tripwire_ignore"], appid}))
            watch.forget(appid)
            texts = [t("tw_ignored", name=self.name(appid))]
        else:
            ids = [c["appid"] for c in self.cases() if c["can_fix"] and appid in (None, c["appid"])]
            for a in ids:                   # asked for by a person: the tries begin again
                watch.tries.pop(a, None)
            texts = self._fix(ids, running, set(ids), True)
            if not texts:
                return {"ok": False, "error": t("tw_fix_none")}
        self._look(running)
        self._save()
        for text in texts:
            self.log(text)
        self._news()
        return {"ok": True, "message": " ".join(texts)}

    # -- messages ----------------------------------------------------------------------------
    @staticmethod
    def _listed(parts: list[str]) -> str:
        return ", ".join(parts[:MAX_NAMES]) + (" …" if len(parts) > MAX_NAMES else "")

    def _texts(self, found: list[tw.Finding], opts: Mapping[str, Any]) -> list[str]:
        t = self._tr()
        texts = []
        for f in found:
            if f.kind != tw.OK:
                for a in f.appids:          # v4.3.9: counted in the good-morning report
                    problems.note(problems.CHECK, self.name(a))
            if f.kind == tw.OK and not opts["tripwire_recovered"]:
                continue
            title = [self.name(a) for a in f.appids]
            if f.kind == tw.DIFF:
                title = [t("tw_diff_one", name=n, app=f"{app:g}", steam=f"{steam:g}")
                         for n, (app, steam) in zip(title, f.hours)]
            texts.append(t("tw_msg_" + f.kind, names=self._listed(title), count=len(f.appids), minutes=f.minutes))
        return texts

    def _tell(self, texts: list[str], opts: Mapping[str, Any]) -> None:
        t = self._tr()
        for text in texts:
            self.log(text)
        if texts:
            if opts["tripwire_desktop"]:
                self.desktop(t("tw_title"), "\n".join(texts))
            if opts["tripwire_phone"]:
                self.phone(t("tw_title"), "\n".join(texts))
            self.out(t("tw_title"), "\n".join(texts))

    # -- tripwire.json -----------------------------------------------------------------------
    def _load(self) -> tw.Watch:
        path = cfg.DATA_DIR / STATE_FILE
        if self.watch is None or path != self._path:    # also after moving the data folder
            data = safe_store.read_json(path, {}, expect=dict)
            fresh = tw.Watch()
            fresh.load(data, self.clock())
            self._path, self.watch = path, self.watch or fresh
            self.fixed = self.fixed or _fixed((data or {}).get("fixed"))
            self._account = self._account or str((data or {}).get("account") or "")
        return self.watch

    def _save(self) -> None:
        try:
            safe_store.atomic_write_json(self._path, {"account": self._account, **self.watch.state(), "fixed": self.fixed})
        except OSError as exc:
            dlog_warn("tripwire", f"state not saved: {exc.__class__.__name__}")


def _fixed(rows: Any) -> list[dict[str, Any]]:
    """The repairs from tripwire.json, without anything odd."""
    kinds = {"appid": int, "name": str, "minutes": int, "at": int, "restart": bool, "ok": bool}
    return [{k: row[k] for k in kinds} for row in rows if isinstance(row, dict)
            and all(type(row.get(k)) is kind for k, kind in kinds.items())][:FIXED] if isinstance(rows, list) else []
