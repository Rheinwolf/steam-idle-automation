"""Cheat menu: values in plain words, ready-made cheats, the game's own codes, and mods.

All rules are in :mod:`steam_idle.game_cheats` and :mod:`steam_idle.game_mods`; only offline games are changed.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from pathlib import Path
from typing import Any, Callable, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QApplication, QFileDialog, QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, FlowLayout, LineEdit,
                                PrimaryPushButton, PushButton, ScrollArea, SearchLineEdit, SimpleCardWidget,
                                StrongBodyLabel, SubtitleLabel, ToggleButton)

from .. import game_cheats as gc, game_mods, play_detect, save_editor as se
from ..library import find_steam_folder
from ..save_tools import SaveTools, install_folder
from .common import apply_scrolling, ask, guard_wheel, in_background, mnemonic_safe, plain
from .save_editor_dialog import SaveEditorDialog
from .side_panel import SidePanel
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog

BASIC = ("cheats_confirm", "cheats_clamp")
ADVANCED = ("cheats_prefer", "cheats_verify", "cheats_check_running", "cheats_group_digits", "cheats_mod_updates")
OFFERS = {"locked": "🔒", "values": "💾", "cheats": "🎮"}


class CheatPanel(SidePanel):
    OPEN_KEY = "qt_cheats_open"
    WIDTH = 280
    changed = Signal(str)

    def __init__(self, page: "CheatDialog", win) -> None:
        super().__init__(page, win)
        self.t = page.tx
        fold = self._fold("basic", plain(win.t("tab_settings")))
        for key in BASIC:
            self._check(fold, key, key.replace("cheats_", "opt_"))
        fold = self._fold("more", page.tx("advanced"))
        for key in ADVANCED:
            self._check(fold, key, "opt_mods" if key == "cheats_mod_updates" else key.replace("cheats_", "opt_"))
        self._line(fold, "cheats_own_file", "opt_own_file")
        self._button(fold, "choose", self.pick_file, FIF.DOCUMENT)
        self.lay.addStretch(1)
        self.sync()

    def change(self, key: str, value: Any) -> None:
        before = self.value(key)
        super().change(key, value)
        if before != value:
            self.changed.emit(key)

    def pick_file(self) -> None:
        path, _kind = QFileDialog.getOpenFileName(self.win, self.t("opt_own_file"), "", "JSON (*.json)")
        if path:
            self.change("cheats_own_file", path)


class CheatDialog(ToolDialog):
    def __init__(self, win, appid: int = 0) -> None:
        self.lang = win.t.language
        self.opts = gc.options_from(win.settings)
        self.defs = gc.Definitions.load(own=self.opts["cheats_own_file"])
        super().__init__(win, plain(self.tx("title")), width=1500, height=1000)
        self.saves = win.saves                  # the savegame page knows what is on this PC
        self.tools = SaveTools(win.live.engine)
        self.game: Optional[dict] = None
        self.appid = 0
        self.lock = ""
        self.doc: Optional[gc.PlainDocument] = None
        self.open_error = ""
        self.slots: list[gc.Slot] = []
        self.folders: dict[int, Optional[Path]] = {}
        self.releases: dict[str, game_mods.ModRelease] = {}
        self.fields: dict[str, LineEdit] = {}
        self.mods: dict[str, dict] = {}
        self.busy = False
        self._quiet = False

        self.viewLayout.addWidget(self._caption(self.tx("intro")))
        left = QVBoxLayout()
        self.query = SearchLineEdit(self)
        self.query.setPlaceholderText(plain(self.t("svt_search")).rstrip(" :") + " …")
        self.query.textChanged.connect(lambda _x: self._fill_games())
        left.addWidget(self.query)
        self.only = CheckBox(self.tx("only_library"), self)
        self.only.setChecked(self.opts["cheats_only_library"])
        self.only.toggled.connect(lambda on: (win.set_option("cheats_only_library", bool(on)), self._fill_games()))
        left.addWidget(self.only)
        self.games = ListTable((Column("", lambda r: f"{OFFERS[r.offers]}  {r.game['name']}"
                                       + ("  ✓" if r.in_library or r.has_save else "")),),
                               lambda r: r.game["id"], self.t, self, search=False)
        self.games.table.horizontalHeader().hide()
        self.games.setFixedWidth(270)
        self.games.table.selectionModel().selectionChanged.connect(lambda *_a: self._picked())
        left.addWidget(self.games, 1)
        left.addWidget(self._button(FIF.CHAT, "suggest", lambda: webbrowser.open(gc.SUGGEST_URL)))

        self.area = ScrollArea(self)
        self.area.setWidgetResizable(True)
        self.area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area.setStyleSheet("QScrollArea{border:none;background:transparent}")
        apply_scrolling(self.s, self.area.scrollDelagate, self.area)
        self.panel = CheatPanel(self, win)
        self.panel.setVisible(bool(self.s.qt_cheats_panel))
        self.panel.changed.connect(self._option)
        row = QHBoxLayout()
        row.setSpacing(12)
        row.addLayout(left)
        row.addWidget(self.area, 1)
        row.addWidget(self.panel)
        self.viewLayout.addLayout(row, 1)
        self.viewLayout.addWidget(self.status)
        self.games.apply_look(self.s)

        self.save_btn = self._bottom("save", self.save, primary=True)
        self.undo_btn = self._bottom("undo", self.undo)
        self.more_btn = ToggleButton(FIF.SETTING, self.tx("advanced"), self.buttonGroup)
        self.more_btn.setChecked(bool(self.s.qt_cheats_panel))
        self.more_btn.toggled.connect(self._show_panel)
        self.buttonLayout.insertWidget(self.buttonLayout.indexOf(self.cancelButton), self.more_btn, 1)

        self._fill_games()
        self._show()
        self.saves.scanned.connect(self._scanned)
        if self.saves.found is None:
            self.saves.scan()
            self.status.setText(self.tx("scanning"))
        elif self.defs.errors:
            self.status.setText(self.tx("own_errors", error=" · ".join(self.defs.errors)))
        if appid:
            self.select(appid)

    # -- building blocks ---------------------------------------------------------------------------------------
    def tx(self, key: str, **args: Any) -> str:
        return self.defs.text(key, self.lang, **args)

    def num(self, value: float | int) -> str:
        return gc.format_number(value, self.lang, self.opts["cheats_group_digits"])

    def _caption(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        return label

    def _button(self, icon, key: str, fn: Callable[[], Any], primary: bool = False, text: str = "") -> PushButton:
        btn = (PrimaryPushButton if primary else PushButton)(icon, mnemonic_safe(plain(text or self.tx(key))), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _bottom(self, key: str, fn: Callable[[], Any], primary: bool = False) -> PushButton:
        btn = self._button(FIF.SAVE if primary else FIF.HISTORY, key, fn, primary)
        self.buttonLayout.insertWidget(self.buttonLayout.indexOf(self.cancelButton), btn, 1)
        return btn

    def _show_panel(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.win.set_option("qt_cheats_panel", bool(on))

    def _option(self, key: str) -> None:
        self.opts = gc.options_from(self.s)
        if self.doc is not None:
            self.doc.opts = self.opts
        if key == "cheats_own_file":
            self.defs = gc.Definitions.load(own=self.opts["cheats_own_file"])
            self._fill_games()
            self.status.setText(self.tx("own_errors", error=" · ".join(self.defs.errors)) if self.defs.errors else "")
        elif key == "cheats_group_digits" and self.game is not None:
            self._show()
        else:
            self._refresh_values()

    # -- games ----------------------------------------------------------------------------------------------------
    def _scanned(self) -> None:
        if self.closed:
            return
        self.status.setText("")
        self._fill_games()
        if self.game is not None and self.doc is None:
            self._load_slots()
            self._show()

    def _fill_games(self) -> None:
        library = {g.appid for g in self.win.live.engine.games or []}
        self.games.set_rows(gc.menu_rows(self.defs, library, self.saves.saves(), query=self.query.text(),
                                         only_library=self.only.isChecked()))
        self._mark()

    def _mark(self) -> None:
        """Mark the shown game in the list without opening it again."""
        at = next((i for i, r in enumerate(self.games.model.rows())
                   if self.game is not None and r.game["id"] == self.game["id"]), -1)
        self._quiet = True
        if at >= 0:
            self.games.table.selectRow(at)
        else:
            self.games.table.clearSelection()
        self._quiet = False

    def _picked(self) -> None:
        rows = self.games.selected()
        if self._quiet or not rows or self.game is not None and rows[0].game["id"] == self.game["id"]:
            return
        if self._may_leave():
            self._open_game(rows[0].game, rows[0].appid)
        self._mark()

    def select(self, appid: int) -> bool:
        game = self.defs.game(appid)
        if game is not None:
            self._open_game(game, appid)
            self._mark()
        return game is not None

    def _open_game(self, game: dict, appid: int) -> None:
        self.game, self.appid, self.doc = game, appid, None
        self.lock = self.defs.lock_reason(appid)
        self.status.setText("")
        self._load_slots()
        self._show()
        self._look_up_folder()

    def _look_up_folder(self) -> None:
        """Install folder (anti-cheat check, mods) and the newest mod versions, in the background."""
        game, appid, known = self.game, self.appid, set(self.releases)
        mods = [m for m in game.get("mods", []) if not game_mods.check_mod(m)]
        ask_github = self.opts["cheats_mod_updates"]

        def work() -> tuple:
            folder = install_folder(find_steam_folder(self.s.steam_path), appid)
            found = {}
            for mod in mods if ask_github else ():
                if mod["id"] not in known:
                    with contextlib.suppress(OSError, ValueError):
                        found[mod["id"]] = game_mods.latest(mod, self.s)
            return folder, self.defs.lock_reason(appid, folder), found

        def done(answer: Any) -> None:
            folder, lock, found = (None, "", {}) if isinstance(answer, Exception) else answer
            self.folders[appid] = folder
            self.releases.update(found)
            if self.game is not game or self.closed:
                return
            if lock and lock != self.lock:
                self.lock, self.doc = lock, None
                self._show()
            self._refresh_mods()

        in_background(self, work, done)

    # -- one game ---------------------------------------------------------------------------------------------------
    def _show(self) -> None:
        old = self.area.takeWidget()
        if old is not None:
            old.deleteLater()       # one of its buttons may be the one that was just pressed
        self.fields, self.mods, game = {}, {}, self.game
        body = QWidget(self.area)
        body.setObjectName("cheatBody")
        body.setStyleSheet("#cheatBody{background:transparent}")
        self.lay = QVBoxLayout(body)
        self.lay.setContentsMargins(0, 0, 14, 8)
        self.lay.setSpacing(10)
        if game is None:
            self.lay.addWidget(self._caption(self.tx("pick")))
        else:
            self.lay.addWidget(SubtitleLabel(game["name"], body))
            if self.lock:
                self.lay.addWidget(self._caption("🔒 " + self.tx("locked_" + self.lock)))
            else:
                self._show_game(game)
        self.lay.addStretch(1)
        self.area.setWidget(body)
        self._buttons()

    def _show_game(self, game: dict) -> None:
        for mod in game.get("mods", []):
            if not game_mods.check_mod(mod):
                self._mod_card(mod)
        if game.get("fields"):
            self._values_card()
        if game.get("import"):
            self._import_card()
        if game.get("codes"):
            self._codes_card()
        for note in game.get("notes", []):
            self.lay.addWidget(self._caption(plain(self.tx(note))))
        for url in game.get("links", []):
            self.lay.addWidget(self._button(FIF.GLOBE, "", lambda u=url: webbrowser.open(u), text=url.split("/")[2]), 0,
                               Qt.AlignmentFlag.AlignLeft)

    def _card(self, title: str) -> QVBoxLayout:
        card = SimpleCardWidget(self)
        lay = QVBoxLayout(card)
        lay.setContentsMargins(16, 12, 16, 14)
        lay.setSpacing(8)
        lay.addWidget(StrongBodyLabel(plain(title), card))
        self.lay.addWidget(card)
        return lay

    @staticmethod
    def _row(lay: QVBoxLayout, *widgets: QWidget) -> None:
        row = QHBoxLayout()
        row.setSpacing(8)
        for w in widgets:
            row.addWidget(w)
        row.addStretch(1)
        lay.addLayout(row)

    def _buttons(self) -> None:
        can = self.doc is not None and not self.lock and not self.busy
        self.save_btn.setEnabled(can and self.doc.dirty)
        self.undo_btn.setEnabled(can)

    # -- values ---------------------------------------------------------------------------------------------------------
    def _save_set(self) -> Any:
        return next((s for s in self.saves.saves() if s.appid in self.game["appids"]), None)

    def _load_slots(self) -> None:
        self.open_error = ""
        self.slots = gc.slots(self._save_set(), self.game) if self.game.get("fields") and not self.lock else []
        if self.slots:
            self._open_path(self.slots[0].path)

    def _open_path(self, path: Path) -> bool:
        try:
            self.doc = gc.open_plain(path, self.game, se.options_from(self.s), self.opts)
            return True
        except (OSError, se.EditorError) as exc:
            self.doc = None
            self.open_error = self.tx("open_failed", error=exc)
            self.status.setText(self.open_error)
            return False

    def _values_card(self) -> None:
        lay = self._card(self.tx("values"))
        self.slot = ComboBox(self)
        self.slot.addItems([s.label + (time.strftime("  (%d.%m.%Y %H:%M)", time.localtime(s.modified))
                                       if s.modified else "") for s in self.slots])
        self.slot.setMinimumWidth(240)
        self.slot.setAccessibleName(self.tx("slot"))
        guard_wheel(self.slot)
        self._row(lay, BodyLabel(self.tx("slot"), self), self.slot)
        self._row(lay, self._button(FIF.SYNC, "reload", self.reload), self._button(FIF.DOCUMENT, "choose", self.choose_file),
                  self._button(FIF.EDIT, "expert", self.expert))
        if self.doc is None:
            lay.addWidget(self._caption(self.tx("scanning") if self.saves.busy else self.open_error or self.tx("no_saves")))
            return
        self.slot.setCurrentIndex(next((i for i, s in enumerate(self.slots) if s.path == self.doc.path), 0))
        self.slot.currentIndexChanged.connect(self._slot_chosen)
        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(6)
        grid.setColumnStretch(2, 1)
        digits = self.opts["cheats_group_digits"]
        for r, (fid, f) in enumerate(self.doc.fields.items()):
            box = self.fields[fid] = LineEdit(self)
            box.setText(self.num(self.doc.value(fid)))
            box.setAlignment(Qt.AlignmentFlag.AlignRight)
            box.setFixedWidth(170)
            box.setAccessibleName(self.tx(f["label"]))
            box.editingFinished.connect(lambda k=fid: self._typed(k))
            grid.addWidget(BodyLabel(self.tx(f["label"]), self), r, 0)
            grid.addWidget(box, r, 1)
            quick = QWidget(self)
            flow = QHBoxLayout(quick)
            flow.setContentsMargins(0, 0, 0, 0)
            flow.setSpacing(4)
            for q in f.get("quick", []):
                btn = PushButton(mnemonic_safe(gc.quick_label(q, self.tx, self.lang, digits)), quick)
                btn.clicked.connect(lambda _c=False, k=fid, q=q: self._quick(k, q))
                flow.addWidget(btn)
            flow.addStretch(1)
            grid.addWidget(quick, r, 2)
        lay.addLayout(grid)
        cheats = self.doc.cheats()
        if cheats:
            lay.addWidget(BodyLabel(self.tx("ready"), self))
            holder = QWidget(self)
            flow = FlowLayout(holder)
            flow.setContentsMargins(0, 0, 0, 0)
            for cheat in cheats:
                flow.addWidget(self._button(FIF.HEART, "", lambda c=cheat: self._cheat(c),
                                            text=self.defs.item_text(cheat, "label", self.lang, digits)))
            lay.addWidget(holder)

    def _may_leave(self) -> bool:
        return self.doc is None or not self.doc.dirty or ask(self.win, self.tx("discard"), plain(self.tx("title")))

    def _slot_chosen(self, i: int) -> None:
        if 0 <= i < len(self.slots) and self._may_leave():
            self._open_path(self.slots[i].path)
        self._show()

    def reload(self) -> None:
        if not self._may_leave():
            return
        self.status.setText("")
        if self.doc is not None:
            self._open_path(self.doc.path)
        else:
            self._load_slots()
        self._show()

    def choose_file(self) -> None:
        if not self._may_leave():
            return
        path, _kind = QFileDialog.getOpenFileName(self.win, self.tx("slot"))
        if path and self._open_path(Path(path)) and all(s.path != self.doc.path for s in self.slots):
            self.slots.insert(0, gc.Slot(self.doc.path, gc.slot_label(self.game, self.doc.path)))
        self._show()

    def expert(self) -> None:
        """The editor for every value of every file."""
        if not self._may_leave():
            return
        save, path = self._save_set(), self.doc.path if self.doc is not None else None
        SaveEditorDialog(self.win, save, None if save else path).exec()
        if path is not None:
            self._open_path(path)       # it may have been changed there
            self._show()

    def _refresh_values(self) -> None:
        if self.doc is not None:
            for fid, box in self.fields.items():
                box.setText(self.num(self.doc.value(fid)))
            n = len(self.doc.changes)
            self.status.setText(self.tx("unsaved", n=n) if n else "")
        self._buttons()

    def _typed(self, fid: str) -> bool:
        """Take over a typed number. False when it is none, or too big."""
        if self.doc is None or fid not in self.fields:
            return True
        text = self.fields[fid].text()
        if text == self.num(self.doc.value(fid)):
            return True
        low, high = self.doc.limits(fid)
        try:
            self.doc.set_value(fid, gc.parse_number(text, self.doc.fields[fid].get("kind", "int")))
        except (ValueError, se.EditorError):
            self._refresh_values()
            self.status.setText(self.tx("bad_value", min=self.num(low), max=self.num(high)))
            return False
        self._refresh_values()
        return True

    def _quick(self, fid: str, q: dict) -> None:
        self.doc.change(fid, q["op"], q.get("value", 0))
        self._refresh_values()

    def _cheat(self, cheat: dict) -> None:
        self.doc.apply(cheat)
        self._refresh_values()

    # -- writing ------------------------------------------------------------------------------------------------------------
    def _running(self) -> bool:
        """Is the game being played? Then it would overwrite the file, and nothing may be written."""
        if not self.opts["cheats_check_running"]:
            return False
        try:
            ours = set(self.win.live.engine.slot_pool.active_appids())
            running = bool((play_detect.running_appids() - ours) & set(self.game["appids"]))
        except Exception:  # noqa: BLE001 - no answer from Steam: nothing to refuse
            return False
        if running:
            self.status.setText(self.tx("running"))
        return running

    def save(self) -> bool:
        if not all([self._typed(fid) for fid in list(self.fields)]):
            return False
        doc = self.doc
        if doc is None or not doc.dirty or self._running():
            return False
        if self.opts["cheats_confirm"] and not ask(self.win, self.tx("confirm") + "\n\n" + gc.describe_changes(
                doc, self.defs, self.lang, self.opts["cheats_group_digits"]), plain(self.tx("title"))):
            return False
        try:
            made = doc.save(self.tools.editor_folder(), appid=self.appid)
        except se.ChangedOnDisk:
            self.status.setText(self.tx("changed_on_disk"))
            return False
        except (OSError, se.EditorError) as exc:
            self.status.setText(self.tx("verify_failed") if str(exc) == "verify" else self.tx("failed", error=exc))
            return False
        self._refresh_values()
        self.status.setText(self.tx("saved") + " " + self.tx("cloud_hint"))
        self.win.live.engine.log(f"{self.game['name']}: {self.tx('saved')} {made or ''}".rstrip())
        return True

    def _undo_file(self, path: Path) -> bool:
        try:
            done = se.restore_last(self.tools.editor_folder(), path, self.appid)
        except (OSError, se.EditorError) as exc:
            self.status.setText(self.tx("failed", error=exc))
            return False
        self.status.setText(self.tx("undone" if done is not None else "no_backup"))
        return done is not None

    def undo(self) -> None:
        if self.doc is not None and not self._running() and self._undo_file(self.doc.path):
            self._open_path(self.doc.path)
            self._show()

    # -- finished saves from a file -------------------------------------------------------------------------------------------
    def _import_card(self) -> None:
        lay = self._card(self.tx("slot"))
        targets = gc.slots(self._save_set(), self.game, key="import")
        if not targets:
            lay.addWidget(self._caption(self.tx("scanning") if self.saves.busy else self.tx("no_saves")))
            return
        box = ComboBox(self)
        box.addItems([s.label for s in targets])
        box.setMinimumWidth(260)
        guard_wheel(box)
        self._row(lay, box, self._button(FIF.DOWNLOAD, "import", lambda: self.import_file(targets[box.currentIndex()].path)),
                  self._button(FIF.HISTORY, "undo", lambda: self._undo_file(targets[box.currentIndex()].path)))

    def import_file(self, target: Path) -> None:
        if self._running():
            return
        path, _kind = QFileDialog.getOpenFileName(self.win, self.tx("import"))
        if not path or not ask(self.win, self.tx("import_confirm", file=target.name), plain(self.tx("title"))):
            return
        try:
            gc.import_file(Path(path), target, backup_root=self.tools.editor_folder(), appid=self.appid,
                           keep=se.options_from(self.s).backup_keep)
        except (OSError, se.EditorError) as exc:
            self.status.setText(self.tx("failed", error=exc))
            return
        self.status.setText(self.tx("import_done") + " " + self.tx("cloud_hint"))

    # -- the game's own cheats ---------------------------------------------------------------------------------------------------
    def _codes_card(self) -> None:
        lay, digits, codes = self._card(self.tx("own")), self.opts["cheats_group_digits"], self.game["codes"]

        def text(key: str) -> Callable[[dict], str]:
            return lambda c: self.defs.item_text(c, key, self.lang, digits)

        table = self.codes = ListTable((
            Column(self.tx("col_code"), lambda c: c["code"], 190), Column(self.tx("col_effect"), text("effect")),
            Column(self.tx("col_where"), text("where"), 250)), lambda c: c["code"], self.t, self, search=False)
        table.apply_look(self.s)
        table.set_rows(codes)
        row = table.table.verticalHeader().defaultSectionSize()
        table.setFixedHeight(row * min(12, len(codes)) + 46)
        lay.addWidget(table)
        detail = self._caption("")
        lay.addWidget(detail)

        def show() -> None:
            c = next(iter(table.selected()), None)
            detail.setText(f"{c['code']}  →  {text('effect')(c)}\n{text('where')(c)}" if c else "")

        def copy(c: Optional[dict] = None) -> None:
            c = c or next(iter(table.selected()), None)
            if c:
                QApplication.clipboard().setText(c["code"])
                self.status.setText(self.tx("copied", code=c["code"]))

        table.table.selectionModel().selectionChanged.connect(lambda *_a: show())
        table.activated.connect(copy)
        table.table.selectRow(0)
        self._row(lay, self._button(FIF.COPY, "copy", copy))

    # -- mods from their own GitHub repository -------------------------------------------------------------------------------------
    def _mod_card(self, mod: dict) -> None:
        lay = self._card(f"{plain(self.tx('m_mod'))}: {mod['name']}")
        lay.addWidget(self._caption(self.tx(mod["about"])))
        text = BodyLabel(self.tx("m_working"), self)
        text.setWordWrap(True)
        lay.addWidget(text)
        go = self._button(FIF.DOWNLOAD, "m_install", lambda: self._run_mod(mod), primary=True)
        remove = self._button(FIF.DELETE, "m_remove", lambda: self._run_mod(mod, remove=True))
        self._row(lay, go, remove, self._button(FIF.GITHUB, "m_page", lambda: webbrowser.open(game_mods.page_url(mod))))
        self.mods[mod["id"]] = {"mod": mod, "text": text, "go": go, "remove": remove}
        self._refresh_mods()

    def _refresh_mods(self) -> None:
        for mod_id, w in self.mods.items():
            if self.busy or self.appid not in self.folders:
                w["text"].setText(self.tx("m_working"))
                w["go"].setEnabled(False)
                w["remove"].setEnabled(False)
                continue
            folder = game_mods.game_folder(w["mod"], self.folders[self.appid])
            now, release = game_mods.installed_version(w["mod"], folder), self.releases.get(mod_id)
            bits = [self.tx("m_installed", v=now) if now else self.tx("m_not_installed" if folder else "m_no_game")]
            if release is not None:
                bits.append(self.tx("m_latest", v=release.version))
            newer = release is not None and game_mods.has_update(now, release.version)
            w["text"].setText(" · ".join(bits))
            w["go"].setText(plain(self.tx("m_update" if now else "m_install")))
            w["go"].setEnabled(bool(folder and (not now or newer or release is None)))
            w["remove"].setEnabled(bool(now))

    def _run_mod(self, mod: dict, remove: bool = False) -> None:
        if self.busy or self._running():
            return
        folder = game_mods.game_folder(mod, self.folders.get(self.appid))
        release = self.releases.get(mod["id"])
        text = self.tx("m_remove_confirm", name=mod["name"]) if remove else \
            self.tx("m_confirm", name=mod["name"], v=release.version if release else "", repo=mod["repo"])
        if folder is None or not ask(self.win, text, plain(self.tx("title"))):
            return
        self.busy = True
        self._refresh_mods()
        self._buttons()

        def work() -> game_mods.ModRelease:
            chosen = game_mods.fetch_latest(mod)       # not the kept one: its checksum guards the file
            game_mods.run_setup(mod, chosen, folder, remove=remove)
            return chosen

        def done(answer: Any) -> None:
            if isinstance(answer, game_mods.ModError):
                text = self.tx({"windows": "m_windows", "no_game": "m_no_game"}.get(answer.code, "failed"), error=answer)
            elif isinstance(answer, Exception):
                text = self.tx("failed", error=answer)
            else:
                self.releases[mod["id"]] = answer
                text = self.tx("m_removed") if remove else self.tx("m_done", key=mod["key"])
            self.busy = False
            self.win.live.engine.log(f"{mod['name']}: {text}")
            self._refresh_mods()
            self._buttons()
            self.status.setText(text)

        in_background(self, work, done)

    def reject(self) -> None:
        if not self.busy and self._may_leave():
            super().reject()
