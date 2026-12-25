"""Games that no list knows: a name and the folders or files in which they save (v4.9.3)."""
from __future__ import annotations

import contextlib
import io
import os
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, LineEdit, MessageBoxBase, PlainTextEdit, PushButton, SubtitleLabel

from .. import ludusavi, nonsteam
from .common import ask, mnemonic_safe, plain
from .side_panel import CheckLine, name_of
from .tables import Column
from .tool_dialogs import RED, ToolDialog


class OwnGameDialog(MessageBoxBase):
    """The form for one game."""

    def __init__(self, win, game: nonsteam.OwnGame) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        t = self.t
        self.viewLayout.setSpacing(6)
        self.viewLayout.addWidget(SubtitleLabel(name_of(t, "nst_own_btn").rstrip(" …."), self))
        self.name = self._line("nst_name", game.name)
        self.paths = PlainTextEdit(self)
        self.paths.setPlainText("\n".join(game.paths))
        self.paths.setLineWrapMode(PlainTextEdit.LineWrapMode.NoWrap)
        self.paths.setMinimumSize(560, 110)
        self.paths.setAccessibleName(name_of(t, "nst_paths"))
        self.viewLayout.addWidget(BodyLabel(name_of(t, "nst_paths"), self))
        self.viewLayout.addWidget(self.paths)
        self._row(self._button("nst_add_folder", self.add_folder), self._button("nst_add_file", self.add_file))
        self.folder = self._line("nst_install", game.folder, self._button("save_dir_pick", self.pick_install))
        self.title = self._line("nst_title", game.title)
        self.database = CheckLine(plain(t("nst_database")), self)
        self.database.show_value(game.database)
        self.viewLayout.addWidget(self.database)
        self.problem = CaptionLabel("", self)
        self.problem.setTextColor(RED, RED)
        self.problem.setWordWrap(True)
        self.viewLayout.addWidget(self.problem)
        self.yesButton.setText(plain(t("schedule_ok")))
        self.cancelButton.setText(plain(t("schedule_cancel")))
        self.name.setFocus()

    # -- building blocks ---------------------------------------------------------------------------
    def _button(self, key: str, fn: Callable[[], Any]) -> PushButton:
        btn = PushButton(mnemonic_safe(plain(self.t(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _row(self, *parts: QWidget) -> None:
        lay = QHBoxLayout()
        lay.setSpacing(8)
        for part in parts:
            lay.addWidget(part, 1 if isinstance(part, LineEdit) else 0)
        if not any(isinstance(p, LineEdit) for p in parts):
            lay.addStretch(1)
        self.viewLayout.addLayout(lay)

    def _line(self, key: str, value: str, *more: QWidget) -> LineEdit:
        self.viewLayout.addWidget(BodyLabel(name_of(self.t, key), self))
        box = LineEdit(self)
        box.setText(value)
        box.setAccessibleName(name_of(self.t, key))
        self._row(box, *more)
        return box

    # -- picking ---------------------------------------------------------------------------------------
    def _start(self) -> str:
        lines = [x for x in self.paths.toPlainText().splitlines() if x.strip()]
        return lines[-1] if lines else self.folder.text() or str(Path.home())

    def add_folder(self) -> None:
        self._add(QFileDialog.getExistingDirectory(self.win, name_of(self.t, "nst_paths"), self._start()))

    def add_file(self) -> None:
        self._add(QFileDialog.getOpenFileName(self.win, name_of(self.t, "nst_paths"), self._start())[0])

    def _add(self, path: str) -> None:
        if path:
            self.paths.appendPlainText(str(Path(path)))

    def pick_install(self) -> None:
        path = QFileDialog.getExistingDirectory(self.win, name_of(self.t, "nst_install"), self.folder.text())
        if path:
            self.folder.setText(str(Path(path)))

    # -- answer ----------------------------------------------------------------------------------------
    def game(self) -> nonsteam.OwnGame:
        paths = list(dict.fromkeys(x.strip().strip('"') for x in self.paths.toPlainText().splitlines() if x.strip()))
        return nonsteam.OwnGame(self.name.text().strip(), paths, self.folder.text().strip().strip('"'),
                                self.title.text().strip(), self.database.box.isChecked())

    def validate(self) -> bool:
        """Called by the window itself before it closes with OK."""
        game, ctx = self.game(), nonsteam.context()
        if not game.name:
            self.problem.setText(self.t("nst_need_name"))
            return False
        for path in [*game.paths, *([game.folder] if game.folder else [])]:
            full = os.path.normpath(os.path.expanduser(path))
            if not os.path.isabs(full) or ludusavi.too_broad(full, ctx):
                self.problem.setText(self.t("nst_too_broad", detail=path))
                return False
        return True


def edit_game(win, name: str = "", folder: str = "") -> bool:
    """Open the form for ``name`` (an own game, a game from another list, or "" for a new one) and save the answer."""
    games = nonsteam.normalize_own(win.settings.savegame_own_games)
    old = next((g for g in games if name and ludusavi.own_id(g["name"]) == ludusavi.own_id(name)), None)
    dialog = OwnGameDialog(win, nonsteam.OwnGame(**old) if old else nonsteam.OwnGame(name, folder=folder))
    if not dialog.exec():
        return False
    new = dialog.game()
    gone = {ludusavi.own_id(new.name), *([ludusavi.own_id(old["name"])] if old else [])}
    save(win, [*(g for g in games if ludusavi.own_id(g["name"]) not in gone), new.as_dict()])
    return True


def save(win, games: list[dict]) -> None:
    games = sorted(nonsteam.normalize_own(games), key=lambda g: g["name"].casefold())
    win.set_option("savegame_own_games", games)


class OwnGamesDialog(ToolDialog):
    """All own games; ``changed`` runs after every change."""

    def __init__(self, win, changed: Callable[[], None]) -> None:
        super().__init__(win, name_of(win.t, "nst_own_btn").rstrip(" …."), "nst_own_hint", width=900, height=500)
        self.changed = changed
        t = self.t
        self.table = self.list((
            Column(name_of(t, "nst_name"), lambda g: g["name"], 260),
            Column(t("lud_col_path"), lambda g: "; ".join(g["paths"]) or g["folder"])), lambda g: g["name"])
        self.table.activated.connect(lambda g: self.edit(g["name"]))
        self.button("nst_new", self.edit, primary=True)
        self.button("nst_edit", self.edit_picked)
        self.button("nst_remove", self.remove)
        self.refresh()

    def refresh(self) -> None:
        self.table.set_rows(list(self.s.savegame_own_games))

    def _picked(self) -> Optional[dict]:
        rows = self.table.selected()
        if not rows:
            self.status.setText(self.t("save_pick_first"))
        return rows[0] if rows else None

    def edit(self, name: str = "") -> None:
        if edit_game(self.win, name):
            self.refresh()
            self.changed()

    def edit_picked(self) -> None:
        game = self._picked()
        if game:
            self.edit(game["name"])

    def remove(self) -> None:
        game = self._picked()
        if game and ask(self.win, self.t("nst_remove_ask", name=game["name"])):
            save(self.win, [g for g in self.s.savegame_own_games if g["name"] != game["name"]])
            self.refresh()
            self.changed()
