"""Marked games and packs together into the Steam cart (v4.5.4).

The app only fills the cart. Paying is not built in anywhere: the last step is always the
person's own click on Steam's page.

* :class:`Marks` – what is marked in the store lists.
* :func:`check` – today's price of everything marked, and what is better left out (owned, free,
  not out yet, already in the cart, part of a marked bundle).
* :class:`Client` – reads the cart and adds to it, with the Steam login of the app.

Nothing here talks to Tk; the Flutter app has the same rules in ``lib/core/cart.dart``.
"""

from __future__ import annotations

import http.client
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Optional

from . import bundles, other_device
from .bundles import BUNDLE, SUB, _int
from .catalog import STORE_COUNTRY

APP = "app"
CART_URL = "https://store.steampowered.com/cart/"
CART_IN_STEAM = "steam://openurl/" + CART_URL
SERVICE = "https://api.steampowered.com/IAccountCartService/{method}/v1/"
TIMEOUT = 30
MAX_BYTES = 8_000_000

LOGIN, BUSY, NETWORK, CHANGED = "login", "busy", "network", "changed"
LOGIN_RESULTS, BUSY_RESULTS = {5, 15, 21, 26, 27, 65}, {10, 16, 20, 25, 84}

# why something marked is not put into the cart
OWNED, FREE, SOON, GONE, IN_CART, IN_BUNDLE, LIMIT = "owned", "free", "soon", "gone", "in_cart", "in_bundle", "limit"
OPEN = ("browser", "steam", "none")
LIMITS = {"cart_max_items": (50, 1, 200), "cart_batch": (10, 1, 50), "cart_pause_ms": (1000, 250, 10000)}


class CartError(Exception):
    """``kind`` says what to tell the person; the text never holds an address or the login."""

    def __init__(self, kind: str, detail: str = "") -> None:
        super().__init__(detail or kind)
        self.kind, self.detail = kind, detail


# -- marks -----------------------------------------------------------------------------
@dataclass(frozen=True)
class Mark:
    kind: str           # APP | SUB | BUNDLE
    id: int
    name: str
    price: int          # cents as the list showed them, -1 = unknown

    @property
    def key(self) -> str:
        return f"{self.kind}:{self.id}"


class Marks:
    """The marked rows of both lists, in the order they were marked."""

    def __init__(self) -> None:
        self._marks: dict[str, Mark] = {}

    def __contains__(self, key: str) -> bool:
        return key in self._marks

    def __len__(self) -> int:
        return len(self._marks)

    def all(self) -> list[Mark]:
        return list(self._marks.values())

    @property
    def total(self) -> int:
        return sum(max(0, m.price) for m in self._marks.values())

    def set(self, marks: Iterable[Mark], on: bool = True) -> None:
        for m in marks:
            if on:
                self._marks[m.key] = m
            else:
                self._marks.pop(m.key, None)

    def toggle(self, mark: Mark) -> bool:
        on = mark.key not in self._marks
        self.set([mark], on)
        return on

    def drop(self, keys: Iterable[str]) -> None:
        for key in list(keys):
            self._marks.pop(key, None)

    def clear(self) -> None:
        self._marks.clear()


def of_pack(pack: bundles.Pack) -> Mark:
    return Mark(pack.kind, pack.id, pack.name, pack.price)


def of_app(appid: int, app: Any) -> Mark:
    """A row of the game list (:class:`catalog.CatalogApp`)."""
    return Mark(APP, appid, app.name or f"App {appid}", 0 if app.free else app.price)


# -- today's prices ----------------------------------------------------------------------
@dataclass(frozen=True)
class Line:
    mark: Mark
    kind: str           # SUB | BUNDLE, what really goes into the cart
    id: int
    price: int          # cents, today

    @property
    def key(self) -> str:
        return f"{self.kind}:{self.id}"


@dataclass
class Plan:
    lines: list[Line] = field(default_factory=list)
    left_out: list[tuple[Mark, str]] = field(default_factory=list)

    @property
    def total(self) -> int:
        return sum(x.price for x in self.lines)

    @property
    def dearer(self) -> list[Line]:
        """What costs more today than the list showed."""
        return [x for x in self.lines if 0 <= x.mark.price < x.price]


