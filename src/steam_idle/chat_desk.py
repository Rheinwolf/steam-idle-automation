"""The messenger behind a window or the server (v2.5.8): post office and the PC's own chats, kept in two sealed files.

:mod:`chat_post` carries letters nobody but their reader can open, :mod:`chat_client` is this PC as one of the
readers. Letters of the phones come in on the web server's threads; the PC's own round runs on the engine's thread.
A window changes the chats under :attr:`ChatDesk.lock` and asks for a round with :meth:`wake`.

No text of a message ever goes into the log, into an event for the phones or to the AI interface.
"""
from __future__ import annotations

import json
import socket
import threading
import time
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from . import chat_options, phones, safe_store, secret_box
from .debug_log import dlog_debug, dlog_warn

CLIENT_FILE = "messenger.json"          # keys and chats of this PC
OFFICE_FILE = "messenger_post.json"     # letters that wait for their reader, and the public cards
CLEAN_EVERY = 3600.0
NOTE_EVERY = 5.0        # one notification for everything that came in the meantime
PC = "pc"


class SealedFile:
    """JSON behind the program's master key. Nothing is written while the key is not at hand.
    There is no backup copy: a message that destroyed itself must not lie around next to it."""

    def __init__(self, path: Callable[[], Path], key: Callable[[], Optional[bytes]] = secret_box._key) -> None:
        self._path, self._key, self._last = path, key, ""

    def read(self) -> Any:
        path = self._path()
        data = safe_store.read_json(path, default={}, expect=dict, recover=False)
        if safe_store.last_status(path) == safe_store.STATUS_LOCKED:
            raise OSError("in use")         # never new keys only because a backup program holds the file
        key = self._key()
        text = data.get("sealed") if isinstance(data, dict) else None
        if not text or key is None:
            return None
        try:
            self._last = secret_box.decrypt(text, key)
            return json.loads(self._last)
        except (ValueError, TypeError, AttributeError):
            # Sealed on another PC, or damaged. It stays there in case it can be opened again one day.
            dlog_warn("messenger", f"{path.name} cannot be opened here, starting afresh")
            try:
                path.replace(path.with_name(path.name + ".corrupt"))
            except OSError:
                pass
            return None

    def write(self, state: Any) -> None:
        key = self._key()
        text = json.dumps(state, ensure_ascii=False, separators=(",", ":"))
        if key is None or text == self._last:
            return
        safe_store.atomic_write_json(self._path(), {"v": 1, "sealed": secret_box.encrypt(text, key)}, keep_backup=False)
        self._last = text


