"""Tripwire behind a window or the server (v4.3.7): asks Steam now and then, tells what :mod:`tripwire` finds."""
from __future__ import annotations

import threading
import time
from dataclasses import replace
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, library, problems, safe_store, tripwire as tw
from .debug_log import dlog_debug, dlog_warn

STATE_FILE = "tripwire.json"
MAX_NAMES = 5
Answer = tuple[str, dict[int, int]]         # SteamID64, AppID -> minutes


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
    ``restart(appids)`` starts games again and returns how many. All but ``ask`` run on the owner's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 running: Callable[[], Iterable[int]], shown: Callable[[], Mapping[int, tuple[str, float]]],
                 restart: Callable[[list[int]], int], changed: Callable[[], None] = lambda: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str], None] = lambda _t, _x: None,
                 out: Callable[[str, str], None] = lambda _t, _x: None,
                 blocked: Callable[[], bool] = lambda: False, paused: Callable[[], bool] = lambda: False,
                 ask: Callable[[cfg.Settings], Answer] = ask_steam, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post = settings, tr, log, post
        self._running, self._shown, self._restart, self.changed = running, shown, restart, changed
        self.desktop, self.phone, self.blocked, self._ask, self.clock = desktop, phone, blocked, ask, clock
        self.out = out              # Discord and the others (v4.9.8), with a switch of their own
        self.paused = paused                # v4.8.9: an outage explains late numbers, net_desk.py looks after them
        self.watch: Optional[tw.Watch] = None
        self.state = "idle"                 # off | idle | wait | no_key | error | ok | bad
        self.checked = 0.0
        self.games = 0
        self.problems: tuple[int, ...] = ()
        self.busy = False
        self._account = ""
        self._path = None
        self._last: Optional[tuple[float, float]] = None
        self._next = 0.0
        self._restarted: set[int] = set()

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
        return {"state": self.state if self.options()["tripwire"] else "off", "checked": int(self.checked),
                "games": self.games, "problems": list(self.problems),
                "learned_minutes": round(self.watch.learned) if self.watch is not None else 0}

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
        if not running:
            self._next = 0.0
            self._restarted.clear()
            if self.state != "idle" and not self.busy:
                self.state, self.games = "idle", 0
                self.changed()
        elif now >= self._next:
            self.check(now)

    def options_changed(self) -> None:
        self._next = 0.0
        self.changed()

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
        self.changed()
        return True

    def _done(self, answer: Any) -> None:
        self.busy = False
        watch, opts = self._load(), self.options()
        if self.blocked() or self.paused() or not opts["tripwire"]:
            return
        if isinstance(answer, Exception):
            self.state = "no_key" if isinstance(answer, NoKey) else "error"
            watch.no_answer()
            self.changed()
            return
        account, steam = answer
        if account != self._account:        # another Steam account: nothing of the old one counts
            watch = self.watch = tw.Watch(learned=watch.learned)
            self._account = account
        running = set(self._running())
        shown = self._shown()
        s = self._settings()
        refreshed = 0 < s.auto_refresh_minutes <= opts["tripwire_check_minutes"] * opts["tripwire_confirm"]
        before = watch.state()
        found = watch.answer(running, steam, {a: hours for a, (_n, hours) in shown.items()}, opts, self.clock(),
                             too_low=refreshed)
        self.checked, self.games = self.clock(), len(running)
        self.problems = watch.problems(running)
        self.state = "bad" if self.problems else "ok"
        dlog_debug("tripwire", f"games={len(running)} known={sum(a in steam for a in running)} "
                               f"quiet={watch.quiet / 60:.0f}min learned={watch.learned:g}min "
                               f"found={[(f.kind, len(f.appids)) for f in found]}")
        if watch.state() != before:
            self._save()
        self._tell(found, {a: n for a, (n, _h) in shown.items()}, opts)
        self.changed()

    def _tell(self, found: list[tw.Finding], names: Mapping[int, str], opts: Mapping[str, Any]) -> None:
        t = self._tr()

        def listed(parts: list[str]) -> str:
            return ", ".join(parts[:MAX_NAMES]) + (" …" if len(parts) > MAX_NAMES else "")

        texts = []
        for f in found:
            if f.kind != tw.OK:
                for a in f.appids:          # v4.3.9: counted in the good-morning report
                    problems.note(problems.CHECK, names.get(a) or f"App {a}")
            if f.kind == tw.OK and not opts["tripwire_recovered"]:
                continue
            title = [names.get(a) or f"App {a}" for a in f.appids]
            if f.kind == tw.DIFF:
                title = [t("tw_diff_one", name=n, app=f"{app:g}", steam=f"{steam:g}")
                         for n, (app, steam) in zip(title, f.hours)]
            texts.append(t("tw_msg_" + f.kind, names=listed(title), count=len(f.appids), minutes=f.minutes))
            if f.kind == tw.STALL and opts["tripwire_action"] == tw.RESTART:
                again = [a for a in f.appids if a not in self._restarted]   # once per run, never in a loop
                self._restarted.update(again)
                if again and self._restart(again):
                    texts.append(t("tw_msg_restart", names=listed([names.get(a) or f"App {a}" for a in again])))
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
            self._account = self._account or str((data or {}).get("account") or "")
        return self.watch

    def _save(self) -> None:
        try:
            safe_store.atomic_write_json(self._path, {"account": self._account, **self.watch.state()})
        except OSError as exc:
            dlog_warn("tripwire", f"state not saved: {exc.__class__.__name__}")
