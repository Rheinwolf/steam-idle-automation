"""Pace template of one game: how the app would unlock from now on, and an own profile for it (v4.9.3).

The rules are in :mod:`steam_idle.unlock_pacing` and :mod:`steam_idle.pace_templates`. Nothing is unlocked here.
"""
from __future__ import annotations

import contextlib
import io
from datetime import datetime
from typing import Any, Iterable, NamedTuple

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import LineEdit, PushButton

from .. import pace_templates, unlock_pacing as up
from ..eta import format_eta_duration
from .common import in_background, mnemonic_safe, plain, tell
from .tables import Column
from .tool_dialogs import GREY, ToolDialog


class Step(NamedTuple):
    place: int
    name: str
    display: str
    wait: float
    due: datetime
    copied: bool                    # from the profile, not from the worldwide rate


def preview(rows: Iterable[Any], options: dict, times: dict[str, int] | None, now: datetime) -> list[Step]:
    """The plan for what is still locked, without the chance in the pauses."""
    rows = [r for r in rows if not r.protected]
    names = [r.name for r in rows]
    shown = {r.name: r.display or r.name for r in rows}
    rates = {r.name: r.percent for r in rows if r.percent is not None}
    plan = up.build_plan([r.name for r in rows if not r.achieved], names, rates, options, times, lambda: 0.5)
    return [Step(i, name, shown[name], wait, due, bool(times and times.get(name, 0) > 0))
            for i, (name, wait, due) in enumerate(up.clock_plan(plan, now, options, lambda: 0.5), 1)]


class PaceDialog(ToolDialog):
    def __init__(self, win, appid: int, name: str, rows: Iterable[Any]) -> None:
        super().__init__(win, name, "pace_view_hint")
        t = self.t
        self.appid, self.name, self.rows = int(appid), name, list(rows)
        self.asked = 0                      # only the newest question may answer
        self.box = LineEdit(self)
        self.box.setText(up.clean_games(self.s.ach_pace_games).get(str(self.appid), ""))
        self.box.setPlaceholderText(plain(t("pace_friend")))
        self.box.setAccessibleName(plain(t("pace_view_own")))
        self.box.setMinimumWidth(200)
        self.box.returnPressed.connect(self.load)
        self.show_btn = PushButton(mnemonic_safe(plain(t("pace_view_load"))), self)
        self.show_btn.clicked.connect(lambda _c=False: self.load())
        self.row(t("pace_view_own"), self.box, self.show_btn)
        self.table = self.list((
            Column("#", lambda r: str(r.place), 46, key=lambda r: r.place, right=True),
            Column(t("achv_col_display"), lambda r: r.display),
            Column(t("pace_col_wait"), lambda r: format_eta_duration(t, r.wait), 130, key=lambda r: r.wait, right=True),
            Column(t("pace_col_due"), lambda r: f"{r.due:%Y-%m-%d %H:%M}", 165, key=lambda r: r.due),
            Column(t("pace_col_from"), lambda r: t("pace_from_profile" if r.copied else "pace_from_world"), 160,
                   color=lambda r: "" if r.copied else GREY)), lambda r: r.name)
        self.use_btn = self.button("pace_view_use", self.use, primary=True)
        self.drop_btn = self.button("pace_view_drop", self.drop)
        self.drop_btn.setEnabled(bool(self.box.text()))
        self.load()

    def options(self) -> dict:
        """The settings with the profile typed here in front, as if the pace after a profile were on."""
        games = {str(self.appid): self.box.text().strip()}
        return {**up.for_game(up.options_from(self.s), games, self.appid), "ach_pace_mode": up.MODE_FRIEND}

    def load(self) -> None:
        text = self.box.text().strip()
        if text and up.parse_friend(text) is None:
            self.status.setText(self.t("pace_err_invalid"))
            return
        self.asked += 1
        asked, options, key = self.asked, self.options(), self.s.api_key
        names = [r.name for r in self.rows if not r.protected]
        folder = pace_templates.folder()
        self.show_btn.setEnabled(False)
        self.status.setText(self.t("pace_checking"))

        def done(answer: Any) -> None:
            if not self.closed and asked == self.asked:
                self.show_btn.setEnabled(True)
                self.arrived(answer, options)

        in_background(self.win, lambda: pace_templates.find(options, key, self.appid, names, folder), done)

    def arrived(self, answer: Any, options: dict) -> None:
        t = self.t
        if isinstance(answer, Exception):
            self.status.setText(t("pace_err_network"))
            return
        steps = preview(self.rows, options, answer.times, datetime.now())
        self.table.set_rows(steps)
        lines = [f"{number}: {t('pace_err_' + code)}" for number, code in answer.reasons]
        if answer.times:
            whole = sum(step.wait for step in steps)
            lines.append(t("pace_view_sum", n=len(steps), cover=answer.cover, number=answer.number,
                           time=format_eta_duration(t, whole)).replace("..", "."))    # "12 Min." ends a sentence
        elif steps:
            lines.append(t("pace_view_none"))
        if self.s.ach_pace_mode != up.MODE_FRIEND:
            lines.append(t("pace_view_off"))
        self.status.setText("\n".join(lines))

    def _keep(self, games: dict[str, str], message: str) -> None:
        self.win.set_option("ach_pace_games", games)
        self.drop_btn.setEnabled(str(self.appid) in games)
        tell(self.win, self.t(message, name=self.name))

    def use(self) -> None:
        friend = up.parse_friend(self.box.text())
        if friend is None:
            self.status.setText(self.t("pace_err_invalid"))
            return
        self._keep({**up.clean_games(self.s.ach_pace_games), str(self.appid): friend[1]}, "pace_view_saved")
        self.load()

    def drop(self) -> None:
        games = up.clean_games(self.s.ach_pace_games)
        games.pop(str(self.appid), None)
        self.box.clear()
        self._keep(games, "pace_view_dropped")
        self.load()