class ChatDesk:
    """``rows()`` = the paired phones; ``feed()`` = the event list of the running server or None;
    ``changed(news)`` tells the window that something moved, ``desktop(title, text)`` shows a notification,
    ``store(**settings)`` saves what another device has changed (:mod:`chat_sync`)."""

    def __init__(self, settings: Callable[[], Any], tr: Callable[[], Callable[..., str]], *,
                 rows: Callable[[], Iterable[dict]], feed: Callable[[], Any], folder: Callable[[], Path],
                 post: Callable[[Callable[[], None]], None], changed: Callable[[int], None] = lambda _n: None,
                 desktop: Callable[[str, str], None] = lambda _t, _x: None,
                 key: Callable[[], Optional[bytes]] = secret_box._key,
                 store: Callable[..., None] = lambda **_values: None,
                 clock: Callable[[], float] = time.time) -> None:
        self._store = store
        self._settings, self._tr, self._rows, self._feed, self._post = settings, tr, rows, feed, post
        self._changed, self._desktop, self._key, self._clock = changed, desktop, key, clock
        self.lock = threading.RLock()
        self._mine = SealedFile(lambda: folder() / CLIENT_FILE, key)
        self._letters = SealedFile(lambda: folder() / OFFICE_FILE, key)
        self.client: Any = None         # chat_client.Client once the messenger is open
        self.office: Any = None
        self.watched = ""               # the chat somebody is looking at right now
        self._waking = threading.Event()
        self._clean_at = 0.0
        self._asked: set[str] = set()   # offers of the same settings the user was told about
        self._untold: list[dict] = []   # came right after the last notification
        self._told_at = 0.0
        self._chose: Optional[bool] = None      # what the user just did with the same settings everywhere
        self._refused = ""              # "" | "library" | "key" | "busy"

    # -- opening ---------------------------------------------------------------------------------
    def options(self) -> dict[str, Any]:
        return chat_options.options_from(self._settings())

    def problem(self) -> str:
        """Why nobody can write: "off", "library" (cryptography is missing or too old), "key" (no master key),
        "busy" (another program holds the file) or ""."""
        if not self.options()["chat_on"]:
            return "off"
        self._open()
        return self._refused

    def _open(self) -> bool:
        if self.client is not None:
            return True
        with self.lock:
            if self.client is not None:
                return True
            try:
                from cryptography.hazmat.primitives import hpke  # noqa: F401 - from version 47
                from . import chat_client, chat_post
            except ImportError:
                self._refused = "library"
                return False
            if self._key() is None:
                self._refused = "key"
                return False
            self._refused = ""
            try:
                letters, mine = self._letters.read(), self._mine.read()
            except OSError:
                self._refused = "busy"
                return False
            self.office = chat_post.Office(self._rows, lambda: chat_options.rules(self.options()), name=socket.gethostname,
                                           state=letters, save=self._keep_letters, ring=self._ring, clock=self._clock)
            client = chat_client.Client(mine, clock=self._clock)
            self._take_options(client)
            client.agree = self._include
            if PC not in self.office.cards:         # the first phone that looks shall find this PC already
                try:
                    self._mine.write(client.state)
                    self.office.hello(PC, client.card())
                except OSError:
                    pass
            self.client = client        # last: whoever sees it may use both
        return True

    def _take_options(self, client: Any) -> None:
        o = self.options()
        client.receipts, client.key_days, client.keep_days = o["chat_receipts"], o["chat_key_days"], o["chat_keep_days"]
        what = o["chat_sync_what"]
        own = [k for k in chat_options.SHARED if k not in what] + [k for k in chat_options.MORE if k not in o["chat_sync_more"]]
        client.circle.own(self._shared(), own, chat_options.GROUPS in what)

    def _shared(self) -> dict[str, str]:
        return chat_options.shared_from(self.options()) | chat_options.more_from(self._settings())

    def _share(self) -> bool:
        """Sets here what another device has changed. True = something was."""
        circle, new = self.client.circle, {}
        now = self._shared()
        for name, text in circle.wanted().items():
            if now.get(name) == circle.s["mine"][name]:     # else the user has just changed it here, and that is later
                known = chat_options.shared_to(name, text)
                if known:                               # else a newer version knows what that is
                    new.update(known)
                    circle.took(name, text)
        if new:
            self._store(**new)
            self._take_options(self.client)
            self.client.tidy()
            self._keep_mine()
        return bool(new)

    def _include(self) -> None:
        """v3.1.5: ``remote_sync_phones`` and the circle say the same. The setting is on from the start: the phones that may
        change settings are asked, and they agree by themselves. Who once said no here (before v3.1.5 as well) has said no."""
        circle, s = self.client.circle, self._settings()
        want, seen = bool(getattr(s, "remote_sync_phones", True)), circle.s.get("pc")
        if self._chose is not None or seen is None and not circle.on and circle.s["off"]:   # in this window, or before v3.1.5
            chose, self._chose = bool(self._chose), None
            if want != chose:
                self._store(remote_sync_phones=chose)
            want = chose
        if want:
            role = phones.CONTROL if getattr(s, "remote_control_settings", True) else phones.ADMIN
            circle.include([row["id"] for row in self._rows() if phones.may(row["role"], role)])
        elif circle.on:
            circle.stop()
        circle.s["pc"] = want

    def _keep_letters(self, state: dict) -> None:
        self._letters.write(state)

    def _keep_mine(self) -> None:
        self._mine.write(self.client.state)

    # -- the phones (threads of the web server) ------------------------------------------------------
    def on(self) -> bool:
        return self.problem() == ""

    def answer(self, me: str, method: str, what: str, body: dict) -> tuple[int, dict]:
        if self.problem():
            return 403, {"ok": False, "error": self._tr()("ch_off_pc"), "denied": "chat"}
        from . import chat_post
        try:
            status, out = chat_post.answer(self.office, me, method, what, body)
        except OSError as exc:              # the disk is full: the phone keeps its letter and tries again
            dlog_warn("messenger", f"post office cannot save: {type(exc).__name__}")
            return 503, {"ok": False, "error": "try again"}
        if what == "hello" and status == 200:
            self.wake()                     # somebody new to write to
        return status, out

    def _ring(self, ident: str) -> None:
        if ident == PC:
            self.wake()
            return
        feed = self._feed()
        if feed is not None:
            feed.emit("chat", to=[ident])

    def signed_out(self, ids: list[str]) -> None:
        """These phones were signed off: their letters go, and nobody can write to them any more."""
        if self._open():
            self.office.sign_out(ids)
            self.wake()

    # -- this PC ----------------------------------------------------------------------------------------
    def wake(self) -> None:
        """Bring and fetch letters soon. Any thread; many calls make one round."""
        if not self._waking.is_set():
            self._waking.set()
            self._post(self._round)

    def _round(self) -> None:
        self._waking.clear()
        if self.problem():
            return
        try:
            with self.lock:
                self._take_options(self.client)
                news = self.client.sync(self.office.of(PC), self._keep_mine)
                if self.watched and self.client.read(self.watched):
                    self.client.sync(self.office.of(PC), self._keep_mine)
                self._share()
                asks = {who: self.client.people[who]["name"] for who in self.client.circle.asking()}
        except OSError as exc:
            dlog_warn("messenger", f"cannot save: {type(exc).__name__}")
            return
        if news:
            dlog_debug("messenger", f"{len(news)} new message(s)")
        fresh = [m for m in news if m["chat"] != self.watched]
        self._changed(len(fresh))
        for who in asks.keys() - self._asked:
            if self.options()["chat_note"] != "off":
                self._desktop(self._tr()("ch_title"), self._tr()("ch_sync_ask", name=asks[who]))
        self._asked = set(asks)
        self._untold += fresh
        self._tell_soon()

    def _tell_soon(self) -> None:
        now = self._clock()
        if self._untold and abs(now - self._told_at) >= NOTE_EVERY:
            news, self._untold, self._told_at = self._untold, [], now
            self._tell(news)

    def _tell(self, news: list[dict]) -> None:
        note, t = self.options()["chat_note"], self._tr()
        if note == "off":
            return
        title, last = t("ch_title"), news[-1]
        with self.lock:
            if last["chat"] not in self.client.chats:
                return                  # deleted or destroyed meanwhile
            person = self.client.people.get(last["f"], {}).get("name", "?")
            group = self.client.title(last["chat"]) if last["chat"] != last["f"] else ""
        if len(news) > 1:
            self._desktop(title, t("ch_note_many", count=len(news)))
        elif note == "some":
            self._desktop(title, t("ch_note_one"))
        elif note == "full" and not last["sec"]:
            self._desktop(f"{person} · {group}" if group else person, last["x"][:200])
        else:
            self._desktop(title, t("ch_note_from", name=f"{person} · {group}" if group else person))

    def tick(self, _now: float = 0.0) -> None:
        """Once a second on the engine's thread."""
        if not self.options()["chat_on"] or self._feed() is None and self.client is None or not self._open():
            return
        now = self._clock()
        self._tell_soon()
        if not self._clean_at or abs(now - self._clean_at) >= CLEAN_EVERY:
            self._clean_at = now
            try:
                self.office.sign_out()
                self.office.tidy()
            except OSError:
                pass
            self.wake()
        elif 0 < self.client.next_burn() <= now:
            with self.lock:
                went = self.client.tidy()
                try:
                    self._keep_mine()
                except OSError:
                    pass
            if went:
                self._changed(0)

    def close(self) -> None:
        if self.client is not None:
            with self.lock:
                try:
                    self._keep_mine()
                except OSError:
                    pass

    # -- for the window ---------------------------------------------------------------------------------
    def do(self, work: Callable[[Any], Any]) -> Any:
        """``work(client)`` changes something, then the letters go out. Any thread."""
        with self.lock:
            self._take_options(self.client)
            circle = self.client.circle
            before = circle.on, circle.s["off"]
            out = work(self.client)
            if before != (circle.on, circle.s["off"]):
                self._chose = circle.on
        self.wake()
        return out

    def unread(self) -> int:
        if self.client is None:
            return 0
        with self.lock:
            return self.client.unread()
