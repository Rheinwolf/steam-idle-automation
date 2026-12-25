"""Everything on the Steam market (v4.7.6): searches the catalog of :mod:`steam_idle.market_catalog`, never Steam."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Optional

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, ComboBox, FluentIcon as FIF, PrimaryPushButton, PushButton,
                                RoundMenu, SearchLineEdit)

from .. import config as cfg, engine_market as em, market as mk, market_catalog as mc, price_history as ph
from ..engine_catalog import num
from .common import guard_wheel, in_background, mnemonic_safe, plain
from .part_market import pause, start
from .tables import Column, ListTable
from .tool_dialogs import GREEN, GREY, RED

AGAIN_SECONDS = 20.0        # how often the list follows a running walk


def change_of(thing: mc.Thing) -> Optional[int]:
    """Against the price before the last change, in percent."""
    return round(100 * thing.price / thing.past[-1][1] - 100) if thing.past and thing.past[-1][1] and thing.price else None


class MarketView(QWidget):
    def __init__(self, page) -> None:
        super().__init__(page)
        self.page, self.win, self.t = page, page.win, page.t
        t = self.t
        self.apps, self.names = [0], {}
        self.months: dict[tuple[int, str], int] = {}
        self._asked, self._at = 0, 0.0
        self._done: tuple = ()
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        row = QHBoxLayout()
        self.words = SearchLineEdit(self)
        self.words.setPlaceholderText(t("mc_search"))
        self.words.setAccessibleName(t("mc_search"))
        self.game, self.order = ComboBox(self), ComboBox(self)
        self.game.setMaxVisibleItems(16)
        self.game.setMinimumWidth(180)
        self.game.setAccessibleName(plain(t("mk_col_game")))
        self.game.addItems([plain(t("inv_all_games"))])
        self.order.addItems([plain(t("mc_order_" + o)) for o in mc.ORDERS])
        self.order.setCurrentIndex(mc.ORDERS.index(self.win.settings.mkt_order)
                                   if self.win.settings.mkt_order in mc.ORDERS else 0)
        self.run_btn, self.pause_btn = PrimaryPushButton(FIF.DOWNLOAD, "", self), PushButton(FIF.PAUSE, "", self)
        self.pause_btn.setText(mnemonic_safe(plain(t("pk_pause"))))
        self.run_btn.clicked.connect(lambda _c=False: start(self.win))
        self.pause_btn.clicked.connect(lambda _c=False: pause(self.win))
        row.addWidget(self.words, 1)
        for box in (self.game, self.order):
            guard_wheel(box)
            row.addWidget(box)
        row.addWidget(self.run_btn)
        row.addWidget(self.pause_btn)
        lay.addLayout(row)
        self.state = CaptionLabel("", self)
        self.state.setWordWrap(True)
        lay.addWidget(self.state)
        self.list = self._table()
        lay.addWidget(self.list, 1)
        self.found = CaptionLabel("", self)
        lay.addWidget(self.found)
        self._typing = QTimer(self, singleShot=True, interval=300)
        self._typing.timeout.connect(self.search)
        self.words.textChanged.connect(lambda _x: self._typing.start())
        self.game.currentIndexChanged.connect(lambda _i: self.search())
        self.order.currentIndexChanged.connect(self._ordered)
        self.win.live.market.connect(lambda _status: self.follow())

    @property
    def catalog(self) -> mc.MarketCatalog:
        return self.win.live.engine.market

    # -- the list ------------------------------------------------------------------------------------
    @property
    def currency(self) -> int:
        desk = self.page.desk
        return desk.currency if desk is not None else self.win.settings.market_currency

    def price_text(self, thing: mc.Thing) -> str:
        """The catalog counts in US dollars; "≈" says that the own currency is only worked out."""
        if not thing.price:
            return "–"
        comma = self.t("mk_comma") == ","
        rate = self.catalog.rate(self.currency) if self.win.settings.mkt_convert else None
        if rate is None or self.currency == mc.USD:
            return mk.money_text(thing.price, mc.USD, comma)
        return "≈ " + mk.money_text(max(1, round(thing.price * rate)), self.currency, comma)

    def game_name(self, thing: mc.Thing) -> str:
        """Steam's own things name their game in the type ("Portal 2 Trading Card")."""
        return self.names.get(thing.app, f"App {thing.app}")

    def _table(self) -> ListTable:
        t = self.t
        table = ListTable((
            Column(plain(t("mk_col_name")), lambda x: x.name),
            Column(plain(t("mk_col_game")), self.game_name, 150),
            Column(plain(t("mk_col_kind")), lambda x: x.type, 210),
            Column(plain(t("mk_col_price")), self.price_text, 175, key=lambda x: x.price, right=True),
            Column(plain(t("mc_col_change")), lambda x: ph.percent(change_of(x)), 90, right=True,
                   key=lambda x: -1000 if (c := change_of(x)) is None else c,
                   color=lambda x: "" if not (c := change_of(x)) else GREEN if c > 0 else RED),
            Column(plain(t("inv_col_trend")), lambda x: ph.percent(self.month(x)), 90, right=True,
                   key=lambda x: -1000 if (c := self.month(x)) is None else c,
                   color=lambda x: "" if not (c := self.month(x)) else GREEN if c > 0 else RED),
            Column(plain(t("mc_col_offers")), lambda x: num(t, x.offers), 100, key=lambda x: x.offers, right=True),
            Column(plain(t("inv_col_time")), lambda x: time.strftime("%Y-%m-%d", time.gmtime(x.day * ph.DAY)), 110,
                   color=lambda _x: GREY)),
            lambda x: (x.app, x.hash_name), t, self, search=False, multi=True)
        table.show_pictures(self.win.pictures, 0, lambda x: x.game_appid)
        table.activated.connect(self.history)
        table.menu.connect(lambda thing, pos: self.row_menu(thing).exec(pos))
        return table

    def month(self, thing: mc.Thing) -> Optional[int]:
        """v4.8.2: from the kept price histories, where there is one."""
        return self.months.get((thing.app, thing.hash_name))

    def history(self, thing: mc.Thing) -> None:
        self.page.show_history(thing.market_key, thing.name)

    def row_menu(self, thing: mc.Thing) -> RoundMenu:
        rows = self.list.selected()
        rows = rows if thing in rows else [thing]
        menu = RoundMenu(parent=self)
        for icon, key, fn in (
                (FIF.HISTORY, "ph_title", lambda: self.history(thing)),
                (FIF.TAG, "mw_add", lambda: self.page.watch.add((x.market_key, x.name, self.game_name(x)) for x in rows)),
                (FIF.GLOBE, "mk_open_market", lambda: [webbrowser.open(mk.market_url(x.market_key)) for x in rows[:5]]),
                (FIF.COPY, "ss_ctx_copy_name",
                 lambda: QApplication.clipboard().setText("\n".join(x.name for x in rows)))):
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a, fn=fn: fn())
            menu.addAction(action)
        return menu

    # -- searching ------------------------------------------------------------------------------------
    def _ordered(self, index: int) -> None:
        self.win.set_option("mkt_order", mc.ORDERS[index])
        self.search()

    def search(self) -> None:
        """Half a second for 460,000 things, so never on the window's thread; only the newest answer counts."""
        self._asked += 1
        number, self._at = self._asked, time.monotonic()
        words, app = self.words.text().strip(), self.apps[max(0, self.game.currentIndex())]
        order, limit = mc.ORDERS[self.order.currentIndex()], self.win.settings.mkt_results
        path: Any = cfg.CACHE_DIR / mc.CACHE_FILE

        def done(answer: Any) -> None:
            if number != self._asked:
                return
            if isinstance(answer, Exception):
                self.found.setText(str(answer))
                return
            (things, total), games, self.months = answer
            self.show_games(games)
            self.list.set_rows(things)
            self.found.setText(self.t("mc_found", n=num(self.t, total), shown=num(self.t, len(things))) if total or words
                               else "")
        archive = self.win.live.engine.market_history.archive

        def look() -> tuple:
            found = mc.search(path, words, app, order, limit)
            return found, mc.games_of(path), archive.months((x.app, x.hash_name) for x in found[0])
        in_background(self, look, done)

    def show_games(self, games: dict[int, tuple[str, int, float]]) -> None:
        self.names = {app: name for app, (name, _n, _at) in games.items()}
        apps = [0, *sorted((a for a, (_name, n, _at) in games.items() if n), key=lambda a: games[a][0].casefold())]
        if apps == self.apps:
            return
        chosen = self.apps[max(0, self.game.currentIndex())]
        self.game.blockSignals(True)
        self.apps = apps
        self.game.clear()
        self.game.addItems([plain(self.t("inv_all_games")), *(self.names[a] for a in apps[1:])])
        self.game.setCurrentIndex(apps.index(chosen) if chosen in apps else 0)
        self.game.blockSignals(False)

    def refresh(self) -> None:
        """The view was opened, or the state of the walk changed."""
        st, t = self.catalog.status, self.t
        on = em.buttons(st, self.win.settings)
        key = "mc_go_on" if on["go_on"] else "mc_update" if on["update"] else "mc_start"
        self.run_btn.setVisible(on["start"] or on["go_on"] or on["update"])
        self.run_btn.setText(mnemonic_safe(plain(t(key))))
        self.pause_btn.setVisible(em.busy(st))
        stock = em.stock_text(t, st).split("\n")[0]
        self.state.setText(" · ".join(x for x in (*em.state_text(t, st).split("\n"), stock) if x) if st.things or em.busy(st)
                           else t("mc_hint"))
        if self._asked == 0:
            self.search()

    def follow(self) -> None:
        if not self.isVisible():
            return
        self.refresh()
        st = self.catalog.status
        now = (st.things, st.updated)
        if now != self._done and time.monotonic() - self._at >= AGAIN_SECONDS and not self.words.hasFocus():
            self._done = now
            self.search()

    def apply_look(self, settings: Any) -> None:
        self.list.apply_look(settings)
