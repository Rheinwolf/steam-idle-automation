"""The filter panel beside the Free Packages list. Every change is saved and counts at once."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QGridLayout, QLabel, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, LineEdit, PushButton

from .. import config as cfg, demo_check, free_dlc, free_filter as ff, free_live, free_watch
from ..freepackages import SORT_MOST_ACHIEVEMENTS, STORE_SORTS, normalize_store_sort, preset_filter
from .common import mnemonic_safe, plain
from .side_panel import CheckLine, PickDialog, SidePanel, name_of

PRESETS = (("all", "free_preset_all"), ("no_demos", "free_preset_no_demos"),
           ("no_demos_ach", "free_preset_no_demos_ach"), ("games_ach", "free_preset_games_ach"))
TYPES = ("games", "demos", "dlc", "software", "soundtracks", "mods", "playtests")
STORE_SORT_TEXTS = {"": "free_sort_relevance", "Released_DESC": "free_sort_newest", "Reviews_DESC": "free_sort_reviews"}
LIVE_FIRST = {free_live.FIRST_ALL: "fl_first_all", free_live.FIRST_TIMED: "fl_first_timed",
              free_live.FIRST_OFF: "fl_first_off"}
LIVE_TELL = {free_live.FIRST_ALL: "fl_tell_all", free_live.FIRST_TIMED: "fl_tell_timed",
             free_live.FIRST_OFF: "fl_tell_off"}
DLC_FIRST = {free_dlc.NEW: "fd_first_new", free_dlc.ALL: "fd_first_all", free_dlc.OFF: "fd_first_off"}
DLC_CLAIM = {free_dlc.NEW: "fd_claim_new", free_dlc.ALL: "fd_claim_all", free_dlc.OFF: "fd_claim_off"}
MODE_TEXTS = {ff.MODE_ANY: "ff_mode_any", ff.MODE_ALL: "ff_mode_all"}


class FilterPanel(SidePanel):
    OPEN_KEY = "qt_free_open"
    preset_used = Signal()      # it also sets the order of the list

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page, win)
        self.free = win.live.engine.free
        self._build()
        self.lay.addStretch(1)
        win.live.tags.connect(lambda _x: self.sync())
        win.live.free_status.connect(self._status)
        self.sync()

    def open_fold(self, key: str, on: bool) -> None:
        super().open_fold(key, on)
        if on and key == "refine":
            self.win.live.post(self.win.live.engine.refresh_tags)

    # -- the panel -----------------------------------------------------------------------------------
    def _build(self) -> None:
        t = self.t
        fold = self._fold("presets", name_of(t, "free_presets"))
        grid = QGridLayout()
        grid.setSpacing(4)
        for i, (preset, text) in enumerate(PRESETS):
            btn = PushButton(mnemonic_safe(plain(t(text))), fold)
            btn.clicked.connect(lambda _c=False, p=preset: self.use_preset(p))
            btn.setToolTip(plain(t(text)))
            grid.addWidget(btn, i, 0)
        fold.lay.addLayout(grid)

        fold = self._fold("types", name_of(t, "free_types"))
        self.store = CheckLine(name_of(t, "free_use_store_search"), fold)       # v3.8.5: not saved, on after every start
        self.store.setToolTip(t("free_use_store_search_hint"))
        self.store.changed.connect(self._store_switched)
        fold.lay.addWidget(self.store)
        for kind in TYPES:
            self._check(fold, f"free_include_{kind}", f"free_type_{kind}")
        self._check(fold, "free_playtest_request", "ff_playtest_request")
        self.demo_note = self._label(fold, "")          # v4.0.6
        self.demo_note.setWordWrap(True)
        self.demo_note.setTextColor("#b3261e", "#ff9c94")

        fold = self._fold("search", name_of(t, "free_features"))
        self._check(fold, "free_only_achievements", "free_only_achievements")
        self._check(fold, "free_only_trading_cards", "free_only_trading_cards")
        self._check(fold, "free_skip_owned", "free_skip_owned")
        self._label(fold, name_of(t, "free_search_term"))
        self.term = LineEdit(fold)
        self.term.setClearButtonEnabled(True)
        self.term.editingFinished.connect(lambda: self.change("free_search_term", self.term.text().strip()))
        self._syncs.append(lambda: None if self.term.hasFocus() else self.term.setText(self.s.free_search_term))
        fold.lay.addWidget(self.term)
        self._label(fold, name_of(t, "free_store_sort_by"))
        self._choice(fold, "free_store_sort_by", {k: STORE_SORT_TEXTS[k] for k in STORE_SORTS})

        fold = self._fold("checks", name_of(t, "free_checks"))
        for key in ("free_owned_from_steam", "free_precheck", "free_skip_ignored", "free_only_wishlist",
                    "free_only_promos"):
            self._check(fold, key, key)

        fold = self._fold("refine", name_of(t, "ff_title"))
        self._label(fold, name_of(t, "ff_rating"))
        self._number(fold, "free_min_rating", "ff_rating_min", 100, 5)
        self._number(fold, "free_min_reviews", "ff_reviews_min", ff.MAX_REVIEWS, 10)
        self._check(fold, "free_keep_unrated", "ff_keep_unrated")
        self._check(fold, "free_rating_from_base", "ff_rating_from_base")
        self.picks: dict[str, tuple[QLabel, str]] = {}
        for key, text in (("free_tags_include", "ff_tags_want"), ("free_tags_exclude", "ff_tags_not")):
            title = f"{name_of(t, 'ff_tags')} ({t(text)})"
            self.picks[key] = self._label(fold, ""), title
            self._button(fold, "ff_tags_pick", lambda k=key: self.pick_tags(k), FIF.TAG)
            if key == "free_tags_include":
                self._choice(fold, "free_tags_mode", MODE_TEXTS)
        self.picks["free_languages"] = self._label(fold, ""), name_of(t, "ff_languages")
        self._button(fold, "ff_tags_pick", self.pick_languages, FIF.LANGUAGE)
        self._choice(fold, "free_languages_mode", MODE_TEXTS)
        self._check(fold, "free_language_audio", "ff_language_audio")
        self._check(fold, "free_keep_unknown", "ff_keep_unknown")
        self._button(fold, "ff_reset", self.reset_refine, FIF.DELETE)

        fold = self._fold("live", name_of(t, "fl_title"))
        fold.setToolTip(t("fl_hint"))
        self._check(fold, "free_live", "fl_enable")
        self._number(fold, "free_live_minutes", "fl_minutes", free_live.MINUTES_MAX, low=1)
        self._choice(fold, "free_live_first", LIVE_FIRST, "fl_first")
        self._choice(fold, "free_live_tell", LIVE_TELL, "fl_tell")
        self._check(fold, "free_live_claim", "fl_claim")
        self._check(fold, "free_live_unreleased", "fl_unreleased")
        self._number(fold, "free_live_recheck_hours", "fl_recheck", free_live.RECHECK_HOURS_MAX, low=1)
        self.live_btn = self._button(fold, "fl_now", lambda: self._by_hand(self.free.live.look_now), FIF.SEARCH)
        self._to_cache(fold, "fl_title")

        fold = self._fold("dlc", name_of(t, "fd_title"))
        fold.setToolTip(t("fd_hint"))
        self._check(fold, "free_dlc", "fd_enable")
        self._check(fold, "free_dlc_own", "fd_own")
        self._choice(fold, "free_dlc_first", DLC_FIRST, "fd_first")
        self._choice(fold, "free_dlc_claim", DLC_CLAIM, "fd_claim")
        self._check(fold, "free_dlc_always", "fd_always")
        self._check(fold, "free_dlc_steam", "fd_steam")
        self._check(fold, "free_dlc_tell", "fd_tell")
        self.dlc_btn = self._button(fold, "fd_now", lambda: self._by_hand(lambda: self.free.dlc.look_now(again=True)),
                                    FIF.SEARCH)
        self._to_cache(fold, "fd_title")

        fold = self._fold("watch", name_of(t, "free_watch"))
        self._number(fold, "free_watch_hours", "free_watch_hours_off", free_watch.WATCH_HOURS_MAX)
        self._check(fold, "free_watch_claim", "free_watch_claim")
        self.watch_btn = self._button(fold, "free_watch_now", lambda: self._by_hand(self.free.watch_now), FIF.SEARCH)

        fold = self._fold("play", name_of(t, "ff_pause"))
        self._check(fold, "free_pause_when_playing", "ff_pause_when")
        self._number(fold, "free_pause_resume_minutes", "ff_pause_resume", ff.MAX_RESUME_MINUTES)

    # -- values ----------------------------------------------------------------------------------------
    def _by_hand(self, look: Callable[[], Any]) -> None:
        """v1.9.7: a look asked for by hand ends the rest after "Stop everything"."""
        self.win.live.post(lambda: self.win.live.engine.by_hand("free"))
        look()

    def sync(self) -> None:
        super().sync()
        tags, s = self.win.live.engine.tags, self.s
        names = {"free_tags_include": [tags.tag_name(i) for i in s.free_tags_include],
                 "free_tags_exclude": [tags.tag_name(i) for i in s.free_tags_exclude],
                 "free_languages": [ff.LANGUAGES.get(i, str(i)) for i in s.free_languages]}
        for key, (label, title) in self.picks.items():
            nothing = self.t("ff_languages_any") if key == "free_languages" else "–"
            label.setText(f"{title}: {', '.join(names[key]) or nothing}")
        self.folds["refine"].say(self.refine_summary(names))
        said = demo_check.free_warning(self.t, s)
        self.demo_note.setText(said)
        self.demo_note.setVisible(bool(said))
        self.checks["free_playtest_request"].setEnabled(s.free_include_playtests)
        self.numbers["free_pause_resume_minutes"].setEnabled(s.free_pause_when_playing)
        self.numbers["free_live_recheck_hours"].setEnabled(s.free_live_unreleased)
        for key in ("free_dlc_own", "free_dlc_always", "free_dlc_steam", "free_dlc_tell"):
            self.checks[key].setEnabled(s.free_dlc)
        for key in ("free_dlc_first", "free_dlc_claim"):
            self.choices[key].setEnabled(s.free_dlc)
        self._status(self.free.status)

    def refine_summary(self, names: dict[str, list[str]]) -> str:
        t, s, parts = self.t, self.s, []
        if s.free_min_rating:
            parts.append(t("ff_sum_rating", n=s.free_min_rating))
        if s.free_min_reviews:
            parts.append(t("ff_sum_reviews", n=f"{s.free_min_reviews:,}"))
        for key, text in (("free_tags_include", "ff_sum_tags"), ("free_tags_exclude", "ff_sum_not"),
                          ("free_languages", "ff_sum_languages")):
            if names[key]:
                parts.append(t(text, names=", ".join(names[key])))
        return " · ".join(parts)

    def _store_switched(self, on: bool) -> None:
        self.free.store_search = on

    def _status(self, status) -> None:
        self.store.show_value(self.free.store_search)
        self.store.setEnabled(not status.claiming)      # a run keeps what it was started with
        self.watch_btn.setEnabled(not status.watching)
        self.folds["watch"].say(self.free.watch_text())
        self.live_btn.setEnabled(not self.free.live.busy)
        self.folds["live"].say(self.free.live_text())
        self.dlc_btn.setEnabled(self.s.free_dlc and not self.free.dlc.busy)
        self.folds["dlc"].say(self.free.dlc_text())
        if status.refining:
            self.folds["refine"].say(status.refining)

    def use_preset(self, name: str) -> None:
        flt = preset_filter(name)
        before = self.s.free_sort_by
        for kind in TYPES:
            self.win.set_option(f"free_include_{kind}", getattr(flt, f"include_{kind}"))
        self.win.set_option("free_only_achievements", flt.only_achievements)
        self.win.set_option("free_only_trading_cards", flt.only_trading_cards)
        self.win.set_option("free_store_sort_by", normalize_store_sort(""))
        self.win.set_option("free_sort_by", "achievements_desc" if flt.sort_by == SORT_MOST_ACHIEVEMENTS else "status")
        self.sync()
        self.win.live.post(lambda: self.free.sort_changed(before))
        self.preset_used.emit()

    def reset_refine(self) -> None:
        """Clear the fine filter; the pause and the playtest choice stay as they are."""
        empty = cfg.Settings()
        for key in ("free_min_rating", "free_min_reviews", "free_keep_unrated", "free_rating_from_base",
                    "free_tags_include", "free_tags_mode", "free_tags_exclude", "free_languages",
                    "free_languages_mode", "free_language_audio", "free_keep_unknown"):
            self.win.set_option(key, getattr(empty, key))
        self.sync()

    def _pick(self, title: str, entries: list[tuple[int, str]], key: str) -> None:
        t = self.t
        dialog = PickDialog(title, entries, getattr(self.s, key), self.win, name_of(t, "free_skipped_search") + " …",
                            "OK", plain(t("free_reload_cancel")))
        if dialog.exec():
            self.change(key, dialog.chosen())

    def pick_tags(self, key: str) -> None:
        tags, chosen = self.win.live.engine.tags, set(getattr(self.s, key))
        place = {tag: i for i, tag in enumerate(ff.POPULAR_TAGS)}
        ids = set(tags.tags) | chosen
        first = sorted(ids, key=lambda i: (i not in chosen, place.get(i, len(place)), tags.tag_name(i).casefold()))
        self._pick(self.picks[key][1], [(i, tags.tag_name(i)) for i in first], key)

    def pick_languages(self) -> None:
        chosen = set(self.s.free_languages)
        names = sorted(ff.LANGUAGES.items(), key=lambda kv: (kv[0] not in chosen, kv[1].casefold()))
        self._pick(self.picks["free_languages"][1], names, "free_languages")
