"""The window of the game night (v3.6.7): the group on the left, what it can play on the right.

What fits is decided in :mod:`steam_idle.game_night`; its desk goes on reading when the window is closed.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication, QFileDialog, QHBoxLayout, QListWidgetItem, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, ListWidget, RoundMenu, SearchLineEdit,
                                StrongBodyLabel, ToolButton)

from .. import friend_hours as fh, game_night as gn, hidden_games, inventory as inv
from ..market import app_ids
from ..wish_desk import cash
from .common import NameDialog, guard_wheel, in_background, mnemonic_safe, plain, show_path, tell
from .friends_dialog import ERRORS, SOON_MS, STATES, STORE, Words
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, ToolDialog, show

START = "steam://run/{}"
CHOSEN_MS = 700                 # several friends are ticked in a row: read when the last one is
ID = Qt.ItemDataRole.UserRole
COLORS = {gn.ALL: GREEN, gn.SHARE: "", gn.BUY: AMBER}


def reading_text(t, desk: gn.Desk) -> str:
    if desk.step == gn.PEOPLE or not desk.total:
        return t("fc_reading", n=min(desk.done + 1, desk.total), total=desk.total) if desk.total else t("sw_loading_friends")
    return t("ng_reading_" + desk.step, n=min(desk.done, desk.total), total=desk.total)


class NightDialog(ToolDialog):
    news = Signal()             # from the reading thread

    def __init__(self, win, desk: gn.Desk) -> None:
        super().__init__(win, "ng_title", "ng_hint", 1160, 800)
        t, self.desk = self.t, desk
        self.words = Words(t)
        self.rows: list[gn.Pick] = []
        self.group: list[gn.Person] = []
        page = QHBoxLayout()
        page.setSpacing(14)
        page.addWidget(self._people_side())
        page.addWidget(self._games_side(), 1)
        self.viewLayout.addLayout(page, 1)
        self.viewLayout.addWidget(self.status)
        self.draw_btn = self.button("ng_draw", self.draw, primary=True)
        self.copy_btn = self.button("ng_copy", self.copy)
        self.export_btn = self.button("ss_export", self.export)
        self.load_btn = self.button("fc_load", self.load)
        self.stop_btn = self.button("free_stop", desk.stop)
        self.button("tab_settings", self.open_options)

        self.soon = QTimer(self, singleShot=True, interval=SOON_MS)
        self.soon.timeout.connect(self._arrived)
        self.later = QTimer(self, singleShot=True, interval=CHOSEN_MS)
        self.later.timeout.connect(self.want)
        self.news.connect(lambda: self.soon.isActive() or self.soon.start())
        desk.changed = self._told
        self.want()

    # -- building ------------------------------------------------------------------------------------
    def _people_side(self) -> QWidget:
        t, side = self.t, QWidget(self)
        side.setFixedWidth(270)
        lay = QVBoxLayout(side)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)
        lay.addWidget(StrongBodyLabel(t("ng_who"), side))
        self.groups = ComboBox(side)
        self.groups.setAccessibleName(t("ng_groups"))
        self.groups.activated.connect(self._group_picked)
        guard_wheel(self.groups)
        self.save_btn, self.forget_btn = ToolButton(FIF.SAVE, side), ToolButton(FIF.DELETE, side)
        for btn, key, fn in ((self.save_btn, "ng_save", self.save_group), (self.forget_btn, "ng_forget", self.forget_group)):
            btn.setToolTip(plain(t(key)))
            btn.setAccessibleName(plain(t(key)))
            btn.clicked.connect(lambda _c=False, f=fn: f())
        line = QHBoxLayout()
        line.setSpacing(6)
        line.addWidget(self.groups, 1)
        line.addWidget(self.save_btn)
        line.addWidget(self.forget_btn)
        lay.addLayout(line)
        self.find = SearchLineEdit(side)
        self.find.setPlaceholderText(t("ng_find"))
        self.find.textChanged.connect(lambda _x: self._hide_people())
        lay.addWidget(self.find)
        self.people = ListWidget(side)
        self.people.setAccessibleName(t("ng_who"))
        self._before: dict[int, Any] = {}
        self.people.itemPressed.connect(lambda it: self._before.__setitem__(id(it), it.checkState()))
        self.people.itemClicked.connect(self._clicked)
        self.people.itemChanged.connect(self._ticked)
        lay.addWidget(self.people, 1)
        self.unknown = CaptionLabel("", side)
        self.unknown.setWordWrap(True)
        lay.addWidget(self.unknown)
        return side

    def _games_side(self) -> QWidget:
        t, side, w = self.t, QWidget(self), self.words
        lay = QVBoxLayout(side)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)
        line = QHBoxLayout()
        line.setSpacing(8)
        for key in ("ng_kind", "ng_show", "ng_played", "ng_sort"):
            line.addWidget(self._choice(key), 1)
        lay.addLayout(line)
        self.search = SearchLineEdit(side)
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.textChanged.connect(lambda _x: self.fill_games())
        lay.addWidget(self.search)
        self.sums = BodyLabel("", side)
        self.sums.setWordWrap(True)
        lay.addWidget(self.sums)
        self.table = ListTable((
            Column(t("col_name"), lambda r: r.name),
            Column(t("ng_col_state"), self.state_text, 200, key=lambda r: (gn.STATES.index(r.state), len(r.missing)), color=lambda r: COLORS[r.state]),
            Column(t("ng_col_hours"), lambda r: w.played(r.minutes), 155, key=lambda r: r.minutes, right=True),
            Column(t("ng_col_reviews"), lambda r: f"{r.reviews} %" if r.reviews >= 0 else "", 115, key=lambda r: r.reviews, right=True),
            Column(t("ng_col_price"), self.price_text, 135, key=lambda r: r.price if r.missing else -2, right=True, color=lambda r: GREEN if r.cut else ""),
        ), lambda r: r.appid, t, side, search=False, multi=True)
        self.table.apply_look(self.s)
        self.table.show_pictures(self.win.pictures, 0, lambda r: r.appid)
        self.table.activated.connect(lambda r: webbrowser.open(STORE.format(r.appid)))
        self.table.menu.connect(lambda r, pos: self.game_menu(r).exec(pos))
        lay.addWidget(self.table, 1)
        self.drawn = StrongBodyLabel("", side)
        self.drawn.setWordWrap(True)
        self.drawn.hide()
        lay.addWidget(self.drawn)
        note = CaptionLabel(t("ng_no_max"), side)
        note.setWordWrap(True)
        note.setTextColor("#606060", "#a5a5a5")
        lay.addWidget(note)
        return side

    def _choice(self, key: str) -> ComboBox:
        values, box = gn.CHOICES[key], ComboBox(self)
        box.addItems([self.t(f"{key}_{v}") for v in values])
        box.setCurrentIndex(values.index(self.opts[key]))
        box.setAccessibleName(self.t(key))
        box.setToolTip(self.t(key))
        box.currentIndexChanged.connect(lambda i: self.set_option(key, values[max(0, i)]))
        guard_wheel(box)
        return box

    # -- texts ---------------------------------------------------------------------------------------
    def state_text(self, r: gn.Pick) -> str:
        if r.state == gn.SHARE or not r.missing:
            return self.t("ng_state_" + r.state)
        return self.t("ng_lacks", names=", ".join(self.t("ng_me") if p.me else p.name for p in r.missing))

    def price_text(self, r: gn.Pick) -> str:
        if r.free:
            return self.t("ng_free_game") if r.missing else ""
        return cash(self.t, r.price, r.currency) + (f" (−{r.cut} %)" if r.cut else "") if r.price > 0 and r.missing else ""

    # -- the group -----------------------------------------------------------------------------------
    @property
    def opts(self) -> dict[str, Any]:
        return self.desk.options

    def set_option(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.fill_games()

    def ticked(self) -> list[str]:
        return self.opts["ng_people"]

    def _friends(self, ids: list[str]) -> list[str]:
        """Without those who are no friends any more; all of them while nobody is known yet."""
        friends = {f.id for f in self.desk.hours.friends()}
        return [i for i in ids if i in friends or not friends]

    def choose(self, ids: list[str]) -> None:
        """Another group: shown at once, read a moment later. Whoever is no friend any more takes nobody's place."""
        self.win.set_option("ng_people", gn.clean_people(self._friends(ids)))
        self.drawn.hide()
        self.fill()
        if self.opts["ng_open"]:
            self.later.start()

    def _clicked(self, item: QListWidgetItem) -> None:
        """A click on the name ticks it too; Qt itself only reacts to the little box."""
        if self._before.pop(id(item), None) == item.checkState():
            item.setCheckState(Qt.CheckState.Unchecked if item.checkState() == Qt.CheckState.Checked else Qt.CheckState.Checked)

    def _ticked(self, item: QListWidgetItem) -> None:
        ids, who, on = self._friends(self.ticked()), item.data(ID), item.checkState() == Qt.CheckState.Checked
        if on == (who in ids):
            return
        if on and len(ids) >= gn.MOST_PEOPLE:
            tell(self.win, self.t("ng_full", n=gn.MOST_PEOPLE), error=True)
        self.choose([*ids, who] if on else [i for i in ids if i != who])

    def _hide_people(self) -> None:
        words = self.find.text().casefold().split()
        for i in range(self.people.count()):
            item = self.people.item(i)
            item.setHidden(not all(w in item.text().casefold() for w in words))

    def _group_picked(self, i: int) -> None:
        name = self.groups.itemData(i)
        found = next((g for g in self.opts["ng_groups"] if g["name"] == name), None)
        if found is not None:
            self.choose(found["ids"])

    def current_group(self) -> str:
        """Name of the saved group that is ticked right now, "" = none."""
        ids = set(self._friends(self.ticked()))
        return next((g["name"] for g in self.opts["ng_groups"] if ids and set(self._friends(g["ids"])) == ids), "")

    def save_group(self) -> None:
        t = self.t
        if not self.ticked():
            tell(self.win, t("ng_pick_one"), error=True)
            return
        dialog = NameDialog(t("ng_save"), t("ng_save_name"), self.win, plain(t("save_button")), plain(t("schedule_cancel")), self.current_group())
        dialog.box.setMaxLength(gn.NAME_LENGTH)
        if dialog.exec():
            self.win.set_option("ng_groups", gn.with_group(self.opts["ng_groups"], dialog.name(), self.ticked()))
            self.fill()

    def forget_group(self) -> None:
        self.win.set_option("ng_groups", gn.without_group(self.opts["ng_groups"], self.current_group()))
        self.fill()

    # -- reading -------------------------------------------------------------------------------------
    def _told(self) -> None:
        with contextlib.suppress(RuntimeError):         # the window is gone, the reading goes on
            self.news.emit()

    def _arrived(self) -> None:
        if self.closed:
            return
        if not self.desk.running and not self.later.isActive():
            self.want()                 # the group was changed while the one before was being read
        else:
            self.fill()

    def want(self) -> None:
        if self.closed:
            return
        if self.opts["ng_open"] and self.s.api_key.strip():
            self.desk.want(self.ticked())
        self.fill()

    def load(self) -> None:
        if not self.s.api_key.strip():
            tell(self.win, self.t("fc_err_key"), error=True)
            return
        self.desk.start(True, self.ticked())
        self.fill()

    def on_close(self) -> None:
        self.desk.changed = lambda: None
        self.soon.stop()
        self.later.stop()

    # -- what is shown -------------------------------------------------------------------------------
    def fill(self) -> None:
        if self.closed:
            return
        t, desk = self.t, self.desk
        self.group = desk.people(self.ticked(), t("fc_me"))
        self._fill_people()
        unknown = [p.name for p in self.group if p.shelf.state == fh.PRIVATE]
        self.unknown.setText(t("ng_unknown", names=", ".join(unknown)) if unknown else "")
        self.unknown.setVisible(bool(unknown))
        self.load_btn.setEnabled(not desk.running)
        self.stop_btn.setEnabled(desk.running)
        self.fill_games()

    def _fill_people(self) -> None:
        t, ids, box = self.t, set(self.ticked()), self.people
        friends = sorted(self.desk.hours.friends(), key=lambda f: f.id not in ids)      # the group stands on top, the rest by name
        want = []
        for f in friends:
            state = self.desk.hours.book.shelf(f.id).state
            note = t(STATES[state]) if state in (fh.PRIVATE, fh.ERROR) else ""
            want.append((f.id, f"{f.title} ({note})" if note else f.title, f.id in ids))
        box.blockSignals(True)
        if [(box.item(i).data(ID), box.item(i).text()) for i in range(box.count())] != [(i, name) for i, name, _on in want]:
            at = box.verticalScrollBar().value()
            box.clear()
            self._before.clear()
            for who, name, _on in want:
                item = QListWidgetItem(name, box)
                item.setData(ID, who)
                item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            box.verticalScrollBar().setValue(at)
        for i, (_who, _name, on) in enumerate(want):
            box.item(i).setCheckState(Qt.CheckState.Checked if on else Qt.CheckState.Unchecked)
        box.blockSignals(False)
        self._hide_people()
        names, now = [g["name"] for g in self.opts["ng_groups"]], self.current_group()
        self.groups.blockSignals(True)
        self.groups.clear()
        self.groups.addItem(t("ng_group_none"), userData="")
        for name in names:
            self.groups.addItem(name, userData=name)
        self.groups.setCurrentIndex(names.index(now) + 1 if now else 0)
        self.groups.blockSignals(False)
        self.forget_btn.setEnabled(bool(now))

    def fill_games(self) -> None:
        if self.closed:
            return
        t, desk, opts = self.t, self.desk, self.opts
        every = hidden_games.shown(desk.rows(self.group, opts), self.s, hidden_games.TOOLS)
        self.rows = gn.found(gn.shown(every, opts["ng_show"]), self.search.text())
        self.table.set_rows(self.rows)
        self.sums.setText(t("ng_sum", **gn.counts(every)) if len(self.group) > 1 else t("ng_pick_one"))
        for btn in (self.draw_btn, self.copy_btn, self.export_btn):
            btn.setEnabled(bool(self.rows))
        lines = [reading_text(t, desk)] if desk.running else [t(ERRORS[desk.error])] if desk.error else []
        left = gn.candidates(self.group, opts)[1]
        if left:
            lines.append(t("ng_left", n=left))
        self.status.setText("\n".join(lines))

    # -- games ---------------------------------------------------------------------------------------
    def game_menu(self, r: gn.Pick) -> RoundMenu:
        menu = RoundMenu(parent=self)

        def add(icon, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        if all(not p.me for p in r.missing):
            add(FIF.PLAY, "dice_play", lambda: webbrowser.open(START.format(r.appid)))
        add(FIF.SHOPPING_CART, "dlcs_open_store", lambda: webbrowser.open(STORE.format(r.appid)))
        add(FIF.COPY, "ss_ctx_copy_name", lambda: QApplication.clipboard().setText(r.name))
        add(FIF.REMOVE_FROM, "sw_skip_game", lambda: self.skip(r.appid))
        return menu

    def skip(self, appid: int) -> None:
        self.set_option("ng_skip", ", ".join(str(a) for a in sorted({*app_ids(self.opts["ng_skip"]), appid})))

    def draw(self) -> None:
        pick = self.desk.drawn(self.rows)
        if pick is not None:
            self.drawn.setText(self.t("ng_drawn", game=pick.name) + " " + self.state_text(pick))
            self.drawn.show()
            self.table.select(lambda r: r.appid == pick.appid)

    def copy(self) -> None:
        t = self.t
        QApplication.clipboard().setText(gn.invitation(t, [p for p in self.group if p.counted], self.table.model.rows(), self.opts["ng_names"],
                                                       lambda cents, currency: cash(t, cents, currency)))
        tell(self.win, t("ng_copied"))

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        table = self.table
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), "game-night.csv", "CSV (*.csv)")
        if target:
            rows = [tuple(c.text(r) for c in table.model.columns) for r in table.model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, [c.title for c in table.model.columns]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("friends")


def open_night(win) -> Optional[NightDialog]:
    desk = win.live.engine.night.get()
    if desk is None:
        tell(win, win.t("fc_err_key"), error=True)
        return None
    dialog = NightDialog(win, desk)
    show(dialog)
    return dialog
