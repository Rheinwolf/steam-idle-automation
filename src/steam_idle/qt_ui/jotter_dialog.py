"""The own notes about the games (v3.5.5): the window with all of them, the page of one game, and the lines in the settings.

The rules are in :mod:`steam_idle.jotter`, the notes are kept by :mod:`steam_idle.jotter_desk`.
"""
from __future__ import annotations

import contextlib
import dataclasses
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtWidgets import QFileDialog

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, PlainTextEdit, PushButton, RoundMenu, SearchLineEdit, StrongBodyLabel

from .. import hidden_games, inventory as inv, jotter as jt, shame_pile as sp
from ..diary_desk import hours
from ..jotter_desk import count, state_text, status_text, sum_text
from .common import ask, in_background, mnemonic_safe, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

ORDER = {state: i for i, state in enumerate(sp.STATES)}


def day_text(at: int) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(at)) if at else ""


class NoteDialog(ToolDialog):
    """What the person says about one game."""

    def __init__(self, win, row: jt.Row) -> None:
        super().__init__(win, "jot_title", "", 680, 560)
        t, self.desk, self.game = self.t, win.live.engine.jotter, row
        self.scale, self.saved, self.account = self.desk.options["jot_scale"], False, self.desk.account
        name = StrongBodyLabel(plain(row.name), self)
        name.setWordWrap(True)
        self.viewLayout.addWidget(name)
        self.text = PlainTextEdit(self)
        self.text.setPlainText(row.note.text)
        self.text.setPlaceholderText(plain(t("jot_text")))
        self.text.setAccessibleName(plain(t("jot_col_note")))
        self.viewLayout.addWidget(self.text, 1)
        self.letters = CaptionLabel("", self)
        self.date = PushButton(mnemonic_safe(plain(t("jot_date"))), self)
        self.date.clicked.connect(lambda _c=False: self.insert_date())
        self.row(self.date, self.letters)
        self.rating, self.state, self.pin = ComboBox(self), ComboBox(self), CheckBox(plain(t("jot_pin")), self)
        step = jt.STEPS[self.scale]
        self.rating.addItems([jt.rating_text(n * step, self.scale) if n else plain(t("jot_no_rating")) for n in jt.steps(self.scale)])
        self.rating.setCurrentIndex(jt.step_of(row.note.rating, self.scale))
        self.states = (sp.AUTO, *sp.MARKS)
        self.state.addItems([plain(t("pile_state_" + (x or "auto"))) for x in self.states])
        self.known()
        self.pin.setChecked(row.note.pin)
        for box, title in ((self.rating, "jot_col_rating"), (self.state, "pile_col_state")):
            box.setMinimumWidth(180)
            box.setAccessibleName(plain(t(title)))
        self.row(plain(t("jot_col_rating")), self.rating, plain(t("pile_col_state")), self.state)
        self.viewLayout.addWidget(self.pin)
        self.viewLayout.addWidget(self.status)
        self.save_btn = self.button("save_do", self.save, primary=True)
        self.clear_btn = self.button("jot_clear", self.clear)
        self.clear_btn.setEnabled(not row.note.empty)
        if row.note.at and not row.note.empty:
            self.status.setText(f"{plain(t('jot_col_at'))}: {day_text(row.note.at)}")
        self.text.textChanged.connect(self.counted)
        self.counted()
        win.live.pile.connect(self._pile)
        self.text.setFocus()

    def known(self) -> None:
        """The state is that of the pile of shame, which does not count every game and may still be reading."""
        self.state.setCurrentIndex(self.states.index(self.game.state) if self.game.by_hand and self.game.state in self.states else 0)
        self.state.setEnabled(bool(self.game.state))

    def _pile(self, _none: Any) -> None:
        if not self.closed and not self.game.state and (row := self.desk.row(self.game.appid, hidden_games.TOOLS)) is not None:
            self.game = dataclasses.replace(self.game, state=row.state, by_hand=row.by_hand)
            self.known()

    def on_close(self) -> None:
        self.win.live.pile.disconnect(self._pile)

    def counted(self) -> None:
        n = len(jt.whole(self.text.toPlainText()))
        self.letters.setText(self.t("jot_letters", n=n, max=jt.TEXT_MAX))
        self.save_btn.setEnabled(n <= jt.TEXT_MAX)

    def insert_date(self) -> None:
        self.text.insertPlainText(time.strftime("%Y-%m-%d: "))
        self.text.setFocus()

    def fields(self) -> dict[str, Any]:
        """Only what was changed: a rating of 83 stays 83 although it is shown as four stars."""
        old, out = self.game.note, {}
        if (text := jt.tidy(self.text.toPlainText())) != old.text:
            out["text"] = text
        if (n := self.rating.currentIndex()) != jt.step_of(old.rating, self.scale):
            out["rating"] = n * jt.STEPS[self.scale]
        if self.pin.isChecked() != old.pin:
            out["pin"] = self.pin.isChecked()
        return out

    def new_state(self) -> Optional[str]:
        """``None`` = it stays as it is."""
        state = self.states[max(0, self.state.currentIndex())]
        return state if self.state.isEnabled() and state != (self.game.state if self.game.by_hand else sp.AUTO) else None

    def save(self) -> None:
        fields, state, game, account = self.fields(), self.new_state(), self.game, self.account

        def work() -> bool:
            if not self.desk.write(game.appid, fields, seen=game.note.at if fields else None, account=account, name=game.name):
                return False
            if state is not None:
                self.desk.mark(game.appid, state)
            return True
        self.save_btn.setEnabled(False)
        self.win.live.call(work, self.win, self.answered)

    def answered(self, got: Any) -> None:
        """The page only closes once its words are really taken."""
        if self.closed:
            return
        self.counted()
        if got is True:
            self.saved = True
            self.done(1)
        else:
            refused(self.win, got)

    def clear(self) -> None:
        clear(self.win, [self.game], self.account, self.answered)

    def reject(self) -> None:
        if not self.saved and (self.fields() or self.new_state() is not None) and not ask(self.win, self.t("jot_lose"), self.t("jot_title")):
            return
        super().reject()


