"""What the settings page shows, as plain data (no Qt in here, so it can be tested anywhere).

Every entry names one key of :class:`steam_idle.config.Settings`; the page draws the fitting
control for it. A new option therefore needs one line here, not a new piece of window.
"""
from __future__ import annotations

import copy
import re
import sys
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Optional

from .. import config as cfg
from .. import account_switch, ach_extras as ax, ach_sets, beat_times as bt, card_farming, card_watch, list_start, catalog_part, chat_options, demo_check, dlc_sets, downloads, event_helper, family, friend_status, folder_merge, folder_move, giveaways, limit_watch, milestones, morning_report, other_device, outlets, phone_push, playlists, idle_review, play_detect, rgb_sync, setup_guide, steam_replay
from .. import phone_login, pictures, ping_history, price_target, remote_relay, rank_digits, rank_hunter as rh, rank_places, setup_live, slot_share, start_order, stats_editor, market_catalog, market_history, market_watch, net_history, net_watch, note_bundle, pc_power, perfect_games, phones, play_diary, plans, self_destruct, shame_pile, steam_packages, stop_all, store_pictures, tripwire, update_auto, update_watch, updater
from .. import addons, bundles, cloud_saves, companions, mod_watch, room_guard, save_guard, shot_guard, steam_check, steam_level, trophies, wish_prices, paid_prices, sale_pace, release_calendar, card_buy, card_swap, friend_achievements, friend_hours, game_night, hidden_games, game_news, gone_games, jotter, other_shops, players_now, launch_options, engine_market_history, free_dlc, free_live, inventory, inventory_log, market, market_desk, unlock_pacing as up
from ..config import STEAM_PARALLEL_LIMIT, Settings
from ..eta import format_eta_duration
from ..freepackages import STEAM_FREE_HOURLY_LIMIT
from .. import font_shuffle, font_store, power_cost, stats_dashboard
from ..i18n import AUTO_LANGUAGE_LABEL, LANGUAGE_NAMES, decimal_comma, language_files
from . import designs

SWITCH, NUMBER, CHOICE, TEXT, SECRET, IDS, WORDS, MULTI = (
    "switch", "number", "choice", "text", "secret", "ids", "words", "multi")
Tr = Callable[..., str]
When = Optional[Callable[[Settings], bool]]


@dataclass(frozen=True)
class Field:
    key: str
    kind: str = SWITCH
    label: str = ""                         # text key, "" = same as the setting
    hint: str = ""
    low: float = 0
    high: float = 0
    step: float = 1
    digits: int = 0                         # > 0: decimal number
    choices: tuple = ()                     # (value, text key) pairs
    when: When = None                       # hidden while this says no
    needs: When = None                      # greyed out while this says no
    check: Optional[Callable[[str], bool]] = None    # is this text allowed?
    clean: Optional[Callable[[str], Any]] = None     # text -> value
    words: tuple = ()                       # more text keys the search looks through
    hint_now: Optional[Callable[[], str]] = None     # v3.8.5: picks the hint when the page is built, see ``hint``

    @property
    def text(self) -> str:
        return self.label or self.key

    @property
    def default(self) -> Any:
        return getattr(cfg.Settings(), self.key)


@dataclass(frozen=True)
class Note:
    """A line that explains what the current values mean together."""
    text: Callable[[Tr, Settings], str]
    warn: When = None


@dataclass(frozen=True)
class Part:
    """A block with its own code (QR code, rule list, table …), see settings_parts.py."""
    name: str
    words: tuple = ()                       # text keys the search looks through


@dataclass(frozen=True)
class Section:
    title: str = ""                         # text key
    items: tuple = ()
    hint: str = ""
    advanced: bool = False                  # folded under "Advanced"


@dataclass(frozen=True)
class Group:
    key: str
    title: str
    icon: str                               # name of a FluentIcon
    sections: tuple = field(default_factory=tuple)
    hint: str = ""

    def items(self):
        for section in self.sections:
            for item in section.items:
                yield section, item


def _pairs(prefix: str, values) -> tuple:
    return tuple((v, prefix + v) for v in values)


def _spans(prefix: str, days, zero: str = "") -> tuple:
    """Numbers of days as (value, text key)."""
    return tuple((n, f"{prefix}{n}" if n else zero) for n in days)


def switch(key: str, label: str = "", hint: str = "", **kw) -> Field:
    return Field(key, SWITCH, label, hint, **kw)


def number(key: str, low: float, high: float, step: float = 1, label: str = "", hint: str = "", **kw) -> Field:
    return Field(key, NUMBER, label, hint, low, high, step, **kw)


def choice(key: str, choices: tuple, label: str = "", hint: str = "", **kw) -> Field:
    return Field(key, CHOICE, label, hint, choices=choices, **kw)


# -- explaining lines --------------------------------------------------------------------
def api_mode(t: Tr, s: Settings) -> str:
    size = len(s.api_key.strip())
    return t("api_mode_label") + " " + t({0: "api_mode_local", 32: "api_mode_hybrid"}.get(size, "api_mode_invalid"))


def _fits(key: str) -> Callable[[Settings], bool]:
    return lambda s: update_auto.fits(key, updater.options_from(s), update_auto.looks(s))


def _auto_number(key: str, step: float = 1) -> Field:
    return number(key, *updater.LIMITS[key], step, needs=_fits(key))


def slot_pool(t: Tr, s: Settings) -> str:
    if s.slot_share:
        return t("share_note", total=s.slot_share_total, ach=min(s.achievements_max_parallel, s.slot_share_total))
    total = s.max_parallel + s.achievements_max_parallel
    if total > STEAM_PARALLEL_LIMIT:
        return t("slot_pool_over", total=total)
    if total == STEAM_PARALLEL_LIMIT:
        return t("slot_pool_full")
    return t("slot_pool_ok", idle=s.max_parallel, ach=s.achievements_max_parallel, total=total,
             free=STEAM_PARALLEL_LIMIT - total)


def _pool_full(s: Settings) -> bool:
    return not s.slot_share and s.max_parallel + s.achievements_max_parallel >= STEAM_PARALLEL_LIMIT


def share_note(t: Tr, s: Settings) -> str:
    return slot_share.note(t, s)[0]


def limit_note(t: Tr, s: Settings) -> str:
    return t("lw_pause_note") if s.limit_watch and s.pause_when_playing else ""


def share_warn(s: Settings) -> bool:
    return slot_share.note(lambda key, **_kw: key, s)[1]


def pacing(t: Tr, s: Settings) -> str:
    if up.is_active(up.options_from(s)):
        return ""      # the playthrough pace below decides
    par = t("par_one") if s.achievements_max_parallel == 1 else t("par_many", n=s.achievements_max_parallel)
    count, delay = s.achievements_max, s.achievements_delay_seconds
    key = f"pacing_preview_{'cap' if count else 'all'}_{'delay' if delay else 'instant'}"
    text = t(key, par=par, max=count, sec=f"{delay:g}")
    if 0 < delay < s.achievements_delay_max_seconds:
        text += " " + t("pacing_preview_random", lo=f"{delay:g}", hi=f"{s.achievements_delay_max_seconds:g}")
    if s.achievements_natural:
        text += " " + t("pacing_preview_natural")
    return text


def pace(t: Tr, s: Settings) -> str:
    opts = up.options_from(s)
    if not up.is_active(opts):
        return t("pace_preview_manual")
    if opts["ach_pace_mode"] == up.MODE_FRIEND:
        if up.parse_friend(opts["ach_pace_friend"]) is None:
            return t("pace_err_invalid")
        if opts["ach_pace_take"] == "both" and opts["ach_pace_stretch"] == "speed":
            return t("pace_preview_friend") + " " + t("pace_tip")
    seconds = up.estimate_seconds(40, 40, opts, s.achievements_max)
    text = t("pace_preview_active", time=format_eta_duration(t, seconds))
    return f"{text} {t('pace_tip')}" if opts["ach_pace_mode"] == up.MODE_FRIEND else text


def target_signature(s: Settings) -> dict:
    return {k: getattr(s, k) for k in TARGET_KEYS}


def target_summary(t: Tr, sig: dict) -> str:
    """One line that says what a playtime target means, for the question while games are running."""
    mode = price_target.normalize_mode(sig["target_mode"])
    goal, target = f"{float(sig['price_goal']):.2f}", float(sig["skip_above_hours"] or 0)
    once = float(sig["hours_per_game"] or 0)
    if mode == price_target.TARGET_PRICE:
        return t("retarget_sum_price", goal=goal)
    if mode == price_target.TARGET_COMBO:
        return t("retarget_sum_combo", goal=goal, rest=f"{target:g} h" if target > 0 else t("retarget_rest_none"))
    if mode == price_target.TARGET_BEAT:
        return bt.summary(t, sig)
    if target <= 0 and once <= 0:
        return t("retarget_sum_endless")
    if target <= 0:
        return t("retarget_sum_pass", hours=f"{once:g}")
    return t("retarget_sum_hours", target=f"{target:g}",
             limit=f"{once:g} h" if once > 0 else t("retarget_no_limit"))


# These change what a running playtime run works towards, so the page asks first.
TARGET_KEYS = ("target_mode", "skip_above_hours", "hours_per_game", "price_goal", "price_source",
               "price_max_hours", "price_country",
               *(k for k in bt.DEFAULTS if k not in ("beat_column", "beat_cache_days")))

# v3.1.6: every one of these builds the list of a run anew. They wait for the Save button, all of them together, and the
# run then stops and begins again. Nothing else on the pages has to be saved.
SAVE_KEYS = frozenset({*plans.KEYS, *TARGET_KEYS, *playlists.TOUCH_DEFAULTS, "playtime_order", "excluded", "hide_alone", "extra_appids", "family_enabled",
                       "include_family", "family_show_all", "family_idle", "family_achievements", "family_quiet_days", "family_max_parallel",
                       "family_min_copies", "family_skip_members", "family_guard_own_days", "family_playtime"})


def drafted(s: Settings, drafts: Mapping[str, Any]) -> Settings:
    """The settings as they will be once these changes are saved; a copy, so nothing runs with them."""
    if not drafts:
        return s
    out = copy.copy(s)
    for key, value in resolved(s, drafts).items():
        setattr(out, key, value)
    return out


def resolved(s: Settings, drafts: Mapping[str, Any], name: Callable[[str], str] = lambda _word: "") -> dict[str, Any]:
    """The settings to save for these drafts: those of the plan become one new value of ``plans`` (:func:`plans.drafted`)."""
    out = {key: value for key, value in drafts.items() if not plans.is_draft(key)}
    if len(out) < len(drafts):
        out.update({key: value for key, value in plans.drafted(s, drafts, name).items() if value != getattr(s, key)})
    return out


def waits(key: str) -> bool:
    """Does this one wait for the Save button?"""
    return key in SAVE_KEYS or plans.is_draft(key)


# -- conditions --------------------------------------------------------------------------
def _watch_starts(s: Settings) -> bool:
    return s.cw_on and s.cw_do == card_watch.START


def _wishes_on(s: Settings) -> bool:
    return s.wishlist_check_hours > 0


def _wishes_all(s: Settings) -> bool:
    return s.wp_scope == "all"


def _guards_some(s: Settings) -> bool:
    return s.asv_on and s.asv_scope != save_guard.ALL


def _guard_tells(s: Settings) -> bool:
    return s.asv_on and s.asv_tell != save_guard.NONE


def _shots_some(s: Settings) -> bool:
    return s.ssg_on and s.ssg_scope != shot_guard.ALL


def _shots_play(s: Settings) -> bool:
    return s.ssg_on and s.ssg_play


def _shot_tells(s: Settings) -> bool:
    return s.ssg_on and s.ssg_tell != shot_guard.NONE


def _room_gb(s: Settings) -> bool:
    return s.room_mode == room_guard.GB


def _room_percent(s: Settings) -> bool:
    return s.room_mode == room_guard.PERCENT


def _diary_tells(s: Settings) -> bool:
    return s.diary_on and bool(s.diary_break or s.diary_limit or s.diary_report != play_diary.NONE)


def _trophy_tells(s: Settings) -> bool:
    return s.trophy_on and s.trophy_tell != trophies.NONE


def _gone_tells(s: Settings) -> bool:
    return s.gone_on and s.gone_tell != gone_games.NONE


def _players_tells(s: Settings) -> bool:
    return s.players_on and s.players_tell != players_now.NONE


def _jotter_starts(s: Settings) -> bool:
    return s.jot_tell in (jotter.START, jotter.BOTH)


def _jotter_stops(s: Settings) -> bool:
    return s.jot_tell in (jotter.STOP, jotter.BOTH)


def _jotter_tells(s: Settings) -> bool:
    return s.jot_tell != jotter.NONE


def _companions_tell(s: Settings) -> bool:
    return s.comp_tell != companions.NONE


def _shops_tells(s: Settings) -> bool:
    return s.shops_on and s.shops_tell != other_shops.NONE


def _addon_tells(s: Settings) -> bool:
    return s.addon_on and s.addon_tell != addons.NONE


def _cloud_some(s: Settings) -> bool:
    return s.cl_copy and s.cl_scope in (cloud_saves.ONLY, cloud_saves.EXCEPT)


def _cloud_tells(s: Settings) -> bool:
    return s.cl_on and s.cl_copy and s.cl_tell != cloud_saves.NONE


def _mods_some(s: Settings) -> bool:
    return s.mods_copy and s.mods_scope in (mod_watch.ONLY, mod_watch.EXCEPT)


def _mods_tells(s: Settings) -> bool:
    return s.mods_on and s.mods_tell != mod_watch.NONE


def _addon_sales(s: Settings) -> bool:
    return s.addon_on and s.addon_tell in (addons.SALE, addons.BOTH)


def _pile_tells(s: Settings) -> bool:
    return s.pile_on and (s.pile_cheer or s.pile_report != play_diary.NONE)


def _dl_tells(s: Settings) -> bool:
    return s.dl_on and (s.dl_held or s.dl_tell != downloads.NONE)


def _dl_waits(s: Settings) -> bool:
    return s.dl_on and (s.dl_held or s.dl_yield)


def _dl_yields(s: Settings) -> bool:
    return s.dl_on and s.dl_yield


def _after(s: Settings) -> bool:
    return s.after_action != pc_power.NONE


def _cost(key: str, step: float = 1, needs: When = None, digits: int = 1, hint: str = "") -> Field:
    return number(key, *power_cost.NUMBERS[key][1:], step, hint=hint, digits=digits, needs=needs or on("cost_on"))


def _cost_hours(s: Settings) -> bool:
    return s.cost_on and s.cost_anyway == power_cost.HOURS


def _cost_night(s: Settings) -> bool:
    return s.cost_on and s.cost_night


def cost_note(t: Tr, s: Settings) -> str:
    opts = power_cost.options_from(s)
    around = stats_dashboard.money(power_cost.around_the_clock(opts), opts["cost_currency"], decimal_comma(t.language))
    return t("cost_around", cost=around) if s.cost_on else ""


def _goals(s: Settings) -> set[str]:
    """What the blocks of the plan work towards; without a plan the target of before."""
    plan = plans.active(s)
    return {b["goal"] for b in plan["blocks"]} if plan is not None else {price_target.normalize_mode(s.target_mode)}


def _prices(s: Settings) -> bool:
    return bool(_goals(s) & {plans.GOAL_PRICE, plans.GOAL_COMBO}) or plans.active(s) is not None and plans.needs_prices(s)


def _lowest(s: Settings) -> bool:
    return price_target.SOURCE_LOWEST in plans.price_sources(s)


def _news_told(s: Settings) -> bool:
    return s.gn_on and s.gn_notify != game_news.OFF


def _beat(s: Settings) -> bool:
    return plans.uses_beat(s)


def _beat_used(s: Settings) -> bool:
    return _beat(s) or s.beat_column


def _pace_on(s: Settings) -> bool:
    return up.is_active(up.options_from(s))


def _friend(s: Settings) -> bool:
    return s.ach_pace_mode == up.MODE_FRIEND


def _whole_template(s: Settings) -> bool:
    return _friend(s) and s.ach_pace_take == "both"


def _night(s: Settings) -> bool:
    return _pace_on(s) and s.ach_pace_night


def _manual(s: Settings) -> bool:
    return not _pace_on(s)


def _sgdb(s: Settings) -> bool:
    return s.pic_sgdb and bool(s.sgdb_key)


def _whole_store(s: Settings) -> bool:
    return s.spic_scope == "store"


def _spic_hours(s: Settings) -> bool:
    return s.spic_when == "window"


def _combined(s: Settings) -> bool:
    return s.nb_way != note_bundle.EACH


def _push_alarm(s: Settings) -> bool:
    return s.push_enabled and "offline" in s.push_tell


def _steps(s: Settings) -> bool:
    return s.rank_goal_mode == "step"


def _measured(s: Settings) -> bool:
    return s.rank_pace in ("auto", "measured")


def on(key: str) -> Callable[[Settings], bool]:
    return lambda s: bool(getattr(s, key))


def _empty_or(clean: Callable[[str], str]) -> Callable[[str], bool]:
    return lambda text: not text.strip() or bool(clean(text))


def _outlet_on(s: Settings) -> bool:
    return any(getattr(s, f"out_{target}_on") for target in outlets.TARGETS)


def _outlet(target: str, access: tuple, more: tuple = ()) -> Section:
    """One place that gets the news: its access, a test, what it is told and how (v2.6.0)."""
    key, wanted = "out_" + target, on(f"out_{target}_on")
    return Section(key, items=(
        *access,
        Part(key, (key + "_steps", "pp_test")),
        switch(key + "_on", "out_on"),
        Field(key + "_tell", MULTI, "pp_tell", choices=tuple(outlets.KINDS.items()), needs=wanted),
        switch(key + "_names", "pp_names", needs=wanted),
        switch(key + "_silent", "out_silent", needs=wanted),
        *more,
    ))


def _watch(key: str, step: float = 1, label: str = "") -> Field:
    return number(key, *market_watch.LIMITS[key][1:], step, label, needs=on("mw_on"))


def _swap(key: str, step: float = 1, **kw) -> Field:
    return number(key, *card_swap.RANGES[key], step, **kw)


def _buy(key: str, step: float = 1, **kw) -> Field:
    return number(key, *card_buy.RANGES[key], step, **kw)


def _friends(key: str, step: float = 1, **kw) -> Field:
    return number(key, *friend_hours.LIMITS[key], step, **kw)


def _news(key: str, step: float = 1, label: str = "", needs: When = None) -> Field:
    return number(key, *game_news.LIMITS[key][1:], step, label, needs=needs)


def _friend_ach(key: str, step: float = 1, **kw) -> Field:
    return number(key, *friend_achievements.LIMITS[key], step, **kw)


def _game_night(key: str, step: float = 1, **kw) -> Field:
    return number(key, *game_night.LIMITS[key], step, **kw)


def _country(text: str) -> bool:
    return len(text.strip()) == 2 and text.strip().isalpha()


def _pace(key: str, label: str, low: float, high: float, step: float = 1, **kw) -> Field:
    return number(key, low, high, step, label, digits=1 if isinstance(up.DEFAULTS[key], float) else 0, **kw)


def _extra(key: str, label: str, step: float = 1) -> Field:
    low, high = ax.LIMITS[key]
    return number(key, low, high, step, label, digits=1 if isinstance(ax.DEFAULTS[key], float) else 0)


