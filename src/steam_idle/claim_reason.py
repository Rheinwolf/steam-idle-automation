"""Why Steam takes no more free packages, in the language of the window (v2.0.1).

:mod:`freepackages` writes its reasons in English: they go into the log and into files, where the
language must not matter. This turns the ones a cooldown can have into the reader's language at the
moment they are shown. Anything unknown, such as Steam's own sentence, stays as it is.
"""
from __future__ import annotations

import re
from typing import Callable

from . import purchase_result
from .freepackages import LOGIN_REDIRECT_LIMIT_DETAIL

_WINDOW = re.compile(r"Steam limit reached: (\d+)/(\d+) in ([\d.]+) min")
_STREAK = re.compile(r"(\d+) consecutive Steam rejections \((.*)\) – likely Steam's activation limit", re.S)
_LIMIT_CODE = 53
DEMO = "demo – demos are switched off"            # the words of store_userdata.cost_filter_reason
DEMO_UNCLEAR = "Steam does not say whether this is a demo, and demos are switched off – tried again in the next run"


def shown(detail: str, t: Callable[..., str]) -> str:
    text = str(detail or "").strip()
    text = text.removeprefix("probe: ")
    if text == LOGIN_REDIRECT_LIMIT_DETAIL:
        return t("claim_why_login")
    if text == DEMO:
        return t("claim_why_demo")
    if text == DEMO_UNCLEAR:
        return t("claim_why_demo_unclear")
    if text.startswith("HTTP 429"):
        return t("claim_why_busy")
    if text == "rate limited (success=84)" or text in (purchase_result.describe(_LIMIT_CODE, lang)
                                                        for lang in ("de", "en")):
        return t("claim_why_limit")
    if text == "store lookup error":
        return t("claim_why_lookup")
    if m := _WINDOW.fullmatch(text):
        return t("claim_why_window", used=m[1], limit=m[2], minutes=m[3])
    if m := _STREAK.fullmatch(text):
        return t("claim_why_streak", n=m[1], detail=shown(m[2], t))
    return text
