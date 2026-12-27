"""One device of the messenger (v2.5.8): its keys, who it knows, its chats. No window, no network, no files.

The desktop app uses it for the PC; ``core/Chat.kt`` and ``Core/Chat.swift`` are the same thing for the phones.
All three follow the rules of ``docs/REMOTE_API.md``, "Messenger", and share the test cases.

``state`` is plain JSON, so that every program can keep it in its own safe. The post office
(:mod:`chat_post`) only carries sealed letters. What a chat is called, who is in a group and what is
written there are known to the devices in it and to nobody else.
"""
from __future__ import annotations

import re
import secrets
import time
from typing import Any, Callable, Iterable, Optional, Protocol

from . import chat_letters as cl
from . import chat_sync

DAY = 86400
MAX_TEXT = 4000                 # bytes of UTF-8
MAX_NAME = 40
MAX_GROUP = 17                  # the PC and 16 phones
MAX_EARLY = 50                  # letters that came before the group they belong to
MAX_OUT = 500
SEEN_DAYS = 70                  # longer than any key lives that could open the letter again
KEY_DAYS = (1, 7, 30)
BURN = (0, 10, 60, 3600, DAY)   # seconds until a message destroys itself, 0 = never
GROUP = "g:"
_ID = re.compile(r"[0-9a-f]{16}")


class Post(Protocol):
    """The way to the post office. Each call may raise OSError: then it is tried again later."""
    def hello(self, card: dict) -> dict: ...                        # my card; the answer is that of people()
    def people(self) -> dict: ...                                   # {"me", "days", "people": [{"id", "name", "kind", "card"}]}
    def send(self, to: str, n: str, letter: str, quiet: bool) -> str: ...   # "" = taken, else why not
    def box(self) -> list[dict]: ...                                # [{"q", "from", "l"}]
    def got(self, numbers: list[int]) -> None: ...


def new_id() -> str:
    return secrets.token_hex(8)


def clean(text: Any, limit: int = MAX_TEXT) -> str:
    """Without control characters, cut to ``limit`` bytes of UTF-8 between two characters."""
    out = "".join(c for c in str(text or "") if c >= " " and c != "\x7f" or c in "\n\t").strip()
    return out.encode("utf-8", "ignore")[:limit].decode("utf-8", "ignore")


def fresh(now: int) -> dict[str, Any]:
    return {"v": 1, "s": cl.new_seed(), "keys": [{"p": cl.new_seed(), "t": now}], "told": 0, "me": "", "days": 30,
            "people": {}, "chats": {}, "out": [], "early": [], "held": [], "seen": {}, "sync": chat_sync.fresh()}


def usable(state: Any) -> bool:
    return isinstance(state, dict) and state.get("v") == 1 and bool(state.get("s")) and bool(state.get("keys"))


