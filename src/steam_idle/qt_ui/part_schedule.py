"""The schedule in the settings: what counts right now, the rules, and what happens outside them."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QAbstractItemView, QButtonGroup, QGridLayout, QHBoxLayout, QHeaderView,
                               QTableWidgetItem, QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, CheckBox, ComboBox, DropDownPushButton,
                                FluentIcon as FIF, LineEdit, MessageBoxBase, RoundMenu, ScrollArea,
                                SubtitleLabel, SwitchButton, TableWidget, TimeEdit, TransparentToolButton)

from .. import schedule
from . import schedule_text
from .click_away import ClickAway
from .common import IntBox, Radio, ask, mnemonic_safe, plain, tell
from .part_base import Part


def _time(text: str):
    from PySide6.QtCore import QTime
    hour, minute = (int(x) for x in text.split(":"))
    return QTime(hour % 24, minute)


class RuleDialog(MessageBoxBase):
    """One rule: when, for what, allowed or forbidden – with a sentence that says what it means."""

    def __init__(self, win, rule: dict) -> None:
        super().__init__(win)
        t = self.t = win.t
        self.viewLayout.addWidget(SubtitleLabel(plain(t("schedule_dialog_title")), self))
        area = ScrollArea(self)              # small screens still reach every field
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body = QWidget(area)
        body.setObjectName("ruleBody")
        body.setStyleSheet("#ruleBody{background:transparent}")
        area.setWidget(body)
        area.setMinimumSize(600, min(470, max(300, win.height() - 260)))
        grid = QGridLayout(body)
        grid.setContentsMargins(0, 0, 18, 0)
        grid.setColumnStretch(1, 1)
        grid.setVerticalSpacing(9)
        self.viewLayout.addWidget(area)

        def line(key: str, what, hint: str = "") -> None:
            row = grid.rowCount()
            label = BodyLabel(plain(t(key)).rstrip(":") if key else "", body)
            label.setWordWrap(True)
            label.setFixedWidth(130)
            grid.addWidget(label, row, 0, Qt.AlignmentFlag.AlignTop)
            (grid.addLayout if isinstance(what, (QHBoxLayout, QVBoxLayout, QGridLayout)) else grid.addWidget)(
                what, row, 1)
            if hint:
                text = CaptionLabel(t(hint), body)
                text.setWordWrap(True)
                text.setTextColor("#606060", "#a5a5a5")
                grid.addWidget(text, row + 1, 1)

        self.name = LineEdit(body)
        self.name.setText(rule["name"])
        line("schedule_f_name", self.name)
        self.enabled = CheckBox(mnemonic_safe(t("schedule_f_enabled")), body)
        self.enabled.setChecked(rule["enabled"])
        line("", self.enabled)
        kinds = QVBoxLayout()
        self.action = QButtonGroup(self)
        for i, a in enumerate(schedule.ACTIONS):
            b = Radio(t("schedule_action_long_" + a), body)
            b.setChecked(a == rule["action"])
            self.action.addButton(b, i)
            kinds.addWidget(b)
        line("schedule_f_action", kinds)
        days = QGridLayout()
        self.days = {}
        for d, name in zip(schedule.WEEKDAYS, t("schedule_days_short").split(",")):
            self.days[d] = CheckBox(name, body)
            self.days[d].setChecked(d in rule["days"])
            self.days[d].setMinimumWidth(58)
            days.addWidget(self.days[d], 0, d)
        self.quick = ComboBox(body)
        sets = (("schedule_days_all", schedule.WEEKDAYS), ("schedule_days_work", (0, 1, 2, 3, 4)),
                ("schedule_days_weekend", (5, 6)), ("schedule_days_none", ()))
        self.quick.addItems([plain(t(k)) for k, _d in sets])
        self.quick.setCurrentIndex(next((i for i, (_k, d) in enumerate(sets) if list(d) == rule["days"]), -1))
        self.quick.currentIndexChanged.connect(lambda i: self._set_days(sets[i][1]) if i >= 0 else None)
        days.addWidget(self.quick, 1, 0, 1, 7, Qt.AlignmentFlag.AlignLeft)
        line("schedule_f_days", days)
        times = QHBoxLayout()
        times.setSpacing(8)
        self.start, self.end = TimeEdit(body), TimeEdit(body)
        for box, value in ((self.start, rule["start"]), (self.end, rule["end"])):
            box.setDisplayFormat("HH:mm")
            box.setTime(_time(value))
        times.addWidget(self.start)
        times.addWidget(BodyLabel("–", body))
        times.addWidget(self.end)
        self.whole = CheckBox(t("schedule_whole_day"), body)
        self.whole.setChecked(rule["start"] == rule["end"])
        times.addWidget(self.whole)
        times.addStretch(1)
        line("schedule_f_time", times, "schedule_f_time_hint")
        modes = QVBoxLayout()
        self.modes = {}
        for m in schedule.MODES:
            self.modes[m] = CheckBox(plain(t("schedule_mode_" + m)), body)
            self.modes[m].setChecked(m in rule["modes"])
            modes.addWidget(self.modes[m])
        line("schedule_f_modes", modes)
        dates = QHBoxLayout()
        dates.setSpacing(8)
        self.date_from, self.date_until = LineEdit(body), LineEdit(body)
        for edit, value in ((self.date_from, rule["date_from"]), (self.date_until, rule["date_until"])):
            edit.setText(value)
            edit.setPlaceholderText("2026-12-22 20:00")
            dates.addWidget(edit)
        line("schedule_f_dates", dates, "schedule_f_dates_hint")
        self.parallel = IntBox(body)
        self.parallel.setRange(0, 32)
        self.parallel.setValue(int(rule["max_parallel"]))
        self.parallel.setMaximumWidth(150)
        line("schedule_f_parallel", self.parallel, "schedule_f_parallel_hint")

        self.preview = BodyLabel("", self)
        self.preview.setWordWrap(True)
        self.viewLayout.addWidget(self.preview)
        self.yesButton.setText(plain(t("schedule_ok")))
        self.cancelButton.setText(plain(t("schedule_cancel")))
        for signal in (self.name.textChanged, self.enabled.stateChanged, self.action.idToggled,
                       self.start.timeChanged, self.end.timeChanged, self.whole.stateChanged,
                       self.date_from.textChanged, self.date_until.textChanged, self.parallel.valueChanged,
                       *(b.stateChanged for b in (*self.days.values(), *self.modes.values()))):
            signal.connect(lambda *_a: self._update())
        self._update()

    def _set_days(self, chosen) -> None:
        for d, box in self.days.items():
            box.setChecked(d in chosen)

    def rule(self) -> dict:
        start = self.start.time().toString("HH:mm")
        return schedule.normalize_rule({
            "name": self.name.text(), "enabled": self.enabled.isChecked(),
            "action": schedule.ACTIONS[max(0, self.action.checkedId())],
            "days": [d for d, b in self.days.items() if b.isChecked()], "start": start,
            "end": start if self.whole.isChecked() else self.end.time().toString("HH:mm"),
            "modes": [m for m, b in self.modes.items() if b.isChecked()],
            "date_from": self.date_from.text(), "date_until": self.date_until.text(),
            "max_parallel": self.parallel.value()})

    def _update(self) -> None:
        t, rule, now = self.t, self.rule(), _dt.datetime.now()
        self.end.setEnabled(not self.whole.isChecked())
        inside = schedule.window_covers(rule, now) and schedule._date_ok(rule, now)
        lines = [schedule_text.describe(t, rule), t("schedule_preview_now_" + ("in" if inside else "out"))]
        wrong = [e for e, k in ((self.date_from, "date_from"), (self.date_until, "date_until"))
                 if e.text().strip() and not rule[k]]
        for edit in (self.date_from, self.date_until):
            edit.setError(edit in wrong)
        if wrong:
            lines.append(t("schedule_bad_date"))
        if not rule["days"] or not rule["modes"]:
            lines.append(t("schedule_warn_empty"))
        self.preview.setText("\n".join(lines))


class ScheduleRules(Part):
    COLUMNS = ("on", "name", "action", "when")

    def build(self) -> None:
        t = self.t
        self.state = BodyLabel("", self)
        self.state.setWordWrap(True)
        self.lay.addWidget(self.state)
        self.table = TableWidget(self)
        ClickAway(self.table)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels([plain(t("schedule_col_" + c)) for c in self.COLUMNS])
        self.table.verticalHeader().hide()
        self.table.setWordWrap(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        head = self.table.horizontalHeader()
        for col, width in enumerate((48, 150, 104)):
            head.resizeSection(col, width)
        head.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.table.setMinimumHeight(190)
        self.table.setAccessibleName(plain(t("schedule_rules")))
        self.table.cellDoubleClicked.connect(lambda *_a: self.edit())
        self.table.itemSelectionChanged.connect(self._buttons)
        self.lay.addWidget(self.table)

        add = self.button("schedule_add", self.add, FIF.ADD)
        presets = DropDownPushButton(FIF.TAG, mnemonic_safe(plain(t("schedule_presets"))), self)
        menu = RoundMenu(parent=presets)
        for key in schedule.PRESETS:
            menu.addAction(Action(plain(t("schedule_preset_" + key)), self,
                                  triggered=lambda _c=False, k=key: self.add_preset(k)))
        presets.setMenu(menu)
        self.tools = {}
        for what, icon in (("edit", FIF.EDIT), ("duplicate", FIF.COPY), ("toggle", FIF.POWER_BUTTON),
                           ("up", FIF.UP), ("down", FIF.DOWN), ("delete", FIF.DELETE)):
            b = TransparentToolButton(icon, self)
            name = plain(t("schedule_" + what)) or what
            b.setToolTip(name)
            b.setAccessibleName(name)
            b.clicked.connect(self.edit if what == "edit" else lambda _c=False, w=what: self.modify(w))
            self.tools[what] = b
        self.row(add, presets, *self.tools.values())

        # what happens outside the allowed times, per function
        title = BodyLabel(plain(t("schedule_per_mode")), self)
        self.lay.addWidget(title)
        grid = QGridLayout()
        grid.setHorizontalSpacing(16)
        grid.setColumnStretch(0, 1)
        for col, key in ((1, "schedule_outside"), (2, "schedule_auto_start")):
            label = CaptionLabel(plain(t(key)), self)
            label.setWordWrap(True)
            grid.addWidget(label, 0, col)
        self.outside, self.auto = {}, {}
        for i, mode in enumerate(schedule.MODES, start=1):
            name = plain(t("schedule_mode_" + mode))
            grid.addWidget(BodyLabel(name, self), i, 0)
            options = [o for o in schedule.OUTSIDE if mode in schedule.PAUSABLE or o != "pause"]
            box = ComboBox(self)
            box.addItems([plain(t("schedule_outside_" + o)) for o in options])
            box.setMinimumWidth(180)        # a long answer gives way in a narrow window
            box.setMaximumWidth(420)
            box.setAccessibleName(name)
            box.currentIndexChanged.connect(lambda k, m=mode, o=options: self.set_mode(m, outside=o[k]))
            sw = SwitchButton(self)
            sw.setOnText(t("qt_on"))
            sw.setOffText(t("qt_off"))
            sw.setAccessibleName(name)
            sw.checkedChanged.connect(lambda on, m=mode: self.set_mode(m, auto_start=bool(on)))
            grid.addWidget(box, i, 1)
            grid.addWidget(sw, i, 2)
            self.outside[mode], self.auto[mode] = (box, options), sw
        self.lay.addLayout(grid)
        self.note(t("schedule_per_mode_hint"))
        self._shown: Optional[list] = None

    # -- showing ---------------------------------------------------------------------------
    def rules(self) -> list[dict]:
        return schedule.normalize_rules(self.s.schedule_rules)

    def sync(self) -> None:
        rules = self.rules()
        if rules != self._shown:
            self.fill(self.table.currentRow())
        modes = schedule.normalize_mode_options(self.s.schedule_modes)
        for mode, (box, options) in self.outside.items():
            for w in (box, self.auto[mode]):
                w.blockSignals(True)
            box.setCurrentIndex(options.index(modes[mode]["outside"]))
            self.auto[mode].setChecked(modes[mode]["auto_start"])
            for w in (box, self.auto[mode]):
                w.blockSignals(False)
        self.tick()

    def tick(self) -> None:
        text = schedule_text.status(self.t, self.s)
        if self.state.text() != text:
            self.state.setText(text)

    def fill(self, select: int = -1) -> None:
        self._shown = self.rules()
        self.table.setRowCount(len(self._shown))
        for i, rule in enumerate(self._shown):
            texts = ("✔" if rule["enabled"] else "–", rule["name"] or self.t("schedule_unnamed", n=i + 1),
                     self.t("schedule_action_" + rule["action"]), schedule_text.describe(self.t, rule))
            for col, text in enumerate(texts):
                item = QTableWidgetItem(text)
                item.setToolTip(text)
                self.table.setItem(i, col, item)
        if 0 <= select < len(self._shown):
            self.table.selectRow(select)
        else:
            self.table.clearSelection()
        self._buttons()

    def selected(self) -> int:
        rows = self.table.selectionModel().selectedRows()
        return rows[0].row() if rows else -1

    def _buttons(self) -> None:
        i, n = self.selected(), self.table.rowCount()
        for what, b in self.tools.items():
            b.setEnabled(i >= 0 and not (what == "up" and i == 0) and not (what == "down" and i == n - 1))

    # -- changing --------------------------------------------------------------------------
    def save(self, rules: list[dict], select: int) -> None:
        self.win.set_option("schedule_rules", schedule.normalize_rules(rules))
        self.fill(select)
        self.page.sync()

    def set_mode(self, mode: str, **values) -> None:
        modes = schedule.normalize_mode_options(self.s.schedule_modes)
        modes[mode].update(values)
        self.win.set_option("schedule_modes", schedule.normalize_mode_options(modes))

    def _full(self) -> bool:
        if len(self.rules()) < schedule.MAX_RULES:
            return False
        tell(self.win, self.t("schedule_too_many", n=schedule.MAX_RULES), error=True)
        return True

    def add(self, template: Optional[dict] = None) -> None:
        if self._full():
            return
        dialog = RuleDialog(self.win, template or schedule.normalize_rule(
            {"name": "", "action": "allow", "days": list(schedule.WEEKDAYS), "start": "22:00", "end": "08:00",
             "modes": ["playtime"]}))
        if dialog.exec():
            rules = [*self.rules(), dialog.rule()]
            self.save(rules, len(rules) - 1)

    def add_preset(self, key: str) -> None:
        self.add(schedule.normalize_rule(dict(schedule.PRESETS[key], name=plain(self.t("schedule_preset_" + key)),
                                              modes=list(schedule.MODES))))

    def edit(self, *_a) -> None:
        i, rules = self.selected(), self.rules()
        if i >= 0:
            dialog = RuleDialog(self.win, rules[i])
            if dialog.exec():
                rules[i] = dialog.rule()
                self.save(rules, i)

    def modify(self, what: str) -> None:
        i, rules = self.selected(), self.rules()
        if not 0 <= i < len(rules):
            return
        if what == "duplicate":
            if self._full():
                return
            rules.insert(i + 1, {**rules[i], "name": f"{rules[i]['name']} {self.t('schedule_copy')}".strip()})
            i += 1
        elif what == "toggle":
            rules[i]["enabled"] = not rules[i]["enabled"]
        elif what in ("up", "down"):
            j = i + (1 if what == "down" else -1)
            if not 0 <= j < len(rules):
                return
            rules[i], rules[j] = rules[j], rules[i]
            i = j
        elif what == "delete":
            if not ask(self.win, self.t("schedule_delete_ask", name=rules[i]["name"] or str(i + 1))):
                return
            rules.pop(i)
            i = min(i, len(rules) - 1)
        self.save(rules, i)
