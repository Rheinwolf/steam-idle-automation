"""The settings of this program for the phone app (v2.9.8).

``qt_ui/settings_fields.py`` describes every option as plain data for the window. This module turns the same
description into JSON, so a new option appears in the phone apps without a line of code there: the PC sends names,
explanations, values and limits in the language of the phone, the phone only draws them.

What a phone sends back is checked here as strictly as the window's own controls do it:

* Secrets never leave the PC, the phone only sees whether there is one.
* What would cut the phone off (port, encryption, the remote itself) and what needs a window (:data:`PC_ONLY`)
  can only be looked at.
* Pages about access, sign-ins and other services are for admin phones (:data:`ADMIN_GROUPS`, :data:`ADMIN_KEYS`).
* Where the window asks first, the phone gets the same question and has to say yes (``sure``).
"""
from __future__ import annotations

import math
from typing import Any, Callable, NamedTuple, Optional

from . import phones as ph
from .config import Settings
from .i18n import LANGUAGE_NAMES, Translator
from .plain_text import plain, title

# Access to this PC, sign-ins and what other services get to see.
ADMIN_GROUPS = frozenset({"account", "accounts", "remote", "push", "outlets", "phone_login", "ai", "browser", "cli", "security"})
# Single ones on other pages: rights, programs, folders and addresses.
ADMIN_KEYS = frozenset({"chat_on", "chat_read_only", "chat_road", "steam_path", "rgb_host", "rgb_port", "ach_guide_custom"})
# Would cut the phone off, or asks in the window about data that would be lost.
PC_ONLY = frozenset({"remote_enabled", "remote_port", "remote_tls", "remote_relay_url", "cli_enabled",
                     "inventory_log_keep", "inventory_log_own_days",
                     "boom_phone"})     # v3.0.2: or an admin phone would give itself the permission
HIDDEN = frozenset({"push_topic"})      # stored as text, but whoever knows it reads the messages
ROAD_KEYS = frozenset({"remote_relay_actions", "remote_relay_admin"})
TEXT_MAX = 2000                         # a longer list is edited on the PC
BODY_MAX = 8192                         # bytes of a change; the mailbox takes little more
FOUND_MAX = 60


class Refused(Exception):
    """``code`` goes to the app, ``status`` is the HTTP answer, the text is for the person."""

    def __init__(self, status: int, code: str, text: str) -> None:
        super().__init__(text)
        self.status, self.code = status, code


class Asker(NamedTuple):
    """The phone that asks."""
    role: str
    may: bool = True            # may it change settings at all?
    name: str = ""


def _fields() -> Any:
    from .qt_ui import settings_fields      # knows nearly every module, so only when a phone really asks
    return settings_fields


