"""What a game costs today and what it cost at best (v3.2.3), for the store page the browser shows.

One game at a time, from the same cache as the price-per-hour target (``price_target``), so a page that is opened again
costs no question. The lowest price has two sources:

* ``ever`` – the lowest price Steam ever asked, from IsThereAnyDeal (needs the user's own free key),
* ``seen`` – without that key: the lowest price this program has met itself, and since when it has been looking.
"""
from __future__ import annotations

import threading
import time
import urllib.request
from pathlib import Path
from typing import Any, Callable, Optional

from . import price_target as pt

ASK_SECONDS = 5.0           # each of the up to three questions; the extension waits 20 seconds
AGAIN_SECONDS = 300.0       # a question that failed is not put again before that
MAX_FAILED = 500
WATCHED_SECONDS = 24 * 3600.0       # a price "seen since five minutes ago" says nothing


def answer(price: Optional[pt.StorePrice], now: float) -> Optional[dict[str, Any]]:
    """What the extension shows, amounts in the currency's main unit. None = free, not for sale or unknown."""
    if price is None or price.free or not price.final:
        return None
    regular = max(price.regular or price.final, price.final)
    out: dict[str, Any] = {"currency": price.currency, "current": price.final / 100, "regular": regular / 100,
                           "cut": round(100 * (1 - price.final / regular)), "lowest": None, "lowest_kind": "", "lowest_at": 0,
                           "since": 0, "asked": round(price.fetched)}
    if price.lowest:
        low, at = price.lowest, price.lowest_at
        if price.final < low:           # a sale that is younger than what IsThereAnyDeal said
            low, at = price.final, price.fetched
        out.update(lowest=low / 100, lowest_kind="ever", lowest_at=round(at))
    elif price.seen and (price.seen < price.final or now - price.seen_since >= WATCHED_SECONDS):
        out.update(lowest=price.seen / 100, lowest_kind="seen", lowest_at=round(price.seen_at), since=round(price.seen_since))
    return out


class PriceLookup:
    def __init__(self, settings: Callable[[], Any], folder: Callable[[], Path],
                 opener: Callable[..., Any] = urllib.request.urlopen, log: Optional[Callable[[str], None]] = None) -> None:
        self.settings, self.folder, self.log = settings, folder, log
        self._open = lambda req, timeout=ASK_SECONDS: opener(req, timeout=min(timeout, ASK_SECONDS))
        self._lock = threading.Lock()           # one question at a time, however many pages are open
        self._failed: dict[int, float] = {}

    def __call__(self, appid: int) -> Optional[dict[str, Any]]:
        s = self.settings()
        if not s.browser_prices:
            return None
        with self._lock:
            path = Path(self.folder()) / pt.CACHE_FILE_NAME
            now = time.time()
            price = pt.load_cache(path, [appid]).get(appid)
            key = str(s.itad_key or "").strip()
            stale = price is None or now - price.fetched > pt.CACHE_MAX_AGE
            wants_low = bool(key) and (stale or (price is not None and price.final and not price.free and price.lowest is None))
            if (stale or wants_low) and now - self._failed.get(appid, 0.0) > AGAIN_SECONDS:
                price = self._refresh(path, appid, price, stale, key if wants_low else "", s.price_country or "DE", now)
            return answer(price, now)

    def _refresh(self, path: Path, appid: int, old: Optional[pt.StorePrice], stale: bool, key: str, country: str,
                 now: float) -> Optional[pt.StorePrice]:
        price, complete = old, True
        if stale:
            fresh = pt.fetch_store_prices([appid], country, opener=self._open, log=self.log).get(appid)
            if fresh is None:
                complete = False
            else:
                pt.note_seen(fresh, old)
                price = fresh
        if key and price is not None and price.final and not price.free:
            low = pt.fetch_lowest_prices([appid], key, country, opener=self._open, log=self.log).get(appid)
            complete = (low is not None and pt.note_low(price, low)) and complete
        if not complete:
            if len(self._failed) >= MAX_FAILED:
                self._failed.clear()
            self._failed[appid] = now
        if price is not None and price is not old or key and price is not None:
            try:
                pt.save_one(path, appid, price)
            except OSError as exc:
                if self.log:
                    self.log(f"[price] cache not saved: {exc}")
        return price
