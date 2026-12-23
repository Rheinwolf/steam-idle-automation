"""The bar below the store search (v4.5.5): what is marked, and the way into the Steam cart.

It only ever puts things into the cart. Buying stays with the person, on Steam's own page.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from dataclasses import replace
from typing import Any, Callable, Iterable

from PySide6.QtCore import QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, FlowLayout, FluentIcon as FIF, MessageBoxBase, PlainTextEdit,
                                PrimaryPushButton, PushButton, SubtitleLabel)

from .. import bundles_view as view, cart
from ..i18n import steam_language
from ..library import own_appids
from .common import ask, in_background, mnemonic_safe, plain, tell
from .tables import Column
from .tool_dialogs import GREEN, cookies


def mark_column(bar: "CartBar", key_of: Callable[[Any], str]) -> Column:
    """The check marks in front of a list."""
    return Column(view.ON, lambda row: view.ON if key_of(row) in bar.marks else view.OFF, 46, search=False,
                  color=lambda row: GREEN if key_of(row) in bar.marks else "")


class CartDialog(MessageBoxBase):
    """The exact list with today's prices, before anything goes into the cart."""

    def __init__(self, win, head: str, rows: str, yes: str) -> None:
        super().__init__(win)
        label = BodyLabel(head, self)
        label.setWordWrap(True)
        self.box = PlainTextEdit(self)
        self.box.setReadOnly(True)
        self.box.setPlainText(rows)
        self.box.setMinimumSize(620, 320)
        self.box.setStyleSheet(self.box.styleSheet() + "\nPlainTextEdit{font-family:Consolas,monospace}")
        for w in (SubtitleLabel(plain(win.t("cart_title")), self), label, self.box):
            self.viewLayout.addWidget(w)
        self.yesButton.setText(plain(yes))
        self.yesButton.setVisible(bool(yes))
        self.cancelButton.setText(plain(win.t("ss_close")))


