"""The settings of this program for the phone app (v2.9.8).

``qt_ui/settings_fields.py`` describes every option as plain data for the window. This module turns the same
description into JSON, so a new option appears in the phone apps without a line of code there: the PC sends names,
explanations, values and limits in the language of the phone, the phone only draws them.

What a phone sends back is checked here as strictly as the window's own controls do it:

* Secrets never leave the PC, the phone only sees whether there is one.
* What would cut the phone off (port, encryption, the remote itself) and what needs a window (:data:`PC_ONLY`)
  can only be looked at.
* Pages about access, sign-ins and other services are for admin phones (:data:`ADMIN_GROUPS`, :data:`ADMIN_KEYS`).
* Buttons (v3.1.5) come from :data:`BUTTONS`, and only if this program knows how to press them (``presses``). They start
  or test something, none of them deletes, signs in, shows a key or costs anything. What is left on a page is named, so
  that nobody looks for it in vain (:data:`HERE_ONLY`).
* Where the window asks first, the phone gets the same question and has to say yes (``sure``).
* What builds the list of a run anew (``settings_fields.SAVE_KEYS``, v3.1.6) waits for the Save button of the app. Until then
  ``try`` shows the page as it would be, and nothing is stored; ``values`` stores all of it at once, or nothing if one is wrong.
* The Playtime page (``run``, v3.1.7) is made from the plan: its keys look like ``plan.plan1.b2.goal`` (:mod:`plans`), and which
  there are depends on what else the phone has changed, so what the page no longer has is left out without a word.
"""
from __future__ import annotations

import dataclasses
import math
from typing import Any, Callable, Mapping, NamedTuple, Optional

from . import phones as ph, plans
from .config import Settings
from .i18n import LANGUAGE_NAMES, Translator, language_files, phone_language
from .plain_text import plain, title

# Access to this PC, sign-ins and what other services get to see.
ADMIN_GROUPS = frozenset({"account", "accounts", "remote", "push", "outlets", "phone_login", "ai", "browser", "cli", "security"})
# Single ones on other pages: rights, programs, folders and addresses.
ADMIN_KEYS = frozenset({"chat_on", "chat_read_only", "chat_road", "steam_path", "rgb_host", "rgb_port", "ach_guide_custom", "ssg_dir", "cl_dir", "mods_dir", "room_skip"})
# Would cut the phone off, or asks in the window about data that would be lost.
PC_ONLY = frozenset({"remote_enabled", "remote_port", "remote_tls", "remote_relay_url", "cli_enabled",
                     "inventory_log_keep", "inventory_log_own_days",
                     "boom_phone"})     # v3.0.2: or an admin phone would give itself the permission
