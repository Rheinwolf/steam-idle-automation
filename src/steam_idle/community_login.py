"""The login of steamcommunity.com (v4.3.2).

Steam hands out one ``steamLoginSecure`` per website: the one of the store does not open the badges,
the inventory or the own listings. The Mini-Browser gets both when somebody signs in, and the profile
it keeps can ask for a new one. This module remembers the community's cookie **in memory only** and
fetches it from that profile when it is missing or has run out. Nothing here is written or logged.
"""
from __future__ import annotations

import base64
import json
import threading
import time
import urllib.parse
from contextlib import contextmanager
from typing import Any, Callable, Iterator, Optional

SPARE_SECONDS = 120.0           # a cookie that ends this soon is not used any more
RETRY_SECONDS = 15 * 60.0       # after a try without success

_held: dict[int, str] = {}
_failed_at: dict[int, float] = {}
_lock = threading.Lock()
_here = threading.local()         # .skipped: this thread must not wait for the invisible browser


def split(value: str) -> tuple[Optional[int], str]:
    """SteamID64 and token of a ``steamLoginSecure`` cookie."""
    head, _, token = urllib.parse.unquote((value or "").strip()).partition("||")
    good = head.isdigit() and len(head) == 17 and head.startswith("7656")
    return (int(head) if good else None), token


def claims(token: str) -> dict[str, Any]:
    """What the token says about itself; empty when it is not one of Steam's web tokens."""
    parts = token.split(".")
    if len(parts) != 3:
        return {}
    try:
        data = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
    except (ValueError, UnicodeDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def opens_community(value: str) -> bool:
    """False for a cookie that only counts in the store. Unknown shapes get the benefit of the doubt."""
    said = claims(split(value)[1])
    if not said:
        return True
    audience = said.get("aud") or []
    audience = {audience} if isinstance(audience, str) else {str(a) for a in audience}
    return bool(audience & {"web:community", "mobile", "client"})


def usable(value: str, steamid: Optional[int], now: Optional[float] = None) -> bool:
    """A cookie of this account that has not run out."""
    owner, token = split(value)
    if steamid is None or owner != steamid or not token:
        return False
    ends = claims(token).get("exp")
    return not isinstance(ends, (int, float)) or ends > (time.time() if now is None else now) + SPARE_SECONDS


def remember(value: str) -> None:
    steamid, token = split(value)
    if steamid is not None and token:
        _held[steamid] = value.strip()
        _failed_at.pop(steamid, None)


def forget() -> None:
    _held.clear()
    _failed_at.clear()


def drop() -> None:
    """Steam no longer takes the cookie: fetch a new one. A profile that had none is not asked again at once."""
    _held.clear()


def _from_profile() -> str:
    from . import config as cfg, steam_login
    if steam_login.window_open.is_set():        # a second browser would close the sign-in window
        return ""
    return steam_login.refresh_steam_cookies_headless(cfg.LOGIN_PROFILE_DIR).community_secure


@contextmanager
def without_browser() -> Iterator[Callable[[], bool]]:
    """Inside, :func:`secure_for` never opens the invisible browser (up to 20 s) on this thread.

    The yielded function says whether one would have been needed, so somebody can ask again later.
    """
    _here.skipped = False
    try:
        yield lambda: bool(_here.skipped)
    finally:
        _here.skipped = None


def _failed_lately(steamid: int) -> bool:
    return time.monotonic() - _failed_at.get(steamid, -RETRY_SECONDS) < RETRY_SECONDS


def secure_for(store_secure: str, fetch: Optional[Callable[[], str]] = None) -> str:
    """The cookie to send to steamcommunity.com for this login. Can take some seconds: never on a window's thread."""
    steamid, _token = split(store_secure)
    if steamid is None:
        return store_secure
    if getattr(_here, "skipped", None) is not None:
        held = _held.get(steamid, "")
        if usable(held, steamid):
            return held
        _here.skipped = _here.skipped or not (opens_community(store_secure) or _failed_lately(steamid))
        return store_secure
    with _lock:
        held = _held.get(steamid, "")
        if usable(held, steamid):
            return held
        if opens_community(store_secure):
            return store_secure
        if _failed_lately(steamid):
            return store_secure
        fresh = (fetch or _from_profile)()
        if usable(fresh, steamid):
            remember(fresh)
            return fresh
        _failed_at[steamid] = time.monotonic()
        return store_secure