class CartBar(QWidget):
    changed = Signal()              # other rows are marked now
    moved = Signal(int, int)        # from the thread that fills the cart

    def __init__(self, win, parent: QWidget, shown: Callable[[], Iterable[cart.Mark]]) -> None:
        super().__init__(parent)
        self.win, self.t, self.shown = win, win.t, shown
        self.marks = cart.Marks()
        self.busy = False
        t = self.t
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.text = CaptionLabel("", self)
        self.text.setWordWrap(True)
        self.text.setTextColor("#606060", "#a5a5a5")
        lay.addWidget(self.text)
        row = FlowLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setHorizontalSpacing(8)
        row.setVerticalSpacing(6)
        self.add_btn = PrimaryPushButton(FIF.SHOPPING_CART, mnemonic_safe(plain(t("cart_add"))), self)
        self.open_btn = PushButton(FIF.GLOBE, mnemonic_safe(plain(t("cart_open_btn"))), self)
        self.all_btn = PushButton(FIF.CHECKBOX, "", self)
        self.clear_btn = PushButton(FIF.CANCEL, mnemonic_safe(plain(t("cart_unmark_all"))), self)
        for btn, fn in ((self.add_btn, self.add), (self.open_btn, lambda: self.show_cart("")),
                        (self.all_btn, self.mark_shown), (self.clear_btn, self.clear)):
            btn.clicked.connect(lambda _c=False, go=fn: go())
            row.addWidget(btn)
        lay.addLayout(row)
        self.moved.connect(lambda done, total: self.busy and self.text.setText(t("cart_adding", done=done, total=total)))
        self.name_buttons()
        self._show()

    @property
    def s(self) -> Any:
        return self.win.settings

    def name_buttons(self) -> None:
        self.all_btn.setText(mnemonic_safe(plain(view.mark_all_text(self.t, self.s))))

    # -- marks -----------------------------------------------------------------------------------
    def tick(self, marks: Iterable[cart.Mark], extend: bool = False) -> None:
        """One row: the other way round. Several (Shift): all of them marked."""
        if extend:
            self.marks.set(marks)
        else:
            for mark in marks:
                self.marks.toggle(mark)
        self._show()

    def mark_shown(self) -> None:
        self.marks.set(list(self.shown())[:self.s.cart_max_items])
        self._show()

    def clear(self) -> None:
        self.marks.clear()
        self._show()

    def _show(self) -> None:
        t, n = self.t, len(self.marks)
        self.text.setText(t("cart_marked", n=n, sum=view.money(t, self.marks.total)) if n else t("cart_none"))
        self.add_btn.setEnabled(bool(n) and not self.busy)
        self.clear_btn.setEnabled(bool(n) and not self.busy)
        self.changed.emit()

    # -- into the cart ---------------------------------------------------------------------------
    def _work(self, status: str, work: Callable[[], Any], then: Callable[[Any], None]) -> None:
        self.busy = True
        self._show()
        self.text.setText(status)

        def done(answer: Any) -> None:
            self.busy = False
            self._show()
            if isinstance(answer, Exception):
                text = view.error_text(self.t, answer)
                self.win.live.engine.log(text)
                tell(self.win, text, error=True)
            else:
                then(answer)
        in_background(self, work, done)

    def add(self) -> None:
        """First today's prices and the list, then the cart."""
        if self.busy or not len(self.marks) or cookies(self.win) is None:
            return
        t, s = self.t, self.s
        client = cart.Client(s.free_steam_login_secure, s.price_country)
        marks, limit, language = self.marks.all(), s.cart_max_items, steam_language(t.language)
        owned = own_appids(self.win.live.engine.games or [])
        self._work(t("cart_checking"), lambda: cart.check(marks, owned, client.content(), limit, language=language),
                   lambda plan: self._checked(client, plan))

    def _checked(self, client: cart.Client, plan: cart.Plan) -> None:
        t, s = self.t, self.s
        rows = view.plan_text(t, plan, s.cart_max_items)
        if not plan.lines:
            CartDialog(self.win, t("cart_nothing"), rows.strip(), "").exec()
            return
        head = t("cart_head", n=len(plan.lines), sum=view.money(t, plan.total))
        if s.cart_confirm and not CartDialog(self.win, head, rows, t("cart_go")).exec():
            return
        if 0 < s.cart_warn_total * 100 < plan.total and not ask(
                self.win, t("cart_warn", sum=view.money(t, s.cart_warn_total * 100)), plain(t("cart_title"))):
            return
        self._fill(client, plan, replace(s))

    def _fill(self, client: cart.Client, plan: cart.Plan, s: Any) -> None:
        stop = [False]
        self.win.live.engine.stop_tools["cart"] = (lambda: stop.__setitem__(0, True), lambda: self.busy)

        def moved(done: int, total: int) -> None:
            with contextlib.suppress(RuntimeError):      # the window is gone
                self.moved.emit(done, total)
        self._work(self.t("cart_adding", done=0, total=len(plan.lines)),
                   lambda: client.add(plan.lines, batch=s.cart_batch, wait=s.cart_pause_ms / 1000,
                                      should_stop=lambda: stop[0], on_progress=moved),
                   lambda added: self._added(plan, added))

    def _added(self, plan: cart.Plan, added: cart.Added) -> None:
        text = view.result_text(self.t, added)
        if self.s.cart_unmark:
            self.marks.drop(x.mark.key for x in added.done)
            self.marks.drop(m.key for m, why in plan.left_out if why in (cart.IN_CART, cart.OWNED))
            self._show()
        self.win.live.engine.log(text)
        self.text.setText(text)
        tell(self.win, text, error=bool(added.missing))
        if added.done:
            self.show_cart(self.s.cart_open)

    def show_cart(self, where: str) -> None:
        """Open the cart; "" = the button, which always opens something."""
        address = view.cart_address(where or ("steam" if self.s.cart_open == "steam" else "browser"))
        if address.startswith("steam:"):
            QDesktopServices.openUrl(QUrl(address))
        elif address:
            webbrowser.open(address)