def refused(win, got: Any) -> None:
    tell(win, f"{got.__class__.__name__}: {got}" if isinstance(got, Exception) else win.t("jot_changed"), error=True)


def clear(win, rows: list[jt.Row], account: str, done: Optional[Callable[[Any], None]] = None) -> None:
    """``account``: whose notes the person was looking at. ``done`` gets True once they are gone."""
    desk, notes = win.live.engine.jotter, {r.appid: r.note.at for r in rows if not r.note.empty}
    if notes and ask(win, win.t("jot_clear_ask", n=len(notes)), win.t("jot_title")):
        win.live.call(lambda: desk.clear(notes, account=account), win, done or (lambda got: None if got is True else refused(win, got)))


class JotterDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "jot_title", "jot_hint", 1120, 780)
        t, self.desk = self.t, win.live.engine.jotter
        self.scale = self.desk.options["jot_scale"]
        self.sums, self.state = BodyLabel("", self), CaptionLabel("", self)
        for label in (self.sums, self.state):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for _key in jt.SHOWN:
            self.shown.addItem("")
        self.shown.setMinimumWidth(300)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(260)
        self.row(self.shown, self.search)
        self.table = ListTable((
            Column(t("col_name"), lambda r: ("📌 " if r.note.pin else "") + r.name, 250, key=lambda r: r.name.casefold()),
            Column(t("jot_col_note"), lambda r: r.line),
            Column(t("jot_col_rating"), lambda r: jt.rating_text(r.note.rating, self.scale), 110, key=lambda r: r.note.rating),
            Column(t("pile_col_state"), lambda r: state_text(t, r), 160, key=lambda r: ORDER.get(r.state, -1)),
            Column(t("jot_col_at"), lambda r: "" if r.note.empty else day_text(r.note.at), 180, key=lambda r: 0 if r.note.empty else r.note.at),
            Column(t("room_col_hours"), lambda r: hours(t, r.minutes) if r.here else "", 140, key=lambda r: r.minutes, right=True)), lambda r: r.appid, t, self, search=False, multi=True)
        self.table.apply_look(self.s)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid)
        self.table.menu.connect(lambda row, at: self.menu(self.marked(row)).exec(at))
        self.table.activated.connect(lambda row: open_note(self.win, row.appid, row.name))
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(self.status)
        self.button("jot_open", self.open_one, primary=True)
        self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.textChanged.connect(lambda _x: self.fill())
        win.live.jotter.connect(self._news)
        win.live.pile.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.jotter.disconnect(self._news)
        self.win.live.pile.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return jt.SHOWN[max(0, self.shown.currentIndex())]

    def fill(self) -> None:
        t, words, rows = self.t, self.search.text().casefold().split(), self.desk.rows(hidden_games.TOOLS)
        self.scale = self.desk.options["jot_scale"]
        for i, key in enumerate(jt.SHOWN):
            self.shown.setItemText(i, plain(f"{t('gone_show_all' if key == jt.ALL else 'jot_show_' + key)} ({count(rows, key)})"))
        self.sums.setText(plain(sum_text(t, rows, self.scale)))
        text = status_text(t, self.desk)
        self.state.setText(plain(text))
        self.state.setVisible(bool(text))
        self.table.set_rows([r for r in rows if jt.fits(r, self.show_key) and jt.found(r, words)])

    def marked(self, row: Any) -> list[jt.Row]:
        """The selected rows if the one that was clicked is among them, otherwise only that one."""
        chosen = self.table.selected()
        return chosen if any(r.appid == row.appid for r in chosen) else [row]

    def menu(self, rows: list[jt.Row]) -> RoundMenu:
        t, menu, account = self.t, RoundMenu(parent=self), self.desk.account

        def item(icon: Any, key: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        if len(rows) == 1:
            item(FIF.EDIT, "jot_open", lambda: open_note(self.win, rows[0].appid, rows[0].name))
            item(FIF.GLOBE, "free_ctx_open_steam", lambda: webbrowser.open(f"https://store.steampowered.com/app/{rows[0].appid}/"))
        if any(not r.note.empty for r in rows):
            item(FIF.DELETE, "jot_clear", lambda: clear(self.win, rows, account))
        return menu

    def open_one(self) -> None:
        rows = self.table.selected()
        if rows:
            open_note(self.win, rows[0].appid, rows[0].name)
        else:
            tell(self.win, self.t("pile_first"), error=True)

    def export(self) -> None:
        """The list that is shown, with the whole notes and the ratings in points, as a table for any spreadsheet."""
        t, table = self.t, self.table.model
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(t("ss_export")), f"game-notes-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            titles = [c.title for c in table.columns]
            rows = [(r.name, r.note.text, str(r.note.rating or ""), *(c.text(r) for c in table.columns[3:])) for r in table.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [*titles[:2], f"{titles[2]} (1-100)", *titles[3:]]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("jotter")


def open_jotter(win) -> JotterDialog:
    dialog = JotterDialog(win)
    show(dialog)
    return dialog


def open_note(win, appid: int, name: str = "") -> None:
    """The page of one game, from any list of the program."""
    desk = win.live.engine.jotter

    def there(_got: Any) -> None:
        show(NoteDialog(win, desk.page(appid, name)))
    win.live.call(desk.wake, win, there)            # the notes may not have been read yet


class Jotter(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.jotter
        self.row(self.button("gone_show", lambda: open_jotter(self.win), FIF.EDIT, primary=True))
        self.state = self.note()
        self.win.live.jotter.connect(lambda _none: self.sync())
        self.sync()

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk.rows(hidden_games.TOOLS), self.desk.options["jot_scale"])))))
