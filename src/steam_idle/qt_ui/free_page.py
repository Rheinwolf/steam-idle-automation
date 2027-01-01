"""Free Packages: filter panel, live numbers, the whole list, adding and skipping."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Callable, Optional

from PySide6.QtCore import QPoint, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QHBoxLayout, QSizePolicy, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, ComboBox, DropDownPushButton, FluentIcon as FIF,
                                PrimaryPushButton, ProgressBar, PushButton, RoundMenu, SegmentedWidget, TitleLabel,
                                ToggleButton)

from .. import claim_reason, dlc_sets, list_start
from ..free_engine import WAITING, Entry, FreeStatus, FreeView
from ..freepackages import (CLAIM_AUTH_ERROR, CLAIM_CHECKING, CLAIM_CLAIMING, CLAIM_ERROR, CLAIM_OFFLINE, CLAIM_OK,
                            CLAIM_OWNED, CLAIM_RATE_LIMITED, CLAIM_SKIPPED, RETRY_ALL_CATEGORIES, SKIP_CAT_BASE_GAME,
                            SKIP_CAT_MANUAL, SKIP_CAT_NO_FREE_SUB, STATUS_TABS, VIEW_SORTS, FreeItem,
                            normalize_view_sort, status_tab_of)
from ..store_userdata import base_appid_from_reason
from . import card_buy_dialog, cards_dialog, giveaways_dialog, market_dialog, releases_dialog, steam_check_dialog, steam_level_dialog, tool_dialogs as tools, wish_dialog
from .common import add_tabs, flow_row, ask, guard_wheel, mnemonic_safe, plain, tell
from .free_filters import FilterPanel
from .side_panel import RoomForList, name_of
from .tables import Column, ListTable, StatCard, ZoomBar
from .tool_dialogs import AMBER, GREEN, GREY, RED

ROW_TEXTS = {WAITING: ("free_row_waiting", ""), CLAIM_CHECKING: ("free_row_checking", AMBER),
             CLAIM_CLAIMING: ("free_row_claiming", AMBER), CLAIM_OK: ("free_row_claimed", GREEN),
             CLAIM_OWNED: ("free_row_owned", GREY), CLAIM_RATE_LIMITED: ("free_row_cooldown", RED),
             CLAIM_AUTH_ERROR: ("free_row_error", RED), CLAIM_SKIPPED: ("free_row_skipped", GREY),
             CLAIM_ERROR: ("free_row_error", RED), CLAIM_OFFLINE: ("free_row_offline", RED)}
COL_SOURCE = 4
RANGE_MS = 100
TAB_ALL, _TAB_OPEN, TAB_CLAIMED, TAB_SKIPPED = STATUS_TABS


def id_text(item: FreeItem) -> str:
    parts = [f"App {item.filter_appid}"] if item.filter_appid else []
    return " · ".join(parts + ([f"Sub {item.subid}"] if item.subid else []))


def store_url(item: FreeItem) -> str:
    if item.filter_appid:
        return f"https://store.steampowered.com/app/{item.filter_appid}/"
    return f"https://store.steampowered.com/sub/{item.subid}/" if item.subid else ""


class ClickCard(StatCard):
    """A number that leads to its part of the list."""
    pressed = Signal()

    def __init__(self, title: str, parent=None) -> None:
        super().__init__(title, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def mouseReleaseEvent(self, e) -> None:  # noqa: N802
        super().mouseReleaseEvent(e)
        if e.button() == Qt.MouseButton.LeftButton and self.rect().contains(e.position().toPoint()):
            self.pressed.emit()


class FreePage(QWidget):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("free")
        self.win, self.t = win, win.t
        self.free = win.live.engine.free
        self.view: FreeView = self.free.view
        self.status: FreeStatus = self.free.status
        self.tab = list_start.tab(win.settings, "free")
        self._drawn: Optional[FreeView] = None      # what the list shows; other pages do not pay for it
        t = self.t
        self.sources = {"import": "SteamDB", "live": t("fl_source")}

        outer = QHBoxLayout(self)
        outer.setContentsMargins(28, 20, 28, 16)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)

        top = QHBoxLayout()
        top.setSpacing(8)
        title = TitleLabel(plain(t("view_free")), self)
        title.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        top.addWidget(title)
        top.addSpacing(8)
        self.badge = CaptionLabel("", self)
        self.badge.setWordWrap(True)        # two lines rather than half a sentence
        top.addWidget(self.badge, 1)
        self.login_btn = PushButton(FIF.PEOPLE, "", self)
        self.login_btn.clicked.connect(lambda: win.steam_login.sign_in())
        top.addWidget(self.login_btn)
        self.filter_btn = ToggleButton(FIF.FILTER, t("qt_filter"), self)
        self.filter_btn.setChecked(bool(win.settings.qt_free_panel))
        self.filter_btn.toggled.connect(self._panel_toggled)
        top.addWidget(self.filter_btn)
        root.addLayout(top)

        run = flow_row()
        self.start_btn = PrimaryPushButton(FIF.PLAY_SOLID, "", self)
        self.start_btn.clicked.connect(lambda: self.toggle())
        self.scan_btn = PushButton(FIF.DOWNLOAD, "", self)
        self.scan_btn.clicked.connect(lambda: self.free.toggle_scan())
        self.rescan_btn = self._button(FIF.SYNC, "free_rescan_btn", lambda: tools.show(tools.ReloadDialog(win)))
        for btn in (self.start_btn, self.scan_btn, self.rescan_btn,
                    self._button(FIF.PASTE, "free_import_btn",
                                 lambda: tools.show(tools.ImportDialog(win, self.free.imported)))):
            run.addWidget(btn)
        self.stores_btn = PushButton(FIF.TAG, "", self)         # v2.6.4: what other stores give away
        self.stores_btn.clicked.connect(lambda: giveaways_dialog.open_giveaways(win))
        run.addWidget(self.stores_btn)
        self.more_btn = DropDownPushButton(FIF.MORE, t("qt_more"), self)
        self.more_btn.setMenu(self._more_menu())
        run.addWidget(self.more_btn)
        root.addLayout(run)

        cards = QHBoxLayout()
        cards.setSpacing(10)
        self.card_all = ClickCard(plain(t("free_card_matches")), self)
        self.card_claimed = ClickCard(plain(t("free_card_claimed")), self)
        self.card_phase = StatCard(plain(t("free_card_phase")), self)
        self.card_eta = StatCard(plain(t("free_card_eta")), self)
        self.card_all.pressed.connect(lambda: self.set_tab(TAB_ALL))
        self.card_claimed.pressed.connect(lambda: self.set_tab(TAB_CLAIMED))
        self.cards = (self.card_all, self.card_claimed, self.card_phase, self.card_eta)
        for card in self.cards:
            cards.addWidget(card, 1)
        root.addLayout(cards)
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.bar.setFixedHeight(6)
        root.addWidget(self.bar)
        self.progress = CaptionLabel("", self)
        self.line = CaptionLabel("", self)
        for label in (self.progress, self.line):
            label.setWordWrap(True)
            root.addWidget(label)

        row = flow_row()
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, ((tab, t(f"free_tab_{tab}", n=0)) for tab in STATUS_TABS), self.set_tab)
        self.tabs.setCurrentItem(self.tab)
        row.addWidget(self.tabs)
        self.retry_btn = PushButton(FIF.UPDATE, name_of(t, "free_skipped_retry_all").rstrip(" ▾"), self)
        self.retry_btn.clicked.connect(self._retry_menu)
        row.addWidget(self.retry_btn)
        pair = QWidget(self)        # the label and its box stay side by side
        pair_row = QHBoxLayout(pair)
        pair_row.setContentsMargins(0, 0, 0, 0)
        pair_row.addWidget(CaptionLabel(t("free_view_sort_label"), pair))
        self.sort = ComboBox(pair)
        self.sort.addItems([plain(t(f"free_view_sort_{k}")) for k in VIEW_SORTS])
        self.sort.currentIndexChanged.connect(self._sort_changed)
        self.sort.activated.connect(self._sort_chosen)
        self._sort_was = -1
        guard_wheel(self.sort)
        pair_row.addWidget(self.sort)
        row.addWidget(pair)
        row.addWidget(ZoomBar(win, self))
        root.addLayout(row)

        self.list = ListTable((
            Column("#", lambda e: "", 60, number=True, right=True),
            Column(t("free_col_name"), lambda e: e[0].display_name, key=lambda e: e[0].display_name.casefold()),
            Column(t("free_col_id"), lambda e: id_text(e[0]), 160, key=lambda e: e[0].filter_appid or e[0].subid or 0),
            Column(t("free_col_ach"), lambda e: "–" if e[0].achievements is None else f"{e[0].achievements:,}", 112,
                   key=lambda e: -1 if e[0].achievements is None else e[0].achievements, right=True),
            Column(t("free_col_source"), lambda e: self.sources.get(e[0].source, "Steam Store"), 95),
            Column(t("free_col_status"), self._state_text, 100, color=lambda e: ROW_TEXTS.get(e[1], ("", ""))[1]),
            Column(t("free_col_detail"), lambda e: claim_reason.shown(e[2], t))), lambda e: e[0].key, t, self)
        self.table = self.list.table
        self.list.show_pictures(win.pictures, 1, lambda e: e[0].filter_appid or 0)
        self.list.activated.connect(self.open_store)
        self.list.menu.connect(lambda entry, pos: self._context_menu(entry, pos))
        root.addWidget(self.list, 1)
        win.sizes.add(self.list.room)
        self.range = CaptionLabel("", self)     # v3.8.5: which rows are on the screen
        self.range.setTextColor("#606060", "#a5a5a5")
        root.addWidget(self.range)
        self._range_soon = QTimer(self, singleShot=True, interval=RANGE_MS)     # not for every step of a glide
        self._range_soon.timeout.connect(self._show_range)
        bar = self.table.verticalScrollBar()
        for moved in (bar.valueChanged, bar.rangeChanged, self.list.shown):
            moved.connect(lambda *_a: self._range_soon.isActive() or self._range_soon.start())

        outer.addLayout(root, 1)
        self.panel = FilterPanel(self, win)
        self.panel.setVisible(self.filter_btn.isChecked())
        self.room = RoomForList(self, self.panel, self.filter_btn)
        self.panel.preset_used.connect(self.sync)
        outer.addWidget(self.panel)

        win.live.free_view.connect(self.on_view)
        win.live.free_status.connect(self.on_status)
        win.live.giveaways.connect(lambda _none: self._show_stores())
        self._show_stores()
        win.steam_login.changed.connect(self._show_login)
        win.steam_login.status.connect(lambda _text: self._show_login())
        self.apply_look()
        self.sync()
        self.on_status(self.status)
        self.set_tab(self.tab)

    # -- building blocks -----------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any]) -> PushButton:
        btn = PushButton(icon, mnemonic_safe(name_of(self.t, key)), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _action(self, menu: RoundMenu, icon, text: str, fn: Callable[[], Any]) -> None:
        action = Action(icon, mnemonic_safe(plain(text)), menu)
        action.triggered.connect(lambda *_a: fn())
        menu.addAction(action)

    def _more_menu(self) -> RoundMenu:
        t, win, menu = self.t, self.win, RoundMenu(parent=self)
        for icon, key, fn in ((FIF.VPN, "keys_open", tools.open_keys), (FIF.BROOM, "lic_open", tools.open_licenses),
                              (FIF.HEART, "wish_open", wish_dialog.open_wishlist),
                              (FIF.CALENDAR, "cal_btn", releases_dialog.open_releases), (FIF.GAME, "cards_open", cards_dialog.open_cards),
                              (FIF.ADD_TO, "buy_btn", card_buy_dialog.open_card_buy),
                              (FIF.CERTIFICATE, "lv_open", steam_level_dialog.open_level),
                              (FIF.COMPLETED, "sc_open", steam_check_dialog.open_check),
                              (FIF.SHOPPING_CART, "mk_open", market_dialog.open_market)):
            self._action(menu, icon, t(key), lambda f=fn: f(win))
        menu.addSeparator()
        self._action(menu, FIF.SETTING, t("tab_settings"), lambda: win.open_settings("free"))
        self._action(menu, FIF.DELETE, t("free_clear_history_btn"), self.clear_history)
        return menu

    def _show_stores(self) -> None:
        n = self.win.live.engine.giveaways.view.open
        text = self.t("gw_btn", n=n) if n else self.t("gw_btn", n=n).partition(" (")[0]
        self.stores_btn.setText(text)

    def apply_look(self) -> None:
        self.list.apply_look(self.win.settings)
        self.panel.apply_look()

    def _panel_toggled(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.win.set_option("qt_free_panel", bool(on))

    def _state_text(self, entry: Entry) -> str:
        return plain(self.t(ROW_TEXTS[entry[1]][0])) if entry[1] in ROW_TEXTS else entry[1]

    # -- live data -------------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.free.visible = True
        self.sync()
        QTimer.singleShot(0, self._draw)

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.free.visible = False

    def sync(self) -> None:
        """The settings may have been changed on another page."""
        value = normalize_view_sort(self.win.settings.free_sort_by)
        self.sort.blockSignals(True)
        self.sort.setCurrentIndex(VIEW_SORTS.index(value))
        self._sort_was = VIEW_SORTS.index(value)
        self.sort.blockSignals(False)
        self.panel.sync()
        self._show_login()

    def on_view(self, view: FreeView) -> None:
        self.view = view
        self._numbers()
        self._draw()

    def _draw(self) -> None:
        if self.isVisible() and self._drawn is not self.view:
            self._drawn = self.view
            mixed = any(e[0].source in self.sources for e in self.view.entries)     # all from the Store: no news
            if self.table.isColumnHidden(COL_SOURCE) == mixed:
                self.table.setColumnHidden(COL_SOURCE, not mixed)
                QTimer.singleShot(0, self.list.search.place)
            self.list.set_rows(self.view.entries)

    def on_status(self, status: FreeStatus) -> None:
        self.status = status
        t = self.t
        self.start_btn.setText(name_of(t, "free_stop" if status.claiming else "free_start"))
        self.start_btn.setIcon(FIF.PAUSE_BOLD if status.claiming else FIF.PLAY_SOLID)
        self.start_btn.setEnabled(not status.stopping)
        self.scan_btn.setText(name_of(t, "free_scan_stop_btn" if status.scanning else "free_preview_btn"))
        self.scan_btn.setIcon(FIF.PAUSE if status.scanning else FIF.DOWNLOAD)
        self.rescan_btn.setEnabled(not (status.claiming or status.scanning))
        self.line.setText(status.line)
        self._show_login()
        self._numbers()

    def _show_login(self) -> None:
        t, login = self.t, self.win.steam_login
        self.login_btn.setText(name_of(t, "free_mini_login_cancel_btn" if login.busy else "free_mini_login_btn"))
        self.badge.setText(login.text if login.busy else self.status.badge if self.status.badge and login.configured
                           else t("free_session_ready_badge" if login.configured else "free_session_missing_badge"))

    def _numbers(self) -> None:
        t, v, st = self.t, self.view, self.status
        total = f"~{v.total:,}" if v.total and not v.complete else f"{v.total:,}"
        extra = f" +{st.imported:,}" if st.imported else ""
        missing = max(0, v.total - v.loaded)
        self.card_all.set(f"{v.loaded:,} / {total}{extra}" if v.total or v.loaded else "–",
                          "" if not v.total else t("free_sub_open_unloaded", open=f"{v.open:,}", unloaded=f"{missing:,}")
                          if missing else t("free_sub_open", open=f"{v.open:,}"))
        self.card_claimed.set(f"{st.claimed:,}", t("free_sub_skipped", skipped=f"{st.skipped:,}").rstrip(" ↗"))
        self.card_phase.set(plain(st.phase) or "–")
        value, below, why = v.eta
        self.card_eta.set(value, below)
        self.card_eta.setToolTip(why)
        scan = st.scanning and not st.claiming
        share = min(1.0, v.loaded / v.total) if scan and v.total else v.fraction
        self.bar.setValue(round(share * 1000))
        numbers = {"total": f"{v.total:,}", "percent": round(share * 100), "claimed": f"{st.claimed:,}",
                   "open": f"{v.open:,}", "skipped": f"{st.skipped:,}"}
        self.progress.setText("" if not v.total else t("free_progress_scan", loaded=f"{v.loaded:,}", **numbers) if scan
                              else t("free_progress_text", done=f"{v.done:,}", **numbers))
        for tab in STATUS_TABS:
            self.tabs.setItemText(tab, t(f"free_tab_{tab}", n=f"{v.counts.get(tab, 0):,}"))
        self.retry_btn.setVisible(self.tab == TAB_SKIPPED or st.skipped > 0)

    # -- list ----------------------------------------------------------------------------------------------
    def _show_range(self) -> None:
        total = self.list.model.rowCount()
        first, last = self.table.rowAt(0), self.table.rowAt(self.table.viewport().height() - 1)
        self.range.setText("" if not total or first < 0 else self.t(
            "free_list_range", start=f"{first + 1:,}", end=f"{(last if last >= 0 else total - 1) + 1:,}", total=f"{total:,}"))

    def start_tab(self) -> None:
        """The page is about to be opened: with the list the settings name (v3.0.3)."""
        tab = list_start.tab(self.win.settings, "free")
        if list_start.every_time(self.win.settings) and tab != self.tab:
            self.set_tab(tab)

    def set_tab(self, tab: str) -> None:
        self.tab = tab
        self.tabs.setCurrentItem(tab)
        self.list.set_keep(None if tab == TAB_ALL else lambda e: status_tab_of(e[1]) == tab)
        self._numbers()

    def _sort_changed(self, index: int) -> None:
        self._set_sort(VIEW_SORTS[index])

    def _sort_chosen(self, index: int) -> None:
        """"Random" picked once more = shuffle again."""
        if VIEW_SORTS[index] == "random" and self._sort_was == index:
            self._set_sort("random")
        self._sort_was = index

    def _set_sort(self, value: str) -> None:
        before = self.win.settings.free_sort_by
        self.win.set_option("free_sort_by", value)
        self.win.live.post(lambda: self.free.sort_changed(before))

    # -- orders ----------------------------------------------------------------------------------------------
    def toggle(self) -> None:
        if self.status.claiming:
            self.free.stop_claiming()
            return
        self.win.flush()
        self.win.live.call(self.win.live.engine.start_free, self, self._started)

    def _started(self, answer: Any) -> None:
        if answer == "login":
            self.ask_login()
        elif answer == "source":
            tell(self.win, self.t("free_need_source"), error=True)
        elif isinstance(answer, Exception):
            tell(self.win, str(answer), error=True)

    def ask_login(self) -> None:
        if not self.win.steam_login.busy and ask(self.win, self.t("free_need_cookies_prompt")):
            self.win.steam_login.sign_in()

    def clear_history(self) -> None:
        if ask(self.win, self.t("free_confirm_clear_history")):
            self.free.clear_history()

    def _retry_menu(self) -> None:
        t, menu, kinds = self.t, RoundMenu(parent=self), self.free.skipped_kinds()
        self._action(menu, FIF.UPDATE, t("free_retry_menu_all",
                                         count=f"{sum(kinds.get(k, 0) for k in RETRY_ALL_CATEGORIES):,}"),
                     lambda: self.free.retry_skipped())
        menu.addSeparator()
        for kind in (*RETRY_ALL_CATEGORIES, SKIP_CAT_MANUAL):
            if kinds.get(kind):
                self._action(menu, FIF.RETURN, f"{plain(t('free_skipped_cat_' + kind))} ({kinds[kind]:,})",
                             lambda k=kind: self.free.retry_skipped((k,)))
        menu.exec(self.retry_btn.mapToGlobal(QPoint(0, self.retry_btn.height())))

    def open_store(self, entry: Entry) -> None:
        url = store_url(entry[0])
        if url:
            webbrowser.open(url)

    def claim_now(self, item: FreeItem) -> None:
        if not self.free.claim_single(item):
            self.ask_login()

    def client_app(self, item: FreeItem) -> Optional[int]:
        """Free-to-play games without a licence on the web: only the Steam client itself can add them."""
        entry = self.free.skip_entry(item.key)
        if entry is None:
            return None
        if entry.category == SKIP_CAT_BASE_GAME and "Steam client" in (entry.reason or ""):
            return base_appid_from_reason(entry.reason)
        return item.appid if entry.category == SKIP_CAT_NO_FREE_SUB else None

    def add_in_client(self, appid: int, dlc: bool = False) -> None:
        QDesktopServices.openUrl(QUrl(dlc_sets.RUN_LINK.format(appid) if dlc else f"steam://install/{appid}"))
        if dlc:
            dlc_sets.opened(appid)
        self.free.tell(self.t("free_client_add_started", appid=appid))

    def _copy(self, item: FreeItem) -> None:
        QApplication.clipboard().setText(str(item.filter_appid or item.subid))
        tell(self.win, self.t("free_copied_id", id_label=id_text(item)))

    def row_menu(self, entry: Entry) -> RoundMenu:
        t, item, menu = self.t, entry[0], RoundMenu(parent=self)
        self._action(menu, FIF.ADD, t("free_ctx_claim_now"), lambda: self.claim_now(item))
        client = self.client_app(item)
        if client:
            self._action(menu, FIF.DOWNLOAD, t("free_ctx_add_in_client" if client == item.appid
                                               else "free_ctx_add_base_client"), lambda: self.add_in_client(client, item.dlc_of is not None))
        menu.addSeparator()
        if self.free.skip_entry(item.key) is not None:
            self._action(menu, FIF.RETURN, t("free_ctx_unskip"), lambda: self.free.unskip(item.key))
        else:
            self._action(menu, FIF.REMOVE, t("free_ctx_skip"), lambda: self.free.skip(item))
        if store_url(item):
            menu.addSeparator()
            self._action(menu, FIF.GLOBE, t("free_ctx_open_steam"), lambda: self.open_store(entry))
            self._action(menu, FIF.COPY, t("free_ctx_copy_id"), lambda: self._copy(item))
        return menu

    def _context_menu(self, entry: Entry, pos: QPoint) -> None:
        self.row_menu(entry).exec(pos)
