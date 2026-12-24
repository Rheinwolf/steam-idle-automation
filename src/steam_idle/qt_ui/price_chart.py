"""What something cost over time (v4.7.6): the chart, and the page with it for one thing of the Steam market."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional, Sequence

from PySide6.QtCore import QLocale, QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QToolTip, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, ComboBox, getFont, isDarkTheme, themeColor

from .. import config as cfg, inventory as inv, market as mk, market_history as mh, price_history as ph
from ..cache_manager import age_text
from ..engine_catalog import num
from .common import guard_wheel, in_background, plain, show_path, tell
from .tool_dialogs import ToolDialog

EPOCH = _dt.date(1970, 1, 1)


def date_of(day: int) -> _dt.date:
    return EPOCH + _dt.timedelta(days=day)


class PriceChart(QWidget):
    """A line over days, with bars for the pieces sold. Plain painter, no chart library (those use the GPU)."""
    LEFT, TOP, RIGHT, BOTTOM, BARS = 84, 12, 14, 24, 44

    def __init__(self, language: str, parent=None) -> None:
        super().__init__(parent)
        self.locale_ = QLocale(language.replace("-", "_"))
        self.points: list[tuple[int, int, int]] = []        # day, value, pieces (0 = no bar)
        self.money: Callable[[int], str] = str
        self.tip: Callable[[int, int, int], str] = lambda _d, v, _n: self.money(v)
        self.hover = -1
        self.setMinimumHeight(220)
        self.setMouseTracking(True)

    def set_points(self, points: Sequence[tuple[int, int, int]]) -> None:
        self.points, self.hover = list(points), -1
        self.update()

    def name(self, day: int) -> str:
        return self.locale_.toString(date_of(day), QLocale.FormatType.ShortFormat)

    def _x(self, day: int) -> float:
        first, last = self.points[0][0], self.points[-1][0]
        room = self.width() - self.LEFT - self.RIGHT
        return self.LEFT + (room / 2 if last == first else room * (day - first) / (last - first))

    def point_at(self, x: float) -> int:
        """The nearest point, -1 without any."""
        return min(range(len(self.points)), key=lambda i: abs(self._x(self.points[i][0]) - x), default=-1)

    def mouseMoveEvent(self, e) -> None:  # noqa: N802
        i = self.point_at(e.position().x())
        if i != self.hover:
            self.hover = i
            self.update()
        if i >= 0:
            day, value, pieces = self.points[i]
            QToolTip.showText(e.globalPosition().toPoint(), f"{self.name(day)}: {self.tip(day, value, pieces)}", self)

    def leaveEvent(self, _e) -> None:  # noqa: N802
        self.hover = -1
        QToolTip.hideText()
        self.update()

    def paintEvent(self, _e) -> None:  # noqa: N802
        if not self.points:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setFont(getFont(12))
        ink = QColor("#ffffff" if isDarkTheme() else "#000000")
        muted, faint = QColor(ink), QColor(ink)
        muted.setAlpha(150)
        faint.setAlpha(40)
        most = max(n for _d, _v, n in self.points)
        floor = self.height() - self.BOTTOM
        base = floor - (self.BARS + 8 if most else 0)
        low, high = min(v for _d, v, _n in self.points), max(v for _d, v, _n in self.points)
        spare = max(1.0, (high - low) * 0.08)
        bottom, top = max(0.0, low - spare), high + spare

        def y(value: float) -> float:
            return base - (base - self.TOP) * (value - bottom) / (top - bottom)

        for value in sorted({low, (low + high) // 2, high} if high - low > 3 else {low, high}):
            p.setPen(faint)
            p.drawLine(QPointF(self.LEFT, y(value)), QPointF(self.width() - self.RIGHT, y(value)))
            p.setPen(muted)
            p.drawText(QRectF(0, y(value) - 9, self.LEFT - 8, 18),
                       int(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter), self.money(value))
        accent = themeColor()
        if most:
            bar = QColor(ink)
            bar.setAlpha(70)
            span = max(1, self.points[-1][0] - self.points[0][0])
            width = max(1.0, min(14.0, (self.width() - self.LEFT - self.RIGHT) / span * 0.7))
            for day, _value, pieces in self.points:
                h = self.BARS * pieces / most
                if h > 0:
                    p.fillRect(QRectF(self._x(day) - width / 2, floor - max(1.0, h), width, max(1.0, h)), bar)
        line = QPainterPath(QPointF(self._x(self.points[0][0]), y(self.points[0][1])))
        for day, value, _pieces in self.points[1:]:
            line.lineTo(self._x(day), y(value))
        area = QPainterPath(line)
        area.lineTo(self._x(self.points[-1][0]), base)
        area.lineTo(self._x(self.points[0][0]), base)
        area.closeSubpath()
        shade = QColor(accent)
        shade.setAlpha(36)
        p.fillPath(area, shade)
        p.setPen(QPen(accent, 2))
        p.drawPath(line)
        marked = self.hover if self.hover >= 0 else 0 if len(self.points) == 1 else -1
        if marked >= 0:
            day, value, _pieces = self.points[marked]
            p.setBrush(accent)
            p.drawEllipse(QPointF(self._x(day), y(value)), 4, 4)
        self._days(p, muted, floor)

    def _days(self, p: QPainter, color: QColor, floor: int) -> None:
        first, last = self.points[0][0], self.points[-1][0]
        p.setPen(color)
        wide = p.fontMetrics().horizontalAdvance(self.name(last)) + 24
        count = max(1, min(6, last - first, int((self.width() - self.LEFT - self.RIGHT) // wide) - 1))
        for i in range(count + 1 if last > first else 1):
            day = first + round((last - first) * i / count)
            left = min(max(0.0, self._x(day) - wide / 2), self.width() - wide)
            p.drawText(QRectF(left, floor + 4, wide, self.BOTTOM - 4), int(Qt.AlignmentFlag.AlignCenter), self.name(day))


def span_name(t: Callable[..., str], days: int) -> str:
    return plain(t(f"il_span_{days}") if days else t("ph_span_all"))


class SpanBox(ComboBox):
    """Which days a chart or list shows."""

    def show_days(self, days: int) -> None:
        self.blockSignals(True)
        self.setCurrentIndex(ph.SPANS.index(days if days in ph.SPANS else ph.SPANS[-1]))
        self.blockSignals(False)


def span_box(owner: QWidget, t: Callable[..., str], days: int, pick: Callable[[int], Any]) -> SpanBox:
    box = SpanBox(owner)
    box.addItems([span_name(t, n) for n in ph.SPANS])
    box.setAccessibleName(plain(t("inv_col_time")))
    box.show_days(days)
    box.currentIndexChanged.connect(lambda i: pick(ph.SPANS[i]) if i >= 0 else None)
    guard_wheel(box)
    return box


class PriceDialog(ToolDialog):
    """The price history of one thing. What is kept is there at once, Steam is only asked when it is old."""

    def __init__(self, win, key: str, name: str, desk: Optional[inv.InventoryDesk] = None,
                 client: Optional[mk.MarketClient] = None) -> None:
        super().__init__(win, name, width=940, height=600)
        self.key, self.name = key, name
        # without a login Steam answers as well, in US dollars
        self.client = client or (desk.client if desk is not None and not desk.closed else mk.OpenMarket())
        self.currency = desk.currency if desk is not None else self.s.market_currency
        self.book = desk.past if desk is not None else ph.Book(cfg.CACHE_DIR)
        self.history = ph.History()
        self.busy = False
        self.span = span_box(self, self.t, self.s.inventory_chart_days, self.pick)
        self.row(self.span)
        self.numbers = CaptionLabel("", self)
        self.numbers.setWordWrap(True)
        self.viewLayout.addWidget(self.numbers)
        self.chart = PriceChart(self.t.language, self)
        self.chart.money = self.money
        self.chart.tip = lambda _day, value, sold: f"{self.money(value)} · {self.t('ph_sold', n=num(self.t, sold))}"
        self.viewLayout.addWidget(self.chart, 1)
        self.viewLayout.addWidget(self.status)
        self.again = self.button("ph_refresh", self.ask_steam)
        self.save = self.button("ss_export", self.export)
        self.button("mk_open_market", lambda: webbrowser.open(mk.market_url(self.key)))
        self.show_history(self.book.get(key, self.currency) or ph.History())
        if not self.book.young(key, self.currency, self.s.inventory_history_hours):
            in_background(self.win, lambda: mh.look(cfg.CACHE_DIR, key), self._looked)

    def _looked(self, found: Any) -> None:
        """v4.8.2: the history of the whole market may know it. Young enough saves Steam a question."""
        if self.closed:
            return
        known = isinstance(found, ph.History) and bool(found.days)
        if known and not self.history.days:
            self.show_history(found)
        if not (known and self.history is found and time.time() - found.time < self.s.inventory_history_hours * 3600):
            self.ask_steam()

    def money(self, cents: int) -> str:
        return mk.money_text(cents, self.history.currency or self.currency, self.t("mk_comma") == ",")

    def pick(self, days: int) -> None:
        self.span.show_days(days)
        self.win.set_option("inventory_chart_days", days)
        self.show_history(self.history)

    def show_history(self, history: ph.History) -> None:
        self.history, t = history, self.t
        days = ph.spread(history.days, self.s.inventory_chart_days, int(time.time() // ph.DAY))
        self.chart.set_points(days)
        self.save.setEnabled(bool(history.days))
        if days:
            short, prices = ph.shorten(history), [price for _d, price, _n in days]
            self.numbers.setText(t("ph_numbers", last=self.money(days[-1][1]), low=self.money(min(prices)),
                                   high=self.money(max(prices)), sold=num(t, sum(n for _d, _p, n in days)),
                                   month=ph.percent(short.month), year=ph.percent(short.year)))
        else:
            self.numbers.setText(t("ph_none") if history.time else "")
        if not self.busy:
            self.status.setText(t("kept_from", age=age_text(history.time)) if history.time else "")

    def ask_steam(self) -> None:
        if self.busy:
            return
        self.busy = True
        self.again.setEnabled(False)
        self.status.setText(self.t("ph_loading"))
        keep = self.s.inventory_history_days
        in_background(self.win, lambda: self.book.put(self.key, self.currency, ph.fetch(self.client, self.key), keep),
                      self._answered)

    def _answered(self, answer: Any) -> None:
        if self.closed:
            return
        self.busy = False
        self.again.setEnabled(True)
        if not isinstance(answer, Exception):
            self.show_history(answer)
            return
        code = answer.code if isinstance(answer, mk.MarketError) else ""
        if code == "login" and not isinstance(self.client, mk.OpenMarket):
            self.client = mk.OpenMarket()       # the login has run out: everybody may ask for this
            self.ask_steam()
            return
        text = self.t("mk_err_" + code) if code else str(answer)
        old = self.t("kept_from", age=age_text(self.history.time)) if self.history.time else ""
        self.status.setText(" ".join(x for x in (text, old) if x))

    def export(self) -> None:
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), "steam-price-history.csv",
                                                    "CSV (*.csv)")
        if target:
            heads = [plain(self.t(k)) for k in ("inv_col_time", "mk_col_price", "ph_col_sold")]
            in_background(self.win, lambda: inv.export_csv(Path(target), ph.csv_rows(self.history), heads),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception)
                          else show_path(self.win, Path(target)))


class WorthView(QWidget):
    """What the whole inventory was worth, day by day."""

    def __init__(self, page) -> None:
        super().__init__(page)
        self.page, self.t = page, page.t
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        row = QHBoxLayout()
        self.span = span_box(self, self.t, page.win.settings.inventory_chart_days, self.pick)
        row.addWidget(self.span)
        row.addStretch(1)
        lay.addLayout(row)
        self.numbers = CaptionLabel("", self)
        self.numbers.setWordWrap(True)
        lay.addWidget(self.numbers)
        self.chart = PriceChart(self.t.language, self)
        self.chart.money = lambda cents: page.money(cents)
        lay.addWidget(self.chart, 1)
        self.days: list[ph.Worth] = []

    def pick(self, days: int) -> None:
        self.span.show_days(days)
        self.page.win.set_option("inventory_chart_days", days)
        self.refresh()

    def refresh(self) -> None:
        self.span.show_days(self.page.win.settings.inventory_chart_days)
        desk = self.page.desk
        self.days = desk.past.worth(desk.client.steamid, desk.currency) if desk is not None else []
        span = self.page.win.settings.inventory_chart_days
        shown = ph.spread(tuple((w.day, w.value, 0) for w in self.days), span, int(time.time() // ph.DAY))
        about = {w.day: w for w in self.days}
        self.chart.tip = lambda day, value, _n: self.page.money(value) + (
            f" · {self.t('ph_pieces', n=num(self.t, about[day].pieces))}" if day in about else "")
        self.chart.set_points(shown)
        if not shown:
            self.numbers.setText(self.t("ph_worth_none"))
        else:
            first, last = shown[0], shown[-1]
            self.numbers.setText(self.t("ph_worth", value=self.page.money(last[1]), day=self.chart.name(first[0]),
                                        change=ph.percent(round(100 * last[1] / first[1] - 100) if first[1] else None)))