def _limit(key: str, label: str, step: float = 1) -> Field:
    return number(key, *limit_watch.LIMITS[key], step, label, needs=on("limit_watch"),
                  digits=0 if isinstance(limit_watch.DEFAULTS[key], int) else 1)


def _boom(key: str, step: float = 1, **kw) -> Field:
    return number(key, *self_destruct.LIMITS[key], step, **kw)


def _boom_real(s: Settings) -> bool:
    return s.boom_what != "idle"


def _rank(key: str, step: float = 1, **kw) -> Field:
    return number(key, *rh.LIMITS[key], step, **kw)


def _places(s: Settings) -> bool:
    return s.rank_ladder and s.rank_places


def _many_decimals(s: Settings) -> bool:
    return rh.options_from(s)["rank_decimals"] > rank_digits.PLAIN


def _share(key: str, label: str, step: float = 1) -> Field:
    low, high = slot_share.LIMITS[key]
    return number(key, low, high, step, label, needs=on("slot_share"),
                  digits=1 if isinstance(slot_share.DEFAULTS[key], float) else 0)


def _family(key: str, label: str, hint: str = "") -> Field:
    return number(key, *family.LIMITS[key], label=label, hint=hint, needs=on("family_enabled"))


def _logging(s: Settings) -> bool:
    return s.inventory_log_keep != inventory_log.OFF or bool(s.inventory_log_items)


def _keep_text(choice_: str) -> str:
    return "ph_span_all" if choice_ == inventory_log.ALL else \
        ("il_keep_" if choice_ in (inventory_log.OFF, inventory_log.OWN) else "il_span_") + choice_


def _inventory(key: str, kind: str, needs: When = None) -> Field:
    """An option of the inventory; :meth:`settings_page.SettingsPage.change` hands it to the page itself."""
    label = "cache_inv_autoload" if key == "inventory_autoload" else inventory.option_key(key)
    words = ("inv_view_log", "inv_log") if key.startswith("inventory_log_") else ("mk_tab_items",)
    if key == "inventory_log_own_days":
        return number(key, *inventory.option_range(key), label=label, words=words,
                      when=lambda s: s.inventory_log_keep == inventory_log.OWN)
    if key == "inventory_log_keep":
        return choice(key, tuple((v, _keep_text(v)) for v in inventory_log.KEEPS), label, words=words)
    if key == "inventory_log_step":
        return choice(key, _pairs("il_step_", inventory_log.STEPS), label, needs=needs, words=words)
    if kind == "check":
        return switch(key, label, needs=needs, words=words)
    return number(key, *inventory.option_range(key), label=label, needs=needs, words=words)


_RGB_EFFECTS = (("app", "rgb_like_window"), *_pairs("qt_glow_style_", rgb_sync.EFFECTS[1:]))
_RGB_COLORS = (("app", "rgb_like_window"), *_pairs("qt_glow_colors_", rgb_sync.COLORS[1:]))
_ACH_ORDER = _pairs("ach_order_", cfg.ACH_ORDER_MODES)
_STARTS = (("playtime", "schedule_mode_playtime"), ("achievements", "schedule_mode_achievements"),
           *_pairs("cli_start_", ("both", "resume", "none")))
# v3.6.5: what is in the folders, looked up when somebody opens the list
_LOG_LANGUAGES = language_files.Live(lambda: (("", "update_log_language_app"), *((code, "=" + name) for code, name in LANGUAGE_NAMES.items())))
_LANGUAGES = language_files.Live(lambda: (("", AUTO_LANGUAGE_LABEL), *((code, "@" + code) for code in LANGUAGE_NAMES)))


def _chat_choice(key: str, prefix: str) -> Field:
    """Spans of time of the messenger; 0 = never."""
    return choice(key, tuple((n, prefix + str(n) if n else "ch_burn_0") for n in chat_options.CHOICES[key][1]), needs=on("chat_on"))


def _fonts(usual: str) -> tuple:
    """The fonts in the folders ``fonts`` and ``own_fonts``; all others are chosen in the window "Fonts"."""
    return language_files.Live(lambda: (("", usual), *((name, "=" + name) for name in font_store.families())))


def _shuffles(s: Settings) -> bool:
    return s.font_shuffle


def _close_hint() -> str:
    """Some Linux desktops have no place for an icon next to the clock."""
    from PySide6.QtWidgets import QSystemTrayIcon
    return "close_action_hint" if QSystemTrayIcon.isSystemTrayAvailable() else "close_action_hint_notray"


