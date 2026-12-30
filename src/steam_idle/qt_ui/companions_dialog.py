"""Programs that start with the games (v3.5.8): the window with the list, the page of one program, the menu of a game and the lines in the settings.

The rules are in :mod:`steam_idle.companions`, :mod:`steam_idle.companion_desk` does the work.
"""
from __future__ import annotations

import contextlib
import dataclasses
import io
import sys
import time
from typing import Any, Iterable, Optional

from PySide6.QtWidgets import QFileDialog, QGridLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, PushButton, RoundMenu, SearchLineEdit

from .. import companion_run, companions as cp, hidden_games
from ..companion_desk import Row, games_text, state_text, status_text, sum_text
from .common import IntBox, ask, guard_wheel, in_background, mnemonic_safe, plain, tell
from .part_base import Part
from .side_panel import CheckLine, PickDialog
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog, show

EVERY, ONLY, BUT = SCOPES = ("every", "only", "but")


def when_text(t: Any, p: cp.Program) -> str:
    text = t("comp_when_" + p.when)
    return f"{text}, {t('comp_after', n=p.wait)}" if p.wait else text


def _color(row: Row) -> Optional[str]:
    return {cp.RUNNING: GREEN, cp.WAITING: AMBER, cp.FAILED: RED, cp.OFF: GREY}.get(row.state)


