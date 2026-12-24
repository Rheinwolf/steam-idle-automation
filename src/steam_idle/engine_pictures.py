"""The archive with the pictures of the whole Steam store, wired into the windowed engine (v4.1.7).

A mixin of :class:`headless.Engine`; the work itself is in :mod:`store_pictures`.
"""
from __future__ import annotations

import time
from typing import Any

from . import card_farming, config as cfg, kept, play_detect, wishlist
from .cache_manager import describe_bytes
from .engine_catalog import num
from .eta import format_eta_duration
from .library import detect_local_steam_id, find_steam_folder
from .store_pictures import (GB, RUNNING, W_CATALOG, W_CATALOG_OFF, W_OFFLINE, W_STEAM, Estimate, Sources, Status,
                             StorePictures)


def wishes(settings: Any, log=lambda _text: None) -> list[int]:
    """The user's wishlist; empty when it cannot be read (no account known, private, offline)."""
    steam_id = (str(settings.steam_id).strip() or str(card_farming.steamid_from_login_secure(
        settings.free_steam_login_secure) or "") or detect_local_steam_id(find_steam_folder(settings.steam_path)))
    if not steam_id:
        return []
    try:
        known = kept.load_wishlist(steam_id)
        if known.items and kept.is_young(known.fetched, kept.hours_for(settings, kept.WISHLIST, kept.WISHLIST_HOURS)):
            return [w.appid for w in known.items]
        return [w.appid for w in wishlist.fetch_wishlist(steam_id, settings.api_key) or ()]
    except Exception as exc:  # noqa: BLE001 - only the order of the pictures depends on it
        log(f"[store pictures] wishlist: {exc.__class__.__name__}")
        return []


def state_text(t: Any, st: Status) -> str:
    """What the archive is doing, one line for both windows."""
    text = t("spic_st_" + st.state, time=time.strftime("%H:%M", time.localtime(st.until)), detail=st.detail)
    if st.state in (W_STEAM, W_OFFLINE) and st.detail:
        text += f" ({st.detail})"
    if st.state != RUNNING:
        return text
    percent = int(100 * st.done / max(1, st.total))
    text += " · " + t("spic_progress", done=num(t, st.done), total=num(t, st.total), percent=percent)
    if st.rate >= 0.5:
        text += " · " + t("spic_rate", rate=round(st.rate), time=format_eta_duration(t, st.seconds))
    return text


def disk_text(t: Any, st: Status) -> str:
    return t("spic_state", files=num(t, st.files), size=describe_bytes(st.size)) if st.files else ""


def estimate_text(t: Any, e: Estimate, settings: Any) -> tuple[str, bool]:
    """The question before the start, or (``False``) why there is nothing to ask."""
    if e.error == W_CATALOG_OFF:
        return t("spic_need_catalog"), True
    if e.error in (W_STEAM, W_OFFLINE):
        return t("spic_test_failed", detail=e.detail or "?"), False
    if e.error == W_CATALOG:
        return t("spic_st_catalog"), False
    if not e.count:
        return t("spic_nothing"), False
    text = t("spic_ask", count=num(t, e.count), size=describe_bytes(e.size), time=format_eta_duration(t, e.seconds),
             sample=e.sample, free=describe_bytes(e.free) if e.free >= 0 else "?")
    if 0 <= e.free < e.size + settings.spic_min_free_gb * GB:
        text = t("spic_tight", free=settings.spic_min_free_gb) + "\n\n" + text
    return text, True


def measured(pictures: StorePictures) -> Estimate:
    """:meth:`StorePictures.estimate`, but the catalog may still be on its way into memory."""
    end = time.monotonic() + 60.0
    while True:
        result = pictures.estimate()
        if result.error != W_CATALOG or time.monotonic() > end:
            return result
        time.sleep(0.5)


class PlayWatch:
    """Is a game running that this app did not start?"""

    def __init__(self, ignored, ours) -> None:
        self._ignored, self._ours, self._detector = ignored, ours, play_detect.PlayDetector()

    def __call__(self) -> bool:
        if play_detect.env_disabled():
            return False
        self._detector.ignored = set(play_detect.DEFAULT_IGNORED) | set(self._ignored())
        self._detector.check(self._ours())
        return self._detector.paused


class PicturesMixin:
    def _pictures_init(self) -> None:
        self._spic_next = 0.0
        self.store_pictures = StorePictures(Sources(
            self.settings, catalog=lambda: self.catalog, library=lambda: [g.appid for g in self.games or ()],
            wishes=lambda: wishes(self.settings, self.log),
            need_catalog=lambda: self.post(lambda: self._with_catalog(lambda: None)),
            busy=lambda: bool(self.runners or self.free.claiming),
            playing=PlayWatch(lambda: self.settings.pause_ignore, lambda: self.slot_pool.active_appids()),
            log=self.log, changed=lambda: self._emit("store_pictures", self.store_pictures.status),
            save=lambda: cfg.save_settings(self.settings)))

    def _pictures_tick(self, now: float) -> None:
        if now >= self._spic_next:
            self._spic_next = now + 1.0
            self.store_pictures.held = self._holds("pictures")
            self.store_pictures.tick()

    def _pictures_options(self, keys: set[str]) -> None:
        if any(k.startswith("spic_") for k in keys):
            self._spic_next = 0.0

    def _pictures_shutdown(self) -> None:
        self.store_pictures.close()

    def store_pictures_estimate(self) -> Estimate:
        """Not on the engine thread: reads the catalog list and loads a few pictures."""
        return measured(self.store_pictures)
