"""Keeps the own notes about the games (v3.5.5), and shows one when its game starts – no window in here.

The rules are in :mod:`jotter`. Nothing here goes online, and what somebody has written never stands in the log or in a message to a
phone. Steam says which game runs (:mod:`play_detect`); what this program idles is not playing.
"""
from __future__ import annotations

import dataclasses
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import config as cfg, folder_move, hidden_games, jotter as jt, play_detect, play_history, shame_pile as sp
from .debug_log import dlog_warn
from .eta import format_eta_duration
from .library import SYSTEM_APPIDS, SYSTEM_NAME
from .save_guard_desk import can_watch

ASLEEP_SECONDS = 60.0           # no look for so long: the computer slept, or the program hung
READ_SECONDS = 10.0             # so often the file is looked at again while somebody asks for the list
FIELDS = ("text", "rating", "pin")


class JotterDesk:
    """Belongs to the program's thread. ``view`` is never changed but replaced, so any thread may look at it."""

    def __init__(self, engine: Any, playing: Callable[[], Iterable[int]], *, log: Callable[[str], None], post: Callable[[Callable[[], None]], None],
                 changed: Callable[[], None], desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 phone: Callable[[str, str, str], None] = lambda _t, _x, _p: None,
                 blocked: Callable[[], bool] = lambda: False, clock: Callable[[], float] = time.time) -> None:
        self.engine, self._playing, self.log, self.post, self.changed = engine, playing, log, post, changed
        self.desktop, self.phone, self.blocked, self._clock = desktop, phone, blocked, clock
        self._doc: Optional[dict] = None            # the file as it is in memory
        self._account = play_history.UNKNOWN
        self._dirty = False
        self._read = -READ_SECONDS
        self._next = self._last = 0.0
        self._open: Optional[dict[int, float]] = None       # what runs now -> since when; None = nobody has looked yet
        self._told: dict[int, float] = {}           # game -> when its note was shown last
        self._seen: dict[str, Any] = {}
        self.view: Mapping[int, jt.Note] = {}

    @property
    def options(self) -> dict[str, Any]:
        return jt.options_from(self.engine.settings)

    @property
    def loaded(self) -> bool:
        """The file has been read."""
        return self._doc is not None

    @property
    def _waits(self) -> bool:
        """An account is being switched, or the folder with the notes is on its way to another place."""
        return self.blocked() or folder_move.MOVING.is_set()

    @staticmethod
    def _path() -> Path:
        return Path(cfg.DATA_DIR) / jt.FILE_NAME

    # -- every second --------------------------------------------------------------------------------
    def tick(self, now: float) -> None:
        if now < self._next or self._waits:
            return
        self._next = now + play_detect.CHECK_SECONDS
        if self._dirty:
            self._save()                            # the disk was full or locked the last time
        o, wall = self.options, self._clock()
        if o["jot_tell"] == jt.NONE or not can_watch():
            self._open = None
            return
        before, slept = self._open, not 0 <= wall - self._last <= ASLEEP_SECONDS
        self._last = wall
        playing = set(self._playing()) - set(o["jot_never"])
        if before is None or slept:
            self._open = dict.fromkeys(playing, wall)       # it ran before anybody looked: no news
            return
        self._open = {a: before.get(a, wall) for a in playing}
        self._mine()
        if o["jot_tell"] in (jt.START, jt.BOTH):
            for appid in sorted(playing - set(before)):
                self._remind(appid, o, wall)
        if o["jot_tell"] in (jt.STOP, jt.BOTH):
            for appid in sorted(set(before) - playing):
                self._ask(appid, wall - before[appid], o)

    def options_changed(self) -> None:
        o = self.options
        if self._account != play_history.UNKNOWN and (play_history.account_of(self.engine.settings) or self._account) != self._account:
            self.other_account()
        if o != self._seen:
            if self._seen:
                self._next = 0.0
                self.changed()                      # another order or another scale
            self._seen = o

    def other_account(self) -> None:
        """Another person is signed in to Steam now, with notes of their own."""
        self.close()
        self._doc, self._account, self._dirty, self._open, self._told, self._read, self._next = None, play_history.UNKNOWN, False, None, {}, -READ_SECONDS, 0.0
        self._show({})

    def close(self) -> None:
        """Quitting. Every note is written at once; only what could not be written is tried once more."""
        if self._dirty and self._doc is not None and not folder_move.MOVING.is_set():
            self._save()

    # -- the file ------------------------------------------------------------------------------------
    def _mine(self) -> dict:
        """The notes of this person. The SteamID may only become known after the start."""
        now = play_history.account_of(self.engine.settings) or self._account
        if self._doc is None or now != self._account:
            if self._account not in (now, play_history.UNKNOWN):
                self.other_account()
            doc = self._doc or jt.load(self._path())
            found = now != play_history.UNKNOWN and play_history.UNKNOWN in doc["accounts"]
            self._doc, self._account = jt.adopt(doc, now), now
            if found:                               # on the disk as well, or the next account would find them there
                self._dirty = True
                if not self._waits:
                    self._save()
            self._publish()
        return self._doc["accounts"].setdefault(now, {})

    def _save(self) -> None:
        assert self._doc is not None
        try:
            self._doc, self._dirty = jt.save(self._path(), self._doc, self._account), False
        except (OSError, RuntimeError, ValueError) as exc:      # it stays in memory and is tried again
            self._dirty = True
            dlog_warn("jotter", f"save: {exc.__class__.__name__}")

    def _publish(self) -> None:
        assert self._doc is not None
        notes = {int(a): jt.note_from(raw) for a, raw in self._doc["accounts"].get(self._account, {}).items()}
        self._show(notes)

    def _show(self, view: Mapping[int, jt.Note]) -> None:
        if view != self.view:
            self.view = view
            self.changed()

    def wake(self) -> None:
        """Somebody looks at the notes. Another PC may have written into the same folder."""
        now = self._clock()
        if self._waits:
            return
        self._mine()
        if not 0 <= now - self._read < READ_SECONDS:
            self._read = now
            self._doc = jt.adopt(jt.combine(jt.load(self._path()), self._doc), self._account)
            self._publish()
            self.engine.pile.wake()                 # it says which games are finished

    def write(self, appid: int, fields: Mapping[str, Any]) -> None:
        """What the person says about a game; fields that are missing stay as they are."""
        mine, old = self._mine(), self.view.get(appid, jt.Note())
        name = self._names().get(appid) or old.name
        new = dataclasses.replace(old, name=name, **{k: jt.tidy(v) if k == "text" else v for k, v in fields.items() if k in FIELDS})
        if new == dataclasses.replace(old, name=name) or new.empty and old.empty:
            return
        mine[str(appid)] = jt._raw(dataclasses.replace(new, at=max(int(self._clock()), old.at + 1)))      # also when the clock was put back
        self._dirty = True
        if not self._waits:
            self._save()
        self._publish()

    def mark(self, appid: int, state: str) -> None:
        """The state belongs to the pile of shame."""
        self.engine.pile.mark([appid], state)
        self.changed()

    # -- what is said --------------------------------------------------------------------------------
    def _names(self) -> dict[int, str]:
        return {g.appid: g.name for g in self.engine.games or ()}

    def _hidden(self, appid: int, place: str) -> bool:
        return appid in hidden_games.gone(self.engine.settings, place)

    def _remind(self, appid: int, o: Mapping[str, Any], wall: float) -> None:
        note = self.view.get(appid)
        if note is None or not note.text or o["jot_pinned"] and not note.pin:
            return
        if appid in self._told and 0 <= wall - self._told[appid] < o["jot_again"] * 60:
            return
        self._told[appid] = wall
        t, name = self.engine.t, self._names().get(appid) or note.name or f"App {appid}"
        self._tell(appid, o, f"{name}: {jt.shorten(note.text, o['jot_show'])}", t("jot_say_start", name=name))

    def _ask(self, appid: int, seconds: float, o: Mapping[str, Any]) -> None:
        note, name = self.view.get(appid, jt.Note()), self._names().get(appid)
        if seconds < o["jot_after"] * 60 or name is None and note.empty or o["jot_known"] and not note.text or o["jot_pinned"] and not note.pin:
            return
        t = self.engine.t
        text = t("jot_say_stop", name=name or note.name, time=format_eta_duration(t, seconds))
        self._tell(appid, o, text, text)

    def _tell(self, appid: int, o: Mapping[str, Any], text: str, away: str) -> None:
        """``away``: what leaves this PC and stands in the log, never what somebody has written."""
        t = self.engine.t
        if not self._hidden(appid, hidden_games.TOOLS):
            self.log(f"📝 {t('jot_title')}: {away}")
            if o["jot_desktop"]:
                self.desktop(t("jot_title"), text)
        if o["jot_phone"] and not self._hidden(appid, hidden_games.PHONE):
            self.phone(t("jot_title"), away, t("jot_plain"))

    # -- what the windows and the phone ask ----------------------------------------------------------
    def rows(self, place: str) -> list[jt.Row]:
        """The whole library and every game with a note, without the hidden ones of this place. Any thread."""
        gone, notes, pile = hidden_games.gone(self.engine.settings, place), self.view, self.engine.pile
        states = {r.appid: (r.state, r.by_hand) for r in pile.rows(place)} if pile.view.loaded else {}
        games = {g.appid: g for g in self.engine.games or () if g.appid not in SYSTEM_APPIDS and not SYSTEM_NAME.search(g.name)}
        out = [jt.Row(a, g.name, notes.get(a, jt.Note()), g.playtime_minutes, True, *states.get(a, ("", False))) for a, g in games.items() if a not in gone]
        out += [jt.Row(a, n.name or f"App {a}", n, 0, False) for a, n in notes.items() if a not in games and a not in gone and not n.empty]
        return jt.ordered(out, self.options["jot_order"])

    def row(self, appid: int, place: str) -> Optional[jt.Row]:
        return next((r for r in self.rows(place) if r.appid == appid), None)

    def action(self, action: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """What a phone may ask for: ``jot_set`` for one game that it can see. ``seen``: the time of the note it has changed."""
        if action != "jot_set":
            return {"ok": False, "error": "unknown action"}
        appid, state, fields = body.get("appid"), body.get("state"), {k: body[k] for k in FIELDS if k in body}
        if not isinstance(appid, int) or isinstance(appid, bool):
            return {"ok": False, "error": "unknown game"}
        self._mine()
        row = self.row(appid, hidden_games.PHONE)
        if row is None:
            return {"ok": False, "error": "unknown game"}
        if not isinstance(fields.get("text", ""), str) or not jt._whole(fields.get("rating", 0)) or fields.get("rating", 0) > jt.TOP or not isinstance(fields.get("pin", False), bool):
            return {"ok": False, "error": "unknown note"}
        if state is not None and (not isinstance(state, str) or state not in (sp.AUTO, *sp.MARKS) or not row.state):
            return {"ok": False, "error": "unknown state"}
        if self._waits:
            return {"ok": False, "error": self.engine.t("acc_busy")}
        if fields and body.get("seen", row.note.at) != row.note.at:
            return {"ok": False, "error": self.engine.t("jot_changed")}      # nobody's words are overwritten unseen
        self.write(appid, fields)
        if state is not None:
            self.mark(appid, state)
        return {"ok": True, "message": ""}


def state_text(t: Any, row: jt.Row) -> str:
    return t("pile_state_" + row.state) + (" ✋" if row.by_hand else "") if row.state else ""


def count(rows: Iterable[jt.Row], show: str) -> int:
    return sum(jt.fits(r, show) for r in rows)


def sum_text(t: Any, rows: list[jt.Row], scale: str) -> str:
    """``Notes: 12 · rated: 30, on average ★★★½``."""
    noted, rated = count(rows, jt.NOTED), count(rows, jt.RATED)
    if not noted and not rated:
        return t("jot_empty")
    out = [t("jot_sum", n=noted)]
    if rated:
        out.append(t("jot_sum_rated", n=rated, rating=jt.rating_text(jt.average(rows), scale)))
    return " · ".join(out)


def status_text(t: Any, desk: JotterDesk) -> str:
    """Why nothing will be shown although it was asked for."""
    return t("jot_no_watch") if desk.options["jot_tell"] != jt.NONE and not can_watch() else ""
