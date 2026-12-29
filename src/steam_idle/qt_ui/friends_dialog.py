"""Playtime compared with the own Steam friends (v3.1.2): everybody, one friend, or game by game."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from dataclasses import replace
from typing import Any, Callable, Optional

from PySide6.QtCore import QPoint, QTimer, Signal
from PySide6.QtGui import QFontMetrics
from PySide6.QtWidgets import QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, ComboBox, FluentIcon as FIF, RoundMenu, SegmentedWidget, getFont

from .. import friend_hours as fh, hidden_games
from ..i18n import decimal_comma
from ..stats_dashboard import hours_text
from .common import add_tabs, guard_wheel, mnemonic_safe, plain, tell
from .side_panel import CheckLine
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show

PROFILE = "https://steamcommunity.com/profiles/{}"
STORE = "https://store.steampowered.com/app/{}/"
LIVE_MS = 30_000                # my own hours grow while games run
THEIRS = 2                      # column of the friend in "One friend"
SOON_MS = 250                   # many people read at once: draw the list only now and then
STATES = {fh.NEW: "sw_state_new", fh.PRIVATE: "fc_state_private", fh.NO_HOURS: "fc_state_no_hours", fh.ERROR: "sw_state_error"}
ERRORS = {"key": "fc_err_key", "closed": "fc_err_closed", "limit": "mk_err_limit", "offline": "mk_err_offline",
          "unknown": "mk_err_unknown"}


class Words:
    def __init__(self, t) -> None:
        self.t, self.comma = t, decimal_comma(t.language)

    def hours(self, minutes: int) -> str:
        return hours_text(minutes / 60, self.comma)

    def difference(self, minutes: int) -> str:
        """``+12,5 h``; exactly the same = ``0 h``."""
        if not minutes:
            return "0 h"
        return ("+" if minutes > 0 else "−") + self.hours(abs(minutes))

    def played(self, minutes: int) -> str:
        return self.hours(minutes) if minutes else "–"


def status_text(t, desk: fh.Desk) -> str:
    if desk.running:
        return t("fc_reading", n=min(desk.done + 1, desk.total), total=desk.total) if desk.total else t("sw_loading_friends")
    lines = [t(ERRORS[desk.error])] if desk.error else []
    when = desk.book.shelf(desk.me).time
    if when:
        states = [desk.book.shelf(f.id).state for f in desk.friends()]
        lines.append(t("fc_done", n=states.count(fh.OK), closed=len(states) - states.count(fh.OK)) + " "
                     + t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(when))))
    return "\n".join(lines) or t("fc_never")


class FriendsPage(ToolDialog):
    """What the comparison of hours and that of achievements (v3.2.6) share: three views, the friend chosen, the reading."""
    news = Signal()             # from the reading thread
    BY, VIEW, OPEN = "fc_by", "fc_view", "fc_open"          # options
    MEASURES: tuple[str, ...] = fh.MEASURES

    def __init__(self, win, desk: Any, title: str, hint: str) -> None:
        super().__init__(win, title, hint, 1060, 780)
        t, self.desk = self.t, desk
        self.words = Words(t)
        self.friend = ""
        self.view = fh.FRIENDS
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, [(v, t("fc_view_" + v)) for v in fh.VIEWS], self.set_view)
        self.by = self.choice(self.BY, self.MEASURES, "fc_by")
        self.who = ComboBox(self)
        self.who.setAccessibleName(t("fc_view_together"))
        self.who.setMinimumWidth(200)
        self.who.currentIndexChanged.connect(self._chosen)
        guard_wheel(self.who)
        self.row(self.tabs, self.who, self.by, *self.filters())
        self.line = BodyLabel("", self)
        self.line.setWordWrap(True)
        self.viewLayout.addWidget(self.line)
        self.people, self.shared, self.games = self.tables()
        self.people.activated.connect(lambda r: None if r.me else self.compare(r.id))
        self.people.menu.connect(self._person_menu)
        self.stack = QStackedWidget(self)
        for table in (self.people, self.shared, self.games):
            self.stack.addWidget(table)
        for table in (self.shared, self.games):
            table.show_pictures(win.pictures, 0, lambda g: g.appid)
            table.activated.connect(self.open_game)
        self.viewLayout.addWidget(self.stack, 1)
        self.viewLayout.addWidget(self.status)
        self.load_btn = self.button("fc_load", lambda: self.read(True), primary=True)
        self.stop_btn = self.button("free_stop", desk.stop)
        self.button("tab_settings", self.open_options)

        self.soon = QTimer(self, singleShot=True, interval=SOON_MS)
        self.soon.timeout.connect(self.fill)
        self.clock = QTimer(self, interval=LIVE_MS)
        self.clock.timeout.connect(self.fill)
        self.clock.start()
        self.news.connect(lambda: self.soon.isActive() or self.soon.start())
        desk.changed = self._told
        self.set_view(self.opts[self.VIEW])
        if self.opts[self.OPEN] and self.s.api_key.strip() and not desk.fresh:
            self.read()

    # -- what each page has of its own -----------------------------------------------------------------
    def filters(self) -> tuple:
        """Controls beside the measure."""
        return ()

    def show_filters(self, view: str) -> None:
        pass

    def tables(self) -> tuple[ListTable, ListTable, ListTable]:
        """Friends, one friend, game by game."""
        raise NotImplementedError

    def fill(self) -> None:
        raise NotImplementedError

    def state_of(self, steam_id: str) -> str:
        return self.desk.book.shelf(steam_id).state

    def open_game(self, g: Any) -> None:
        webbrowser.open(STORE.format(g.appid))

    # -- shared ----------------------------------------------------------------------------------------
    def choice(self, key: str, values: tuple[str, ...], label: str) -> ComboBox:
        box = ComboBox(self)
        box.addItems([self.t(f"{key}_{v}") for v in values])
        box.setCurrentIndex(values.index(self.opts[key]))
        box.setAccessibleName(self.t(label))
        box.currentIndexChanged.connect(lambda i: self.set_option(key, values[max(0, i)]))
        guard_wheel(box)
        return box

    def tick(self, key: str) -> CheckLine:
        line = CheckLine(self.t(key), self)
        line.show_value(self.opts[key])
        line.changed.connect(lambda on: self.set_option(key, on))
        return line

    @property
    def opts(self) -> dict[str, Any]:
        return self.desk.options

    def _told(self) -> None:
        with contextlib.suppress(RuntimeError):         # the page is gone, the reading goes on
            self.news.emit()

    def _table(self, columns: tuple, key: Callable[[Any], Any]) -> ListTable:
        letters = QFontMetrics(getFont(14))             # titles are much longer in some languages
        table = ListTable(tuple(replace(c, width=max(c.width, letters.horizontalAdvance(c.title) + 28)) if c.width else c
                                for c in columns), key, self.t, self)
        table.apply_look(self.s)
        return table

    def on_close(self) -> None:
        self.desk.changed = lambda: None
        self.clock.stop()
        self.soon.stop()

    def set_option(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.fill()

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("friends")

    def read(self, everything: bool = False, only: tuple[str, ...] = ()) -> None:
        self.desk.start(everything, only)
        self.fill()

    def set_view(self, view: str) -> None:
        self.view = view
        self.tabs.setCurrentItem(view)
        self.stack.setCurrentIndex(fh.VIEWS.index(view))
        self.who.setVisible(view == fh.TOGETHER)
        self.show_filters(view)
        self.fill()

    def compare(self, steam_id: str) -> None:
        self.friend = steam_id
        self.set_view(fh.TOGETHER)

    def _chosen(self, i: int) -> None:
        chosen = self.who.itemData(i)
        if chosen and chosen != self.friend:
            self.friend = chosen
            self.fill()

    def _names(self, friends: list[fh.Friend]) -> None:
        """The box with the friends; those with hours first."""
        order = sorted(friends, key=lambda f: self.state_of(f.id) != fh.OK)
        ids = [f.id for f in order]
        if self.friend not in ids:
            self.friend = ids[0] if ids else ""
        self.who.blockSignals(True)
        if [(self.who.itemData(i), self.who.itemText(i)) for i in range(self.who.count())] != [(f.id, f.title) for f in order]:
            self.who.clear()
            for f in order:
                self.who.addItem(f.title, userData=f.id)
        self.who.setCurrentIndex(ids.index(self.friend) if ids else -1)
        self.who.blockSignals(False)
        self.who.setEnabled(bool(ids))

    # -- one person ------------------------------------------------------------------------------------
    def person_menu(self, r: fh.Row) -> RoundMenu:
        menu = RoundMenu(parent=self)

        def add(icon, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        if not r.me:
            add(FIF.GAME, "fc_compare", lambda: self.compare(r.id))
        add(FIF.GLOBE, "sw_profile", lambda: webbrowser.open(PROFILE.format(r.id)))
        add(FIF.SYNC, "sw_again", lambda: self.read(only=(r.id,)))
        if not r.me:
            add(FIF.HIDE, "sw_hide", lambda: self.hide_person(r.id))
        return menu

    def _person_menu(self, r: fh.Row, pos: QPoint) -> None:
        self.person_menu(r).exec(pos)

    def hide_person(self, steam_id: str) -> None:
        self.set_option("fc_hidden", sorted({*self.s.fc_hidden, steam_id}))


class FriendsDialog(FriendsPage):
    def __init__(self, win, desk: fh.Desk) -> None:
        super().__init__(win, desk, "fc_title", "fc_hint")

    def filters(self) -> tuple:
        self.played = self.tick("fc_played")
        return (self.played,)

    def show_filters(self, view: str) -> None:
        self.played.setVisible(view != fh.FRIENDS)

    def tables(self) -> tuple[ListTable, ListTable, ListTable]:
        t, w = self.t, self.words

        def tint(minutes: int) -> str:              # minutes the friend has more
            return AMBER if minutes > 0 else GREEN if minutes < 0 else ""

        def ahead(r: fh.Row) -> str:
            return "" if r.me or not r.counted else w.difference(r.ahead)
        people = self._table((
            Column(t("fc_col_place"), lambda r: str(r.place) if r.place else "", 70, key=lambda r: r.place or 10 ** 9, right=True, search=False),
            Column(t("sw_col_person"), lambda r: f"{r.name} ({t('fc_me')})" if r.me and r.name != t("fc_me") else r.name,
                   color=lambda r: GREEN if r.me else "" if r.counted else GREY),
            Column(t("fc_col_total"), lambda r: w.hours(r.minutes) if r.counted else t(STATES[r.state]), 180,
                   key=lambda r: r.minutes if r.counted else -1, right=True, color=lambda r: "" if r.counted else GREY, search=False),
            Column(t("fc_col_recent"), lambda r: w.played(r.recent) if r.counted else "", 130,
                   key=lambda r: r.recent, right=True, search=False),
            Column(t("fc_col_ahead"), ahead, 150, key=lambda r: r.ahead if r.counted else -10 ** 12, right=True, search=False),
            Column(t("fc_col_games"), lambda r: str(r.games) if r.games else "", 90, key=lambda r: r.games, right=True, search=False),
            Column(t("fc_col_shared"), lambda r: str(r.shared) if r.shared else "", 100, key=lambda r: r.shared, right=True, search=False),
        ), lambda r: r.id)
        shared = self._table((
            Column(t("dlcs_col_game"), lambda g: g.name),
            Column(t("fc_me"), lambda g: w.played(g.mine), 130, key=lambda g: g.mine, right=True, search=False),
            Column(t("sw_col_person"), lambda g: w.played(g.theirs), 160, key=lambda g: g.theirs, right=True, search=False),
            Column(t("fc_col_ahead"), lambda g: w.difference(-g.ahead), 150, key=lambda g: -g.ahead, right=True,
                   color=lambda g: tint(-g.ahead), search=False)), lambda g: g.appid)
        games = self._table((
            Column(t("dlcs_col_game"), lambda g: g.name),
            Column(t("fc_me"), lambda g: w.played(g.mine), 120, key=lambda g: g.mine, right=True, search=False),
            Column(t("fc_col_place"), lambda g: f"{g.place} / {g.owners}" if g.mine else f"– / {g.owners}", 100,
                   key=lambda g: (not g.mine, g.place, -g.owners), right=True, color=lambda g: GREEN if g.mine and g.place == 1 else "",
                   search=False),
            Column(t("fc_col_best"), lambda g: g.best, 200),
            Column(t("fc_col_total"), lambda g: w.played(g.best_minutes), 130, key=lambda g: g.best_minutes, right=True,
                   search=False)), lambda g: g.appid)
        return people, shared, games

    # -- what is shown -------------------------------------------------------------------------------
    def fill(self) -> None:
        if self.closed:
            return
        desk = self.desk
        desk.book.look_again()
        friends, mine, opts = desk.friends(), desk.mine(), self.opts
        self._names(friends)
        if self.view == fh.FRIENDS:
            rows = fh.ranking(fh.Friend(desk.me, self.t("fc_me")), mine, friends, desk.book.shelves, opts)
            self.people.set_rows(rows)
            self.line.setText(self.place_text(rows))
        elif self.view == fh.TOGETHER:
            self._fill_together(friends, mine, opts)
        else:
            rows = fh.by_game(mine.games, friends, desk.book.shelves, desk.book.names, opts)
            self.games.set_rows(hidden_games.shown(rows, self.s, hidden_games.TOOLS))
            self.line.setText("")
        self.line.setVisible(bool(self.line.text()))
        self.status.setText(status_text(self.t, desk))
        self.load_btn.setEnabled(not desk.running)
        self.stop_btn.setEnabled(desk.running)

    def _fill_together(self, friends: list[fh.Friend], mine: fh.Shelf, opts: dict[str, Any]) -> None:
        t, who = self.t, next((f for f in friends if f.id == self.friend), None)
        shelf = self.desk.book.shelf(self.friend)
        rows = fh.together(mine.games, shelf.games, self.desk.book.names, opts) if shelf.state == fh.OK else []
        self.shared.set_title(THEIRS, who.title if who else t("sw_col_person"))
        self.shared.set_rows(hidden_games.shown(rows, self.s, hidden_games.TOOLS))
        if who is None:
            text = ""
        elif shelf.state == fh.OK:
            text = t("fc_line_two", n=len(rows), name=who.title, a=sum(g.ahead > 0 for g in rows), b=sum(g.ahead < 0 for g in rows))
        elif shelf.state == fh.PRIVATE:
            text = t("fc_why_private", name=who.title)
        elif shelf.state == fh.NO_HOURS:
            text = t("fc_why_no_hours", name=who.title)
        else:
            text = t(STATES[shelf.state])
        self.line.setText(text)

    def place_text(self, rows: list[fh.Row]) -> str:
        above, me, below = fh.around(rows)
        if me is None:
            return ""
        t, hours = self.t, self.words.hours
        parts = [t("fc_line_place", place=me.place, n=sum(r.counted for r in rows))]
        if above is not None:
            parts.append(t("fc_line_above", name=above.name, hours=hours(above.ahead)))
        if below is not None and below.ahead < 0:
            parts.append(t("fc_line_below", name=below.name, hours=hours(-below.ahead)))
        return " ".join(parts)


def desk_of(win) -> Optional[fh.Desk]:
    """The desk of the account in the settings; it goes on reading when the page is closed. The phones use the same one."""
    return win.live.engine.friends.get()


def open_friends(win) -> Optional[FriendsDialog]:
    desk = desk_of(win)
    if desk is None:
        tell(win, win.t("fc_err_key"), error=True)
        return None
    dialog = FriendsDialog(win, desk)
    show(dialog)
    return dialog
