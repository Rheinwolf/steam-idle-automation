"""Games that were at 100 % and are not any more (v3.2.0): the list, and the lines about it in the settings."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any, Callable

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, FluentIcon as FIF, RoundMenu

from .. import hidden_games, perfect_games as pg
from ..perfect_desk import ERRORS
from .common import ask, mnemonic_safe, tell
from .part_base import Part
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp else ""


def status_text(t, desk) -> str:
    view = desk.view
    if view.running:
        return t("perfect_looking")
    lines = [t("perfect_sum", n=f"{view.perfect:,}", lost=f"{desk.open_for(hidden_games.TOOLS):,}") + " · "
             + t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(view.good)))] if view.good else []
    if view.error:
        lines.append(t(ERRORS[view.error]))
    return "\n".join(lines) or t("perfect_never")


def state_text(t, r: pg.Lost, opts: dict[str, Any]) -> str:
    """What becomes of this game."""
    if r.back:
        text = t("perfect_state_back", date=day(r.back))
    elif r.free:
        text = t("perfect_state_free")
    elif r.kind != pg.OLD and opts["perfect_on"] and opts["perfect_again"] == pg.WAIT:
        text = t("perfect_state_wait", date=day(r.at + opts["perfect_wait_days"] * pg.DAY))
    else:
        text = t("perfect_state_hand")
    return f"{text} · {t('cal_muted')}" if r.muted else text


def what_text(t, r: pg.Lost) -> str:
    return t("perfect_what_" + r.kind) + (f" (+{r.total - r.before:,})" if r.kind == pg.NEW else "")


def colour(r: pg.Lost) -> str:
    return GREEN if r.back else GREY if r.muted or r.kind == pg.OLD else AMBER


class PerfectDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "perfect_title", "perfect_hint", 1080, 680)
        t, self.desk = self.t, win.live.engine.perfect
        self.opts = pg.options_from(self.s)
        self.table = self.list((
            Column(t("dlcs_col_game"), lambda r: r.name),
            Column(t("perfect_col_what"), lambda r: what_text(t, r), 230, color=colour),
            Column(t("perfect_col_now"), lambda r: f"{r.unlocked:,} / {r.total:,}", 120, key=lambda r: r.missing, right=True),
            Column(t("perfect_col_when"), lambda r: day(r.at), 110, key=lambda r: r.at),
            Column(t("gw_col_state"), lambda r: state_text(t, r, self.opts), 250)), lambda r: r.appid, multi=True)
        self.table.show_pictures(win.pictures, 0, lambda r: r.appid)
        self.table.activated.connect(self.open_game)
        self.table.menu.connect(lambda r, pos: self.game_menu(r).exec(pos))
        self.again_btn = self.button("perfect_unlock", self.unlock, primary=True)
        self.look_btn = self.button("perfect_look", lambda: win.live.post(self.desk.start))
        self.button("tab_settings", self.open_options)
        win.live.perfect.connect(self._news)
        self.fill()

    def on_close(self) -> None:
        self.win.live.perfect.disconnect(self._news)

    def _news(self, _none) -> None:
        self.fill()

    def fill(self) -> None:
        view, self.rows = self.desk.view, hidden_games.shown(self.desk.view.rows, self.s, hidden_games.TOOLS)
        self.table.set_rows(self.rows)
        text = status_text(self.t, self.desk)
        self.status.setText(text if self.rows or not view.good else text + "\n" + self.t("perfect_none"))
        self.look_btn.setEnabled(not view.running)
        self.again_btn.setEnabled(any(not r.back and not r.free for r in self.rows))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("achievements")

    def open_game(self, r: pg.Lost) -> None:
        self.done(0)
        self.win.open_achievements(r.appid, r.name)

    def unlock(self, rows: Any = None) -> None:
        """The chosen games, or all of them when none is chosen."""
        rows = [r for r in rows or self.table.selected() or self.rows if not r.back and not r.free]
        if not rows or not ask(self.win, self.t("perfect_ask", n=f"{len(rows):,}"), self.t("perfect_title")):
            return
        ids = [r.appid for r in rows]
        self.win.live.post(lambda: self.desk.unlock_again(ids))
        tell(self.win, self.t("perfect_queued", n=f"{len(rows):,}"))

    def _action(self, menu: RoundMenu, icon, text: str, fn: Callable[[], Any]) -> None:
        action = Action(icon, mnemonic_safe(text), menu)
        action.triggered.connect(lambda *_a: fn())
        menu.addAction(action)

    def game_menu(self, r: pg.Lost) -> RoundMenu:
        menu = RoundMenu(parent=self)
        self._action(menu, FIF.CERTIFICATE, self.t("lib_ctx_ach_view"), lambda: self.open_game(r))
        if not r.back and not r.free:
            self._action(menu, FIF.SYNC, self.t("perfect_unlock"), lambda: self.unlock([r]))
        self._action(menu, FIF.RINGER, self.t("cal_unmute" if r.muted else "cal_mute"),
                     lambda: self.win.live.post(lambda: self.desk.mute([r.appid], not r.muted)))
        return menu


def open_perfect(win) -> PerfectDialog:
    dialog = PerfectDialog(win)
    show(dialog)
    return dialog


class Perfect(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.perfect
        self.look = self.button("perfect_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("perfect_show", lambda: open_perfect(self.win), FIF.MENU))
        self.state = self.note()
        self.win.live.perfect.connect(lambda _none: self.sync())

    def sync(self) -> None:
        self.say(self.state, status_text(self.t, self.desk))
        self.look.setEnabled(not self.desk.running)
