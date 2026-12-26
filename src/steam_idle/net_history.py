"""When the internet was gone (v5.2.3), and which address the PC and its phones have.

Every outage :class:`net_desk.NetDesk` sees is written into ``steam_cache.db``, so it can still be looked up after its
message was read. What the comparison with Steam found is added when it is known. The phones say for themselves which
addresses they have; the public one of the PC is asked for when somebody looks, never in the background.

Endpoint ``/api/v1/net`` (docs/REMOTE_API.md). The document is ``net_history``: ``{"version": 1, "outages": {"<unix
start>": {"end", "seconds", "games", "verdict", "missing"}}, "phones": {"<id>": {"addresses", "public", "country", "at"}}}``.
"""
from __future__ import annotations

import socket
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Optional

from . import cache_store, config as cfg, own_addresses as own
from .debug_log import dlog_warn

DOC = "net_history"
VERSION = 1
DAYS_MAX, DAYS_DEFAULT = 3650, 365
KEEP_MAX = 5000             # outages; the oldest go first
PAGE_MAX = 1000
PUBLIC_SECONDS = 300.0      # so long an answer about the public address is good, unless the adapters changed
WAIT_SECONDS = 4.0          # a phone waits this long for a new one
VERDICTS = ("", "good", "partly", "unsure")


def options_from(source: Any) -> dict[str, Any]:
    """``net_keep``, ``net_keep_short``, ``net_keep_days`` (0 = for good) and ``net_public_ip``, always usable."""
    get = source.get if isinstance(source, Mapping) else lambda k, d: getattr(source, k, d)
    days = get("net_keep_days", DAYS_DEFAULT)
    if isinstance(days, bool) or not isinstance(days, (int, float)) or days != days:
        days = DAYS_DEFAULT
    return {"net_keep_days": int(max(0, min(DAYS_MAX, days))),
            **{key: get(key, True) is not False for key in ("net_keep", "net_keep_short", "net_public_ip")}}


def _count(value: Any) -> int:
    return int(value) if isinstance(value, (int, float)) and not isinstance(value, bool) and 0 <= value < 1e11 else 0


def _outage(raw: Any) -> Optional[dict[str, Any]]:
    if not isinstance(raw, dict) or not _count(raw.get("end")):
        return None
    verdict = raw.get("verdict")
    return {"end": _count(raw["end"]), "seconds": _count(raw.get("seconds")), "games": _count(raw.get("games")),
            "verdict": verdict if verdict in VERDICTS else "", "missing": _count(raw.get("missing"))}


def clean_addresses(raw: Any) -> list[dict[str, str]]:
    """What a phone says about itself, checked."""
    out = []
    for row in raw[:own.MAX] if isinstance(raw, list) else []:
        if isinstance(row, dict) and isinstance(row.get("ip"), str) and own.useful(row["ip"]):
            kind = row.get("kind")
            out.append({"ip": row["ip"], "kind": kind if kind in own.KINDS[:-1] else own.OTHER})
    return out


