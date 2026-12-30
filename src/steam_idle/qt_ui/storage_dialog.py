"""Disk space (installed games, leftovers) and the list of games the next start would run."""
from __future__ import annotations

import contextlib
import io
import webbrowser
from pathlib import Path
from typing import Any

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QStackedWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, SegmentedWidget

from .. import hidden_games, storage
from ..eta import format_eta_duration
from ..library import find_steam_folder
from ..scheduler import (SKIP_DONE, SKIP_EXCLUDED, SKIP_PLAYTIME, Selection, is_endless_mode, run_seconds, select_games)
from .common import add_tabs, ask, in_background, open_path, plain, tell
from .room_tab import RoomPage
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show


class StorageDialog(ToolDialog):
    """Leftovers go to the recycle bin; games themselves are only ever uninstalled by Steam."""

    def __init__(self, win, steam: Path, room: bool = False) -> None:
        super().__init__(win, "storage_title", "storage_hint", 1120, 760)
        t, self.steam, self.busy = self.t, steam, False
        self.folders = BodyLabel("", self)
        self.folders.setWordWrap(True)
        self.viewLayout.addWidget(self.folders)
        self.tabs, self.pages = SegmentedWidget(self), QStackedWidget(self)
        keys = ("storage_tab_apps", "storage_tab_leftovers", "room_tab")
        add_tabs(self.tabs, ((key, plain(t(key))) for key in keys), lambda key: self.open_tab(keys.index(key)))
        self.viewLayout.addWidget(self.tabs, 0, Qt.AlignmentFlag.AlignLeading)

        def table(columns: tuple[Column, ...], key: Any, multi: bool = False) -> ListTable:
            made = ListTable(columns, key, t, self, multi=multi)
            made.apply_look(self.s)
            self.pages.addWidget(made)
            return made

        self.apps = table((
            Column(t("storage_col_name"), lambda a: a.name),
            Column(t("storage_col_size"), lambda a: storage.human_size(a.size), 110, key=lambda a: a.size, right=True),
            Column(t("storage_col_folder"), lambda a: str(a.library), 220),
            Column(t("storage_col_played"), lambda a: storage.format_time(a.last_played), 120,
                   key=lambda a: a.last_played),
            Column(t("storage_col_updated"), lambda a: storage.format_time(a.last_updated), 120,
                   key=lambda a: a.last_updated)), lambda a: (str(a.library), a.appid))
        self.left = table((
            Column(t("storage_col_kind"), lambda x: t(f"storage_kind_{x.kind}"), 170),
            Column(t("storage_col_appid"), lambda x: str(x.appid), 100, key=lambda x: x.appid, right=True),
            Column(t("storage_col_size"), lambda x: storage.human_size(x.size), 110, key=lambda x: x.size, right=True),
            Column(t("storage_col_path"), lambda x: str(x.path))), lambda x: str(x.path), multi=True)
        self.room = RoomPage(self)
        self.pages.addWidget(self.room)
        self.viewLayout.addWidget(self.pages, 1)
        self.viewLayout.addWidget(self.status)
        self.trash_btn = self.button("storage_trash_btn", self.trash, primary=True)
        self.remove_btn = self.button("storage_uninstall_btn", self.uninstall)
        self.open_btn = self.button("storage_open_btn", self.open_folder)
        self.never_btn = self.button("room_never_btn", self.room.never)
        self.save_btn = self.button("room_save_btn", self.room.back_up)
        self.reload_btn = self.button("storage_reload", self.reload)
        self.apps.activated.connect(lambda _a: self.open_folder())
        for signal in (win.live.room, win.live.save_guard):
            signal.connect(self._news)
        self.tabs.setCurrentItem(keys[2 if room else 0])
        self.open_tab(2 if room else 0)
        self.load()

    def on_close(self) -> None:
        for signal in (self.win.live.room, self.win.live.save_guard):
            signal.disconnect(self._news)

    def _news(self, _none: Any) -> None:
        if not self.closed:
            self.room.refresh()

    def open_tab(self, i: int) -> None:
        self.pages.setCurrentIndex(i)
        self.trash_btn.setVisible(i == 1)
        self.remove_btn.setVisible(i != 1)
        self.open_btn.setVisible(i != 1)
        self.folders.setVisible(i != 2)         # its own lines say what is free
        for button in (self.never_btn, self.save_btn):
            button.setVisible(i == 2)
        if i == 2:
            self.room.refresh()
            self.win.live.post(self.room.desk.wake)
            if self.room.backups is None:
                self.win.live.post(self.win.live.engine.save_guard.wake)

    def reload(self) -> None:
        self.load()
        if self.pages.currentIndex() == 2:
            self.win.live.post(self.room.desk.start)

    def _busy(self, on: bool, text: str = "") -> None:
        self.busy = on
        for btn in (self.trash_btn, self.reload_btn):
            btn.setEnabled(not on)
        if on:
            self.status.setText(text)

    def load(self) -> None:
        if not self.busy:
            self._busy(True, self.t("storage_loading"))
            steam = self.steam
            in_background(self.win, lambda: storage.scan(steam), self.arrived)

    def arrived(self, report: Any) -> None:
        if self.closed:
            return
        self._busy(False)
        if isinstance(report, Exception):
            self.status.setText(str(report))
            return
        t, size = self.t, storage.human_size
        self.folders.setText("\n".join(
            t("storage_folder_line", path=str(f.path), apps=len(f.apps), size=size(f.apps_size), free=size(f.free),
              total=size(f.total)) for f in report.folders) or t("storage_no_steam"))
        self.apps.set_rows(report.apps)
        self.left.set_rows(report.leftovers)
        self.status.setText(t("storage_summary", apps=len(report.apps), size=size(sum(a.size for a in report.apps)),
                              left=len(report.leftovers), left_size=size(report.leftover_size)))

    def trash(self) -> None:
        t, win, steam = self.t, self.win, self.steam
        picked = [x for x in self.left.selected() if storage.is_safe_leftover(x.path, x.library)]
        if self.busy:
            return
        if not picked:
            self.status.setText(t("storage_pick_first"))
            return
        total = storage.human_size(sum(x.size for x in picked))
        if not ask(win, t("storage_confirm", n=len(picked), size=total), plain(t("storage_title"))):
            return
        self._busy(True, t("storage_trashing"))
        log = win.live.engine.log

        def work() -> tuple[int, storage.StorageReport]:
            ok = 0
            for item in picked:
                done, detail = storage.move_to_trash(item.path)
                ok += int(done)
                log(t("storage_trashed_log", path=str(item.path), size=storage.human_size(item.size)) if done
                    else t("storage_trash_failed", path=str(item.path), detail=detail))
            return ok, storage.scan(steam)

        def done(answer: Any) -> None:
            failed = isinstance(answer, Exception)
            self.arrived(answer if failed else answer[1])
            if not failed and not self.closed:
                self.status.setText(t("storage_trashed", ok=answer[0], n=len(picked), size=total))

        in_background(win, work, done)

    def uninstall(self) -> None:
        if self.pages.currentIndex() == 2:
            self.room.uninstall()
            return
        for app in self.apps.selected():
            webbrowser.open(f"steam://uninstall/{app.appid}")

    def open_folder(self) -> None:
        if self.pages.currentIndex() == 2:
            for game in self.room.table.selected():
                with contextlib.suppress(OSError):
                    open_path(Path(game.path))
            return
        for app in self.apps.selected():
            with contextlib.suppress(OSError):
                open_path(app.path if app.path.exists() else app.library)


