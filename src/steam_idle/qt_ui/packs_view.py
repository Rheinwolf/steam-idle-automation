"""Store search, page "Packs" (v4.5.4): every bundle and package with its price per game (rules in :mod:`bundles`)."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from dataclasses import replace
from typing import Any, Callable, Optional

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, ComboBox, FluentIcon as FIF, PrimaryPushButton, PushButton,
                                RoundMenu, SearchLineEdit)

from .. import bundles, bundles_view as view, cart, config as cfg, engine_packages, steam_packages
from ..engine_catalog import num
from ..i18n import steam_language
from ..library import own_appids
from .cart_bar import CartBar, mark_column
from .common import TextDialog, guard_wheel, in_background, mnemonic_safe, plain, tell
from .side_panel import name_of
from .store_filters import StorePanel
from .tables import Column, ListTable, ZoomBar
from .tool_dialogs import GREEN

SORT_TEXTS = {k: view.HEADS[k] for k in bundles.SORTS}
CART_OPTIONS = frozenset({"cart_max_items"})


class PacksPanel(StorePanel):
    """Filters of the packs, and the options of the pack list and the cart."""
    OPEN_KEY = "qt_packs_open"
    QUERY = bundles.Query
    QUERY_KEY = "bundles_query"

    def _build(self) -> None:
        t = self.t
        self._part("price", "ss_kind_game", "ss_col_price")
        self._range("price", "bd_min_games", "min_games")
        self._range("price", "bd_max_price", "", "max_price")
        self._range("price", "bd_max_per", "", "max_per_game")
        self._range("price", "ss_discount_min", "min_discount")
        self._part("reviews", "ss_col_reviews")
        self._range("reviews", "ss_reviews_min", "min_reviews")
        self._range("reviews", "ss_votes_min", "min_votes")
        fold = self._part("mine", "bd_owned", "ss_col_kind")
        self._choice(fold, "owned", {k: f"bd_owned_{k}" for k in bundles.OWNED}, "bd_owned")
        self._choice(fold, "kind", {k: "ss_tri_any" if k == "any" else f"bd_kind_{k}" for k in bundles.KINDS}, "ss_col_kind")
        self._check(fold, "adult", "bd_adult")
        fold = self._part("sort", "ss_sort")
        self._choice(fold, "sort", SORT_TEXTS)
        self._check(fold, "desc", "ss_desc")

        fold = self._part("list", "ss_options")
        self._check(fold, "bundles_auto", "bd_opt_auto")
        for key, text, step in (("bundles_cache_hours", "bd_opt_hours", 1), ("bundles_full_days", "bd_opt_full", 1),
                                ("bundles_pause_ms", "bd_opt_pause", 250), ("bundles_limit", "ss_opt_limit", 1000)):
            low, high = bundles.LIMITS[key][1:]
            self._number(fold, key, text, high, step, low)
        self._choice(fold, "bundles_double", {"store": "ss_dbl_store", "content": "bd_dbl_content", "mark": "bd_dbl_mark",
                                              "steamdb": "ss_dbl_steamdb"}, "ss_opt_double")

        fold = self._fold("cart", plain(t("cart_title")))
        self._says["cart"] = []
        self._check(fold, "cart_confirm", "cart_opt_confirm")
        self._check(fold, "cart_unmark", "cart_opt_unmark")
        self._number(fold, "cart_warn_total", "cart_opt_warn", 10000, 10)
        for key, text, step in (("cart_max_items", "cart_opt_max", 10), ("cart_batch", "cart_opt_batch", 1),
                                ("cart_pause_ms", "cart_opt_pause", 250)):
            low, high = cart.LIMITS[key][1:]
            self._number(fold, key, text, high, step, low)
        self._choice(fold, "cart_open", {k: f"cart_open_{k}" for k in cart.OPEN}, "cart_opt_open")


class PacksView(QWidget):
    moved = Signal(int, int, int)       # from the thread that asks Steam

    def __init__(self, win, page: QWidget, bar: CartBar) -> None:
        super().__init__(page)
        self.win, self.t, self.bar = win, win.t, bar
        self.shelf: Optional[bundles.Shelf] = None
        self.hits: list[bundles.Hit] = []
        self.failed = self._progress = ""
        self._stop: Optional[list[bool]] = None     # set while Steam is being asked
        self._reading = self._filling = False
        self._gen = 0
        t = self.t
        outer = QHBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)
        root.addWidget(self._caption(t("bd_hint")))

        row = QHBoxLayout()
        row.setSpacing(8)
        self.presets = ComboBox(self)
        self.presets.setMinimumWidth(240)
        self.presets.setPlaceholderText(name_of(t, "ss_presets"))
        self.presets.setAccessibleName(name_of(t, "ss_presets"))
        self.presets.addItems([plain(t(f"bd_preset_{k}")) for k in bundles.PRESETS])
        self.presets.setCurrentIndex(-1)
        self.presets.activated.connect(lambda i: self.use(bundles.preset_query(list(bundles.PRESETS)[i]), keep=True))
        guard_wheel(self.presets)
        row.addWidget(self.presets, 1)
        self.line = SearchLineEdit(self)
        self.line.setPlaceholderText(name_of(t, "bd_text") + " …")
        self.line.textChanged.connect(self._typed)
        self.line.returnPressed.connect(self.run)
        self.line.searchButton.clicked.connect(self.run)
        row.addWidget(self.line, 1)
        reset = PushButton(FIF.CANCEL, mnemonic_safe(name_of(t, "ss_reset")), self)
        reset.clicked.connect(lambda _c=False: self.use(bundles.Query()))
        row.addWidget(reset)
        self.load_btn = PrimaryPushButton(FIF.DOWNLOAD, "", self)
        self.load_btn.clicked.connect(lambda _c=False: self.load_clicked())
        row.addWidget(self.load_btn)
        root.addLayout(row)
        row = QHBoxLayout()
        self.state = self._caption("")
        row.addWidget(self.state, 1)
        row.addWidget(ZoomBar(win, self))
        root.addLayout(row)

        self.keys = ("mark", *bundles.COLUMNS)
        number = lambda n: num(t, n)  # noqa: E731
        self.list = ListTable(
            [mark_column(bar, lambda h: h.pack.key),
             *(Column(t(view.HEADS[c]), lambda h, c=c: view.cell(t, h, c, number), 0 if c == "name" else view.WIDTHS[c] + 8,
                      right=c not in ("name", "kind"), color=lambda h: GREEN if h.pack.key in bar.marks else "")
               for c in bundles.COLUMNS)],
            lambda h: h.pack.key, t, self, on_header=self._header_clicked)
        self.table = self.list.table
        self.list.show_marks(0)
        self.list.marked.connect(lambda rows, extend: bar.tick([cart.of_pack(h.pack) for h in rows], extend))
        self.list.activated.connect(lambda h: self.do(self.win.settings.bundles_double, h.pack))
        self.list.menu.connect(lambda h, pos: self.row_menu(h).exec(pos))
        root.addWidget(self.list, 1)
        outer.addLayout(root, 1)
        self.panel = PacksPanel(self, win)
        self.panel.filtered.connect(self._filtered)
        self.panel.looked.connect(self._looked)
        outer.addWidget(self.panel)
        self._wait = QTimer(self, singleShot=True)
        self._wait.timeout.connect(self.run)
        self.moved.connect(self._moved)
        win.live.packages.connect(self._follow)
        self._show_query(self.panel.query)
        self._show_state()

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def apply_look(self) -> None:
        self.list.apply_look(self.win.settings)
        self.panel.apply_look()

    # -- loading ---------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        """Reads the stored list once, then asks Steam if it is too old."""
        super().showEvent(e)
        self.panel.sync()
        if self.shelf is not None and (self.shelf.current or self._stop is not None):
            self.run()
            self._auto()
        elif not self._reading:
            self._load_shelf()

    def _load_shelf(self) -> None:
        self._reading = True
        folder, settings = cfg.CACHE_DIR, replace(self.win.settings)
        in_background(self, lambda: steam_packages.shelf(folder, settings), self._read)

    def _follow(self, _status: Any) -> None:
        """The package catalog (v4.6.2) has news for the list on show."""
        if self.isVisible() and self.shelf is not None:
            if not self.shelf.current and self._stop is None and not self._reading:
                self._load_shelf()
            else:
                self._show_state()

    def _read(self, answer: Any) -> None:
        self._reading = False
        self.shelf = bundles.Shelf() if isinstance(answer, Exception) else answer
        self.run()
        self._auto()

    def _auto(self) -> None:
        s = self.win.settings
        if s.bundles_auto and not s.pkgs_on and not self.failed and self.shelf.due(s.bundles_cache_hours):
            self.load()

    def load_clicked(self) -> None:
        if self._stop is not None:
            self._stop[0] = True
        elif self.win.settings.pkgs_on:             # v4.6.2: the package catalog provides the list
            engine = self.win.live.engine
            if engine.packages.status.state == steam_packages.RUNNING:
                engine.packages.pause()
            else:
                engine.post(engine.start_packages)
        elif self.shelf is not None:
            self.load(force=not self.shelf.walk)

    def load(self, force: bool = False) -> None:
        if self._stop is not None or self.shelf is None:
            return
        shelf, settings, path = self.shelf, replace(self.win.settings), cfg.CACHE_DIR / bundles.CACHE_FILE
        language, stop = steam_language(self.t.language), [False]
        self._stop, self.failed, self._progress = stop, "", ""
        self.win.live.engine.stop_tools["packs"] = (lambda: stop.__setitem__(0, True), lambda: self._stop is stop)
        self._show_state()

        def moved(done: int, total: int, found: int) -> None:
            with contextlib.suppress(RuntimeError):      # the window is gone
                self.moved.emit(done, total, found)

        def done(answer: Any) -> None:
            self._stop, self._progress = None, ""
            self.failed = answer.__class__.__name__ if isinstance(answer, Exception) else answer
            if self.failed:
                self.win.live.engine.log(self.t("bd_failed", error=self.failed))
            self.run()
        in_background(self, lambda: bundles.refresh(path, shelf, settings, language=language, force=force,
                                                    on_progress=moved, should_stop=lambda: stop[0]), done)

    def _moved(self, done: int, total: int, found: int) -> None:
        if self._stop is not None:
            self._progress = self.t("bd_loading", done=done, total=total, n=num(self.t, found))
            if done == 1 or done % 20 == 0:
                self.run()          # there is more to find now
            self._show_state()

    # -- searching -------------------------------------------------------------------------------
    def _typed(self, text: str) -> None:
        if not self._filling:
            self.panel.query.text = text.strip()
            self._filtered(True)

    def _filtered(self, typed: bool) -> None:
        s = self.win.settings
        if not typed:
            self.run()
        elif s.store_search_live:
            self._wait.start(max(0, s.store_search_delay_ms))

    def use(self, query: bundles.Query, keep: bool = False) -> None:
        if not keep:
            self.presets.setCurrentIndex(-1)
        self._show_query(query)
        self.run()

    def _show_query(self, query: bundles.Query) -> None:
        self._filling = True
        self.line.setText(query.text)
        self._filling = False
        self.panel.set_query(query)
        self._indicator()

    def run(self) -> None:
        """Search on a helper thread; an older search that still runs is dropped."""
        self._wait.stop()
        query = bundles.Query.from_dict(self.panel.query.to_dict())
        self.win.set_option("bundles_query", query.to_dict())
        self._indicator()
        if self.shelf is None:
            return
        self._gen += 1
        gen, packs, owned = self._gen, self.shelf.packs, own_appids(self.win.live.engine.games or [])

        def done(answer: Any) -> None:
            if gen == self._gen:
                if isinstance(answer, Exception):
                    self.failed = answer.__class__.__name__
                else:
                    self.hits = answer
                self._show_hits()
        in_background(self, lambda: bundles.search(packs, query, owned), done)

    def _show_hits(self) -> None:
        limit = self.win.settings.bundles_limit
        self.list.set_rows(self.hits[:limit] if limit else self.hits)
        self._show_state()

    def _show_state(self) -> None:
        t, shelf, limit, parts = self.t, self.shelf, self.win.settings.bundles_limit, []
        if shelf is not None and shelf.packs:
            parts.append(t("bd_state", hits=num(t, len(self.hits)), n=num(t, len(shelf.packs)),
                           when=view.day(shelf.fetched, clock=True) or "…"))
            if 0 < limit < len(self.hits):
                parts.append(t("bd_shown", n=num(t, limit)))
        elif self._stop is None:
            parts.append(t("bd_first"))
        if self._stop is not None:
            parts.append(self._progress or t("ss_searching"))
        elif self.failed:
            parts.append(t("bd_failed", error=self.failed))
        button = "xt_stop" if self._stop is not None else "bd_refresh" if shelf is not None and shelf.fetched else "bd_load"
        if self.win.settings.pkgs_on and self._stop is None:
            status = self.win.live.engine.packages.status
            parts.append(engine_packages.pack_state(t, status))
            button = engine_packages.pack_button(status)
        self.state.setText(" · ".join(parts))
        self.load_btn.setText(mnemonic_safe(plain(t(button))))

    def _looked(self, key: str) -> None:
        if key == "bundles_limit":
            self._show_hits()
        elif key in CART_OPTIONS:
            self.bar.name_buttons()

    # -- sorting ---------------------------------------------------------------------------------
    def _header_clicked(self, column: int) -> None:
        """Sorts every hit, not only the rows on show. A second click turns the order around."""
        key, q = self.keys[column], self.panel.query
        if key in bundles.SORTS:
            q.desc = not q.desc if q.sort == key else key in bundles.HIGH_FIRST
            q.sort = key
            self.panel.sync()
            self.run()
        self._indicator()

    def _indicator(self) -> None:
        q = self.panel.query
        self.table.horizontalHeader().setSortIndicator(
            self.keys.index(q.sort), Qt.SortOrder.DescendingOrder if q.desc else Qt.SortOrder.AscendingOrder)

    # -- rows ------------------------------------------------------------------------------------
    def do(self, action: str, pack: bundles.Pack) -> None:
        if action == "content":
            self.show_content(pack)
        elif action == "mark":
            self.bar.tick([cart.of_pack(pack)])
        elif action == "steamdb":
            webbrowser.open(f"https://steamdb.info/{pack.kind}/{pack.id}/")
        else:
            webbrowser.open(pack.url)

    def row_menu(self, h: bundles.Hit) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)

        def add(icon, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        add(FIF.SHOPPING_CART, "cart_unmark" if h.pack.key in self.bar.marks else "cart_mark", lambda: self.do("mark", h.pack))
        add(FIF.VIEW, "bd_ctx_content", lambda: self.do("content", h.pack))
        add(FIF.GLOBE, "ss_ctx_store", lambda: self.do("store", h.pack))
        add(FIF.LINK, "ss_ctx_steamdb", lambda: self.do("steamdb", h.pack))
        menu.addSeparator()
        add(FIF.COPY, "ss_ctx_copy_name", lambda: QApplication.clipboard().setText(h.pack.name))
        return menu

    def show_content(self, pack: bundles.Pack) -> None:
        t, mine, language = self.t, own_appids(self.win.live.engine.games or []), steam_language(self.t.language)

        def done(answer: Any) -> None:
            if isinstance(answer, Exception):
                tell(self.win, t("cart_err_network", error=str(answer)), error=True)
                return
            TextDialog(t("bd_content_title", name=pack.name), view.content_text(t, answer, mine), self.win,
                       plain(t("ss_close"))).exec()
        in_background(self, lambda: bundles.contents(pack, language=language), done)
