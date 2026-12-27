"""The same settings on every device (v2.9.5 the messenger, v2.9.7 the rest, v3.1.5 from the start). Part of :mod:`chat_client`, no window, no network, no files.

One device starts, every other one is asked once, and from then on a change on one of them reaches all of them.
The devices that agreed are a circle. They tell each other in sealed letters, so the post office does not even
know what is set where. Rules for all three programs: ``docs/REMOTE_API.md``, "The same settings everywhere".

* Nobody gets in without a yes on the device itself, and nobody's settings are taken before that. Since v3.1.5 the yes is
  the setting from the start between this PC and its own phones: the PC asks the phones that may change settings
  (:meth:`Circle.include`), and a phone where nobody ever said no agrees by itself, but only to its PC (:meth:`Circle.trust`).
  It says so once, and one tap brings back what was set there before. A no counts for good, on both sides.
* Whom one device of the circle let in, the others know too. So a new device is confirmed once, not once per device.
* Every value carries the time it was changed. The later one wins, and at the same second the larger text, so that
  all devices end up with the same one, no matter in which order the letters come.
* Who joins takes over what the circle has: the older circle wins, not the later clock.
* A value nobody here knows is kept and passed on. That way two devices of a kind also agree through others.
* Names with an underscore ("log_lines") are the settings beyond the messenger. A device that said yes when there was
  only the messenger is asked once more for them; until then it only passes them on. v2.9.5 leaves them out by itself.

Values are texts ("1", "60", "name"), because three languages have to compare them in the same way.
"""
from __future__ import annotations

import re
from typing import Any, Iterable

DAY = 86400
WAITS, IN, LEFT = 0, 1, 2       # has not answered yet, takes part, does not (any more)
MAX_PALS = 32
MAX_VALUES = 72
OPEN, YES, NO = 0, 1, 2          # ``wide``: whether this device also shares the settings beyond the messenger
_KEY = re.compile(r"[a-z]{1,16}(_[a-z]{1,16})?")
_VALUE = re.compile(r"[a-z0-9_-]{0,16}")


def fresh() -> dict[str, Any]:
    """``pals`` who may take part, ``asks`` offers that wait for the user, ``v`` and ``w`` the common values and since
    when, ``mine`` what this device had set the last time, ``off`` when the user last said no, ``g`` whether the others
    may change groups that were made here, ``wide`` whether the settings beyond the messenger take part (:data:`OPEN`,
    :data:`YES` or :data:`NO`), ``was`` what had been set here before :meth:`Circle.trust` agreed, until the user has seen it."""
    return {"on": False, "off": 0, "since": 0, "last": 0, "pals": {}, "asks": {}, "v": {}, "w": {}, "mine": {}, "g": True, "wide": OPEN, "was": None}


def _whole(x: Any) -> bool:
    return type(x) is int and 0 <= x < 1 << 40


def read(c: dict[str, Any]) -> dict[str, Any]:
    """An offer as far as it makes sense."""
    v, w, m, to = c.get("v"), c.get("w"), c.get("m"), c.get("to")
    v, w, m = (x if isinstance(x, dict) else {} for x in (v, w, m))
    good = [k for k, x in v.items() if _KEY.fullmatch(k) and isinstance(x, str) and _VALUE.fullmatch(x) and _whole(w.get(k))]
    good = sorted(good)[:MAX_VALUES]
    return {"since": c["since"] if _whole(c.get("since")) else 0, "v": {k: v[k] for k in good}, "w": {k: w[k] for k in good},
            "m": {who: s for who, s in m.items() if isinstance(s, str)}, "g": c.get("g") is True,
            "to": [x for x in to if isinstance(x, str)] if isinstance(to, list) else []}