HIDDEN = frozenset({"push_topic"})      # stored as text, but whoever knows it reads the messages
ROAD_KEYS = frozenset({"remote_relay_actions", "remote_relay_admin"})
# Part of a page -> its buttons a phone may press. "part:button" is what goes over the line.
BUTTONS = {
    "tripwire": ("tw_check",), "net": ("net_check", "net_read"), "power": ("pw_cancel",), "invisible": ("inv_show", "inv_hide"), "market_watch": ("mw_look", "mw_test"),
    "events": ("ev_check",), "giveaways": ("gw_look",), "releases": ("cal_look",), "perfect": ("perfect_look",), "card_watch": ("gw_look",), "paid": ("paid_look",), "wishes": ("wish_check_now",), "save_guard": ("asv_now",), "shot_guard": ("ssg_now", "ssg_again"), "room": ("room_look",), "diary": ("diary_look",), "trophies": ("trophy_look",), "pile": ("pile_look",), "downloads": ("dl_look",), "gone": ("trophy_look",), "addons": ("trophy_look",), "launch": ("med_scan", "lo_write"), "players": ("trophy_look",), "cloud": ("trophy_look", "cl_now"), "mods": ("trophy_look", "mods_now"), "shops": ("shops_look",), "level": ("lv_look",), "steam_check": ("sc_look",), "news": ("cal_look",), "prices": ("price_reload",),
    "beat_times": ("beat_reload",), "family": ("fam_refresh",), "catalog": ("catalog_update_btn",), "push_own": ("pp_test",),
    "push": ("pp_test",), "out_discord": ("pp_test",), "out_telegram": ("pp_test",), "out_home": ("pp_test",),
    "out_web": ("pp_test",), "relay_tools": ("rl_test",), "plan_dice": ("plan_roll",),
}
# What stays on the PC: keys, sign-ins, files, deleting, long lists, and whatever needs a look at the PC's screen.
HERE_ONLY = {
    "languages": ("lang_fetch", "lang_remove"), "fonts": ("fonts_open",), "font_dice": ("fonts_shuffle_next", "fonts_shuffle_back"),
    "steam_login": ("free_mini_login_long_btn", "free_verify_btn", "free_clear_profile_btn"), "accounts": ("acc_switch", "acc_lists_only"),
    "account_backups": ("acc_open_backups",), "net_history": ("net_hist_clear",), "events": ("ev_run",), "releases": ("cal_export",), "news": ("gn_unhide",),
    "prices": ("itad_get_key", "price_import_csv"), "beat_times": ("igdb_get_key", "beat_import_csv"), "pace_friend": ("pace_check",),
    "rank_key": ("rk_key_btn",), "done_lists": ("reset",), "hidden": ("hide_title", "hide_back_all"), "rgb": ("rgb_search", "rgb_devices"), "tray_icon": ("tray_taskbar_btn",),
    "setup_guide": ("sg_again",), "risk": ("risk_title", "risk_licences"), "autostart": ("autostart",), "steam_tools": ("cleanup_now_btn", "restart_steam_btn", "storage_win_open", "coll_open"),
    "update_check": ("check_updates_now_btn",), "schedule": ("schedule_rules", "schedule_presets", "schedule_per_mode"),
    "other_device": ("od_test",), "relay": ("rl_set_up",), "relay_tools": ("rl_remove",), "remote_code": ("remote_new_code", "remote_otp_password"),
    "tailscale": ("rl_ts_test",), "chat": ("ch_wipe",), "push": ("pp_new",), "ai": ("ai_wiz_title", "ai_new_key"), "ai_rules": ("ai_tools_title", "ai_test"),
    "browser": ("bx_setup", "ai_new_key"), "folders": ("storage_mode", "cache_dir"), "cache_place": ("cache_dir",),
    "catalog": ("catalog_rebuild_btn",), "packages": ("pk_start", "pk_full", "pk_pause", "pk_delete"), "inventory_log": ("il_read_now", "il_load_prices"),
    "market": ("mc_start", "pk_pause", "mc_delete"), "market_history": ("mh_start", "pk_pause", "mh_delete"), "profile_check": ("ach_scan_restart_btn",),
    "pace_templates": ("pace_forget",), "pictures": ("sgdb_get_key", "pic_retry_now"), "store_pictures": ("spic_start", "spic_stop", "spic_delete"),
    "shot_guard": ("ssg_open", "ssg_pick"), "room": ("room_show",), "diary": ("diary_show",), "trophies": ("trophy_show",), "pile": ("pile_show",), "downloads": ("dl_show", "dl_steam"), "gone": ("gone_show",), "addons": ("gone_show",), "launch": ("lo_show", "lo_bring_back"), "players": ("gone_show",), "cloud": ("gone_show", "ssg_open", "ssg_pick"), "mods": ("gone_show", "ssg_open", "ssg_pick"), "jotter": ("gone_show",), "companions": ("gone_show",), "shops": ("gone_show",),
    "cache_table": ("cache_rule", "cache_delete_btn", "cache_export_btn"), "security": ("transfer_export", "transfer_import"),
}
SEEN = {ord(ch): " " for ch in "\t" + ph.JOINERS}  # may stand in a text, although Python does not call them printable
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
    parts: bool = False         # does its app know "action" and "pc" (v3.1.5)? An older one would show an empty line
    saves: bool = False         # does its app have a Save button (v3.1.6)? An older one changes everything at once
    steps: bool = False         # does its app know buttons with a value (v3.1.7)? Then the Playtime page has the blocks to move


