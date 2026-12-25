"""The watch list of the Steam market (v4.9.9): what is watched, what rang, and the page to change one alarm.

Nothing on these pages buys or sells; "open on the market" opens the browser and that is where it ends.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from dataclasses import replace
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QGridLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, MessageBoxBase,
                                PrimaryPushButton, PushButton, RoundMenu, SubtitleLabel)

from .. import engine_market_watch as emw, market as mk, market_watch as mw, price_history as ph
from ..cache_manager import age_text
from ..engine_catalog import num
from .common import DecimalBox, IntBox, NameDialog, ask, flow_row, guard_wheel, mnemonic_safe, plain, tell
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED

DEAREST = 1_000_000.0


class AlarmDialog(MessageBoxBase):
    """The rules of one thing (or the same change rules for several new ones)."""

    def __init__(self, win, entry: mw.Entry) -> None:
        super().__init__(win)
        self.t, self.entry = win.t, entry
        t = self.t
        title = SubtitleLabel(entry.name, self)
        title.setWordWrap(True)
        self.viewLayout.addWidget(title)
        if entry.price:
            self.viewLayout.addWidget(CaptionLabel(t("mw_now", price=emw.money(t, entry.price, entry.currency)), self))
        grid = QGridLayout()
        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(8)
        grid.setColumnStretch(0, 1)
        self.viewLayout.addLayout(grid)
        self.boxes: dict[str, Any] = {}

        def line(key: str, text: str, box) -> None:
            label = BodyLabel(text, self)
            label.setWordWrap(True)
            box.setAccessibleName(text)
            box.setFixedWidth(170)
            guard_wheel(box)
            grid.addWidget(label, grid.rowCount(), 0)
            grid.addWidget(box, grid.rowCount() - 1, 1)
            self.boxes[key] = box

        def number(key: str, text: str, high: int) -> None:
            box = IntBox(self)
            box.setRange(0, high)
            box.setValue(getattr(entry, key))
            line(key, text, box)
        for key in ("below", "above"):
            money = DecimalBox(self)
            money.setRange(0.0, DEAREST)
            money.setDecimals(2)
            money.setSingleStep(0.1)
            money.setSuffix(" " + mk.CURRENCIES.get(entry.currency, ""))
            money.setValue(getattr(entry, key) / 100)
            line(key, t("mw_" + key), money)
        number("drop", t("mw_drop"), mw.LIMITS["mw_new_drop"][2])
        number("rise", t("mw_rise"), mw.LIMITS["mw_new_rise"][2])
        self.days = ComboBox(self)
        self.days.addItems([t(f"mw_days_{n}") for n in mw.SPANS])
        self.days.setCurrentIndex(mw.SPANS.index(entry.days))
        line("days", t("mw_days"), self.days)
        number("minutes", t("mw_own"), mw.LIMITS["mw_minutes"][2])
        self.once = CheckBox(mnemonic_safe(t("mw_once")), self)
        self.once.setChecked(entry.once)
        self.viewLayout.addWidget(self.once)
        self.widget.setFixedWidth(min(620, win.width() - 40))
        self.yesButton.setText(mnemonic_safe(plain(t("save_button"))))
        self.cancelButton.setText(mnemonic_safe(plain(t("close_ask_cancel"))))
        self.boxes["below"].setFocus()

    def values(self) -> dict[str, Any]:
        """What was chosen. Whoever sets an alarm wants it on."""
        box = self.boxes
        out = {"below": round(box["below"].value() * 100), "above": round(box["above"].value() * 100),
               **{key: int(box[key].value()) for key in ("drop", "rise", "minutes")},
               "days": mw.SPANS[max(0, self.days.currentIndex())], "once": self.once.isChecked()}
        return {**out, "on": True}


class WatchView(QWidget):
    def __init__(self, page) -> None:
        super().__init__(page)
        self.page, self.win, self.t = page, page.win, page.t
        t = self.t
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        row = flow_row()
        self.look_btn = self._button(FIF.SYNC, "mw_look", self.look_now, PrimaryPushButton)
        self.link_btn = self._button(FIF.LINK, "mw_add_link", self.add_link)
        self.edit_btn = self._button(FIF.EDIT, "mw_edit", self.edit)
        self.remove_btn = self._button(FIF.REMOVE_FROM, "mw_remove", self.remove)
        self.options_btn = self._button(FIF.SETTING, "mk_tab_options", self.open_options)
        self.clear_btn = self._button(FIF.DELETE, "mw_clear", lambda: self.watch.clear_log())
        for btn in (self.look_btn, self.link_btn, self.edit_btn, self.remove_btn, self.options_btn, self.clear_btn):
            row.addWidget(btn)
        lay.addLayout(row)
        self.state = CaptionLabel("", self)
        self.state.setWordWrap(True)
        lay.addWidget(self.state)
        self.list, self.past = self._table(), self._past_table()
        lay.addWidget(self.list, 3)
        self.past_title = CaptionLabel(t("mw_past"), self)
        lay.addWidget(self.past_title)
        lay.addWidget(self.past, 1)
        self._soon = QTimer(self, singleShot=True, interval=150)
        self._soon.timeout.connect(self.refresh)
        self.win.live.market_watch.connect(lambda _status: self._soon.start() if self.isVisible() else None)
        self.list.table.selectionModel().selectionChanged.connect(lambda *_a: self._buttons())

    @property
    def watch(self) -> mw.Watch:
        return self.win.live.engine.market_watch

    def _button(self, icon, key: str, fn: Callable[[], Any], kind=PushButton) -> PushButton:
        btn = kind(icon, mnemonic_safe(plain(self.t(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    # -- the lists -------------------------------------------------------------------------------------
    def _state_of(self, e: mw.Entry) -> str:
        return "off" if not e.on else "rang" if e.fired else "on"

    def _table(self) -> ListTable:
        t = self.t
        table = ListTable((
            Column(plain(t("mk_col_name")), lambda e: e.name),
            Column(plain(t("mk_col_game")), lambda e: e.game or f"App {e.game_appid}", 140),
            Column(plain(t("mw_col_price")), lambda e: emw.money(t, e.price, e.currency), 120, key=lambda e: e.price, right=True),
            Column(plain(t("mw_col_change")), lambda e: ph.percent(emw.change_of(e)), 90, right=True,
                   key=lambda e: -1000 if (c := emw.change_of(e)) is None else c,
                   color=lambda e: "" if not (c := emw.change_of(e)) else GREEN if c > 0 else RED),
            Column(plain(t("mw_col_rule")), lambda e: emw.rules_text(t, e), 240, color=lambda e: "" if e.armed else GREY),
            Column(plain(t("mk_col_state")), lambda e: t("mw_state_" + self._state_of(e)), 120,
                   color=lambda e: {"off": GREY, "rang": AMBER}.get(self._state_of(e), "")),
            Column(plain(t("mw_col_checked")), lambda e: age_text(e.checked) or "–", 90, key=lambda e: -e.checked, right=True,
                   color=lambda _e: GREY)),
            lambda e: e.key, t, self, search=False, multi=True)
        table.show_pictures(self.win.pictures, 0, lambda e: e.game_appid)
        table.activated.connect(lambda e: self.edit([e]))
        table.menu.connect(lambda e, pos: self.row_menu(e).exec(pos))
        return table

    def _past_table(self) -> ListTable:
        t = self.t
        table = ListTable((
            Column(plain(t("inv_col_time")), lambda a: time.strftime("%Y-%m-%d %H:%M", time.localtime(a.time)), 175, key=lambda a: a.time),
            Column(plain(t("mw_col_alarm")), lambda a: emw.alarm_text(t, a))),
            lambda a: (a.time, a.key, a.kind), t, self, search=False)
        table.activated.connect(lambda a: self.page.show_history(a.key, a.name))
        return table

    def row_menu(self, entry: mw.Entry) -> RoundMenu:
        rows = self.list.selected()
        rows = rows if any(e.key == entry.key for e in rows) else [entry]
        keys, off = [e.key for e in rows], all(not e.on for e in rows)
        menu = RoundMenu(parent=self)
        for icon, key, fn in (
                (FIF.EDIT, "mw_edit", lambda: self.edit(rows)),
                (FIF.PLAY if off else FIF.PAUSE, "mw_turn_on" if off else "mw_turn_off",
                 lambda: [self.watch.edit(k, on=off) for k in keys]),
                (FIF.SYNC, "mw_look", lambda: self.look_now(keys)),
                (FIF.DATE_TIME, "mw_from_now", lambda: self.watch.count_from_now(keys)),
                (FIF.HISTORY, "ph_title", lambda: self.page.show_history(entry.key, entry.name)),
                (FIF.GLOBE, "mk_open_market", lambda: [webbrowser.open(mk.market_url(k)) for k in keys[:5]]),
                (FIF.COPY, "ss_ctx_copy_name", lambda: QApplication.clipboard().setText("\n".join(e.name for e in rows))),
                (FIF.REMOVE_FROM, "mw_remove", lambda: self.remove(rows))):
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a, fn=fn: (fn(), self.refresh()))
            menu.addAction(action)
        return menu

    # -- what is meant ------------------------------------------------------------------------------------
    def add(self, things: Iterable[tuple[str, str, str]]) -> None:
        """(market key, name, game): one opens its page, several start with the rules for new ones."""
        found, watch = list(dict.fromkeys(t for t in things if t[0])), self.watch
        if not found:
            return
        currency = self.win.live.engine.watch_currency()
        made = [watch.get(key) or watch.fresh(key, name, game, currency) for key, name, game in found]
        if len(made) == 1:
            self.edit(made)
            return
        new = [e for e in made if watch.get(e.key) is None]
        count = watch.put(new)
        if count:
            self._look([e.key for e in new])
        text = self.t("mw_added", n=num(self.t, count))
        full = count < len(new)
        tell(self.win, text + (" " + self.t("mw_full", n=num(self.t, mw.MOST)) if full else ""), error=full)
        self.refresh()

    def add_link(self) -> None:
        t = self.t
        box = NameDialog(plain(t("mw_add_link")), t("mw_link_hint"), self.win, plain(t("mw_add")), plain(t("close_ask_cancel")))
        box.box.setMaxLength(2000)
        if not box.exec():
            return
        key = mw.key_from_link(box.name())
        if key:
            self.add([(key, "", "")])
        else:
            tell(self.win, t("mw_link_bad"), error=True)

    def edit(self, rows: Optional[list[mw.Entry]] = None) -> None:
        """One thing with everything it has; several get the same change rules and keep their wish prices."""
        rows = rows or self.list.selected()
        if not rows:
            return
        first = rows[0] if len(rows) == 1 else replace(rows[0], below=0, above=0)
        dialog = AlarmDialog(self.win, first)
        if len(rows) > 1:
            for key in ("below", "above"):
                dialog.boxes[key].setEnabled(False)
        if not dialog.exec():
            return
        values = dialog.values()
        if len(rows) > 1:
            del values["below"], values["above"]
        new = []
        for e in rows:
            if self.watch.get(e.key) is not None:
                self.watch.edit(e.key, **values)
            elif self.watch.put([replace(e, **values)]):
                new.append(e.key)
            else:
                tell(self.win, self.t("mw_full", n=num(self.t, mw.MOST)), error=True)
        if new:
            self._look(new)
            tell(self.win, self.t("mw_added", n=num(self.t, len(new))))
        self.refresh()

    def remove(self, rows: Optional[list[mw.Entry]] = None) -> None:
        rows = rows or self.list.selected()
        if rows and ask(self.win, self.t("mw_remove_ask", n=num(self.t, len(rows))), plain(self.t("mw_remove"))):
            self.watch.remove([e.key for e in rows])
            self.refresh()

    def look_now(self, keys: Optional[list[str]] = None) -> None:
        self._look(keys if keys is not None else [e.key for e in self.list.selected()] or None)

    def _look(self, keys: Optional[list[str]]) -> None:
        engine = self.win.live.engine
        engine.post(lambda: engine.look_at_prices(keys))

    def open_options(self) -> None:
        self.win.switchTo(self.win.settings_page)
        self.win.settings_page.open("watch")

    # -- look ------------------------------------------------------------------------------------------------
    def refresh(self) -> None:
        entries, past, t = self.watch.entries(), self.watch.recent(), self.t
        self.list.set_rows(sorted(entries, key=lambda e: e.name.casefold()))
        self.past.set_rows(past)
        for widget in (self.past, self.past_title, self.clear_btn):
            widget.setVisible(bool(past))
        self.state.setText(emw.state_text(t, self.watch.status) if entries else t("mw_empty_hint"))
        self._buttons()

    def _buttons(self) -> None:
        some = bool(self.list.selected())
        st = self.watch.status
        self.look_btn.setEnabled(bool(self.list.model.rows()) and st.state not in (mw.RUNNING, mw.RESTING))
        self.edit_btn.setEnabled(some)
        self.remove_btn.setEnabled(some)

    def apply_look(self, settings: Any) -> None:
        self.list.apply_look(settings)
        self.past.apply_look(settings)
