"""The Steam check (v3.3.7): which question to Steam is answered as expected, what needs it, and its lines in the settings.

The questions are in :mod:`steam_idle.steam_check`, the work in :mod:`steam_idle.steam_check_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any

from PySide6.QtWidgets import QApplication

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, StrongBodyLabel

from .. import steam_check as sc
from ..steam_check_desk import CheckDesk
from .common import plain, tell
from .part_base import Part
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog, show

ORDER = {state: n for n, state in enumerate((sc.CHANGED, *(s for s in sc.STATES if s in sc.TROUBLE and s != sc.CHANGED)))}


def color(state: str) -> str:
    return GREEN if state in sc.GOOD else RED if state == sc.CHANGED else GREY if state in (sc.NO_KEY, sc.NO_LOGIN, sc.OFF, sc.NEW) else AMBER


def when(at: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(at)) if at else ""


def head_text(t, desk: CheckDesk) -> str:
    return desk.sum_text(t) if desk.view.at else t("sc_s_" + sc.NEW)


def now_text(t, desk: CheckDesk) -> str:
    """What is going on, or when it was looked last."""
    v = desk.view
    if v.running:
        return t("sc_step", n=v.n, of=v.of, name=t("sc_p_" + v.asking)) if v.asking else t("sc_running")
    return t("gw_checked", date=when(v.at)) if v.at else ""


class CheckDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "sc_title", "sc_hint", 1120, 780)
        t, self.desk = self.t, win.live.engine.steam_check
        self.head = StrongBodyLabel("", self)
        self.viewLayout.addWidget(self.head)

        def state(r: tuple[sc.Probe, sc.Row]) -> str:
            f = r[1].found
            return t("sc_s_" + f.state) + (f" ({t('sc_slow_tag')})" if sc.slow(f, self.s.sc_slow) else "")
        self.table = self.list((
            Column(t("sc_col_what"), lambda r: t("sc_p_" + r[0].id), 270),
            Column(t("mk_col_state"), state, 290, key=lambda r: ORDER.get(r[1].found.state, len(ORDER)), color=lambda r: color(r[1].found.state)),
            Column(t("sc_col_uses"), lambda r: sc.uses(t, r[0])),
            Column(t("sc_col_good"), lambda r: when(r[1].good), 150, key=lambda r: r[1].good)), lambda r: r[0].id, multi=True)
        self.table.table.selectionModel().selectionChanged.connect(lambda *_a: self._picked())
        self.why = BodyLabel("", self)
        self.why.setWordWrap(True)
        self.viewLayout.insertWidget(self.viewLayout.indexOf(self.status), self.why)
        self.look_btn = self.button("sc_look", lambda: self._start(()), primary=True)
        self.one_btn = self.button("sc_one", lambda: self._start([r[0].id for r in self.table.selected()]))
        self.stop_btn = self.button("mk_stop", lambda: win.live.post(self.desk.stop))
        self.copy_btn = self.button("sc_copy", self.copy)
        self.button("tab_settings", self.open_options)
        win.live.steam_check.connect(self._news)
        win.live.post(self.desk.wake)
        self.refresh()

    def on_close(self) -> None:
        self.win.live.steam_check.disconnect(self._news)

    def open_options(self) -> None:
        self.reject()
        self.win.open_settings("steam_check")

    def _news(self, _none: Any) -> None:
        self.refresh()

    def _start(self, only) -> None:
        def go() -> None:
            if not self.desk.start(only) and not self.desk.running:
                tell(self.win, self.t("acc_busy" if self.desk.blocked() else "sc_none"), error=True)
        self.win.live.post(go)

    def copy(self) -> None:
        QApplication.clipboard().setText(self.desk.report(self.t))
        tell(self.win, self.t("ai_copied"))

    def refresh(self) -> None:
        if self.closed:
            return
        v = self.desk.view
        self.head.setText(head_text(self.t, self.desk))
        self.status.setText(now_text(self.t, self.desk))
        self.table.set_rows([(p, v.rows[p.id]) for p in sc.PROBES])
        self.look_btn.setEnabled(not v.running)
        self.stop_btn.setEnabled(v.running)
        self.copy_btn.setEnabled(bool(v.at))
        self._picked()

    def _picked(self) -> None:
        """What the state of the marked line means and what can be done about it."""
        t, rows = self.t, self.table.selected()
        self.one_btn.setEnabled(bool(rows) and not self.desk.view.running)
        text = ""
        if len(rows) == 1:
            probe, row = rows[0]
            state, tech = row.found.state, sc.technical(row.found)
            text = f"{t('sc_p_' + probe.id)} · {t('sc_g_' + probe.group)}" + (f" · {tech}" if tech and state != sc.OFF else "")
            text += f"\n{t('sc_col_uses')}: {sc.uses(t, probe)}"
            if state not in sc.GOOD:
                text += "\n" + t("sc_w_" + state)
        self.why.setText(plain(text))
        self.why.setVisible(bool(text))


def open_check(win) -> CheckDialog:
    dialog = CheckDialog(win)
    show(dialog)
    return dialog


class SteamCheck(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.steam_check
        self.look = self.button("sc_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("sc_open", lambda: open_check(self.win), FIF.COMPLETED))
        self.state = self.note()
        self.win.live.steam_check.connect(lambda _none: self.sync())
        self.win.live.post(self.desk.wake)

    def sync(self) -> None:
        self.say(self.state, "\n".join(x for x in (head_text(self.t, self.desk), now_text(self.t, self.desk)) if x))
        self.look.setEnabled(not self.desk.view.running)
