"""Savegame editor for every file of a game: values of known formats, bytes of all others."""
from __future__ import annotations

import contextlib
import io
import sqlite3
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFileDialog, QHBoxLayout, QSplitter, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, MessageBoxBase,
                                PlainTextEdit, PushButton, SearchLineEdit, SubtitleLabel, ToggleButton)

from .. import game_cheats, save_editor as se, savegames
from ..engine_catalog import num
from ..library import find_steam_folder
from ..save_tools import EDITOR_FOLDER, SaveTools, install_folder
from ..storage import human_size
from .common import NameDialog, ask, guard_wheel, mnemonic_safe, open_path, plain, tell
from .side_panel import SidePanel, name_of
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREY, RED, ToolDialog

HEX_ROWS = 20_000           # rows of the hex view; the search always looks through the whole file
FILE_OPTIONS = {"registry", "list_all", "format_map"}       # another list of files
TEXT_KINDS = ("utf8", "utf16", "hex")


@dataclass(frozen=True)
class Item:
    """A line in the list of files."""
    place: str = field(compare=False)
    name: str = field(compare=False)
    fmt: str = field(compare=False)
    size: int = field(compare=False)
    target: Any             # Path, or the name of a registry key

    @property
    def registry(self) -> bool:
        return self.fmt == "registry"


class EditorPanel(SidePanel):
    OPEN_KEY = "qt_editor_open"
    WIDTH = 290
    changed = Signal(str)           # option without "save_editor_"

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page, win)
        fold = self._fold("search", name_of(self.t, "sed_find_btn"))
        self._checks(fold, "case", "regex", "keys", "values", "whole")
        self._pick(fold, "endian", se.ENDIANS)
        fold = self._fold("safety", name_of(self.t, "save_tab_backups"))
        self._checks(fold, "backup", "confirm", "keep_types", "check_changed", "full_backup")
        self._number(fold, "save_editor_backup_keep", "sed_opt_backup_keep", 999)
        fold = self._fold("more", name_of(self.t, "lud_advanced"))
        self._checks(fold, "decompress", "hex_fallback", "registry", "list_all")
        self._number(fold, "save_editor_max_mb", "sed_opt_max_mb", 4096, 8, 1)
        self._number(fold, "save_editor_sqlite_rows", "sed_opt_sqlite_rows", 1_000_000, 1000, 10)
        self._number(fold, "save_editor_hex_width", "sed_opt_hex_width", 64, 4, 4)
        self._pick(fold, "json_indent", se.INDENTS)
        self._pick(fold, "encoding", se.ENCODINGS)
        self._line(fold, "save_editor_format_map", "sed_opt_format_map")
        self._label(fold, self.t("sed_adv_hint"))
        self.lay.addStretch(1)
        self.sync()

    def _checks(self, fold, *names: str) -> None:
        for name in names:
            self._check(fold, f"save_editor_{name}", f"sed_opt_{name}")

    def _pick(self, fold, name: str, values: tuple[str, ...]) -> None:
        self._choice(fold, f"save_editor_{name}", {v: v for v in values}, f"sed_opt_{name}")

    def change(self, key: str, value: Any) -> None:
        if key == "save_editor_format_map":
            value = se.normalize_format_map(value)
        before = self.value(key)
        super().change(key, value)
        if before != value:
            self.changed.emit(key.removeprefix("save_editor_"))
        else:
            self.sync()


class ValueDialog(MessageBoxBase):
    """One value: what it is now, what it shall be, and of which type."""

    def __init__(self, win, doc: se.Document, entry: se.Entry) -> None:
        super().__init__(win)
        t, text = win.t, entry.text()
        self.t, self.doc, self.entry = t, doc, entry
        self.viewLayout.addWidget(SubtitleLabel(t("sed_edit_title"), self))
        for line in (entry.path, t("sed_old_value", value=text[:500])):
            label = BodyLabel(line, self)
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.long = entry.kind in ("str", "bytes") and (len(text) > 60 or "\n" in text)
        self.box = PlainTextEdit(self) if self.long else LineEdit(self)
        if self.long:
            self.box.setPlainText(text)
            self.box.setMinimumSize(560, 220)
        else:
            self.box.setText(text)
            self.box.setMinimumWidth(460)
            self.box.selectAll()
            self.box.returnPressed.connect(lambda: self.yesButton.click())
        self.box.setAccessibleName(t("sed_col_value"))
        self.viewLayout.addWidget(self.box)
        row = QHBoxLayout()
        row.addWidget(BodyLabel(t("sed_col_kind"), self))
        self.kind = ComboBox(self)
        self.kind.addItems(list(se.KINDS))
        self.kind.setCurrentText(entry.kind)
        self.kind.setEnabled(not doc.options.keep_types)
        guard_wheel(self.kind)
        row.addWidget(self.kind)
        row.addStretch(1)
        self.viewLayout.addLayout(row)
        decoded = se.b64_view(text) if entry.kind == "str" else None
        if decoded:
            label = CaptionLabel(t("sed_base64", text=decoded[:400]), self)
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.error = CaptionLabel("", self)
        self.error.setTextColor(RED, RED)
        self.error.setWordWrap(True)
        self.error.hide()
        self.viewLayout.addWidget(self.error)
        self.yesButton.setText("OK")
        self.cancelButton.setText(t("sed_cancel"))
        self.box.setFocus()

    def text(self) -> str:
        return self.box.toPlainText() if self.long else self.box.text()

    def validate(self) -> bool:
        kind = self.kind.currentText()
        try:
            self.doc.set(self.entry, self.text(), kind if kind != self.entry.kind else None)
        except se.EditorError as exc:
            self.error.setText(self.t("sed_bad_value", detail=str(exc)))
            self.error.show()
            return False
        return True


