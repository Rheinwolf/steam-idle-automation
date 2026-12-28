"""Asks Steam on a thread of its own whether everything still answers as expected, and says so when it does not (v3.3.7).

The questions are in :mod:`steam_check`. No window in here.
"""
from __future__ import annotations

import dataclasses
import threading
import time
from typing import Any, Callable, Iterable, Mapping, Optional

from . import __version__, config as cfg, kept, steam_check as sc
from .debug_log import dlog_info, dlog_warn
from .give_way import breathe

LOOK_SECONDS = 30.0         # how often to ask whether something is due
FIRST_SECONDS = 180.0       # the start of the program has more important things to do
QUIET = 900.0               # so long a house of Steam that said "too many questions" is not asked again, by nobody
RETRY = 3600.0              # after a stop, without a connection, and to make sure that something is really different


@dataclasses.dataclass(frozen=True)
class View:
    """What the windows and the phone show. Never changed, so any thread may read it."""
    rows: Mapping[str, sc.Row] = dataclasses.field(default_factory=dict)
    at: float = 0.0             # the last look, 0 = never
    running: bool = False
    asking: str = ""            # the question that is on its way
    n: int = 0                  # … its number
    of: int = 0


class CheckDesk:
    """The book belongs to a lock, everything else to the program's thread."""

    def __init__(self, settings: Callable[[], cfg.Settings], tr: Callable[[], Callable[..., str]], *,
                 log: Callable[[str], None], post: Callable[[Callable[[], None]], None], changed: Callable[[], None],
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 out: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, owner: Callable[[Any], str] = kept.owner,
                 look: Callable[..., dict[str, sc.Found]] = sc.look, clock: Callable[[], float] = time.time) -> None:
        self._settings, self._tr, self.log, self.post, self.changed = settings, tr, log, post, changed
        self.desktop, self.phone, self.out, self.blocked = desktop, phone, out, blocked
        self._owner, self._look, self._clock = owner, look, clock
        self._lock = threading.RLock()
        self._path: Any = None
        self._book = sc.Book()
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._next: Optional[float] = None
        self._again = 0.0           # not before that
        self._quiet: dict[str, float] = {}      # house of Steam: not before that
        self._on = False
        self._asking = ("", 0, 0)
        self.view = View(sc.shown(self._book, sc.IDS))

    @property
    def running(self) -> bool:
        return self._thread is not None

    @property
    def options(self) -> dict[str, Any]:
        return sc.options_from(self._settings())

    # -- the file, any thread ------------------------------------------------------------------------
    def _read(self) -> sc.Book:
        with self._lock:
            path = cfg.DATA_DIR / sc.FILE           # the folder can move while the program runs
            if path != self._path:
                self._book, self._path = sc.load(path), path
            return self._book

    def _save(self) -> None:
        with self._lock:
            try:
                sc.save(self._path, self._book)
            except OSError as exc:
                dlog_warn("steam", f"{sc.FILE}: {exc.__class__.__name__}")

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if self._next is None:
            self._next = now + FIRST_SECONDS
        if now < self._next or self._thread is not None or self.blocked():
            return
        self._next = now + LOOK_SECONDS
        o = self.options
        if not o["sc_on"] or not o["sc_probes"]:
            return
        book, at = self._read(), self._clock()
        if at < self._again:
            return
        if not 0 <= at - book.at < o["sc_hours"] * 3600:            # also when the clock was set back
            self._begin(o["sc_probes"], False)
            return
        unsure = book.unsure(o["sc_sure"], o["sc_probes"], o["sc_tell"])
        if unsure and not 0 <= at - max(book.row(i).at for i in unsure) < RETRY:
            also = {sc.NEEDS[i] for i in unsure if i in sc.NEEDS}
            self._again = at + RETRY
            self._begin([i for i in sc.IDS if i in also or i in unsure], False)     # only these, not everything once more

    def options_changed(self) -> None:
        on = self.options["sc_on"]
        if on and not self._on:
            self._again = 0.0               # just switched on; any other setting does not cancel "Stop everything"
        self._on = on
        if self._next is not None:          # the first look after the start keeps its distance
            self._next = 0.0
        self._show()

    def other_account(self) -> None:
        """Another person is signed in to Steam now: an answer on its way belongs to the other one."""
        self._stop.set()
        self._thread, self._asking = None, ("", 0, 0)
        with self._lock:
            self._read().of("")
            self._save()
        self._again = 0.0
        self.options_changed()

    def stop(self) -> None:
        """"Stop everything": the look ends, and the next one is not due half a minute later. What was found stays."""
        if self._thread is not None:
            self._again = self._clock() + RETRY
        self._stop.set()

    def wake(self) -> None:
        """A page has been opened: shows what was known last."""
        self._read()
        self._show()

    def start(self, only: Iterable[str] = ()) -> bool:
        """Ask Steam now, also while the regular look is off. ``only``: these questions."""
        wanted = [i for i in sc.IDS if i in set(only)] or self.options["sc_probes"]
        if self._thread is not None or self.blocked() or not wanted:
            return False
        self._begin(wanted, True)
        return True

    # -- one look ------------------------------------------------------------------------------------
    def _begin(self, wanted: list[str], manual: bool) -> None:
        s, stop = dataclasses.replace(self._settings()), threading.Event()
        self._stop = stop
        seconds, whole = self.options["sc_pause"], set(wanted) >= set(self.options["sc_probes"])

        now = self._clock()
        quiet = {host for host, until in self._quiet.items() if 0 < until - now <= QUIET}
        full: set[str] = set()

        def work() -> tuple[str, dict[str, sc.Found]]:
            breathe()
            account = self._owner(s)        # reads a file of Steam

            def step(ident: str, n: int, of: int) -> None:
                self.post(lambda: self._step(thread, (ident, n, of)))

            access = sc.access_from(s, account)
            access.full |= quiet
            try:
                return account, self._look(access, wanted, pause=stop.wait, seconds=seconds, stopped=stop.is_set, step=step)
            finally:
                full.update(access.full - quiet)

        def body() -> None:
            try:
                account, found = work()
            except Exception as exc:  # noqa: BLE001 - tried again later. The text may carry an address, so only the kind
                dlog_warn("steam", exc.__class__.__name__)
                account, found = "", {}

            def finish() -> None:
                until = self._clock() + QUIET
                self._quiet.update(dict.fromkeys(full, until))      # whoever has asked, it was this connection
                if self._thread is not thread:
                    return                  # something newer has taken over
                self._thread, self._asking = None, ("", 0, 0)
                self._done(account, found, manual, whole and not stop.is_set())
                self._show()

            self.post(finish)

        thread = self._thread = threading.Thread(target=body, name="steam-check", daemon=True)
        thread.start()
        self._show()

    def _step(self, thread: threading.Thread, now: tuple[str, int, int]) -> None:
        if self._thread is thread:
            self._asking = now
            self._show()

    def _done(self, account: str, found: dict[str, sc.Found], manual: bool, whole: bool) -> None:
        o, t = self.options, self._tr()
        if not any(f.code for f in found.values()):
            self._again = self._clock() + RETRY         # no connection, or nothing came of it
        if not found:
            return
        bad: list[str] = []
        fine: list[str] = []
        with self._lock:
            book, before = self._read(), self._read().at
            book.of(account)
            book.learn(found, self._clock())
            if not whole:
                book.at = before                # half a look, or a single question: the next one is not put off by it
            if not manual:
                bad, fine = book.news(found, o["sc_tell"], o["sc_sure"], o["sc_well"])
            self._save()
        for ident, f in found.items():
            if f.state not in sc.GOOD and f.state not in (sc.NO_KEY, sc.NO_LOGIN):
                dlog_info("steam", f"steam check: {ident} {f.state} {sc.technical(f)}")
        if manual or bad:
            self.log(f"{t('sc_title')}: {self.sum_text(t)}")
        if bad or fine:
            self._tell(bad, fine, {i: found[i].state for i in bad})

    def _tell(self, bad: list[str], fine: list[str], states: Mapping[str, str]) -> None:
        """One message, however much has happened."""
        o, t = self.options, self._tr()

        def names(idents: Iterable[str]) -> str:
            return ", ".join(t("sc_p_" + i) for i in idents)

        parts = []
        for state in dict.fromkeys(states.values()):
            here = [i for i in bad if states[i] == state]
            uses = ", ".join(dict.fromkeys(t(k) for i in here for k in sc.BY_ID[i].uses))
            parts.append(t("sc_msg_bad", names=names(here), uses=uses) if state == sc.CHANGED else f"{t('sc_s_' + state)}: {names(here)}")
        if fine:
            parts.append(t("sc_msg_fine", names=names(fine)))
        title, text = t("sc_title"), "\n".join(parts)
        self.log(f"🩺 {title}: " + " · ".join(parts))
        if o["sc_desktop"]:
            self.desktop(title, text)
        if o["sc_phone"]:
            self.phone(title, text, text)
        self.out(title, text, text)

    # -- what the windows and the phone ask ----------------------------------------------------------
    def _show(self) -> None:
        with self._lock:
            book = self._read()
            view = View(sc.shown(book, self.options["sc_probes"]), book.at, self.running, *self._asking)
        if view != self.view:
            self.view = view
            self.changed()

    def sum_text(self, t: Callable[..., str]) -> str:
        """``22 of 26 answer as expected · 1 different``"""
        with self._lock:
            n = sc.summary(sc.shown(self._read(), self.options["sc_probes"]))
        asked = sum(n.values()) - n["skipped"]
        out = [t("sc_sum_good", good=n["good"], n=asked)]
        out += [t("sc_sum_" + k, n=n[k]) for k in ("changed", "trouble", "skipped") if n[k]]
        return " · ".join(out)

    def report(self, t: Callable[..., str]) -> str:
        return sc.report(t, self.view.rows, __version__, self.view.at)

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``check_look`` (all, or only ``probe``) and ``check_stop``."""
        t = self._tr()
        if action == "check_look":
            one = body.get("probe")
            if one is not None and one not in sc.IDS:
                return {"ok": False, "error": "unknown probe"}
            if self.running or self.start([one] if one else ()):
                return {"ok": True, "message": t("sc_running")}
            return {"ok": False, "error": t("acc_busy") if self.blocked() else t("sc_none")}
        if action == "check_stop":
            self.stop()
            return {"ok": True, "message": ""}
        return {"ok": False, "error": "unknown action"}
