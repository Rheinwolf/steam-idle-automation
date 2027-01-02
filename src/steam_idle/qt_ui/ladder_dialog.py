"""The whole ranking as Steam Ladder named it (v4.0.7): everybody in the last answer, not only the next few. Rules: :mod:`steam_idle.rank_hunter`.

It shows what lies on this computer. How many names that are is up to Steam Ladder: 100, more for its supporters.
"""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import webbrowser
from dataclasses import dataclass, replace
from typing import Any, Optional

from PySide6.QtCore import QLocale, QTimer, QUrl

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import HyperlinkLabel, LineEdit, SegmentedWidget

from .. import rank_hunter as rh
from ..rank_engine import account_id
from ..rank_words import Words
from .common import add_tabs, in_background, locale_of, plain
from .tables import LIVE, Column
from .tool_dialogs import GREY, ToolDialog, show

PROFILE = "https://steamcommunity.com/profiles/{}"


@dataclass(frozen=True)
class Row:
    place: int
    steam_id: str
    name: str
    hours: float
    gap: float                      # to the own hours, above 0 = ahead of me
    speed: Optional[float]          # hours a day, None = not known yet
    me: bool


def rows_of(ladder: rh.Ladder, own_id: str) -> list[Row]:
    """Everybody in this list, best first."""
    days = (ladder.at - ladder.before_at) / 86400 if ladder.before_at else 0.0

    def speed(p: rh.Player) -> Optional[float]:
        return max(0.0, p.hours - ladder.before[p.steam_id]) / days if days > 0 and p.steam_id in ladder.before else None

    return [Row(i, p.steam_id, p.name, p.hours, p.hours - ladder.hours, speed(p), bool(own_id) and p.steam_id == own_id)
            for i, p in enumerate(ladder.players, 1)]


class LadderDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "rk_all_title", "rk_all_hint", 1000, 760)
        t, self.words, self.locale_ = self.t, Words(win.t), locale_of(win.t.language)
        self.ladder: Optional[rh.Ladder] = None
        self.own_id, self.area, self.busy = "", win.settings.rank_ladder_area, False
        self.areas = SegmentedWidget(self)
        add_tabs(self.areas, ((name, plain(t("rk_" + name))) for name in rh.AREAS), self.choose)
        self.search = LineEdit(self)
        self.search.setPlaceholderText(t("chase_col_name"))
        self.search.setAccessibleName(t("chase_col_name"))
        self.search.setClearButtonEnabled(True)
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.link = HyperlinkLabel(QUrl(rh.LADDER_SITE), "steamladder.com", self)       # a condition of their API
        self.row(self.areas, self.search, self.link)

        def color(r: Row) -> str:
            return LIVE if r.me else ""

        self.table = self.list((
            Column(t("rk_col_rank"), lambda r: self.words.place(r.place), 100, key=lambda r: r.place, right=True, color=color),
            Column(t("chase_col_name"), lambda r: r.name, color=color),
            Column(t("rk_col_hours"), lambda r: self.words.hours(r.hours), 130, key=lambda r: r.hours, right=True, color=color),
            Column(t("chase_col_gap"), lambda r: "" if r.me else self.words.gap(r.gap), 140, key=lambda r: r.gap, right=True, color=color),
            Column(t("chase_col_speed"), lambda r: "–" if r.speed is None else self.words.hours(r.speed, 1), 170, right=True,
                   key=lambda r: -1.0 if r.speed is None else r.speed, color=lambda r: color(r) or (GREY if r.speed is None else ""))), lambda r: r.place)
        self.table.activated.connect(self.open_profile)
        self.load_btn = self.button("rk_ladder_load", self.load)
        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.tick)
        self.timer.start()
        self.tick()
        self.read()

    def on_close(self) -> None:
        self.timer.stop()

    def open_profile(self, r: Row) -> None:
        if r.steam_id.isdigit():
            webbrowser.open(PROFILE.format(r.steam_id))

    def load(self) -> None:
        self.win.live.engine.ask_ladder(only_load=True)
        self.tick()

    def tick(self) -> None:
        """The button, and the new list as soon as an answer is there."""
        keeper = self.win.live.engine.rank
        was, self.busy = self.busy, keeper.busy
        self.load_btn.setEnabled(keeper.can_ask() and self.win.settings.rank_ladder and bool(self.win.settings.ladder_key.strip()))
        if was and not self.busy:
            self.read()
        elif self.busy and not was:
            self.status.setText(self.t("rk_ladder_asking"))

    def read(self) -> None:
        keeper, s = self.win.live.engine.rank, self.win.settings

        def work() -> tuple[str, Optional[rh.Ladder]]:
            own = account_id(s)
            return own, keeper.ladder(own)
        in_background(self, work, self._read)

    def _read(self, got: Any) -> None:
        if self.closed or isinstance(got, Exception):
            return
        self.own_id, self.ladder = got
        known = [name for name in rh.AREAS if self.ladder and self.ladder.of(name).players]
        for name in rh.AREAS:
            self.areas.widget(name).setVisible(name in known)
        if known and self.area not in known:
            self.area = known[0]
        self.areas.setCurrentItem(self.area)
        self.fill()

    def choose(self, area: str) -> None:
        self.area = area
        self.fill()

    def fill(self) -> None:
        ladder = self.ladder.of(self.area) if self.ladder else None
        if ladder is not None:
            ladder = replace(ladder, hours=self.ladder.hours)     # the other areas keep only what is theirs
        rows = rows_of(ladder, self.own_id) if ladder else []
        words = self.search.text().casefold().split()
        self.table.set_rows([r for r in rows if all(w in r.name.casefold() for w in words)])
        self.status.setText(self.state(ladder, rows))

    def state(self, ladder: Optional[rh.Ladder], rows: list[Row]) -> str:
        """How many names there are, from when, and what is missing to get among them."""
        error = self.win.live.engine.rank.error
        parts = [self.t("rk_err_" + error)] if error else []
        if not rows:
            return " ".join([*parts, self.t("trophy_empty")])
        when = self.locale_.toString(_dt.datetime.fromtimestamp(ladder.at), QLocale.FormatType.ShortFormat)
        parts.append(self.t("rk_all_state", n=self.words.number(len(rows)), when=when))
        if ladder.hours and rows[-1].gap > 0 and not any(r.me for r in rows):
            parts.append(self.t("rk_all_missing", place=self.words.place(rows[-1].place), hours=self.words.hours(rows[-1].gap)))
        return " ".join(parts)


def open_ladder(win) -> LadderDialog:
    dialog = LadderDialog(win)
    show(dialog)
    return dialog
