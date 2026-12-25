"""Swapping spare cards with friends (v5.0.3): who has something, card for card, and the way to Steam's own page.

Nothing is sent from here. "Open the trade page" opens the browser; the person puts the offer together, sends it
and confirms it there. What fits is decided in :mod:`steam_idle.card_swap`.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QSplitter, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, CaptionLabel, FluentIcon as FIF, PrimaryPushButton, PushButton, RoundMenu

from .. import card_swap as cs, market as mk
from ..cache_manager import age_text
from .common import NameDialog, flow_row, in_background, mnemonic_safe, plain, tell
from .market_dialog import PlanDialog
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED

LINK_LENGTH = 300
STATE_COLORS = {cs.NEW: GREY, cs.PRIVATE: GREY, cs.ERROR: AMBER}


class SwapView(QWidget):
    def __init__(self, page) -> None:
        super().__init__(page)
        self.page, self.win, self.t = page, page.win, page.t
        self.finder: Optional[cs.Finder] = None
        self.rows: list[cs.Row] = []
        self.shown = ""                 # SteamID of the person whose swaps are listed
        self._asked = 0
        t = self.t
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.hint = CaptionLabel(t("sw_hint"), self)
        self.hint.setWordWrap(True)
        lay.addWidget(self.hint)
        row = flow_row()
        self.search_btn = self._button(FIF.SEARCH, "sw_search", self.search, PrimaryPushButton)
        self.friends_btn = self._button(FIF.PEOPLE, "sw_load_friends", self.load_friends)
        self.add_btn = self._button(FIF.ADD, "sw_add", self.add_person)
        self.stop_btn = self._button(FIF.CANCEL, "mk_stop", lambda: self.page.desk and self.page.desk.stop())
        self.options_btn = self._button(FIF.SETTING, "sw_options", lambda: self.win.open_settings("swap"))
        for btn in (self.search_btn, self.friends_btn, self.add_btn, self.stop_btn, self.options_btn):
            row.addWidget(btn)
        lay.addLayout(row)
        both = QSplitter(Qt.Orientation.Vertical, self)
        both.setChildrenCollapsible(False)
        self.people, self.pairs = self._people_list(), self._pairs_list()
        for made in (self.people, self.pairs):
            made.setMinimumHeight(110)
            both.addWidget(made)
        lay.addWidget(both, 1)
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        lay.addWidget(self.note)
        row = flow_row()
        self.open_btn = self._button(FIF.GLOBE, "sw_go", self.open_offer, PrimaryPushButton)
        self.copy_btn = self._button(FIF.COPY, "sw_copy", self.copy_message)
        self.price_btn = self._button(FIF.MARKET, "mk_prices", self.load_prices)
        for btn in (self.open_btn, self.copy_btn, self.price_btn):
            row.addWidget(btn)
        lay.addLayout(row)
        self.people.table.selectionModel().selectionChanged.connect(lambda *_a: self._picked_person())
        self._show_pairs()

    # -- building blocks ---------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any], kind=PushButton) -> PushButton:
        btn = kind(icon, mnemonic_safe(plain(self.t(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _state(self, row: cs.Row) -> str:
        return self.t("sw_state_opened" if row.opened else "sw_state_" + row.state)

    def _people_list(self) -> ListTable:
        t = self.t
        table = ListTable((
            Column(plain(t("sw_col_person")), lambda r: r.person.title),
            Column(plain(t("sw_col_swaps")), lambda r: str(len(r.pairs)) if r.state != cs.NEW else "–", 110,
                   key=lambda r: len(r.pairs), right=True, color=lambda r: GREEN if r.pairs else GREY),
            Column(plain(t("mk_col_state")), self._state, 260, color=lambda r: STATE_COLORS.get(r.state, "")),
            Column(plain(t("sw_col_read")), lambda r: age_text(r.time) or "–", 130, key=lambda r: -r.time, right=True,
                   color=lambda _r: GREY)),
            lambda r: r.person.id, t, self)
        table.menu.connect(lambda row, pos: self.person_menu(row).exec(pos))
        return table

    def _difference(self, pair: cs.Pair) -> Optional[int]:
        return self.finder.difference(pair) if self.finder is not None else None

    def _pairs_list(self) -> ListTable:
        t = self.t

        def money(pair: cs.Pair) -> str:
            cents = self._difference(pair)
            return "–" if cents is None else ("+" if cents > 0 else "−" if cents < 0 else "") + self.page.money(abs(cents))

        def color(pair: cs.Pair) -> str:
            cents = self._difference(pair)
            return "" if not cents else GREEN if cents > 0 else RED
        table = ListTable((
            Column(plain(t("sw_col_give")), lambda p: f"{p.give.name} ({p.give.count}×)"),
            Column(plain(t("sw_col_get")), lambda p: f"{p.get.name} ({p.get.count}×)", 290),
            Column(plain(t("mk_col_game")), lambda p: p.give.game, 200),
            Column(plain(t("mk_col_kind")), lambda p: t("mk_kind_" + (mk.FOIL if p.give.foil else mk.CARD)), 110),
            Column(plain(t("sw_col_difference")), money, 130, right=True, color=color,
                   key=lambda p: -10 ** 9 if (v := self._difference(p)) is None else v)),
            lambda p: p.key, t, self, search=False, multi=True)
        table.show_pictures(self.win.pictures, 2, lambda p: p.give.appid)
        table.activated.connect(lambda p: self._browse([p]))
        table.menu.connect(lambda pair, pos: self.pair_menu(pair).exec(pos))
        return table

    def _menu(self, entries: Iterable[tuple[Any, str, Callable[[], Any], bool]]) -> RoundMenu:
        menu = RoundMenu(parent=self)
        for icon, key, fn, on in entries:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a, fn=fn: fn())
            action.setEnabled(on)
            menu.addAction(action)
        return menu

    def person_menu(self, row: cs.Row) -> RoundMenu:
        person, idle = row.person, self._idle()
        return self._menu((
            (FIF.SYNC, "sw_again", lambda: self.search([person]), idle),
            (FIF.PEOPLE, "sw_profile", lambda: webbrowser.open(cs.profile_url(person)), True),
            (FIF.LINK, "sw_set_link", lambda: self.add_person(person), True),
            (FIF.CANCEL, "sw_forget", lambda: self._forget_offer(person), row.opened),
            (FIF.DELETE, "sw_remove", lambda: self.remove(person), person.by_hand),
            (FIF.HIDE, "sw_hide", lambda: self.hide_person(person), True)))

    def pair_menu(self, pair: cs.Pair) -> RoundMenu:
        chosen = self.pairs.selected()
        rows = chosen if pair in chosen else [pair]
        mine = [i for i in (self.page.desk.items if self.page.desk is not None else [])
                if i.hash_name in {p.give.hash_name for p in rows}]
        return self._menu((
            (FIF.GLOBE, "mk_open_market", lambda: self._browse(rows), True),
            (FIF.VPN, "inv_protect", lambda: self.page.toggle_protection(mine), bool(mine)),
            (FIF.REMOVE_FROM, "sw_skip_game", lambda: self.skip_games({p.give.appid for p in rows}), True)))

    # -- showing -----------------------------------------------------------------------------------
    def apply_look(self, settings: Any) -> None:
        self.people.apply_look(settings)
        self.pairs.apply_look(settings)

    def forget(self) -> None:
        """Another Steam account: its friends are not mine."""
        self._asked += 1
        self.finder, self.rows, self.shown = None, [], ""
        self.people.set_rows([])
        self._show_pairs()

    def _idle(self) -> bool:
        desk = self.page.desk
        return desk is not None and not desk.busy and not desk.closed

    def refresh(self) -> None:
        """Comparing two inventories takes a moment, so never on the window's thread; only the newest answer counts."""
        self._buttons()
        desk = self.page.desk
        if desk is None:
            return
        self._asked += 1
        number, old = self._asked, self.finder

        def look() -> tuple[cs.Finder, list[cs.Row]]:
            finder = old if old is not None and old.desk is desk else cs.Finder(desk)
            return finder, finder.rows()

        def done(answer: Any) -> None:
            if number != self._asked:
                return
            if isinstance(answer, Exception):
                self.note.setText(str(answer))
                return
            self.finder, self.rows = answer
            self.people.set_rows(self.rows)
            if self.rows and not any(r.person.id == self.shown for r in self.rows):
                self.shown = self.rows[0].person.id
                self.people.select(lambda r: r.person.id == self.shown)
            self._show_pairs()
        in_background(self, look, done)

    def current(self) -> Optional[cs.Row]:
        return next((r for r in self.rows if r.person.id == self.shown), None)

    def _picked_person(self) -> None:
        rows = self.people.selected()
        if rows and rows[0].person.id != self.shown:
            self.shown = rows[0].person.id
            self._show_pairs()

    def _show_pairs(self) -> None:
        row = self.current()
        self.pairs.set_rows(row.pairs if row is not None else ())
        if row is None:
            text = self.t("sw_empty")
        elif row.pairs:
            text = self.t("sw_note", name=row.person.title, n=len(row.pairs))
        else:
            text = self.t("sw_none" if row.state == cs.OK else "sw_why_" + row.state, name=row.person.title)
        self.note.setText(text)
        self._buttons()

    def _buttons(self) -> None:
        idle, row = self._idle(), self.current()
        for btn in (self.search_btn, self.friends_btn):
            btn.setEnabled(idle)
        some = row is not None and bool(row.pairs)
        self.open_btn.setEnabled(some)
        self.copy_btn.setEnabled(some)
        self.price_btn.setEnabled(some and idle)
        self.stop_btn.setEnabled(self.page.desk is not None and bool(self.page.desk.busy))

    # -- work --------------------------------------------------------------------------------------
    def _ready(self) -> Optional[cs.Finder]:
        desk = self.page._need_desk()
        if desk is None:
            return None
        if self.finder is None or self.finder.desk is not desk:
            self.finder = cs.Finder(desk)
        return self.finder

    def search(self, people: Optional[list[cs.Person]] = None) -> None:
        if (finder := self._ready()) is not None:
            finder.search(people)

    def load_friends(self) -> None:
        if (finder := self._ready()) is not None:
            finder.load_friends()

    def load_prices(self) -> None:
        if (finder := self._ready()) is not None:
            finder.load_prices(self.chosen())

    def chosen(self) -> list[cs.Pair]:
        """The marked swaps, otherwise all that are shown."""
        return self.pairs.selected() or list(self.pairs.model.rows())

    def open_offer(self) -> None:
        row, pairs, finder = self.current(), self.chosen(), self.finder
        if row is None or finder is None or not pairs:
            return
        give, get = cs.lines(pairs, plain(self.t("mk_kind_foil")))
        text = f"{plain(self.t('sw_col_give'))}\n{give}\n\n{plain(self.t('sw_col_get'))}\n{get}"
        head = self.t("sw_ask", name=row.person.title, n=len(pairs))
        if PlanDialog(self.win, plain(self.t("sw_title")), head, text, plain(self.t("sw_go"))).exec():
            finder.open(row.person, pairs, webbrowser.open)
            self.refresh()

    def copy_message(self) -> None:
        row, pairs = self.current(), self.chosen()
        if row is not None and self.finder is not None and pairs:
            QApplication.clipboard().setText(self.finder.message(row.person, pairs))
            tell(self.win, self.t("sw_copied"))

    @staticmethod
    def _browse(pairs: Iterable[cs.Pair]) -> None:
        for name in list(dict.fromkeys(n for p in pairs for n in (p.give.hash_name, p.get.hash_name)))[:6]:
            webbrowser.open(mk.market_url(name))

    # -- people ------------------------------------------------------------------------------------
    def add_person(self, known: Optional[cs.Person] = None) -> None:
        """Somebody new, or the trade link of somebody who is on the list already."""
        dialog = NameDialog(plain(self.t("sw_set_link" if known else "sw_add")), self.t("sw_link_hint"), self.win,
                            plain(self.t("sw_add_yes")), plain(self.t("free_reload_cancel")))
        dialog.box.setMaxLength(LINK_LENGTH)
        dialog.box.setMinimumWidth(560)
        if dialog.exec():
            self.take_link(dialog.box.text(), known)

    def take_link(self, text: str, known: Optional[cs.Person] = None) -> bool:
        person = cs.parse_link(text)
        if person is None or known is not None and person.id != known.id:
            tell(self.win, self.t("sw_link_other" if person else "sw_link_bad"), error=True)
            return False
        s = self.win.settings
        old = {p["id"]: p for p in s.swap_people}
        old[person.id] = {**old.get(person.id, {"name": known.name if known else ""}),
                          **{k: v for k, v in person.to_dict().items() if v}}
        self.win.set_option("swap_people", cs.options_from({"swap_people": list(old.values())})["swap_people"])
        self.win.set_option("swap_hidden", [i for i in s.swap_hidden if i != person.id])
        self.shown = person.id
        self.refresh()
        return True

    def remove(self, person: cs.Person) -> None:
        self.win.set_option("swap_people", [p for p in self.win.settings.swap_people if p["id"] != person.id])
        self.refresh()

    def hide_person(self, person: cs.Person) -> None:
        self.win.set_option("swap_hidden", sorted({*self.win.settings.swap_hidden, person.id}))
        self.win.settings_page.sync()
        self.refresh()

    def _forget_offer(self, person: cs.Person) -> None:
        if self.finder is not None:
            self.finder.book.forget_opened(person)
            self.refresh()

    def skip_games(self, appids: set[int]) -> None:
        old = mk.app_ids(self.win.settings.swap_skip_games)
        self.win.set_option("swap_skip_games", ", ".join(str(n) for n in sorted((old | appids) - {0})))
        self.win.settings_page.sync()
        self.refresh()