class Desk:
    """One per request. ``store`` saves a value and returns when it counts; ``playing`` = a playtime run is on."""

    def __init__(self, settings: Settings, language: str, *, store: Callable[[str, Any], None],
                 playing: Callable[[], bool] = lambda: False, log: Callable[[str], None] = lambda _line: None,
                 log_language: str = "") -> None:
        self.s, self.store, self.playing, self.log = settings, store, playing, log
        self.t = Translator(language if language in LANGUAGE_NAMES else settings.language)
        self.t_log = Translator(log_language or settings.language)
        self.sf = _fields()

    # -- what the phone sees ------------------------------------------------------------
    def _lock(self, group: str, f: Any, who: Asker) -> str:
        """Why this one cannot be changed from there, "" = it can."""
        sf = self.sf
        if f.key in PC_ONLY or f.key in HIDDEN or f.kind == sf.SECRET or (f.key == "mh_on" and not self.s.mh_on):
            return "pc"
        if not ph.may(who.role, ph.ADMIN) and (group in ADMIN_GROUPS or f.key in ADMIN_KEYS):
            return "admin"
        if not who.may:
            return "look"
        if f.kind in (sf.TEXT, sf.IDS, sf.WORDS) and len(self._line(getattr(self.s, f.key))) > TEXT_MAX:
            return "long"
        return ""

    @staticmethod
    def _line(value: Any) -> str:
        return ", ".join(map(str, value)) if isinstance(value, (list, tuple)) else str(value or "")

    def _field(self, group: str, f: Any, who: Asker) -> dict[str, Any]:
        sf, t, value = self.sf, self.t, getattr(self.s, f.key)
        lock = self._lock(group, f, who)
        out: dict[str, Any] = {"key": f.key, "kind": f.kind, "name": title(t(f.text)), "hint": plain(t(f.hint)) if f.hint else "",
                               "lock": lock, "on": f.needs is None or bool(f.needs(self.s))}
        if f.kind == sf.SECRET or f.key in HIDDEN:
            return {**out, "kind": sf.SECRET, "set": bool(value)}
        if f.kind in (sf.TEXT, sf.IDS, sf.WORDS):
            line = self._line(value)
            return {**out, "value": line if lock != "long" else line[:200] + " …"}
        out.update(value=list(value) if isinstance(value, (list, tuple)) else value, default=f.default,
                   default_text=plain(self._words(f, f.default)))
        if f.kind == sf.NUMBER:
            out.update(low=f.low, high=f.high, step=f.step, digits=f.digits)
        elif f.kind in (sf.CHOICE, sf.MULTI):
            out["choices"] = [{"v": v, "text": plain(sf.choice_text(t, key))} for v, key in f.choices]
        return out

    def _words(self, f: Any, value: Any) -> str:
        """The value as a person reads it."""
        if f.kind == self.sf.MULTI:
            return ", ".join(plain(self.sf.choice_text(self.t, key)) for v, key in f.choices if v in value) or "–"
        return self.sf.value_text(self.t, f, value)

    def _items(self, group: Any, section: Any, who: Asker) -> list[dict[str, Any]]:
        sf, out = self.sf, []
        for item in section.items:
            if getattr(item, "when", None) is not None and not item.when(self.s):
                continue
            if isinstance(item, sf.Field):
                out.append(self._field(group.key, item, who))
            elif isinstance(item, sf.Note):
                text = item.text(self.t, self.s)
                if text:
                    out.append({"kind": "note", "text": plain(text), "warn": item.warn is not None and bool(item.warn(self.s))})
        return out

    def _seen(self, group: Any, who: Asker) -> bool:
        return group.key not in ADMIN_GROUPS or ph.may(who.role, ph.ADMIN)

    def overview(self, who: Asker) -> dict[str, Any]:
        """The menu: areas with their pages. Pages without a single option (only buttons, tables) are left out."""
        sf, areas, hidden = self.sf, [], 0
        for heading, keys in sf.AREAS:
            rows = []
            for g in (g for key in keys for g in sf.GROUPS if g.key == key):
                if not any(isinstance(item, sf.Field) for _s, item in g.items()):
                    continue
                if not self._seen(g, who):
                    hidden += 1
                    continue
                rows.append({"key": g.key, "title": self._title(g)})
            if rows:
                areas.append({"title": plain(self.t(heading)), "groups": rows})
        return {"ok": True, "change": who.may, "admin": ph.may(who.role, ph.ADMIN), "hidden": hidden, "areas": areas}

    def _title(self, group: Any) -> str:
        return self.sf.short_title(plain(self.t(group.title)))

    def _group(self, key: str, who: Asker) -> Any:
        found = next((g for g in self.sf.GROUPS if g.key == key), None)
        if found is None:
            raise Refused(404, "unknown", "unknown page")
        if not self._seen(found, who):
            raise Refused(403, "only_admin", self.t("rs_only_admin"))
        return found

    def page(self, key: str, who: Asker) -> dict[str, Any]:
        """One page. ``rest`` says that the window has more on it than options: tables, sign-ins, buttons."""
        g = self._group(key, who)
        sections = []
        for section in sorted(g.sections, key=lambda s: bool(s.advanced)):      # the same order as in the window
            items = self._items(g, section, who)
            if items:
                sections.append({"title": plain(self.t(section.title)) if section.title else "",
                                 "hint": plain(self.t(section.hint)) if section.hint else "",
                                 "advanced": bool(section.advanced), "items": items})
        return {"ok": True, "key": g.key, "title": self._title(g), "hint": plain(self.t(g.hint)) if g.hint else "",
                "change": who.may, "sections": sections, "rest": any(isinstance(i, self.sf.Part) for _s, i in g.items())}

    def search(self, words: str, who: Asker) -> dict[str, Any]:
        """All options with all of these words, sorted into their pages."""
        wanted, sf, found, left = words.lower().split(), self.sf, [], FOUND_MAX
        for g in sf.GROUPS if wanted else ():
            if not self._seen(g, who):
                continue
            items = [self._field(g.key, item, who) for _s, item in g.items() if isinstance(item, sf.Field)
                     and (item.when is None or item.when(self.s))
                     and all(w in sf.search_words(self.t, g, item) for w in wanted)][:left]
            if items:
                left -= len(items)
                found.append({"key": g.key, "title": self._title(g), "items": items})
        return {"ok": True, "found": found, "more": left <= 0}

    def answer(self, group: str, words: str, who: Asker) -> dict[str, Any]:
        return self.page(group, who) if group else self.search(words, who) if words.strip() else self.overview(who)

    # -- what the phone changes -----------------------------------------------------------
    def _read(self, f: Any, raw: Any) -> Any:
        """The value for the settings; :class:`ValueError` when it does not fit."""
        sf = self.sf
        if f.kind == sf.SWITCH:
            if isinstance(raw, bool):
                return raw
        elif f.kind == sf.NUMBER:
            if isinstance(raw, (int, float)) and not isinstance(raw, bool) and math.isfinite(raw) and f.low <= raw <= f.high:
                if f.digits:
                    return round(float(raw), f.digits)
                if raw == int(raw):
                    return int(raw)
        elif f.kind == sf.CHOICE:
            for value, _key in f.choices:
                if type(value) is type(raw) and value == raw or \
                        {type(value), type(raw)} == {int, float} and value == raw:
                    return value
        elif f.kind == sf.MULTI:
            values = [v for v, _key in f.choices]
            if isinstance(raw, list) and all(any(type(v) is type(r) and v == r for v in values) for r in raw):
                return [v for v in values if v in raw]
        elif isinstance(raw, str) and len(raw) <= TEXT_MAX and raw.replace("\t", " ").isprintable():
            text = raw.strip()
            if f.check is None or f.check(text):
                return f.clean(text) if f.clean else text
        raise ValueError(f.key)

    def _question(self, f: Any, value: Any) -> str:
        """What the window would ask before this change, "" = nothing."""
        s, t, sf = self.s, self.t, self.sf
        if f.key == "ai_control" and value:
            return t("ai_control_confirm")
        if f.key == "mkt_days" and value == 1:
            from .engine_market_history import market_daily_ask
            return market_daily_ask(t)
        if f.key in ROAD_KEYS and not value:
            return t("rs_road_ask")
        if f.key in sf.TARGET_KEYS and self.playing():
            was, will = self._targets(t, f.key, value)
            return t("retarget_confirm", old=was, new=will)
        return ""

    def _targets(self, t: Translator, key: str, value: Any) -> tuple[str, str]:
        before = self.sf.target_signature(self.s)
        was, will = self.sf.target_summary(t, before), self.sf.target_summary(t, {**before, key: value})
        return was, will if will != was else will + " *"

    def change(self, body: dict[str, Any], who: Asker) -> dict[str, Any]:
        """``{"key": …, "value": …, "sure": true}``; the answer is the page as it is now, or a question (``ask``)."""
        sf, t, key = self.sf, self.t, body.get("key")
        group, f = next(((g, i) for g in sf.GROUPS for _s, i in g.items() if isinstance(i, sf.Field) and i.key == key), (None, None))
        if f is None:
            raise Refused(404, "unknown", "unknown setting")
        name = title(t(f.text))
        self._group(group.key, who)
        lock = self._lock(group.key, f, who)
        if lock == "admin":
            raise Refused(403, "only_admin", t("rs_only_admin"))
        if lock == "look":
            raise Refused(403, "no_settings", t("ph_no_settings"))
        if lock:
            raise Refused(409, "only_pc", t("rs_only_pc", name=name))
        try:
            value = self._read(f, body.get("value"))
        except (ValueError, TypeError, OverflowError):
            raise Refused(400, "invalid", t("rs_invalid", name=name)) from None
        old, out = getattr(self.s, f.key), {}
        if value != old:
            ask = self._question(f, value)
            if ask and body.get("sure") is not True:
                return {"ok": True, "ask": plain(ask)}
            if f.key in sf.TARGET_KEYS and self.playing():
                self.log(self.t_log("retarget_accepted", new=self._targets(self.t_log, f.key, value)[1]))
            self.store(f.key, value)
            shown = sf.value_text(self.t_log, f, value)
            self.log(self.t_log("rs_log", phone=who.name or self.t_log("ph_shared"), name=title(self.t_log(f.text)),
                                value=shown if len(shown) <= 80 else shown[:80] + " …"))
            if f.key == "language" and Translator(value).language != self.t_log.language:
                out["message"] = plain(t("language_restart"))
        return {**self.page(group.key, who), **out}