GROUPS: tuple[Group, ...] = (
    Group("account", "group_account", "PEOPLE", (
        Section(items=(
            Field("steam_id", TEXT, hint="hint_steam_id",
                  check=lambda x: not x or (x.isdigit() and len(x) == 17), clean=str.strip),
            Field("api_key", SECRET, hint="hint_api_key", check=lambda x: len(x) in (0, 32), clean=str.strip),
            Note(api_mode),
            Part("compare_modes", ("compare_modes_btn",)),
        )),
        Section("free_group_session", (
            Part("steam_login", ("free_mini_login_long_btn", "free_verify_btn", "free_clear_profile_btn")),
            switch("free_save_cookies", hint="free_cookie_note"),
        ), "free_mini_login_hint"),
        Section(items=(
            Field("free_sessionid", SECRET, clean=str.strip),
            Field("free_steam_login_secure", SECRET, clean=str.strip),
            Part("cookie_help", ("free_cookie_help_btn",)),
        ), advanced=True),
    )),
    Group("accounts", "acc_title", "SYNC", (
        Section(items=(
            Part("accounts", ("acc_switch", "acc_lists_only", "acc_refresh", "acc_col_name")),
            choice("account_after", _pairs("acc_after_", account_switch.AFTER_MODES), "acc_after", "acc_after_hint"),
        ), hint="acc_hint"),
        Section(items=(
            Field("account_parts", MULTI, "acc_parts", choices=_pairs("acc_part_", account_switch.PARTS)),
            switch("account_confirm", "acc_opt_confirm"),
            switch("account_start_steam", "acc_opt_start_steam"),
            switch("account_silent", "acc_opt_silent", needs=on("account_start_steam")),
            switch("account_go_online", "acc_opt_go_online"),
            switch("account_show_login", "acc_opt_show_login"),
            switch("account_allow_unsaved", "acc_opt_allow_unsaved"),
            switch("account_force_close", "acc_opt_force_close"),
            *(number(key, low, high, 1 if key == "account_backup_keep" else 5, key.replace("account_", "acc_"))
              for key, (_default, low, high) in account_switch.LIMITS.items()),
            Part("account_backups", ("acc_open_backups",)),
        ), advanced=True),
    )),
    Group("tripwire", "tw_title", "RINGER", (
        Section(items=(
            switch("tripwire", "tw_on"),
            switch("tripwire_stall", "tw_stall", needs=on("tripwire")),
            switch("tripwire_diff", "tw_diff", needs=on("tripwire")),
            switch("tripwire_restart", "tw_restart", needs=on("tripwire_stall")),
            switch("tripwire_catch_up", "tw_catch_up", needs=on("tripwire")),
            Part("tripwire", ("tw_check",)),
        )),
        Section(advanced=True, items=(
            *(number(key, low, high, 0.5 if isinstance(default, float) else 1, key.replace("tripwire_", "tw_"),
                     digits=1 if isinstance(default, float) else 0, needs=on("tripwire"))
              for key, (default, low, high) in tripwire.LIMITS.items()),
            Field("tripwire_ignore", IDS, "tw_ignore", clean=tripwire.parse_ids, needs=on("tripwire")),
            switch("tripwire_learn", "tw_learn", needs=on("tripwire")),
            switch("tripwire_recovered", "tw_recovered", needs=on("tripwire")),
            switch("tripwire_desktop", "ev_desktop", needs=on("tripwire")),
            switch("tripwire_phone", "ev_phone", needs=on("tripwire")),
        )),
    ), hint="tw_hint"),
    Group("net", "net_group", "WIFI", (
        Section(items=(
            switch("net_watch"),
            number("net_check_minutes", *net_watch.LIMITS["net_check_minutes"][1:], 1, needs=on("net_watch")),
            switch("net_compare", needs=on("net_watch")),
            Part("net", ("net_check", "net_read")),
        )),
        Section("net_ip_title", (
            Part("net_ip", ("net_ip_public", "net_ip_vpn", "net_ip_refresh")),
            switch("net_public_ip", hint="net_public_ip_hint"),
        )),
        Section("net_hist", (
            Part("net_history", ("net_hist_clear", "net_hist_all")),
        )),
        Section(advanced=True, items=(
            number("net_compare_minutes", *net_watch.LIMITS["net_compare_minutes"][1:], 10, needs=on("net_compare")),
            switch("net_catch_up", needs=on("net_compare")),
            number("net_min_minutes", *net_watch.LIMITS["net_min_minutes"][1:], 1, needs=on("net_watch")),
            switch("net_note_back", needs=on("net_watch")),
            switch("net_note_result", needs=on("net_compare")),
            switch("net_board", needs=on("net_compare")),
            switch("net_desktop", "ev_desktop", needs=on("net_watch")),
            switch("net_phone", "ev_phone", needs=on("net_watch")),
        )),
    ), hint="net_hint"),
    Group("invisible", "inv_title", "HIDE", (
        Section(items=(
            switch("inv_on", hint="inv_about"),   # the most important thing to know, so it stands at the switch
            choice("inv_status", _pairs("inv_status_", friend_status.STATUSES), needs=on("inv_on")),
            choice("inv_after", _pairs("inv_after_", friend_status.AFTER), hint="inv_after_hint", needs=on("inv_on")),
            Part("invisible", ("inv_show", "inv_hide")),
        )),
        Section(advanced=True, items=(
            Field("inv_parts", MULTI, choices=_pairs("schedule_mode_", friend_status.PARTS), needs=on("inv_on")),
            switch("inv_paused", needs=on("inv_on")),
            switch("inv_own", hint="inv_own_hint", needs=on("inv_on")),
            number("inv_delay", *friend_status.LIMITS["inv_delay"][1:], 10, needs=on("inv_on")),
            switch("inv_respect", needs=on("inv_on")),
            switch("inv_strict", hint="inv_strict_hint", needs=on("inv_on")),
            switch("inv_window", "after_window", needs=on("inv_on")),
            number("inv_from", *friend_status.LIMITS["inv_from"][1:], label="after_from", needs=lambda s: s.inv_on and s.inv_window),
            number("inv_to", *friend_status.LIMITS["inv_to"][1:], label="after_to", needs=lambda s: s.inv_on and s.inv_window),
            choice("inv_tell", _pairs("inv_tell_", friend_status.TELL), needs=on("inv_on")),
        )),
    )),
    Group("power", "pw_title", "QUIET_HOURS", (
        Section(items=(
            switch("awake_on"),
            Part("power", ("pw_awake", "pw_cancel")),
        )),
        Section("after_title", (
            choice("after_action", _pairs("after_action_", pc_power.ACTIONS)),
            number("after_idle_minutes", *pc_power.LIMITS["after_idle_minutes"][1:], 5, needs=_after),
            number("after_countdown", *pc_power.LIMITS["after_countdown"][1:], 30, needs=_after),
            switch("after_repeat", needs=_after),
        ), "after_hint"),
        Section(advanced=True, items=(
            Field("awake_parts", MULTI, choices=_pairs("schedule_mode_", pc_power.PARTS), needs=on("awake_on")),
            switch("awake_display", needs=on("awake_on")),
            switch("awake_paused", needs=on("awake_on")),
            switch("awake_standby", needs=on("awake_on")),
            switch("awake_battery", needs=on("awake_on")),
            number("awake_battery_min", *pc_power.LIMITS["awake_battery_min"][1:], 5, needs=lambda s: s.awake_on and s.awake_battery),
            Field("after_parts", MULTI, choices=_pairs("schedule_mode_", pc_power.PARTS), needs=_after),
            switch("after_schedule", needs=_after),
            switch("after_respect", needs=_after),
            switch("after_window", needs=_after),
            number("after_from", *pc_power.LIMITS["after_from"][1:], needs=lambda s: _after(s) and s.after_window),
            number("after_to", *pc_power.LIMITS["after_to"][1:], needs=lambda s: _after(s) and s.after_window),
            number("after_snooze", *pc_power.LIMITS["after_snooze"][1:], 5, needs=_after),
            switch("after_desktop", "ev_desktop", needs=_after),
            switch("after_phone", "ev_phone", needs=_after),
        )),
    ), hint="pw_hint"),
    Group("paid", "paid_title", "SHOPPING_CART", (
        Section(items=(
            switch("paid_on"),
            choice("paid_else", _pairs("paid_else_", paid_prices.ELSE)),
            Field("paid_tell", MULTI, "gw_tell", choices=_pairs("paid_tell_", paid_prices.NOTICES), needs=on("paid_on")),
            Part("paid", ("paid_look", "paid_show")),
        ), hint="paid_hint"),
        Section(items=(
            number("paid_days", *paid_prices.LIMITS["paid_days"][1:], needs=on("paid_on")),
            choice("paid_split", _pairs("paid_split_", paid_prices.SPLIT), hint="paid_split_hint"),
            switch("paid_dlc"),
            switch("paid_gifts"),
            switch("paid_ingame"),
            switch("paid_guard"),
            number("paid_tell_days", *paid_prices.LIMITS["paid_tell_days"][1:], needs=on("paid_on")),
            number("paid_cheaper", *paid_prices.LIMITS["paid_cheaper"][1:], needs=on("paid_on")),
            switch("paid_desktop", "ev_desktop", needs=on("paid_on")),
            switch("paid_phone", "ev_phone", needs=on("paid_on")),
        ), advanced=True),
    )),
    Group("cost", "cost_title", "CALORIES", (
        Section(items=(
            switch("cost_on"),
            _cost("cost_watts", hint="cost_watts_hint"),
            _cost("cost_price", 0.01, digits=4, hint="cost_price_hint"),
            choice("cost_currency", tuple((c, "=" + c) for c in power_cost.CURRENCIES), needs=on("cost_on")),
            Note(cost_note),
        )),
        Section(items=(
            choice("cost_anyway", _pairs("cost_anyway_", power_cost.ANYWAY), hint="cost_anyway_hint", needs=on("cost_on")),
            number("cost_from", 0, 23, needs=_cost_hours),
            number("cost_to", 0, 23, needs=_cost_hours),
            Field("cost_days", MULTI, choices=tuple((d, f"mr_day_{d}") for d in power_cost.DAYS), needs=_cost_hours),
            _cost("cost_extra_watts", needs=lambda s: s.cost_on and s.cost_anyway != power_cost.NEVER),
        )),
        Section(advanced=True, items=(
            choice("cost_main", _pairs("cost_p_", power_cost.PERIODS), needs=on("cost_on")),
            Field("cost_parts", MULTI, choices=_pairs("schedule_mode_", power_cost.PARTS), needs=on("cost_on")),
            switch("cost_night", needs=on("cost_on")),
            _cost("cost_night_price", 0.01, digits=4, needs=_cost_night),
            number("cost_night_from", 0, 23, needs=_cost_night),
            number("cost_night_to", 0, 23, needs=_cost_night),
        )),
    ), hint="cost_hint"),
    Group("watch", "mw_title", "TAG", (
        Section(items=(
            switch("mw_on"),
            Part("market_watch", ("mw_look", "mw_open_list", "mw_test", "inv_view_watch")),
            _watch("mw_minutes", 5),
            switch("mw_desktop", "ev_desktop", needs=on("mw_on")),
            switch("mw_phone", "ev_phone", needs=on("mw_on")),
            switch("mw_quiet", needs=on("mw_on")),
            *(number(f"mw_quiet_{side}", 0, 23, label=f"pp_quiet_{side}", when=on("mw_quiet"), needs=on("mw_on"))
              for side in ("from", "to")),
            choice("mw_quiet_do", _pairs("mw_quiet_", market_watch.CHOICES["mw_quiet_do"]), when=on("mw_quiet"), needs=on("mw_on")),
        )),
        Section("mw_new_title", (
            number("mw_new_drop", *market_watch.LIMITS["mw_new_drop"][1:], label="mw_drop"),
            number("mw_new_rise", *market_watch.LIMITS["mw_new_rise"][1:], label="mw_rise"),
            choice("mw_new_days", _spans("mw_days_", market_watch.SPANS, "mw_days_0"), "mw_days"),
            switch("mw_new_once", "mw_once"),
        )),
        Section(advanced=True, items=(
            choice("mw_source", _pairs("mw_source_", market_watch.CHOICES["mw_source"]), needs=on("mw_on")),
            *(_watch(key) for key in ("mw_confirm", "mw_rearm", "mw_more", "mw_repeat_hours", "mw_min_sold")),
            _watch("mw_pause", label="mkt_pause"),
            switch("mw_adapt", "mh_adapt", needs=on("mw_on")),
            _watch("mw_rest_minutes", label="mkt_rest_minutes"),
            number("mw_log_most", *market_watch.LIMITS["mw_log_most"][1:], 50),
        )),
    ), hint="mw_hint"),
    Group("sale", "sp_sale", "SHOPPING_CART", (
        Section(items=tuple(
            choice(key, _pairs("sp_order_", sale_pace.ORDERS), label="mk_opt_sell_order") if kind == "sell_order" else
            number(key, *market._RANGES[key], label="mk_opt_" + key.removeprefix("market_"), words=("mk_tab_items",),
                   digits=1 if isinstance(market.DEFAULTS[key], float) else 0)
            for key, kind in sale_pace.OPTIONS)),
    ), hint="sp_hint"),
    Group("events", "ev_title", "CALENDAR", (
        Section(items=(
            choice("event_mode", _pairs("ev_mode_", event_helper.MODES), "ev_mode"),
            Part("events", ("ev_check", "ev_run", "ev_open_queue", "ev_open_items", "ev_dates")),
        ), hint="ev_hint"),
        Section(items=(
            switch("event_queue", "ev_queue"),
            choice("event_queue_type", _pairs("ev_type_", event_helper.QUEUE_TYPES), "ev_queue_type",
                   needs=on("event_queue")),
            *(number(key, *event_helper.LIMITS[key][1:], label=key.replace("event_", "ev_"), needs=on("event_queue"))
              for key in ("event_queues_max", "event_item_seconds")),
            switch("event_queue_always", "ev_queue_always", needs=on("event_queue")),
            switch("event_sticker", "ev_sticker"),
            *(number(key, *event_helper.LIMITS[key][1:], label=key.replace("event_", "ev_"))
              for key in ("event_check_hours", "event_start_hour")),
            Field("event_notify", MULTI, "ev_notify", choices=_pairs("ev_tell_", event_helper.NOTICES)),
            *(number(key, *event_helper.LIMITS[key][1:], label=key.replace("event_", "ev_"))
              for key in ("event_days_before", "event_last_days")),
            switch("event_desktop", "ev_desktop"),
            switch("event_phone", "ev_phone"),
        ), advanced=True),
    )),
    Group("giveaways", "gw_title", "TAG", (
        Section(items=(
            switch("gw_on"),
            Field("gw_stores", MULTI, choices=_pairs("gw_store_", giveaways.STORES)),
            Part("giveaways", ("gw_look", "gw_show")),
        ), hint="gw_hint"),
        Section(items=(
            number("gw_hours", *giveaways.LIMITS["gw_hours"][1:], needs=on("gw_on")),
            switch("gw_on_time", needs=on("gw_on")),
            Field("gw_tell", MULTI, choices=_pairs("gw_tell_", giveaways.NOTICES), needs=on("gw_on")),
            number("gw_end_hours", *giveaways.LIMITS["gw_end_hours"][1:]),
            switch("gw_upcoming"),
            switch("gw_extras"),
            switch("gw_hide_done"),
            number("gw_prime_days", *giveaways.LIMITS["gw_prime_days"][1:], hint="gw_prime_days_hint"),
            Field("gw_country", TEXT, "price_country", hint="hint_price_country", check=lambda x: not x.strip() or _country(x),
                  clean=lambda x: x.strip().upper()),
            switch("gw_desktop", "ev_desktop", needs=on("gw_on")),
            switch("gw_phone", "ev_phone", needs=on("gw_on")),
        ), advanced=True),
    )),
    Group("releases", "cal_title", "CALENDAR", (
        Section(items=(
            switch("cal_on"),
            Field("cal_tell", MULTI, "gw_tell", choices=_pairs("cal_tell_", release_calendar.NOTICES), needs=on("cal_on")),
            number("cal_days_before", *release_calendar.LIMITS["cal_days_before"][1:], needs=on("cal_on")),
            Part("releases", ("cal_look", "cal_show", "cal_export")),
        ), hint="cal_hint"),
        Section(items=(
            number("cal_days_first", *release_calendar.LIMITS["cal_days_first"][1:], needs=on("cal_on")),
            number("cal_from_hour", *release_calendar.LIMITS["cal_from_hour"][1:], needs=on("cal_on")),
            number("cal_hours", *release_calendar.LIMITS["cal_hours"][1:], label="gw_hours", needs=on("cal_on")),
            switch("cal_on_time", needs=on("cal_on")),
            *(switch(key) for key in ("cal_extras", "cal_early", "cal_rough", "cal_undated")),
            number("cal_past_days", *release_calendar.LIMITS["cal_past_days"][1:]),
            choice("cal_view", _pairs("cal_view_", release_calendar.VIEWS)),
            choice("cal_week", _pairs("cal_week_", release_calendar.WEEK_STARTS)),
            switch("cal_desktop", "ev_desktop", needs=on("cal_on")),
            switch("cal_phone", "ev_phone", needs=on("cal_on")),
        ), advanced=True),
    )),
    # v3.3.3
    Group("wishes", "wish_title", "HEART", (
        Section(items=(
            number("wishlist_check_hours", 0, 168, label="wp_every"),
            number("wishlist_min_discount", 0, 100, 5, label="wp_min", needs=_wishes_all),
            number("wishlist_max_price", 0, 10_000, label="wp_max", digits=2, needs=_wishes_all),
            choice("wp_low", _pairs("wp_low_", wish_prices.LOWS), hint="wp_low_hint", needs=_wishes_all),
            Part("wishes", ("wish_check_now", "wish_open")),
        ), hint="wp_hint"),
        Section(items=(
            choice("wp_scope", _pairs("wp_scope_", wish_prices.SCOPES), needs=_wishes_on),
            number("wp_ends", *wish_prices.LIMITS["wp_ends"][1:], needs=_wishes_on),
            Field("wishlist_country", TEXT, "price_country", hint="hint_price_country", check=lambda x: not x.strip() or _country(x),
                  clean=lambda x: x.strip().upper()),
            switch("wp_desktop", "ev_desktop", needs=_wishes_on),
            switch("wp_phone", "ev_phone", needs=_wishes_on),
        ), advanced=True),
    )),
    # v3.3.5
    Group("level", "lv_title", "CERTIFICATE", (
        Section(items=(
            choice("lv_goal", _pairs("lv_goal_", steam_level.GOALS)),
            number("lv_own", *steam_level.LIMITS["lv_own"][1:], needs=lambda s: s.lv_goal == steam_level.OWN),
            switch("lv_on"),
            choice("lv_tell", _pairs("lv_tell_", steam_level.TELL), needs=on("lv_on")),
            Part("level", ("lv_look", "lv_open")),
        ), hint="lv_hint"),
        Section(items=(
            number("lv_hours", *steam_level.LIMITS["lv_hours"][1:], label="gw_hours", needs=on("lv_on")),
            number("lv_badge", *steam_level.LIMITS["lv_badge"][1:]),
            switch("lv_foil", "buy_foil"),
            switch("lv_skip_drops", "buy_skip_drops"),
            number("lv_step", *steam_level.MONEY["lv_step"][1:], 0.1, digits=2),
            number("lv_budget", *steam_level.MONEY["lv_budget"][1:], digits=2),
            number("lv_sets", *steam_level.LIMITS["lv_sets"][1:], hint="lv_sets_hint"),
            switch("lv_desktop", "ev_desktop", needs=on("lv_on")),
            switch("lv_phone", "ev_phone", needs=on("lv_on")),
        ), advanced=True),
    )),
    # v3.3.7
    Group("steam_check", "sc_title", "COMPLETED", (
        Section(items=(
            switch("sc_on"),
            choice("sc_tell", _pairs("sc_tell_", steam_check.TELL), "gw_tell", needs=on("sc_on")),
            Part("steam_check", ("sc_look", "sc_open")),
        ), hint="sc_hint"),
        Section(items=(
            number("sc_hours", *steam_check.LIMITS["sc_hours"][1:], label="gw_hours", needs=on("sc_on")),
            number("sc_sure", *steam_check.LIMITS["sc_sure"][1:], hint="sc_sure_hint", needs=on("sc_on")),
            switch("sc_well", needs=on("sc_on")),
            number("sc_pause", *steam_check.PAUSE[1:], 0.5, digits=1),
            number("sc_slow", *steam_check.LIMITS["sc_slow"][1:]),
            Field("sc_probes", MULTI, choices=_pairs("sc_p_", steam_check.IDS)),
            switch("sc_desktop", "ev_desktop", needs=on("sc_on")),
            switch("sc_phone", "ev_phone", needs=on("sc_on")),
        ), advanced=True),
    )),
    # v3.3.4
    Group("save_guard", "asv_title", "SAVE", (
        Section(items=(
            switch("asv_on"),
            number("asv_keep", *save_guard.LIMITS["asv_keep"][1:], needs=on("asv_on")),
            choice("asv_scope", _pairs("asv_scope_", save_guard.SCOPES), needs=on("asv_on")),
            Field("asv_games", IDS, hint="asv_games_hint", clean=play_detect.parse_ignore_list, needs=_guards_some),
            Part("save_guard", ("asv_now", "asv_open")),
        ), hint="asv_hint"),
        Section(items=(
            number("asv_wait", *save_guard.LIMITS["asv_wait"][1:], 5, needs=on("asv_on")),
            switch("asv_start", needs=on("asv_on")),
            number("asv_every", *save_guard.LIMITS["asv_every"][1:], 5, hint="asv_every_hint", needs=on("asv_on")),
            number("asv_min", *save_guard.LIMITS["asv_min"][1:], needs=on("asv_on")),
            number("asv_days", *save_guard.LIMITS["asv_days"][1:], hint="asv_days_hint", needs=on("asv_on")),
            number("asv_max_mb", *save_guard.LIMITS["asv_max_mb"][1:], 100, needs=on("asv_on")),
            number("asv_total_mb", *save_guard.LIMITS["asv_total_mb"][1:], 1024, needs=on("asv_on")),
            choice("asv_tell", _pairs("asv_tell_", save_guard.TELL), needs=on("asv_on")),
            switch("asv_desktop", "ev_desktop", needs=_guard_tells),
            switch("asv_phone", "ev_phone", needs=_guard_tells),
        ), advanced=True),
    )),
    # v3.3.8
    Group("shot_guard", "ssg_title", "PHOTO", (
        Section(items=(
            switch("ssg_on"),
            Field("ssg_dir", TEXT, hint="ssg_dir_hint", clean=str.strip),
            choice("ssg_layout", _pairs("ssg_layout_", shot_guard.LAYOUTS)),
            choice("ssg_scope", _pairs("asv_scope_", shot_guard.SCOPES), "asv_scope", needs=on("ssg_on")),
            Field("ssg_games", IDS, "asv_games", "asv_games_hint", clean=play_detect.parse_ignore_list, needs=_shots_some),
            Part("shot_guard", ("ssg_now", "ssg_open", "ssg_pick", "ssg_again")),
        ), hint="ssg_hint"),
        Section(items=(
            switch("ssg_play", needs=on("ssg_on")),
            number("ssg_wait", *shot_guard.LIMITS["ssg_wait"][1:], 5, "asv_wait", needs=_shots_play),
            number("ssg_every", *shot_guard.LIMITS["ssg_every"][1:], 15, hint="ssg_every_hint", needs=on("ssg_on")),
            switch("ssg_start", needs=on("ssg_on")),
            switch("ssg_past", hint="ssg_past_hint"),
            switch("ssg_readable", "med_opt_readable"),
            switch("ssg_hidden", hint="ssg_hidden_hint"),
            switch("ssg_accounts"),
            number("ssg_free_mb", *shot_guard.LIMITS["ssg_free_mb"][1:], 500),
            choice("ssg_tell", tuple((v, ("ssg_tell_" if v == shot_guard.EVERY else "asv_tell_") + v) for v in shot_guard.TELL), needs=on("ssg_on")),
            switch("ssg_desktop", "ev_desktop", needs=_shot_tells),
            switch("ssg_phone", "ev_phone", needs=_shot_tells),
        ), advanced=True),
    )),
    # v3.4.0
    Group("room", "room_title", "BROOM", (
        Section(items=(
            switch("room_on"),
            choice("room_mode", _pairs("room_mode_", room_guard.MODES)),
            number("room_gb", *room_guard.LIMITS["room_gb"][1:], 10, needs=_room_gb),
            number("room_percent", *room_guard.LIMITS["room_percent"][1:], 1, needs=_room_percent),
            number("room_goal", *room_guard.LIMITS["room_goal"][1:], 10, hint="room_goal_hint"),
            choice("room_order", _pairs("room_order_", room_guard.ORDERS)),
            Part("room", ("room_look", "room_show")),
        ), hint="room_hint"),
        Section(items=(
            switch("room_real", hint="room_real_hint"),
            number("room_rest", *room_guard.LIMITS["room_rest"][1:], 30),
            number("room_fresh", *room_guard.LIMITS["room_fresh"][1:]),
            number("room_hours", *room_guard.LIMITS["room_hours"][1:], 10),
            number("room_min_mb", *room_guard.LIMITS["room_min_mb"][1:], 500),
            Field("room_never", IDS, hint="room_never_hint", clean=play_detect.parse_ignore_list),
            switch("room_leftovers", hint="room_leftovers_hint"),
            Field("room_skip", TEXT, hint="room_skip_hint", clean=str.strip),
            number("room_every", *room_guard.LIMITS["room_every"][1:], 15, needs=on("room_on")),
            number("room_again", *room_guard.LIMITS["room_again"][1:], needs=on("room_on")),
            switch("room_desktop", "ev_desktop", needs=on("room_on")),
            switch("room_phone", "ev_phone", needs=on("room_on")),
        ), advanced=True),
    )),
    # v3.4.1
    Group("diary", "diary_title", "HISTORY", (
        Section(items=(
            switch("diary_on"),
            number("diary_min", *play_diary.LIMITS["diary_min"][1:]),
            number("diary_gap", *play_diary.LIMITS["diary_gap"][1:], 5, hint="diary_gap_hint"),
            number("diary_break", *play_diary.LIMITS["diary_break"][1:], 15, needs=on("diary_on")),
            number("diary_limit", *play_diary.LIMITS["diary_limit"][1:], 30, needs=on("diary_on")),
            choice("diary_report", _pairs("diary_report_", play_diary.REPORTS), needs=on("diary_on")),
            Part("diary", ("diary_show", "diary_look")),
        ), hint="diary_hint"),
        Section(items=(
            number("diary_max", *play_diary.LIMITS["diary_max"][1:], hint="diary_max_hint"),
            number("diary_day", *play_diary.LIMITS["diary_day"][1:], hint="diary_day_hint"),
            Field("diary_never", IDS, hint="diary_never_hint", clean=play_detect.parse_ignore_list),
            number("diary_keep", *play_diary.LIMITS["diary_keep"][1:], 30, hint="diary_keep_hint"),
            number("diary_break_again", *play_diary.LIMITS["diary_break_again"][1:], 5, needs=lambda s: s.diary_on and s.diary_break > 0),
            number("diary_hour", *play_diary.LIMITS["diary_hour"][1:], needs=lambda s: s.diary_on and s.diary_report != play_diary.NONE),
            switch("diary_desktop", "ev_desktop", needs=_diary_tells),
            switch("diary_phone", "ev_phone", needs=_diary_tells),
        ), advanced=True),
    )),
    # v3.4.3
    Group("trophies", "trophy_title", "CERTIFICATE", (
        Section(items=(
            Part("trophies", ("trophy_show", "trophy_look")),
            switch("trophy_own", hint="trophy_own_hint"),
            switch("trophy_on"),
            number("trophy_hours", *trophies.LIMITS["trophy_hours"][1:], needs=on("trophy_on")),
            choice("trophy_tell", _pairs("trophy_tell_", trophies.TELL), needs=on("trophy_on")),
            number("trophy_rare", *trophies.NUMBERS["trophy_rare"][1:], 0.5, digits=1, needs=_trophy_tells),
        ), hint="trophy_hint"),
        Section(items=(
            switch("trophy_secret"),
            switch("trophy_zero", hint="trophy_zero_hint"),
            number("trophy_per_game", *trophies.LIMITS["trophy_per_game"][1:], hint="trophy_per_game_hint"),
            number("trophy_most", *trophies.LIMITS["trophy_most"][1:], 100, hint="trophy_most_hint"),
            Field("trophy_skip", IDS, hint="trophy_skip_hint", clean=play_detect.parse_ignore_list),
            number("trophy_days", *trophies.LIMITS["trophy_days"][1:], hint="trophy_days_hint"),
            number("trophy_batch", *trophies.LIMITS["trophy_batch"][1:], 5),
            number("trophy_pause", *trophies.NUMBERS["trophy_pause"][1:], 0.5, digits=1),
            switch("trophy_desktop", "ev_desktop", needs=_trophy_tells),
            switch("trophy_phone", "ev_phone", needs=_trophy_tells),
        ), advanced=True),
    )),
    # v3.4.4
    Group("pile", "pile_title", "LIBRARY", (
        Section(items=(
            switch("pile_on", hint="pile_on_hint"),
            choice("pile_order", _pairs("pile_order_", shame_pile.ORDERS)),
            choice("pile_time", _pairs("beat_kind_", bt.KINDS), hint="pile_time_hint"),
            number("pile_rest", *shame_pile.LIMITS["pile_rest"][1:], 10),
            switch("pile_going"),
            choice("pile_report", _pairs("diary_report_", play_diary.REPORTS), "diary_report", needs=on("pile_on")),
            switch("pile_cheer", needs=on("pile_on")),
            Part("pile", ("pile_show", "pile_look")),
        ), hint="pile_hint"),
        Section(items=(
            number("pile_touch", *shame_pile.LIMITS["pile_touch"][1:], 5),
            number("pile_done", *shame_pile.LIMITS["pile_done"][1:], 5, hint="pile_done_hint"),
            switch("pile_full", hint="pile_full_hint"),
            number("pile_guess", *shame_pile.LIMITS["pile_guess"][1:], hint="pile_guess_hint"),
            switch("pile_igdb", hint="pile_igdb_hint"),
            switch("pile_free"),
            switch("pile_family"),
            Field("pile_never", IDS, hint="pile_never_hint", clean=play_detect.parse_ignore_list),
            number("pile_next_max", *shame_pile.LIMITS["pile_next_max"][1:], 5),
            number("pile_pace", *shame_pile.LIMITS["pile_pace"][1:], hint="pile_pace_hint"),
            number("pile_pace_days", *shame_pile.LIMITS["pile_pace_days"][1:], 7, needs=lambda s: not s.pile_pace),
            number("pile_hour", *shame_pile.LIMITS["pile_hour"][1:], label="diary_hour", needs=lambda s: s.pile_on and s.pile_report != play_diary.NONE),
            switch("pile_desktop", "ev_desktop", needs=_pile_tells),
            switch("pile_phone", "ev_phone", needs=_pile_tells),
        ), advanced=True),
    )),
    # v3.4.6
    Group("downloads", "dl_title", "DOWNLOAD", (
        Section(items=(
            switch("dl_on", hint="dl_on_hint"),
            switch("dl_yield", hint="dl_yield_hint", needs=on("dl_on")),
            choice("dl_power", _pairs("dl_power_", downloads.POWERS), hint="dl_power_hint", needs=on("dl_on")),
            choice("dl_tell", _pairs("dl_tell_", downloads.TELLS), needs=on("dl_on")),
            switch("dl_held", needs=on("dl_on")),
            choice("dl_unit", _pairs("dl_unit_", downloads.UNITS)),
            Part("downloads", ("dl_show", "dl_look", "dl_steam")),
        ), hint="dl_hint"),
        Section(items=(
            number("dl_held_after", *downloads.LIMITS["dl_held_after"][1:], 5, needs=_dl_waits),
            number("dl_yield_max", *downloads.LIMITS["dl_yield_max"][1:], 15, hint="dl_yield_max_hint", needs=on("dl_on")),
            number("dl_yield_from", *downloads.LIMITS["dl_yield_from"][1:], needs=_dl_yields),
            number("dl_yield_to", *downloads.LIMITS["dl_yield_to"][1:], hint="dl_yield_to_hint", needs=_dl_yields),
            number("dl_every", *downloads.LIMITS["dl_every"][1:], 5, needs=on("dl_on")),
            number("dl_calm", *downloads.LIMITS["dl_calm"][1:], 10, needs=on("dl_on")),
            number("dl_min_mb", *downloads.LIMITS["dl_min_mb"][1:], 100, needs=lambda s: s.dl_on and s.dl_tell != downloads.NONE),
            switch("dl_tools"),
            Field("dl_never", IDS, hint="dl_never_hint", clean=play_detect.parse_ignore_list),
            number("dl_keep", *downloads.LIMITS["dl_keep"][1:], 30),
            switch("dl_desktop", "ev_desktop", needs=_dl_tells),
            switch("dl_phone", "ev_phone", needs=_dl_tells),
        ), advanced=True),
    )),
    # v3.4.7
    Group("gone", "gone_title", "SHOPPING_CART", (
        Section(items=(
            Part("gone", ("gone_show", "trophy_look")),
            switch("gone_on", hint="gone_on_hint"),
            choice("gone_tell", _pairs("gone_tell_", gone_games.TELL), needs=on("gone_on")),
            switch("gone_wishes", hint="gone_wishes_hint"),
            choice("gone_order", _pairs("gone_order_", gone_games.ORDERS)),
        ), hint="gone_hint"),
        Section(items=(
            switch("gone_elsewhere", hint="gone_elsewhere_hint"),
            number("gone_hours", *gone_games.LIMITS["gone_hours"][1:], label="trophy_hours", needs=on("gone_on")),
            number("gone_sure", *gone_games.LIMITS["gone_sure"][1:], hint="gone_sure_hint"),
            switch("gone_apps"),
            switch("gone_tools"),
            switch("gone_demos", hint="gone_tools_hint"),
            switch("gone_family", "pile_family"),
            Field("gone_skip", IDS, "trophy_skip", "trophy_skip_hint", clean=play_detect.parse_ignore_list),
            number("gone_batch", *gone_games.LIMITS["gone_batch"][1:], 10, label="trophy_batch"),
            number("gone_pause", *gone_games.NUMBERS["gone_pause"][1:], 0.5, label="trophy_pause", digits=1),
            switch("gone_desktop", "ev_desktop", needs=_gone_tells),
            switch("gone_phone", "ev_phone", needs=_gone_tells),
        ), advanced=True),
    )),
    # v3.4.9
    Group("addons", "addon_title", "GAME", (
        Section(items=(
            Part("addons", ("gone_show", "trophy_look")),
            switch("addon_on", hint="addon_on_hint"),
            choice("addon_tell", _pairs("addon_tell_", addons.TELL), "gone_tell", needs=on("addon_on")),
            number("addon_cut", *addons.LIMITS["addon_cut"][1:], label="wp_cut", needs=_addon_sales),
            number("addon_max", *addons.NUMBERS["addon_max"][1:], 0.5, hint="addon_max_hint", digits=2, needs=_addon_sales),
            choice("addon_order", _pairs("addon_order_", addons.ORDERS), "gone_order"),
        ), hint="addon_hint"),
        Section(items=(
            choice("addon_games_order", _pairs("addon_games_order_", addons.GAME_ORDERS)),
            switch("addon_music"),
            switch("addon_soon"),
            switch("addon_off", hint="addon_off_hint"),
            switch("addon_family", "pile_family"),
            number("addon_played", *addons.LIMITS["addon_played"][1:]),
            Field("addon_skip", IDS, "pl_group_skip", "addon_skip_hint", clean=play_detect.parse_ignore_list),
            number("addon_hours", *addons.LIMITS["addon_hours"][1:], label="trophy_hours", needs=on("addon_on")),
            number("addon_days", *addons.LIMITS["addon_days"][1:]),
            number("addon_batch", *addons.LIMITS["addon_batch"][1:], 10, label="trophy_batch"),
            number("addon_pause", *addons.NUMBERS["addon_pause"][1:], 0.5, label="trophy_pause", digits=1),
            switch("addon_desktop", "ev_desktop", needs=_addon_tells),
            switch("addon_phone", "ev_phone", needs=_addon_tells),
        ), advanced=True),
    )),
    # v3.5.0
    Group("launch", "lo_title", "COMMAND_PROMPT", (
        Section(items=(
            Part("launch", ("lo_show", "med_scan", "lo_write", "lo_bring_back")),
            switch("lo_on", hint="lo_on_hint"),
            switch("lo_auto", hint="lo_auto_hint"),
            switch("lo_notice", hint="lo_notice_hint"),
            choice("lo_order", (("name", "gone_order_name"), ("hours", "gone_order_hours"), ("changed", "lo_order_changed")), "gone_order"),
        ), hint="lo_hint"),
        Section(items=(
            number("lo_minutes", *launch_options.LIMITS["lo_minutes"][1:], 5, needs=on("lo_on")),
            number("lo_wait", *launch_options.LIMITS["lo_wait"][1:], needs=on("lo_auto")),
            switch("lo_hints", hint="lo_hints_hint"),
            switch("lo_tools", hint="lo_tools_hint"),
            number("lo_keep", *launch_options.LIMITS["lo_keep"][1:], needs=on("lo_notice")),
            number("lo_backups", *launch_options.LIMITS["lo_backups"][1:], hint="lo_backups_hint"),
            switch("lo_desktop", "ev_desktop", needs=on("lo_notice")),
        ), advanced=True),
    )),
    # v3.5.2
    Group("players", "players_title", "PEOPLE", (
        Section(items=(
            Part("players", ("gone_show", "trophy_look")),
            switch("players_on", hint="players_on_hint"),
            choice("players_tell", (("none", "gone_tell_none"), ("wake", "players_tell_wake"), ("fall", "players_tell_fall"), ("both", "players_tell_both")), "gone_tell", needs=on("players_on")),
            choice("players_order", (*_pairs("players_order_", players_now.ORDERS[:3]), ("name", "gone_order_name"), ("hours", "gone_order_hours")), "gone_order"),
            switch("players_played"),
        ), hint="players_hint"),
        Section(items=(
            number("players_tiny", *players_now.LIMITS["players_tiny"][1:]),
            number("players_big", *players_now.LIMITS["players_big"][1:], 100),
            number("players_rise", *players_now.LIMITS["players_rise"][1:], 10),
            number("players_fall", *players_now.LIMITS["players_fall"][1:], 5),
            number("players_least", *players_now.LIMITS["players_least"][1:], hint="players_least_hint"),
            number("players_days", *players_now.LIMITS["players_days"][1:], hint="players_days_hint"),
            number("players_sure", *players_now.LIMITS["players_sure"][1:], hint="players_sure_hint"),
            number("players_hours", *players_now.LIMITS["players_hours"][1:], label="trophy_hours", needs=on("players_on")),
            number("players_batch", *players_now.LIMITS["players_batch"][1:], 10, hint="players_batch_hint", needs=on("players_on")),
            number("players_pause", *players_now.NUMBERS["players_pause"][1:], 0.5, label="trophy_pause", digits=1),
            switch("players_apps"),
            switch("players_tools"),
            switch("players_demos"),
            switch("players_family", "pile_family"),
            Field("players_skip", IDS, "trophy_skip", "trophy_skip_hint", clean=play_detect.parse_ignore_list),
            number("players_keep", *players_now.LIMITS["players_keep"][1:]),
            switch("players_desktop", "ev_desktop", needs=_players_tells),
            switch("players_phone", "ev_phone", needs=_players_tells),
        ), advanced=True),
    )),
    # v3.5.3
    Group("cloud", "cl_title", "CLOUD", (
        Section(items=(
            Part("cloud", ("gone_show", "trophy_look", "cl_now", "ssg_open", "ssg_pick")),
            switch("cl_on", hint="cl_on_hint"),
            switch("cl_copy", hint="cl_copy_hint", needs=on("cl_on")),
            Field("cl_dir", TEXT, "ssg_dir", "cl_dir_hint", clean=str.strip),
            choice("cl_scope", ((cloud_saves.ALL, "cl_scope_all"), *_pairs("asv_scope_", (cloud_saves.ONLY, cloud_saves.EXCEPT)), (cloud_saves.ABSENT, "cl_scope_absent")), "asv_scope", needs=on("cl_copy")),
            Field("cl_games", IDS, "asv_games", "asv_games_hint", clean=play_detect.parse_ignore_list, needs=_cloud_some),
            number("cl_keep", *cloud_saves.LIMITS["cl_keep"][1:], hint="cl_keep_hint"),
        ), hint="cl_hint"),
        Section(items=(
            choice("cl_order", ((cloud_saves.SIZE, "cl_order_size"), (cloud_saves.NAME, "gone_order_name"), (cloud_saves.FILES, "cl_order_files"), (cloud_saves.COPIED, "cl_order_copied")), "gone_order"),
            number("cl_days", *cloud_saves.LIMITS["cl_days"][1:], needs=on("cl_on")),
            number("cl_recheck", *cloud_saves.LIMITS["cl_recheck"][1:], hint="cl_recheck_hint"),
            switch("cl_hidden", hint="ssg_hidden_hint"),
            number("cl_file_mb", *cloud_saves.LIMITS["cl_file_mb"][1:], 50),
            number("cl_free_mb", *cloud_saves.LIMITS["cl_free_mb"][1:], 500, "ssg_free_mb"),
            number("cl_pause", *cloud_saves.NUMBERS["cl_pause"][1:], 0.5, label="trophy_pause", digits=1),
            choice("cl_tell", tuple((v, ("ssg_tell_" if v == cloud_saves.EVERY else "asv_tell_") + v) for v in cloud_saves.TELL), needs=on("cl_copy")),
            switch("cl_desktop", "ev_desktop", needs=_cloud_tells),
            switch("cl_phone", "ev_phone", needs=_cloud_tells),
        ), advanced=True),
    )),
    # v3.5.5
    Group("jotter", "jot_title", "EDIT", (
        Section(items=(
            Part("jotter", ("gone_show",)),
            choice("jot_scale", _pairs("jot_scale_", jotter.SCALES)),
            choice("jot_order", (("changed", "jot_order_changed"), ("name", "gone_order_name"), ("rating", "jot_order_rating"), ("hours", "gone_order_hours")), "gone_order"),
            choice("jot_tell", (("none", "gone_tell_none"), ("start", "jot_tell_start"), ("stop", "jot_tell_stop"), ("both", "players_tell_both")), hint="jot_tell_hint"),
        ), hint="jot_hint"),
        Section(items=(
            switch("jot_pinned", needs=_jotter_tells),
            switch("jot_known", needs=_jotter_stops),
            number("jot_after", *jotter.LIMITS["jot_after"][1:], 5, needs=_jotter_stops),
            number("jot_again", *jotter.LIMITS["jot_again"][1:], 10, needs=_jotter_starts),
            number("jot_show", *jotter.LIMITS["jot_show"][1:], 20, needs=_jotter_starts),
            Field("jot_never", IDS, needs=_jotter_tells, clean=play_detect.parse_ignore_list),
            switch("jot_desktop", "ev_desktop", needs=_jotter_tells),
            switch("jot_phone", "ev_phone", "jot_phone_hint", needs=_jotter_tells),
        ), advanced=True),
    )),
    # v3.5.8
    Group("companions", "comp_title", "APPLICATION", (
        Section(items=(
            Part("companions", ("gone_show",)),
            switch("comp_on", hint="comp_on_hint"),
            choice("comp_tell", (("none", "gone_tell_none"), ("trouble", "comp_tell_trouble"), ("all", "comp_tell_all")), "gone_tell"),
        ), hint="comp_hint"),
        Section(items=(
            number("comp_linger", *companions.LIMITS["comp_linger"][1:], 5, hint="comp_linger_hint"),
            number("comp_grace", *companions.LIMITS["comp_grace"][1:], 5, hint="comp_grace_hint"),
            number("comp_keep", *companions.LIMITS["comp_keep"][1:], 10),
            Field("comp_never", IDS, clean=play_detect.parse_ignore_list),
            switch("comp_desktop", "ev_desktop", needs=_companions_tell),
            switch("comp_phone", "ev_phone", needs=_companions_tell),
        ), advanced=True),
    )),
    # v3.5.6
    Group("shops", "shops_title", "TAG", (
        Section(items=(
            Part("shops", ("gone_show", "shops_look")),
            switch("shops_on", hint="shops_on_hint"),
            choice("shops_tell", (("none", "gone_tell_none"), ("double", "shops_tell_double"), ("wish", "shops_tell_wish"), ("both", "players_tell_both")), "gone_tell", needs=on("shops_on")),
            choice("shops_order", (("name", "gone_order_name"), ("shop", "shops_order_shop"), ("hours", "gone_order_hours")), "gone_order"),
        ), hint="shops_hint"),
        Section(items=(
            switch("shops_epic", hint="shops_epic_hint"),
            switch("shops_galaxy"),
            switch("shops_linked", hint="shops_linked_hint", needs=on("shops_galaxy")),
            switch("shops_heroic", hint="shops_heroic_hint"),
            switch("shops_amazon"),
            switch("shops_loose", hint="shops_loose_hint"),
            switch("shops_wishes", hint="shops_wishes_hint"),
            switch("shops_family", "pile_family"),
            Field("shops_apart", WORDS, "shops_apart", "shops_apart_hint", clean=other_shops.parse_names),
            number("shops_hours", *other_shops.LIMITS["shops_hours"][1:], label="trophy_hours", needs=on("shops_on")),
            switch("shops_desktop", "ev_desktop", needs=_shops_tells),
            switch("shops_phone", "ev_phone", needs=_shops_tells),
        ), advanced=True),
    )),
    # v3.5.9
    Group("mods", "mods_title", "LIBRARY", (
        Section(items=(
            Part("mods", ("gone_show", "trophy_look", "mods_now", "ssg_open", "ssg_pick")),
            switch("mods_on", hint="mods_on_hint"),
            choice("mods_tell", ((mod_watch.NONE, "trophy_tell_none"), *_pairs("mods_tell_", mod_watch.TELL[1:])), needs=on("mods_on")),
            switch("mods_copy", hint="mods_copy_hint", needs=on("mods_on")),
            Field("mods_dir", TEXT, "ssg_dir", "mods_dir_hint", clean=str.strip),
            number("mods_keep", *mod_watch.LIMITS["mods_keep"][1:], hint="mods_keep_hint"),
        ), hint="mods_hint"),
        Section(items=(
            choice("mods_order", ((mod_watch.BY_STATE, "mods_order_state"), (mod_watch.CHANGED, "mods_order_changed"), (mod_watch.NAME, "gone_order_name"), (mod_watch.GAME, "mods_order_game"),
                                  (mod_watch.SIZE, "cl_order_size")), "gone_order"),
            choice("mods_scope", ((mod_watch.ALL, "mods_scope_all"), *_pairs("asv_scope_", (mod_watch.ONLY, mod_watch.EXCEPT))), needs=on("mods_copy")),
            Field("mods_games", IDS, "asv_games", "asv_games_hint", clean=play_detect.parse_ignore_list, needs=_mods_some),
            switch("mods_gone_only", hint="mods_gone_only_hint", needs=on("mods_copy")),
            switch("mods_hidden", hint="ssg_hidden_hint"),
            number("mods_item_mb", *mod_watch.LIMITS["mods_item_mb"][1:], 500),
            number("mods_free_mb", *mod_watch.LIMITS["mods_free_mb"][1:], 500, "ssg_free_mb"),
            Field("mods_skip", IDS, "mods_skip", "asv_games_hint", clean=play_detect.parse_ignore_list),
            number("mods_hours", *mod_watch.LIMITS["mods_hours"][1:], needs=on("mods_on")),
            number("mods_fresh", *mod_watch.LIMITS["mods_fresh"][1:]),
            number("mods_sure", *mod_watch.LIMITS["mods_sure"][1:], hint="mods_sure_hint"),
            switch("mods_desktop", "ev_desktop", needs=_mods_tells),
            switch("mods_phone", "ev_phone", needs=_mods_tells),
        ), advanced=True),
    )),
    # v3.2.4
    Group("news", "gn_title", "DOCUMENT", (
        Section(items=(
            switch("gn_on"),
            choice("gn_games", _pairs("gn_games_", game_news.WHICH), needs=on("gn_on")),
            choice("gn_notify", _pairs("gn_notify_", game_news.NOTIFY), needs=on("gn_on")),
            Field("gn_tell", MULTI, "gw_tell", choices=_pairs("gn_view_", game_news.VIEWS[1:]), needs=_news_told),
            Part("news", ("cal_look", "gn_title", "gn_unhide")),
        ), hint="gn_hint"),
        Section(items=(
            *(_news(key, needs=on("gn_on")) for key in ("gn_hours_recent", "gn_hours_played", "gn_hours_rest")),
            _news("gn_most_hour", 10, needs=on("gn_on")),
            _news("gn_pause", label="mkt_pause"),
            _news("gn_each"),
            _news("gn_bundle", 5, needs=_news_told),
            *(switch(key) for key in ("gn_press", "gn_guess", "gn_translate", "gn_open_reads", "gn_unread")),
            choice("gn_view", _pairs("gn_view_", game_news.VIEWS), "fc_view"),
            switch("gn_desktop", "ev_desktop", needs=_news_told),
            switch("gn_phone", "ev_phone", needs=_news_told),
        ), advanced=True),
    )),
    Group("morning", "mr_title", "MAIL", (
        Section(items=(
            switch("morning_enabled", "mr_enabled"),
            *(number(key, *morning_report.LIMITS[key][1:], label=key.replace("morning_", "mr_"), needs=on("morning_enabled"))
              for key in ("morning_hour", "morning_minute")),
            Part("morning", ("mr_preview",)),
        ), hint="mr_hint"),
        Section(items=(
            Field("morning_parts", MULTI, "mr_parts", choices=_pairs("mr_part_", morning_report.PARTS)),
            number("morning_top", *morning_report.LIMITS["morning_top"][1:], label="mr_top"),
            Field("morning_days", MULTI, "mr_days", choices=tuple((d, f"mr_day_{d}") for d in morning_report.DAYS)),
            number("morning_late_hours", *morning_report.LIMITS["morning_late_hours"][1:], label="mr_late_hours"),
            switch("morning_skip_empty", "mr_skip_empty"),
            switch("morning_phone", "mr_phone"),
            switch("morning_push_names", "mr_push_names", needs=on("morning_phone")),
            switch("morning_desktop", "mr_desktop"),
        ), advanced=True),
    )),
    # v3.1.7: only on the Playtime page. The blocks of the plan stand above these, see run_group()
    Group("run", "view_playtime", "PLAY", (
        Section("plan_whole", (
            number("max_parallel", 1, STEAM_PARALLEL_LIMIT, when=lambda s: not s.slot_share),
            Note(slot_pool, _pool_full),
            switch("watch_for_new_games"),
            switch("pause_when_playing"),
            switch("limit_watch", "lw_on", hint="lw_on_hint"),
            choice("limit_watch_action", _pairs("lw_action_", limit_watch.ACTIONS), "lw_action", needs=on("limit_watch")),
            Note(limit_note),
        )),
        Section("kinds_title", (
            switch("include_games"),
            switch("include_free"),
            switch("include_apps"),
            switch("include_tools"),
            switch("include_demos", hint="include_demos_hint"),
            Note(demo_check.warning, lambda _s: True),
            switch("include_unclear", hint="include_unclear_hint", when=lambda s: not s.include_demos),
            switch("include_extra"),
        )),
        Section("share_title", (
            switch("slot_share", "share_on"),
            _share("slot_share_total", "share_total"),
            choice("slot_share_pick", _pairs("share_pick_", slot_share.PICKS), "share_pick", needs=on("slot_share")),
            Note(share_note, share_warn),
        ), "share_on_hint"),
        Section("plan_facts", (
            Field("price_country", TEXT, hint="hint_price_country", check=_country,
                  clean=lambda x: x.strip().upper(), when=_prices),
            Field("itad_key", SECRET, hint="hint_itad_key", clean=str.strip,
                  when=lambda s: _lowest(s) or (s.browser_enabled and s.browser_prices)),       # v3.2.3: the store pages need it too
            Part("prices", ("itad_get_key", "price_import_csv", "price_reload")),
            switch("beat_column"),
            choice("beat_kind", _pairs("beat_kind_", bt.KINDS), when=on("beat_column")),
            Field("igdb_client_id", TEXT, clean=str.strip, when=_beat_used),
            Field("igdb_client_secret", SECRET, hint="hint_igdb", clean=str.strip, when=_beat_used),
            Part("beat_times", ("igdb_get_key", "beat_import_csv", "beat_reload")),
        ), "beat_intro"),
        Section("save_title", (
            choice("run_save_restart", _pairs("run_save_restart_", ("all", "needed")), hint="run_save_restart_hint"),
        ), advanced=True),
        Section(items=(
            switch("slot_share_same_game", "share_same_game", needs=on("slot_share")),
            choice("slot_share_resume", _pairs("share_resume_", slot_share.RESUMES), "share_resume",
                   needs=on("slot_share")),
            _share("slot_share_batch", "share_batch"),
            _share("slot_share_wait_minutes", "share_wait", 5),
            _share("slot_share_keep_minutes", "share_keep"),
            _share("slot_share_min_run_minutes", "share_min_run"),
            _share("slot_share_return_seconds", "share_return", 5),
            _share("slot_share_slow_max", "share_slow_max"),
            _share("slot_share_slow_minutes", "share_slow_minutes", 5),
        ), title="share_title", advanced=True),
        Section(items=(
            choice("limit_watch_pick", _pairs("share_pick_", slot_share.PICKS), "share_pick",
                   needs=lambda s: s.limit_watch and s.limit_watch_action == limit_watch.ACTION_ROOM),
            _limit("limit_watch_total", "lw_total"),
            _limit("limit_watch_after_seconds", "lw_after", 5),
            _limit("limit_watch_repeat_minutes", "lw_repeat", 5),
            _limit("limit_watch_seconds", "lw_seconds"),
            switch("limit_watch_desktop", "lw_desktop", needs=on("limit_watch")),
            switch("limit_watch_phone", "lw_phone", needs=on("limit_watch")),
        ), title="lw_title", advanced=True),
        Section("plan_care", items=(
            Field("excluded", IDS, hint="hint_excluded", clean=cfg.parse_excluded),
            Field("pause_ignore", IDS, hint="hint_pause_ignore", clean=play_detect.parse_ignore_list),
            number("auto_refresh_minutes", 0, 1440, hint="hint_auto_refresh"),
            switch("refund_guard", hint="refund_guard_hint"),
            number("refund_guard_days", 1, 60, needs=on("refund_guard")),
            number("refund_guard_hours", 0.5, 24, 0.5, digits=1, needs=on("refund_guard")),
            switch("licence_check", hint="licence_check_hint"),
            number("licence_retry_days", 1, 365, needs=on("licence_check")),
        ), advanced=True),
    )),
    Group("boom", "boom_name", "FLAG", (
        Section(items=(
            choice("boom_what", _pairs("boom_what_", self_destruct.WHATS), hint="boom_what_hint"),
            switch("boom_phone", hint="boom_phone_hint"),
            _boom("boom_timer_seconds", 30),
            Field("boom_kinds", MULTI, choices=_pairs("boom_kind_", self_destruct.KINDS)),
            Note(demo_check.boom_note, lambda _s: True),
            switch("boom_excluded", hint="boom_excluded_hint"),
            _boom("boom_minutes", 5),
            _boom("boom_min_free_mb", 256),
            _boom("boom_wave"),
            _boom("boom_wave_pause", 0.5, digits=1),
            _boom("boom_real_pause", 0.5, digits=1, needs=_boom_real),
            _boom("boom_real_max", needs=_boom_real),
            _boom("boom_real_grace", 5, needs=_boom_real),
            switch("boom_low_priority"),
            switch("boom_resume"),
            switch("boom_backup"),
            _boom("boom_beat_seconds", 0.5, digits=1),
            _boom("boom_keep_logs"),
        ), hint="boom_hint"),
    )),
    Group("achievements", "schedule_mode_achievements", "CERTIFICATE", (
        Section("achievements_pacing", (
            number("achievements_max_parallel", 1, STEAM_PARALLEL_LIMIT),
            Note(slot_pool, _pool_full),
            number("achievements_max", 0, 10_000),
            number("achievements_delay_seconds", 0, 86_400, 5, digits=1, when=_manual),
            number("achievements_delay_max_seconds", 0, 86_400, 5, digits=1, when=_manual),
            switch("achievements_natural", when=_manual),
            Note(pacing),
            choice("achievements_order", _ACH_ORDER, hint="hint_ach_order"),
        )),
        Section("perfect_title", (
            switch("perfect_on"),
            Field("perfect_tell", MULTI, "gw_tell", choices=_pairs("perfect_tell_", perfect_games.NOTICES), needs=on("perfect_on")),
            choice("perfect_again", _pairs("perfect_again_", perfect_games.AGAIN), hint="perfect_again_hint", needs=on("perfect_on")),
            number("perfect_wait_days", *perfect_games.LIMITS["perfect_wait_days"][1:], when=lambda s: s.perfect_again == perfect_games.WAIT, needs=on("perfect_on")),
            Part("perfect", ("perfect_look", "perfect_show")),
        ), "perfect_hint"),
        Section("perfect_title", (
            number("perfect_hours", *perfect_games.LIMITS["perfect_hours"][1:], label="gw_hours", needs=on("perfect_on")),
            number("perfect_min", *perfect_games.LIMITS["perfect_min"][1:], needs=on("perfect_on")),
            number("perfect_keep_days", *perfect_games.LIMITS["perfect_keep_days"][1:], hint="perfect_keep_hint"),
            switch("perfect_family", needs=on("perfect_on")),
            switch("perfect_desktop", "ev_desktop", needs=on("perfect_on")),
            switch("perfect_phone", "ev_phone", needs=on("perfect_on")),
        ), advanced=True),
        Section("dlcs_title", (
            switch("dlc_check", hint="dlc_check_hint"),
            switch("dlc_archived", needs=on("dlc_check")),
            switch("dlc_button", needs=on("dlc_check")),
            switch("dlc_prices", needs=on("dlc_check")),
            number("dlc_retry_days", *dlc_sets.LIMITS["dlc_retry_days"], needs=on("dlc_check")),
            number("dlc_click_minutes", *dlc_sets.LIMITS["dlc_click_minutes"], needs=on("dlc_check")),
        )),
        Section("achs_title", (
            switch("achs_on"),
            switch("achs_run", hint="achs_run_hint"),
            number("achs_goal", 0, 100, 5, hint="achs_goal_hint"),
            number("achs_goal_dlc", 0, 100, 5),
            choice("achs_pick", _pairs("achs_pick_", ach_sets.PICKS)),
            choice("achs_sort", _pairs("achs_sort_", ach_sets.SORTS), needs=on("achs_on")),
            choice("achs_show", _pairs("achs_show_", ach_sets.SHOWS), needs=on("achs_on")),
            switch("achs_single", needs=on("achs_on")),
            switch("achs_column"),
            switch("achs_english"),
        ), "achs_hint"),
        Section("pace_group", (
            choice("ach_pace_mode", _pairs("pace_mode_", up.MODES), "pace_mode"),
            Field("ach_pace_friend", TEXT, "pace_friend", clean=str.strip, when=_friend),
            Field("ach_pace_more", TEXT, "pace_more", clean=str.strip, when=_friend,
                  check=lambda x: not up.bad_profiles(x)),
            Part("pace_friend", ("pace_check",)),
            choice("ach_pace_pick", _pairs("pace_pick_", up.PICKS), "pace_pick",
                   when=lambda s: _friend(s) and bool(s.ach_pace_more)),
            choice("ach_pace_take", _pairs("pace_take_", up.TAKES), "pace_take", when=_friend),
            choice("ach_pace_stretch", _pairs("pace_stretch_", up.STRETCHES), "pace_stretch", when=_whole_template),
            _pace("ach_pace_friend_speed", "pace_speed", 0.1, 1000, 0.5,
                  when=lambda s: _whole_template(s) and s.ach_pace_stretch == "speed"),
            choice("ach_pace_missing", _pairs("pace_missing_", up.MISSING), "pace_missing", when=_friend),
            choice("ach_pace_fallback", _pairs("pace_fallback_", up.FALLBACKS), "pace_fallback", when=_friend),
            choice("ach_pace_basis", _pairs("pace_basis_", up.BASES), "pace_basis", when=_pace_on),
            _pace("ach_pace_hours", "pace_hours", 0.5, 2000, 0.5,
                  when=lambda s: _pace_on(s) and s.ach_pace_basis == "game"),
            _pace("ach_pace_minutes", "pace_minutes", 1, 10_000,
                  when=lambda s: _pace_on(s) and s.ach_pace_basis != "game"),
            switch("ach_pace_night", "pace_night", when=_pace_on),
            _pace("ach_pace_night_from", "pp_quiet_from", 0, 23, when=_night),
            _pace("ach_pace_night_to", "pp_quiet_to", 0, 23, when=_night),
            Note(pace),
        ), "pace_intro"),
        Section("ach_count_label", (
            switch("ach_count_library"),
            switch("ach_count_steam"),
            Part("ach_count", ("ach_count_explain_btn",)),
        ), "ach_count_hint"),
        Section("ar_btn", (
            switch("ach_table_on"),
            switch("ach_table_games", when=on("ach_table_on")),
            switch("ach_table_have", when=on("ach_table_on")),
            switch("ach_table_gone", when=on("ach_table_on")),
            switch("ach_table_only_games", when=on("ach_table_on")),
        ), "ach_table_hint"),
        Section("pace_group", (
            _pace("ach_pace_first_delay_minutes", "pace_first_delay", 0, 1440, needs=_pace_on),
            _pace("ach_pace_even_share", "pace_even_share", 0, 100, 5, needs=_pace_on),
            _pace("ach_pace_jitter", "pace_jitter", 0, 90, 5, needs=_pace_on),
            _pace("ach_pace_min_gap_seconds", "pace_min_gap", 1, 86_400, 5, needs=_pace_on),
            _pace("ach_pace_max_gap_minutes", "pace_max_gap", 0, 43_200, 15, needs=_pace_on),
            _pace("ach_pace_night_spread", "pace_night_spread", 0, 600, 5, needs=_night),
            _pace("ach_pace_min_cover", "pace_min_cover", 0, 100, 5, needs=_friend),
            _pace("ach_pace_max_bulk", "pace_max_bulk", 5, 100, 5, needs=_friend),
        ), advanced=True),
        Section("xt_section_fast", (
            choice("ach_fast_sort", _pairs("xt_sort_", ax.SORTS), "xt_sort"),
            _extra("ach_fast_max_open", "xt_max_open"),
            _extra("ach_fast_min_rate", "xt_min_rate", 0.5),
            _extra("ach_fast_min_progress", "xt_min_progress", 5),
            switch("ach_fast_only_started", "xt_only_started"),
            switch("ach_fast_hide_excluded", "xt_hide_excluded"),
            switch("ach_fast_hide_limited", "xt_hide_limited"),
            switch("ach_fast_free_games", "xt_free_games"),
        )),
        Section("xt_section_guide", (
            choice("ach_guide_site", tuple((v, "xt_site_" + v) for v in ax.GUIDE_SITES), "xt_guide_site"),
            Field("ach_guide_custom", TEXT, "xt_guide_custom", hint="xt_guide_custom_hint", clean=str.strip,
                  check=lambda x: not x.strip() or ax.custom_ok(x), when=lambda s: s.ach_guide_site == "custom"),
            Field("ach_guide_words", TEXT, "xt_guide_words", clean=str.strip),
            switch("ach_guide_quotes", "xt_guide_quotes"),
            choice("ach_guide_order", _pairs("xt_order_", ax.GUIDE_ORDERS), "xt_guide_order",
                   when=lambda s: s.ach_guide_site == "steam"),
        )),
        Section("xt_section_chart", (
            choice("ach_chart_span", tuple((v, f"xt_span_{v}") for v in ax.SPANS), "xt_span"),
            choice("ach_chart_group", _pairs("xt_group_", ax.GROUPS), "xt_group"),
            choice("ach_chart_source", _pairs("xt_source_", ax.SOURCES), "xt_source"),
            switch("ach_chart_log", "xt_log"),
            switch("ach_chart_total", "xt_total"),
        )),
        Section("xt_section_fast", (
            switch("ach_fast_relative", "xt_relative"),
            _extra("ach_fast_overlap", "xt_overlap", 5),
            _extra("ach_fast_rarity", "xt_rarity", 0.1),
            _extra("ach_scan_parallel", "xt_parallel"),
            _extra("ach_scan_delay_ms", "xt_delay", 50),
        ), advanced=True),
    )),
    Group("rank", "rk_title", "MARKET", (
        Section(items=(
            switch("rank_card"),
            switch("rank_cards_first", needs=on("rank_card")),
            choice("rank_view", _pairs("rank_view_", rh.VIEWS)),
            switch("rank_table"),
            switch("rank_titles"),
            _rank("rank_decimals", hint="rk_decimals_hint"),
            switch("rank_split", needs=_many_decimals),
            _rank("rank_live_rate", needs=lambda s: _many_decimals(s) and s.rank_split),
            choice("rank_days", _pairs("rank_days_", rh.DAYS)),
            choice("rank_goal_mode", _pairs("rank_goal_mode_", rh.GOAL_MODES)),
            _rank("rank_step_hours", 500, needs=_steps),
            _rank("rank_step_rows", needs=_steps),
            Field("rank_goals", TEXT, hint="rk_goals_hint", clean=str.strip, check=rh.goals_ok),
            _rank("rank_far_goal", 1000, hint="rk_far_hint"),
            choice("rank_stripes", _pairs("rank_stripes_", rh.STRIPES)),
            choice("rank_clock", _pairs("rank_clock_", rh.CLOCKS)),
            choice("rank_pace", _pairs("rank_pace_", rh.PACES)),
        )),
        Section("rk_section_ladder", (
            switch("rank_ladder"),
            Field("ladder_key", SECRET, hint="rk_key_hint", clean=str.strip, needs=on("rank_ladder")),
            Part("rank_key", ("rk_key_btn",)),
            choice("rank_ladder_area", _pairs("rank_ladder_area_", rh.AREAS), needs=on("rank_ladder")),
            _rank("rank_ladder_minutes", 5, hint="rk_minutes_hint", needs=on("rank_ladder")),
            switch("rank_ladder_patron", hint="rk_patron_hint", needs=on("rank_ladder")),
            switch("rank_ladder_refresh", hint="rk_refresh_hint", needs=lambda s: s.rank_ladder and not s.rank_ladder_patron),
            _rank("rank_ladder_refresh_hours", hint="rk_refresh_hours_hint", needs=lambda s: s.rank_ladder and rh.may_refresh(rh.options_from(s))),
            switch("rank_places", needs=on("rank_ladder")),
            _rank("rank_place_rows", needs=_places),
            _rank("rank_place_step", hint="rk_place_step_hint", needs=_places),
            choice("rank_place_since", _pairs("rank_place_since_", rank_places.SINCE), needs=on("rank_ladder")),
        ), "rk_ladder_hint"),
        Section("pty_section", (
            switch("party_on"),
            Part("milestones", ("pty_window",)),
            Field("party_goals", TEXT, hint="party_goals_hint", clean=str.strip, check=rh.goals_ok,
                  needs=lambda s: s.party_on and s.party_source != "countdown"),
            choice("party_show", _pairs("party_show_", milestones.SHOWS), needs=on("party_on")),
            switch("party_phone", needs=on("party_on")),
            switch("party_animate"),
            switch("party_humor"),
        )),
        Section("pty_section_pic", (
            choice("party_pic_form", _pairs("party_pic_form_", milestones.FORMS)),
            choice("party_pic_look", _pairs("party_pic_look_", milestones.LOOKS)),
            Field("party_pic_name", TEXT, hint="party_pic_name_hint", clean=lambda text: " ".join(text.split())[:milestones.NAME_MAX]),
            switch("party_pic_date"),
            switch("party_pic_days"),
            switch("party_pic_games"),
        )),
        Section(advanced=True, items=(
            _rank("rank_window_days", needs=_measured),
            _rank("rank_min_hours", needs=lambda s: s.rank_pace == "auto"),
            switch("rank_count_free"),
            switch("rank_count_apps"),
            switch("rank_count_tools"),
            switch("rank_count_family"),
            switch("rank_paid_unsold"),
            _rank("rank_ladder_rows", needs=on("rank_ladder")),
            choice("party_source", _pairs("party_source_", milestones.SOURCES), needs=on("party_on")),
            choice("party_view", _pairs("rank_view_", rh.VIEWS), needs=on("party_on")),
            number("party_late_days", *milestones.LIMITS["party_late_days"], hint="party_late_hint", needs=on("party_on")),
            switch("party_wait_play", needs=on("party_on")),
            switch("party_quiet", needs=on("party_on")),
            *(number(f"party_quiet_{side}", 0, 23, label=f"pp_quiet_{side}", when=on("party_quiet"), needs=on("party_on"))
              for side in ("from", "to")),
        )),
    )),
    Group("library", "group_library", "LIBRARY", (
        Section(items=(
            Field("extra_appids", IDS, hint="hint_extra_appids", clean=cfg.parse_excluded),
            Part("done_lists", ("reset",)),
        )),
        Section("hide_title", (
            Part("hidden", ("hide_title", "hide_back_all")),
            Field("hide_places", MULTI, choices=_pairs("hide_place_", hidden_games.PLACES)),
            switch("hide_running"),
            switch("hide_alone"),
            switch("hide_sums"),
            switch("hide_note"),
        ), hint="hide_hint"),
        Section(items=(
            Field("steam_path", TEXT, hint="hint_steam_path", clean=str.strip),
            choice("steam_library", _pairs("steam_library_", ("steamclient", "game")), hint="hint_steam_library"),
        ), advanced=True),
    )),
    Group("rgb", "rgb_title", "HIGHTLIGHT", (
        Section(items=(
            switch("rgb_sync"),
            Part("rgb", ("rgb_search", "rgb_devices")),
            choice("rgb_effect", _RGB_EFFECTS, needs=on("rgb_sync")),
            choice("rgb_colors", _RGB_COLORS, needs=on("rgb_sync")),
            choice("rgb_when", _pairs("rgb_when_", rgb_sync.WHEN), needs=on("rgb_sync")),
            number("rgb_brightness", *rgb_sync.LIMITS["rgb_brightness"][1:], 5, needs=on("rgb_sync")),
        ), hint="rgb_hint"),
        Section(items=(
            choice("rgb_source", _pairs("rgb_source_", rgb_sync.SOURCES), hint="rgb_source_hint"),
            choice("rgb_spread", _pairs("rgb_spread_", rgb_sync.SPREADS)),
            number("rgb_seconds", *rgb_sync.LIMITS["rgb_seconds"][1:]),
            switch("rgb_reverse"),
            number("rgb_fps", *rgb_sync.LIMITS["rgb_fps"][1:], 5),
            switch("rgb_restore"),
            Field("rgb_host", TEXT, needs=lambda s: s.rgb_source != "windows"),
            number("rgb_port", *rgb_sync.LIMITS["rgb_port"][1:], needs=lambda s: s.rgb_source != "windows"),
        ), advanced=True),
    )),
    Group("program", "set_general", "APPLICATION", (
        Section(items=(
            choice("close_action", _pairs("close_action_", cfg.CLOSE_ACTIONS), "close_action_label",
                   hint="close_action_hint", hint_now=_close_hint),
            switch("minimize_to_tray"),
            switch("remember_window"),
            switch("tray_always", hint="tray_always_hint"),
            Part("tray_icon", ("tray_taskbar_btn",)),
            switch("tray_keep_shown", hint="tray_keep_shown_hint", needs=lambda s: sys.platform == "win32"),
        )),
        Section(items=(
            choice("setup_show", _pairs("setup_show_", setup_guide.SHOWS), hint="setup_show_hint"),
            Part("setup_guide", ("sg_again",)),
            Part("risk", ("risk_title", "risk_licences")),
        )),
        Section("autostart", (
            Part("autostart", ("autostart",)),
            switch("autostart_resume"),
            switch("autostart_minimized"),
            number("autostart_delay", 0, 900, 15, "qt_autostart_delay"),
        ), "autostart_hint"),
        Section("ls_title", (
            choice("list_start_tab", _pairs("ls_tab_", list_start.TABS), hint="ls_hint"),
        )),
        Section("ls_title", (
            choice("list_start_when", _pairs("ls_when_", list_start.WHENS)),
            *(choice(f"list_start_{view}", tuple((tab, "ls_tab_" + tab if tab else "ls_like") for tab in tabs), "view_" + view)
              for view, tabs in list_start.VIEW_TABS.items()),
        ), advanced=True),
        Section("sto_title", (
            choice("start_order", _pairs("sto_", start_order.MODES), "sto_title", "sto_hint"),
            choice("start_pages", _pairs("stp_", start_order.PAGES), "stp_title", "stp_hint"),
        )),
        Section(items=tuple(
            number(key, *start_order.LIMITS[key][:2], 1, "sto_" + key.split("_")[1],
                   needs=lambda s: s.start_order == start_order.STAGED)
            for key in ("start_wait_seconds", "start_pause_seconds", "start_limit_seconds")) + (
            number("start_pages_seconds", *start_order.LIMITS["start_pages_seconds"][:2], 1, "stp_seconds",
                   needs=lambda s: s.start_pages == start_order.PAGES_QUIET),), advanced=True),
        Section("stopall_btn", (
            choice("stop_all_buttons", _pairs("stopall_buttons_", stop_all.BUTTONS), "stopall_buttons"),
            choice("stop_all_hold", _pairs("stopall_hold_", stop_all.HOLDS), "stopall_hold"),
            number("stop_all_hold_minutes", *stop_all.LIMITS["stop_all_hold_minutes"], 5, "stopall_hold_time",
                   when=lambda s: s.stop_all_hold == "minutes"),
        ), "stopall_hint"),
        Section("stopall_btn", (
            choice("stop_all_ask", _pairs("stopall_when_", stop_all.ASKS), "stopall_ask_label"),
            Field("stop_all_parts", MULTI, "stopall_parts", choices=_pairs("stopall_part_", stop_all.PARTS)),
            choice("stop_quit_ask", _pairs("stopall_when_", stop_all.ASKS), "stopall_quit_ask_label"),
            number("stop_quit_wait_seconds", *stop_all.LIMITS["stop_quit_wait_seconds"], 5, "stopall_wait"),
            switch("stop_quit_resume", "stopall_quit_resume"),
            switch("stop_quit_server", "stopall_quit_server"),
        ), advanced=True),
        Section("cleanup_steam_leftovers", (
            switch("cleanup_steam_leftovers"),
            Part("steam_tools", ("cleanup_now_btn", "restart_steam_btn", "storage_win_open", "coll_open")),
        ), "steam_installed_hint", advanced=True),
        Section(items=(number("test_appid", 1, 2_000_000_000, hint="hint_test_appid"),), advanced=True),
    )),
    Group("review", "rv_button", "CALENDAR", (
        Section(items=(
            number("review_top", *idle_review.TOP_LIMITS, label="rv_set_top"),
            switch("review_names", "rv_set_names"),
            switch("review_humor", "rv_set_humor"),
            switch("review_remind", "rv_set_remind"),
            switch("review_steam", "rv_set_steam", hint="rv_set_steam_hint"),
        ), hint="rv_set_hint"),
        Section(items=(
            switch("review_ach_runs", "rv_set_ach"),
            switch("review_animate", "rv_set_animate"),
            switch("review_steam_compare", "rv_set_steam_compare", when=lambda s: s.review_steam),
            switch("review_steam_months", "rv_rp_months", when=lambda s: s.review_steam),
            number("review_steam_top", *idle_review.STEAM_TOP_LIMITS, label="rv_rp_top", when=lambda s: s.review_steam),
            choice("review_steam_open", _pairs("rv_set_steam_open_", steam_replay.OPEN), "rv_set_steam_open",
                   when=lambda s: s.review_steam),
        ), advanced=True),
    )),
    Group("updates", "set_updates", "UPDATE", (
        Section(items=(
            choice("update_mode", _pairs("update_mode_", update_auto.MODES), hint="update_mode_hint"),
            switch("check_updates", "check_updates_only", when=lambda s: s.update_mode == update_auto.OFF),
            Part("update_permission", ("upd_perm_title", "upd_perm_hint")),
            switch("update_check_start", needs=_fits("update_check_start")),
            choice("update_check_plan", _pairs("update_check_plan_", update_watch.PLANS), hint="update_check_plan_hint",
                   needs=_fits("update_check_plan")),
            number("update_check_every", *updater.LIMITS["update_check_every"], when=_fits("update_check_every")),
            choice("update_check_unit", _pairs("update_check_unit_", update_watch.UNITS), hint="update_check_unit_hint",
                   when=_fits("update_check_unit")),
            choice("update_unfinished", _pairs("update_unfinished_", updater.UNFINISHED)),
            switch("setup_live_update", hint="setup_live_hint"),
            Part("update_check", ("check_updates_now_btn", "upd_log_btn")),
            choice("qt_update_note", _pairs("qt_update_note_", ("system", "window", "both")), hint="qt_update_note_hint"),
        )),
        Section(items=(
            switch("qt_title_update"),
            choice("qt_title_click", _pairs("qt_title_click_", ("now", "window")), needs=on("qt_title_update")),
            switch("qt_title_log"),
            switch("qt_update_card", hint="qt_update_card_hint"),
        ), advanced=True),
        Section("update_mode_auto", (
            choice("update_install_when", _pairs("update_install_when_", update_auto.WHEN), needs=_fits("update_install_when")),
            _auto_number("update_quiet_minutes"),
            switch("update_hours_on", needs=_fits("update_hours_on")),
            _auto_number("update_hours_from"),
            _auto_number("update_hours_to"),
            _auto_number("update_countdown_seconds", 5),
            _auto_number("update_later_hours"),
            _auto_number("update_min_age_hours"),
            _auto_number("update_min_gap_hours"),
            switch("update_tell_after", needs=_fits("update_tell_after")),
        ), advanced=True),
        Section(items=(
            number("update_push_rest_hours", *updater.LIMITS["update_push_rest_hours"], when=_fits("update_push_rest_hours")),
            number("update_push_spread_seconds", *updater.LIMITS["update_push_spread_seconds"], step=5,
                   when=_fits("update_push_spread_seconds")),
            number("update_pending_minutes", *updater.LIMITS["update_pending_minutes"], step=5),
            number("setup_live_wait_minutes", *setup_live.WAIT_RANGE, needs=on("setup_live_update")),
            choice("update_log_language", _LOG_LANGUAGES),
            switch("update_log_others"),
            switch("update_log_tests"),
            choice("update_back_updates", _pairs("update_back_updates_", updater.CHOICES["update_back_updates"])),
            switch("update_back_backup"),
            number("update_back_keep", *updater.LIMITS["update_back_keep"], needs=on("update_back_backup")),
        ), advanced=True),
    )),
    Group("schedule", "schedule_group", "CALENDAR", (
        Section(items=(
            switch("schedule_enabled", "schedule_enable"),
            Part("schedule", ("schedule_rules", "schedule_add", "schedule_presets", "schedule_per_mode")),
        ), hint="schedule_intro"),
        Section(items=(switch("schedule_log"), switch("schedule_apply_parallel")), hint="schedule_rules_hint",
                advanced=True),
    )),
    Group("family", "fam_title", "PEOPLE", (
        Section(items=(
            switch("family_enabled", "fam_enabled"),
            Part("family", ("fam_refresh", "fam_not_shared")),
        )),
        Section("fam_section_show", (
            switch("include_family", "include_family", needs=on("family_enabled")),
            switch("family_show_all", "fam_show_all", needs=on("family_enabled")),
            switch("family_owner_column", "fam_owner_column", needs=on("family_enabled")),
        )),
        Section("fam_section_run", (
            switch("family_idle", "fam_idle", "fam_idle_hint", needs=on("family_enabled")),
            switch("family_achievements", "fam_achievements", "fam_achievements_hint", needs=on("family_enabled")),
            _family("family_quiet_days", "fam_quiet", "fam_quiet_hint"),
            _family("family_max_parallel", "fam_max_parallel"),
        )),
        Section(advanced=True, items=(
            _family("family_min_copies", "fam_min_copies"),
            Field("family_skip_members", WORDS, "fam_skip_members", "fam_skip_members_hint", needs=on("family_enabled"),
                  clean=other_device.parse_names),
            _family("family_guard_own_days", "fam_guard_own"),
            switch("family_playtime", "fam_playtime", needs=on("family_enabled")),
        )),
    ), hint="fam_hint"),
    Group("other_device", "od_title", "GAME", (
        Section(items=(
            switch("other_device_enabled", "od_enable"),
            choice("other_device_action", _pairs("od_action_", other_device.ACTIONS), "od_action",
                   needs=on("other_device_enabled")),
            Part("other_device", ("od_test",)),
        ), hint="od_hint"),
        Section(items=(
            switch("other_device_devices", "od_devices"),
            switch("other_device_profile", "od_profile"),
            switch("other_device_nonsteam", "od_nonsteam"),
            Field("other_device_modes", MULTI, "od_modes", choices=_pairs("schedule_mode_", other_device.MODES)),
            number("other_device_check_seconds", other_device.CHECK_MIN, other_device.CHECK_MAX, 10,
                   "od_check_seconds"),
            number("other_device_resume_minutes", 0, 240, 1, "od_resume_minutes"),
            number("other_device_error_minutes", 0, 1440, 1, "od_error_minutes"),
            Field("other_device_skip_devices", WORDS, "od_skip_devices", "od_skip_hint",
                  clean=lambda x: [w.strip() for w in x.split(",") if w.strip()]),
        ), advanced=True),
    )),
    Group("cards", "cards_open", "TILES", (
        Section(items=(
            choice("cards_mode", _pairs("cards_mode_", card_farming.MODES)),
            choice("cards_order", _pairs("cards_order_", card_farming.ORDERS)),
            choice("cards_tell", _pairs("cards_tell_", card_farming.TELL)),
            switch("cards_hold_others", hint="cards_hold_note"),
        ), hint="cards_hint"),
        Section("cw_title", items=(
            switch("cw_on"),
            choice("cw_do", _pairs("cw_do_", card_watch.DO), needs=on("cw_on")),
            choice("cw_which", _pairs("cw_which_", card_watch.WHICH), needs=on("cw_on")),
            Part("card_watch", ("gw_look",)),
        ), hint="cw_hint"),
        Section("cw_title", items=(
            number("cw_hours", *card_watch.LIMITS["cw_hours"][1:], needs=on("cw_on")),
            number("cw_min", *card_watch.LIMITS["cw_min"][1:], needs=_watch_starts),
            choice("cw_busy", _pairs("cw_busy_", card_watch.BUSY), needs=_watch_starts),
            switch("cw_only", needs=lambda s: _watch_starts(s) and s.cw_which == card_watch.NEW),
            switch("cw_refund", hint="cw_refund_hint", needs=_watch_starts),
            switch("cw_desktop", "ev_desktop", needs=on("cw_on")),
            switch("cw_phone", "ev_phone", needs=on("cw_on")),
        ), advanced=True),
        Section(items=(
            number("cards_sweep_hours", 0, card_farming.WARMUP_MAX_HOURS, 0.5, digits=1, needs=lambda s: s.cards_mode == card_farming.SWEEP),
            number("cards_quick_minutes", 0, card_farming.QUICK_MAX),
            number("cards_check_minutes", card_farming.MIN_CHECK_MINUTES, card_farming.MAX_CHECK_MINUTES, 5),
            number("cards_skip_hours", 0, card_farming.SKIP_MAX_HOURS, 0.5, digits=1),
            number("cards_parallel", 1, card_farming.MAX_GAMES, needs=lambda s: s.cards_mode == card_farming.OWN),
            number("cards_warmup_hours", 0, card_farming.WARMUP_MAX_HOURS, 0.5, digits=1, needs=lambda s: s.cards_mode == card_farming.OWN),
            number("cards_warmup_parallel", 1, card_farming.MAX_GAMES, needs=lambda s: s.cards_mode == card_farming.OWN),
        ), advanced=True),
    )),
    Group("free", "free_group_pipeline", "SHOPPING_CART", (
        Section(items=(
            switch("pipeline_loop", "free_step_loop"),
            number("free_batch_size", 0, STEAM_FREE_HOURLY_LIMIT, 5),
            number("free_window_limit", 0, cfg.FREE_WINDOW_LIMIT_MAX, hint="free_window_hint"),
            number("free_window_minutes", 1, 1440, 5, needs=on("free_window_limit")),
            choice("free_random_checks", (*((n, f"={n}") for n in (1, 2, 3, 5, 10)), (0, "free_random_until")),
                   hint="free_random_checks_hint"),
        )),
        Section(items=(
            number("free_cooldown_minutes", 1, 1440, 5),
            number("free_request_delay", 0.5, 60, 0.5, digits=1),
        ), advanced=True),
    )),
    Group("remote", "remote_group", "PHONE", (
        Section("rl_sec_on", items=(
            switch("remote_enabled", "remote_enable"),
        ), hint="rl_intro"),
        Section("rl_sec_where", items=(
            Part("relay", ("rl_reach_home", "rl_reach_home_hint", "rl_reach_road", "rl_reach_road_hint", "rl_hint", "rl_steps",
                           "rl_signup", "rl_token_page", "rl_token", "rl_set_up")),
        )),
        Section("rl_sec_pair", items=(
            Part("remote", ("rl_pair_new", "rl_pair_copy", "rl_pair_end", "rl_home_steps", "rl_pair_hint")),
        )),
        Section("ph_paired", items=(
            Part("phones", ("ph_rename", "ph_remove", "ph_shared", "ph_role_read", "ph_role_control", "ph_role_admin")),
            switch("remote_sync_phones", "ph_sync", "ph_sync_hint", needs=lambda s: s.remote_enabled and s.chat_on),
        ), hint="ph_hint"),
        Section("rl_sec_rights", items=(
            choice("remote_new_role", _pairs("ph_role_", ("read", "control")), "ph_new_role"),
            switch("remote_control_login", "ph_control_login"),
            switch("remote_control_settings", "ph_control_settings", "ph_control_settings_hint"),
            switch("remote_read_log", "ph_read_log"),
            choice("remote_friends", _pairs("ph_friends_", phones.FRIENDS), "ph_friends", "ph_friends_hint"),
            choice("remote_friend_achievements", (("same", "ph_fa_same"), *_pairs("ph_friends_", phones.FRIENDS)), "ph_fa", "ph_fa_hint"),
            choice("remote_night", (("same", "ph_fa_same"), *_pairs("ph_friends_", phones.FRIENDS)), "ph_night", "ph_night_hint"),
            choice("remote_wishes", _pairs("ph_friends_", phones.FRIENDS), "ph_wishes", "ph_wishes_hint"),
            choice("remote_saves", _pairs("ph_friends_", phones.FRIENDS), "ph_saves", "ph_saves_hint"),
            choice("remote_level", _pairs("ph_friends_", phones.FRIENDS), "ph_level", "ph_level_hint"),
            choice("remote_shots", _pairs("ph_friends_", phones.FRIENDS), "ph_shots", "ph_shots_hint"),
            choice("remote_shot_pics", _pairs("ph_friends_", phones.FRIENDS), "ph_shot_pics", "ph_shot_pics_hint", needs=lambda s: s.remote_shots != "off"),
            choice("remote_room", _pairs("ph_friends_", phones.FRIENDS), "ph_room", "ph_room_hint"),
            choice("remote_diary", _pairs("ph_friends_", phones.FRIENDS), "ph_diary", "ph_diary_hint"),
            choice("remote_trophies", _pairs("ph_friends_", phones.FRIENDS), "ph_trophies", "ph_trophies_hint"),
            choice("remote_pile", _pairs("ph_friends_", phones.FRIENDS), "ph_pile", "ph_pile_hint"),
            choice("remote_downloads", _pairs("ph_friends_", phones.FRIENDS), "ph_downloads", "ph_downloads_hint"),
            choice("remote_gone", _pairs("ph_friends_", phones.FRIENDS), "ph_gone", "ph_gone_hint"),
            choice("remote_addons", _pairs("ph_friends_", phones.FRIENDS), "ph_addons", "ph_addons_hint"),
            choice("remote_launch", _pairs("ph_friends_", phones.FRIENDS), "ph_launch", "ph_launch_hint"),
            choice("remote_players", _pairs("ph_friends_", phones.FRIENDS), "ph_players", "ph_players_hint"),
            choice("remote_cloud", _pairs("ph_friends_", phones.FRIENDS), "ph_cloud", "ph_cloud_hint"),
            choice("remote_mods", _pairs("ph_friends_", phones.FRIENDS), "ph_mods", "ph_mods_hint"),
            choice("remote_jotter", _pairs("ph_friends_", phones.FRIENDS), "ph_jotter", "ph_jotter_hint"),
            choice("remote_shops", _pairs("ph_friends_", phones.FRIENDS), "ph_shops", "ph_shops_hint"),
            choice("remote_companions", _pairs("ph_friends_", phones.FRIENDS), "ph_companions", "ph_companions_hint"),
            choice("remote_steam_check", _pairs("ph_friends_", phones.FRIENDS), "ph_check", "ph_check_hint"),
            choice("remote_paid", _pairs("ph_friends_", phones.FRIENDS), "ph_paid", "ph_paid_hint"),
            switch("remote_phone_note", "ph_note"),
            number("remote_away_days", 0, phones.AWAY_MAX, 10, "ph_away"),
            switch("remote_patch_show", "ph_patch_show"),
            number("remote_patch_days", 0, phones.AWAY_MAX, 10, "ph_patch_days", needs=on("remote_patch_show")),
        ), advanced=True),
        Section("rl_sec_road", items=(
            Part("relay_tools", ("rl_test", "rl_remove")),
            switch("remote_relay_actions", "rl_actions", needs=on("remote_relay")),
            switch("remote_relay_login", "rl_login", needs=on("remote_relay")),
            switch("remote_relay_log", "rl_log", needs=on("remote_relay")),
            switch("remote_relay_admin", "ph_relay_admin", needs=on("remote_relay")),
            switch("remote_relay_pair", "rl_pair_allow", needs=on("remote_relay")),
            number("remote_invite_minutes", 1, 1440, 5, "rl_pair_minutes", needs=on("remote_relay_pair")),
            number("remote_invite_phones", 1, phones.MAX_PHONES, 1, "rl_pair_phones", needs=on("remote_relay_pair")),
            Field("remote_relay_url", TEXT, "rl_url", clean=remote_relay.clean_url, needs=lambda s: bool(s.remote_relay_key),
                  check=lambda x: bool(remote_relay.clean_url(x))),
        ), advanced=True),
        Section("rl_sec_code", items=(
            Part("remote_code", ("remote_code", "remote_new_code", "remote_otp_password", "rl_addr_title", "remote_fp")),
            number("remote_port", 1024, 65_535),
            switch("remote_tls", hint="remote_tls_hint"),
            choice("remote_cert_renew", _pairs("remote_renew_", ("never", "start", "interval")), "remote_renew",
                   needs=on("remote_tls")),
            number("remote_cert_every", 1, 999, 1, "remote_renew_interval",
                   when=lambda s: s.remote_cert_renew == "interval", needs=on("remote_tls")),
            choice("remote_cert_unit", _pairs("remote_unit_", ("days", "weeks")), "remote_renew_interval",
                   when=lambda s: s.remote_cert_renew == "interval", needs=on("remote_tls")),
        ), advanced=True),
        Section("rl_ts_title", items=(
            Part("tailscale", ("rl_ts_title", "rl_ts_hint", "rl_ts_test")),
        ), advanced=True),
    )),
    Group("chat", "ch_title", "CHAT", (
        Section(items=(
            switch("chat_on"),
            choice("chat_note", _pairs("chat_note_", chat_options.NOTES), needs=on("chat_on")),
            switch("chat_sound", needs=on("chat_on")),
            switch("chat_secret", needs=on("chat_on")),
            _chat_choice("chat_burn", "ch_burn_"),
            Part("chat", ("ch_safe", "ch_wipe")),
        )),
        Section(advanced=True, items=(
            switch("chat_enter", needs=on("chat_on")),
            switch("chat_receipts", needs=on("chat_on")),
            switch("chat_between", needs=on("chat_on")),
            switch("chat_read_only", needs=on("chat_on")),
            switch("chat_road", needs=on("chat_on")),
            _chat_choice("chat_keep_days", "ch_day_"),
            _chat_choice("chat_days", "ch_day_"),
            _chat_choice("chat_key_days", "ch_day_"),
        )),
    ), hint="ch_hint"),
    Group("same", "ch_sync", "UPDATE", (
        Section(items=(
            Part("chat_sync", ("ch_sync", "ch_sync_invite", "ch_sync_more_yes")),
        )),
        Section(items=(
            Field("chat_sync_more", MULTI, needs=on("chat_on"), choices=tuple(chat_options.MORE.items())),
            Field("chat_sync_what", MULTI, needs=on("chat_on"), choices=(*chat_options.SHARED.items(), (chat_options.GROUPS, "ch_sync_groups"))),
        )),
    )),
    Group("push", "pp_title", "MESSAGE", (
        Section("pp_own_title", items=(Part("push_own", ("pp_test",)),), hint="pp_own_hint"),
        Section("nb_title", items=(
            choice("nb_way", _pairs("nb_way_", note_bundle.WAYS)),
            Field("nb_kinds", MULTI, choices=(("free", "pp_tell_free"), ("game", "pp_tell_game"), ("other", "nb_kind_other")),
                  needs=_combined),
            *(number(f"nb_{key}", *note_bundle.LIMITS[f"nb_{key}"][1:], step,
                     when=lambda s, way=way: s.nb_way == way)
              for key, step, way in (("quiet_minutes", 1, note_bundle.CALM), ("max_minutes", 5, note_bundle.CALM),
                                     ("every_minutes", 5, note_bundle.EVERY), ("hour", 1, note_bundle.DAILY))),
            number("nb_names", *note_bundle.LIMITS["nb_names"][1:]),
        ), hint="nb_hint"),
        Section("nb_ver_title", items=(
            choice("nb_ver_way", tuple((way, "nb_ver_way_pace" if way == note_bundle.PACE else f"nb_way_{way}") for way in note_bundle.VERSION_WAYS), label="nb_way"),
            *(number(key, *note_bundle.LIMITS[key][1:], label=label, when=lambda s, way=way: s.nb_ver_way == way)
              for key, label, way in (("nb_ver_hours", "", note_bundle.PACE), ("nb_ver_hour", "nb_hour", note_bundle.DAILY))),
        ), hint="nb_ver_hint"),
        Section("pp_other_title", items=(
            switch("push_enabled", "pp_enable"),
            Part("push", ("pp_steps", "pp_topic", "pp_copy", "pp_new", "pp_test")),
            Field("push_tell", MULTI, "pp_tell", choices=_pairs("pp_tell_", phone_push.TELL), needs=on("push_enabled")),
        ), hint="pp_hint", advanced=True),
        Section(items=(
            number("push_offline_minutes", *phone_push.LIMITS["push_offline_minutes"][1:], 10, "pp_offline_minutes",
                   needs=_push_alarm),
            switch("push_offline_running", "pp_offline_running", needs=_push_alarm),
            number("push_collect_minutes", *phone_push.LIMITS["push_collect_minutes"][1:], 1, "pp_collect",
                   needs=on("push_enabled")),
            number("push_priority", *phone_push.LIMITS["push_priority"][1:], 1, "pp_priority", needs=on("push_enabled")),
            switch("push_quiet", "pp_quiet", needs=on("push_enabled")),
            *(number(key, 0, 23, 1, key.replace("push_", "pp_"), when=on("push_quiet"), needs=on("push_enabled"))
              for key in ("push_quiet_from", "push_quiet_to")),
            switch("push_alarm_loud", "pp_alarm_loud", when=on("push_quiet"), needs=_push_alarm),
            switch("push_names", "pp_names", needs=on("push_enabled")),
            switch("push_pc_name", "pp_pc_name", needs=on("push_enabled")),
            number("push_day_max", *phone_push.LIMITS["push_day_max"][1:], 10, "pp_day_max", needs=on("push_enabled")),
            switch("push_click", "pp_click", needs=on("push_enabled")),
            Field("push_topic", TEXT, "pp_topic", clean=str.strip,
                  check=lambda x: not x.strip() or phone_push.valid_topic(x)),
            Field("push_server", TEXT, "pp_server", clean=phone_push.clean_server,
                  check=lambda x: bool(phone_push.clean_server(x))),
            Field("push_token", SECRET, "pp_token", hint="pp_token_hint", clean=str.strip),
        ), advanced=True),
    )),
    Group("outlets", "out_title", "SEND", (
        Section(items=(
            switch("out_quiet", "pp_quiet", needs=_outlet_on),
            *(number(key, 0, 23, 1, key.replace("out_", "pp_"), when=on("out_quiet"), needs=_outlet_on)
              for key in ("out_quiet_from", "out_quiet_to")),
        ), hint="out_hint"),
        _outlet("discord", (
            Field("out_discord_url", SECRET, "out_discord_url", clean=outlets.clean_discord, check=_empty_or(outlets.clean_discord)),
        ), (switch("out_discord_card", "out_discord_card", needs=on("out_discord_on")),)),
        _outlet("telegram", (
            Field("out_telegram_token", SECRET, "out_telegram_token", clean=outlets.clean_bot, check=_empty_or(outlets.clean_bot)),
            Field("out_telegram_chat", SECRET, "out_telegram_chat", clean=outlets.clean_chat, check=_empty_or(outlets.clean_chat)),
        ), (number("out_telegram_topic", *outlets.LIMITS["out_telegram_topic"][1:], 1, "out_telegram_topic",
                   needs=on("out_telegram_on")),)),
        _outlet("home", (
            choice("out_home_way", _pairs("out_home_way_", outlets.HOME_WAYS), "out_home_way"),
            Field("out_home_url", TEXT, "out_home_url", clean=outlets.clean_home, check=_empty_or(outlets.clean_home)),
            Field("out_home_token", SECRET, "out_home_token", clean=outlets.clean_token, check=_empty_or(outlets.clean_token),
                  when=lambda s: s.out_home_way != "webhook"),
            Field("out_home_service", TEXT, "out_home_service", clean=outlets.clean_service, check=_empty_or(outlets.clean_service),
                  when=lambda s: s.out_home_way == "notify"),
            Field("out_home_hook", SECRET, "out_home_hook", clean=outlets.clean_hook, check=_empty_or(outlets.clean_hook),
                  when=lambda s: s.out_home_way == "webhook"),
        ), (number("out_home_alive", *outlets.LIMITS["out_home_alive"][1:], 1, "out_alive", needs=on("out_home_on"),
                   when=lambda s: s.out_home_way in ("event", "webhook")),)),
        _outlet("web", (
            choice("out_web_form", _pairs("out_web_form_", outlets.WEB_FORMS), "out_web_form"),
            Field("out_web_url", SECRET, "out_web_url", clean=outlets.clean_web, check=_empty_or(outlets.clean_web)),
            Field("out_web_token", SECRET, "out_web_token", clean=outlets.clean_token, check=_empty_or(outlets.clean_token)),
        ), (number("out_web_alive", *outlets.LIMITS["out_web_alive"][1:], 1, "out_alive", needs=on("out_web_on"),
                   when=lambda s: s.out_web_form == "json"),)),
        Section(items=(
            number("out_collect_minutes", *outlets.LIMITS["out_collect_minutes"][1:], 1, "pp_collect", needs=_outlet_on),
            switch("out_pc_name", "pp_pc_name", needs=_outlet_on),
            number("out_day_max", *outlets.LIMITS["out_day_max"][1:], 10, "pp_day_max", needs=_outlet_on),
        ), advanced=True),
    )),
    Group("phone_login", "pln_title", "VPN", (
        Section(items=(
            switch("phone_login", "pl_enable"),
            switch("phone_login_keep", "pl_keep", needs=on("phone_login")),
            switch("phone_login_screen", "pl_screen", needs=on("phone_login")),
            switch("phone_login_notify", "pl_notify", needs=on("phone_login")),
            switch("phone_login_warn", "pl_warn"),
        ), hint="pln_hint"),
        Section(items=(
            number("phone_login_minutes", *phone_login.MINUTES[1:], 1, "pl_minutes", needs=on("phone_login")),
            Field("phone_login_name", TEXT, "pl_name", clean=phone_login.clean_name, needs=on("phone_login")),
        ), advanced=True),
    )),
    Group("ai", "ai_group", "ROBOT", (
        Section(items=(
            switch("ai_enabled", "ai_enable"),
            switch("ai_control", hint="ai_control_hint", needs=on("ai_enabled")),
            Part("ai", ("ai_wiz_title", "ai_other_apps", "ai_key", "ai_new_key", "ai_address")),
        ), hint="ai_intro"),
        Section(items=(
            number("ai_port", 1024, 65_535, 1, "remote_port"),
            Part("ai_rules", ("ai_tools_title", "ai_max_page", "ai_lock_tries", "ai_lock_seconds", "ai_plugin_link",
                              "ai_test", "ai_direct")),
        ), hint="ai_safety", advanced=True),
    )),
    Group("browser", "bx_title", "GLOBE", (
        Section(items=(
            switch("browser_enabled", "bx_on"),
            switch("browser_control", "bx_control", hint="bx_control_hint", needs=on("browser_enabled")),
            switch("browser_prices", "bx_prices", hint="bx_prices_hint", needs=on("browser_enabled")),
            switch("browser_market", "bx_market", hint="bx_market_hint", needs=on("browser_enabled")),
            Part("browser", ("bx_setup", "bx_code", "ai_new_key")),
        ), hint="bx_intro"),
        Section(items=(
            number("browser_port", 1024, 65_535, 1, "remote_port"),
            Part("browser_rules", ("ai_lock_tries", "ai_lock_seconds")),
        ), hint="bx_safety", advanced=True),
    )),
    Group("cli", "cli_group", "COMMAND_PROMPT", (
        Section(items=(
            switch("cli_enabled", "cli_enable"),
            Part("cli", ("cli_try", "cli_serve")),
            choice("server_start", _STARTS, "cli_start"),
        ), hint="cli_intro"),
        Section(items=(
            number("server_wait_minutes", 0, 1440, 5, "cli_wait", digits=1),
            number("server_check_seconds", 0, 3600, 10, "cli_check", digits=1),
            number("server_status_minutes", 0, 1440, 10, "cli_status", digits=1),
            switch("cli_achievements"),
            switch("server_exit_when_done", "cli_exit"),
            switch("server_remote", "cli_remote"),
            switch("server_ai", "cli_ai"),
        ), advanced=True),
    )),
    Group("editor", "editor_group", "EDIT", (
        Section("editor_section_stats", (
            switch("stats_editor_enabled"),
            switch("stats_show_protected"),
            switch("stats_show_avgrate"),
            number("stats_float_decimals", 0, 6),
        ), "editor_intro"),
        Section("editor_section_ach", (
            switch("achv_confirm"),
            switch("achv_fetch_percent"),
            switch("achv_allow_protected"),
            switch("achv_allow_closed", hint="achv_allow_closed_hint"),
            choice("achv_default_filter", _pairs("achv_show_", stats_editor.ACHV_FILTERS)),
        )),
        Section("editor_section_safety", (
            switch("stats_respect_limits"),
            switch("stats_respect_increment_only"),
            switch("stats_respect_max_change"),
            switch("stats_edit_protected"),
        ), advanced=True),
        Section("editor_section_warn", (
            choice("stats_confirm", _pairs("stats_confirm_", stats_editor.CONFIRM_MODES), "stats_confirm_label"),
            number("stats_warn_percent", 0, 1_000_000, 100, digits=1),
            number("stats_warn_absolute", 0, 2_000_000_000, 1000, digits=1),
        ), "stats_warn_hint", advanced=True),
        Section("editor_section_backup", (
            switch("stats_backup"),
            number("stats_backup_keep", 0, 1000, needs=on("stats_backup")),
            number("stats_save_wait_seconds", 1, 120),
            switch("stats_reset_enabled"),
            switch("stats_reset_achievements_too", needs=on("stats_reset_enabled")),
        ), advanced=True),
    )),
    Group("folders", "fold_title", "FOLDER", (
        Section(items=(Part("folders", ("fold_data", "fold_cache", "fold_pictures", "fold_saves", "fold_shots", "fold_logs",
                                        "storage_mode", "storage_appdata", "storage_local", "cache_dir")),),
                hint="fold_hint"),
        Section(items=(
            choice("connect_settings", _pairs("connect_settings_", folder_merge.PREFER)),
            choice("move_compare", _pairs("move_compare_", folder_move.COMPARE)),
            choice("move_originals", _pairs("move_originals_", folder_move.ORIGINALS)),
        ), advanced=True),
    )),
    Group("swap", "sw_title", "SYNC", (
        Section(items=(
            Part("card_swap", ("sw_open", "inv_view_swap")),
            choice("swap_need", _pairs("swap_need_", card_swap.NEEDS)),
            choice("swap_fair", _pairs("swap_fair_", card_swap.FAIR)),
            _swap("swap_keep"),
            _swap("swap_max"),
            switch("swap_foil"),
            switch("swap_skip_full"),
        )),
        Section(advanced=True, items=(
            _swap("swap_keep_theirs"),
            _swap("swap_max_loss", 0.05, digits=2),
            Field("swap_skip_games", TEXT, clean=str.strip),
            _swap("swap_remember_days"),
            _swap("swap_most", 10),
            _swap("swap_pause", label="mkt_pause"),
            switch("swap_login"),
            switch("swap_fill", hint="swap_fill_hint"),
            switch("swap_only"),
        )),
    ), hint="sw_hint"),
    Group("buy", "buy_title", "SHOPPING_CART", (
        Section(items=(
            Part("card_buy", ("buy_btn",)),
            choice("buy_goal", (("set", "buy_goal_set"), ("level", "buy_goal_level")), hint="buy_goal_hint"),
            _buy("buy_level"),
            _buy("buy_min_have"),
            _buy("buy_min_hours", digits=1),
            _buy("buy_max_sets"),
            choice("buy_order", (("fewest", "buy_order_fewest"), ("cheap", "buy_order_cheap"), ("played", "cards_order_most_played"),
                                 ("name", "buy_order_name"))),
            _buy("buy_budget", digits=2),
            switch("buy_all", hint="buy_all_hint"),
        )),
        Section(advanced=True, items=(
            _buy("buy_min_share", 5),
            _buy("buy_max_card", 0.05, digits=2),
            _buy("buy_max_set", 0.5, digits=2),
            switch("buy_foil"),
            switch("buy_skip_drops"),
            Field("buy_skip_games", TEXT, "swap_skip_games", clean=str.strip),
            _buy("buy_again_days"),
            _buy("buy_per_page"),
            _buy("buy_pause", label="mkt_pause"),
            _buy("buy_all_pause", needs=lambda s: s.buy_all),
            switch("buy_open", "fc_open"),
        )),
    ), hint="buy_hint"),
    Group("friends", "fc_title", "PEOPLE", (
        Section(items=(
            Part("friends", ("fc_title",)),
            choice("fc_by", _pairs("fc_by_", friend_hours.MEASURES)),
            choice("fc_view", _pairs("fc_view_", friend_hours.VIEWS)),
            switch("fc_open"),
            switch("fc_private"),
        )),
        Section(advanced=True, items=(
            switch("fc_free"),
            switch("fc_played"),
            _friends("fc_min_hours"),
            Field("fc_skip_games", TEXT, "swap_skip_games", clean=str.strip),
            _friends("fc_most", 10),
            _friends("fc_pause", label="mkt_pause"),
        )),
        Section("fa_title", (
            Part("friend_achievements", ("fa_title",)),
            choice("fa_by", _pairs("fa_by_", friend_achievements.MEASURES), "fc_by"),
            choice("fa_view", _pairs("fc_view_", friend_achievements.VIEWS), "fc_view"),
            choice("fa_show", _pairs("fa_show_", friend_achievements.SHOWS)),
            switch("fa_open", "fc_open"),
            switch("fa_secret"),
        ), "fa_shared_hint"),
        Section("fa_title", advanced=True, items=(
            switch("fa_started"),
            _friend_ach("fa_min_total", 5),
            switch("fa_unplayed"),
            _friend_ach("fa_most", 10, label="fc_most"),
            _friend_ach("fa_pause", label="mkt_pause"),
            _friend_ach("fa_single", 10),
        )),
        Section("ng_title", (
            Part("game_night", ("ng_title",)),
            choice("ng_kind", _pairs("ng_kind_", game_night.KINDS)),
            choice("ng_show", _pairs("ng_show_", game_night.SHOWS)),
            choice("ng_sort", _pairs("ng_sort_", game_night.SORTS)),
            _game_night("ng_missing"),
            switch("ng_share"),
            switch("ng_free"),
        ), "ng_shared_hint"),
        Section("ng_title", advanced=True, items=(
            choice("ng_played", _pairs("ng_played_", game_night.PLAYED)),
            _game_night("ng_price", 5),
            _game_night("ng_reviews", 5),
            switch("ng_open"),
            switch("ng_names"),
            _game_night("ng_most", 100),
            Field("ng_skip", TEXT, "swap_skip_games", clean=str.strip),
        )),
    ), hint="fc_hint"),
    Group("cache", "cache_group", "SAVE", (
        Section("cache_index", (Part("cache_index"),)),
        Section("cache_sec_where", (Part("cache_place", ("cache_dir", "cache_storage")),)),
        Section("cache_sec_catalog", (
            switch("catalog_cache"),
            Part("catalog", ("catalog_title", "catalog_update_btn", "catalog_rebuild_btn")),
            choice("catalog_memory", _pairs("cmem_", catalog_part.MODES), "cmem_title", "cmem_hint"),
            Note(catalog_part.now_text),
            switch("catalog_prices", hint="catalog_prices_hint"),
        )),
        Section("cache_sec_catalog", (
            number("catalog_memory_auto_gb", catalog_part.MIN_AUTO_GB, catalog_part.MAX_AUTO_GB, 2, "cmem_auto_gb",
                   needs=lambda s: s.catalog_memory == catalog_part.AUTO),
            number("catalog_memory_entries", catalog_part.MIN_ENTRIES, catalog_part.MAX_ENTRIES, 500, "cmem_entries",
                   needs=lambda s: s.catalog_memory != catalog_part.FULL),
        ), advanced=True),
        Section("pk_title", (
            switch("pkgs_on"),
            Part("packages", ("pk_start", "pk_update", "pk_full", "pk_pause", "pk_delete")),
            choice("pkgs_scope", _pairs("pkgs_scope_", steam_packages.SCOPES)),
            switch("pkgs_stream"),
        ), "pk_hint"),
        Section("pk_title", (
            number("pkgs_minutes", *steam_packages.LIMITS["pkgs_minutes"][1:], needs=on("pkgs_stream")),
            number("pkgs_full_days", *steam_packages.LIMITS["pkgs_full_days"][1:]),
            number("pkgs_recent", *steam_packages.LIMITS["pkgs_recent"][1:], 10_000),
            number("pkgs_pause_ms", *steam_packages.LIMITS["pkgs_pause_ms"][1:], 50),
            switch("pkgs_single"),
        ), advanced=True),
        Section("cache_sec_packs", (
            switch("bundles_auto", "bd_opt_auto"),
            number("bundles_cache_hours", *bundles.LIMITS["bundles_cache_hours"][1:], label="bd_opt_hours"),
        )),
        Section("cache_sec_packs", (
            number("bundles_full_days", *bundles.LIMITS["bundles_full_days"][1:], label="bd_opt_full"),
            number("bundles_pause_ms", *bundles.LIMITS["bundles_pause_ms"][1:], 250, "bd_opt_pause"),
        ), advanced=True),
        Section("fl_title", (
            switch("free_live_catalog", "fl_catalog", needs=on("catalog_cache")),
            number("free_live_keep_days", 1, free_live.KEEP_DAYS_MAX, label="fl_keep"),
        )),
        Section("fd_title", (number("free_dlc_days", *free_dlc.LIMITS["free_dlc_days"], label="fd_days", needs=on("free_dlc")),)),
        Section("fd_title", (
            number("free_dlc_pause_ms", *free_dlc.LIMITS["free_dlc_pause_ms"], 250, "fd_pause", needs=on("free_dlc")),
        ), advanced=True),
        Section("cache_sec_facts", (
            number("proton_cache_days", 1, 365, label="ss_opt_proton_days"),
            number("beat_cache_days", *bt.LIMITS["beat_cache_days"], needs=_beat_used),
            _extra("ach_rates_days", "xt_rates_days"),
            _news("gn_keep_days"),
            number("dlc_price_hours", *dlc_sets.LIMITS["dlc_price_hours"], needs=lambda s: s.dlc_check and s.dlc_prices),
        )),
        Section("cache_sec_facts", (number("proton_pause_ms", 100, 5000, 100, "ss_opt_proton_pause"),), advanced=True),
        Section("mk_tab_items", (
            *(_inventory(key, kind) for key, kind in inventory.KEEP_OPTIONS),
            *(number(key, *market._RANGES[key], label="mk_opt_" + key.removeprefix("market_"))
              for key, _kind in market_desk.CACHE_OPTIONS),
            _swap("swap_hours"),
            _buy("buy_hours"),
            _buy("buy_all_days", needs=lambda s: s.buy_all),
            _friends("fc_hours"),
            _friend_ach("fa_hours", 12),
            _game_night("ng_hours"),
        ), "cache_inv_hint"),
        Section("inv_log", (
            Part("inventory_log", ("inv_view_log", "inv_log", "il_load_prices", "il_open", "il_read_now")),
            *(_inventory(key, kind, None if key == "inventory_log_keep" else _logging) for key, kind in inventory.LOG_OPTIONS),
        ), "inv_log_hint"),
        Section("mc_title", (
            switch("mkt_on"),
            Part("market", ("mc_start", "mc_update", "mc_go_on", "pk_pause", "mc_delete")),
            choice("mkt_scope", _pairs("mkt_scope_", market_catalog.SCOPES)),
        ), "mc_hint"),
        Section("mc_title", (
            number("mkt_pause", *market_catalog.LIMITS["mkt_pause"][1:]),
            number("mkt_rest_minutes", *market_catalog.LIMITS["mkt_rest_minutes"][1:]),
            Field("mkt_only", TEXT, hint="mkt_ids_hint", clean=str.strip),
            Field("mkt_skip", TEXT, clean=str.strip),
            number("mkt_points", *market_catalog.LIMITS["mkt_points"][1:], 10),
            number("mkt_results", *market_catalog.LIMITS["mkt_results"][1:], 100),
            switch("mkt_convert"),
        ), advanced=True),
        Section("mh_title", (
            switch("mh_on"),
            Part("market_history", ("mh_start", "mc_go_on", "pk_pause", "mh_delete")),
            choice("mh_scope", (*_pairs("mkt_scope_", market_catalog.SCOPES), ("own", "mh_scope_own")), "mkt_scope"),
            switch("mh_own_first"),
        ), "mh_hint"),
        Section("mh_title", (
            choice("mh_order", _pairs("mc_order_", market_history.ORDERS)),
            choice("mh_days", _spans("upd_", market_history.EVERY, "upd_once")),
            choice("mh_keep_days", _spans("mh_keep_", market_history.KEEPS, "mh_keep_0")),
            number("mh_min_offers", *market_history.LIMITS["mh_min_offers"][1:]),
            number("mh_min_price", *market_history.LIMITS["mh_min_price"][1:], 0.1, digits=2),
            Field("mh_only", TEXT, "mkt_only", "mkt_ids_hint", clean=str.strip),
            Field("mh_skip", TEXT, "mkt_skip", clean=str.strip),
            number("mh_pause", *market_history.LIMITS["mh_pause"][1:], label="mkt_pause"),
            switch("mh_adapt"),
            number("mh_rest_minutes", *market_history.LIMITS["mh_rest_minutes"][1:], label="mkt_rest_minutes"),
            number("mh_cap_gb", *market_history.LIMITS["mh_cap_gb"][1:]),
            number("mh_min_free_gb", *market_history.LIMITS["mh_min_free_gb"][1:], label="spic_min_free_gb"),
        ), advanced=True),
        Section("upd_title", (
            choice("inventory_update_days", _spans("upd_", inventory.UPDATE_EVERY, "upd_never"), "inv_opt_update_days"),
            switch("mkt_auto", "mkt_auto_all"),
            choice("mkt_days", _spans("upd_", market_catalog.EVERY), "mkt_every", needs=on("mkt_auto")),
            Note(engine_market_history.market_traffic, engine_market_history.market_heavy),
        ), "upd_hint"),
        Section("cache_sec_profile", (
            choice("profile_scan_scope", _pairs("profile_scope_", cfg.PROFILE_SCAN_SCOPES), "profile_scope_label",
                   needs=on("ach_count_steam")),
            Part("profile_check", ("ach_scan_restart_btn",)),
        )),
        Section("cache_sec_profile", (
            number("profile_page_delay", cfg.PROFILE_PAGE_DELAY_MIN, cfg.PROFILE_PAGE_DELAY_MAX, 0.5,
                   "profile_delay_label", "profile_delay_hint", digits=1, needs=on("ach_count_steam")),
        ), advanced=True),
        Section("cache_sec_account", (
            _family("family_refresh_hours", "fam_refresh_hours"),
            _rank("rank_history_days", 30, hint="rk_history_hint"),
            switch("ping_keep", hint="ping_keep_hint"),
            number("ping_keep_days", 0, ping_history.DAYS_MAX, 30, hint="ping_keep_days_hint", needs=on("ping_keep")),
            switch("net_keep", hint="net_keep_hint"),
            number("net_keep_days", 0, net_history.DAYS_MAX, 30, hint="net_keep_days_hint", needs=on("net_keep")),
            switch("net_keep_short", needs=on("net_keep")),
        )),
        Section("pace_sec_cache", (
            _pace("ach_pace_keep_days", "pace_keep_days", 0, 3650),
            Part("pace_templates", ("pace_forget",)),
        ), "pace_cache_hint"),
        Section("pic_title", (
            switch("pic_library", hint="qt_pic_first"),
            switch("pic_store_lists"),
            switch("pic_sgdb"),
            Field("sgdb_key", SECRET, hint="sgdb_key_hint", clean=str.strip, needs=on("pic_sgdb")),
            Part("pictures", ("sgdb_get_key", "pic_retry_now")),
        ), "pic_hint"),
        Section("pic_title", (
            switch("pic_steam_lookup"),
            choice("pic_sgdb_style", _pairs("pic_style_", pictures.STYLES), needs=_sgdb),
            switch("pic_sgdb_humor", needs=_sgdb),
            switch("pic_sgdb_nsfw", needs=_sgdb),
            number("pic_retry_days", *pictures.RETRY_DAYS),
            switch("qt_pic_preload"),
            switch("qt_pic_prefetch"),
            number("qt_pic_memory_mb", 16, 8192, 16),
            switch("qt_row_cache"),
        ), advanced=True),
        Section("spic_title", (
            choice("spic_scope", _pairs("spic_scope_", store_pictures.SCOPES)),
            choice("spic_size", _pairs("spic_size_", store_pictures.SIZES)),
            number("spic_cap_gb", *store_pictures.LIMITS["spic_cap_gb"]),
            Part("store_pictures", ("spic_start", "spic_pause", "spic_stop", "spic_delete", "spic_folder")),
        ), "spic_hint"),
        Section("spic_title", (
            *(switch(k, needs=_whole_store) for k in (*store_pictures.KIND_KEYS, "spic_soon")),
            number("spic_min_reviews", *store_pictures.LIMITS["spic_min_reviews"], needs=_whole_store),
            choice("spic_when", _pairs("spic_when_", store_pictures.WHEN)),
            number("spic_from_hour", 0, 23, when=_spic_hours),
            number("spic_to_hour", 0, 23, when=_spic_hours),
            switch("spic_pause_playing"),
            *(number(k, *store_pictures.LIMITS[k]) for k in ("spic_min_free_gb", "spic_parallel", "spic_per_second",
                                                             "spic_mbit", "spic_refresh_days")),
        ), advanced=True),
        Section("cache_sec_table", (Part("cache_table", ("cache_rule", "cache_delete_btn", "cache_export_btn")),),
                "cache_intro"),
        Section("cache_sec_stats", (Part("catalog_stats", ("ach_pot_title", "catalog_stats_refresh")),), advanced=True),
    )),
    Group("security", "security_group", "FINGERPRINT", (
        Section(items=(Part("security", ("transfer_export", "transfer_import")),), hint="security_intro"),
    )),
    # v3.6.6: at the very end, the fonts and below them the languages
    Group("fonts", "fonts_title", "FONT", (
        Section(items=(
            Part("fonts", ("fonts_open", "fonts_sample_own", "fonts_load", "fonts_folders", "fonts_favourites")),
            choice("qt_font", _fonts("fonts_usual"), "fonts_field_text"),
            choice("qt_font_title", _fonts("fonts_same"), "fonts_field_title"),
            choice("qt_font_list", _fonts("fonts_same"), "fonts_field_list"),
            choice("qt_font_mono", _fonts("fonts_usual"), "fonts_field_mono"),
            switch("font_web", hint="font_web_hint"),
        )),
        Section("font_shuffle_title", hint="font_shuffle_more", items=(
            switch("font_shuffle", hint="font_shuffle_hint"),
            Part("font_dice", ("fonts_shuffle_next", "fonts_shuffle_back")),
            number("font_shuffle_every", *font_shuffle.EVERY, needs=_shuffles),
            choice("font_shuffle_unit", _pairs("font_shuffle_unit_", font_shuffle.UNITS), needs=_shuffles),
            choice("font_shuffle_from", _pairs("font_shuffle_from_", font_shuffle.SOURCES), needs=_shuffles),
            choice("font_shuffle_parts", _pairs("font_shuffle_parts_", font_shuffle.PARTS), needs=_shuffles),
            Field("font_shuffle_kinds", MULTI, choices=_pairs("fonts_kind_", font_store.KINDS), needs=_shuffles),
            switch("font_shuffle_start", needs=_shuffles), switch("font_shuffle_fair", needs=_shuffles), switch("font_shuffle_tell", needs=_shuffles),
        )),
    )),
    Group("languages", "lang_tab", "LANGUAGE", (
        Section(items=(
            choice("language", _LANGUAGES, hint="hint_language"),
            switch("language_autofetch", hint="language_autofetch_hint"),
        )),
        Section("lang_manage", (
            Part("languages", ("lang_title", "lang_hint", "lang_fetch", "lang_remove", "lang_folder")),
            Part("dialects", ("lang_dialects",)),
        )),
    )),
)


