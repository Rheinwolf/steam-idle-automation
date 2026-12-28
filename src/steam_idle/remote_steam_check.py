"""The Steam check for the phone (v3.3.7): which question to Steam is answered as expected, and what lives on it.

Nothing is sent before the PC allows it (``remote_steam_check``), and only over the encrypted line. The texts come from here in the
language of the phone, so a question added later needs no new app. Contract: ``docs/REMOTE_API.md``.
"""
from __future__ import annotations

import time
from typing import Any, Mapping

from . import __version__, steam_check as sc
from .i18n import LANGUAGE_NAMES, Translator
from .steam_check_desk import CheckDesk


def answer(desk: CheckDesk, ask: Mapping[str, str], language: str) -> dict[str, Any]:
    """Answer of ``GET /api/v1/steamcheck``. ``lang``: the language of the phone. Any thread."""
    lang = ask.get("lang", "")
    t = Translator(lang if lang in LANGUAGE_NAMES else language)
    if not desk.view.at and not desk.running:
        desk.post(desk.wake)
    view, o = desk.view, desk.options
    items = []
    for p in sc.PROBES:
        r = view.rows[p.id]
        items.append({"id": p.id, "group": p.group, "name": t("sc_p_" + p.id), "uses": sc.uses(t, p), "state": r.found.state, "text": t("sc_s_" + r.found.state),
                      "why": t("sc_w_" + r.found.state) if r.found.state not in sc.GOOD else "", "tech": sc.technical(r.found) if r.found.state != sc.OFF else "",
                      "n": r.found.n, "slow": sc.slow(r.found, o["sc_slow"]), "at": int(r.at), "since": int(r.since), "good": int(r.good)})
    # a phone shows eight lines at once: what needs a look comes first in its group (sorted() keeps the order of the rest)
    items = sorted(items, key=lambda i: (sc.GROUPS.index(i["group"]), i["state"] != sc.CHANGED, i["state"] in sc.GOOD or i["state"] in sc.UNASKED))
    return {"at": int(view.at), "now": int(time.time()), "running": view.running, "asking": t("sc_p_" + view.asking) if view.asking else "", "n": view.n, "of": view.of,
            "on": o["sc_on"], "hours": o["sc_hours"], **sc.summary(view.rows), "groups": {g: t("sc_g_" + g) for g in sc.GROUPS}, "items": items,
            "report": sc.report(t, view.rows, __version__, view.at)}
