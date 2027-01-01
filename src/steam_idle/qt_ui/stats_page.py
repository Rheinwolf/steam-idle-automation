"""Statistics page: number cards, playtime distribution, top lists and value for money."""
from __future__ import annotations

import contextlib
import io
import threading
from typing import Optional

from PySide6.QtCore import QAbstractTableModel, QModelIndex, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QHeaderView, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import (CaptionLabel, FluentIcon as FIF, HyperlinkButton, PushButton, ScrollArea, SegmentedWidget,
                                SimpleCardWidget, StrongBodyLabel, SubtitleLabel, TableView, TitleLabel, getFont,
                                isDarkTheme, themeColor)

from .. import config as cfg
from .. import hidden_games, plans, price_target, stats_dashboard
from ..i18n import decimal_comma
from ..library import KIND_FAMILY, KIND_FREE
from ..paid_desk import cash
from ..plain_text import capitals
from . import font_use
from .click_away import ClickAway
from .common import apply_scrolling, flow_row, in_background, list_text_percent, mnemonic_safe, plain, size_rows
from .cost_view import CostCard
from .extras_view import UnlockHistory, open_quickest
from .friend_ach_dialog import open_friend_achievements
from .diary_dialog import open_diary
from .trophies_dialog import open_trophies
from .pile_dialog import open_pile
from .downloads_dialog import open_downloads
from .gone_dialog import open_gone
from .addons_dialog import open_addons
from .players_dialog import open_players
from .jotter_dialog import open_jotter
from .shops_dialog import open_shops
from .companions_dialog import open_companions
from .launch_dialog import open_launch
from .cloud_dialog import open_cloud
from .mods_dialog import open_mods
from .friends_dialog import open_friends
from .news_dialog import open_news
from .night_dialog import open_night
from .rank_view import RankCard
from .milestone_dialog import link_text, open_milestones
from .paid_dialog import open_paid
from .perfect_dialog import open_perfect
from .review_dialog import open_review, reminder


class NumberCard(SimpleCardWidget):
    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 10, 16, 10)
        lay.setSpacing(2)
        self.value = SubtitleLabel("–", self)
        self.sub = CaptionLabel("", self)
        self.sub.setWordWrap(True)
        lay.addWidget(CaptionLabel(capitals(title), self))
        lay.addWidget(self.value)
        lay.addWidget(self.sub)
        lay.addStretch(1)

    def set(self, value: str, sub: str) -> None:
        self.value.setText(value)
        self.sub.setText(sub)


class BucketChart(QWidget):
    """How many titles were played how long. Plain painter bars, no chart library (those use the GPU)."""

    def __init__(self, tr, parent=None) -> None:
        super().__init__(parent)
        self.t = tr
        self.buckets: list[tuple[str, int]] = []
        self.setMinimumHeight(240)

    def set_buckets(self, buckets) -> None:
        self.buckets = list(buckets)
        self.update()

    def paintEvent(self, _e) -> None:  # noqa: N802
        if not self.buckets:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setFont(getFont(12))
        peak = max(n for _key, n in self.buckets) or 1
        slot = self.width() / len(self.buckets)
        label_h, top = 36, 20
        base = self.height() - label_h
        ink = QColor("#ffffff" if isDarkTheme() else "#000000")
        muted = QColor(ink)
        muted.setAlpha(150)
        grey = QColor(ink)
        grey.setAlpha(70)
        for i, (key, count) in enumerate(self.buckets):
            h = (base - top) * count / peak
            bar = QRectF(i * slot + slot * 0.16, base - h, slot * 0.68, h)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(grey if key == "never" else themeColor())
            if h > 0:
                p.drawRoundedRect(bar, min(4.0, h / 2), min(4.0, h / 2))
            p.setPen(ink)
            p.drawText(QRectF(i * slot, bar.top() - 20, slot, 18), int(Qt.AlignmentFlag.AlignCenter), str(count))
            p.setPen(muted)
            p.drawText(QRectF(i * slot, base + 4, slot, label_h - 4),
                       int(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop | Qt.TextFlag.TextWordWrap),
                       self.t("st_bucket_" + key))