class Client:
    def __init__(self, state: Any = None, *, clock: Callable[[], float] = time.time) -> None:
        self._clock = clock
        self.state: dict[str, Any] = state if usable(state) else fresh(self.now())
        self.receipts = True
        self.key_days = 7
        self.keep_days = 0          # 0 = for ever
        self.circle = chat_sync.Circle(self)
        self.agree: Callable[[], None] = lambda: None   # after the letters of a round: a yes nobody has to give

    def now(self) -> int:
        return int(self._clock())

    @property
    def me(self) -> str:
        return self.state["me"]

    @property
    def people(self) -> dict[str, dict]:
        return self.state["people"]

    @property
    def chats(self) -> dict[str, dict]:
        return self.state["chats"]

    @property
    def public(self) -> str:
        return cl.sign_public(self.state["s"])

    # -- keys ------------------------------------------------------------------------------------
    def _turn_keys(self) -> None:
        """A new letter key every ``key_days``; an old one goes when no letter for it can be waiting any more."""
        now, keys = self.now(), self.state["keys"]
        if now - keys[0]["t"] >= self.key_days * DAY:
            keys.insert(0, {"p": cl.new_seed(), "t": now})
        lasts = (self.state["days"] + 1) * DAY
        # A key is in use until the next one replaced it, and letters wait at most ``days`` after that.
        self.state["keys"] = keys[:1] + [k for newer, k in zip(keys, keys[1:]) if now - newer["t"] < lasts]

    def card(self) -> dict[str, Any]:
        key = self.state["keys"][0]
        return cl.make_card(self.state["s"], key["p"], key["t"]).json()

    # -- who is there --------------------------------------------------------------------------------
    def _learn(self, answer: dict) -> None:
        self.state["me"] = str(answer.get("me") or "")
        self.state["write"] = answer.get("write") is not False
        days = answer.get("days")
        self.state["days"] = min(30, max(1, days)) if type(days) is int else 30
        there = set()
        for row in answer.get("people") or []:
            who = str(row.get("id") or "")
            if not who or who == self.me:
                continue
            there.add(who)
            known = self.people.get(who)
            if known is not None:
                known.update(name=clean(row.get("name"), MAX_NAME * 4), gone=False)
            try:
                card = cl.read_card(row.get("card"))
            except cl.LetterError:
                continue                    # has not opened its messenger yet
            if known is None:
                self.people[who] = {"name": clean(row.get("name"), MAX_NAME * 4), "kind": str(row.get("kind") or "phone"),
                                    "card": card.json(), "checked": False, "new": None, "gone": False}
            elif card.s != known["card"]["s"]:
                known["new"] = card.json()  # somebody else than before: nothing goes there until the user agrees
            else:
                known["new"] = None
                if card.t > known["card"]["t"]:
                    known["card"] = card.json()     # never back to an older key
        for who, known in self.people.items():
            if who not in there:
                known["gone"] = True
        self.state["out"] = [o for o in self.state["out"] if not self.people.get(o["to"], {}).get("gone", True)]

    def can_write(self, who: str) -> bool:
        p = self.people.get(who)
        return p is not None and not p["gone"] and p["new"] is None

    def accept(self, who: str) -> None:
        """The user agrees to the new key of a device. It counts as not compared again."""
        p = self.people.get(who)
        if p and p["new"]:
            p["card"], p["new"], p["checked"] = p["new"], None, False
            self.circle.forget(who)
            for chat in self.chats.values():
                if chat["owner"] == self.me and who in chat["m"]:
                    chat["m"][who] = p["card"]["s"]

    def check(self, who: str, yes: bool = True) -> None:
        """The user has compared the numbers."""
        if who in self.people:
            self.people[who]["checked"] = yes

    def number(self, who: str) -> str:
        p = self.people[who]
        return cl.number(self.public, (p["new"] or p["card"])["s"])

    # -- chats ------------------------------------------------------------------------------------------
    def _chat(self, cid: str) -> dict[str, Any]:
        return self.chats.setdefault(cid, {"name": "", "owner": "", "m": {}, "rev": 0, "out": False, "unread": 0, "burn": 0, "msgs": []})

    def others(self, cid: str) -> list[str]:
        """Whom a message in this chat goes to."""
        if not cid.startswith(GROUP):
            return [cid] if self.can_write(cid) else []
        chat = self.chats.get(cid)
        if chat is None or chat["out"]:
            return []
        return [who for who, s in chat["m"].items() if who != self.me and self.can_write(who) and self.people[who]["card"]["s"] == s]

    def title(self, cid: str) -> str:
        return self.chats[cid]["name"] if cid.startswith(GROUP) else self.people.get(cid, {}).get("name", "")

    def order(self) -> list[str]:
        """All chats and everybody one could write to, the newest talk first."""
        ids = list(self.chats) + [who for who, p in self.people.items() if not p["gone"] and who not in self.chats]
        last = {cid: (self.chats.get(cid, {}).get("msgs") or [{"t": 0}])[-1]["t"] for cid in ids}
        return sorted(ids, key=lambda cid: (-last[cid], self.title(cid).casefold(), cid))

    def unread(self) -> int:
        return sum(c["unread"] for c in self.chats.values())

    def _post(self, who: Iterable[str], content: dict[str, Any], quiet: bool) -> None:
        content = {"t": self.now(), **content}
        self.state["out"] += [{"n": new_id(), "to": w, "c": content, "q": quiet} for w in who]
        del self.state["out"][:-MAX_OUT]

    def write(self, cid: str, text: str, *, secret: bool = False, burn: int = 0) -> Optional[dict]:
        text, to = clean(text), self.others(cid)
        if not text or not to:
            return None
        burn = burn if burn in BURN else 0
        msg = {"i": new_id(), "f": self.me, "t": self.now(), "x": text, "sec": bool(secret), "burn": burn,
               "open": True, "end": self.now() + burn if burn else 0, "to": to, "read": []}
        self._chat(cid)["msgs"].append(msg)
        self._post(to, {"k": "text", "i": msg["i"], "c": cid if cid.startswith(GROUP) else "", "x": text,
                        "sec": bool(secret), "burn": burn}, False)
        return msg

    def waiting(self, msg_id: str) -> bool:
        """Whether a message has not left this device yet."""
        return any(o["c"].get("i") == msg_id and o["c"]["k"] == "text" for o in self.state["out"])

    def read(self, cid: str) -> bool:
        """The chat is on the screen. True = something changed."""
        chat = self.chats.get(cid)
        if chat is None:
            return False
        seen: dict[str, list[str]] = {}
        for m in chat["msgs"]:
            if m["f"] != self.me and not m["open"] and not m["sec"]:
                self._opened(m)
                seen.setdefault(m["f"], []).append(m["i"])
        self._say_read(cid, seen)
        changed, chat["unread"] = bool(seen) or chat["unread"] > 0, 0
        return changed

    def uncover(self, cid: str, msg_id: str) -> None:
        """A secret message was tapped: only now it counts as read and its fuse burns."""
        for m in self.chats.get(cid, {}).get("msgs", []):
            if m["i"] == msg_id and not m["open"]:
                self._opened(m)
                self._say_read(cid, {m["f"]: [msg_id]})

    def _opened(self, m: dict) -> None:
        m["open"] = True
        if m["burn"]:
            m["end"] = self.now() + m["burn"]

    def _say_read(self, cid: str, seen: dict[str, list[str]]) -> None:
        if self.receipts:
            for who, ids in seen.items():
                if self.can_write(who):
                    for i in range(0, len(ids), 100):
                        self._post([who], {"k": "read", "c": cid if cid.startswith(GROUP) else "", "ids": ids[i:i + 100]}, True)

    def take_back(self, cid: str, msg_id: str) -> None:
        """Deletes a message here; one of my own at the others too."""
        chat = self.chats.get(cid)
        mine = chat and next((m for m in chat["msgs"] if m["i"] == msg_id), None)
        if not mine:
            return
        chat["msgs"].remove(mine)
        self.state["out"] = [o for o in self.state["out"] if o["c"].get("i") != msg_id]
        if mine["f"] == self.me:
            self._post([w for w in mine["to"] if self.can_write(w)], {"k": "del", "c": cid if cid.startswith(GROUP) else "", "ids": [msg_id]}, True)

    def forget(self, cid: str) -> None:
        """Deletes a chat on this device only. A group is left."""
        chat = self.chats.get(cid)
        if chat is None:
            return
        if cid.startswith(GROUP) and not chat["out"]:
            self._post(self.others(cid), {"k": "leave", "c": cid}, True)
        del self.chats[cid]

    def wipe(self) -> None:
        """Everything written and read, here."""
        for cid in list(self.chats):
            if cid.startswith(GROUP):
                self.chats[cid].update(msgs=[], unread=0)
            else:
                del self.chats[cid]

    # -- groups -------------------------------------------------------------------------------------------
    def make_group(self, name: str, members: Iterable[str]) -> str:
        who = [w for w in dict.fromkeys(members) if self.can_write(w)][:MAX_GROUP - 1]
        name = clean(name, MAX_NAME * 4)
        if not name or not who or not self.me:
            return ""
        cid = GROUP + new_id()
        chat = self._chat(cid)
        chat.update(name=name, owner=self.me, rev=1)
        chat["m"] = {self.me: self.public, **{w: self.people[w]["card"]["s"] for w in who}}
        self._tell_group(cid, who)
        return cid

    def can_change(self, cid: str) -> bool:
        chat = self.chats.get(cid)
        if chat is None or not cid.startswith(GROUP) or chat["out"]:
            return False
        owner = chat["owner"]
        return owner == self.me or self.circle.groups and self.circle.knows(owner) and owner in self.others(cid) \
            and self.circle.s["pals"][owner]["in"] == chat_sync.IN and self.circle.s["pals"][owner]["g"]

    def change_group(self, cid: str, name: str, members: Iterable[str]) -> bool:
        """The one who made the group does that. A device with the same settings (:mod:`chat_sync`) asks it to.
        Newcomers do not see what was written before."""
        chat = self.chats.get(cid)
        name = clean(name, MAX_NAME * 4)
        if name and self.can_change(cid) and chat["owner"] != self.me:
            hidden = [m for m in chat["m"] if m != self.me and not self.can_write(m)]       # nobody could choose them here
            self._post([chat["owner"]], {"k": "gset", "c": cid, "name": name, "ids": list(dict.fromkeys([*members, *hidden]))[:MAX_GROUP]}, True)
            return True
        if chat is None or chat["owner"] != self.me or chat["out"] or not name:
            return False
        before = self.others(cid)
        who = [w for w in dict.fromkeys(members) if self.can_write(w)][:MAX_GROUP - 1]
        chat.update(name=name, rev=chat["rev"] + 1)
        chat["m"] = {self.me: self.public, **{w: self.people[w]["card"]["s"] for w in who}}
        self._tell_group(cid, dict.fromkeys(before + who))
        return True

    def _tell_group(self, cid: str, who: Iterable[str]) -> None:
        chat = self.chats[cid]
        self._post(who, {"k": "group", "c": cid, "name": chat["name"], "m": dict(chat["m"]), "rev": chat["rev"]}, True)

    # -- letters that came in --------------------------------------------------------------------------------
    def _apply(self, who: str, c: dict[str, Any]) -> Optional[dict]:
        """Returns a new message to show, if it is one. LookupError = its group is not known yet."""
        kind, cid = c.get("k"), str(c.get("c") or "")
        s = self.people[who]["card"]["s"]
        if kind == "group":
            return self._apply_group(who, s, cid, c)
        if kind == "sync":
            return self.circle.hear(who, c)
        if cid:
            chat = self.chats.get(cid)
            if not cid.startswith(GROUP) or chat is None:
                raise LookupError(cid)
            if chat["out"] or chat["m"].get(who) != s:
                return None                     # not a member (any more)
        ids = [i for i in c.get("ids") or [] if isinstance(i, str)] if isinstance(c.get("ids"), list) else []
        if kind == "text":
            msg_id, now = str(c.get("i") or ""), self.now()
            text = clean(c.get("x"))
            if not _ID.fullmatch(msg_id) or not text or msg_id in self.state["seen"]:
                return None
            self.state["seen"][msg_id] = now
            sent = c.get("t") if type(c.get("t")) is int else now
            burn = c.get("burn") if c.get("burn") in BURN and type(c.get("burn")) is int else 0
            msg = {"i": msg_id, "f": who, "t": min(now, max(sent, now - 40 * DAY)), "x": text, "sec": c.get("sec") is True,
                   "burn": burn, "open": False, "end": 0, "to": [], "read": []}
            chat = self._chat(cid or who)
            chat["msgs"].append(msg)
            chat["unread"] += 1
            return {**msg, "chat": cid or who}
        chat = self.chats.get(cid or who)
        if chat is None:
            return None
        if kind == "gset" and cid:              # a device with the same settings changes a group of mine
            if chat["owner"] == self.me and self.circle.groups and self.circle.knows(who) and self.circle.s["pals"][who]["in"] == chat_sync.IN:
                self.change_group(cid, c.get("name"), [who, *ids])
        elif kind == "read":
            for m in chat["msgs"]:
                if m["i"] in ids and m["f"] == self.me and who in m["to"] and who not in m["read"]:
                    m["read"].append(who)
        elif kind == "del":                     # only what the sender wrote
            gone = [m for m in chat["msgs"] if m["i"] in ids and m["f"] == who]
            chat["unread"] = max(0, chat["unread"] - sum(not m["open"] for m in gone))
            chat["msgs"] = [m for m in chat["msgs"] if m not in gone]
        elif kind == "leave" and cid and who != chat["owner"]:
            chat["m"].pop(who, None)
        elif kind == "leave" and cid:
            chat["out"] = True                  # without its owner nobody could change it
        return None

    def _apply_group(self, who: str, s: str, cid: str, c: dict[str, Any]) -> None:
        members, rev, name = c.get("m"), c.get("rev"), clean(c.get("name"), MAX_NAME * 4)
        if not re.fullmatch(r"g:[0-9a-f]{16}", cid) or not isinstance(members, dict) or type(rev) is not int or not name \
                or not 1 <= len(members) <= MAX_GROUP or members.get(who) != s:
            return
        chat = self.chats.get(cid)
        if chat is not None and (chat["owner"] != who or rev <= chat["rev"]):
            return
        inside = members.get(self.me) == self.public
        if chat is None:
            if not inside:
                return
            chat = self._chat(cid)
            chat["owner"] = who
        chat.update(rev=rev, name=name, out=not inside)
        chat["m"] = {str(w): str(k) for w, k in members.items()}

    # -- one round --------------------------------------------------------------------------------------------
    def sync(self, post: Post, save: Callable[[], None] = lambda: None) -> list[dict]:
        """Brings and fetches everything. Returns the new messages. ``save`` keeps the state; a letter is only
        thrown away at the post office after that."""
        self._turn_keys()
        key = self.state["keys"][0]["t"]
        # The new private key has to be kept before anybody writes to it.
        if self.state["told"] != key:
            save()
        answer = post.people() if self.state["told"] == key else post.hello(self.card())
        mine = answer.get("card")
        if isinstance(mine, dict) and (mine.get("s"), mine.get("t")) != (self.public, key):
            answer = post.hello(self.card())        # the post office lost it or has somebody else's
        elif mine is None:
            answer = post.hello(self.card())
        self.state["told"] = key
        self._learn(answer)
        news = self._fetch(post, save)
        self.agree()
        self.circle.spread()
        self._bring(post)
        self.tidy()
        save()
        return news

    def _fetch(self, post: Post, save: Callable[[], None]) -> list[dict]:
        news: list[dict] = []
        held, self.state["held"] = self.state["held"], []
        news += [got for h in held if (got := self._open(h["f"], h["l"]))]
        for _ in range(50):
            letters = post.box()
            if not letters:
                break
            for letter in letters:
                got = self._open(str(letter.get("from") or ""), letter.get("l"))
                if got:
                    news.append(got)
            for who, content in self._early():
                try:
                    got = self._apply(who, content)
                except LookupError:
                    self.state["early"].append({"f": who, "c": content})
                    continue
                if got:
                    news.append(got)
            save()
            post.got([int(x["q"]) for x in letters])
        return news

    def _early(self) -> list[tuple[str, dict]]:
        early, self.state["early"] = self.state["early"], []
        return [(e["f"], e["c"]) for e in early[-MAX_EARLY:] if e["f"] in self.people]

    def _open(self, who: str, letter: Any) -> Optional[dict]:
        p = self.people.get(who)
        if p is None or p["gone"]:
            return None
        if p["new"] is not None:            # the user has to agree to the new key first
            self.state["held"] = (self.state["held"] + [{"f": who, "l": letter}])[-MAX_EARLY:]
            return None
        try:
            content = cl.unseal(self.state["s"], [k["p"] for k in self.state["keys"]], p["card"]["s"], letter)
        except cl.LetterError:
            return None
        try:
            return self._apply(who, content)
        except LookupError:
            self.state["early"].append({"f": who, "c": content})
            return None

    def _bring(self, post: Post) -> None:
        left: list[dict] = []
        out = self.state["out"]
        for at, o in enumerate(out):
            p = self.people.get(o["to"])
            if p is None or p["gone"]:
                continue
            if p["new"] is not None:
                left.append(o)
                continue
            try:
                letter = cl.seal(self.state["s"], cl.read_card(p["card"]), o["c"])
                refused = post.send(o["to"], o["n"], letter, o["q"])
            except cl.LetterError:
                continue
            except OSError:
                self.state["out"] = left + out[at:]
                raise
            if refused == "full":
                left.append(o)              # its box is full: later
            elif refused:
                self._not_sent(o)
        self.state["out"] = left

    def _not_sent(self, o: dict) -> None:
        """The post office does not take it for this reader, now or later. A message without any reader is a failed one."""
        for chat in self.chats.values():
            for m in chat["msgs"]:
                if o["c"]["k"] == "text" and m["i"] == o["c"]["i"] and o["to"] in m["to"]:
                    m["to"].remove(o["to"])

    def tidy(self) -> bool:
        """Burnt and old messages go. True = something went."""
        now, went = self.now(), False
        for chat in self.chats.values():
            keep = [m for m in chat["msgs"] if not (m["end"] and m["end"] <= now)
                    and not (self.keep_days and now - m["t"] > self.keep_days * DAY)]
            if len(keep) != len(chat["msgs"]):
                chat["msgs"], went = keep, True
                chat["unread"] = min(chat["unread"], sum(not m["open"] for m in keep))
        self.state["seen"] = {i: t for i, t in self.state["seen"].items() if now - t < SEEN_DAYS * DAY}
        for who in [w for w, p in self.people.items() if p["gone"] and w not in self.chats
                    and not any(w in c["m"] for c in self.chats.values())]:
            del self.people[who]
        return went

    def next_burn(self) -> int:
        """When the next message destroys itself, 0 = none is burning."""
        return min((m["end"] for c in self.chats.values() for m in c["msgs"] if m["end"]), default=0)
