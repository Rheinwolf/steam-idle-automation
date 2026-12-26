"""Internet in the settings: is the line there, what the last comparison with Steam found, every outage so far, and
the IP addresses of this PC and its phones."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any, Mapping

from PySide6.QtCore import QDateTime, QLocale, Qt
from PySide6.QtWidgets import QApplication, QGridLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, StrongBodyLabel, TransparentPushButton

from ..eta import format_eta_duration
from ..remote_relay import way_name
from .common import ask, in_background, tell
from .part_base import Part

LOOK_EVERY = 60.0           # seconds between two looks at the addresses while the page is open
FEW, MANY = 8, 300          # outages in the list, folded and unfolded


def country_name(t, code: str) -> str:
    """'Schweiz' for CH; the code itself when Qt does not know it."""
    land = QLocale.codeToTerritory(code) if code else QLocale.Country.AnyTerritory
    if land == QLocale.Country.AnyTerritory:
        return code
    own = QLocale(t.language.replace("-", "_"))
    return own.nativeTerritoryName() if own.territory() == land else QLocale.territoryToString(land)


def when(locale: QLocale, stamp: float) -> str:
    return locale.toString(QDateTime.fromSecsSinceEpoch(int(stamp)), QLocale.FormatType.ShortFormat)


class Net(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.net
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.read = self.button("net_read", lambda: self.win.live.post(self.desk.mark_read), FIF.ACCEPT, primary=True)
        self.check = self.button("net_check", lambda: self.win.live.post(self.desk.check), FIF.WIFI)
        self.row(self.read, self.check)
        self.win.live.net.connect(lambda _offline: self.sync())

    def sync(self) -> None:
        self.say(self.state, "\n".join(self.desk.lines()))
        self.check.setEnabled(not self.desk.busy)
        self.read.setVisible(self.desk.unread)


class NetHistoryPart(Part):
    """Every outage that was written down, newest first."""

    def build(self) -> None:
        self.book, self.open = self.win.live.engine.net_history, False
        self.locale_ = QLocale(self.t.language.replace("-", "_"))
        self.sums = BodyLabel("", self)
        self.sums.setWordWrap(True)
        self.lay.addWidget(self.sums)
        self.list = self.note()
        self.off = self.note()
        self.more = self.button("net_hist_all", self._more, FIF.HISTORY)
        self.clear = self.button("net_hist_clear", self._clear, FIF.DELETE)
        self.row(self.more, self.clear)
        self.win.live.net.connect(lambda _offline: self.sync())

    def line(self, o: Mapping[str, Any]) -> str:
        start, end = when(self.locale_, o["start"]), when(self.locale_, o["end"])
        if time.localtime(o["start"])[:3] == time.localtime(o["end"])[:3]:
            end = self.locale_.toString(QDateTime.fromSecsSinceEpoch(int(o["end"])).time(), QLocale.FormatType.ShortFormat)
        found = self.t("net_res_" + o["verdict"]) if o["verdict"] else ""
        return " · ".join(x for x in (f"{start} – {end}", format_eta_duration(self.t, o["seconds"]), found) if x)

    def sync(self) -> None:
        t, got = self.t, self.book.history(MANY if self.open else FEW)
        self.say(self.sums, "\n".join(f"{t(key)}: {value}" for key, value in (
            ("net_hist_count", self.locale_.toString(got["total"])), ("net_hist_total", format_eta_duration(t, got["seconds"])),
            ("net_hist_long", format_eta_duration(t, got["longest"])))) if got["total"] else t("net_hist_none"))
        self.say(self.list, "\n".join(self.line(o) for o in got["outages"]))
        self.say(self.off, "" if got["keep"] else t("net_hist_off"))
        self.more.setVisible(not self.open and got["total"] > FEW)
        self.clear.setVisible(got["total"] > 0)

    def _more(self) -> None:
        self.open = True
        self.sync()

    def _clear(self) -> None:
        if ask(self.win, self.t("net_hist_sure")):
            self.book.clear()
            self.open = False
            self.sync()


class NetAddresses(Part):
    """Which address this PC and its phones have, inside the own network and on the internet. A click copies one.

    Looked up only while this page is open: the question about the public address goes to Cloudflare."""

    def build(self) -> None:
        self.book, self.phones = self.win.live.engine.net_history, self.win.live.engine.phones
        self.locale_ = QLocale(self.t.language.replace("-", "_"))
        self.place = QWidget(self)
        self.grid = QGridLayout(self.place)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setHorizontalSpacing(12)
        self.grid.setVerticalSpacing(2)
        self.grid.setColumnStretch(2, 1)
        self.lay.addWidget(self.place)
        self.none = self.note()
        self.note(self.t("net_ip_hint"))
        self.again = self.button("net_ip_refresh", lambda: self.look(fresh=True), FIF.SYNC)
        self.row(self.again)
        self.busy, self.last, self.shown_ = False, 0.0, None

    def tick(self) -> None:
        if not self.last or time.monotonic() - self.last >= LOOK_EVERY:
            self.look()

    def look(self, fresh: bool = False) -> None:
        if self.busy:
            return
        self.busy, self.last = True, time.monotonic()
        self.again.setEnabled(False)
        book, rows = self.book, self.phones.rows()
        in_background(self, lambda: (book.pc(fresh=fresh), book.phones(rows)), self._got)

    def _got(self, answer) -> None:
        self.busy = False
        self.again.setEnabled(True)
        if not isinstance(answer, Exception) and answer != self.shown_:
            self.shown_ = answer
            self.draw(*answer)

    def draw(self, pc: Mapping[str, Any], phones: list[dict[str, Any]]) -> None:
        while self.grid.count():
            w = self.grid.takeAt(0).widget()
            if w is not None:
                w.hide()
                w.deleteLater()
        t = self.t
        self._head(f"{t('net_ip_pc')} · {pc['name']}")
        for a in pc["addresses"]:
            self._line(t("net_ip_" + a["kind"]), a["ip"], a["net"])
        public = pc["public"] or {}
        if pc["public_on"]:
            self._line(t("net_ip_public"), public.get("ip", ""), country_name(t, public.get("country", "")))
        for p in phones:
            self._head(p["name"], " · ".join(x for x in (way_name(t, p["way"]) if p["way"] else "",
                                                         t("net_ip_at", time=when(self.locale_, p["at"]))) if x))
            for a in p["addresses"]:
                self._line(t("net_ip_" + a["kind"]), a["ip"])
            if p["public"]:
                self._line(t("net_ip_public"), p["public"], country_name(t, p["country"]))
        self.say(self.none, "" if phones else t("net_ip_phones"))

    def _text(self, kind, text: str):
        label = kind(self.place)
        label.setTextFormat(Qt.TextFormat.PlainText)        # names from phones are never HTML
        label.setText(text)
        return label

    def _head(self, name: str, about: str = "") -> None:
        row = self.grid.rowCount()
        head = self._text(StrongBodyLabel, name)
        head.setContentsMargins(0, 8 if row > 1 else 0, 0, 2)
        self.grid.addWidget(head, row, 0, 1, 3)
        if about:
            line = self._text(CaptionLabel, about)
            line.setTextColor("#606060", "#a5a5a5")
            self.grid.addWidget(line, row + 1, 0, 1, 3)

    def _line(self, what: str, ip: str, about: str = "") -> None:
        row = self.grid.rowCount()
        self.grid.addWidget(self._text(BodyLabel, what), row, 0)
        if ip:
            button = TransparentPushButton(ip, self.place)
            button.setAccessibleName(f"{what} {ip}")
            button.clicked.connect(lambda _c=False: self._copy(ip))
            self.grid.addWidget(button, row, 1, Qt.AlignmentFlag.AlignLeft)
        else:
            self.grid.addWidget(self._text(BodyLabel, self.t("net_ip_none")), row, 1)
        label = self._text(CaptionLabel, about)
        label.setTextColor("#606060", "#a5a5a5")
        self.grid.addWidget(label, row, 2)

    def _copy(self, ip: str) -> None:
        QApplication.clipboard().setText(ip)
        tell(self.win, self.t("net_ip_copied"), title=ip)