class NetHistory:
    """The document and the addresses; asked by the threads of the remote server and by the window.

    ``open_ones()``: starts of the outages that are still being compared with Steam. ``read(id)`` marks the message
    about an outage as read."""

    def __init__(self, options: Callable[[], Any], folder: Callable[[], Path] = lambda: cfg.CACHE_DIR, *,
                 open_ones: Callable[[], Iterable[int]] = tuple, read: Callable[[int], None] = lambda _id: None,
                 clock: Callable[[], float] = time.time, local: Callable[[], list[own.Address]] = own.addresses,
                 public: Callable[[], Optional[dict[str, str]]] = own.public_address) -> None:
        self._options, self._folder, self._clock = options, folder, clock
        self._open_ones, self._read_note, self._local, self._ask_public = open_ones, read, local, public
        self._lock = threading.Lock()
        self._public: Optional[dict[str, Any]] = None
        self._public_for: Optional[tuple[str, ...]] = None      # the adapters it was asked for
        self._public_at = 0.0
        self._asking: Optional[threading.Thread] = None

    # -- the document --------------------------------------------------------------------------------
    def _path(self) -> Path:
        return Path(self._folder()) / f"{DOC}.json"

    def _load(self) -> tuple[dict[int, dict[str, Any]], dict[str, dict[str, Any]]]:
        try:
            raw = cache_store.load(self._path(), {})
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("cache", f"{DOC} not read: {exc.__class__.__name__}")
            return {}, {}
        if not isinstance(raw, dict) or raw.get("version") != VERSION:
            return {}, {}
        rows, phones = raw.get("outages"), raw.get("phones")
        outages = {int(k): o for k, v in (rows if isinstance(rows, dict) else {}).items()
                   if str(k).isdigit() and (o := _outage(v)) is not None}
        return outages, {str(k): v for k, v in (phones if isinstance(phones, dict) else {}).items() if isinstance(v, dict)}

    def _save(self, outages: Mapping[int, dict[str, Any]], phones: Mapping[str, dict[str, Any]]) -> None:
        days = options_from(self._options())["net_keep_days"]
        oldest = self._clock() - days * 86400 if days else 0
        keys = sorted(k for k in outages if outages[k]["end"] >= oldest)[-KEEP_MAX:]
        try:
            cache_store.save(self._path(), {"version": VERSION, "outages": {str(k): outages[k] for k in keys}, "phones": dict(phones)})
        except (OSError, ValueError, sqlite3.Error) as exc:
            dlog_warn("cache", f"{DOC} not saved: {exc.__class__.__name__}")

    def add(self, start: float, end: float, *, seconds: float, games: int = 0, short: bool = False) -> bool:
        """An outage is over. ``short``: shorter than what the messages are for."""
        o = options_from(self._options())
        if not o["net_keep"] or (short and not o["net_keep_short"]):
            return False
        with self._lock:
            outages, phones = self._load()
            outages[int(start)] = {"end": int(end), "seconds": int(seconds), "games": games, "verdict": "", "missing": 0}
            self._save(outages, phones)
        return True

    def judged(self, starts: Iterable[int], verdict: str, missing: int = 0) -> None:
        """What Steam knew afterwards. Outages in a row are compared together; what is missing stands with the last one."""
        starts = sorted(starts)
        with self._lock:
            outages, phones = self._load()
            known = [s for s in starts if s in outages]
            for s in known:
                outages[s].update(verdict=verdict if verdict in VERDICTS else "", missing=missing if s == known[-1] else 0)
            if known:
                self._save(outages, phones)

    def clear(self) -> None:
        with self._lock:
            self._save({}, self._load()[1])

    def forget_phones(self, idents: Iterable[str]) -> None:
        gone = set(idents)
        with self._lock:
            outages, phones = self._load()
            if gone & set(phones):
                self._save(outages, {k: v for k, v in phones.items() if k not in gone})

    def history(self, limit: int = 100, since: int = 0) -> dict[str, Any]:
        """The newest ``limit`` outages, newest first, and what all of them say."""
        with self._lock:
            outages, _phones = self._load()
        waiting = set(self._open_ones())
        rows = [{"start": s, **o, "verdict": "checking" if s in waiting else o["verdict"]}
                for s, o in sorted(outages.items(), reverse=True) if o["end"] >= since]
        return {"keep": options_from(self._options())["net_keep"], "total": len(rows), "seconds": sum(r["seconds"] for r in rows),
                "longest": max((r["seconds"] for r in rows), default=0), "outages": rows[:max(1, min(PAGE_MAX, limit))]}

    # -- the addresses -------------------------------------------------------------------------------
    def pc(self, wait: float = WAIT_SECONDS, fresh: bool = False) -> dict[str, Any]:
        """This PC. ``wait``: so many seconds the public address may take; without an answer the last one stays."""
        local, on = self._local(), options_from(self._options())["net_public_ip"]
        if on:
            self._look(tuple(a.ip for a in local), wait, fresh)
        return {"name": socket.gethostname(), "addresses": [
                    {**a._asdict(), "kind": own.OTHER if a.kind == own.VIRTUAL else a.kind} for a in local], "public_on": on,
                "public": self._public if on else None}

    def _look(self, mine: tuple[str, ...], wait: float, fresh: bool) -> None:
        with self._lock:
            changed = mine != self._public_for
            if changed:
                self._public = None         # the VPN went on or off: the old one is wrong for sure
            if changed or fresh or self._clock() - self._public_at >= PUBLIC_SECONDS:
                if self._asking is None or not self._asking.is_alive():
                    self._asking = threading.Thread(target=self._work, args=(mine,), name="public-address", daemon=True)
                    self._asking.start()
            asking = self._asking
        if asking is not None and wait > 0:
            asking.join(wait)

    def _work(self, mine: tuple[str, ...]) -> None:
        got = self._ask_public()
        with self._lock:
            self._public_for = mine
            if got is not None:
                self._public, self._public_at = {**got, "at": int(self._clock())}, self._clock()
            else:
                self._public_at = 0.0       # the next look asks again

    def phones(self, rows: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
        """The paired phones that said which addresses they have."""
        with self._lock:
            _outages, said = self._load()
        return [{"id": r["id"], "name": r["name"], "way": r.get("way", ""), "addresses": clean_addresses(p.get("addresses")),
                 "public": p["public"] if isinstance(p.get("public"), str) else "", "country": str(p.get("country") or "")[:2],
                 "at": _count(p.get("at"))} for r in rows if (p := said.get(r["id"])) is not None]

    # -- the endpoint --------------------------------------------------------------------------------
    def answer(self, limit: int = 100, since: int = 0) -> dict[str, Any]:
        """Answer of ``GET /api/v1/net``."""
        return {"ok": True, "pc": self.pc(), "history": self.history(limit, since)}

    def post(self, phone: str, body: Mapping[str, Any]) -> dict[str, Any]:
        """Answer of ``POST /api/v1/net``. ``phone`` is "" for the shared code: nobody knows whose address that is."""
        what = body.get("do")
        if what == "read":
            self._read_note(_count(body.get("id")))
            return {"ok": True}
        if what != "addresses":
            return {"ok": False, "error": "unknown"}
        found, public = clean_addresses(body.get("addresses")), body.get("public")
        country = str(body.get("country") or "").upper()
        if phone:
            with self._lock:
                outages, phones = self._load()
                if not found and not public:
                    phones.pop(phone, None)         # it does not want to say so any more
                else:
                    phones[phone] = {"addresses": found, "public": public if isinstance(public, str) and own.useful(public) else "",
                                     "country": country if len(country) == 2 and country.isalpha() else "", "at": int(self._clock())}
                self._save(outages, phones)
        return {"ok": True}
