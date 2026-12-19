"""Redeem many Steam keys in one go (checklist item G, like ASF's ``redeem``).

Paste any text – a bundle page, an e-mail, a list – and every Steam key in it is
found (``AAAAA-BBBBB-CCCCC``, also the 4- and 5-block forms). Each key goes to the
same endpoint the Steam client's "Activate a product" dialog uses:

    POST https://store.steampowered.com/account/ajaxregisterkey/
         product_key=<key>&sessionid=<sessionid>

with the Free Packages login cookies. Steam answers ``success`` 1 (redeemed)
or 2 plus ``purchase_result_details`` – the same EPurchaseResultDetail codes as
free-license claims, so the messages come from :mod:`purchase_result`.

Steam only tolerates a handful of *failed* tries per hour. On code 53
(RateLimited) the run stops and the remaining keys stay in the list, marked
"waiting", so they can be sent later. Keys are written to the history file
masked (first block only), never in full.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

from . import purchase_result as pr
from .freepackages import USER_AGENT, SteamWebSession

REGISTER_URL = "https://store.steampowered.com/account/ajaxregisterkey/"
REFERER = "https://store.steampowered.com/account/registerkey"
DEFAULT_DELAY_SECONDS = 3.0
HISTORY_FILE = "keys_redeemed.json"
HISTORY_LIMIT = 500

STATE_REDEEMED = "redeemed"
STATE_OWNED = "owned"            # code 9: already in the library
STATE_INVALID = "invalid"        # code 14: not a real key
STATE_USED = "used"              # code 15: someone already redeemed it
STATE_BASE_GAME = "base_game"    # code 24: needs the base game first
STATE_REGION = "region"          # code 13: region locked
STATE_RATE_LIMIT = "rate_limit"  # code 53: Steam's limit, stop for now
STATE_AUTH = "auth"              # not logged in
STATE_FAILED = "failed"          # anything else
STATE_WAITING = "waiting"        # not sent yet (run stopped before it)

_KEY_RE = re.compile(r"(?<![A-Z0-9-])([A-Z0-9]{5}(?:-[A-Z0-9]{5}){2,4})(?![A-Z0-9-])")
_CODE_STATES = {9: STATE_OWNED, 14: STATE_INVALID, 15: STATE_USED, 24: STATE_BASE_GAME,
                13: STATE_REGION, 53: STATE_RATE_LIMIT}


def extract_keys(text: str) -> list[str]:
    """Every Steam key in ``text`` (upper-cased, first occurrence wins, order kept)."""
    seen: list[str] = []
    for match in _KEY_RE.finditer((text or "").upper()):
        key = match.group(1)
        if key not in seen:
            seen.append(key)
    return seen


def mask(key: str) -> str:
    """``ABCDE-FGHIJ-KLMNO`` -> ``ABCDE-*****-*****`` (safe to save or log)."""
    parts = key.split("-")
    return "-".join([parts[0]] + ["*****"] * (len(parts) - 1)) if parts else key


@dataclass
class RedeemResult:
    key: str
    state: str
    code: Optional[int] = None
    packages: list[tuple[int, str]] = field(default_factory=list)
    detail: str = ""

    @property
    def title(self) -> str:
        return ", ".join(name for _, name in self.packages)


def interpret_response(key: str, status: int, body: str) -> RedeemResult:
    """Turn Steam's answer into a :class:`RedeemResult`."""
    if status in (401, 403):
        return RedeemResult(key, STATE_AUTH, detail=f"HTTP {status}")
    if status != 200:
        return RedeemResult(key, STATE_FAILED, detail=f"HTTP {status}")
    try:
        data = json.loads(body or "")
    except ValueError:
        low = (body or "").lower()
        return RedeemResult(key, STATE_AUTH if "login" in low else STATE_FAILED,
                            detail="not logged in" if "login" in low else "unexpected answer")
    if not isinstance(data, dict):
        return RedeemResult(key, STATE_FAILED, detail="unexpected answer")
    items = ((data.get("purchase_receipt_info") or {}).get("line_items") or []) if isinstance(
        data.get("purchase_receipt_info"), dict) else []
    packages = []
    for item in items:
        if isinstance(item, dict):
            try:
                packages.append((int(item.get("packageid") or 0), str(item.get("line_item_description") or "")))
            except (TypeError, ValueError):
                continue
    if data.get("success") in (1, True):
        return RedeemResult(key, STATE_REDEEMED, 0, packages)
    try:
        code = int(data.get("purchase_result_details"))
    except (TypeError, ValueError):
        code = None
    state = _CODE_STATES.get(code, STATE_FAILED) if code is not None else STATE_FAILED
    return RedeemResult(key, state, code, packages, pr.describe(code) if code is not None else "")