# The menu of the settings page: heading and what stands below it. "look" is the page for designs and zoom.
AREAS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("set_area_account", ("account", "accounts", "family")),
    ("nav_idle", ("achievements", "rank", "friends", "level", "invisible", "free", "cards", "schedule", "other_device", "events", "giveaways", "releases", "wishes", "news", "tripwire", "net", "steam_check", "power", "cost", "paid", "morning")),
    ("set_area_library", ("library", "folders", "save_guard", "shot_guard", "room", "diary", "trophies", "pile", "downloads", "gone", "addons", "launch", "players", "cloud", "mods", "jotter", "companions", "shops", "review", "cache", "watch", "sale", "swap", "buy", "editor")),
    ("set_area_program", ("look", "rgb", "program", "updates", "security")),
    ("set_area_access", ("remote", "chat", "same", "push", "outlets", "phone_login", "ai", "browser", "cli")),
    ("set_area_fonts", ("fonts", "languages")),
)


def _colour(key: str, label: str, hint: str = "", needs: When = None) -> Field:
    return Field(key, TEXT, label, hint, needs=needs, check=lambda x: re.fullmatch(r"#[0-9a-fA-F]{6}", x) is not None, clean=str.lower)


def _own_design(s: Settings) -> bool:
    return s.qt_design == "custom"