class ProgramDialog(ToolDialog):
    """One program: which file, for which games, and what happens to it afterwards."""

    def __init__(self, win, key: str, p: cp.Program, appid: int = 0) -> None:
        super().__init__(win, p.name if key else "comp_add", "", 760, 700)
        t, self.desk, self.key, self.old, self.saved = self.t, win.live.engine.companions, key, p, False
        self.ids: list[int] = list(p.games if p.games is not None else p.never) or ([appid] if appid else [])
        grid, self._line = QGridLayout(), 0
        grid.setHorizontalSpacing(10)
        grid.setVerticalSpacing(8)
        grid.setColumnStretch(1, 1)
        self.grid = grid
        self.viewLayout.addLayout(grid)
        self.file, self.name, self.args, self.folder, self.process = (LineEdit(self) for _ in range(5))
        self.browse, self.browse_dir = (PushButton(mnemonic_safe(plain(t("storage_browse"))), self) for _ in range(2))
        self.browse.clicked.connect(lambda _c=False: self.pick_file())
        self.browse_dir.clicked.connect(lambda _c=False: self.pick_folder())
        self.file.setPlaceholderText(plain(t("comp_file_hint")))
        self.add("comp_file", self.file, self.browse)
        self.add("st_col_name", self.name)
        self.scope, self.games_btn = ComboBox(self), PushButton(mnemonic_safe(plain(t("save_dir_pick"))), self)
        self.scope.addItems([plain(t("plan_games_all" if x == EVERY else "comp_scope_" + x)) for x in SCOPES])
        self.scope.setCurrentIndex(1 if p.games is not None or appid else 2 if p.never else 0)
        self.scope.currentIndexChanged.connect(lambda _i: self.told())
        self.games_btn.clicked.connect(lambda _c=False: self.pick_games())
        self.add("comp_col_games", self.scope, self.games_btn)
        self.games = CaptionLabel("", self)
        self.games.setWordWrap(True)
        grid.addWidget(self.games, self._line, 1, 1, 2)
        self._line += 1
        self.when, self.wait, self.end = ComboBox(self), IntBox(self), ComboBox(self)
        self.when.addItems([plain(t("comp_when_" + x)) for x in cp.WHENS])
        self.when.setCurrentIndex(cp.WHENS.index(p.when))
        self.when.currentIndexChanged.connect(lambda _i: self.told())
        self.wait.setRange(0, cp.WAIT_MAX)
        self.wait.setSingleStep(5)
        self.wait.setValue(p.wait)
        self.end.addItems([plain(t("comp_end_" + x)) for x in cp.ENDS])
        self.end.setCurrentIndex(cp.ENDS.index(p.end))
        self.add("comp_when", self.when)
        self.add("comp_wait", self.wait)
        self.add("comp_end", self.end)
        self.once, self.small = CheckLine(t("comp_once"), self), CheckLine(t("comp_small"), self)
        self.once.show_value(p.once)
        self.small.show_value(p.small)
        self.small.setVisible(sys.platform == "win32")
        self.viewLayout.addWidget(self.once)
        self.viewLayout.addWidget(self.small)
        more = QGridLayout()
        more.setHorizontalSpacing(10)
        more.setVerticalSpacing(8)
        more.setColumnStretch(1, 1)
        self.grid, self._line = more, 0
        self.viewLayout.addLayout(more)
        self.add("comp_args", self.args)
        self.add("comp_folder", self.folder, self.browse_dir)
        self.add("comp_process", self.process)
        self.process.setPlaceholderText(plain(t("comp_process_hint")))
        self.folder.setPlaceholderText(plain(t("comp_folder_hint")))
        for box, text in ((self.file, p.file), (self.name, p.name), (self.args, p.args), (self.folder, p.folder), (self.process, p.process)):
            box.setText(text)
            box.setCursorPosition(0)
        for box, most in ((self.file, cp.PATH_MAX), (self.name, cp.NAME_MAX), (self.args, cp.ARGS_MAX), (self.folder, cp.PATH_MAX), (self.process, cp.NAME_MAX)):
            box.setMaxLength(most)
        for combo in (self.scope, self.when, self.end):
            guard_wheel(combo)
        self.viewLayout.addWidget(self.status)
        self.viewLayout.addStretch(1)
        self.save_btn = self.button("save_do", self.save, primary=True)
        self.file.textChanged.connect(lambda _x: self.told())
        self.told()
        self.file.setFocus()

    def add(self, key: str, *boxes: QWidget) -> None:
        label = BodyLabel(plain(self.t(key)), self)
        label.setWordWrap(True)
        label.setFixedWidth(200)
        self.grid.addWidget(label, self._line, 0)
        boxes[0].setAccessibleName(plain(self.t(key)))
        self.grid.addWidget(boxes[0], self._line, 1, 1, 1 if len(boxes) > 1 else 2)
        if len(boxes) > 1:
            self.grid.addWidget(boxes[1], self._line, 2)
        self._line += 1

    @property
    def scope_key(self) -> str:
        return SCOPES[max(0, self.scope.currentIndex())]

    def program(self) -> cp.Program:
        ids, scope = tuple(sorted(self.ids)), self.scope_key
        raw = cp.raw_of(dataclasses.replace(
            self.old, file=self.file.text(), name=self.name.text(), args=self.args.text(), folder=self.folder.text(), process=self.process.text(),
            games=ids if scope == ONLY else None, never=ids if scope == BUT else (), when=cp.WHENS[max(0, self.when.currentIndex())], wait=self.wait.value(),
            end=cp.ENDS[max(0, self.end.currentIndex())], once=self.once.box.isChecked(), small=self.small.box.isChecked()))
        return cp.program_from(raw)

    def told(self) -> None:
        """What the choices mean, and whether they are enough to save."""
        p, scope = self.program(), self.scope_key
        self.games_btn.setEnabled(scope != EVERY)
        self.games.setText(plain(games_text(self.t, p, self.desk.names(), 8)))
        self.games.setVisible(scope != EVERY)
        self.end.setEnabled(p.when == cp.START)
        self.name.setPlaceholderText(plain(cp.name_of(p.file)))
        bad = bool(p.file) and bool(cp.bad_file(p))
        self.status.setText(plain(self.t("comp_whole_path")) if bad else plain(self.t("comp_cannot_close")) if p.file and p.when == cp.START and p.end != cp.LEAVE and not cp.process_of(p) else "")
        self.save_btn.setEnabled(bool(p.file) and not bad)

    def pick_file(self) -> None:
        kinds = f"{plain(self.t('set_area_program'))} (*.exe *.lnk *.bat *.cmd *.com);;* (*)" if sys.platform == "win32" else ""
        name, _kind = QFileDialog.getOpenFileName(self, plain(self.t("comp_file")), self.file.text(), kinds)
        if name:
            self.file.setText(name.replace("/", "\\") if sys.platform == "win32" else name)

    def pick_folder(self) -> None:
        name = QFileDialog.getExistingDirectory(self, plain(self.t("comp_folder")), self.folder.text())
        if name:
            self.folder.setText(name.replace("/", "\\") if sys.platform == "win32" else name)

    def pick_games(self) -> None:
        names = {a: n for a, n in self.desk.names().items() if a not in hidden_games.gone(self.s, hidden_games.TOOLS) or a in self.ids}
        names |= {a: f"App {a}" for a in self.ids if a not in names}
        dialog = PickDialog(plain(self.t("comp_col_games")), sorted(names.items(), key=lambda x: x[1].casefold()), self.ids, self.win, plain(self.t("qt_search_placeholder")),
                            plain(self.t("save_do")), plain(self.t("schedule_cancel")))
        if dialog.exec():
            self.ids = dialog.chosen()
            self.told()

    def save(self) -> None:
        p, desk, key = self.program(), self.desk, self.key
        self.save_btn.setEnabled(False)
        self.win.live.call(lambda: desk.edit(key, p), self.win, self.answered)

    def answered(self, got: Any) -> None:
        """The page only closes once its words are really taken."""
        if self.closed:
            return
        self.told()
        if isinstance(got, str) and got:
            self.saved = True
            self.done(1)
        else:
            tell(self.win, f"{got.__class__.__name__}: {got}" if isinstance(got, Exception) else self.t("comp_full", n=cp.PROGRAMS_MAX), error=True)

    def reject(self) -> None:
        if not self.saved and self.program() != self.old and self.file.text() and not ask(self.win, self.t("jot_lose"), self.t("comp_title")):
            return
        super().reject()