class ListModel(QAbstractTableModel):
    """Read-only text table; every column but the first is right-aligned."""

    def __init__(self, headers: list[str], parent=None) -> None:
        super().__init__(parent)
        self.headers, self.items = headers, []

    def set_items(self, items: list[tuple[str, ...]]) -> None:
        self.beginResetModel()
        self.items = items
        self.endResetModel()

    def rowCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(self.items)

    def columnCount(self, parent=QModelIndex()) -> int:  # noqa: N802
        return 0 if parent.isValid() else len(self.headers)

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):  # noqa: N802
        if orientation == Qt.Orientation.Horizontal and role == Qt.ItemDataRole.DisplayRole:
            return self.headers[section]
        return None

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        if role in (Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.ToolTipRole):
            return self.items[index.row()][index.column()]
        if role == Qt.ItemDataRole.TextAlignmentRole:
            side = Qt.AlignmentFlag.AlignRight if index.column() else Qt.AlignmentFlag.AlignLeft
            return int(side | Qt.AlignmentFlag.AlignVCenter)
        return None


class StatsPage(ScrollArea):
    prices_loaded = Signal(str)   # error text or ""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("stats")
        self.win = win
        t = win.t
        self.last: Optional[stats_dashboard.Stats] = None
        self._round = 0         # only the newest count is shown
        self.setWidgetResizable(True)
        body = QWidget(self)
        body.setObjectName("statsBody")
        self.setWidget(body)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body.setStyleSheet("#statsBody{background:transparent}")
        root = QVBoxLayout(body)
        root.setContentsMargins(28, 20, 28, 20)
        root.setSpacing(12)

        root.addWidget(TitleLabel(plain(t("tab_stats")), body))
        top = flow_row()
        self.review_btn = PushButton(FIF.CALENDAR, mnemonic_safe(plain(t("rv_button"))), body)
        self.review_btn.clicked.connect(lambda: open_review(self.win))
        top.addWidget(self.review_btn)
        refresh = PushButton(FIF.SYNC, plain(t("stats_refresh")), body)
        refresh.clicked.connect(lambda: self.render_soon())
        self.price_btn = PushButton(FIF.TAG, plain(t("stats_load_prices")), body)
        self.price_btn.clicked.connect(self.load_prices)
        self.fast_btn = PushButton(FIF.CERTIFICATE, mnemonic_safe(plain(t("xt_fast_btn"))), body)
        self.fast_btn.clicked.connect(lambda: open_quickest(self.win))
        top.addWidget(self.fast_btn)
        self.diary_btn = PushButton(FIF.HISTORY, mnemonic_safe(plain(t("diary_title"))), body)
        self.diary_btn.clicked.connect(lambda: open_diary(self.win))
        top.addWidget(self.diary_btn)
        self.trophy_btn = PushButton(FIF.CERTIFICATE, mnemonic_safe(plain(t("trophy_title"))), body)
        self.trophy_btn.clicked.connect(lambda: open_trophies(self.win))
        top.addWidget(self.trophy_btn)
        self.pile_btn = PushButton(FIF.LIBRARY, mnemonic_safe(plain(t("pile_title"))), body)
        self.pile_btn.clicked.connect(lambda: open_pile(self.win))
        top.addWidget(self.pile_btn)
        self.downloads_btn = PushButton(FIF.DOWNLOAD, mnemonic_safe(plain(t("dl_title"))), body)
        self.downloads_btn.clicked.connect(lambda: open_downloads(self.win))
        top.addWidget(self.downloads_btn)
        self.gone_btn = PushButton(FIF.SHOPPING_CART, mnemonic_safe(plain(t("gone_title"))), body)
        self.gone_btn.clicked.connect(lambda: open_gone(self.win))
        top.addWidget(self.gone_btn)
        self.addons_btn = PushButton(FIF.GAME, mnemonic_safe(plain(t("addon_title"))), body)
        self.addons_btn.clicked.connect(lambda: open_addons(self.win))
        top.addWidget(self.addons_btn)
        self.players_btn = PushButton(FIF.PEOPLE, mnemonic_safe(plain(t("players_title"))), body)
        self.players_btn.clicked.connect(lambda: open_players(self.win))
        top.addWidget(self.players_btn)
        self.jotter_btn = PushButton(FIF.EDIT, mnemonic_safe(plain(t("jot_title"))), body)
        self.jotter_btn.clicked.connect(lambda: open_jotter(self.win))
        top.addWidget(self.jotter_btn)
        self.shops_btn = PushButton(FIF.TAG, mnemonic_safe(plain(t("shops_title"))), body)
        self.shops_btn.clicked.connect(lambda: open_shops(self.win))
        top.addWidget(self.shops_btn)
        self.companions_btn = PushButton(FIF.APPLICATION, mnemonic_safe(plain(t("comp_title"))), body)
        self.companions_btn.clicked.connect(lambda: open_companions(self.win))
        top.addWidget(self.companions_btn)
        self.launch_btn = PushButton(FIF.COMMAND_PROMPT, mnemonic_safe(plain(t("lo_title"))), body)
        self.launch_btn.clicked.connect(lambda: open_launch(self.win))
        top.addWidget(self.launch_btn)
        self.cloud_btn = PushButton(FIF.CLOUD, mnemonic_safe(plain(t("cl_title"))), body)
        self.cloud_btn.clicked.connect(lambda: open_cloud(self.win))
        top.addWidget(self.cloud_btn)
        self.mods_btn = PushButton(FIF.DEVELOPER_TOOLS, mnemonic_safe(plain(t("mods_title"))), body)
        self.mods_btn.clicked.connect(lambda: open_mods(self.win))
        top.addWidget(self.mods_btn)
        self.friends_btn = PushButton(FIF.PEOPLE, mnemonic_safe(plain(t("fc_title"))), body)
        self.friends_btn.clicked.connect(lambda: open_friends(self.win))
        top.addWidget(self.friends_btn)
        self.news_btn = PushButton(FIF.DOCUMENT, mnemonic_safe(plain(t("gn_title"))), body)
        self.news_btn.clicked.connect(lambda: open_news(self.win))
        top.addWidget(self.news_btn)
        self.friend_ach_btn = PushButton(FIF.CERTIFICATE, mnemonic_safe(plain(t("fa_title"))), body)
        self.friend_ach_btn.clicked.connect(lambda: open_friend_achievements(self.win))
        top.addWidget(self.friend_ach_btn)
        self.night_btn = PushButton(FIF.GAME, mnemonic_safe(plain(t("ng_title"))), body)
        self.night_btn.clicked.connect(lambda: open_night(self.win))
        top.addWidget(self.night_btn)
        top.addWidget(refresh)
        top.addWidget(self.price_btn)
        root.addLayout(top)
        self.status = CaptionLabel(t("stats_empty"), body)
        self.status.setWordWrap(True)
        root.addWidget(self.status)
        self.review_line = StrongBodyLabel("", body)
        self.review_line.setWordWrap(True)
        self.review_line.hide()
        root.addWidget(self.review_line)

        self.rank = RankCard(win, body, on_total=self._show_total)
        numbers = QWidget(body)     # above the rank hunter with its long list, or below it (rank_cards_first)
        grid = QGridLayout(numbers)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(10)
        self.numbers, self.root = numbers, root
        root.addWidget(numbers)
        root.addWidget(self.rank)
        self.party_line = HyperlinkButton(body)         # the last goal that was reached, opens its picture
        self.party_line.clicked.connect(lambda: open_milestones(self.win))
        self.party_line.hide()
        root.addWidget(self.party_line, 0, Qt.AlignmentFlag.AlignLeft)
        win.live.milestones.connect(lambda _none: self._show_party())
        self.perfect_line = HyperlinkButton(body)       # games that had 100 % and lost it
        self.perfect_line.clicked.connect(lambda: open_perfect(self.win))
        self.perfect_line.hide()
        root.addWidget(self.perfect_line, 0, Qt.AlignmentFlag.AlignLeft)
        win.live.perfect.connect(lambda _none: self._show_perfect())
        self.paid_line = HyperlinkButton(body)          # what was spent, opens the purchases
        self.paid_line.clicked.connect(lambda: open_paid(self.win))
        root.addWidget(self.paid_line, 0, Qt.AlignmentFlag.AlignLeft)
        win.live.paid.connect(lambda _none: self._show_paid(True))
        self.cost = CostCard(win, body)
        root.addWidget(self.cost)
        self.cards: dict[str, NumberCard] = {}
        for r, keys in enumerate(stats_dashboard.CARD_ROWS):
            for c, key in enumerate(keys):
                card = self.cards[key] = NumberCard(t(key), body)
                grid.addWidget(card, r, c)
                grid.setColumnStretch(c, 1)

        root.addWidget(StrongBodyLabel(t("st_buckets"), body))
        self.chart = BucketChart(t, body)
        root.addWidget(self.chart)
        self.unlocks = UnlockHistory(win, body)
        root.addWidget(self.unlocks)

        lists = QHBoxLayout()
        lists.setSpacing(12)
        left = QVBoxLayout()
        left.addWidget(StrongBodyLabel(t("st_top_played"), body), 0, Qt.AlignmentFlag.AlignLeft)
        self.top_table, self.top_model = self._table(("name", "hours"), body)
        left.addWidget(self.top_table)
        right = QVBoxLayout()
        self.pick = SegmentedWidget(body)
        self.pick.addItem("worst", t("st_worst"), lambda: self._show_values("worst"))
        self.pick.addItem("closest", t("st_closest"), lambda: self._show_values("closest"))
        self.pick.setCurrentItem("worst")
        self.which = "worst"
        right.addWidget(self.pick, 0, Qt.AlignmentFlag.AlignLeft)
        self.value_table, self.value_model = self._table(("name", "price", "hours", "per_hour"), body)
        right.addWidget(self.value_table)
        lists.addLayout(left, 1)
        lists.addLayout(right, 1)
        root.addLayout(lists)
        root.addStretch(1)
        self.prices_loaded.connect(self._prices_done)
        self.apply_look()

    def _table(self, cols, parent):
        model = ListModel([self.win.t("st_col_" + c) for c in cols], self)
        table = TableView(parent)
        table.setModel(model)
        table.setBorderVisible(True)
        table.setBorderRadius(8)
        table.setWordWrap(False)
        ClickAway(table)
        table.verticalHeader().hide()
        table.setMinimumHeight(360)
        table.setEditTriggers(TableView.EditTrigger.NoEditTriggers)
        head = table.horizontalHeader()
        head.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for c in range(1, len(cols)):
            table.setColumnWidth(c, 95)
        return table, model

    def apply_look(self) -> None:
        s = self.win.settings
        apply_scrolling(s, self.scrollDelagate, self)
        for table in (self.top_table, self.value_table):
            row = size_rows(s, table)
            table.setFont(font_use.list_font(round(13 * list_text_percent(s) / 100)))
            for c in range(1, table.model().columnCount()):
                table.setColumnWidth(c, round(95 * list_text_percent(s) / 100))
            table.setAlternatingRowColors(bool(s.qt_alt_rows))
            apply_scrolling(s, table.scrollDelagate, table, row_px=row)

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.rank.setVisible(self.win.settings.rank_card)
        self.cost.setVisible(self.win.settings.cost_on)
        first, second = (self.numbers, self.rank) if self.win.settings.rank_cards_first else (self.rank, self.numbers)
        if self.root.indexOf(first) > self.root.indexOf(second):
            at = self.root.indexOf(second)
            self.root.removeWidget(first)
            self.root.insertWidget(at, first)
        line = reminder(self.win.t, self.win.settings)
        self.review_line.setText(line)
        self.review_line.setVisible(bool(line))
        self._show_party()
        self._show_perfect()
        self._show_paid()
        self.render_soon()

    def _show_perfect(self) -> None:
        lost = self.win.live.engine.perfect.open_for(hidden_games.TOOLS)
        self.perfect_line.setText(self.win.t("perfect_btn", n=f"{lost:,}"))
        self.perfect_line.setVisible(lost > 0)

    def _show_paid(self, news: bool = False) -> None:
        view = self.win.live.engine.paid.view
        text = self.win.t("paid_btn", spent=cash(self.win.t, view.sum.spent, view.sum.currency)) if view.lines else self.win.t("paid_title") + " …"
        self.paid_line.setText(text)
        if news and not view.running and self.source() == price_target.SOURCE_PAID and self.isVisible():
            self.render_soon()          # "Value for money" counts with these prices

    def _show_party(self) -> None:
        rows = self.win.live.engine.milestones.rows
        self.party_line.setText(link_text(self.win.t, rows[0]) if rows else "")
        self.party_line.setVisible(bool(rows) and self.win.settings.party_on)

    # -- numbers ----------------------------------------------------------------
    def _show_total(self, total: float) -> None:
        """One truth for "total playtime": the card below shows what the rank hunter counts."""
        t = self.win.t
        self.cards["st_hours"].set(*stats_dashboard.hours_card(total, t, decimal_comma(t.language),
                                                                min(2, stats_dashboard.decimals(self.win.settings))))

    def render_stats(self) -> None:
        self._round += 1        # what is still being counted would be older
        self._show_stats(*self._count(self.source()))

    def render_soon(self) -> None:
        """The same, counted on a thread: with thousands of games the window stood still for it."""
        self._round += 1
        number, source = self._round, self.source()

        def done(answer) -> None:
            if isinstance(answer, Exception):
                self.win.log.logger.warn("stats", f"not counted: {answer}")
            elif number == self._round:
                self._show_stats(*answer)
        in_background(self, lambda: self._count(source), done)

    def source(self) -> str:
        return plans.price_options(self.win.settings)[0]

    def _count(self, source: str) -> tuple:
        """(numbers, are there prices, their source); ``None`` for the numbers = no games. Any thread."""
        engine = self.win.live.engine
        s, playing = self.win.settings, engine.rank_playing()
        games = hidden_games.counted(engine.rank_games() + engine.demo, s, hidden_games.TOOLS, playing)       # with the hours of right now, like the rank hunter above
        if not games:
            return None, False, source
        try:
            store = price_target.load_cache(cfg.CACHE_DIR / price_target.CACHE_FILE_NAME,
                                            [g.appid for g in games])
            own = price_target.load_own(cfg.DATA_DIR / price_target.OWN_FILE_NAME)
        except Exception:  # noqa: BLE001 – a broken cache file must not break the page
            store, own = {}, {}
        return stats_dashboard.compute(games, store, own, source, hidden_games.gone(s, hidden_games.TOOLS, playing)), bool(store), source

    def _show_stats(self, st, store: bool, source: str) -> None:
        t = self.win.t
        if st is None:
            self.status.setText(t("stats_empty"))
            return
        german, self.last = decimal_comma(t.language), st
        for key, (value, sub) in stats_dashboard.card_texts(st, t, german, min(2, stats_dashboard.decimals(self.win.settings))).items():
            self.cards[key].set(value, sub)
        if self.win.settings.rank_card:
            self.rank.recount()
        if store:
            status = t("stats_status", total=st.total, priced=st.priced, source=t("price_source_" + source))
            if source == price_target.SOURCE_LOWEST and not st.lowest_known:
                status += " " + t("price_no_itad_key")
        else:
            status = t("stats_no_prices")
        self.status.setText(status)
        self.chart.set_buckets(st.buckets)
        self.top_model.set_items([(name, stats_dashboard.hours_text(hours, german))
                                  for _appid, name, hours in st.top_played])
        self._show_values(self.which)

    def _show_values(self, which: str) -> None:
        self.which = which
        st = self.last
        if st is None:
            return
        german = decimal_comma(self.win.t.language)

        def cash(v: float) -> str:
            return stats_dashboard.money(v, st.currency, german)
        rows = st.worst_value if which == "worst" else st.closest
        self.value_model.set_items([(v.name, cash(v.price), stats_dashboard.hours_text(v.hours, german),
                                     cash(v.per_hour or 0.0)) for v in rows])

    # -- prices -----------------------------------------------------------------
    def load_prices(self) -> None:
        games = self.win.games()
        if not games:
            self.status.setText(self.win.t("stats_empty"))
            return
        s = self.win.settings
        appids = [g.appid for g in games if g.kind not in (KIND_FREE, KIND_FAMILY)]
        key, country = s.itad_key, s.price_country
        source = price_target.SOURCE_LOWEST if key.strip() else price_target.SOURCE_REGULAR
        self.price_btn.setEnabled(False)
        self.status.setText(self.win.t("price_loading", count=len(appids)))

        def work() -> None:
            error = ""
            try:
                price_target.refresh_prices(appids, cfg.CACHE_DIR, source=source, country=country, itad_key=key,
                                            log=lambda m: self.win.log.logger.info("stats", m))
            except Exception as exc:  # noqa: BLE001 – network errors end up in the log
                error = str(exc)
                self.win.log.logger.warn("stats", f"prices not loaded: {exc}")
            self.prices_loaded.emit(error)

        threading.Thread(target=work, name="qt-prices", daemon=True).start()

    def _prices_done(self, error: str) -> None:
        self.price_btn.setEnabled(True)
        self.render_stats()
        if error:
            self.status.setText(error)
