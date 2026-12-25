"""The post office of the messenger (v4.9.6): the PC keeps sealed letters until their reader fetches them.

It knows who writes to whom, when, and roughly how much. It never learns what: every letter is sealed for one
device (:mod:`chat_letters`), and this module has no key at all. That holds for letters between two phones too.

A phone that is signed out loses its card and its letters at once, so nobody writes to it any more.
"""
from __future__ import annotations

import re
import threading
import time
from typing import Any, Callable, Iterable, Optional

from . import chat_letters as cl

PC = "pc"
BOX_MAX = 500               # letters waiting for one device
PAGE = 40                   # letters in one answer
SEEN_MAX = 4000
PER_MINUTE = 240            # letters one phone may bring in a minute
DAY = 86400


class Office:
    """``phones()`` = the paired phones as dicts with ``id``, ``name`` and ``role``. Any thread.

    ``rules()`` = ``{"on", "between", "read_only", "days"}``. ``save(state)`` is called after every change,
    ``ring(id)`` when there is something new for a device.
    """

    def __init__(self, phones: Callable[[], Iterable[dict]], rules: Callable[[], dict], *, name: Callable[[], str],
                 state: Any = None, save: Callable[[dict], None] = lambda _s: None, ring: Callable[[str], None] = lambda _i: None,
                 clock: Callable[[], float] = time.time) -> None:
        self._phones, self._rules, self._name, self._save, self._ring, self._clock = phones, rules, name, save, ring, clock
        self._lock = threading.RLock()
        state = state if isinstance(state, dict) and state.get("v") == 1 else {}
        self.cards: dict[str, dict] = dict(state.get("cards") or {})
        self.boxes: dict[str, list[dict]] = {k: list(v) for k, v in (state.get("boxes") or {}).items()}
        self.seq = int(state.get("seq") or 0)
        self._seen: dict[str, None] = dict.fromkeys(x["n"] for box in self.boxes.values() for x in box)
        self._pace: dict[str, tuple[int, int]] = {}

    def _keep(self) -> None:
        self._save({"v": 1, "cards": self.cards, "boxes": self.boxes, "seq": self.seq})

    # -- the calls of a device ------------------------------------------------------------------------
    def hello(self, me: str, card: Any) -> dict:
        """A device shows its card. Raises LetterError when it is not signed."""
        good = cl.read_card(card).json()
        with self._lock:
            old = self.cards.get(me)
            if old != good:
                self.cards[me] = good
                if old and old["s"] != good["s"]:
                    self.boxes.pop(me, None)            # nobody can open those any more
                self._keep()
        return self.people(me)

    def people(self, me: str) -> dict:
        rules, rows = self._rules(), {str(p["id"]): p for p in self._phones()}
        with self._lock:
            out = [{"id": PC, "name": self._name(), "kind": "pc", "card": self.cards.get(PC)}] if me != PC else []
            if me == PC or rules["between"]:
                out += [{"id": i, "name": str(p.get("name") or i), "kind": "phone", "card": self.cards.get(i)}
                        for i, p in rows.items() if i != me]
            return {"me": me, "days": rules["days"], "write": self._may_write(me, rows, rules), "people": out, "card": self.cards.get(me)}

    @staticmethod
    def _may_write(me: str, rows: dict[str, dict], rules: dict) -> bool:
        return me == PC or me in rows and (rules["read_only"] or rows[me].get("role") != "read")

    def send(self, me: str, to: Any, n: Any, letter: Any, quiet: bool = False) -> str:
        """"" = taken. The same ``n`` twice counts once, so a phone may ask again after a lost answer."""
        rules, rows = self._rules(), {str(p["id"]): p for p in self._phones()}
        if not self._may_write(me, rows, rules):
            return "rights"
        if to == me or not (to == PC or to in rows) or (me != PC and to != PC and not rules["between"]):
            return "unknown"
        if not isinstance(n, str) or not re.fullmatch(r"[0-9a-f]{16}", n) or not isinstance(letter, str) or not 0 < len(letter) <= 12000:
            return "letter"
        with self._lock:
            name = f"{me}:{n}"
            if name in self._seen:
                return ""
            minute, count = self._pace.get(me, (0, 0))
            now = int(self._clock() / 60)
            count = count + 1 if minute == now else 1
            if me != PC and count > PER_MINUTE:
                return "full"
            self._pace[me] = (now, count)
            box = self.boxes.setdefault(to, [])
            if len(box) >= BOX_MAX:
                return "full"
            self.seq += 1
            box.append({"q": self.seq, "from": me, "n": name, "l": letter, "t": int(self._clock())})
            self._seen[name] = None
            while len(self._seen) > SEEN_MAX:
                self._seen.pop(next(iter(self._seen)))
            self._keep()
        if not quiet or to == PC:
            self._ring(to)
        return ""

    def box(self, me: str) -> list[dict]:
        with self._lock:
            return [{"q": x["q"], "from": x["from"], "l": x["l"]} for x in self.boxes.get(me, [])[:PAGE]]

    def got(self, me: str, numbers: Any) -> None:
        """These letters are safe on the device: gone here."""
        done = {q for q in numbers if type(q) is int} if isinstance(numbers, list) else set()
        with self._lock:
            box = self.boxes.get(me, [])
            left = [x for x in box if x["q"] not in done]
            if len(left) != len(box):
                self.boxes[me] = left
                self._keep()

    def waiting(self, me: str) -> int:
        with self._lock:
            return len(self.boxes.get(me, []))

    # -- the PC cleans up ---------------------------------------------------------------------------------
    def sign_out(self, ids: Optional[Iterable[str]] = None) -> None:
        """These phones are gone (without ``ids``: all that are not paired any more), with everything of theirs."""
        with self._lock:
            stay = {str(p["id"]) for p in self._phones()} | {PC}
            out = set(ids) - {PC} if ids is not None else (set(self.cards) | set(self.boxes)) - stay
            if not out & (set(self.cards) | set(self.boxes)) and not any(x["from"] in out for b in self.boxes.values() for x in b):
                return
            for who in out:
                self.cards.pop(who, None)
                self.boxes.pop(who, None)
            self.boxes = {k: [x for x in v if x["from"] not in out] for k, v in self.boxes.items()}
            self._keep()

    def tidy(self) -> None:
        """Letters nobody fetched in time go."""
        oldest = self._clock() - self._rules()["days"] * DAY
        with self._lock:
            left = {k: [x for x in v if x["t"] >= oldest] for k, v in self.boxes.items()}
            if left != self.boxes:
                self.boxes = left
                self._keep()

    def of(self, me: str) -> "Counter":
        return Counter(self, me)