def open_storage(win, room: bool = False) -> None:
    steam = find_steam_folder(win.settings.steam_path)
    if steam is None:
        tell(win, win.t("storage_no_steam"), error=True)
        return
    show(StorageDialog(win, steam, room))


class PreviewDialog(ToolDialog):
    """Which games a start would run, in which order, and for how long."""

    def __init__(self, win, sel: Selection) -> None:
        super().__init__(win, "list_title", width=860, height=680)
        t, s = self.t, win.live.engine.run_settings
        endless = t("endless_label")
        whole = endless if is_endless_mode(s) else format_eta_duration(t, sel.estimated_hours(s) * 3600)
        text = BodyLabel(t("list_summary", todo=len(sel.todo), duration=whole, done=len(sel.skipped[SKIP_DONE]),
                           excluded=len(sel.skipped[SKIP_EXCLUDED]), playtime=len(sel.skipped[SKIP_PLAYTIME])), self)
        text.setWordWrap(True)
        self.viewLayout.addWidget(text)

        def runs(game) -> str:
            seconds = run_seconds(game, s)
            return endless if seconds <= 0 else format_eta_duration(t, seconds)

        self.table = self.list((
            Column("#", lambda _g: "", 60, right=True, number=True),
            Column(t("col_name"), lambda g: g.name),
            Column(t("col_appid"), lambda g: str(g.appid), 100, key=lambda g: g.appid, right=True),
            Column(t("col_hours"), lambda g: f"{g.playtime_hours:.1f}", 130, key=lambda g: g.playtime_hours, right=True),
            Column(t("col_runs"), runs, 130, key=lambda g: run_seconds(g, s), right=True)), lambda g: g.appid)
        self.table.set_rows(hidden_games.shown(sel.todo, s, hidden_games.LIBRARY))


def open_preview(win) -> None:
    engine = win.live.engine
    if engine.games is None:
        tell(win, win.t("stats_empty"), error=True)
        return
    show(PreviewDialog(win, select_games(engine.games, engine.done, engine.run_settings, random_seed=engine._seed)))
