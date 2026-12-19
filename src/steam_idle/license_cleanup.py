"""Clean up free licenses (#14 of the comparison checklist).

Steam's own page https://store.steampowered.com/account/licenses/ shows a "Remove"
link next to every free license (``javascript:RemoveFreeLicense( <packageid>, '<name>' )``).
The link posts ``sessionid`` + ``packageid`` to ``/account/removelicense``. This module
reads that page and removes the licenses the person picks – one at a time, with a pause,
never on its own. The Flutter app does the same in ``license_cleanup.dart``.

Removed packages stay in ``claimed_free.json`` so that neither the Free Packages run nor
the watcher claims them again.
"""

from __future__ import annotations

import html as html_mod
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Callable, Iterable, Optional

from .freepackages import USER_AGENT, SteamWebSession

LICENSES_URL = "https://store.steampowered.com/account/licenses/"
REMOVE_URL = "https://store.steampowered.com/account/removelicense"
REMOVE_DELAY_SECONDS = 2.0

_ROW_RE = re.compile(r"<tr\b[^>]*>(.*?)</tr>", re.S | re.I)
_REMOVE_RE = re.compile(r"RemoveFreeLicense\(\s*(\d+)\s*,\s*(['\"])(.*?)\2\s*\)", re.S)
_TD_RE = re.compile(r"<td\b([^>]*)>(.*?)</td>", re.S | re.I)
_TAG_RE = re.compile(r"<[^>]+>")
_SESSION_RE = re.compile(r"g_sessionID\s*=\s*\"([0-9a-fA-F]+)\"")

REMOVE_OK = "removed"
REMOVE_FAILED = "failed"
REMOVE_AUTH = "auth_error"


@dataclass
class FreeLicense:
    packageid: int
    name: str
    acquired: str = ""      # date text as Steam shows it
    claimed_by_app: bool = False  # this app (or the Flutter app) claimed it


def _text(fragment: str) -> str:
    return " ".join(html_mod.unescape(_TAG_RE.sub(" ", fragment)).split())


def parse_licenses_page(page: str) -> list[FreeLicense]:
    """All licenses on the page that Steam lets you remove (free ones)."""
    out: list[FreeLicense] = []
    seen: set[int] = set()
    for row in _ROW_RE.findall(page or ""):
        m = _REMOVE_RE.search(row)
        if not m:
            continue
        pid = int(m.group(1))
        if pid in seen:
            continue
        seen.add(pid)
        cells = _TD_RE.findall(row)
        date = _text(cells[0][1]) if cells else ""
        name = ""
        for _attrs, body in cells[1:]:
            if "RemoveFreeLicense" in body:
                name = _text(re.sub(r"<div\b[^>]*free_license_remove_link.*?</div>", " ", body, flags=re.S | re.I))
                break
        if not name:
            name = html_mod.unescape(m.group(3).replace("\\'", "'")).strip()
        out.append(FreeLicense(packageid=pid, name=name or f"Package {pid}", acquired=date))
    return out


def mark_claimed(licenses: Iterable[FreeLicense], claimed_subids: Iterable[int]) -> list[FreeLicense]:
    ids = set(claimed_subids)
    out = list(licenses)
    for lic in out:
        lic.claimed_by_app = lic.packageid in ids
    return out


def filter_licenses(licenses: Iterable[FreeLicense], text: str = "", only_claimed: bool = False) -> list[FreeLicense]:
    needle = text.strip().lower()
    return [lic for lic in licenses
            if (not only_claimed or lic.claimed_by_app)
            and (not needle or needle in lic.name.lower() or needle == str(lic.packageid))]


def fetch_free_licenses(session: SteamWebSession,
                        opener: Optional[Callable[..., object]] = None) -> Optional[list[FreeLicense]]:
    """Read the licenses page; ``None`` when Steam does not see a login."""
    fetch = session.open if opener is None else opener
    req = urllib.request.Request(LICENSES_URL + "?l=english", headers={"User-Agent": USER_AGENT})
    with fetch(req, timeout=30) as resp:  # type: ignore[operator]
        page = resp.read().decode("utf-8", errors="replace")
        final_url = str(getattr(resp, "geturl", lambda: "")())
    if "/login" in final_url or not _SESSION_RE.search(page):
        return None
    return parse_licenses_page(page)


def interpret_remove_response(status: int, body: str) -> tuple[str, str]:
    if status in (401, 403):
        return REMOVE_AUTH, f"HTTP {status}"
    if status != 200:
        return REMOVE_FAILED, f"HTTP {status}"
    try:
        data = json.loads(body or "")
    except ValueError:
        return (REMOVE_AUTH, "not logged in") if "login" in (body or "").lower() else (REMOVE_FAILED, "unexpected answer")
    if isinstance(data, dict) and data.get("success") in (True, 1):
        return REMOVE_OK, ""
    code = data.get("success") if isinstance(data, dict) else None
    return REMOVE_FAILED, f"Steam answered success={code}"


def remove_free_license(packageid: int, session: SteamWebSession,
                        opener: Optional[Callable[..., object]] = None) -> tuple[str, str]:
    """Remove one free license. Returns ``(REMOVE_OK|REMOVE_FAILED|REMOVE_AUTH, detail)``."""
    if not session.is_configured:
        return REMOVE_AUTH, "sessionid / steamLoginSecure missing"
    fetch = session.open if opener is None else opener
    body = urllib.parse.urlencode({"sessionid": session.current_sessionid(), "packageid": str(packageid)}).encode()
    req = urllib.request.Request(REMOVE_URL, data=body, method="POST", headers={
        "User-Agent": USER_AGENT,
        "Referer": LICENSES_URL,
        "Origin": "https://store.steampowered.com",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    })
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            text = resp.read().decode("utf-8", errors="replace")
            return interpret_remove_response(int(getattr(resp, "status", 200)), text)
    except urllib.error.HTTPError as exc:
        return interpret_remove_response(exc.code, "")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return REMOVE_FAILED, str(exc)