class Counter:
    """The post office as one device sees it; the PC itself uses it like this."""

    def __init__(self, office: Office, me: str) -> None:
        self._office, self._me = office, me

    def hello(self, card: dict) -> dict:
        return self._office.hello(self._me, card)

    def people(self) -> dict:
        return self._office.people(self._me)

    def send(self, to: str, n: str, letter: str, quiet: bool) -> str:
        return self._office.send(self._me, to, n, letter, quiet)

    def box(self) -> list[dict]:
        return self._office.box(self._me)

    def got(self, numbers: list[int]) -> None:
        self._office.got(self._me, numbers)


def answer(office: Office, me: str, method: str, what: str, body: dict) -> tuple[int, dict]:
    """``/api/v1/chat/<what>`` of a phone. ``me`` = its ID, given out by the PC when it was paired."""
    if not me:
        return 403, {"ok": False, "error": "pair again"}        # the shared code of old apps and browsers says nothing about who it is
    if not office._rules()["on"]:
        return 403, {"ok": False, "error": "messenger off"}
    if method == "GET" and what == "people":
        return 200, office.people(me)
    if method == "GET" and what == "box":
        return 200, {"letters": office.box(me)}
    if method == "POST" and what == "hello":
        try:
            return 200, office.hello(me, body.get("card"))
        except cl.LetterError:
            return 400, {"ok": False, "error": "card"}
    if method == "POST" and what == "got":
        office.got(me, body.get("q"))
        return 200, {"ok": True}
    if method == "POST" and what == "send":
        # A refusal is an answer, not an error: the phone decides what to do with its letter.
        return 200, {"ok": True, "refused": office.send(me, body.get("to"), body.get("n"), body.get("l"), body.get("quiet") is True)}
    return 404, {"error": "not found"}
