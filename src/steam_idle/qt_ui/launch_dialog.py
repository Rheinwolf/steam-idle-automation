"""Steam's launch options (v3.5.0): the window with every game and every change, and the lines in the settings.

The rules are in :mod:`steam_idle.launch_options`, the work is done by :mod:`steam_idle.launch_desk`.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QPoint
from PySide6.QtWidgets import QFileDialog, QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, RoundMenu, SearchLineEdit

from .. import hidden_games, inventory as inv, launch_options as lo
from ..diary_desk import hours
from ..launch_desk import ALL, SHOWN, fits, state_text, sum_text
from .achievements_dialog import TextQuestion, ask_text
from .common import in_background, keep_ltr, mnemonic_safe, plain, show_path, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, ToolDialog, show

HISTORY = "history"
LISTS = {**{key: "lo_show_" + key for key in SHOWN}, ALL: "pile_show_all", HISTORY: "inv_view_log"}


def will_text(t: Any, row: lo.Row) -> str:
    return "" if row.planned is None else t("lo_will", text=row.planned) if row.planned else t("lo_will_none")


def note_text(t: Any, row: lo.Row) -> str:
    return " · ".join(filter(None, (will_text(t, row), *(t("lo_hint_" + h) for h in row.hints))))


class OptionsQuestion(TextQuestion):
    """The launch options of one game or of several. A template is added to what stands there; a slip is named while typing."""

    def __init__(self, win, title: str, text: str, value: str, templates: list[str], platform: str) -> None:
        super().__init__(win, title, text, value)
        self.win, self.platform = win, platform
        keep_ltr(self.box)
        self.box.setMaxLength(lo.TEXT_MAX)
        self.widget.setMinimumWidth(620)
        self.templates = templates
        self.pick = ComboBox(self)
        self.pick.addItems([plain(win.t("schedule_presets")), *templates])
        self.pick.setVisible(bool(templates))
        self.pick.activated.connect(self._take)
        self.hint = CaptionLabel("", self)
        self.hint.setWordWrap(True)
        self.viewLayout.addWidget(self.pick)
        self.viewLayout.addWidget(self.hint)
        self.box.textChanged.connect(lambda _x: self._look())
        self._look()

    def _take(self, index: int) -> None:
        if index > 0:
            self.box.setText(lo.change(self.box.text(), lo.ADD, self.templates[index - 1]))
            self.pick.setCurrentIndex(0)

    def _look(self) -> None:
        found = lo.hints(lo.tidy(self.box.text()), self.platform) if lo.options_from(self.win.settings)["lo_hints"] else ()
        self.hint.setText("⚠ " + " · ".join(self.win.t("lo_hint_" + h) for h in found) if found else " ")


class LaunchDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "lo_title", "lo_hint", 1240, 800)
        t, self.desk = self.t, win.live.engine.launch
        self.sums, self.state = BodyLabel("", self), CaptionLabel("", self)
        for label in (self.sums, self.state):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.shown, self.search = ComboBox(self), SearchLineEdit(self)
        for _key in LISTS:
            self.shown.addItem("")
        self.shown.setMinimumWidth(280)
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("qt_search_placeholder"))
        self.search.setFixedWidth(280)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.row(self.shown, self.search)
        self.pages = QStackedWidget(self)
        self.table = ListTable((
            Column(t("col_name"), lambda r: r.name, 300),
            Column(t("lo_title"), lambda r: r.text),
            Column(t("lo_col_note"), lambda r: note_text(t, r), 330, color=lambda r: AMBER if r.hints else GREEN if r.planned is not None else ""),
            Column(t("col_hours"), lambda r: "" if r.foreign else hours(t, r.minutes), 130, key=lambda r: r.minutes, right=True)), lambda r: r.appid, t, self, search=False, multi=True)
        self.log = ListTable((
            Column(t("gn_col_date"), lambda c: time.strftime("%Y-%m-%d %H:%M", time.localtime(c.at)), 160, key=lambda c: c.at),
            Column(t("col_name"), lambda c: self.names.get(c.appid, f"App {c.appid}"), 260),
            Column(t("lo_col_old"), lambda c: c.old or "–"),
            Column(t("lo_col_new"), lambda c: c.new or "–"),
            Column(t("lo_col_note"), lambda c: t("lo_who_" + c.who), 190)), lambda c: (c.at, c.appid, c.who, c.old, c.new), t, self, search=False, multi=True)
        self.names: dict[int, str] = {}
        for table in (self.table, self.log):
            table.apply_look(self.s)
            table.show_pictures(win.pictures, 0 if table is self.table else 1, lambda r: r.appid)
            table.menu.connect(lambda row, at, table=table: self.menu(self.marked(table, row)).exec(at))
            self.pages.addWidget(table)
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.change_btn = self.button("lo_edit", self.open_menu)
        self.write_btn = self.button("lo_write", self.write, primary=True)
        self.back_btn = self.button("lo_bring_back", lambda: win.live.post(self.desk.bring_back))
        self.button("ss_export", self.export)
        self.button("tab_settings", self.open_options)
        win.live.launch.connect(self._news)
        self.fill()
        if not any(fits(r, SHOWN[0]) for r in self.rows) and self.desk.view.looked:
            self.shown.setCurrentIndex(list(LISTS).index(ALL))
        win.live.post(self.desk.wake)

    def on_close(self) -> None:
        self.win.live.launch.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.fill()

    @property
    def show_key(self) -> str:
        return list(LISTS)[max(0, self.shown.currentIndex())]

    def fill(self) -> None:
        t, desk, key, words = self.t, self.desk, self.show_key, self.search.text().casefold().split()
        self.rows = rows = desk.rows(hidden_games.TOOLS)
        view, gone = desk.view, hidden_games.gone(self.s, hidden_games.TOOLS)
        self.names = {**{g.appid: g.name for g in self.win.live.engine.games or ()}, **{r.appid: r.name for r in rows}}
        log = [c for c in reversed(view.history) if c.appid not in gone]
        for i, (name, text) in enumerate(LISTS.items()):
            self.shown.setItemText(i, f"{t(text)} ({len(log) if name == HISTORY else sum(fits(r, name) for r in rows)})")
        self.sums.setText(plain(sum_text(t, desk, rows)))
        text = state_text(t, desk)
        self.state.setText(plain(text))
        self.state.setVisible(bool(text))
        self.write_btn.setVisible(bool(view.planned))
        self.write_btn.setEnabled(not view.running)
        self.back_btn.setVisible(bool(view.lost))

        def found(name: str, *texts: str) -> bool:
            return all(any(w in x.casefold() for x in (name, *texts)) for w in words)
        if key == HISTORY:
            log = [c for c in log if found(self.names.get(c.appid, f"App {c.appid}"), str(c.appid), c.old, c.new)]
            self.log.set_rows(log)
        else:
            rows = [r for r in rows if fits(r, key) and found(r.name, str(r.appid), r.text, r.planned or "")]
            self.table.set_rows(rows)
        self.pages.setCurrentWidget(self.log if key == HISTORY else self.table)
        self.status.setText(t("lo_empty") if view.looked and not (log if key == HISTORY else rows) else "")

    # -- the changes ---------------------------------------------------------------------------------
    @staticmethod
    def marked(table: ListTable, row: Any) -> list[Any]:
        """The selected rows if the one that was clicked is among them, otherwise only that one."""
        chosen = table.selected()
        return chosen if row in chosen else [row]

    def menu(self, rows: list[Any]) -> RoundMenu:
        t, menu = self.t, RoundMenu(parent=self)

        def item(icon: Any, text: str, fn: Any, where: Optional[RoundMenu] = None) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), where or menu)
            action.triggered.connect(lambda *_a: fn())
            (where or menu).addAction(action)
        if isinstance(rows[0], lo.Change):
            item(FIF.RETURN, t("hide_undo"), lambda: self.undo(rows))
            return menu
        ids, templates = [r.appid for r in rows], self.desk.options["lo_templates"]
        item(FIF.EDIT, t("lo_edit"), lambda: self.edit(rows))
        item(FIF.ADD, t("lo_add"), lambda: self.ask_part(rows, lo.ADD, "lo_add"))
        if any(r.shown for r in rows):
            item(FIF.REMOVE, t("lo_remove"), lambda: self.ask_part(rows, lo.REMOVE, "lo_remove"))
            item(FIF.DELETE, t("lo_clear"), lambda: self.change(ids, lo.SET, ""))
        if any(r.planned is not None for r in rows):
            waiting = [r.appid for r in rows if r.planned is not None]
            item(FIF.RETURN, t("lo_drop"), lambda: self.win.live.post(lambda: self.desk.drop(waiting)))
        menu.addSeparator()
        for key, icon, fn in (("schedule_presets", FIF.PASTE, lambda text: self.change(ids, lo.ADD, text)), ("lo_template_drop", FIF.DELETE, lambda text: self.keep_templates([x for x in templates if x != text]))):
            if templates:
                more = RoundMenu(mnemonic_safe(plain(t(key))), menu)
                more.setIcon(icon)
                for text in templates:
                    item(icon, text, lambda text=text, fn=fn: fn(text), more)
                menu.addMenu(more)
        if len(rows) == 1:
            if rows[0].shown and rows[0].shown not in templates:
                item(FIF.SAVE, t("lo_template"), lambda: self.keep_templates([*templates, rows[0].shown]))
            item(FIF.GLOBE, t("free_ctx_open_steam"), lambda: webbrowser.open(f"https://store.steampowered.com/app/{rows[0].appid}/"))
        return menu

    def open_menu(self) -> None:
        rows = (self.log if self.show_key == HISTORY else self.table).selected()
        if not rows:
            tell(self.win, self.t("pile_first"), error=True)
            return
        self.menu(rows).exec(self.change_btn.mapToGlobal(QPoint(0, 0)))

    def _whom(self, rows: list[lo.Row]) -> str:
        return rows[0].name if len(rows) == 1 else self.t("lo_for_many", n=len(rows))

    def edit(self, rows: list[lo.Row]) -> None:
        same = {r.shown for r in rows}
        question = OptionsQuestion(self.win, self.t("lo_title"), self._whom(rows), same.pop() if len(same) == 1 else "", self.desk.options["lo_templates"], self.desk.platform)
        many = len({r.shown for r in rows}) > 1
        if question.exec() and (question.box.text().strip() or not many):       # different ones show an empty line, which is no wish to delete them all
            self.change([r.appid for r in rows], lo.SET, question.box.text())

    def ask_part(self, rows: list[lo.Row], how: str, title: str) -> None:
        text = ask_text(self.win, self.t(title), self._whom(rows))
        if text and text.strip():
            self.change([r.appid for r in rows], how, text)

    def change(self, ids: list[int], how: str, text: str) -> None:
        self.win.live.post(lambda: self.desk.change(ids, how, text))

    def undo(self, changes: list[lo.Change]) -> None:
        """Back to what stood there before; of several changes of one game to the oldest."""
        wanted = {c.appid: c.old for c in sorted(changes, key=lambda c: -c.at)}
        self.win.live.post(lambda: self.desk.plan(wanted))

    def keep_templates(self, lines: list[str]) -> None:
        self.win.set_option("lo_templates", lo.options_from({"lo_templates": lines})["lo_templates"])

    # -- the other buttons ---------------------------------------------------------------------------
    def write(self) -> None:
        self.win.live.post(self.desk.write)

    def export(self) -> None:
        """The list that is shown, as a table for any spreadsheet."""
        target, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("ss_export")), f"launch-options-{self.show_key}.csv", "CSV (*.csv)")
        if target:
            model = (self.log if self.show_key == HISTORY else self.table).model
            columns = model.columns
            rows = [(str(r.appid), *(c.text(r) for c in columns)) for r in model.rows()]
            in_background(self.win, lambda: inv.export_csv(Path(target), rows, ["AppID", *(c.title for c in columns)]),
                          lambda got: tell(self.win, str(got), error=True) if isinstance(got, Exception) else show_path(self.win, Path(target)))

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("launch")


def open_launch(win) -> LaunchDialog:
    dialog = LaunchDialog(win)
    show(dialog)
    return dialog


class Launch(Part):
    """The lines in the settings."""

    def build(self) -> None:
        self.desk = self.win.live.engine.launch
        post = self.win.live.post
        self.look = self.button("med_scan", lambda: post(self.desk.start), FIF.UPDATE)
        self.write = self.button("lo_write", lambda: post(self.desk.write), FIF.SAVE)
        self.back = self.button("lo_bring_back", lambda: post(self.desk.bring_back), FIF.RETURN)
        self.row(self.button("lo_show", lambda: open_launch(self.win), FIF.COMMAND_PROMPT, primary=True), self.look, self.write, self.back)
        self.state = self.note()
        self.win.live.launch.connect(lambda _none: self.sync())

    def sync(self) -> None:
        desk = self.desk
        self.say(self.state, "\n".join(filter(None, (state_text(self.t, desk), sum_text(self.t, desk, desk.rows(hidden_games.TOOLS))))))
        self.look.setEnabled(not desk.view.running)
        self.write.setVisible(bool(desk.view.planned))
        self.write.setEnabled(not desk.view.running)
        self.back.setVisible(bool(desk.view.lost))