def app_option(item: dict) -> Optional[tuple[int, int]]:
    """``(package, cents)``: the cheapest way to buy only this app. Bundles and subscriptions do not count."""
    options = item.get("purchase_options") or [item.get("best_purchase_option")]
    found = []
    for o in options:
        if not isinstance(o, dict) or not _int(o.get("packageid")) or o.get("requires_shipping") \
                or o.get("package_group") not in (None, "", "default"):
            continue
        price = _int(o.get("final_price_in_cents"), -1)
        if price >= 0:
            found.append((price, _int(o.get("packageid"))))
    if not found:
        return None
    price, package = min(found)
    return package, price


def check(marks: Iterable[Mark], owned: Iterable[int] = (), in_cart: Iterable[str] = (), limit: int = 200, *,
          opener: Callable[..., Any] = urllib.request.urlopen, language: str = "english") -> Plan:
    """Ask Steam for today's price of every mark. ``in_cart``: keys such as ``sub:469``."""
    marks, owned, taken = list(marks), frozenset(owned), set(in_cart)
    items: dict[str, dict] = {}
    names = {APP: "appid", SUB: "packageid", BUNDLE: "bundleid"}
    for i in range(0, len(marks), 100):
        part = marks[i:i + 100]
        try:
            answer = bundles.fetch_items([{names[m.kind]: m.id} for m in part], opener, language,
                                         {"include_all_purchase_options": True})
        except bundles.BundleError as exc:
            raise CartError(BUSY if "429" in str(exc) or "HTTP 5" in str(exc) else NETWORK, str(exc)) from None
        for item in answer:
            kind = {0: APP, 1: SUB, 2: BUNDLE}.get(_int(item.get("item_type"), -1))
            items[f"{kind}:{_int(item.get('id') or item.get('appid'))}"] = item
    plan = Plan()
    inside = {_int(a): m.key for m in marks if m.kind != APP and m.key in items
              for a in items[m.key].get("included_appids") or []}
    for m in marks:
        reason, line = "", None
        item = items.get(m.key)
        if m.kind == APP and m.id in owned:
            reason = OWNED
        elif item is None or _int(item.get("success")) != 1:
            reason = GONE
        elif m.kind == APP and m.id in inside:
            reason = IN_BUNDLE
        elif m.kind == APP:
            option = app_option(item)
            if item.get("is_free") or option and option[1] == 0:
                reason = FREE
            elif item.get("is_coming_soon") and option is None:
                reason = SOON
            elif option is None:
                reason = GONE
            else:
                line = Line(m, SUB, *option)
        else:
            option = item.get("best_purchase_option")
            price = _int(option.get("final_price_in_cents"), -1) if isinstance(option, dict) else -1
            reason = "" if price > 0 else FREE if price == 0 else GONE
            line = Line(m, m.kind, m.id, price)
        if not reason and line is not None:
            reason = IN_CART if line.key in taken else LIMIT if len(plan.lines) >= limit else ""
        if reason:
            plan.left_out.append((m, reason))
        else:
            plan.lines.append(line)
            taken.add(line.key)
    return plan


# -- Steam's cart ------------------------------------------------------------------------
@dataclass(frozen=True)
class Added:
    done: tuple[Line, ...]
    missing: tuple[Line, ...]       # Steam did not take these


