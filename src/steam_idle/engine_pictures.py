"""The archive with the pictures of the whole Steam store, wired into the windowed engine (v4.1.7).

A mixin of :class:`headless.Engine`; the work itself is in :mod:`store_pictures`.
"""
from __future__ import annotations

import time
from typing import Any

from . import card_farming, config as cfg, play_detect, wishlist
from .library import detect_local_steam_id, find_steam_folder
from .store_pictures import Estimate, Sources, StorePictures


def wishes(settings: Any, log=lambda _text: None) -> list[int]:
    """The user's wishlist; empty when it cannot be read (no account known, private, offline)."""
    steam_id = (str(settings.steam_id).strip() or str(card_farming.steamid_from_login_secure(
        settings.free_steam_login_secure) or "") or detect_local_steam_id(find_steam_folder(settings.steam_path)))
    if not steam_id:
        return []
    try:
        return [w.appid for w in wishlist.fetch_wishlist(steam_id, settings.api_key) or ()]
    except Exception as exc:  # noqa: BLE001 - only the order of the pictures depends on it
        log(f"[store pictures] wishlist: {exc.__class__.__name__}")
        return []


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
            self.store_pictures.tick()

    def _pictures_options(self, keys: set[str]) -> None:
        if any(k.startswith("spic_") for k in keys):
            self._spic_next = 0.0

    def _pictures_shutdown(self) -> None:
        self.store_pictures.close()

    def store_pictures_estimate(self) -> Estimate:
        """Not on the engine thread: reads the catalog list and loads a few pictures."""
        end = time.monotonic() + 60.0
        while True:              # the catalog may still be on its way into memory
            result = self.store_pictures.estimate()
            if result.error != "catalog" or time.monotonic() > end:
                return result
            time.sleep(0.5)
