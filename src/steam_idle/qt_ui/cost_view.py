"""What idling costs in electricity, on the statistics page (v3.0.9). Rules: :mod:`steam_idle.power_cost`."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
from typing import Optional

from PySide6.QtCore import QDate, QLocale, Qt, QTimer
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, FluentIcon as FIF, SimpleCardWidget, StrongBodyLabel, TitleLabel, ToolButton

from .. import config as cfg
from .. import power_cost as pc
from ..i18n import decimal_comma
from ..stats_dashboard import hours_text, money, plain_number
from .common import in_background, plain

GREY = ("#606060", "#a5a5a5")
REFRESH_MS = 60_000     # the recorder writes every five minutes, midnight has no appointment
COLUMNS = ("cost_col_cost", "cost_col_kwh", "cost_col_pc", "cost_col_games")


class CostCard(SimpleCardWidget):
    """One plain amount, a small table, and in words how it was estimated."""

    def __init__(self, win, parent=None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        t = self.t
        self.comma = decimal_comma(t.language)
        self.report: Optional[pc.Report] = None
        self._loading = self._again = False
        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 14, 20, 16)
        lay.setSpacing(6)
        top = QHBoxLayout()
        top.addWidget(StrongBodyLabel(t("cost_title"), self))
        top.addStretch(1)
        self.gear = ToolButton(FIF.SETTING, self)
        self.gear.setToolTip(plain(t("tab_settings")))
        self.gear.clicked.connect(lambda _c=False: win.open_settings("cost"))
        top.addWidget(self.gear)
        lay.addLayout(top)

        self.head, self.amount = CaptionLabel("", self), TitleLabel("–", self)
        self.head.setTextColor(*GREY)
        lay.addWidget(self.head)
        lay.addWidget(self.amount)

        grid = QGridLayout()
        grid.setHorizontalSpacing(28)
        grid.setVerticalSpacing(4)
        self.cells: dict[str, list[CaptionLabel]] = {}
        for row, key in enumerate(("",) + pc.PERIODS):
            names = [t(c) for c in COLUMNS] if not key else ["–"] * len(COLUMNS)
            line = [CaptionLabel(text, self) for text in [t("cost_p_" + key) if key else "", *names]]
            for col, label in enumerate(line):
                if not (row and col):
                    label.setTextColor(*GREY)
                grid.addWidget(label, row, col, Qt.AlignmentFlag.AlignRight if col else Qt.AlignmentFlag.AlignLeft)
            self.cells[key] = line
        grid.setColumnStretch(len(COLUMNS) + 1, 1)
        lay.addSpacing(4)
        lay.addLayout(grid)
        lay.addSpacing(4)
        self.note = CaptionLabel("", self)
        self.note.setTextColor(*GREY)
        self.note.setWordWrap(True)
        lay.addWidget(self.note)
        self.timer = QTimer(self)
        self.timer.setInterval(REFRESH_MS)
        self.timer.timeout.connect(self.refresh)

    # -- reading ---------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.timer.start()
        self.refresh()

    def hideEvent(self, e) -> None:  # noqa: N802
        self.timer.stop()
        super().hideEvent(e)

    def refresh(self) -> None:
        """A year of runs is a file of some megabytes, so it is read on a thread."""
        if self._loading:
            self._again = True
            return
        self._loading = True
        opts, folder = pc.options_from(self.win.settings), cfg.DATA_DIR

        def done(answer) -> None:
            self._loading = False
            if isinstance(answer, Exception):
                self.win.log.logger.warn("stats", f"electricity costs not counted: {answer}")
            else:
                self.show_report(answer, opts)
            if self._again:
                self._again = False
                self.refresh()
        in_background(self, lambda: pc.report(folder, opts), done)

    # -- showing ---------------------------------------------------------------------------
    def _cash(self, value: float, currency: str) -> str:
        return "≈ " + money(value, currency, self.comma)

    def show_report(self, r: pc.Report, opts: dict) -> None:
        t, self.report = self.t, r
        currency = opts["cost_currency"]
        self.head.setText(t("cost_p_" + opts["cost_main"]))
        self.amount.setText(self._cash(r.periods[opts["cost_main"]].cost, currency))
        for key, p in r.periods.items():
            texts = (self._cash(p.cost, currency), plain_number(p.kwh, self.comma, 2) + " kWh",
                     hours_text(p.seconds / 3600, self.comma), hours_text(p.games / 3600, self.comma))
            for label, text in zip(self.cells[key][1:], texts):
                label.setText(text)
        self.note.setText("\n".join(self.notes(r, opts)))

    def notes(self, r: pc.Report, opts: dict) -> list[str]:
        t, currency = self.t, opts["cost_currency"]

        def watts(key: str) -> str:
            return plain_number(opts[key], self.comma, 1, trim=True)
        price = plain_number(opts["cost_price"], self.comma, 4, trim=True)
        basis = t("cost_estimate", watts=watts("cost_watts"), price=f"{price} {'€' if currency == 'EUR' else currency}")
        lines = [basis + (" " + t("cost_typical") if r.typical else "")]
        if opts["cost_anyway"] != pc.NEVER:
            lines.append(t("cost_extra_note", watts=watts("cost_extra_watts")))
        more = [t("cost_around", cost=money(r.around, currency, self.comma))]
        if r.per_thousand is not None:
            more.append(t("cost_thousand", cost=money(r.per_thousand, currency, self.comma)))
        lines.append(" ".join(more))
        if r.since is None:
            lines.append(t("cost_none"))
        else:
            day = _dt.date.fromtimestamp(r.since)
            shown = QLocale(t.language.replace("-", "_")).toString(QDate(day.year, day.month, day.day), QLocale.FormatType.ShortFormat)
            lines.append(t("cost_since", day=shown))
        return lines
