"""Tidy up the library: Steam collections from built-in and own rules, with a preview before anything is written.

All rules and the work on Steam's file are in :mod:`steam_idle.collections_job`.
"""
from __future__ import annotations

import contextlib
import io
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import QFileDialog, QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FlowLayout, FluentIcon as FIF, LineEdit,
                                MessageBoxBase, PushButton, RoundMenu, ScrollArea, StrongBodyLabel, SubtitleLabel,
                                TransparentToolButton)

from .. import collection_rules as cr, collections_tidy as ct, config as cfg
from ..cleanup import steam_is_running
from ..collection_extras import Run, progress_text
from ..collection_text import CHOICES, RuleText
from ..collections_job import NoCollections, Review, Row, Tidier
from ..i18n import steam_language
from .common import IntBox, apply_scrolling, ask, guard_wheel, in_background, mnemonic_safe, plain, tell
from .side_panel import CheckLine, Fold, PickDialog, name_of
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog, show

NEW_RULE = {"name": "", "on": True, "match": "all", "conds": [{"f": "kind", "op": "is", "v": ["game"]}], "split": "",
            "min": 1, "limit": 0, "by": "name", "skip": [], "add": []}
STATE_COLOR = {"coll_state_new": GREEN, "coll_state_update": AMBER, "coll_state_delete": RED, "coll_state_user": GREY}


class CondLine(QWidget):
    """One condition: field, comparison, value."""
    changed = Signal()
    removed = Signal(object)

    def __init__(self, editor: "RuleEditor", cond: dict) -> None:
        super().__init__(editor)
        self.editor, self.text = editor, editor.text
        self.fields, self.ops = list(cr.FIELDS), ()
        self.picked: list = []
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.field = self._combo(250, self.text.field("name"))
        self.field.addItems([self.text.field(f) for f in self.fields])
        self.op = self._combo(150, "")
        self.pick = PushButton("…", self)
        self.pick.clicked.connect(lambda _c=False: self._choose())
        self.box = LineEdit(self)
        self.box.textChanged.connect(lambda _x: self.changed.emit())
        drop = TransparentToolButton(FIF.CLOSE, self)
        drop.setAccessibleName(editor.t("ss_preset_delete"))
        drop.clicked.connect(lambda _c=False: self.removed.emit(self))
        for part, stretch in ((self.field, 0), (self.op, 0), (self.pick, 1), (self.box, 1), (drop, 0)):
            lay.addWidget(part, stretch)
        self.field.setCurrentIndex(self.fields.index(cond["f"]))
        self.fill(cond["v"], cond["op"])
        self.field.currentIndexChanged.connect(lambda _i: (self.fill(None, ""), self.changed.emit()))
        self.op.currentIndexChanged.connect(lambda _i: self.changed.emit())

    def _combo(self, width: int, name: str) -> ComboBox:
        box = ComboBox(self)
        box.setFixedWidth(width)
        box.setAccessibleName(name)
        guard_wheel(box)
        return box

    @property
    def name(self) -> str:
        return self.fields[max(0, self.field.currentIndex())]

    def fill(self, value: Any, op: str) -> None:
        name = self.name
        self.ops = cr.OPS[cr.FIELDS[name]]
        self.op.blockSignals(True)
        self.op.clear()
        self.op.addItems([self.text.op(o) for o in self.ops])
        self.op.setCurrentIndex(self.ops.index(op) if op in self.ops else 0)
        self.op.blockSignals(False)
        listed, flag = name in CHOICES, cr.FIELDS[name] == cr.FLAG
        self.pick.setVisible(listed)
        self.box.setVisible(not listed and not flag)
        self.box.blockSignals(True)
        self.box.setText("" if listed or flag else self.text.typed(name, value))
        self.box.setPlaceholderText(self.editor.t("cr_value_hint") if name in cr.ID_FIELDS else "")
        self.box.blockSignals(False)
        self.picked = list(value or ()) if listed else []
        self._name_picked()

    def _name_picked(self) -> None:
        names = [self.text.value(self.name, v) for v in self.picked]
        self.pick.setText(mnemonic_safe(", ".join(names[:4]) + (" …" if len(names) > 4 else "")) or "…")

    def _choose(self) -> None:
        name, t = self.name, self.editor.t
        options = [*CHOICES[name], *(v for v in self.picked if v not in CHOICES[name])]
        dialog = PickDialog(self.text.field(name), [(v, self.text.value(name, v)) for v in options], self.picked,
                            self.editor.win, name_of(t, "achv_search") + " …", "OK", plain(t("schedule_cancel")))
        if dialog.exec():
            self.picked = dialog.chosen()
            self._name_picked()
            self.changed.emit()

    def read(self) -> Optional[dict]:
        """The condition, or ``None`` when its value is missing or nobody knows the word."""
        name, value = self.name, None
        if name in CHOICES:
            value = self.picked
        elif cr.FIELDS[name] != cr.FLAG:
            value = self.box.text()
            if name in cr.ID_FIELDS:
                value = self.text.read_ids(name, value)
        return cr.normalize_cond({"f": name, "op": self.ops[max(0, self.op.currentIndex())], "v": value})