def _fields() -> Any:
    from .qt_ui import settings_fields      # knows nearly every module, so only when a phone really asks
    return settings_fields


class Desk:
    """One per request. ``store`` saves a value and returns when it counts; ``playing`` = a playtime run is on."""

    def __init__(self, settings: Settings, language: str, *, store: Callable[[str, Any], None],
                 playing: Callable[[], bool] = lambda: False, log: Callable[[str], None] = lambda _line: None,
                 log_language: str = "", presses: Optional[Mapping[str, Callable[[], Any]]] = None,
                 save: Optional[Callable[[dict[str, Any]], None]] = None) -> None:
        self.s, self.store, self.playing, self.log, self.presses = settings, store, playing, log, presses or {}
        self.save = save or (lambda values: [store(key, value) for key, value in values.items()] and None)
        self.t = Translator(phone_language(language, settings.language))
        self.t_log = Translator(log_language or settings.language)
        self.sf = _fields()
        from .qt_ui import plan_fields
        self.pf = plan_fields

    @property
    def groups(self) -> tuple:
        """All pages; the one of Playtime as the plan is right now."""
        return (*(self.pf.run_group(self.t, self.s) if g.key == "run" else g for g in self.sf.GROUPS), self.sf.LOOK)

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
        if who.saves and not lock and sf.waits(f.key):
            out["save"] = True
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
            if f.kind == sf.CHOICE and all(v != value for v, _key in f.choices):       # v3.6.1: a font from an own folder, chosen on the PC
                out["choices"].append({"v": value, "text": plain(str(value))})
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
            elif isinstance(item, self.pf.Step):
                if who.steps:
                    out.append({"kind": "action", "step": item.word, "key": item.key, "value": item.value, "save": True, "name": title(self.t(item.text)),
                                "lock": "" if who.may else "look"})
            elif who.parts:
                out += self._part(item, who)
        return out

    def _part(self, part: Any, who: Asker) -> list[dict[str, Any]]:
        """Its buttons, and one line with what of it stays on the PC."""
        out: list[dict[str, Any]] = [
            {"kind": "action", "key": f"{part.name}:{word}", "name": title(self.t(word)), "lock": "" if who.may else "look"}
            for word in BUTTONS.get(part.name, ()) if f"{part.name}:{word}" in self.presses]
        left = [word for word in (*BUTTONS.get(part.name, ()), *HERE_ONLY.get(part.name, ())) if f"{part.name}:{word}" not in self.presses]
        if left:
            out.append({"kind": "pc", "name": self.t("rs_here"), "text": " · ".join(self.sf.short_title(title(self.t(word))) for word in left)})
        return out

    def _seen(self, group: Any, who: Asker) -> bool:
        return group.key not in ADMIN_GROUPS or ph.may(who.role, ph.ADMIN)

    def overview(self, who: Asker) -> dict[str, Any]:
        """The menu: areas with their pages. An older app does not get the pages without a single option."""
        sf, areas, hidden = self.sf, [], 0
        for heading, keys in sf.AREAS:
            rows = []
            if heading == "nav_idle" and not who.steps:         # a newer app has them on its Playtime page
                keys = (*self.pf.PAGES, *keys)
            for g in (g for key in keys for g in self.groups if g.key == key):
                if not who.parts and not any(isinstance(item, sf.Field) for _s, item in g.items()):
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
        found = next((g for g in self.groups if g.key == key), None)
        if found is None:
            raise Refused(404, "unknown", "unknown page")
        if not self._seen(found, who):
            raise Refused(403, "only_admin", self.t("rs_only_admin"))
        return found

    @staticmethod
    def _home(key: str, who: Asker) -> str:
        return "run" if key == "boom" and who.steps else key

    def page(self, key: str, who: Asker) -> dict[str, Any]:
        """One page. ``rest`` tells an older app that the window has more on it than options: tables, sign-ins, buttons."""
        g = self._group(self._home(key, who), who)
        sections = []
        shown = [(g, s, bool(s.advanced)) for s in g.sections]
        if g.key == "run" and who.steps:        # one page for all of Playtime, like in the window
            boom = self._group("boom", who)
            shown += [(boom, dataclasses.replace(s, title=s.title or "plan_boom_options"), True) for s in boom.sections]
        for home, section, rare in sorted(shown, key=lambda x: x[2]):       # the same order as in the window
            items = self._items(home, section, who)
            if items:
                sections.append({"title": plain(self.sf.choice_text(self.t, section.title)) if section.title else "",
                                 "hint": plain(self.t(section.hint)) if section.hint else "",
                                 "advanced": rare, "items": items})
        return {"ok": True, "key": g.key, "title": self._title(g), "hint": plain(self.t(g.hint)) if g.hint else "",
                "change": who.may, "sections": sections, "rest": not who.parts and any(isinstance(i, self.sf.Part) for _s, i in g.items())}

    def search(self, words: str, who: Asker) -> dict[str, Any]:
        """All options with all of these words, sorted into their pages."""
        wanted, sf, found, left = words.lower().split(), self.sf, [], FOUND_MAX
        for g in self.groups if wanted else ():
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
        elif isinstance(raw, str) and len(raw) <= TEXT_MAX and raw.translate(SEEN).isprintable():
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
        if "action" in body:
            return self.press(str(body["action"]), who)
        if "try" in body or "values" in body:
            return self._several(body, who)
        sf, t = self.sf, self.t
        if plans.is_draft(str(body.get("key"))):
            return self._several({"values": {str(body.get("key")): body.get("value")}, "group": "run"}, who)
        group, f, value = self._checked(body.get("key"), body.get("value"), who)
        old, out = getattr(self.s, f.key), {}
        if value != old:
            ask = self._question(f, value)
            if ask and body.get("sure") is not True:
                return {"ok": True, "ask": plain(ask)}
            if f.key in sf.TARGET_KEYS and self.playing():
                self.log(self.t_log("retarget_accepted", new=self._targets(self.t_log, f.key, value)[1]))
            self.store(f.key, value)
            self._note(f, value, who)
            if f.key == "language" and value and not language_files.available(value):
                out["message"] = plain(t("lang_fetching", name=LANGUAGE_NAMES[value]))
            elif f.key == "language" and Translator(value).language != self.t_log.language:
                out["message"] = plain(t("language_restart"))
        return {**self.page(group.key, who), **out}

    def _several(self, body: dict[str, Any], who: Asker) -> dict[str, Any]:
        """``{"try": {key: value}, "group": page}`` or ``{"values": …}``. ``open`` in the answer: what still waits to be saved."""
        raw, saving = body.get("values", body.get("try")), "values" in body
        if not isinstance(raw, dict) or not all(self.sf.waits(key) for key in raw):
            raise Refused(400, "invalid", "only settings with a Save button")
        new = self._plan({key: value for key, value in raw.items() if plans.is_draft(key)}, who)
        checked = [self._checked(key, value, who) for key, value in raw.items() if not plans.is_draft(key)]
        new.update({f.key: (f, value) for _g, f, value in checked if value != getattr(self.s, f.key)})
        values = {key: value for key, (_f, value) in new.items()}
        shown = str(body.get("group") or (checked[0][0].key if checked else "run" if raw else ""))
        self._group(shown, who)
        if saving:
            if values:
                self.save(self.sf.resolved(self.s, values))
                for f, value in new.values():
                    if f is not None:
                        self._note(f, value, who)
                if any(f is None for f, _value in new.values()):
                    self._log("plan_title", plans.name(self.t_log, plans.active(self.s), self.s), who)
            return {**self.page(shown, who), "open": [], "message": self.t("save_done_phone" if self.playing() and self.s.run_save_restart == "all" else "save_done_idle") if values else ""}
        real, self.s = self.s, self.sf.drafted(self.s, values)
        try:
            return {**self.page(shown, who), "open": list(values)}
        finally:
            self.s = real

    def _plan(self, raw: dict[str, Any], who: Asker) -> dict[str, tuple[Any, Any]]:
        """The changes of the plan: key -> (field, value), the field is ``None`` for blocks that come, go or move."""
        if not raw:
            return {}
        if not who.may:
            raise Refused(403, "no_settings", self.t("ph_no_settings"))
        real, out = self.s, {}
        for key, value in raw.items():
            built = key == "plan_active" or key.endswith(".blocks")
            if built and not (isinstance(value, str) and len(value) <= TEXT_MAX) or key.endswith(".gone") and value is not True:
                raise Refused(400, "invalid", self.t("rs_invalid", name=self.t("plan_title")))
        self.s = shown = self.sf.drafted(real, raw)
        try:
            fields = {f.key: f for _s, f in self.pf.run_group(self.t, shown).items() if isinstance(f, self.sf.Field)}
            for key, value in raw.items():
                f = None
                if key != "plan_active" and not key.endswith((".blocks", ".gone")):
                    if (f := fields.get(key)) is None:
                        continue
                    try:
                        value = self._read(f, value)
                    except (ValueError, TypeError, OverflowError):
                        raise Refused(400, "invalid", self.t("rs_invalid", name=title(self.t(f.text)))) from None
                elif plans.is_lost(real, shown, key):
                    continue
                if value != getattr(real, key, None):
                    out[key] = f, value
        finally:
            self.s = real
        return out

    def _note(self, f: Any, value: Any, who: Asker) -> None:
        self._log(f.text, self.sf.value_text(self.t_log, f, value), who)

    def _log(self, name: str, shown: str, who: Asker) -> None:
        self.log(self.t_log("rs_log", phone=who.name or self.t_log("ph_shared"), name=title(self.t_log(name)),
                            value=shown if len(shown) <= 80 else shown[:80] + " …"))

    def _checked(self, key: Any, raw: Any, who: Asker) -> tuple[Any, Any, Any]:
        """(page, field, value) of a change, or :class:`Refused`."""
        sf, t = self.sf, self.t
        group, f = next(((g, i) for g in self.groups for _s, i in g.items() if isinstance(i, sf.Field) and i.key == key), (None, None))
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
            return group, f, self._read(f, raw)
        except (ValueError, TypeError, OverflowError):
            raise Refused(400, "invalid", t("rs_invalid", name=name)) from None

    def press(self, action: str, who: Asker) -> dict[str, Any]:
        """``{"action": "net:net_check"}``: the button of that page, with the page as it is now in the answer."""
        part, _, word = action.partition(":")
        group = next((g for g in self.groups for _s, i in g.items() if isinstance(i, self.sf.Part) and i.name == part), None)
        work = self.presses.get(action) if word in BUTTONS.get(part, ()) else None
        if group is None or work is None:
            raise Refused(404, "unknown", "unknown button")
        self._group(group.key, who)
        if not who.may:
            raise Refused(403, "no_settings", self.t("ph_no_settings"))
        name = title(self.t(word))
        work()
        self.log(self.t_log("rs_log", phone=who.name or self.t_log("ph_shared"), name=self._title(group), value=title(self.t_log(word))))
        return {**self.page(group.key, who), "message": self.t("rs_started", name=name)}