class Circle:
    def __init__(self, client: Any) -> None:
        self._c = client
        self.skip: frozenset[str] = frozenset()     # these stay this device's own

    @property
    def s(self) -> dict[str, Any]:
        return self._c.state.setdefault("sync", fresh())

    @property
    def on(self) -> bool:
        return self.s["on"]

    @property
    def groups(self) -> bool:
        return self.s["g"]

    @property
    def wide(self) -> int:
        return self.s.get("wide", OPEN)             # v2.9.5 did not have it

    @property
    def offers_more(self) -> bool:
        """The others share more than the messenger, and nobody has decided here yet."""
        return self.on and self.wide == OPEN and any("_" in k for k in self.s["v"])

    def keeps(self, key: str) -> bool:
        """This device goes its own way with ``key``."""
        return key in self.skip or "_" in key and self.wide != YES

    # -- for the program ------------------------------------------------------------------------
    def own(self, values: dict[str, str], skip: Iterable[str] = (), groups: bool = True) -> None:
        """What is set here right now. What differs from the last time was changed by the user."""
        s, now, moved = self.s, self._c.now(), groups != self.groups
        self.skip, s["g"] = frozenset(skip), groups
        for k, value in values.items():
            before = s["mine"].get(k)
            s["mine"][k] = value
            if s["on"] and not self.keeps(k) and (k not in s["v"] or value not in (before, s["v"][k])):
                s["v"][k], s["w"][k], moved = value, max(now, s["w"].get(k, 0) + 1), True
        if moved:
            self._due()

    def wanted(self) -> dict[str, str]:
        """What has to be set here, because another device changed it."""
        s = self.s
        return {k: s["v"][k] for k, mine in s["mine"].items()
                if s["on"] and not self.keeps(k) and s["v"].get(k, mine) != mine}

    def took(self, key: str, value: str) -> None:
        self.s["mine"][key] = value

    def asking(self) -> list[str]:
        """Devices that want to have the same settings and wait for a yes or no here."""
        people = self._c.people
        return sorted(who for who, a in self.s["asks"].items() if who in people and not people[who]["gone"] and people[who]["card"]["s"] == a["s"])

    def rows(self) -> list[tuple[str, str, int]]:
        """(id, name, WAITS | IN | LEFT) of everybody else, by name."""
        pals = self.s["pals"]
        rows = [(who, p["name"], pals[who]["in"] if self.knows(who) else LEFT) for who, p in self._c.people.items() if not p["gone"]]
        return sorted(rows, key=lambda r: (r[1].casefold(), r[0]))

    # -- what the user does -----------------------------------------------------------------------
    def start(self) -> None:
        """Everybody is asked. If somebody has asked here already, this is the yes."""
        asks = self.asking()
        if self.on:
            return
        if asks:
            self.join(asks[0])
            return
        now = self._c.now()
        self.s.update(on=True, since=now, last=now, v={}, w={}, pals={}, asks={}, wide=YES)
        self._stamp()
        for who in self._c.people:
            self.invite(who)

    def invite(self, who: str) -> None:
        if self.on and self._c.can_write(who):
            self.s["pals"][who] = self._pal(self._c.people[who]["card"]["s"])
            self._due()

    def join(self, who: str) -> None:
        """Yes to the offer of ``who``, and with it to everybody who is in its circle."""
        s = self.s
        ask = s["asks"].pop(who, None)
        if ask is None or who not in self._c.people or self._c.people[who]["card"]["s"] != ask["s"]:
            return
        offer = read(ask["c"])
        if not s["on"]:
            s.update(on=True, since=offer["since"], last=self._c.now(), v={}, w={}, pals={}, wide=YES)
        s["pals"][who] = self._pal(ask["s"])
        self._hear(who, offer)
        self._settle()
        self._stamp()
        self._due()

    def trust(self, who: str) -> None:
        """The yes to the own PC that nobody has to give (v3.1.5). Not after a no, and it is kept what was set here."""
        if not self.on and not self.s["off"] and who in self.asking():
            was = dict(self.s["mine"])
            self.join(who)
            self.s["was"] = was

    def seen(self) -> None:
        """The user knows that :meth:`trust` agreed."""
        self.s["was"] = None

    def include(self, may: Iterable[str]) -> None:
        """This PC shares its settings with those of its phones that ``may`` change them, new ones as well (v3.1.5).
        Who left or has been asked already is not asked again."""
        ready = [who for who in may if self._c.can_write(who)]
        if not self.on:
            asks = [who for who in self.asking() if who in ready]
            if asks:
                self.join(asks[0])
            elif ready:
                now = self._c.now()
                self.s.update(on=True, since=now, last=now, v={}, w={}, pals={}, wide=YES)
                self._stamp()
        if self.on:
            for who in ready:
                if not self.knows(who):
                    self.invite(who)

    def widen(self, yes: bool) -> None:
        """Whether the settings beyond the messenger take part as well. What the others have already counts here too."""
        if self.on:
            self.s["wide"] = YES if yes else NO
            if yes:
                self._stamp()
                self._due()

    def refuse(self, who: str) -> None:
        s = self.s
        if s["on"]:
            if s["asks"].pop(who, None):
                self._no([who])
        else:
            self.stop()

    def stop(self) -> None:
        """This device goes its own way again. Everything stays as it is set right now."""
        s = self.s
        asked = [w for a in s["asks"].values() for w in read(a["c"])["m"]]
        them = dict.fromkeys([w for w, p in s["pals"].items() if p["in"] != LEFT] + list(s["asks"]) + asked)
        self._unsent(them)
        self._no(them)
        s.update(fresh(), off=self._c.now(), mine=s["mine"], g=s["g"])

    def _no(self, who: Iterable[str]) -> None:
        self._c._post([w for w in who if self._c.can_write(w)], {"k": "sync", "on": False}, True)

    # -- inside --------------------------------------------------------------------------------------
    @staticmethod
    def _pal(s: str) -> dict[str, Any]:
        """``due``: gets a letter with the next round. ``told``: has had one. ``g``: lets others change its groups.
        ``lag``: the newest value here when it was last told for being behind. Once is enough: a version that throws a
        value away would be behind for ever, and the two would never stop writing."""
        return {"s": s, "in": WAITS, "due": True, "told": False, "g": False, "lag": 0}

    def knows(self, who: str) -> bool:
        """Belongs to the circle and still shows the key it had then."""
        pal, p = self.s["pals"].get(who), self._c.people.get(who)
        return self.on and pal is not None and p is not None and p["card"]["s"] == pal["s"]

    def _due(self, but: Iterable[str] = ()) -> None:
        for who, pal in self.s["pals"].items():
            if who not in but and pal["in"] == IN:
                pal["due"] = True

    def _stamp(self) -> None:
        """What the circle has no value for yet starts with the one from here."""
        s = self.s
        for k, value in s["mine"].items():
            if k not in s["v"] and not self.keeps(k):
                s["v"][k], s["w"][k] = value, self._c.now()

    def forget(self, who: str) -> None:
        """It shows another key: it is asked and has to ask like a new device."""
        self.s["pals"].pop(who, None)
        self.s["asks"].pop(who, None)

    # -- letters ---------------------------------------------------------------------------------------
    def hear(self, who: str, c: dict[str, Any]) -> None:
        s = self.s
        if c.get("on") is not True:
            s["asks"].pop(who, None)
            if self.knows(who):
                s["pals"][who].update({"in": LEFT, "due": False})
        elif self.knows(who):
            self._hear(who, read(c))
            self._settle()
        elif _whole(c.get("t")) and c["t"] > s["off"] and (who in s["asks"] or len(s["asks"]) < MAX_PALS):
            s["asks"][who] = {"s": self._c.people[who]["card"]["s"], "c": c}

    def _settle(self) -> None:
        """The answer for one device counts for all in its circle."""
        while who := next((w for w in self.asking() if self.knows(w)), ""):
            self._hear(who, read(self.s["asks"].pop(who)["c"]))

    def _hear(self, who: str, c: dict[str, Any]) -> None:
        s, pal, moved = self.s, self.s["pals"][who], False
        pal.update({"in": IN, "g": c["g"], "due": not pal["told"]})
        if c["since"] < s["since"]:                 # an older circle: its values count
            s.update(since=c["since"], v=dict(c["v"]), w=dict(c["w"]))
            self._stamp()
            moved = True
            pal["due"] = pal["due"] or len(s["v"]) > len(c["v"])
        elif c["since"] > s["since"]:
            pal["due"] = True                       # it is new and takes over ours
        else:
            for k, value in c["v"].items():
                if k not in s["v"] and len(s["v"]) >= MAX_VALUES:
                    continue
                if (c["w"][k], value) > (s["w"].get(k, -1), s["v"].get(k, "")):
                    s["v"][k], s["w"][k], moved = value, c["w"][k], True
            newest = max(s["w"].values(), default=0)
            if newest != pal.get("lag", 0) and any((s["w"][k], x) > (c["w"].get(k, -1), c["v"].get(k, "")) for k, x in s["v"].items()):
                pal.update(due=True, lag=newest)
        for w, key in c["m"].items():
            old, p = s["pals"].get(w), self._c.people.get(w)
            if w != self._c.me and (len(s["pals"]) < MAX_PALS if old is None else old["s"] != key and p is not None and p["card"]["s"] == key):
                s["pals"][w], moved = self._pal(key), True
        if moved:
            self._due({who, *c["to"]})

    def spread(self) -> None:
        """Puts the letters of this round on their way."""
        s, now, c = self.s, self._c.now(), self._c
        if not s["on"] or not c.state.get("write", True):
            return
        if now - s["last"] > c.state["days"] * DAY:
            self._due()                             # letters may have expired meanwhile
        if abs(now - s["last"]) >= 3600:
            s["last"] = now
        to = [w for w, p in s["pals"].items() if p["due"] and (p["in"] == IN or p["in"] == WAITS and not p["told"])
              and self.knows(w) and c.can_write(w)]
        if not to:
            return
        members = {w: p["s"] for w, p in s["pals"].items() if p["in"] != LEFT and not c.people.get(w, {}).get("gone")}
        letter = {"k": "sync", "on": True, "since": s["since"], "v": dict(s["v"]), "w": dict(s["w"]), "g": self.groups,
                  "m": {c.me: c.public, **members}, "to": to}
        self._unsent(to)
        for quiet in (True, False):                 # only the question itself rings
            c._post([w for w in to if (s["pals"][w]["in"] == IN) == quiet], letter, quiet)
        for w in to:
            s["pals"][w].update(due=False, told=True)

    def _unsent(self, who: Iterable[str]) -> None:
        """An older letter that has not left yet is not needed any more."""
        gone = set(who)
        self._c.state["out"] = [o for o in self._c.state["out"] if o["c"].get("k") != "sync" or o["to"] not in gone]