class RuleEditor(MessageBoxBase):
    """One rule. ``count(rule, answer)`` tells how many games it would give right now."""

    def __init__(self, win, text: RuleText, rule: Optional[dict],
                 count: Callable[[dict, Callable[[int, int, int], None]], None]) -> None:
        super().__init__(win)
        self.win, self.t, self.text, self.count = win, win.t, text, count
        self.base, t = rule or NEW_RULE, win.t
        self.result_rule: Optional[dict] = None
        self.closed = False
        self.finished.connect(lambda _c: setattr(self, "closed", True))
        self.widget.setFixedSize(min(840, win.width() - 60), min(680, win.height() - 60))
        self.viewLayout.setSpacing(8)
        self.viewLayout.addWidget(SubtitleLabel(plain(t("cr_editor")), self))
        self.later = QTimer(self, singleShot=True, interval=400)       # counts shortly after the last change
        self.later.timeout.connect(self.recount)

        self.name = self._line(self.base["name"])
        self.name.setMaxLength(80)
        self._row("cr_name", self.name)
        self.match = self._combo([t("cr_match_all"), t("cr_match_any")], ("all", "any").index(self.base["match"]))
        self._row("cr_match", self.match)

        self.area = ScrollArea(self)
        self.area.setWidgetResizable(True)
        self.area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area.setStyleSheet("QScrollArea{border:none;background:transparent}")
        apply_scrolling(win.settings, self.area.scrollDelagate, self.area)
        body = QWidget(self.area)
        body.setObjectName("ruleBody")
        body.setStyleSheet("#ruleBody{background:transparent}")
        self.area.setWidget(body)
        self.body = QVBoxLayout(body)
        self.body.setContentsMargins(0, 0, 12, 0)
        self.body.setSpacing(6)
        self.lines: list[CondLine] = []
        self.none = CaptionLabel(t("cr_no_conds"), body)
        self.body.addWidget(self.none)
        self.conds = QVBoxLayout()
        self.conds.setSpacing(6)
        self.body.addLayout(self.conds)
        self.add_btn = PushButton(FIF.ADD, plain(t("cr_add_cond")), body)
        self.add_btn.clicked.connect(lambda _c=False: self.add({"f": "kind", "op": "is", "v": []}))
        self.body.addWidget(self.add_btn, 0, Qt.AlignmentFlag.AlignLeading)

        self.split = self._combo([text.split(x) for x in cr.SPLITS], cr.SPLITS.index(self.base["split"]))
        self._row("cr_split", self.split, self.body)
        fold = Fold(plain(t("cr_advanced")), body)
        fold.toggled.connect(fold.set_open)
        fold.set_open(bool(self.base["limit"] or self.base["skip"] or self.base["add"] or self.base["min"] > 1))
        self.body.addWidget(fold)
        self.min, self.limit = self._number(1, 9999, self.base["min"]), self._number(0, 99999, self.base["limit"])
        self.by = self._combo([t(f"cr_by_{b}") for b in cr.BY], cr.BY.index(self.base["by"]))
        self.skip = self._line(", ".join(map(str, self.base["skip"])))
        self.always = self._line(", ".join(map(str, self.base["add"])))
        for key, part in (("cr_min", self.min), ("cr_limit", self.limit), ("cr_by", self.by), ("cr_skip", self.skip),
                          ("cr_add", self.always)):
            self._row(key, part, fold.lay)
        self.body.addStretch(1)
        self.viewLayout.addWidget(self.area, 1)
        self.fits = CaptionLabel("", self)
        self.fits.setWordWrap(True)
        self.viewLayout.addWidget(self.fits)
        self.yesButton.setText(plain(t("save_button")))
        self.cancelButton.setText(plain(t("schedule_cancel")))
        for cond in self.base["conds"]:
            self.add(cond)
        self.name.setFocus()
        self.recount()

    # -- building blocks -------------------------------------------------------------------------
    def _row(self, key: str, part: QWidget, lay: Optional[QVBoxLayout] = None) -> None:
        line = QHBoxLayout()
        label = BodyLabel(name_of(self.t, key), self)
        label.setWordWrap(True)
        part.setAccessibleName(name_of(self.t, key))
        line.addWidget(label, 2)
        line.addWidget(part, 3)
        (lay if lay is not None else self.viewLayout).addLayout(line)

    def _line(self, value: str) -> LineEdit:
        box = LineEdit(self)
        box.setText(value)
        box.textChanged.connect(lambda _x: self.later.start())
        return box

    def _combo(self, texts: list[str], index: int) -> ComboBox:
        box = ComboBox(self)
        box.addItems(texts)
        box.setCurrentIndex(index)
        guard_wheel(box)
        box.currentIndexChanged.connect(lambda _i: self.later.start())
        return box

    def _number(self, low: int, high: int, value: int) -> IntBox:
        box = IntBox(self)
        box.setRange(low, high)
        box.setValue(int(value))
        box.valueChanged.connect(lambda _v: self.later.start())
        return box

    # -- conditions ------------------------------------------------------------------------------
    def add(self, cond: dict) -> None:
        if len(self.lines) >= cr.MAX_CONDS:
            return
        line = CondLine(self, cond)
        line.changed.connect(self.later.start)
        line.removed.connect(self.drop)
        self.lines.append(line)
        self.conds.addWidget(line)
        self._conds_changed()

    def drop(self, line: CondLine) -> None:
        self.lines.remove(line)
        self.conds.removeWidget(line)
        line.hide()
        line.deleteLater()
        self._conds_changed()

    def _conds_changed(self) -> None:
        self.none.setVisible(not self.lines)
        self.add_btn.setEnabled(len(self.lines) < cr.MAX_CONDS)
        self.later.start()

    # -- result ----------------------------------------------------------------------------------
    def read(self, name: str) -> tuple[Optional[dict], str]:
        """(rule, "") or (None, what is wrong)."""
        conds = [line.read() for line in self.lines]
        if None in conds:
            return None, self.t("cr_err_cond", n=conds.index(None) + 1)

        def ids(box: LineEdit) -> list[str]:
            return box.text().replace(";", ",").replace(" ", ",").split(",")

        made = cr.normalize_rule({
            "name": name, "on": self.base["on"], "match": ("all", "any")[self.match.currentIndex()], "conds": conds,
            "split": cr.SPLITS[self.split.currentIndex()], "min": self.min.value(), "limit": self.limit.value(),
            "by": cr.BY[self.by.currentIndex()], "skip": ids(self.skip), "add": ids(self.always)})
        return made, "" if made else self.t("cr_err_name")

    def recount(self) -> None:
        made, error = self.read(self.name.text().strip() or "?")
        self.fits.setText(error or "…")
        if made is not None:
            self.count({**made, "on": True}, self._counted)

    def _counted(self, games: int, collections: int, waiting: int) -> None:
        if not self.closed:
            self.fits.setText(self.t("cr_fits", n=games, c=collections)
                              + (" " + self.t("cr_fits_open", n=waiting) if waiting else ""))

    def validate(self) -> bool:
        self.result_rule, error = self.read(self.name.text())
        if self.result_rule is None:
            tell(self.win, error, error=True)
        return self.result_rule is not None


