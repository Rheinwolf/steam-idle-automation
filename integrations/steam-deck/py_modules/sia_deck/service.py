"""What the panel calls: paired PCs, their status and the messages in the background."""
from __future__ import annotations

import asyncio
import threading
import time
import uuid
from typing import Any, Awaitable, Callable, Optional

from . import remote
from .remote import Link, RemoteError
from .store import PREFS, Store

ACTIONS = ("playtime_start", "playtime_stop", "achievements_start", "achievements_stop", "free_start", "free_stop",
           "library_reload", "set_playtime_slots", "game_toggle")
# event of the PC -> the option that switches its message
NOTIFY = {
    "playtime_finished": "notify_finished", "achievements_finished": "notify_finished", "free_finished": "notify_finished",
    "playtime_started": "notify_started", "achievements_started": "notify_started", "free_started": "notify_started",
    "playtime_stopped": "notify_stopped", "achievements_stopped": "notify_stopped", "free_stopped": "notify_stopped",
    "playtime_standby": "notify_standby", "achievements_standby": "notify_standby",
    "game_finished": "notify_game_finished", "free_claimed": "notify_free_claimed", "notice": "notify_notice",
    "paused": "notify_paused", "resumed": "notify_paused", "offline": "notify_offline", "online": "notify_offline",
}


def messages(events: list[dict], prefs: dict) -> list[dict]:
    """The events that become a message. Many finished games (after standby) become one, claimed packages are added up."""
    out: list[dict] = []
    games: list[str] = []
    claimed = 0
    for event in events:
        kind = event.get("kind")
        if not prefs.get(NOTIFY.get(kind, ""), False):
            continue
        if kind == "game_finished":
            games.append(str(event.get("name") or event.get("appid") or "?"))
        elif kind == "free_claimed":
            claimed += int(event.get("count") or 0)
        elif kind == "notice":
            out.append({"kind": kind, "title": str(event.get("title") or "")[:120], "text": str(event.get("text") or "")[:300]})
        else:
            out = [m for m in out if m["kind"] != kind]     # only the newest of the same kind
            out.append({"kind": kind, **({"reason": event["reason"]} if event.get("reason") else {})})
    if len(games) >= prefs["notify_group_from"]:
        out.append({"kind": "games_finished", "count": len(games)})
    else:
        out += [{"kind": "game_finished", "name": name} for name in games]
    if claimed:
        out.append({"kind": "free_claimed", "count": claimed})
    return out


class Watch:
    """What the background check remembers of one PC."""

    def __init__(self) -> None:
        self.seq: Optional[int] = None      # None: the first look only notes where the PC is
        self.paused: Optional[str] = None
        self.lost_since: Optional[float] = None
        self.told_offline = False

    def feed(self, answer: dict) -> list[dict]:
        seq = int(answer.get("seq") or 0)
        events = [e for e in answer.get("events") or [] if isinstance(e, dict)]
        first, self.seq = self.seq is None, seq
        return [] if first else events

    def state(self, status: dict) -> list[dict]:
        """``paused`` is no event of the PC, so it is compared here."""
        modes = [m for m in (status.get("playtime"), status.get("achievements")) if isinstance(m, dict)]
        reason = next((str(m["paused"]) for m in modes if m.get("paused")), "")
        before, self.paused = self.paused, reason
        if before is None or before == reason:
            return []
        if reason:
            return [{"kind": "paused", "reason": reason}]
        return [{"kind": "resumed"}] if any(m.get("running") for m in modes) else []

    def reachable(self, ok: bool, minutes: int, now: float) -> list[dict]:
        if ok:
            told, self.told_offline, self.lost_since = self.told_offline, False, None
            return [{"kind": "online"}] if told else []
        if self.lost_since is None:
            self.lost_since = now
        if not self.told_offline and now - self.lost_since >= minutes * 60:
            self.told_offline = True
            return [{"kind": "offline"}]
        return []


