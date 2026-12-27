"""Store search: the whole Steam catalog as a list, searched offline (rules in :mod:`steam_idle.store_search`)."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QFileDialog, QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, ComboBox, FluentIcon as FIF, PrimaryPushButton, PushButton,
                                RoundMenu, SearchLineEdit, SegmentedWidget, TitleLabel, ToggleButton)

from .. import beat_times, bundles, cart, catalog, config as cfg, game_facts, protondb, store_search as ss
from ..engine_catalog import CatalogStatus, num
from ..library import own_appids
from .cart_bar import CartBar, mark_column
from .common import NameDialog, TextDialog, add_tabs, guard_wheel, in_background, mnemonic_safe, plain, tell
from .packs_view import PacksView
from .side_panel import Panels, RoomForList, name_of
from .store_filters import KIND_CHOICES, StorePanel
from .tables import Column, ListTable, ZoomBar
from .tool_dialogs import AMBER, GREEN, GREY

GAMES, PACKS = "games", "packs"
ROW_KINDS = KIND_CHOICES + ("no_store", "unknown")     # singular names in the list ("Game", not "Games")
WIDTHS = {"appid": 86, "name": 0, "kind": 88, "ach": 70, "price": 98, "orig": 98, "discount": 76, "ppa": 86,
          "reviews": 96, "votes": 88, "released": 104, "platforms": 116, "deck": 66, "beat": 148, "proton": 118, "cards": 74, "tags": 200,
          "dev": 150, "pub": 150, "owned": 70}
RIGHT = {"appid", "ach", "price", "orig", "discount", "ppa", "reviews", "votes", "beat"}
UNSORTED = {"mark", "platforms", "cards", "tags"}
HIGH_FIRST = {"ach", "discount", "reviews", "votes", "released", "proton", "owned"}
POINT_LANGUAGES = {"en", "ja", "zh-CN", "zh-TW", "ko", "hi"}     # 0.99 €, everywhere else 0,99 €
DECK_SIGNS = {3: "✔", 2: "◐", 1: "✖"}


@dataclass
class Found:
    result: ss.Result
    upgrading: int      # apps whose search fields are still being fetched
    facts: game_facts.GameFacts


class RowText:
    """What the cells of a hit say."""

    def __init__(self, win) -> None:
        self.win, self.t = win, win.t
        self.comma = win.t.language not in POINT_LANGUAGES

    def text(self, key: str) -> Callable[[ss.Hit], str]:
        return getattr(self, key)

    def color(self, h: ss.Hit) -> str:
        if h.owned and self.win.settings.store_search_mark_owned:
            return GREEN
        return AMBER if h.app.coming_soon else GREY if h.app.kind == catalog.KIND_NO_STORE else ""

    def appid(self, h): return str(h.appid)
    def name(self, h): return h.app.name or f"App {h.appid}"
    def ach(self, h): return "" if h.app.achievements is None else num(self.t, h.app.achievements)
    def orig(self, h): return ss.fmt_price(h.app.orig if h.app.orig >= 0 else h.app.price, self.comma)
    def discount(self, h): return f"-{h.app.discount} %" if h.app.discount else ""
    def ppa(self, h): return "" if h.ppa is None else ss.fmt_ppa(h.ppa, self.comma)
    def reviews(self, h): return "" if h.app.rv_pct < 0 else f"{h.app.rv_pct} %"
    def votes(self, h): return num(self.t, h.app.rv_count) if h.app.rv_count else ""
    def released(self, h): return self.t("ss_soon_short") if h.app.coming_soon else ss.fmt_date(h.app.released)
    def platforms(self, h): return ss.platforms_text(h.app.platforms)
    def deck(self, h): return DECK_SIGNS.get(h.app.deck, "")
    def beat(self, h): return ss.beat_text(h.beat, self.comma)
    def proton(self, h): return "" if h.proton is None else self.t(f"proton_{h.proton.tier}")
    def cards(self, h): return "✔" if h.app.cards else ""
    def dev(self, h): return h.app.dev
    def pub(self, h): return h.app.pub
    def owned(self, h): return "✔" if h.owned else ""

    def kind(self, h) -> str:
        name = h.app.kind_name
        return self.t(f"ss_row_kind_{name}") if name in ROW_KINDS else name

    def price(self, h) -> str:
        return self.t("ss_f2p_short") if h.app.free and h.app.price < 0 else ss.fmt_price(h.app.price, self.comma)

    def tags(self, h) -> str:
        names = self.win.live.engine.tags
        return ", ".join(names.tag_name(i) for i in h.app.tags[:self.win.settings.store_search_tag_count])


class StorePage(QWidget):
    facts_moved = Signal(int, int)      # from the thread that asks ProtonDB

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("store")
        self.win, self.t = win, win.t
        self.hits: list[ss.Hit] = []          # every hit, the list may show fewer
        self.found: Optional[Found] = None
        self.status = CatalogStatus()
        self._gen = 0
        self._owned: Optional[set[int]] = None
        self._filling = False
        self._facts_stop: Optional[list[bool]] = None     # set while playthrough times and ratings are being loaded
        t, s = self.t, win.settings

        whole = QVBoxLayout(self)
        whole.setContentsMargins(28, 20, 28, 16)
        whole.setSpacing(8)
        self.games_view = QWidget(self)
        outer = QHBoxLayout(self.games_view)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)

        top = QHBoxLayout()
        top.setSpacing(8)
        top.addWidget(TitleLabel(plain(t("ss_tab")), self))
        top.addSpacing(12)
        self.switch = SegmentedWidget(self)
        top.addWidget(self.switch)
        top.addStretch(1)
        self.help_btn = self._button(FIF.HELP, "ss_help_btn", self.show_help)
        top.addWidget(self.help_btn)
        self.export_btn = self._button(FIF.SAVE_AS, "ss_export", self.export)
        top.addWidget(self.export_btn)
        self.filter_btn = ToggleButton(FIF.FILTER, t("qt_filter"), self)
        self.filter_btn.setChecked(bool(s.qt_store_panel))
        self.filter_btn.toggled.connect(self._panel_toggled)
        top.addWidget(self.filter_btn)
        whole.addLayout(top)

        row = QHBoxLayout()
        row.setSpacing(8)
        self.presets = ComboBox(self)
        self.presets.setMinimumWidth(300)
        self.presets.setPlaceholderText(name_of(t, "ss_presets"))
        self.presets.setAccessibleName(name_of(t, "ss_presets"))
        self.presets.activated.connect(self.use_preset)
        guard_wheel(self.presets)
        row.addWidget(self.presets, 1)
        self.save_btn = self._button(FIF.SAVE, "ss_preset_save", self.ask_preset_name)
        self.delete_btn = self._button(FIF.DELETE, "ss_preset_delete", self.delete_preset)
        row.addWidget(self.save_btn)
        row.addWidget(self.delete_btn)
        root.addLayout(row)

        row = QHBoxLayout()
        row.setSpacing(8)
        self.line = SearchLineEdit(self)
        self.line.setPlaceholderText(plain(t("ss_line")).rstrip(" :") + " …")
        self.line.textChanged.connect(self._typed_line)
        self.line.returnPressed.connect(lambda: self.run())
        self.line.searchButton.clicked.connect(lambda: self.run())
        row.addWidget(self.line, 1)
        self.search_btn = PrimaryPushButton(FIF.SEARCH, plain(t("ss_search")), self)
        self.search_btn.clicked.connect(lambda: self.run())
        row.addWidget(self.search_btn)
        row.addWidget(self._button(FIF.CANCEL, "ss_reset", self.reset))
        root.addLayout(row)
        root.addWidget(self._caption(t("ss_line_hint")))

        row = QHBoxLayout()
        row.setSpacing(8)
        self.info = self._caption("")
        row.addWidget(self.info, 1)
        self.facts_btn = self._button(FIF.CLOUD_DOWNLOAD, "ss_facts_btn", self.load_facts)
        row.addWidget(self.facts_btn)
        row.addWidget(ZoomBar(win, self))
        self.catalog_btn = PrimaryPushButton(FIF.DOWNLOAD, plain(t("ss_catalog_on")), self)
        self.catalog_btn.clicked.connect(self.enable_catalog)
        row.addWidget(self.catalog_btn)
        root.addLayout(row)
        self.state = self._caption("")
        root.addWidget(self.state)

        self.cells = RowText(win)
        self.cart = CartBar(win, self, self.shown_marks)
        self.keys = ("mark", *ss.COLUMNS)
        self.list = ListTable([mark_column(self.cart, lambda h: f"{cart.APP}:{h.appid}"),
                               *(Column(t(f"ss_col_{k}"), self.cells.text(k), WIDTHS[k], right=k in RIGHT,
                                      color=self.cells.color) for k in ss.COLUMNS)],
                              lambda h: h.appid, t, self, on_header=self._header_clicked)
        self.table = self.list.table
        self.list.show_pictures(win.pictures, self.keys.index("name"), lambda h: h.appid)
        self.list.show_marks(0)
        self.list.marked.connect(lambda rows, extend: self.cart.tick([cart.of_app(h.appid, h.app) for h in rows], extend))
        self.list.activated.connect(self.activate)
        self.list.menu.connect(lambda hit, pos: self.row_menu(hit).exec(pos))
        root.addWidget(self.list, 1)
        win.sizes.add("store", self, self.list.room, self.list.table)

        outer.addLayout(root, 1)
        self.panel = StorePanel(self, win)
        self.panel.setVisible(self.filter_btn.isChecked())
        self.packs = PacksView(win, self, self.cart)
        win.sizes.add("packs", self, self.packs.list.room, self.packs.list.table)
        self.packs.panel.setVisible(self.filter_btn.isChecked())
        self.views = QStackedWidget(self)
        self.views.addWidget(self.games_view)
        self.views.addWidget(self.packs)
        whole.addWidget(self.views, 1)
        whole.addWidget(self.cart)
        self.cart.changed.connect(self.list.repaint_rows)
        self.cart.changed.connect(self.packs.list.repaint_rows)
        add_tabs(self.switch, ((GAMES, plain(t("ss_kind_game"))), (PACKS, plain(t("bd_tab_packs")))), self.show_view)
        self.switch.setCurrentItem(GAMES)
        self.room = RoomForList(self, Panels((self.panel, self.packs.panel)), self.filter_btn)
        self.panel.filtered.connect(self._filtered)
        self.panel.looked.connect(self._looked)
        outer.addWidget(self.panel)
        self._wait = QTimer(self, singleShot=True)
        self._wait.timeout.connect(self.run)

        self._fill_presets()
        self._show_query(self.panel.query)
        self._columns()
        win.live.catalog.connect(self.on_catalog)
        win.live.library.connect(lambda _games: self._library())
        win.live.tags.connect(lambda _x: self.table.viewport().update())
        self.apply_look()
        self._name_facts_btn()
        self.facts_moved.connect(lambda done, total: self.state.setText(t("fx_loading", done=done, total=total)))
        self._show_info()

    # -- building blocks ---------------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any]) -> PushButton:
        btn = PushButton(icon, mnemonic_safe(name_of(self.t, key)), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def apply_look(self) -> None:
        self.list.apply_look(self.win.settings)
        self.panel.apply_look()
        self.packs.apply_look()

    # -- games or packs ------------------------------------------------------------------------------------
    @property
    def on_packs(self) -> bool:
        return self.views.currentWidget() is self.packs

    def show_view(self, name: str) -> None:
        self.switch.setCurrentItem(name)
        self.views.setCurrentWidget(self.packs if name == PACKS else self.games_view)
        self.export_btn.setVisible(name == GAMES)
        self.help_btn.setVisible(name == GAMES)

    def find_packs(self, appid: int) -> None:
        """Which packs hold this game?"""
        self.packs.use(bundles.Query(text=f"app:{appid}", owned="any", min_games=None, adult=True))
        self.show_view(PACKS)

    def shown_marks(self) -> list[cart.Mark]:
        """What "mark everything shown" means right now. Games that are already owned stay out."""
        if self.on_packs:
            return [cart.of_pack(h.pack) for h in self.packs.list.model.rows()]
        return [cart.of_app(h.appid, h.app) for h in self.list.model.rows() if not h.owned]

    def _panel_toggled(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.packs.panel.setVisible(on)
        self.win.set_option("qt_store_panel", bool(on))

    def _columns(self) -> None:
        wanted = self.win.settings.store_search_columns
        self.list.show_columns(lambda i: self.keys[i] in ("mark", "name") or self.keys[i] in wanted)

    # -- the catalog ---------------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.panel.sync()
        self._show_info()
        if self.win.settings.catalog_cache:
            engine = self.win.live.engine
            self.win.live.post(engine.open_catalog)
            self.win.live.post(engine.refresh_tags)
            if self.found is None:
                self.run()

    def enable_catalog(self) -> None:
        self.win.set_option("catalog_cache", True)
        self.win.flush()
        self._show_info()
        self.win.live.post(self.win.live.engine.open_catalog)
        self.run()

    def on_catalog(self, status: CatalogStatus) -> None:
        before, self.status = self.status, status
        self._show_info()
        if self.isVisible() and (status.ready and not before.ready or before.running and not status.running):
            self.run(keep_place=True)      # there is something (new) to find

    def _library(self) -> None:
        if self.isVisible() and self.found is not None and self._owned != self._own_games():
            self.run(keep_place=True)

    def _own_games(self) -> set[int]:
        return own_appids(self.win.live.engine.games or [])

    def _show_info(self) -> None:
        t, on = self.t, bool(self.win.settings.catalog_cache)
        self.catalog_btn.setVisible(not on)
        parts = [t("ss_need_catalog")] if not on else []
        if on and (not self.status.ready or self.status.running or self.status.loading):
            parts.append(self.status.line)
        if on and self.found is not None and self.found.upgrading:
            parts.append(t("ss_upgrading", n=num(t, self.found.upgrading)))
        self.info.setText("\n".join(p for p in parts if p))
        self.info.setVisible(bool(self.info.text()))
        self.export_btn.setEnabled(bool(self.hits))
        self.facts_btn.setVisible(on)
        self.facts_btn.setEnabled(self.found is not None)

    # -- searching --------------------------------------------------------------------------------------------
    def _typed_line(self, text: str) -> None:
        if not self._filling:
            self.panel.query.text = text.strip()
            self._filtered(True)

    def _filtered(self, typed: bool) -> None:
        s = self.win.settings
        if not typed:
            self.run()
        elif s.store_search_live:
            self._wait.start(max(0, s.store_search_delay_ms))

    def run(self, keep_place: bool = False) -> None:
        """Search on a helper thread; an older search that still runs is dropped."""
        self._wait.stop()
        if not self.win.settings.catalog_cache:
            self._show_info()
            return
        self._gen += 1
        gen, engine = self._gen, self.win.live.engine
        query = ss.Query.from_dict(self.panel.query.to_dict())
        self.win.set_option("store_search_query", query.to_dict())
        owned, settings = self._own_games(), replace(self.win.settings)
        self._owned = owned
        self.state.setText(self.t("ss_searching"))
        self._mark_sorted()

        def work() -> Optional[Found]:
            cat = engine.catalog
            if cat is None:
                return None
            facts = game_facts.load(cfg.CACHE_DIR, cfg.DATA_DIR, settings)
            result = ss.search(cat, query, owned, engine.tags, should_stop=lambda: gen != self._gen, facts=facts)
            old = sum(1 for a in list(cat.core.values())
                      if a.kind is not None and a.kind >= 0 and a.dv < catalog.DETAILS_VERSION)
            return Found(result, old, facts)

        self.win.live.study(work, self, lambda answer: self._answer(gen, answer, keep_place))

    def _answer(self, gen: int, answer: Any, keep_place: bool) -> None:
        if gen != self._gen:
            return
        if isinstance(answer, Exception):
            self.state.setText(self.t("ss_failed", error=str(answer)))
            return
        if answer is None:
            self.state.setText("")
            return
        self.found, self.hits = answer, answer.result.hits
        self._show_hits(keep_place)
        self._show_info()

    def _show_hits(self, keep_place: bool = False) -> None:
        limit = self.win.settings.store_search_limit
        self.list.set_rows(self.hits[:limit] if limit > 0 else self.hits)
        if not keep_place:
            self.table.scrollToTop()
        self._show_state()

    def _show_state(self) -> None:
        if self.found is None:
            return
        t, res, limit = self.t, self.found.result, self.win.settings.store_search_limit
        parts = [t("ss_status", hits=num(t, res.total), apps=num(t, res.searched), sec=f"{res.seconds:.2f}")]
        if 0 < limit < res.total:
            parts.append(t("ss_status_limit", n=num(t, limit)))
        if res.missing_details:
            parts.append(t("ss_status_missing", n=num(t, res.missing_details)))
        if res.warnings:
            parts.append(t("ss_status_unknown", words=" ".join(res.warnings)))
        if res.open_facts:
            parts.append(t("ss_facts_open", n=num(t, ss.open_count(res))))
            if game_facts.BEAT in res.open_facts and not beat_times.has_key(self.win.settings):
                parts.append(t("ss_facts_no_key"))
        self.state.setText(" · ".join(parts))

    # -- playthrough times and ProtonDB ratings ------------------------------------------------------------------
    def load_facts(self) -> None:
        """Ask for the games of this search; a second click stops, what is there stays."""
        t = self.t
        if self._facts_stop is not None:
            self._facts_stop[0] = True
            return
        if self.found is None:
            return
        settings = replace(self.win.settings)
        beat, proton = ss.to_load(self.found.result, self.found.facts, settings.store_search_facts_limit,
                                  beat_times.has_key(settings))
        if not beat and not proton:
            tell(self.win, t("ss_facts_nothing"))
            return
        stop = self._facts_stop = [False]
        self.facts_btn.setText(mnemonic_safe(plain(t("xt_stop"))))
        self.win.live.engine.stop_tools["store-facts"] = (lambda: stop.__setitem__(0, True),
                                                          lambda: self._facts_stop is stop)       # v1.9.7

        def moved(done: int, total: int) -> None:
            with contextlib.suppress(RuntimeError):      # the window is gone
                self.facts_moved.emit(done, total)

        def done(answer: Any) -> None:
            self._facts_stop = None
            self._name_facts_btn()
            errors = {"": str(answer)} if isinstance(answer, Exception) else answer[1]
            if errors:
                names = {game_facts.BEAT: "IGDB", game_facts.PROTON: "ProtonDB"}
                tell(self.win, t("ss_facts_failed", error=", ".join(f"{names.get(k, k)} ({e})".strip()
                                                                    for k, e in errors.items())), error=True)
            elif not stop[0]:
                tell(self.win, t("ss_facts_done", n=num(t, len({*beat, *proton}))))
            self.run(keep_place=True)

        in_background(self, lambda: game_facts.fetch(beat, proton, cfg.CACHE_DIR, cfg.DATA_DIR, settings,
                                                     should_stop=lambda: stop[0], on_progress=moved), done)

    def _name_facts_btn(self) -> None:
        self.facts_btn.setText(mnemonic_safe(plain(self.t("ss_facts_btn"))))
        self.facts_btn.setToolTip(self.t("ss_facts_tip", n=self.win.settings.store_search_facts_limit))

    def _show_query(self, query: ss.Query) -> None:
        self._filling = True
        self.line.setText(query.text)
        self._filling = False
        self.panel.set_query(query)
        self._mark_sorted()

    def reset(self) -> None:
        self.presets.setCurrentIndex(-1)
        self._preset_buttons()
        self._show_query(ss.Query())
        self.run()

    # -- sorting ------------------------------------------------------------------------------------------------
    def _header_clicked(self, column: int) -> None:
        """Sorts every hit, not only the rows on show. A second click turns the order around."""
        key, q = self.keys[column], self.panel.query
        if key in UNSORTED:
            self._mark_sorted()
            return
        if key == "owned":      # no sort of the saved search, only of these hits
            self._own_first = not getattr(self, "_own_first", False)
            self.hits = ss.sort_hits(list(self.hits), "owned", self._own_first)
            self._show_hits()
            self._indicator("owned", self._own_first)
            return
        q.desc = not q.desc if q.sort == key else key in HIGH_FIRST
        q.sort = key
        self.panel.sync()
        self.run()

    def _mark_sorted(self) -> None:
        self._indicator(self.panel.query.sort, self.panel.query.desc)

    def _indicator(self, key: str, desc: bool) -> None:
        self.table.horizontalHeader().setSortIndicator(
            self.keys.index(key) if key in self.keys else -1,
            Qt.SortOrder.DescendingOrder if desc else Qt.SortOrder.AscendingOrder)

    # -- ready-made searches ----------------------------------------------------------------------------------------
    def _fill_presets(self, chosen: str = "") -> None:
        t = self.t
        self.preset_list: list[tuple[str, Any]] = [("builtin", key) for key in ss.PRESETS]
        self.preset_list += [("own", p) for p in self.win.settings.store_search_presets]
        self.presets.blockSignals(True)
        self.presets.clear()
        self.presets.addItems([plain(t(f"ss_preset_{ref}")) if kind == "builtin" else "★ " + ref["name"]
                               for kind, ref in self.preset_list])
        index = next((i for i, (kind, ref) in enumerate(self.preset_list) if kind == "own" and ref["name"] == chosen),
                     -1)
        self.presets.setCurrentIndex(index)
        self.presets.blockSignals(False)
        self._preset_buttons()

    def _preset_buttons(self) -> None:
        i = self.presets.currentIndex()
        self.delete_btn.setVisible(0 <= i < len(self.preset_list) and self.preset_list[i][0] == "own")

    def use_preset(self, index: int) -> None:
        kind, ref = self.preset_list[index]
        self._preset_buttons()
        self._show_query(ss.preset_query(ref, cheap_max=self.win.settings.store_search_cheap_max)
                         if kind == "builtin" else ss.Query.from_dict(ref.get("query")))
        self.run()

    def ask_preset_name(self) -> None:
        t, i = self.t, self.presets.currentIndex()
        old = self.preset_list[i][1]["name"] if i >= 0 and self.preset_list[i][0] == "own" else ""
        dialog = NameDialog(name_of(t, "ss_preset_save").rstrip("… "), name_of(t, "ss_preset_name"), self.win, "OK",
                            plain(t("free_reload_cancel")), old)
        if dialog.exec() and dialog.name():
            self.save_preset(dialog.name())

    def save_preset(self, name: str) -> None:
        presets = [p for p in self.win.settings.store_search_presets if p["name"] != name]
        presets.append({"name": name, "query": self.panel.query.to_dict()})
        self.win.set_option("store_search_presets", presets)
        self._fill_presets(name)
        tell(self.win, self.t("ss_preset_saved", name=name))

    def delete_preset(self) -> None:
        kind, ref = self.preset_list[self.presets.currentIndex()]
        if kind == "own":
            self.win.set_option("store_search_presets", [p for p in self.win.settings.store_search_presets
                                                         if p["name"] != ref["name"]])
            self._fill_presets()

    # -- display options ----------------------------------------------------------------------------------------------
    def _looked(self, key: str) -> None:
        if key == "store_search_columns":
            self._columns()
        elif key == "store_search_limit":
            self._show_hits(keep_place=True)
        elif key == "store_search_facts_limit":
            self._name_facts_btn()
        elif key == "store_search_tag_language":
            engine = self.win.live.engine
            self.win.live.post(lambda: engine.refresh_tags(force=True))
        self.table.viewport().update()

    # -- rows ------------------------------------------------------------------------------------------------------------
    @staticmethod
    def open_store(appid: int) -> None:
        webbrowser.open(f"https://store.steampowered.com/app/{appid}/")

    @staticmethod
    def open_steamdb(appid: int) -> None:
        webbrowser.open(f"https://steamdb.info/app/{appid}/")

    @staticmethod
    def copy(text: str) -> None:
        QApplication.clipboard().setText(text)

    def activate(self, hit: ss.Hit) -> None:
        action = self.win.settings.store_search_double
        if action == "steamdb":
            self.open_steamdb(hit.appid)
        elif action == "copy":
            self.copy(str(hit.appid))
        elif action == "achievements":
            self.win.open_achievements(hit.appid, hit.app.name)
        else:
            self.open_store(hit.appid)

    def row_menu(self, hit: ss.Hit) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)

        def add(icon, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)

        marked = f"{cart.APP}:{hit.appid}" in self.cart.marks
        add(FIF.SHOPPING_CART, "cart_unmark" if marked else "cart_mark",
            lambda: self.cart.tick([cart.of_app(hit.appid, hit.app)]))
        add(FIF.SEARCH, "bd_ctx_find", lambda: self.find_packs(hit.appid))
        menu.addSeparator()
        add(FIF.GLOBE, "ss_ctx_store", lambda: self.open_store(hit.appid))
        add(FIF.LINK, "ss_ctx_steamdb", lambda: self.open_steamdb(hit.appid))
        add(FIF.LINK, "ss_ctx_protondb", lambda: webbrowser.open(protondb.PAGE_URL.format(appid=hit.appid)))
        add(FIF.GAME, "ss_ctx_steam", lambda: QDesktopServices.openUrl(QUrl(f"steam://store/{hit.appid}")))
        if hit.owned and hit.app.achievements:
            add(FIF.CERTIFICATE, "ss_ctx_achievements", lambda: self.win.open_achievements(hit.appid, hit.app.name))
        menu.addSeparator()
        add(FIF.COPY, "ss_ctx_copy_id", lambda: self.copy(str(hit.appid)))
        add(FIF.COPY, "ss_ctx_copy_name", lambda: self.copy(hit.app.name))
        add(FIF.COPY, "ss_ctx_copy_ids", lambda: self.copy("\n".join(str(h.appid) for h in self.hits)))
        return menu

    # -- export, help -----------------------------------------------------------------------------------------------------
    def export(self) -> None:
        target, _kind = QFileDialog.getSaveFileName(self.win, name_of(self.t, "ss_export"), "store-search.csv",
                                                    "CSV (*.csv)")
        if target:
            self.write_csv(Path(target))

    def write_csv(self, path: Path) -> None:
        hits, tags = list(self.hits), self.win.live.engine.tags

        def done(answer: Any) -> None:
            if isinstance(answer, Exception):
                tell(self.win, str(answer), error=True)
            else:
                tell(self.win, self.t("ss_exported", n=num(self.t, answer), path=path))

        in_background(self, lambda: ss.export_csv(path, hits, tags, tag_count=20), done)

    def show_help(self) -> None:
        t = self.t
        TextDialog(plain(t("ss_help_title")), t("ss_help"), self.win, plain(t("ss_close")), mono=True).exec()
