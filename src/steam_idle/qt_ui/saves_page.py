"""Savegames: every game beside its saves on this PC, and the backups made of them."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, CaptionLabel, FlowLayout, FluentIcon as FIF, PrimaryPushButton, PushButton,
                                RoundMenu, SearchLineEdit, SegmentedWidget, TitleLabel, ToggleButton)

from .. import config as cfg, game_cheats, hidden_games, ludusavi, nonsteam, reg_saves, save_browser, savegames
from ..cleanup import steam_is_running
from ..engine_catalog import num
from ..save_tools import EDITOR_FOLDER, Saves, SaveTools, folder_of
from ..storage import human_size
from .common import ask, in_background, mnemonic_safe, open_path, plain, tell
from .own_games_dialog import OwnGamesDialog, edit_game
from .save_editor_dialog import SaveEditorDialog
from .side_panel import RoomForList, SidePanel, name_of
from .tables import Column, ListTable, ZoomBar
from .tool_dialogs import GREY, ToolDialog

GAMES, BACKUPS = "games", "backups"
RESCAN_MS = 1500        # after the last changed option, so several ticks make one search


def when(stamp: float) -> str:
    return time.strftime("%d.%m.%Y %H:%M", time.localtime(stamp)) if stamp else ""


class SavesPanel(SidePanel):
    """Options of the list, the backups and the places that are searched."""
    OPEN_KEY = "qt_saves_open"
    LISTS = ("savegame_ludusavi_extra_roots", "savegame_nonsteam_folders")      # shown as one line of text
    # options that change what a backup or a restore does, not what a search finds
    NO_SEARCH = ("savegame_keep", "savegame_ludusavi_max_files", "savegame_ludusavi_max_mb", "savegame_registry_mode",
                 "savegame_registry_max_kb", "asv_on", "asv_keep")
    shown = Signal()            # only the list looks different
    searched = Signal()         # another search finds other things

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page, win)
        t, lud = self.t, "savegame_ludusavi"
        fold = self._fold("list", name_of(t, "svt_show"))
        self._choice(fold, "savetab_show", {k: f"svt_show_{k}" for k in save_browser.SHOWS})
        self._choice(fold, "savetab_sort", {k: f"svt_sort_{k}" for k in save_browser.SORTS}, "svt_sort")
        self._choice(fold, "savetab_double", {k: f"svt_double_{k}" for k in save_browser.DOUBLE_CLICKS}, "svt_double")
        for key in ("autoscan", "extra", "backups"):
            self._check(fold, f"savetab_{key}", f"svt_opt_{key}")

        fold = self._fold("backups", name_of(t, "save_tab_backups"))
        self._line(fold, "savegame_dir", "save_dir")
        self._button(fold, "save_dir_pick", self.pick_folder, FIF.FOLDER)
        self._number(fold, "savegame_keep", "save_keep", 999)
        self._label(fold, t("save_keep_hint").strip("()（）"))
        self._check(fold, "asv_on", "asv_on")
        self._number(fold, "asv_keep", "asv_keep", 999)
        self._button(fold, "asv_more", lambda: win.open_settings("save_guard"), FIF.SETTING)

        fold = self._fold("places", name_of(t, "lud_group"))
        self._check(fold, lud, "lud_enable")
        self._choice(fold, f"{lud}_scope", {k: f"lud_scope_{k}" for k in ludusavi.SCOPES}, "lud_scope")
        self.database = self._label(fold, "")
        self._button(fold, "lud_update_btn", self.update_database, FIF.SYNC)

        fold = self._fold("other", name_of(t, "nst_group"))
        other = "savegame_nonsteam"
        self._check(fold, other, "nst_opt_on")
        for key in ("shortcuts", "hidden", "unknown", "steam_places"):
            self._check(fold, f"{other}_{key}", f"nst_opt_{key}")
        self._choice(fold, f"{other}_match", {k: f"nst_match_{k}" for k in nonsteam.MATCHES}, "nst_match")
        self._line(fold, f"{other}_folders", "nst_folders")
        self._button(fold, "nst_add_folder", self.add_games_folder, FIF.FOLDER_ADD)
        self._button(fold, "nst_own_btn", self.own_games, FIF.GAME)

        fold = self._fold("registry", name_of(t, "reg_group"))
        self._check(fold, f"{lud}_registry", "lud_opt_registry")
        self._check(fold, "savegame_registry_machine", "reg_opt_machine")
        self._choice(fold, "savegame_registry_mode", {k: f"reg_mode_{k}" for k in reg_saves.MODES}, "reg_mode")
        self._number(fold, "savegame_registry_max_kb", "reg_max_kb", 1_000_000, 1024, 1)

        fold = self._fold("more", name_of(t, "lud_advanced"))
        for key in ("save", "config", "untagged", "other_os", "proton", "cloud"):
            self._check(fold, f"{lud}_{key}", f"lud_opt_{key}")
        self._number(fold, f"{lud}_max_files", "lud_opt_max_files", 1_000_000, 1000, 1)
        self._number(fold, f"{lud}_max_mb", "lud_opt_max_mb", 1_000_000, 256, 1)
        self._line(fold, f"{lud}_extra_roots", "lud_opt_roots")
        self._line(fold, f"{lud}_url", "lud_opt_url")
        self._button(fold, "lud_force_btn", lambda: self.update_database(True), FIF.DOWNLOAD)
        self._button(fold, "lud_import_btn", self.import_database, FIF.DOCUMENT)
        self._button(fold, "lud_project_btn", lambda: webbrowser.open(ludusavi.PROJECT_URL), FIF.GITHUB)
        self._button(fold, "lud_source_btn", lambda: webbrowser.open(ludusavi.DATA_SOURCE_URL), FIF.LINK)
        self._label(fold, t("lud_license", text=ludusavi.LICENSE_TEXT))
        self.lay.addStretch(1)
        self.sync()

    # -- options that are shown differently from how they are saved -----------------------------------
    def value(self, key: str) -> Any:
        value = super().value(key)
        if key == "savegame_dir":
            return value or str(cfg.DATA_DIR / "savegames")
        if key == "savegame_ludusavi_url":
            return value or ludusavi.MANIFEST_URL
        return "; ".join(value) if key in self.LISTS else value

    def change(self, key: str, value: Any) -> None:
        if key == "savegame_dir":
            value = "" if not value or Path(value).expanduser() == cfg.DATA_DIR / "savegames" else value
        elif key == "savegame_ludusavi_url":
            value = value if value.startswith("https://") and value != ludusavi.MANIFEST_URL else ""
        elif key in self.LISTS:
            value = ludusavi.normalize_roots(value)
        if getattr(self.s, key) == value:
            self.sync()                 # a refused text goes back to what counts
            return
        super().change(key, value)
        if key.startswith("savetab_"):
            self.shown.emit()
        elif key not in self.NO_SEARCH:
            self.searched.emit()

    def pick_folder(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self.win, name_of(self.t, "save_dir"), self.value("savegame_dir"))
        if chosen:
            self.change("savegame_dir", str(Path(chosen)))

    def add_games_folder(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self.win, name_of(self.t, "nst_folders"))
        if chosen:
            self.change("savegame_nonsteam_folders", [*self.s.savegame_nonsteam_folders, str(Path(chosen))])

    def own_games(self) -> None:
        OwnGamesDialog(self.win, self.searched.emit).exec()

    # -- the database --------------------------------------------------------------------------------------
    def show_database(self, manifest: ludusavi.Manifest) -> None:
        self.database.setText(self.t("lud_status", n=num(self.t, manifest.count), date=when(manifest.fetched) or "–")
                              if manifest.count else self.t("lud_status_none"))

    def update_database(self, force: bool = False) -> None:
        self.database.setText(self.t("lud_downloading"))
        engine = self.win.live.engine
        self.win.live.call(lambda: engine.update_ludusavi(force=force), self,
                           lambda started: None if started is True else self.database.setText(self.t("lud_busy")))

    def import_database(self) -> None:
        path, _kind = QFileDialog.getOpenFileName(self.win, name_of(self.t, "lud_import_btn"), "",
                                                  "YAML (*.yaml *.yml);;* (*)")
        if path:
            self.load_database(Path(path))

    def load_database(self, path: Path) -> None:
        manifest = self.win.live.engine.ludusavi_manifest()

        def done(n: Any) -> None:
            if isinstance(n, int) and n:
                tell(self.win, self.t("lud_imported", n=num(self.t, n)))
                self.searched.emit()
            else:
                tell(self.win, self.t("lud_update_failed", detail=str(n)), error=True)
            self.show_database(manifest)

        in_background(self, lambda: manifest.import_text(path.read_text(encoding="utf-8", errors="replace")), done)


class PlacesDialog(ToolDialog):
    """Where the saves of one game are, here and in the form that works on every PC."""

    def __init__(self, win, save: savegames.SaveSet) -> None:
        super().__init__(win, win.t("lud_places_title", name=save.name), width=960, height=460)
        t = self.t
        rows = [("cloud", str(save.path), "Steam Cloud", "", "")] if save.path is not None else []
        rows += [(p.kind, p.path, p.portable, str(p.files), human_size(p.size)) for p in save.locations]
        rows += [("registry", k.key + (f"  ({', '.join(k.names)})" if k.names else ""), ", ".join(k.tags), str(k.count),
                  human_size(k.size)) for k in save.registry]
        self.table = self.list((
            Column(t("lud_col_kind"), lambda r: t(f"lud_kind_{r[0]}"), 110),
            Column(t("lud_col_path"), lambda r: r[1]),
            Column(t("lud_col_portable"), lambda r: r[2], 300),
            Column(t("lud_col_files"), lambda r: r[3], 80, right=True),
            Column(t("lud_col_size"), lambda r: r[4], 90, right=True)), lambda r: r[:2])
        self.table.set_rows(rows)
        self.table.activated.connect(self.open_place)

    @staticmethod
    def open_place(row: tuple) -> None:
        path = Path(row[1])
        if row[0] != "registry" and path.exists():
            open_path(path if path.is_dir() else path.parent)


class SavesPage(QWidget):
    progress = Signal(int, int)         # from the searching thread
    scanned = Signal()                  # a search is over, with or without an answer

    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("saves")
        self.win, self.t = win, win.t
        self.tools = SaveTools(win.live.engine)
        self.found: Optional[Saves] = None
        self._guard_seen: tuple = ()    # the backups the guard has read last
        self.busy = False
        self._again = False             # an option changed during the search
        self._after: list[Callable[[], None]] = []
        self.tab = GAMES
        t, s = self.t, win.settings

        outer = QHBoxLayout(self)
        outer.setContentsMargins(28, 20, 28, 16)
        outer.setSpacing(12)
        root = QVBoxLayout()
        root.setSpacing(8)
        top = QHBoxLayout()
        top.setSpacing(8)
        top.addWidget(TitleLabel(plain(t("svt_tab")), self))
        top.addStretch(1)
        top.addWidget(self._button(FIF.DOCUMENT, "svt_btn_file", self.open_file))
        self.scan_btn = self._button(FIF.SEARCH, "svt_scan", self.scan)
        top.addWidget(self.scan_btn)
        self.panel_btn = ToggleButton(FIF.SETTING, plain(t("tab_settings")), self)
        self.panel_btn.setChecked(bool(s.qt_saves_panel))
        self.panel_btn.toggled.connect(self._panel_toggled)
        top.addWidget(self.panel_btn)
        root.addLayout(top)
        self.about = self._caption("")
        root.addWidget(self.about)

        row = QHBoxLayout()
        row.setSpacing(8)
        self.tabs = SegmentedWidget(self)
        self.tabs.addItem(GAMES, plain(t("svt_show_all")), lambda: self.set_tab(GAMES))
        self.tabs.addItem(BACKUPS, plain(t("save_tab_backups")), lambda: self.set_tab(BACKUPS))
        self.tabs.setCurrentItem(GAMES)
        row.addWidget(self.tabs)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(name_of(t, "svt_search") + " …")
        self.search.textChanged.connect(lambda _x: self.render_rows())
        row.addWidget(self.search, 1)
        row.addWidget(ZoomBar(win, self))
        root.addLayout(row)

        self.games = ListTable((
            Column(t("save_col_name"), self._game_name),
            Column(t("save_col_appid"), lambda r: "–" if r.nonsteam else str(r.appid), 90, key=lambda r: r.appid,
                   right=True),
            Column(t("save_col_source"), self._source, 150),
            Column(t("save_col_files"), lambda r: num(t, r.files) if r.has_save else "", 76, key=lambda r: r.files,
                   right=True),
            Column(t("save_col_size"), lambda r: human_size(r.size) if r.has_save else "", 90,
                   key=lambda r: r.size, right=True),
            Column(t("save_col_modified"), lambda r: when(r.modified), 136, key=lambda r: r.modified),
            Column(t("svt_col_backups"), lambda r: f"{r.backups} · {when(r.last_backup)}" if r.backups else "", 160,
                   key=lambda r: r.last_backup)), lambda r: r.appid, t, self, search=False, multi=True)
        self.games.model.columns = tuple(self._grey(c) for c in self.games.model.columns)
        self.backups = ListTable((
            Column(t("save_col_name"), self._backup_name),
            Column(t("save_col_appid"), lambda b: "–" if ludusavi.is_own(b.appid) else str(b.appid), 90, key=lambda b: b.appid, right=True),
            Column(t("save_col_created"), lambda b: when(b.created), 140, key=lambda b: b.created),
            Column(t("save_col_tag"), self._tag, 150),
            Column(t("save_col_files"), lambda b: num(t, b.files), 76, key=lambda b: b.files, right=True),
            Column(t("save_col_size"), lambda b: human_size(b.size), 90, key=lambda b: b.size, right=True)),
            lambda b: str(b.path), t, self, search=False)
        self.games.activated.connect(lambda _r: self.act(self.win.settings.savetab_double))
        self.games.menu.connect(lambda r, pos: self.row_menu(r).exec(pos))
        self.backups.activated.connect(lambda _b: self.restore())
        root.addWidget(self.games, 1)
        root.addWidget(self.backups, 1)
        for made in (self.games, self.backups):
            win.sizes.add(made.room)

        self.bars = {GAMES: QWidget(self), BACKUPS: QWidget(self)}
        for tab, parts in {
            GAMES: ((FIF.EDIT, "sed_open_btn", lambda: self.act("edit")),
                    (FIF.GAME, "", self.cheats),
                    (FIF.SAVE, "svt_btn_backup", lambda: self.act("backup")),
                    (FIF.SAVE_COPY, "save_backup_all", self.back_up_all),
                    (FIF.FOLDER, "svt_btn_folder", lambda: self.act("folder")),
                    (FIF.VIEW, "lud_places_btn", lambda: self.act("places"))),
            BACKUPS: ((FIF.HISTORY, "save_restore_btn", self.restore),
                      (FIF.DOCUMENT, "save_import_btn", self.import_file),
                      (FIF.FOLDER, "save_open_dir", self.open_folder))}.items():
            lay = FlowLayout(self.bars[tab])        # a second line instead of squeezed texts
            lay.setContentsMargins(0, 0, 0, 0)
            lay.setHorizontalSpacing(8)
            lay.setVerticalSpacing(6)
            for i, (icon, key, fn) in enumerate(parts):
                lay.addWidget(self._button(icon, key, fn, primary=i == 0))
            root.addWidget(self.bars[tab])
        self.status = self._caption(t("svt_status_idle"))
        root.addWidget(self.status)

        outer.addLayout(root, 1)
        self.panel = SavesPanel(self, win)
        self.panel.setVisible(self.panel_btn.isChecked())
        self.room = RoomForList(self, self.panel, self.panel_btn)
        self.panel.shown.connect(self.render_rows)
        self.panel.searched.connect(lambda: self._changed.start())
        outer.addWidget(self.panel)
        self._changed = QTimer(self, singleShot=True, interval=RESCAN_MS)
        self._changed.timeout.connect(self._rescan)
        self.progress.connect(lambda done, total: self.status.setText(t("lud_searching", done=done, total=total)))
        win.live.library.connect(lambda _games: self.render_rows())
        win.live.ludusavi.connect(self._database_changed)
        win.live.save_guard.connect(self._guard_news)
        self.apply_look()
        self.set_tab(GAMES)

    # -- building blocks ---------------------------------------------------------------------------------
    def _button(self, icon, key: str, fn: Callable[[], Any], primary: bool = False) -> PushButton:
        text = name_of(self.t, key) if key else plain(game_cheats.menu_label(self.t.language))
        btn = (PrimaryPushButton if primary else PushButton)(icon, mnemonic_safe(text), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def _grey(self, column: Column) -> Column:
        return Column(column.title, column.text, column.width, column.key, column.right,
                      lambda r: GREY if self.found is not None and not r.has_save else "")

    def _game_name(self, row: save_browser.Row) -> str:
        note = "nst_tag" if row.nonsteam else "" if row.in_library else "svt_not_lib"
        return f"{row.name}  {self.t(note)}" if note else row.name

    def _source(self, row: save_browser.Row) -> str:
        if row.has_save:
            registry, places = getattr(row.save, "registry", ()), getattr(row.save, "locations", ())
            if registry and not places and row.source == "ludusavi":
                return self.t("lud_kind_registry")
            picked = {p for g in self.win.settings.savegame_own_games for p in g["paths"]} if row.nonsteam else set()
            by_hand = bool(places) and all(p.path in picked for p in places)
            text = self.t("lud_kind_dir" if by_hand else f"lud_source_{row.source}")
            return f"{text} + {self.t('lud_kind_registry')}" if registry else text
        return self.t("svt_none") if self.found is not None else ""

    def _backup_name(self, backup: savegames.Backup) -> str:
        return backup.name or self.tools.namer()(backup.appid)

    def _tag(self, backup: savegames.Backup) -> str:
        known = (savegames.TAG_MANUAL, savegames.TAG_AUTO, savegames.TAG_BEFORE_RESTORE)
        return self.t(f"save_tag_{backup.tag}") if backup.tag in known else backup.tag

    @property
    def table(self):
        return (self.games if self.tab == GAMES else self.backups).table

    def apply_look(self) -> None:
        self.games.apply_look(self.win.settings)
        self.backups.apply_look(self.win.settings)
        self.panel.apply_look()

    def _panel_toggled(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.win.set_option("qt_saves_panel", bool(on))

    def set_tab(self, tab: str) -> None:
        self.tab = tab
        self.tabs.setCurrentItem(tab)
        self.about.setText(self.t("svt_hint" if tab == GAMES else "save_hint"))
        self.games.setVisible(tab == GAMES)
        self.backups.setVisible(tab == BACKUPS)
        for name, bar in self.bars.items():
            bar.setVisible(name == tab)
        self.render_rows()

    # -- searching ------------------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.panel.sync()
        self.panel.show_database(self.win.live.engine.ludusavi_manifest())
        self.render_rows()
        if self.win.settings.savetab_autoscan and self.found is None:
            self.scan()

    def _database_changed(self, res: Any) -> None:
        self.panel.show_database(self.win.live.engine.ludusavi_manifest())
        if getattr(res, "changed", False):
            self._rescan()

    def _guard_news(self, _none: Any) -> None:
        """The program made a backup by itself: the list is as the desk has read it."""
        backups = self.win.live.engine.save_guard.backups
        if backups is self._guard_seen:
            return                      # only a game was started or ended
        self._guard_seen = backups
        if self.found is not None and not self.busy and list(backups) != self.found.backups:
            self.found.backups = list(backups)
            self.render_rows()

    def _rescan(self) -> None:
        if self.found is not None or self.busy:
            self.scan()

    def scan(self) -> None:
        """Look for the saves of the whole library in the background."""
        if self.busy:
            self._again = True
            return
        self.busy, self._again = True, False
        self.scan_btn.setEnabled(False)
        self.status.setText(self.t("save_loading"))
        in_background(self, lambda: self.tools.find(self._progress), self._scanned)

    def _progress(self, done: int, total: int) -> None:
        try:
            self.progress.emit(done, total)
        except RuntimeError:        # the window was closed meanwhile
            pass

    def _scanned(self, answer: Any) -> None:
        self.busy = False
        self.scan_btn.setEnabled(True)
        waiting, self._after = self._after, []
        if isinstance(answer, Exception):
            self.status.setText(str(answer))
            self.scanned.emit()
            return
        self.found = answer
        self.render_rows()
        self.panel.show_database(self.win.live.engine.ludusavi_manifest())
        self.scanned.emit()
        for job in waiting:
            job()
        if self._again:
            self.scan()

    def when_scanned(self, job: Callable[[], None]) -> None:
        """Run ``job`` once the saves are known; starts the search if nobody did yet."""
        if self.found is not None and not self.busy:
            job()
            return
        self._after.append(job)
        if not self.busy:
            self.scan()

    # -- rows ---------------------------------------------------------------------------------------------------
    def saves(self) -> list:
        return self.found.saves if self.found is not None else []

    def all_games(self) -> list:
        """The library and the games that are not from Steam."""
        return [*(self.win.live.engine.games or []), *(self.found.others if self.found is not None else [])]

    def render_rows(self) -> None:
        if not self.isVisible():
            return
        s, found, query = self.win.settings, self.found or Saves(), self.search.text()
        if self.tab == GAMES:
            rows = save_browser.build_rows(
                self.all_games(), found.saves, found.backups if s.savetab_backups else (), query=query,
                show=s.savetab_show if self.found is not None else save_browser.SHOW_ALL, extra=s.savetab_extra,
                sort=s.savetab_sort, names=self.tools.namer())
            self.games.show_columns(lambda i: i < 6 or s.savetab_backups)
            rows = hidden_games.shown(rows, s, hidden_games.FILES)
            self.games.set_rows(rows)
        else:
            rows = [b for b in hidden_games.shown(found.backups, s, hidden_games.FILES)
                    if save_browser.matches(save_browser.Row(b.appid, self._backup_name(b)), query)]
            self.backups.set_rows(rows)
        if self.busy:
            return
        if self.found is None:
            self.status.setText(self.t("svt_status_idle"))
        elif self.tab == GAMES:
            shown, with_save, size = save_browser.summary(rows)
            self.status.setText(self.t("svt_summary", n=num(self.t, shown), w=num(self.t, with_save),
                                       size=human_size(size)))
        else:
            self.status.setText(self.t("save_summary", n=num(self.t, len(found.saves)), b=num(self.t, len(found.backups)),
                                       size=human_size(sum(x.size for x in found.saves))))

    def row_menu(self, row: save_browser.Row) -> RoundMenu:
        menu = RoundMenu(parent=self)

        def add(icon, text: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(text), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)

        for icon, key, name in ((FIF.EDIT, "sed_open_btn", "edit"), (FIF.SAVE, "svt_btn_backup", "backup"),
                                (FIF.FOLDER, "svt_btn_folder", "folder"), (FIF.VIEW, "lud_places_btn", "places")):
            add(icon, name_of(self.t, key), lambda n=name: self.act(n, row))
        if row.nonsteam:
            add(FIF.FOLDER_ADD, name_of(self.t, "nst_places_btn"), lambda: self.set_places(row))
        else:
            add(FIF.GAME, plain(game_cheats.menu_label(self.t.language)), lambda: self.cheats(row))
        return menu

    # -- one game ---------------------------------------------------------------------------------------------------
    def focus(self, appid: int, edit: bool = False) -> None:
        """Show one game, e.g. from the menu of the overview; ``edit`` opens its save at once."""
        self.set_tab(GAMES)
        self.search.setText(self._row(appid).name if ludusavi.is_own(appid) else str(appid))
        if edit:
            self.when_scanned(lambda: self.act("edit", self._row(appid)))

    def _row(self, appid: int) -> save_browser.Row:
        rows = save_browser.build_rows(self.all_games(), self.saves(), names=self.tools.namer())
        return next((r for r in rows if r.appid == appid), None) or save_browser.Row(appid, self.tools.namer()(appid))

    def _picked(self) -> list[save_browser.Row]:
        rows = self.games.selected()
        if not rows and len(self.games.model.rows()) == 1:
            rows = self.games.model.rows()          # the only hit of a search needs no click
        return list(rows)

    def act(self, action: str, row: Optional[save_browser.Row] = None) -> None:
        """edit | backup | folder | places"""
        rows = [row] if row is not None else self._picked()
        if not rows:
            self.status.setText(self.t("save_pick_first"))
        elif self.found is None:
            appids = [r.appid for r in rows]
            self.when_scanned(lambda: self._act(action, [self._row(a) for a in appids]))
        else:
            self._act(action, rows)

    def _act(self, action: str, rows: list[save_browser.Row]) -> None:
        t = self.t
        if action == "backup":
            wanted = {r.appid for r in rows}
            saves = [s for s in self.saves() if s.appid in wanted]     # every account that has saves of the game
            if saves:
                self.back_up(saves)
                return
        save, name = rows[0].save, rows[0].name
        if save is None:
            self.status.setText(t("sed_no_save_for_game", name=name))
        elif action == "edit":
            self.edit(save)
        elif action == "places":
            PlacesDialog(self.win, save).exec()
        elif action == "folder":
            folder = folder_of(save)
            if folder is None:
                self.status.setText(t("svt_no_folder", name=name))
            else:
                open_path(folder)

    def set_places(self, row: save_browser.Row) -> None:
        """Say where a game that is not from Steam saves."""
        game = next((g for g in (self.found.others if self.found is not None else []) if g.appid == row.appid), None)
        if edit_game(self.win, row.name, game.folders[0] if game is not None and game.folders else ""):
            self._changed.start(0)

    def edit(self, save: savegames.SaveSet) -> None:
        """The plain view for games it knows, otherwise the editor for every file."""
        if self.win.settings.cheats_prefer and (game_cheats.Definitions.load().game(save.appid) or {}).get("fields"):
            self.win.open_cheats(save.appid)
        else:
            SaveEditorDialog(self.win, save).exec()

    def cheats(self, row: Optional[save_browser.Row] = None) -> None:
        rows = [row] if row is not None else self._picked()
        self.win.open_cheats(rows[0].appid if rows else 0)

    def open_file(self) -> None:
        path, _kind = QFileDialog.getOpenFileName(self.win, name_of(self.t, "svt_btn_file"))
        if path:
            SaveEditorDialog(self.win, None, Path(path)).exec()

    # -- backups -------------------------------------------------------------------------------------------------------
    def _work(self, work: Callable[[], Any], done: Callable[[Any], None]) -> None:
        """Something with files on a helper thread; the list of backups is read again afterwards."""
        if self.busy:
            return
        self.busy = True
        self.scan_btn.setEnabled(False)
        self.status.setText(self.t("save_loading"))

        def finish(answer: Any) -> None:
            self.busy = False
            self.scan_btn.setEnabled(True)
            if isinstance(answer, Exception):
                self.status.setText(str(answer))
                tell(self.win, str(answer), error=True)
                return
            value, backups = answer
            if self.found is not None:
                self.found.backups = backups
            self.render_rows()
            done(value)
            desk = self.win.live.engine.save_guard
            if desk.view.loaded:
                self.win.live.post(desk.wake)       # the phone shows the same list

        in_background(self, lambda: (work(), savegames.list_backups(self.tools.folder())), finish)

    def back_up_all(self) -> None:
        self.when_scanned(lambda: self.back_up(self.saves()))

    def back_up(self, saves: list) -> None:
        def done(run) -> None:
            text = self.t("save_backed_up", n=num(self.t, run.done), size=human_size(run.size))
            self.status.setText("\n".join([text, *run.problems[:3]]))
            tell(self.win, text if run.done or not run.problems else run.problems[0], error=bool(run.problems))

        self.win.flush()
        self._work(lambda: self.tools.back_up(saves), done)

    def restore(self, backup: Optional[savegames.Backup] = None) -> None:
        t, chosen = self.t, self.backups.selected()
        backup = backup or (chosen[0] if chosen else None)
        if backup is None:
            self.status.setText(t("save_pick_first"))
            return
        title = plain(t("save_title"))
        saves = self.saves()

        def ask_first(answer: Any) -> None:
            self.render_rows()              # the line below the list again
            if isinstance(answer, Exception):       # e.g. no Steam folder
                tell(self.win, str(answer), error=True)
                return
            account, keys = answer
            if not account and backup.has_remote:
                tell(self.win, t("save_no_target"), error=True, title=title)
                return
            text = t("save_confirm_restore", name=self._backup_name(backup), date=when(backup.created))
            if keys:
                more = [f"… (+{len(keys) - 6})"] if len(keys) > 6 else []
                text += "\n\n" + "\n".join([t("reg_confirm"), *keys[:6], *more])
                if self.win.settings.savegame_registry_mode == reg_saves.MODE_EXACT:
                    text += "\n" + t("reg_confirm_exact")
            if not ask(self.win, text, title):
                return
            if steam_is_running() and not ask(self.win, t("save_steam_running"), title):
                return
            self.win.flush()
            self._work(lambda: self.tools.restore(backup, account), done)

        def done(answer: tuple[bool, str]) -> None:
            ok, text = answer
            tell(self.win, text, error=not ok, title=title)
            self._changed.start(0)

        def look() -> tuple[int, list[str]]:
            account = self.tools.target_account(backup, saves)
            return account, self.tools.registry_keys(backup, account)

        self.status.setText(t("save_loading"))
        in_background(self, look, ask_first)

    def import_file(self) -> None:
        path, _kind = QFileDialog.getOpenFileName(self.win, name_of(self.t, "save_import_btn"), "", "ZIP (*.zip)")
        if not path:
            return
        backup = savegames.read_backup(Path(path))
        if backup is None or backup.appid <= 0:
            tell(self.win, self.t("save_bad_file"), error=True, title=plain(self.t("save_title")))
            return
        self.restore(backup)

    def open_folder(self) -> None:
        try:
            self.tools.make_folder(EDITOR_FOLDER)       # with the folder around it
            open_path(self.tools.folder())
        except OSError as exc:
            tell(self.win, str(exc), error=True)