class RunningDialog(ToolDialog):
    """What runs right now, so nobody has to look for a file."""

    def __init__(self, win, appid: int = 0) -> None:
        super().__init__(win, "comp_running_title", "comp_running_hint", 820, 600)
        t, self.appid, self.found = self.t, appid, []
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(plain(t("qt_search_placeholder")))
        self.search.textChanged.connect(lambda _x: self.fill())
        self.viewLayout.addWidget(self.search)
        self.table = self.list((Column(t("st_col_name"), lambda r: r[0], 220), Column(t("comp_file"), lambda r: r[1])), lambda r: r[1])
        self.table.activated.connect(self.take)
        self.take_btn = self.button("comp_take", self.take, primary=True)
        self.status.setText("…")
        in_background(win, companion_run.running_now, self.there)

    def there(self, got: Any) -> None:
        if not self.closed:
            self.found = [] if isinstance(got, Exception) else list(got)
            self.fill()

    def fill(self) -> None:
        words = self.search.text().casefold().split()
        rows = [r for r in self.found if all(w in f"{r[0]}\n{r[1]}".casefold() for w in words)]
        self.table.set_rows(rows)
        self.status.setText("" if rows else plain(self.t("trophy_empty")))

    def take(self, row: Any = None) -> None:
        chosen = [row] if row is not None else self.table.selected()
        if chosen:
            self.done(1)
            show(ProgramDialog(self.win, "", cp.Program(name=chosen[0][0], file=chosen[0][1]), self.appid))


class PastDialog(ToolDialog):
    """What was started and closed, the newest first."""

    def __init__(self, win) -> None:
        super().__init__(win, "inv_view_log", "", 860, 620)
        t, self.desk = self.t, win.live.engine.companions
        self.table = self.list((
            Column(t("gn_col_date"), lambda x: time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(x[0].at)), 190, key=lambda x: x[0].at),
            Column(t("set_area_program"), lambda x: x[0].name, 190), Column(t("col_name"), lambda x: x[1]),
            Column(t("il_col_what"), lambda x: t("comp_what_" + x[0].what), 260, color=lambda x: RED if x[0].what in cp.BAD else None)), lambda x: x[0])
        self.button("net_hist_clear", lambda: win.live.post(self.desk.clear_past))
        win.live.companions.connect(self._news)
        self._news(None)

    def on_close(self) -> None:
        self.win.live.companions.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            rows = self.desk.history(hidden_games.TOOLS)
            self.table.set_rows(rows)
            self.status.setText("" if rows else plain(self.t("trophy_empty")))


class CompanionsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "comp_title", "comp_hint", 1100, 680)
        t, self.desk = self.t, win.live.engine.companions
        self.sums, self.state = BodyLabel("", self), CaptionLabel("", self)
        for label in (self.sums, self.state):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.table = ListTable((
            Column(t("set_area_program"), lambda r: r.program.name, 190),
            Column(t("comp_when"), lambda r: when_text(t, r.program), 230),
            Column(t("comp_col_games"), lambda r: games_text(t, r.program, self.desk.names())),
            Column(t("comp_end"), lambda r: t("comp_end_" + r.program.end) if r.program.when == cp.START else "", 230),
            Column(t("col_state"), lambda r: state_text(t, r), 200, color=_color)), lambda r: r.id, t, self, search=False)
        self.table.apply_look(self.s)
        self.table.menu.connect(lambda row, at: self.menu(row).exec(at))
        self.table.activated.connect(self.edit)
        self.viewLayout.addWidget(self.table, 1)
        self.viewLayout.addWidget(self.status)
        self.button("comp_add", lambda: show(ProgramDialog(self.win, "", cp.Program())), primary=True)
        self.button("comp_from_running", lambda: show(RunningDialog(self.win)))
        self.button("inv_view_log", lambda: show(PastDialog(self.win)))
        self.button("tab_settings", self.open_options)
        win.live.companions.connect(self._news)
        self.fill()
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.companions.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    def fill(self) -> None:
        rows, text = self.desk.rows(), status_text(self.t, self.desk)
        self.sums.setText(plain(sum_text(self.t, self.desk)))
        self.state.setText(plain(text))
        self.state.setVisible(bool(text))
        self.table.set_rows(rows)

    def edit(self, row: Row) -> None:
        show(ProgramDialog(self.win, row.id, row.program))

    def menu(self, row: Row) -> RoundMenu:
        t, menu, post, desk = self.t, RoundMenu(parent=self), self.win.live.post, self.desk

        def item(icon: Any, key: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        item(FIF.EDIT, "lo_edit", lambda: self.edit(row))
        item(FIF.POWER_BUTTON, "cr_toggle", lambda: post(lambda: desk.set_on(row.id, not row.program.on)))
        if row.state == cp.RUNNING:
            item(FIF.CLOSE, "comp_close_now", lambda: post(lambda: desk.end_now(row.id)))
        else:
            item(FIF.PLAY, "comp_try", lambda: post(lambda: desk.start_now(row.id)))
        menu.addSeparator()
        item(FIF.DELETE, "pl_remove", lambda: self.remove(row))
        return menu

    def remove(self, row: Row) -> None:
        if ask(self.win, self.t("comp_remove_ask", name=row.program.name), self.t("comp_title")):
            self.win.live.post(lambda: self.desk.remove(row.id))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("companions")


def open_companions(win) -> CompanionsDialog:
    dialog = CompanionsDialog(win)
    show(dialog)
    return dialog


def menu(win, parent: QWidget, appid: int) -> RoundMenu:
    """"Start with this game" of the right-click menu; a tick marks the programs that belong to the game."""
    t, desk = win.t, win.live.engine.companions
    sub = RoundMenu(mnemonic_safe(plain(t("comp_for_game"))), parent)
    sub.setIcon(FIF.APPLICATION)

    def item(icon: Any, text: str, fn: Any) -> None:
        action = Action(icon, mnemonic_safe(plain(text)), sub)
        action.triggered.connect(lambda *_a: fn())
        sub.addAction(action)
    rows: Iterable[Row] = desk.rows()
    for r in rows:
        item(FIF.ACCEPT if r.program.fits(appid) else FIF.ADD, r.program.name,
             lambda r=r: win.live.post(lambda: desk.set_game(r.id, appid, not r.program.fits(appid))))
    if rows:
        sub.addSeparator()
    item(FIF.FOLDER_ADD, t("comp_add"), lambda: show(ProgramDialog(win, "", cp.Program(), appid)))
    item(FIF.APPLICATION, t("comp_from_running"), lambda: show(RunningDialog(win, appid)))
    return sub


class Companions(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.companions
        self.row(self.button("gone_show", lambda: open_companions(self.win), FIF.APPLICATION, primary=True))
        self.state = self.note()
        self.win.live.companions.connect(lambda _none: self.sync())
        self.sync()

    def sync(self) -> None:
        self.say(self.state, "\n".join(filter(None, (status_text(self.t, self.desk), sum_text(self.t, self.desk)))))