def _own_glow(s: Settings) -> bool:
    return s.qt_glow_colors == "custom"


# v3.1.5: the page for designs and zoom as data, for the phone. The window draws it itself (``LookSettingsPage``).
LOOK = Group("look", "qt_settings_title", "PALETTE", (
    Section("qt_zoom", items=(
        number("qt_list_zoom", *designs.LIST_ZOOM[:2], 5, hint="qt_list_zoom_hint"),
        choice("qt_ui_zoom", tuple((z, f"={z} %") for z in designs.UI_ZOOM), hint="qt_ui_zoom_hint"),
    )),
    Section("qt_group_basic", items=(
        choice("qt_design", tuple((d.key, "=" + d.name if d.name else "qt_design_custom") for d in designs.DESIGNS)),
        _colour("qt_bg1", "qt_bg", "qt_bg_hint", _own_design),
        _colour("qt_bg2", "qt_bg", "", _own_design),
        choice("qt_theme", _pairs("qt_theme_", ("auto", "light", "dark")), hint="qt_theme_hint", needs=lambda s: not designs.get(s).mode),
        _colour("qt_accent", "qt_accent", "qt_accent_hint"),
        switch("qt_mica", hint="qt_mica_hint"),
    )),
    Section("qt_glow", items=(
        choice("qt_glow", _pairs("qt_glow_", designs.GLOW_TARGETS), "qt_glow_where", "qt_glow_where_hint"),
        choice("qt_glow_colors", _pairs("qt_glow_colors_", designs.GLOW_COLORS), hint="qt_glow_colors_hint"),
        choice("qt_knot", _pairs("qt_knot_", ("alive", "still", "off")), hint="qt_knot_hint"),
    )),
    Section("qt_glow_more", items=(
        choice("qt_glow_style", _pairs("qt_glow_style_", designs.GLOW_STYLES)),
        number("qt_glow_seconds", 1, 60), number("qt_glow_width", 1, 8), number("qt_glow_soft", 0, 24),
        number("qt_glow_strength", 10, 100, 5), number("qt_glow_tail", 5, 100, 5),
        *(_colour(f"qt_glow_c{n}", "qt_glow_own", "", _own_glow) for n in (1, 2, 3)),
        number("qt_glow_fps", 10, 120, 5), switch("qt_glow_reverse"), switch("qt_glow_pause_scroll"), switch("qt_glow_only_active"),
    ), hint="qt_glow_more_hint", advanced=True),
    Section("qt_group_advanced", items=(
        switch("qt_smooth_scroll"), choice("qt_scroll_snap", (("row", "qt_on"), ("pixel", "qt_off"))), number("qt_scroll_rows", 1, 10),
        choice("qt_scroll_style", _pairs("qt_scroll_style_", ("direct", "soft"))),
        number("qt_scroll_ms", 0, 600, 20), number("qt_scroll_fps", 0, 360), switch("qt_scroll_accel"),
        switch("qt_alt_rows"), switch("row_numbers"), number("qt_row_height", 20, 60), number("qt_font_scale", 80, 150),
    ), hint="qt_group_advanced_hint", advanced=True),
), hint="qt_settings_hint")