def redeem_key(key: str, session: SteamWebSession,
               opener: Optional[Callable[..., object]] = None) -> RedeemResult:
    """Send one key to Steam."""
    if not session.is_configured:
        return RedeemResult(key, STATE_AUTH, detail="sessionid / steamLoginSecure missing")
    fetch = session.open if opener is None else opener
    body = urllib.parse.urlencode({"product_key": key, "sessionid": session.current_sessionid()}).encode()
    req = urllib.request.Request(REGISTER_URL, data=body, method="POST", headers={
        "User-Agent": USER_AGENT,
        "Referer": REFERER,
        "Origin": "https://store.steampowered.com",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    })
    try:
        with fetch(req, timeout=20) as resp:  # type: ignore[operator]
            return interpret_response(key, int(getattr(resp, "status", 200)),
                                      resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError as exc:
        return interpret_response(key, exc.code, "")
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return RedeemResult(key, STATE_FAILED, detail=str(exc))


def redeem_all(keys: Iterable[str], send: Callable[[str], RedeemResult],
               on_result: Optional[Callable[[RedeemResult], None]] = None,
               should_stop: Callable[[], bool] = lambda: False,
               delay: Optional[float] = None,
               sleep: Callable[[float], None] = time.sleep) -> list[RedeemResult]:
    """Send keys one after another with a pause; stop on Steam's limit or a lost login.

    Keys that were not sent come back as ``waiting``.
    """
    delay = DEFAULT_DELAY_SECONDS if delay is None else delay
    pending = list(keys)
    results: list[RedeemResult] = []
    stop = False
    for index, key in enumerate(pending):
        if stop or should_stop():
            result = RedeemResult(key, STATE_WAITING)
        else:
            if index and delay > 0 and results and results[-1].state != STATE_WAITING:
                sleep(delay)
            result = send(key)
            if result.state in (STATE_RATE_LIMIT, STATE_AUTH):
                stop = True
        results.append(result)
        if on_result is not None:
            on_result(result)
    return results


def summary(results: Iterable[RedeemResult]) -> dict[str, int]:
    out: dict[str, int] = {}
    for r in results:
        out[r.state] = out.get(r.state, 0) + 1
    return out


def load_history(folder: Path) -> list[dict]:
    try:
        data = json.loads((Path(folder) / HISTORY_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [row for row in data if isinstance(row, dict)] if isinstance(data, list) else []


def append_history(folder: Path, results: Iterable[RedeemResult], now: Optional[float] = None) -> None:
    """Remember what happened (masked keys only); waiting keys are not written."""
    stamp = int(time.time() if now is None else now)
    rows = load_history(folder)
    for r in results:
        if r.state == STATE_WAITING:
            continue
        rows.append({"key": mask(r.key), "state": r.state, "code": r.code,
                     "packages": [[pid, name] for pid, name in r.packages], "time": stamp})
    path = Path(folder) / HISTORY_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows[-HISTORY_LIMIT:], ensure_ascii=False, indent=1), encoding="utf-8")