class Client:
    """The cart of the signed-in account; it is the same one in the browser and in Steam."""

    def __init__(self, login_secure: str = "", country: str = STORE_COUNTRY,
                 opener: Callable[..., Any] = urllib.request.urlopen) -> None:
        self.login_secure = login_secure.strip()
        self.country = country or STORE_COUNTRY
        self.opener = opener

    @property
    def signed_in(self) -> bool:
        return bool(self.login_secure)

    def _open(self, url: str, data: Optional[bytes] = None) -> tuple[Any, int]:
        req = urllib.request.Request(url, data=data, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with self.opener(req, timeout=TIMEOUT) as resp:
                result = _int((getattr(resp, "headers", None) or {}).get("x-eresult"))
                text = resp.read(MAX_BYTES).decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:       # never pass the address on: it holds the login
            code = exc.code
            exc.close()
            raise CartError(LOGIN if code in (401, 403) else BUSY if code == 429 or code >= 500 else CHANGED,
                            str(code)) from None
        except (OSError, http.client.HTTPException) as exc:
            raise CartError(NETWORK, exc.__class__.__name__) from None
        try:
            return json.loads(text), result
        except ValueError:
            raise CartError(CHANGED, "answer") from None

    def _call(self, method: str, message: dict, post: bool) -> dict:
        if not self.signed_in:
            raise CartError(LOGIN, "no login")
        token = other_device.token_from_login(self.login_secure)
        if not token:
            raise CartError(LOGIN, "signed out")
        url = SERVICE.format(method=method) + "?" + urllib.parse.urlencode({"access_token": token})
        body = urllib.parse.urlencode({"input_json": json.dumps(message, separators=(",", ":"))})
        answer, result = self._open(url if post else f"{url}&{body}", body.encode() if post else None)
        if result > 1:
            raise CartError(LOGIN if result in LOGIN_RESULTS else BUSY if result in BUSY_RESULTS else CHANGED,
                            f"{method} {result}")
        response = answer.get("response") if isinstance(answer, dict) else None
        if not isinstance(response, dict):
            raise CartError(CHANGED, method)
        return response

    def content(self) -> set[str]:
        """What lies in the cart now, as ``sub:…`` and ``bundle:…``."""
        cart = self._call("GetCart", {"user_country": self.country}, post=False).get("cart") or {}
        out = set()
        for x in cart.get("line_items") or []:
            if isinstance(x, dict):
                if _int(x.get("bundleid")):
                    out.add(f"{BUNDLE}:{_int(x['bundleid'])}")
                elif _int(x.get("packageid")):
                    out.add(f"{SUB}:{_int(x['packageid'])}")
        return out

    def _put(self, lines: list[Line]) -> None:
        self._call("AddItemsToCart", {"user_country": self.country, "items": [
            {"bundleid" if x.kind == BUNDLE else "packageid": x.id, "flags": {"is_gift": False, "is_private": False}}
            for x in lines]}, post=True)

    def add(self, lines: Iterable[Line], *, batch: int = 10, wait: float = 1.0,
            pause: Callable[[float], None] = time.sleep, should_stop: Callable[[], bool] = lambda: False,
            on_progress: Callable[[int, int], None] = lambda done, total: None) -> Added:
        """Put ``lines`` into the cart and look afterwards what really lies in it.

        One refused item must not keep the others out, so a refused batch is tried again one by
        one. After a lost connection nothing is sent twice: the look into the cart decides.
        """
        todo, error = list(lines), None
        queue = [todo[i:i + batch] for i in range(0, len(todo), max(1, batch))]
        sent: list[Line] = []
        tried: set[str] = set()                     # what nobody asked for is not "refused"
        while queue and not should_stop():
            part = queue.pop(0)
            tried |= {x.key for x in part}
            try:
                self._put(part)
                sent += part
                error = None
            except CartError as exc:
                error = exc
                if exc.kind != CHANGED:
                    break
                if len(part) > 1:
                    try:
                        there = self.content()          # a part of it may lie in there already
                    except CartError:
                        break
                    queue[:0] = [[x] for x in part if x.key not in there]
            on_progress(len(sent), len(todo))
            if queue:
                pause(wait)
        try:
            there = self.content()
        except CartError:
            if not sent:
                raise error or CartError(CHANGED, "cart") from None
            there = {x.key for x in sent}           # Steam said yes to these
        done = tuple(x for x in todo if x.key in there)
        if error is not None and not done:
            raise error
        return Added(done, tuple(x for x in todo if x.key in tried and x.key not in there))


# -- options -------------------------------------------------------------------------------
def options_from(settings: Any) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, (default, low, high) in LIMITS.items():
        try:
            out[key] = max(low, min(int(float(getattr(settings, key, default))), high))
        except (TypeError, ValueError, OverflowError):
            out[key] = default
    out["cart_confirm"] = bool(getattr(settings, "cart_confirm", True))
    out["cart_unmark"] = bool(getattr(settings, "cart_unmark", True))
    opening = getattr(settings, "cart_open", OPEN[0])
    out["cart_open"] = opening if opening in OPEN else OPEN[0]
    try:
        warn = float(getattr(settings, "cart_warn_total", 50.0))
        out["cart_warn_total"] = max(0.0, min(warn, 10000.0)) if warn == warn else 50.0
    except (TypeError, ValueError):
        out["cart_warn_total"] = 50.0
    return out