def group(key: str) -> Group:
    return next(g for g in GROUPS if g.key == key)


def short_title(text: str) -> str:
    """"Steam account (optional – works without a key)" -> "Steam account" for the narrow list."""
    for cut in (" (", "（", " – ", " — ", ": ", "："):
        text = text.split(cut, 1)[0]
    return text.strip()


def value_text(t: Tr, f: Field, value: Any) -> str:
    """The value as a person reads it, for "back to the recommendation"."""
    if f.kind == SWITCH:
        return t("qt_on" if value else "qt_off")
    if f.kind == CHOICE:
        return next((choice_text(t, key) for v, key in f.choices if v == value), str(value))
    if f.kind == NUMBER:
        return f"{value:g}" if f.digits else str(value)
    if isinstance(value, (list, tuple)):
        return ", ".join(map(str, value)) or "–"
    return str(value) or "–"


def choice_text(t: Tr, key: str) -> str:
    if key == AUTO_LANGUAGE_LABEL:
        return key
    if key.startswith("@"):                 # a language, maybe one that would have to be fetched first
        name = LANGUAGE_NAMES[key[1:]]
        if language_files.dialect_of(key[1:]):
            name = f"{t('lang_dialect')}: {name}"
        return name if language_files.available(key[1:]) else f"{name}  ({t('lang_state_none')})"
    return key[1:] if key.startswith("=") else t(key)


def search_words(t: Tr, group: Group, item: Any) -> str:
    """Everything the settings search looks through, in lower case."""
    keys: list[str] = []
    if isinstance(item, Field):
        keys = [item.text, *([item.hint] if item.hint else []), *item.words]
        keys += [k for _v, k in item.choices if item.key not in ("language", "update_log_language")]
        extra = item.key
    elif isinstance(item, Part):
        keys, extra = list(item.words), item.name
    else:
        return ""
    return " ".join([extra, *(choice_text(t, k) for k in keys)]).lower()
