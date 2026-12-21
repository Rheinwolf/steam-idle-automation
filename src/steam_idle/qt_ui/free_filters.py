"""The filter panel beside the Free Packages list. Every change is saved and counts at once."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable, Iterable

from PySide6.QtCore import QEvent, Qt, Signal
from PySide6.QtWidgets import (QGridLayout, QHBoxLayout, QLabel, QListWidgetItem, QSizePolicy, QVBoxLayout,
                               QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, ListWidget,
                                MessageBoxBase, PushButton, ScrollArea, SearchLineEdit, SubtitleLabel,
                                TransparentPushButton)

from .. import config as cfg, free_filter as ff, free_watch
from ..freepackages import SORT_MOST_ACHIEVEMENTS, STORE_SORTS, normalize_store_sort, preset_filter
from .common import IntBox, apply_scrolling, guard_wheel, mnemonic_safe, plain

PRESETS = (("all", "free_preset_all"), ("no_demos", "free_preset_no_demos"),
           ("no_demos_ach", "free_preset_no_demos_ach"), ("games_ach", "free_preset_games_ach"))
TYPES = ("games", "demos", "dlc", "software", "soundtracks", "mods", "playtests")
STORE_SORT_TEXTS = {"": "free_sort_relevance", "Released_DESC": "free_sort_newest", "Reviews_DESC": "free_sort_reviews"}
MODE_TEXTS = {ff.MODE_ANY: "ff_mode_any", ff.MODE_ALL: "ff_mode_all"}


def name_of(t, key: str) -> str:
    """Label of the classic window without its icon and the colon at the end."""
    text = plain(t(key)).rstrip(" :")
    return text[:1].upper() + text[1:]


class CheckLine(QWidget):
    """A check box whose text may take several lines."""
    changed = Signal(bool)

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(parent)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 2)
        lay.setSpacing(6)
        self.box = CheckBox("", self)
        self.box.setFixedWidth(22)
        self.box.setAccessibleName(text)
        self.label = BodyLabel(text, self)
        self.label.setWordWrap(True)
        self.label.installEventFilter(self)
        lay.addWidget(self.box, 0, Qt.AlignmentFlag.AlignTop)
        lay.addWidget(self.label, 1)
        self.box.toggled.connect(self.changed)

    def eventFilter(self, obj, event) -> bool:  # noqa: N802
        if event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton \
                and self.isEnabled():
            self.box.toggle()
            return True
        return super().eventFilter(obj, event)

    def show_value(self, on: bool) -> None:
        self.box.blockSignals(True)
        self.box.setChecked(on)
        self.box.blockSignals(False)


class PickDialog(MessageBoxBase):
    """Tick entries of a long list; a search box narrows it down."""

    def __init__(self, title: str, entries: Iterable[tuple[int, str]], chosen: Iterable[int], win, search: str,
                 ok: str, cancel: str) -> None:
        super().__init__(win)
        chosen = set(chosen)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(search)
        self.list = ListWidget(self)
        self.list.setMinimumSize(420, 360)
        for value, name in entries:
            item = QListWidgetItem(name, self.list)
            item.setData(Qt.ItemDataRole.UserRole, value)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Checked if value in chosen else Qt.CheckState.Unchecked)
        self.list.itemClicked.connect(self._clicked)
        self._state_before: dict[int, Any] = {}
        self.list.itemPressed.connect(lambda it: self._state_before.__setitem__(id(it), it.checkState()))
        self.search.textChanged.connect(self._search)
        for w in (SubtitleLabel(title, self), self.search, self.list):
            self.viewLayout.addWidget(w)
        self.yesButton.setText(ok)
        self.cancelButton.setText(cancel)

    def _clicked(self, item: QListWidgetItem) -> None:
        """A click on the name ticks it too; Qt itself only reacts to the little box."""
        if self._state_before.pop(id(item), None) == item.checkState():
            item.setCheckState(Qt.CheckState.Unchecked if item.checkState() == Qt.CheckState.Checked
                               else Qt.CheckState.Checked)

    def _search(self, text: str) -> None:
        words = text.casefold().split()
        for i in range(self.list.count()):
            item = self.list.item(i)
            item.setHidden(not all(w in item.text().casefold() for w in words))

    def chosen(self) -> list[int]:
        items = (self.list.item(i) for i in range(self.list.count()))
        return sorted(it.data(Qt.ItemDataRole.UserRole) for it in items if it.checkState() == Qt.CheckState.Checked)


class Fold(QWidget):
    """A heading that opens and closes the options below it."""
    toggled = Signal(bool)

    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 4)
        lay.setSpacing(2)
        self.head = TransparentPushButton(FIF.CHEVRON_RIGHT, mnemonic_safe(title), self)
        self.head.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        self.head.clicked.connect(lambda: self.toggled.emit(self.body.isHidden()))
        self.hint = CaptionLabel("", self)
        self.hint.setWordWrap(True)
        self.hint.setTextColor("#606060", "#a5a5a5")
        self.hint.setContentsMargins(12, 0, 6, 2)
        self.hint.hide()
        self.body = QWidget(self)
        self.lay = QVBoxLayout(self.body)
        self.lay.setContentsMargins(12, 0, 6, 4)
        self.lay.setSpacing(4)
        for w in (self.head, self.hint, self.body):
            lay.addWidget(w)
        self.set_open(False)

    def set_open(self, on: bool) -> None:
        self.body.setVisible(on)
        self.head.setIcon(FIF.CHEVRON_DOWN_MED if on else FIF.CHEVRON_RIGHT)

    def say(self, text: str) -> None:
        self.hint.setText(text)
        self.hint.setVisible(bool(text))


class FilterPanel(ScrollArea):
    WIDTH = 330
    preset_used = Signal()      # it also sets the order of the list

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page)
        self.win, self.t = win, win.t
        self.free = win.live.engine.free
        self._syncs: list[Callable[[], None]] = []
        self.folds: dict[str, Fold] = {}
        self.checks: dict[str, CheckLine] = {}
        self.numbers: dict[str, IntBox] = {}
        self.setFixedWidth(self.WIDTH)
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body = QWidget(self)
        body.setObjectName("freeFilterBody")
        body.setStyleSheet("#freeFilterBody{background:transparent}")
        self.setWidget(body)
        self.lay = QVBoxLayout(body)
        self.lay.setContentsMargins(0, 0, 14, 12)
        self.lay.setSpacing(2)
        self._build()
        self.lay.addStretch(1)
        win.live.tags.connect(lambda _x: self.sync())
        win.live.free_status.connect(self._status)
        self.apply_look()
        self.sync()

    @property
    def s(self) -> cfg.Settings:
        return self.win.settings

    def apply_look(self) -> None:
        apply_scrolling(self.s, self.scrollDelagate, self)

    # -- building blocks ---------------------------------------------------------------------------
    def _fold(self, key: str, title: str) -> Fold:
        fold = self.folds[key] = Fold(name_of(self.t, title), self)
        fold.toggled.connect(lambda on, k=key: self.open_fold(k, on))
        fold.set_open(key in self.s.qt_free_open)
        self.lay.addWidget(fold)
        return fold

    def open_fold(self, key: str, on: bool) -> None:
        self.folds[key].set_open(on)
        self.win.set_option("qt_free_open", [k for k in self.folds if not self.folds[k].body.isHidden()])
        if on and key == "refine":
            self.win.live.post(self.win.live.engine.refresh_tags)

    def _check(self, fold: Fold, key: str, text: str) -> None:
        line = self.checks[key] = CheckLine(name_of(self.t, text), fold)
        line.changed.connect(lambda on: self.change(key, on))
        fold.lay.addWidget(line)
        self._syncs.append(lambda: line.show_value(bool(getattr(self.s, key))))

    def _label(self, fold: Fold, text: str) -> QLabel:
        label = CaptionLabel(text, fold)
        label.setWordWrap(True)
        fold.lay.addWidget(label)
        return label

    def _number(self, fold: Fold, key: str, text: str, high: int, step: int = 1) -> None:
        self._label(fold, name_of(self.t, text))
        box = self.numbers[key] = IntBox(fold)
        box.setRange(0, high)
        box.setSingleStep(step)
        box.setAccessibleName(name_of(self.t, text))
        box.valueChanged.connect(lambda v: self.change(key, int(v)))
        fold.lay.addWidget(box)

        def show() -> None:
            box.blockSignals(True)
            box.setValue(int(getattr(self.s, key)))
            box.blockSignals(False)

        self._syncs.append(show)

    def _choice(self, fold: Fold, key: str, texts: dict[str, str]) -> None:
        box, values = ComboBox(fold), list(texts)
        box.addItems([plain(self.t(texts[v])) for v in values])
        box.currentIndexChanged.connect(lambda i: self.change(key, values[i]) if i >= 0 else None)
        guard_wheel(box)
        fold.lay.addWidget(box)

        def show() -> None:
            value = getattr(self.s, key)
            box.blockSignals(True)
            box.setCurrentIndex(values.index(value) if value in values else 0)
            box.blockSignals(False)

        self._syncs.append(show)

    def _button(self, fold: Fold, text: str, fn: Callable[[], Any], icon=None) -> PushButton:
        label = mnemonic_safe(name_of(self.t, text))
        btn = PushButton(icon, label, fold) if icon is not None else PushButton(label, fold)
        btn.clicked.connect(lambda _c=False: fn())
        fold.lay.addWidget(btn)
        return btn

    # -- the panel -----------------------------------------------------------------------------------
    def _build(self) -> None:
        t = self.t
        fold = self._fold("presets", "free_presets")
        grid = QGridLayout()
        grid.setSpacing(4)
        for i, (preset, text) in enumerate(PRESETS):
            btn = PushButton(mnemonic_safe(plain(t(text))), fold)
            btn.clicked.connect(lambda _c=False, p=preset: self.use_preset(p))
            btn.setToolTip(plain(t(text)))
            grid.addWidget(btn, i, 0)
        fold.lay.addLayout(grid)

        fold = self._fold("types", "free_types")
        for kind in TYPES:
            self._check(fold, f"free_include_{kind}", f"free_type_{kind}")
        self._check(fold, "free_playtest_request", "ff_playtest_request")

        fold = self._fold("search", "free_features")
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

        fold = self._fold("checks", "free_checks")
        for key in ("free_owned_from_steam", "free_precheck", "free_skip_ignored", "free_only_wishlist",
                    "free_only_promos"):
            self._check(fold, key, key)

        fold = self._fold("refine", "ff_title")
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

        fold = self._fold("watch", "free_watch")
        self._number(fold, "free_watch_hours", "free_watch_hours_off", free_watch.WATCH_HOURS_MAX)
        self._check(fold, "free_watch_claim", "free_watch_claim")
        self.watch_btn = self._button(fold, "free_watch_now", lambda: self.free.watch_now(), FIF.SEARCH)

        fold = self._fold("play", "ff_pause")
        self._check(fold, "free_pause_when_playing", "ff_pause_when")
        self._number(fold, "free_pause_resume_minutes", "ff_pause_resume", ff.MAX_RESUME_MINUTES)

    # -- values ----------------------------------------------------------------------------------------
    def change(self, key: str, value: Any) -> None:
        if getattr(self.s, key) != value:
            self.win.set_option(key, value)
            self.sync()

    def sync(self) -> None:
        for show in self._syncs:
            show()
        tags, s = self.win.live.engine.tags, self.s
        names = {"free_tags_include": [tags.tag_name(i) for i in s.free_tags_include],
                 "free_tags_exclude": [tags.tag_name(i) for i in s.free_tags_exclude],
                 "free_languages": [ff.LANGUAGES.get(i, str(i)) for i in s.free_languages]}
        for key, (label, title) in self.picks.items():
            nothing = self.t("ff_languages_any") if key == "free_languages" else "–"
            label.setText(f"{title}: {', '.join(names[key]) or nothing}")
        self.folds["refine"].say(self.refine_summary(names))
        self.checks["free_playtest_request"].setEnabled(s.free_include_playtests)
        self.numbers["free_pause_resume_minutes"].setEnabled(s.free_pause_when_playing)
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

    def _status(self, status) -> None:
        self.watch_btn.setEnabled(not status.watching)
        self.folds["watch"].say(self.free.watch_text())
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
