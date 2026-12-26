"""Tripwire in the settings: what the last check said, every open problem with its offset, cause and repair (v5.2.4)."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any, Mapping

from PySide6.QtCore import QDateTime, QLocale, Qt
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, FluentIcon as FIF, StrongBodyLabel

from ..eta import format_eta_duration
from .common import tell
from .part_base import Part

FEW = 5         # open problems shown at once; "Repair all" takes every one


class Tripwire(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.tripwire
        self.locale_ = QLocale(self.t.language.replace("-", "_"))
        self.head = StrongBodyLabel("", self)
        self.head.setWordWrap(True)
        self.lay.addWidget(self.head)
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.place = QWidget(self)
        self.rows = QVBoxLayout(self.place)
        self.rows.setContentsMargins(0, 0, 0, 0)
        self.rows.setSpacing(6)
        self.lay.addWidget(self.place)
        self.check = self.button("tw_check", lambda: self.win.live.post(self.desk.check), FIF.UPDATE, primary=True)
        self.all = self.button("tw_fix_all", lambda: self.act("tripwire_fix"), FIF.SYNC)
        self.row(self.check, self.all)
        self.fixed = self.note()
        self.unknown = self.note()
        self.hint = self.note()
        self.drawn: Any = None
        self.win.live.tripwire.connect(lambda _none: self.sync())

    # -- words -------------------------------------------------------------------------------
    def span(self, minutes: float) -> str:
        return format_eta_duration(self.t, minutes * 60)

    def clock(self, minutes: int) -> str:
        """Always hours and minutes, never days: two of these are compared."""
        return self.t("duration_short", hours=minutes // 60, minutes=minutes % 60)

    def when(self, at: float) -> str:
        """Today only the time."""
        moment = QDateTime.fromSecsSinceEpoch(int(at))
        if time.localtime(at)[:3] == time.localtime()[:3]:
            return self.locale_.toString(moment.time(), QLocale.FormatType.ShortFormat)
        return self.locale_.toString(moment, QLocale.FormatType.ShortFormat)

    def why(self, case: Mapping[str, Any]) -> str:
        cut = case["outage"] or (0, 0)
        return self.t("tw_why_" + case["why"], start=self.when(cut[0]), end=self.when(cut[1]))

    def help(self, case: Mapping[str, Any], wait: float) -> str:
        if not case["can_fix"]:
            return ""
        if case["next"] == "gave_up":
            return self.t("tw_help_gave_up", count=case["tries"])
        if case["tries"]:
            return self.t("tw_help_tried", count=case["tries"], time=self.span(wait))
        return self.t("tw_help_ended" if not case["running"] else "tw_help_auto" if case["next"] == "auto" else "tw_help_you")

    def repair(self, row: Mapping[str, Any]) -> str:
        what = [self.t("tw_fixed_restart")] if row["restart"] else []
        if row["minutes"]:
            what.append(self.t("tw_fixed_time", time=self.span(row["minutes"])))
        return f"{self.when(row['at'])} · {row['name']}: {', '.join(what)} · {self.t('tw_fixed_ok' if row['ok'] else 'tw_fixed_wait')}"

    # -- picture -----------------------------------------------------------------------------
    def sync(self) -> None:
        st = self.desk.view
        bad = st["state"] == "bad"
        self.say(self.head, self.t("tw_missing", time=self.span(st["missing"])) if bad and st["missing"] else "")
        self.say(self.state, "\n".join(self.desk.lines()))
        self.check.setEnabled(not self.desk.busy)
        cases = st["cases"] if bad else []
        self.all.setVisible(sum(c["can_fix"] for c in cases) > 1)
        if (cases, st["wait_minutes"]) != self.drawn:
            self.drawn = (cases, st["wait_minutes"])
            self._draw(cases[:FEW], st["wait_minutes"])
        self.say(self.fixed, "\n".join([self.t("tw_fixed") + ":", *map(self.repair, st["fixed"][:FEW])]) if st["fixed"] else "")
        self.say(self.unknown, self.t("tw_unknown", names=", ".join(st["unknown"])) if st["unknown"] else "")
        self.say(self.hint, self.t("tw_wait_hint", time=self.span(st["wait_minutes"])) if st["state"] in ("ok", "bad") else "")

    def _draw(self, cases: list[dict[str, Any]], wait: float) -> None:
        while self.rows.count():
            old = self.rows.takeAt(0).widget()
            if old is not None:
                old.hide()
                old.deleteLater()
        for case in cases:
            self.rows.addWidget(self._case(case, wait))
        self.place.setVisible(bool(cases))

    def _case(self, case: Mapping[str, Any], wait: float) -> QWidget:
        box = QWidget(self.place)
        lay = QVBoxLayout(box)
        lay.setContentsMargins(0, 6, 0, 6)
        lay.setSpacing(4)
        name = StrongBodyLabel(box)
        name.setTextFormat(Qt.TextFormat.PlainText)
        name.setText(case["name"])
        lay.addWidget(name)
        grid = QGridLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(2)
        grid.setColumnStretch(1, 1)
        sign = "+" if case["missing"] < 0 else "−" if case["missing"] else ""
        facts = [("tw_count_app", self.clock(case["app"])), ("tw_count_steam", self.clock(case["steam"])),
                 ("tw_offset", sign + self.clock(abs(case["missing"])))]
        if case["stopped"]:
            facts.append(("tw_since", self.when(case["stopped"])))
        for i, (key, value) in enumerate(facts):
            label = CaptionLabel(self.t(key), box)
            label.setTextColor("#606060", "#a5a5a5")
            grid.addWidget(label, i, 0)
            grid.addWidget(BodyLabel(value, box), i, 1)
        lay.addLayout(grid)
        for key, text in (("tw_why", self.why(case)), ("tw_what", self.help(case, wait))):
            if text:
                label = BodyLabel(f"{self.t(key)}: {text}", box)
                label.setWordWrap(True)
                lay.addWidget(label)
        buttons = QHBoxLayout()
        buttons.setSpacing(8)
        if case["can_fix"]:
            buttons.addWidget(self.button("tw_fix" if case["running"] else "tw_fix_ended",
                                          lambda a=case["appid"]: self.act("tripwire_fix", appid=a), FIF.SYNC))
        buttons.addWidget(self.button("tw_never", lambda a=case["appid"]: self.act("tripwire_ignore", appid=a), FIF.HIDE))
        buttons.addStretch(1)
        lay.addLayout(buttons)
        return box

    def act(self, action: str, **body: Any) -> None:
        self.win.live.call(lambda: self.desk.action(action, body), self, self._answered)

    def _answered(self, answer: Any) -> None:
        if isinstance(answer, dict):
            tell(self.win, answer.get("message") or answer.get("error", ""), error=not answer["ok"])
        self.sync()