class Service:
    def __init__(self, folder: str, emit: Callable[..., Awaitable[Any]], log: Any, version: str = "") -> None:
        self.store = Store(folder)
        self.emit = emit
        self.log = log
        self.version = version
        self.links: dict[str, Link] = {}
        self.watches: dict[str, Watch] = {}
        self._locks: dict[str, threading.Lock] = {}
        self._save_lock = threading.Lock()
        self._wake = asyncio.Event()

    def load(self) -> None:
        self.store.load()

    def save(self) -> None:
        with self._save_lock:
            try:
                self.store.save()
            except OSError as exc:
                self.log.error("settings not saved: %s", exc.__class__.__name__)
                raise RemoteError("not_saved") from None

    def _link_changed(self) -> None:
        try:
            self.save()
        except RemoteError:
            pass        # works on with the new address, the log has the reason

    async def _ask(self, pc_id: str, what: Callable[[Link], dict]) -> dict:
        pc = self.store.find(pc_id)
        if pc is None:
            raise RemoteError("no_pc")
        link = self.links.setdefault(pc_id, Link(pc, self._link_changed))
        lock = self._locks.setdefault(pc_id, threading.Lock())

        def run() -> dict:
            with lock:      # one at a time per PC: both may change address and certificate
                return what(link)
        return await asyncio.to_thread(run)

    # -- for the panel: every answer is {"ok": True, …} or {"ok": False, "error": code, "detail": …} --------
    async def answer(self, work: Awaitable[dict]) -> dict:
        try:
            return {"ok": True, **await work}
        except RemoteError as exc:
            return {"ok": False, "error": exc.code, "detail": exc.detail}
        except Exception as exc:  # noqa: BLE001 - the panel must always get an answer
            self.log.error("unexpected: %s", exc.__class__.__name__)
            return {"ok": False, "error": "internal", "detail": exc.__class__.__name__}

    async def state(self) -> dict:
        """Settings and PCs for the panel. Codes, passwords and fingerprints stay in the backend."""
        return {"prefs": dict(self.store.prefs), "defaults": {k: d for k, (d, _a) in PREFS.items()},
                "current": self.store.current, "version": self.version,
                "pcs": [{k: pc[k] for k in ("id", "name", "host", "port", "tls", "app")} for pc in self.store.pcs]}

    async def set_prefs(self, changes: dict) -> dict:
        self.store.set_prefs(changes if isinstance(changes, dict) else {})
        await asyncio.to_thread(self.save)
        self._wake.set()
        return await self.state()

    async def reset_prefs(self) -> dict:
        return await self.set_prefs({k: d for k, (d, _a) in PREFS.items()})

    async def search(self, port: int = remote.DEFAULT_PORT) -> dict:
        def run() -> list[dict]:
            out = []
            for hit in remote.broadcast(port):
                try:
                    out.append(remote.look(hit["host"], hit["port"], hit["tls"]))
                except RemoteError:
                    continue
            return sorted(out, key=lambda pc: (pc["name"].lower(), pc["host"]))
        return {"found": await asyncio.to_thread(run)}

    async def look(self, address: str) -> dict:
        """Before pairing: who is there, with the fingerprint to compare. A pairing link already has everything."""
        where = remote.parse_address(address)
        info = await asyncio.to_thread(remote.look, where["host"], where["port"], True if where["fp"] else None)
        if where["fp"] and where["fp"] != info["fp"]:
            raise RemoteError("cert_changed")
        return {"pc": info, "known": bool(where["fp"]), "code": where["code"]}

    async def pair(self, host: str, port: int, tls: bool, fingerprint: str, code: str) -> dict:
        pc = await asyncio.to_thread(remote.pair, host, int(port), bool(tls), fingerprint, code)
        old = next((p for p in self.store.pcs if (p["host"], p["port"]) == (pc["host"], pc["port"])
                    or (pc["secret"] and p["secret"] == pc["secret"])), None)
        pc["id"] = old["id"] if old else uuid.uuid4().hex
        if old:
            self.store.pcs[self.store.pcs.index(old)] = pc
        else:
            self.store.pcs.append(pc)
        self._forget(pc["id"])
        self.store.select(pc["id"])
        await asyncio.to_thread(self.save)
        self._wake.set()
        return await self.state()

    def _forget(self, pc_id: str) -> None:
        for table in (self.links, self.watches, self._locks):
            table.pop(pc_id, None)

    async def remove(self, pc_id: str) -> dict:
        self.store.pcs = [pc for pc in self.store.pcs if pc["id"] != pc_id]
        self._forget(pc_id)
        self.store.select(self.store.current)
        await asyncio.to_thread(self.save)
        return await self.state()

    async def select(self, pc_id: str) -> dict:
        self.store.select(pc_id)
        await asyncio.to_thread(self.save)
        self._wake.set()
        return await self.state()

    async def status(self, pc_id: str) -> dict:
        return {"status": await self._ask(pc_id, Link.status)}

    async def games(self, pc_id: str, name: str, flt: str, query: str, offset: int, limit: int) -> dict:
        return await self._ask(pc_id, lambda link: link.games(name, flt, query, offset, limit))

    async def action(self, pc_id: str, name: str, extra: Optional[dict] = None) -> dict:
        if name not in ACTIONS:
            raise RemoteError("refused", name)
        return {"message": str((await self._ask(pc_id, lambda link: link.action(name, extra))).get("message") or "")}

    # -- in the background --------------------------------------------------------
    async def check(self, pc: dict, now: Optional[float] = None) -> list[dict]:
        """One look at one PC: tells the panel's icon how it is and returns the messages to show."""
        watch = self.watches.setdefault(pc["id"], Watch())
        prefs = self.store.prefs
        now = time.monotonic() if now is None else now
        try:
            status = await self._ask(pc["id"], Link.status)
            answer = await self._ask(pc["id"], lambda link: link.events(watch.seq or 0))
            if watch.seq is not None and int(answer.get("seq") or 0) < watch.seq:
                answer = await self._ask(pc["id"], lambda link: link.events(0))      # the program was restarted
        except RemoteError as exc:
            status, error, found = None, exc.code, watch.reachable(exc.code != "offline", prefs["offline_minutes"], now)
        else:
            error, found = "", watch.reachable(True, prefs["offline_minutes"], now) + watch.feed(answer) + watch.state(status)
        if self.store.find(pc["id"]) is None:
            return []       # removed meanwhile
        if pc["id"] == self.store.current:
            await self.emit("sia_status", pc["id"], status, error)
        return messages(found, prefs)

    async def run(self) -> None:
        while True:
            self._wake.clear()
            if self.store.prefs["background"]:
                for pc in list(self.store.pcs):
                    try:
                        found = await self.check(pc)
                        if found:
                            await self.emit("sia_messages", pc["name"], found)
                    except Exception as exc:  # noqa: BLE001 - the next round tries again
                        self.log.error("background check: %s", exc.__class__.__name__)
            try:
                await asyncio.wait_for(self._wake.wait(), self.store.prefs["background_seconds"])
            except asyncio.TimeoutError:
                pass