class SaveEditorDialog(ToolDialog):
    def __init__(self, win, save: Optional[savegames.SaveSet] = None, file: Optional[Path] = None) -> None:
        self.save_set, self.file = save, file
        self.name = save.name if save is not None else file.name if file is not None else ""
        self.appid = int(save.appid) if save is not None else 0
        super().__init__(win, win.t("sed_title", name=self.name), width=1500, height=1000)
        t = self.t
        self.tools = SaveTools(win.live.engine)
        self.doc: Optional[se.Document] = None
        self.hits: Optional[list] = None        # places a search in the hex view found
        self.full_done = False
        self._open_item: Optional[Item] = None
        self._quiet = False                     # the program marks a file, nobody clicked
        defs = game_cheats.Definitions.load()
        self.lock = defs.lock_reason(self.appid) if self.appid else ""
        if self.appid and not self.lock:
            self.lock = defs.lock_reason(self.appid, install_folder(find_steam_folder(self.s.steam_path), self.appid))
        hint = CaptionLabel("🔒 " + defs.text("locked_" + self.lock, t.language) if self.lock else t("sed_hint"), self)
        hint.setWordWrap(True)
        self.viewLayout.addWidget(hint)

        self.files = ListTable((
            Column(t("sed_col_file"), lambda f: f.name, 170),
            Column(t("sed_col_fmt"), lambda f: f.fmt or "?", 70),
            Column(t("sed_col_size"), lambda f: human_size(f.size) if f.size >= 0 else "", 78, key=lambda f: f.size,
                   right=True),
            Column(t("sed_col_place"), lambda f: f.place)), lambda f: str(f.target), t, self, search=False)
        self.files.table.selectionModel().selectionChanged.connect(lambda *_a: self._picked_file())
        left = QWidget(self)
        left.setMinimumWidth(330)
        lay = QVBoxLayout(left)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(self.files, 1)
        row = QHBoxLayout()
        row.addWidget(self._small(FIF.DOCUMENT, "sed_open_other", self.open_other))
        row.addWidget(self._small(FIF.SYNC, "save_reload", self.load_files))
        lay.addLayout(row)

        right = QWidget(self)
        lay = QVBoxLayout(right)
        lay.setContentsMargins(6, 0, 0, 0)
        lay.setSpacing(6)
        self.about = CaptionLabel(t("sed_pick_file"), self)
        self.about.setTextFormat(Qt.TextFormat.PlainText)
        self.about.setWordWrap(True)
        lay.addWidget(self.about)
        row = QHBoxLayout()
        self.query = SearchLineEdit(self)
        self.query.setPlaceholderText(name_of(t, "sed_find") + " …")
        self.query.returnPressed.connect(self.search)
        self.query.searchButton.clicked.connect(self.search)
        self.query.textChanged.connect(lambda text: None if text else self.search())
        row.addWidget(self.query, 1)
        self.hex_type = ComboBox(self)
        self.hex_type.addItems(list(se.HEX_TYPES))
        guard_wheel(self.hex_type)
        self.hex_type.hide()
        row.addWidget(self.hex_type)
        row.addWidget(self._small(FIF.SEARCH, "sed_find_btn", self.search))
        lay.addLayout(row)
        row = QHBoxLayout()
        self.instead = LineEdit(self)
        self.instead.setPlaceholderText(name_of(t, "sed_replace_with") + " …")
        row.addWidget(self.instead, 1)
        self.replace_btns = [self._small(FIF.EDIT, "sed_replace_sel", self.replace_selected),
                             self._small(FIF.EDIT, "sed_replace_all", self.replace_all)]
        for btn in self.replace_btns:
            row.addWidget(btn)
        lay.addLayout(row)
        self.entries = ListTable((
            Column(t("sed_col_path"), self._path, 330, color=self._color),
            Column(t("sed_col_kind"), lambda e: e[1] if isinstance(e, tuple) else e.kind, 74),
            Column(t("sed_col_value"), self._value, color=self._color)), self._path, t, self, search=False, multi=True)
        self.entries.activated.connect(self.edit)
        lay.addWidget(self.entries, 1)

        split = QSplitter(self)
        split.addWidget(left)
        split.addWidget(right)
        split.setStretchFactor(0, 2)
        split.setStretchFactor(1, 5)
        split.setChildrenCollapsible(False)
        split.setSizes([340, 760])
        self.panel = EditorPanel(self, win)
        self.panel.changed.connect(self._option)
        self.panel.setVisible(bool(self.s.qt_editor_panel))
        row = QHBoxLayout()
        row.addWidget(split, 1)
        row.addWidget(self.panel)
        self.viewLayout.addLayout(row, 1)
        self.viewLayout.addWidget(self.status)
        for table in (self.files, self.entries):
            table.apply_look(self.s)

        self.save_btn = self.button("sed_save_btn", self.save, primary=True)
        self.undo_btn = self.button("sed_undo_btn", self.undo)
        self.hex_btn = self.button("sed_hex_btn", self.open_hex)
        self.button("sed_reload_btn", self.reload)
        self.button("sed_backups_btn", self.open_backups)
        self.more_btn = ToggleButton(FIF.SETTING, plain(t("lud_advanced")), self.buttonGroup)
        self.more_btn.setChecked(bool(self.s.qt_editor_panel))
        self.more_btn.toggled.connect(self._show_panel)
        self.buttonLayout.insertWidget(self.buttonLayout.indexOf(self.cancelButton), self.more_btn, 1)
        self._describe()
        self.load_files()
        if file is not None and save is None:
            self.open(self._item(file))

    # -- building blocks -----------------------------------------------------------------------------------
    def _small(self, icon, key: str, fn) -> PushButton:
        btn = PushButton(icon, mnemonic_safe(name_of(self.t, key)), self)
        btn.clicked.connect(lambda _c=False: fn())
        return btn

    def _show_panel(self, on: bool) -> None:
        self.panel.setVisible(on)
        self.win.set_option("qt_editor_panel", bool(on))

    def _path(self, e: Any) -> str:
        return f"{e[0]:08X}" if isinstance(e, tuple) else e.path

    def _value(self, e: Any) -> str:
        if isinstance(e, tuple):
            return e[2].hex(" ")
        if self.doc is not None and self.doc.fmt == "hex":
            return f"{e.text()}   " + "".join(chr(b) if 32 <= b < 127 else "." for b in e.value)
        text = e.text()
        return (text if len(text) <= 300 else text[:300] + "…").replace("\n", "⏎")

    def _color(self, e: Any) -> str:
        if self._path(e) in self._changed_paths:
            return AMBER
        return "" if isinstance(e, tuple) or e.editable else GREY

    def options(self) -> se.Options:
        return se.options_from(self.s)

    def _option(self, name: str) -> None:
        if self.doc is not None:
            self.doc.options = self.options()
            self.refresh()
        if name in FILE_OPTIONS:
            self.load_files()

    # -- files ------------------------------------------------------------------------------------------------
    def _item(self, path: Path) -> Item:
        size = path.stat().st_size if path.exists() else -1
        return Item(self.t("sed_other_file"), path.name, se.guess_format(path, self.options()), size, path)

    def load_files(self) -> None:
        opts, save = self.options(), self.save_set
        items = [Item(f.root, f.rel, f.fmt, f.size, f.path) for f in se.list_files(save, opts)] if save else []
        found = len(items)
        if save is not None and opts.registry and save.registry and se.registry_backend() is not None:
            items += [Item(self.t("lud_kind_registry"), k.key, "registry", -1, k.key) for k in save.registry
                      if k.names is None]       # single values: the rest of the key belongs to others
        if self.file is not None and all(i.target != self.file for i in items):
            items.append(self._item(self.file))
        self.files.set_rows(items)
        self._select(self._open_item)
        self.status.setText(self.t("sed_files", n=num(self.t, found)) if items else self.t("sed_no_files"))

    def _picked_file(self) -> None:
        chosen = self.files.selected()
        if not self._quiet and chosen and chosen[0] != self._open_item:
            self.open(chosen[0])

    def _select(self, item: Optional[Item]) -> None:
        """Mark the open file in the list without opening it again."""
        rows = self.files.model.rows()
        self._quiet = True
        if item in rows:
            self.files.table.selectRow(rows.index(item))
        else:
            self.files.table.clearSelection()
        self._quiet = False

    def _may_leave(self) -> bool:
        return self.doc is None or not self.doc.dirty or ask(
            self.win, self.t("sed_discard", n=len(self.doc.changes)), self.t("sed_title", name=self.name))

    def open(self, item: Item, fmt: str = "") -> bool:
        if not self._may_leave():
            self._select(self._open_item)
            return False
        try:
            doc = se.open_registry(item.target, self.options()) if item.registry \
                else se.open_file(Path(item.target), self.options(), fmt=fmt)
        except (OSError, se.EditorError) as exc:
            tell(self.win, self.t("sed_open_failed", detail=str(exc)), error=True)
            self._select(self._open_item)
            return False
        if self.lock:
            doc.readonly = True
        self.doc, self.hits, self._open_item = doc, None, item
        self._select(item)
        self.hex_type.setVisible(doc.fmt == "hex")
        for btn in (self.instead, *self.replace_btns):
            btn.setVisible(doc.fmt != "hex")
        self.refresh()
        return True

    def open_other(self) -> None:
        path, _kind = QFileDialog.getOpenFileName(self.win, name_of(self.t, "sed_open_other"))
        if path:
            self.file = Path(path)
            self.load_files()
            self.open(next((i for i in self.files.model.all_rows() if i.target == self.file), self._item(self.file)))

    def open_hex(self) -> None:
        if self._open_item is not None and not self._open_item.registry:
            self.open(self._open_item, "hex")

    def reload(self) -> None:
        if self._open_item is not None:
            self.open(self._open_item, "hex" if self.doc.fmt == "hex" else "")

    def _describe(self) -> None:
        t, doc = self.t, self.doc
        self._changed_paths = {c[0] for c in doc.changes} if doc is not None else set()
        dirty = doc is not None and doc.dirty
        self.save_btn.setEnabled(dirty)
        self.undo_btn.setEnabled(doc is not None and doc.path is not None and not self.lock)
        self.hex_btn.setEnabled(doc is not None and doc.path is not None and doc.fmt != "hex")
        if doc is None:
            return
        bits = [t(f"sed_fmt_{doc.fmt}")]
        if doc.wrap:
            bits.append(t("sed_packed", how=doc.wrap))
        if doc.readonly:
            bits.append("🔒" if self.lock else t("sed_readonly"))
        if dirty:
            bits.append(t("sed_unsaved", n=len(doc.changes)))
        self.about.setText(f"{doc.label or doc.path}\n" + " · ".join(bits))

    # -- values --------------------------------------------------------------------------------------------------
    def refresh(self) -> None:
        t, doc = self.t, self.doc
        self._describe()
        if doc is None:
            return
        if self.hits is not None:
            self.entries.set_rows(self.hits)
            self.status.setText(t("sed_hex_hits", n=num(t, len(self.hits))))
            return
        more = ""
        if doc.fmt == "hex":
            width = doc.options.hex_width
            count = (len(doc.data) + width - 1) // width
            rows = [se.Entry(f"{off:08X}", f"{off:08X}", bytes(doc.data[off:off + width]), "bytes", off)
                    for off in range(0, min(count, HEX_ROWS) * width, width)]
            more = " " + t("sed_shown_max", n=num(t, HEX_ROWS)) if count > HEX_ROWS else ""
        else:
            rows, query = doc.entries(), self.query.text()
            if query:
                try:
                    rows = [m.entry for m in se.search(rows, query, self.options())]
                except se.EditorError as exc:
                    self.status.setText(t("sed_bad_query", detail=str(exc)))
                    return
            count = len(rows)
        self.entries.set_rows(rows)
        self.status.setText(t("sed_entries", n=num(t, count)) + more)

    def search(self) -> None:
        doc, query = self.doc, self.query.text().strip()
        if doc is None:
            return
        self.hits = None
        if doc.fmt == "hex" and query:
            try:
                self.hits = se.hex_search(doc, query, self.hex_type.currentText())
            except (se.EditorError, ValueError) as exc:
                self.status.setText(self.t("sed_bad_query", detail=str(exc)))
                return
        self.refresh()

    def edit(self, entry: Any) -> None:
        if self.doc is None:
            return
        if self.doc.readonly or not isinstance(entry, tuple) and not entry.editable:
            self.status.setText(self.t("sed_not_editable"))
        elif isinstance(entry, tuple):
            self._edit_hit(entry)
        elif ValueDialog(self.win, self.doc, entry).exec():
            self.refresh()

    def _edit_hit(self, hit: tuple) -> None:
        t, (offset, label, raw) = self.t, hit
        at, words = f"{offset:08X}", label in TEXT_KINDS
        dialog = NameDialog(t("sed_edit_title"), t("sed_hex_new_text", off=at) if words
                            else t("sed_hex_new_value", off=at, kind=label), self.win, "OK", t("sed_cancel"))
        if dialog.exec():
            self.patch(hit, dialog.name())

    def patch(self, hit: tuple, text: str) -> None:
        t, (offset, label, raw) = self.t, hit
        try:
            if label in TEXT_KINDS:
                new = dict(se.encode_needle(text, label, self.doc.options.endian))[label]
                if len(new) != len(raw):
                    self.status.setText(t("sed_same_length", n=len(raw)))
                    return
                self.doc.patch(offset, new)
            else:
                new = se.hex_replace(self.doc, offset, label, text)
        except (se.EditorError, ValueError) as exc:
            self.status.setText(t("sed_bad_value", detail=str(exc)))
            return
        self.hits = [(offset, label, bytes(new)) if h == hit else h for h in self.hits or []]
        self.refresh()
        self.status.setText(t("sed_hex_patched", off=f"{offset:08X}"))

    def _replaced(self, n: int, errors: list[str]) -> None:
        self.refresh()
        self.status.setText(self.t("sed_replaced", n=num(self.t, n))
                            + (" " + self.t("sed_errors", detail="; ".join(errors[:5])) if errors else ""))

    def replace_selected(self) -> None:
        if self.doc is None or self.doc.fmt == "hex":
            return
        n, errors, query = 0, [], self.query.text()
        for entry in self.entries.selected():
            try:
                self.doc.set(entry, se.replace_text(entry.text(), query, self.instead.text(), self.options())
                             if query else self.instead.text())
                n += 1
            except (se.EditorError, ValueError) as exc:
                errors.append(f"{entry.path}: {exc}")
        self._replaced(n, errors)

    def replace_all(self) -> None:
        if self.doc is not None and self.doc.fmt != "hex" and self.query.text():
            try:
                self._replaced(*se.replace_all(self.doc, self.query.text(), self.instead.text(), self.options()))
            except (se.EditorError, ValueError) as exc:
                self.status.setText(self.t("sed_bad_query", detail=str(exc)))

    # -- saving ------------------------------------------------------------------------------------------------------
    def save(self) -> bool:
        t, doc, title = self.t, self.doc, self.t("sed_title", name=self.name)
        if doc is None or not doc.dirty:
            self.status.setText(t("sed_nothing"))
            return False
        doc.options, n = self.options(), len(doc.changes)
        if doc.options.confirm and not ask(self.win, t("sed_confirm", n=n, changes=se.describe_changes(doc, 25)), title):
            return False
        if doc.options.full_backup and self.save_set is not None and not self.full_done:
            self.full_done = self.tools.back_up([self.save_set], tag="before-edit").done > 0
        try:
            made = doc.save(self.tools.editor_folder(), appid=self.appid)
        except se.ChangedOnDisk:
            tell(self.win, t("sed_changed_on_disk"), error=True, title=title)
            return False
        except (OSError, sqlite3.Error, se.EditorError) as exc:
            tell(self.win, t("sed_save_failed", detail=str(exc)), error=True, title=title)
            return False
        text = t("sed_saved", n=n, name=doc.label or doc.path.name, backup=str(made or "–"))
        self.win.live.engine.log(text)
        self.refresh()
        self.status.setText(text)
        return True

    def undo(self) -> None:
        t, doc = self.t, self.doc
        if doc is None or doc.path is None or not ask(self.win, t("sed_undo_confirm"), t("sed_title", name=self.name)):
            return
        try:
            done = se.restore_last(self.tools.editor_folder(), doc.path, self.appid)
        except (OSError, se.EditorError) as exc:
            self.status.setText(t("sed_save_failed", detail=str(exc)))
            return
        if done is None:
            self.status.setText(t("sed_no_backup"))
            return
        doc.changes.clear()
        text = t("sed_undone", name=doc.path.name)
        self.win.live.engine.log(text)
        self.reload()
        self.status.setText(text)

    def open_backups(self) -> None:
        try:
            open_path(self.tools.make_folder(f"{EDITOR_FOLDER}/{self.appid or 'files'}"))
        except OSError as exc:
            tell(self.win, str(exc), error=True)

    def reject(self) -> None:
        if self._may_leave():
            super().reject()
