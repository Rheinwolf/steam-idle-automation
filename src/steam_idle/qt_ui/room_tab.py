"""Room on full drives (v3.4.0): the tab in the window "Disk space" and the lines in the settings.

The rules are in :mod:`steam_idle.room_guard`, the work in :mod:`steam_idle.room_desk`. Games are uninstalled by Steam only.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, ComboBox, FluentIcon as FIF

from .. import hidden_games, room_guard as rg, savegames
from ..room_desk import state_text, status_text
from ..save_tools import SaveTools
from ..storage import human_size
from .common import ask, plain, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREY

PICKS, COULD, ALL = SHOWN = ("picks", "could", "all")
WATCH_MS, WATCH_SECONDS = 3000, 1800        # Steam asks first, and a large game takes a while to go


def day(stamp: float) -> str:
    return time.strftime("%Y-%m-%d", time.localtime(stamp)) if stamp else ""


def played_text(t: Any, g: rg.Item) -> str:
    if g.lately:
        return t("room_date_lately")
    return day(g.played) or t("room_date_idled" if g.idled else "room_date_none")


def manifest(g: rg.Item) -> Path:
    """The file Steam deletes when the game is gone."""
    return Path(g.library) / "steamapps" / f"appmanifest_{g.appid}.acf"


def let_uninstall(win: Any, games: list[Any]) -> bool:
    """Asks first, always, and says which savegames would have no backup; then Steam asks once more for each game (v3.4.2)."""
    if not games:
        return False
    try:                                        # read now: the list may be older than the last backup
        safe = {b.appid for b in savegames.list_backups(SaveTools(win.live.engine).folder()) if b.whole}
    except OSError:
        safe = set()
    bare = [g.name for g in games if g.appid not in safe]
    text = win.t("room_ask", names=", ".join(g.name for g in games)) + (" " + win.t("room_ask_bare", bare=", ".join(bare)) if bare else "")
    if not ask(win, text, win.t("room_title")):
        return False
    for g in games:
        webbrowser.open(f"steam://uninstall/{g.appid}")
    return True


class RoomPage(QWidget):
    """The plan of every drive, and the games it is about."""

    def __init__(self, dialog: Any) -> None:
        super().__init__(dialog)
        self.dialog, self.win, self.t = dialog, dialog.win, dialog.t
        self.desk = self.win.live.engine.room
        self.drives: list[str] = []
        self.backups: Optional[dict[int, float]] = None
        self.labels: dict[str, str] = {}
        t, lay = self.t, QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        self.text = BodyLabel("", self)
        self.text.setWordWrap(True)
        lay.addWidget(self.text)
        self.shown, self.drive = ComboBox(self), ComboBox(self)
        for key in SHOWN:
            self.shown.addItem(t("room_show_" + key))
        self.shown.currentIndexChanged.connect(lambda _i: self.fill())
        self.drive.currentIndexChanged.connect(lambda _i: self.fill())
        row = QHBoxLayout()
        for box in (self.shown, self.drive):
            box.setMinimumWidth(220)
            row.addWidget(box)
        row.addStretch(1)
        lay.addLayout(row)
        self.table = ListTable((
            Column(t("storage_col_name"), lambda g: g.name),
            Column(t("storage_col_size"), lambda g: human_size(g.size), 100, key=lambda g: g.size, right=True),
            Column(t("room_col_played"), lambda g: played_text(t, g), 195, key=lambda g: (g.lately, g.played)),
            Column(t("room_col_hours"), lambda g: "" if g.minutes is None else f"{g.minutes / 60:.1f}", 125,
                   key=lambda g: -1 if g.minutes is None else g.minutes, right=True),
            Column(t("room_col_drive"), lambda g: self.labels.get(g.drive, ""), 80),
            Column(t("room_col_backup"), self.backup_text, 160, key=lambda g: (self.backups or {}).get(g.appid, 0)),
            Column(t("mk_col_state"), lambda g: state_text(t, g), 205, color=lambda g: AMBER if g.pick else GREY if g.keep else "")),
            lambda g: g.key, t, self, multi=True)
        self.table.apply_look(self.win.settings)
        self.table.table.selectionModel().selectionChanged.connect(lambda *_a: self.picked())
        lay.addWidget(self.table, 1)
        self.waiting: dict[Path, float] = {}
        self.timer = QTimer(self)
        self.timer.setInterval(WATCH_MS)
        self.timer.timeout.connect(self.look_for_gone)

    def backup_text(self, g: rg.Item) -> str:
        if self.backups is None:
            return ""
        return day(self.backups.get(g.appid, 0)) or self.t("room_backup_none")

    def refresh(self) -> None:
        plans = self.desk.plans(hidden_games.TOOLS)
        self.text.setText(plain(status_text(self.t, self.desk.view, plans, self.desk.options)))
        self.labels = {p.place.path: p.place.label for p in plans}
        self.backups = self.desk.backups()
        drives = [p.place.path for p in plans if not p.skip]
        if drives != self.drives:
            here = self.here()
            self.drives = drives
            self.drive.blockSignals(True)
            self.drive.clear()
            for label in (self.t("room_all_drives"), *(self.labels[d] for d in drives)):
                self.drive.addItem(label)
            self.drive.setCurrentIndex(drives.index(here) + 1 if here in drives else 0)
            self.drive.blockSignals(False)
        self.fill()

    def here(self) -> str:
        """The drive that is shown, "" = all."""
        i = self.drive.currentIndex() - 1
        return self.drives[i] if 0 <= i < len(self.drives) else ""

    def fill(self) -> None:
        show, here = SHOWN[max(0, self.shown.currentIndex())], self.here()
        rows = [g for p in self.desk.plans(hidden_games.TOOLS) if not p.skip and here in ("", p.place.path) for g in p.items]
        self.table.set_rows([g for g in rows if show == ALL or g.pick or show == COULD and not g.keep])
        self.picked()

    def picked(self) -> None:
        """The button says what it would do with the marked games."""
        games = self.table.selected()
        self.dialog.never_btn.setText(plain(self.t("room_again_btn" if games and all(g.keep == rg.NEVER for g in games) else "room_never_btn")))

    def marked(self) -> list[rg.Item]:
        games = self.table.selected()
        if not games:
            tell(self.win, self.t("room_first"), error=True)
        return games

    # -- buttons -------------------------------------------------------------------------------------
    def never(self) -> None:
        games = self.marked()
        if games:
            on, appids = not all(g.keep == rg.NEVER for g in games), [g.appid for g in games]
            self.win.live.post(lambda: self.desk.keep(appids, on))

    def back_up(self) -> None:
        games = self.marked()
        if games:
            appids = [g.appid for g in games]

            def go() -> None:
                if not self.win.live.engine.save_guard.start(appids):
                    tell(self.win, self.t("acc_busy"), error=True)
            self.win.live.post(go)

    def uninstall(self) -> None:
        games = self.marked()
        if not let_uninstall(self.win, games):
            return
        now = time.monotonic()
        self.waiting.update((manifest(g), now) for g in games)
        self.dialog.status.setText(self.t("room_opened"))
        self.timer.start()

    def look_for_gone(self) -> None:
        now = time.monotonic()
        gone = [p for p in self.waiting if not p.exists()]
        for path in [p for p, at in self.waiting.items() if p in gone or now - at > WATCH_SECONDS]:
            del self.waiting[path]
        if not self.waiting:
            self.timer.stop()
        if gone:
            self.dialog.load()
            self.win.live.post(self.desk.reread)


class Room(Part):
    """The lines in the settings."""

    def build(self) -> None:
        from .storage_dialog import open_storage
        self.desk = self.win.live.engine.room
        self.look = self.button("room_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.row(self.look, self.button("room_show", lambda: open_storage(self.win, room=True), FIF.SAVE))
        self.state = self.note()
        self.win.live.room.connect(lambda _none: self.sync())

    def sync(self) -> None:
        view = self.desk.view
        self.say(self.state, status_text(self.t, view, self.desk.plans(hidden_games.TOOLS), self.desk.options))
        self.look.setEnabled(not view.running)
