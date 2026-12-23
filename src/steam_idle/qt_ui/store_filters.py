"""The filter panel beside the store search: every filter of :class:`store_search.Query` and the display options."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, FluentIcon as FIF, LineEdit

from .. import free_filter as ff, store_search as ss
from .common import plain
from .side_panel import CheckLine, Fold, PickDialog, SidePanel, name_of

KIND_CHOICES = ("game", "dlc", "demo", "software", "music", "mod", "video", "tool")
PLATFORMS = ("windows", "mac", "linux")
TRI_TEXTS = {k: f"ss_tri_{k}" for k in ss.TRI}
DECK_TEXTS = {k: f"ss_deck_{k}" for k in ss.DECK}
PROTON_TEXTS = {k: f"ss_proton_{k}" for k in ss.PROTON_MIN}
WHOLE = ("ach_min", "ach_max", "discount_min", "reviews_min", "votes_min", "year_from", "year_to")


def column_name(t, key: str) -> str:
    """Name of a column in words; the headers use symbols to stay narrow."""
    return plain(t(f"ss_sort_{key}" if key in ("ach", "orig", "ppa") else f"ss_col_{key}"))


def number_text(value: Any) -> str:
    return "" if value is None else f"{value:g}" if isinstance(value, float) else str(value)


class StorePanel(SidePanel):
    """Filters live in ``self.query``, display options in the settings."""
    OPEN_KEY = "qt_store_open"
    QUERY: Any = ss.Query                # the kind of search, and the option that remembers it
    QUERY_KEY = "store_search_query"
    filtered = Signal(bool)      # a filter changed; True = by typing
    looked = Signal(str)         # this display option changed

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page, win)
        self.query = self.QUERY.from_dict(getattr(win.settings, self.QUERY_KEY))
        self.own = frozenset(self.QUERY().to_dict())
        self.edits: dict[str, LineEdit] = {}
        self.picks: dict[str, QLabel] = {}
        self._says: dict[str, list[Callable[[], str]]] = {}
        self._build()
        self.lay.addStretch(1)
        win.live.tags.connect(lambda _x: self.sync())
        self.sync()

    # -- where the values live ------------------------------------------------------------------------
    def value(self, key: str) -> Any:
        return getattr(self.query, key) if key in self.own else super().value(key)

    def change(self, key: str, value: Any, typed: bool = False) -> None:
        if self.value(key) == value:
            return
        if key in self.own:
            setattr(self.query, key, value)
            self._hints()
            self.filtered.emit(typed)
        else:
            self.win.set_option(key, value)
            self.looked.emit(key)

    def set_query(self, query: Any) -> None:
        self.query = query
        self.sync()

    def open_fold(self, key: str, on: bool) -> None:
        super().open_fold(key, on)
        self._hints()

    # -- building blocks --------------------------------------------------------------------------------
    def _part(self, key: str, *titles: str) -> Fold:
        fold = self._fold(key, " · ".join(name_of(self.t, k) for k in titles))
        self._says[key] = []
        return fold

    def _edit(self, key: str, parent: QWidget, name: str) -> LineEdit:
        """A field for a number (empty = no filter) or a word."""
        box = self.edits[key] = LineEdit(parent)
        box.setAccessibleName(name)
        words = key in ("dev", "pub")

        def typed(text: str) -> None:
            number = ss._num(text)
            self.change(key, text.strip() if words else None if number is None
                        else int(number) if key in WHOLE else number, typed=True)

        def show() -> None:
            text = number_text(self.value(key))
            if not box.hasFocus() and box.text() != text:
                box.blockSignals(True)
                box.setText(text)
                box.blockSignals(False)

        box.textChanged.connect(typed)
        box.returnPressed.connect(lambda: self.filtered.emit(False))
        self._syncs.append(show)
        return box

    def _range(self, part: str, text: str, low: str = "", high: str = "") -> None:
        fold, name = self.folds[part], name_of(self.t, text)
        self._label(fold, name)
        row = QHBoxLayout()
        row.setSpacing(6)
        if low:
            row.addWidget(self._edit(low, fold, name + " ≥"))
        if low and high:
            row.addWidget(CaptionLabel("–", fold))
        if high:
            row.addWidget(self._edit(high, fold, name + " ≤"))
        fold.lay.addLayout(row)

        def say() -> str:
            a = number_text(self.value(low)) if low else ""
            b = number_text(self.value(high)) if high else ""
            short = name.split(" (")[0]
            if not high:        # "Reviews at least 500": the words say it already
                return f"{short} {a}" if a else ""
            return f"{short} {a}–{b}" if a and b else f"{short} ≥ {a}" if a else f"{short} ≤ {b}" if b else ""

        self._says[part].append(say)

    def _switch(self, part: str, key: str, text: str, texts: dict[str, str]) -> None:
        self._choice(self.folds[part], key, texts, text)
        self._says[part].append(lambda: "" if self.value(key) == "any" else
                                f"{name_of(self.t, text)}: {plain(self.t(texts[self.value(key)]))}")

    def _ticks(self, part: str, key: str, names: dict[str, str]) -> None:
        """Check boxes that together form one list."""
        lines: dict[str, CheckLine] = {}
        for item, name in names.items():
            line = self.checks[f"{key}_{item}"] = lines[item] = CheckLine(name, self.folds[part])
            line.changed.connect(lambda on, k=item: self.change(
                key, [n for n in names if (on if n == k else n in self.value(key))]))
            self.folds[part].lay.addWidget(line)

        def show() -> None:
            for item, line in lines.items():
                line.show_value(item in self.value(key))

        self._syncs.append(show)
        self._says[part].append(lambda: ", ".join(names[n] for n in names if n in self.value(key)))

    def _picker(self, part: str, key: str, text: str, names: Callable[[], dict[int, str]]) -> None:
        fold, title = self.folds[part], name_of(self.t, text)
        label = self.picks[key] = self._label(fold, "")
        self._button(fold, "ff_tags_pick", lambda: self._pick(key, title, names()), FIF.TAG)

        def chosen() -> str:
            known = names()
            return ", ".join(known.get(i, f"#{i}") for i in self.value(key))

        self._syncs.append(lambda: label.setText(f"{title}: {chosen() or '–'}"))
        self._says[part].append(lambda: f"{title}: {chosen()}" if self.value(key) else "")

    def _pick(self, key: str, title: str, names: dict[int, str]) -> None:
        t, chosen = self.t, list(self.value(key))
        place = {tag: i for i, tag in enumerate(ff.POPULAR_TAGS)} if key != "cats_all" else {}
        ids = sorted(set(names) | set(chosen), key=lambda i: (i not in chosen, place.get(i, len(place)),
                                                              names.get(i, "").casefold(), i))
        dialog = PickDialog(title, [(i, names.get(i, f"#{i}")) for i in ids], chosen, self.win,
                            name_of(t, "free_skipped_search") + " …", "OK", plain(t("free_reload_cancel")))
        if dialog.exec():
            self.change(key, dialog.chosen())
            self.sync()

    # -- the panel ------------------------------------------------------------------------------------------
    def _build(self) -> None:
        t, engine = self.t, self.win.live.engine
        self._part("kinds", "ss_kinds")
        self._ticks("kinds", "kinds", {k: plain(t(f"ss_kind_{k}")) for k in KIND_CHOICES})

        self._part("price", "ss_col_price", "ss_sort_ach")
        self._range("price", "ss_price", "price_min", "price_max")
        self._range("price", "ss_discount_min", "discount_min")
        self._range("price", "ss_ach", "ach_min", "ach_max")
        self._range("price", "ss_sort_ppa", "", "ppa_max")
        self._switch("price", "free", "ss_free", TRI_TEXTS)
        self._switch("price", "f2p", "ss_f2p", TRI_TEXTS)

        self._part("reviews", "ss_col_reviews", "ss_col_released")
        self._range("reviews", "ss_reviews_min", "reviews_min")
        self._range("reviews", "ss_votes_min", "votes_min")
        self._range("reviews", "ss_year", "year_from", "year_to")
        self._switch("reviews", "soon", "ss_soon", TRI_TEXTS)

        self._part("mine", "ss_col_owned", "ss_cards")
        self._switch("mine", "owned", "ss_owned", TRI_TEXTS)
        self._switch("mine", "cards", "ss_cards", TRI_TEXTS)

        self._part("platforms", "ss_platforms", "ss_col_beat")
        self._ticks("platforms", "platforms", {p: plain(t(f"ss_plat_{p}")) for p in PLATFORMS})
        self._switch("platforms", "deck", "ss_deck", DECK_TEXTS)
        self._switch("platforms", "proton", "ss_proton", PROTON_TEXTS)
        self._range("platforms", "ss_beat", "beat_min", "beat_max")
        self._switch("platforms", "vr", "ss_vr", TRI_TEXTS)

        fold = self._part("tags", "ss_col_tags", "ss_col_dev")
        self._picker("tags", "tags_all", "ss_tags_all", lambda: engine.tags.tags)
        self._picker("tags", "tags_none", "ss_tags_none", lambda: engine.tags.tags)
        self._picker("tags", "cats_all", "ss_cats_all", lambda: engine.tags.cats)
        for key in ("dev", "pub"):
            name = name_of(t, f"ss_{key}")
            self._label(fold, name)
            fold.lay.addWidget(self._edit(key, fold, name))
            self._says["tags"].append(lambda k=key, n=name: f"{n} {self.value(k)}" if self.value(k) else "")

        fold = self._part("sort", "ss_sort")
        self._choice(fold, "sort", {k: f"ss_sort_{k}" for k in ss.SORTS})
        self._check(fold, "desc", "ss_desc")
        self._check(fold, "needs_details", "ss_needs_details")

        fold = self._part("look", "ss_options")
        self._number(fold, "store_search_limit", "ss_opt_limit", 1_000_000, 1000)
        self._check(fold, "store_search_live", "ss_opt_live")
        self._number(fold, "store_search_delay_ms", "ss_opt_delay", 5000, 100)
        self._choice(fold, "store_search_double", {k: f"ss_dbl_{k}" for k in ss.DOUBLE_ACTIONS}, "ss_opt_double")
        self._check(fold, "store_search_mark_owned", "ss_opt_mark_owned")
        self._number(fold, "store_search_tag_count", "ss_opt_tag_count", 20)
        self._number(fold, "store_search_facts_limit", "ss_opt_facts_limit", 5000, 50, 10)
        self._number(fold, "proton_cache_days", "ss_opt_proton_days", 365, 1, 1)
        self._number(fold, "proton_pause_ms", "ss_opt_proton_pause", 5000, 100, 100)
        self.cheap = self._option_edit(fold, "store_search_cheap_max", "ss_opt_cheap_max",
                                       lambda text: ss._num(text) or 1.0)
        self.language = self._option_edit(fold, "store_search_tag_language", "ss_opt_tag_lang", str)
        self._button(fold, "ss_tags_refresh", lambda: self.win.live.post(lambda: engine.refresh_tags(force=True)),
                     FIF.SYNC)
        self._button(fold, "ss_opt_columns", self.pick_columns, FIF.TILES)

    def _option_edit(self, fold: Fold, key: str, text: str, read: Callable[[str], Any]) -> LineEdit:
        self._label(fold, name_of(self.t, text))
        box = LineEdit(fold)
        box.setAccessibleName(name_of(self.t, text))

        def done() -> None:
            raw = type("Raw", (), {key: read(box.text().strip())})
            self.change(key, ss.options_from(raw)[key])     # brings it into its allowed range
            box.setText(number_text(self.value(key)))

        box.editingFinished.connect(done)
        self._syncs.append(lambda: None if box.hasFocus() else box.setText(number_text(self.value(key))))
        fold.lay.addWidget(box)
        return box

    def pick_columns(self) -> None:
        t, order = self.t, list(ss.COLUMNS)
        chosen = {order.index(c) for c in self.s.store_search_columns if c in order}
        dialog = PickDialog(name_of(t, "ss_opt_columns"),
                            [(i, column_name(t, c)) for i, c in enumerate(order) if c != "name"], chosen, self.win,
                            name_of(t, "free_skipped_search") + " …", "OK", plain(t("free_reload_cancel")))
        if dialog.exec():
            picked = {order[i] for i in dialog.chosen()} | {"name"}
            self.change("store_search_columns", [c for c in order if c in picked])

    # -- showing ----------------------------------------------------------------------------------------------
    def sync(self) -> None:
        super().sync()
        self._hints()

    def _hints(self) -> None:
        """A closed part still says which of its filters are on."""
        for key, says in self._says.items():
            fold = self.folds[key]
            fold.say("" if not fold.body.isHidden() else " · ".join(text for text in (say() for say in says) if text))
