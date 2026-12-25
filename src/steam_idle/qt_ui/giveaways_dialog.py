"""Free games at Epic, GOG and Prime Gaming as a list (v5.0.2). The buttons only open the page of the store."""
from __future__ import annotations

import webbrowser

from .. import giveaways as gw
from ..giveaway_desk import until_text, when
from .common import tell
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show


def status_text(t, desk) -> str:
    """How many there are, when that was looked up, and which store did not answer."""
    view = desk.view
    if view.running:
        return t("gw_looking")
    if not view.checked:
        return t("gw_never")
    soon = sum(r.state == gw.SOON for r in view.rows)
    lines = [t("gw_sum", n=view.open, soon=soon) + " · " + t("gw_checked", date=when(view.checked))]
    return "\n".join(lines + [t("gw_err_" + code, store=t("gw_store_" + store)) for store, code in view.errors])


def state_of(r: gw.Row) -> tuple[str, str]:
    """Text key and colour."""
    if r.done:
        return "gw_state_done", GREY
    if r.ending:
        return "gw_state_ending", AMBER
    return ("gw_state_now", GREEN) if r.state == gw.NOW else ("gw_state_soon", "")


class GiveawaysDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "gw_title", "gw_hint", 940, 620)
        t, self.desk = self.t, win.live.engine.giveaways
        self.table = self.list((
            Column(t("dlcs_col_game"), lambda r: r.gift.name),
            Column(t("gw_col_store"), self._store_text, 220),
            Column(t("gw_col_until"), lambda r: until_text(t, r), 190, key=lambda r: (r.gift.end or 9e12, r.gift.start)),
            Column(t("gw_col_state"), lambda r: t(state_of(r)[0]), 140, color=lambda r: state_of(r)[1])),
            lambda r: r.gift.key, multi=True)
        self.table.activated.connect(lambda r: self.visit([r]))
        self.open_btn = self.button("gw_open", self.visit, primary=True)
        self.done_btn = self.button("gw_done", self.mark)
        self.look_btn = self.button("gw_look", lambda: win.live.post(self.desk.start))
        win.live.giveaways.connect(self._news)
        self.fill()

    def on_close(self) -> None:
        self.win.live.giveaways.disconnect(self._news)

    def _store_text(self, r: gw.Row) -> str:
        return f"Prime · {r.gift.via}" if r.gift.via else self.t("gw_store_" + r.gift.store)

    def _news(self, _none) -> None:
        self.fill()

    def fill(self) -> None:
        view = self.desk.view
        self.table.set_rows([r for r in view.rows if not (r.done and self.s.gw_hide_done)])
        self.status.setText(status_text(self.t, self.desk))
        self.look_btn.setEnabled(not view.running)

    def picked(self) -> list[gw.Row]:
        shown = [r for r in self.desk.view.rows if not (r.done and self.s.gw_hide_done)]
        found = self.table.selected() or (shown if len(shown) == 1 else [])    # a single line needs no click
        if not found:
            tell(self.win, self.t("gw_pick"), error=True)
        return found

    def visit(self, lines=None) -> None:
        for url in list(dict.fromkeys(r.gift.url for r in lines or self.picked()))[:5]:
            webbrowser.open(url)

    def mark(self) -> None:
        found = self.picked()
        if found:
            keys, done = [r.gift.key for r in found], not all(r.done for r in found)
            self.win.live.post(lambda: self.desk.mark(keys, done))


def open_giveaways(win) -> GiveawaysDialog:
    dialog = GiveawaysDialog(win)
    show(dialog)
    return dialog
