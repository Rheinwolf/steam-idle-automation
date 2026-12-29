"""The hidden games (v3.2.2): hide one with a way back, and a page to hide and show many at once."""
from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass
from typing import Iterable

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import InfoBar, InfoBarIcon, InfoBarPosition, PushButton, SearchLineEdit, SegmentedWidget

from .. import hidden_games
from ..i18n import decimal_comma
from ..stats_dashboard import hours_text
from .common import add_tabs, mnemonic_safe, plain
from .tables import Column
from .tool_dialogs import ToolDialog, show

HIDDEN, SHOWN = TABS = ("hidden", "shown")
UNDO_MS = 8000


def set_hidden(win, appids: Iterable[int], hide: bool = True) -> None:
    win.set_option("hidden_games", hidden_games.with_game(win.settings, appids, hide))
    win.overview.refresh()


def hide_game(win, appid: int, name: str) -> InfoBar:
    """Out of sight at once; the notice has the way back."""
    set_hidden(win, [appid])
    t = win.t
    bar = InfoBar(InfoBarIcon.SUCCESS, "", plain(t("hide_done", name=name)), duration=UNDO_MS, position=InfoBarPosition.TOP_RIGHT, parent=win)
    bar.undo = PushButton(mnemonic_safe(plain(t("hide_undo"))), bar)
    bar.undo.clicked.connect(lambda _c=False: (set_hidden(win, [appid], False), bar.close()))
    bar.addWidget(bar.undo)
    bar.adjustSize()
    bar.show()  # only now: its place depends on the width with the button
    return bar


@dataclass(frozen=True)
class Line:
    appid: int
    name: str
    hours: float


class HiddenDialog(ToolDialog):
    """Two lists, the hidden games and all others."""

    def __init__(self, win) -> None:
        super().__init__(win, "hide_title", "hide_hint", 860, 680)
        t, german = self.t, decimal_comma(self.t.language)
        self.tab = HIDDEN
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, [(tab, t("hide_tab_" + tab)) for tab in TABS], self.set_tab)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.refresh())
        self.row(self.tabs, self.search)
        self.table = self.list((
            Column(t("col_name"), lambda g: g.name),
            Column(t("col_hours"), lambda g: hours_text(g.hours, german), 140, key=lambda g: g.hours, right=True),
            Column(t("col_appid"), lambda g: str(g.appid), 110, key=lambda g: g.appid, right=True)), lambda g: g.appid, multi=True)
        self.table.show_pictures(win.pictures, 0, lambda g: g.appid)
        self.table.activated.connect(lambda g: self.change([g.appid]))
        self.move_btn = self.button("hide_back", self.change_picked, primary=True)
        self.all_btn = self.button("hide_back_all", lambda: self.change(hidden_games.ids(self.s)))
        self.button("tab_settings", self.open_options)
        self.set_tab(HIDDEN if self.s.hidden_games else SHOWN)

    def lines(self) -> list[Line]:
        hidden, games = hidden_games.ids(self.s), {g.appid: g for g in self.win.games()}
        if self.tab == SHOWN:
            found = [Line(a, g.name, g.playtime_hours) for a, g in games.items() if a not in hidden]
        else:           # also what left the library meanwhile
            found = [Line(a, games[a].name, games[a].playtime_hours) if a in games else Line(a, f"App {a}", 0.0) for a in hidden]
        words = self.search.text().casefold().split()
        return sorted((x for x in found if all(w in x.name.casefold() or w == str(x.appid) for w in words)), key=lambda x: x.name.casefold())

    def set_tab(self, tab: str) -> None:
        self.tab = tab
        self.tabs.setCurrentItem(tab)
        self.move_btn.setText(mnemonic_safe(plain(self.t("hide_back" if tab == HIDDEN else "hide_btn"))))
        self.refresh()

    def refresh(self) -> None:
        rows, hidden = self.lines(), len(self.s.hidden_games)
        self.table.set_rows(rows)
        self.all_btn.setVisible(self.tab == HIDDEN and hidden > 0)
        self.move_btn.setEnabled(bool(rows))
        self.status.setText(self.t("hide_count_line", n=hidden) if hidden else self.t("hide_none"))

    def change_picked(self) -> None:
        rows = self.table.selected()
        if rows:
            self.change([g.appid for g in rows])
        else:
            self.status.setText(self.t("save_pick_first"))

    def change(self, appids: Iterable[int]) -> None:
        set_hidden(self.win, appids, self.tab == SHOWN)
        self.refresh()

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("library")


def open_hidden(win) -> None:
    show(HiddenDialog(win))