class CollectionsDialog(ToolDialog):
    progress = Signal(int, int)         # from the worker thread
    extra_progress = Signal(int, int)

    def __init__(self, win, job: Tidier) -> None:
        super().__init__(win, "coll_title", "coll_hint", 1280, 900)
        t, self.job = self.t, job
        self.busy = False
        self.run: Optional[Run] = None      # playthrough times and ProtonDB ratings on their way
        self.finished.connect(lambda _c: self.run and self.run.stop())
        self.stoppable("collection-facts", lambda: self.run and self.run.halt(), lambda: self.run is not None)
        self.waiting: list[Callable[[], None]] = []
        self.review: Optional[Review] = None
        self.progress.connect(lambda done, total: self.status.setText(t("cr_loading", done=done, total=total)))

        self.extra_progress.connect(self._extra_moved)

        # what the app builds in
        builtin = QVBoxLayout()
        builtin.setSpacing(4)
        builtin.addWidget(StrongBodyLabel(name_of(t, "coll_rules"), self))
        self.rules: dict[str, CheckLine] = {}
        for rule in ct.RULES:
            line = self.rules[rule] = CheckLine(plain(t(f"coll_rule_{rule}")), self)
            line.show_value(rule in self.s.collections_rules)
            line.changed.connect(lambda _on: self._option("collections_rules", [
                r for r, x in self.rules.items() if x.box.isChecked()]))
            builtin.addWidget(line)
        small = QGridLayout()
        self.min = IntBox(self)
        self.min.setRange(1, 9999)
        self.min.setValue(int(self.s.collections_min_size))
        self.min.valueChanged.connect(lambda v: self._option("collections_min_size", int(v)))
        self.prefix = LineEdit(self)
        self.prefix.setText(self.s.collections_prefix)
        self.prefix.editingFinished.connect(
            lambda: self._option("collections_prefix", ct.normalize_prefix(self.prefix.text())))
        for i, (key, part) in enumerate((("cr_min_builtin", self.min), ("coll_prefix", self.prefix))):
            label = CaptionLabel(name_of(t, key), self)
            label.setWordWrap(True)
            part.setAccessibleName(name_of(t, key))
            part.setFixedWidth(140)
            small.addWidget(label, i, 0)
            small.addWidget(part, i, 1)
        builtin.addLayout(small)
        builtin.addStretch(1)

        # the person's own rules
        own = QVBoxLayout()
        own.setSpacing(4)
        own.addWidget(StrongBodyLabel(plain(t("cr_rules")), self))
        note = CaptionLabel(t("cr_hint"), self)
        note.setWordWrap(True)
        own.addWidget(note)
        self.auto = ListTable((
            Column(t("cr_col_on"), lambda r: "✓" if r[1]["on"] else "–", 64,
                   color=lambda r: GREEN if r[1]["on"] else GREY),
            Column(t("cr_col_rule"), lambda r: r[1]["name"], 200),
            Column(t("cr_col_conds"), lambda r: job.text.rule(r[1]))), lambda r: r[0], t, self, search=False)
        self.auto.apply_look(self.s)
        self.auto.table.setSortingEnabled(False)        # the order is the person's own
        self.auto.activated.connect(lambda _r: self.edit_rule())
        own.addWidget(self.auto, 1)
        holder = QWidget(self)
        flow = FlowLayout(holder, needAni=False)
        flow.setContentsMargins(0, 0, 0, 0)
        flow.setHorizontalSpacing(6)
        flow.setVerticalSpacing(6)
        self.template_btn = self._small("cr_tpl_btn", self._templates)
        for btn in (self._small("cr_new", self.new_rule), self.template_btn, self._small("cr_edit", self.edit_rule),
                    self._small("cr_copy", self.copy_rule), self._small("cr_toggle", self.toggle_rule),
                    self._small("ss_preset_delete", self.delete_rule)):
            flow.addWidget(btn)
        own.addWidget(holder)
        top = QHBoxLayout()
        top.setSpacing(18)
        top.addLayout(builtin, 2)
        top.addLayout(own, 5)
        self.viewLayout.addLayout(top, 5)

        # preview
        self.preview_table = ListTable((
            Column(t("coll_col_name"), lambda r: r.col.name),
            Column(t("coll_col_count"), lambda r: str(len(r.col.added)), 90, key=lambda r: len(r.col.added), right=True),
            Column(t("coll_col_state"), lambda r: t(r.what), 170, color=lambda r: STATE_COLOR.get(r.what, "")),
            Column(t("cr_col_change"), lambda r: r.change, 120)), lambda r: r.col.cid, t, self, search=False)
        self.games = ListTable((Column("", lambda x: x[0] + x[1],
                                       color=lambda x: GREEN if x[0] == "＋ " else RED if x[0] == "− " else ""),),
                               lambda x: x[2], t, self, search=False)
        for table in (self.preview_table, self.games):
            table.apply_look(self.s)
        self.games.table.horizontalHeader().hide()
        self.preview_table.table.selectionModel().selectionChanged.connect(lambda *_a: self._show_games())
        self.games_title = CaptionLabel("", self)
        self.games_title.setWordWrap(True)
        right = QVBoxLayout()
        right.addWidget(self.games_title)
        right.addWidget(self.games, 1)
        panes = QHBoxLayout()
        panes.setSpacing(12)
        panes.addWidget(self.preview_table, 5)
        panes.addLayout(right, 3)
        self.viewLayout.addLayout(panes, 4)
        self.viewLayout.addWidget(self.status)

        self.write_btn = self.button("coll_write", self.write, primary=True)
        self.retry_btn = self.button("cr_retry", self.retry)
        self.button("coll_remove", self.remove_all)
        self.button("coll_restore", self.restore)
        self.cancelButton.setText(plain(t("coll_close")))
        self.retry_btn.hide()
        self._draw_rules(0)
        self.preview()

    def _small(self, key: str, fn: Callable[[], Any]) -> PushButton:
        btn = PushButton(mnemonic_safe(plain(self.t(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _option(self, key: str, value: Any) -> None:
        if getattr(self.s, key) != value:
            self.win.set_option(key, value)
            self._changed()

    # -- own rules -------------------------------------------------------------------------------
    def _rules(self) -> list[dict]:
        return list(self.s.collections_auto_rules)

    def _picked(self) -> Optional[int]:
        rows = self.auto.selected()
        return rows[0][0] if rows else None

    def _draw_rules(self, select: Optional[int] = None) -> None:
        select = self._picked() if select is None else select
        self.auto.set_rows(enumerate(self._rules()))
        count = self.auto.model.rowCount()
        if select is not None and count:
            self.auto.table.selectRow(max(0, min(select, count - 1)))

    def _store(self, rules: list[dict], select: int) -> None:
        self.win.set_option("collections_auto_rules", cr.normalize_auto_rules(rules))
        self._draw_rules(select)
        self._changed()

    def _changed(self) -> None:
        if self.run is not None:
            self.run.stop()                             # other rules may need other games
        self.preview()

    def _free_name(self, name: str) -> str:
        taken = {r["name"] for r in self._rules()}
        while name in taken and len(name) <= 80:
            name = self.t("cr_copy_name", name=name)
        return name

    def _edit(self, rule: Optional[dict]) -> Optional[dict]:
        editor = RuleEditor(self.win, self.job.text, rule, self.count)
        return editor.result_rule if editor.exec() else None

    def new_rule(self) -> None:
        made = self._edit(None)
        if made is not None:
            self.add_rule(made)

    def add_rule(self, rule: dict) -> None:
        self._store([*self._rules(), rule], len(self._rules()))

    def _templates(self) -> None:
        menu = RoundMenu(parent=self)
        for key in cr.TEMPLATES:
            menu.addAction(Action(mnemonic_safe(plain(self.t(f"cr_tpl_{key}"))), menu,
                                  triggered=lambda *_a, k=key: self.add_template(k)))
        menu.exec(self.template_btn.mapToGlobal(self.template_btn.rect().bottomLeft()))

    def add_template(self, key: str) -> None:
        self.add_rule(cr.template(key, self._free_name(self.t(f"cr_tpl_{key}"))))

    def edit_rule(self) -> None:
        i = self._picked()
        made = self._edit(self._rules()[i]) if i is not None else None
        if made is not None:
            self._change(i, made)

    def _change(self, i: int, rule: dict) -> None:
        rules = self._rules()
        rules[i] = rule
        self._store(rules, i)

    def copy_rule(self) -> None:
        i, rules = self._picked(), self._rules()
        if i is not None:
            self._store([*rules[:i + 1], {**rules[i], "name": self._free_name(rules[i]["name"])}, *rules[i + 1:]], i + 1)

    def toggle_rule(self) -> None:
        i = self._picked()
        if i is not None:
            self._change(i, {**self._rules()[i], "on": not self._rules()[i]["on"]})

    def delete_rule(self) -> None:
        i, rules = self._picked(), self._rules()
        if i is not None and ask(self.win, self.t("cr_confirm_delete", name=rules[i]["name"])):
            self._store(rules[:i] + rules[i + 1:], i)

    # -- facts and preview -----------------------------------------------------------------------
    def _load(self, then: Callable[[], None], tags: bool, store: bool) -> None:
        """Fetch what is missing, then call ``then``. Several questions share one trip to Steam."""
        self.waiting.append(then)
        if self.busy:
            return
        self.busy = True
        self.write_btn.setEnabled(False)
        self.status.setText(self.t("coll_loading"))
        job, language = self.job, steam_language(self.t.language)

        def moved(done: int, total: int) -> None:
            with contextlib.suppress(RuntimeError):      # the dialog is gone
                self.progress.emit(done, total)

        in_background(self.win, lambda: job.fetch(tags, store, language, should_stop=lambda: self.closed,
                                                  on_progress=moved), self._loaded)

    def _loaded(self, _answer: Any) -> None:
        self.busy = False
        waiting, self.waiting = self.waiting, []
        if not self.closed:
            self._draw_rules()                           # tag names may have arrived
            for call in dict.fromkeys(waiting):
                call()

    def preview(self) -> None:
        tags, store = self.job.needs()
        if self.busy or tags or store:
            self._load(self.preview, tags, store)
            return
        review = self.review = self.job.review()
        self.preview_table.set_rows(review.rows)
        self.retry_btn.setVisible(bool(review.locked) and self.run is None)
        self.write_btn.setEnabled(not review.locked)
        self.status.setText("\n".join(review.lines))
        self._show_games()
        self._load_extras()

    def _load_extras(self) -> None:
        """Playthrough times and ProtonDB ratings come beside the preview, which is drawn again at the end."""
        todo = self.job.todo() if self.run is None else {}
        if not todo:
            return
        run = self.run = Run(todo)
        self.retry_btn.hide()

        def moved(done: int, total: int) -> None:
            with contextlib.suppress(RuntimeError):      # the dialog is gone
                self.extra_progress.emit(done, total)

        def loaded(_answer: Any) -> None:
            self.run = None
            self.job.extras.done(run)
            if not self.closed and not self.busy:
                self.preview()

        in_background(self.win, lambda: self.job.extras.fetch(run, moved), loaded)

    def _extra_moved(self, done: int, total: int) -> None:
        if self.run is not None and not self.busy and self.review is not None:
            self.status.setText("\n".join([*self.review.lines, progress_text(self.t, self.run, done, total)]))

    def _show_games(self) -> None:
        rows: list[Row] = self.preview_table.selected()
        if not rows:
            self.games_title.setText("")
            self.games.set_rows(())
            return
        col, names = rows[0].col, self.job.names
        self.games_title.setText(self.t("cr_games_in", name=col.name, n=len(col.added)))
        self.games.set_rows((mark, name, appid) for mark, ids in rows[0].games()
                            for name, appid in sorted(((names.get(a, f"#{a}"), a) for a in ids),
                                                      key=lambda x: x[0].lower()))

    def retry(self) -> None:
        self.job.forget()
        self.preview()

    def count(self, rule: dict, answer: Callable[[int, int, int], None]) -> None:
        def run() -> None:
            if self.job.needs([rule])[1]:
                self._load(run, False, True)
            else:
                answer(*self.job.count(rule))
        run()

    # -- to Steam --------------------------------------------------------------------------------
    def _steam_closed(self) -> bool:
        if steam_is_running():
            tell(self.win, self.t("coll_steam_running"), error=True)
            return False
        return True

    def write(self) -> None:
        if self.busy:
            return
        self.preview()                                   # Steam's file may have changed since
        review, t = self.review, self.t
        if self.busy or review is None:
            return
        if review.locked:
            tell(self.win, review.locked, error=True)
        elif not review.plan.write and not review.plan.delete:
            tell(self.win, t("cr_nothing"))
        elif self._steam_closed() and ask(
                self.win, t("coll_confirm_write", w=len(review.plan.write), d=len(review.plan.delete)) + "\n"
                + t("cr_confirm_games", a=review.moves[0], r=review.moves[1]), plain(t("coll_write"))):
            self._commit(review.plan)

    def _commit(self, plan: ct.Plan) -> None:
        try:
            backup, written, removed = self.job.commit(plan)
        except (OSError, ValueError) as exc:
            tell(self.win, self.t("coll_err", err=exc), error=True)
            return
        self.win.live.engine.log(f"Collections: {written} written, {removed} removed (backup {backup})")
        tell(self.win, self.t("coll_done_write", w=written, d=removed, path=backup))
        self.preview()

    def remove_all(self) -> None:
        own = self.job.own_ids()
        if not own:
            tell(self.win, self.t("coll_nothing"))
        elif self._steam_closed() and ask(self.win, self.t("coll_confirm_remove", n=len(own)),
                                          plain(self.t("coll_remove"))):
            self._commit(ct.Plan([], own))

    def restore(self) -> None:
        backups, t = ct.list_backups(cfg.DATA_DIR), self.t
        if not backups:
            tell(self.win, t("coll_no_backup"), error=True)
            return
        path = QFileDialog.getExistingDirectory(self.win, plain(t("coll_restore")), str(backups[0].parent))
        if path and (Path(path) / ct.NS_FILE).is_file():
            self.restore_from(Path(path))

    def restore_from(self, chosen: Path) -> None:
        t = self.t
        if not self._steam_closed() or not ask(self.win, t("coll_confirm_restore", when=chosen.name),
                                               plain(t("coll_restore"))):
            return
        try:
            n = ct.restore(chosen, self.job.folder)
        except OSError as exc:
            tell(self.win, t("coll_err", err=exc), error=True)
            return
        self.win.live.engine.log(f"Collections: backup {chosen} restored")
        tell(self.win, t("coll_done_restore", n=n))
        self.preview()


def open_collections(win) -> None:
    engine = win.live.engine
    if not engine.games:
        tell(win, win.t("coll_need_games"), error=True)
        return
    try:
        job = Tidier(win.settings, win.t, engine.games, lambda: engine.tags,
                     engine.catalog.apps if engine.catalog is not None else {}, win.store_facts)
    except NoCollections as exc:
        tell(win, str(exc), error=True)
        return
    show(CollectionsDialog(win, job))
