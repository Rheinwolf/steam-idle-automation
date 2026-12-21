"""Caches in the settings: where they are kept, and one table with what every cache holds."""
from __future__ import annotations

import contextlib
import io
from typing import Any

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTableWidgetItem

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import ComboBox, FluentIcon as FIF, MessageBox, PushButton, TableWidget

from .. import cache_manager as cm, cache_store, config as cfg
from ..eta import format_eta_duration
from .common import IntBox, ask, in_background, open_path, plain, tell
from .part_base import Part


def three_answers(text: str) -> list[str]:
    """The names of the buttons, from the "Yes = …", "No = …", "Cancel = …" lines of the question itself."""
    return [line.split("=", 1)[0].strip() for line in text.splitlines() if "=" in line][:3]


class CachePlace(Part):
    def build(self) -> None:
        t = self.t
        title = plain(t("cache_dir")).rstrip(":")
        self.row(self.button("storage_browse", self._browse, FIF.FOLDER_ADD),
                 self.button("cache_dir_default_btn", lambda: self.move_to("")),
                 self.button("storage_open", self._open, FIF.FOLDER), title=title)
        self.path = self.note()
        self.note(t("cache_dir_hint"))
        self.kind = ComboBox(self)
        self.kind.addItems([plain(t("cache_storage_" + v)) for v in cm.STORAGES])
        self.kind.currentIndexChanged.connect(lambda i: self.keep(cm.STORAGES[i]) if i >= 0 else None)
        self.row(self.kind, title=plain(t("cache_storage")).rstrip(":"))
        self.note(t("cache_storage_hint"))

    def sync(self) -> None:
        self.say(self.path, str(cfg.CACHE_DIR))
        self.kind.blockSignals(True)
        self.kind.setCurrentIndex(cm.STORAGES.index(cm.normalize_storage(self.s.cache_storage)))
        self.kind.blockSignals(False)

    def _open(self) -> None:
        if cfg.check_cache_dir(str(cfg.CACHE_DIR)) is not None:
            cfg.CACHE_DIR.mkdir(parents=True, exist_ok=True)
            open_path(cfg.CACHE_DIR)

    def _browse(self) -> None:
        folder = self.pick_folder("cache_dir", str(cfg.CACHE_DIR))
        if folder:
            self.move_to(folder)

    def move_to(self, custom: str) -> None:
        if custom and cfg.check_cache_dir(custom) is None:
            self.done(self.t("cache_dir_refused", path=custom), error=True)
            return
        if cfg.resolve_cache_dir(custom) == cfg.CACHE_DIR and custom == self.s.cache_dir:
            return
        engine = self.win.live.engine
        self.win.live.call(lambda: engine.move_cache(custom), self, self._moved)

    def _moved(self, result: Any) -> None:
        if isinstance(result, Exception):
            tell(self.win, str(result), error=True)
        self.page.sync()

    def keep(self, value: str) -> None:
        if value == self.s.cache_storage:
            return
        memory, delete = value == cm.STORAGE_MEMORY, False
        if memory:
            answer = self._ask_file()
            if answer is None:
                self.sync()
                return
            delete = answer
        try:
            cache_store.switch_storage(cfg.CACHE_DIR, memory, delete_file=delete)
        except OSError as exc:
            tell(self.win, str(exc), error=True)
            self.sync()
            return
        self.win.set_option("cache_storage", value)
        self.done(self.t("cache_storage_changed_" + value))
        self.page.sync()

    def _ask_file(self):
        """True = delete steam_cache.db too, False = keep the file, None = change nothing."""
        text = self.t("cache_storage_to_memory_confirm")
        yes, no, cancel = three_answers(text)
        box = MessageBox(plain(self.t("cache_storage")).rstrip(":"), text, self.win)
        box.yesButton.setText(yes)
        box.cancelButton.setText(cancel)
        keep = PushButton(no, box.buttonGroup)
        keep.clicked.connect(lambda _c=False: box.done(2))
        box.buttonLayout.insertWidget(1, keep, 1, Qt.AlignmentFlag.AlignVCenter)
        return {1: True, 2: False}.get(box.exec())


class CacheTable(Part):
    COLUMNS = ("name", "entries", "size", "changed", "rule")
    # refreshed by functions the Qt window does not have yet; their rules can already be set
    ELSEWHERE = frozenset({"steam_catalog", "profile_features_cache", "free_cache", "ludusavi_manifest"})

    def build(self) -> None:
        t = self.t
        self.table = TableWidget(self)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setRowCount(len(cm.CACHES))
        self.table.setHorizontalHeaderLabels([plain(t("cache_col_" + c)) for c in self.COLUMNS])
        self.table.verticalHeader().hide()
        self.table.setWordWrap(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        head = self.table.horizontalHeader()
        for col, width in enumerate((190, 84, 84, 96)):
            head.resizeSection(col, width)
        head.setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        for row, doc in enumerate(cm.CACHES):
            for col in range(len(self.COLUMNS)):
                item = QTableWidgetItem(plain(t("cache_name_" + doc)) if col == 0 else "–")
                if col in (1, 2):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(row, col, item)
        self.table.setMinimumHeight(len(cm.CACHES) * 38 + 48)
        self.table.setAccessibleName(plain(t("cache_sec_table")))
        self.table.itemSelectionChanged.connect(self._selected)
        self.lay.addWidget(self.table)
        self.about = self.note()
        self.refresh = self.button("cache_refresh_btn", self._refresh, FIF.SYNC)
        self.row(self.refresh, self.button("cache_export_btn", self._export, FIF.SAVE),
                 self.button("cache_delete_btn", self._delete, FIF.DELETE),
                 self.button("cache_delete_all_btn", self._delete_all, FIF.DELETE))
        self.unit = ComboBox(self)
        self.unit.addItems([plain(t("cache_unit_" + u)) for u in cm.UNITS])
        self.unit.setMaximumWidth(260)
        self.every = IntBox(self)
        self.every.setRange(1, cm.EVERY_MAX)
        self.every.setFixedWidth(130)
        self.unit.currentIndexChanged.connect(lambda _i: self._rule_changed())
        self.every.valueChanged.connect(lambda _v: self._rule_changed())
        self.row(self.every, self.unit, title=plain(t("cache_rule")).rstrip(":"))
        self.summary = self.note()
        self.note(t("cache_rule_hint") + " " + t("cache_rule_profile_hint"))
        self.note(t("cache_sqlite_hint", file=str(cache_store.db_path(cfg.CACHE_DIR))))
        self._reading = False
        self._wait = 0
        self.table.selectRow(0)

    @property
    def doc(self) -> str:
        return cm.CACHES[max(0, self.table.currentRow())]

    def rule_text(self, doc: str) -> str:
        t, rule = self.t, cm.rule_for(self.s.cache_refresh, doc)
        if rule.unit in (cm.UNIT_AUTO, cm.UNIT_NEVER):
            return t("cache_unit_" + rule.unit)
        span = cm.interval_seconds(doc, rule) or 0
        text = t("cache_rule_every_text", n=rule.every, unit=t("cache_unit_" + rule.unit))
        if span > rule.every * cm.UNIT_SECONDS[rule.unit]:   # below the cache's floor
            text += t("cache_rule_floor_suffix", dur=format_eta_duration(t, span))
        return text

    # -- showing ---------------------------------------------------------------------------
    def sync(self) -> None:
        self._selected()
        self.reload()

    def tick(self) -> None:
        self._wait += 1
        if self._wait >= 5:   # counting a big catalog is work: every five seconds is enough
            self.reload()

    def reload(self) -> None:
        self._wait = 0
        for row, doc in enumerate(cm.CACHES):
            text = self.rule_text(doc)
            self.table.item(row, 4).setText(text)
            self.table.item(row, 4).setToolTip(text)
        if self._reading:
            return
        self._reading = True
        folder = cfg.CACHE_DIR
        in_background(self, lambda: (cache_store.info(folder), cache_store.file_size(folder),
                                     cache_store.legacy_json_files(folder, [d + ".json" for d in cm.CACHES])),
                      self._show)

    def _show(self, result: Any) -> None:
        self._reading = False
        info, size, legacy = ({}, 0, []) if isinstance(result, Exception) else result
        t = self.t
        for row, doc in enumerate(cm.CACHES):
            data = info.get(doc)
            texts = ("–", "–", "–") if not data else (
                f"{int(data.get('rows', 0)):,}", cm.describe_bytes(int(data.get("bytes", 0))),
                cm.age_text(float(data.get("updated_at") or 0.0)) or "–")
            for col, text in enumerate(texts, start=1):
                self.table.item(row, col).setText(text)
        where = (t("cache_summary_memory") if cache_store.memory_only()
                 else t("cache_summary_file", size=cm.describe_bytes(size), file=str(cache_store.db_path(cfg.CACHE_DIR))))
        if legacy:
            where += " " + t("cache_summary_legacy", n=len(legacy))
        self.say(self.summary, t("cache_summary", n=len(info),
                                 where=where + " " + t("cache_summary_versions", **cache_store.versions())))

    def _selected(self) -> None:
        doc = self.doc
        self.say(self.about, plain(self.t("cache_name_" + doc)) + ": " + self.t("cache_desc_" + doc))
        self.refresh.setEnabled(doc not in self.ELSEWHERE)
        rule = cm.rule_for(self.s.cache_refresh, doc)
        for w in (self.unit, self.every):
            w.blockSignals(True)
        self.unit.setCurrentIndex(cm.UNITS.index(rule.unit))
        self.every.setValue(rule.every)
        for w in (self.unit, self.every):
            w.blockSignals(False)
        self.every.setEnabled(rule.unit in cm.UNIT_SECONDS)

    # -- changing --------------------------------------------------------------------------
    def _rule_changed(self) -> None:
        rule = cm.normalize_rule({"unit": cm.UNITS[max(0, self.unit.currentIndex())], "every": self.every.value()})
        rules = cm.normalize_rules({**self.s.cache_refresh, self.doc: rule.to_json()})
        if rules != self.s.cache_refresh:
            self.win.set_option("cache_refresh", rules)
        self.sync()

    def _refresh(self) -> None:
        doc = self.doc
        if doc == "prices_cache":
            self.win.live.reload_prices()
        else:   # keep the entries, ask Steam again at the next use
            cache_store.expire(cfg.CACHE_DIR / f"{doc}.json")
        self.done(self.t("cache_refreshed", name=plain(self.t("cache_name_" + doc))))
        self.reload()

    def _export(self) -> None:
        doc = self.doc
        target = self.pick_target("cache_export_btn", str(cfg.CACHE_DIR / f"{doc}.json"), "JSON (*.json)")
        if target is None:
            return

        def done(ok: Any) -> None:
            if isinstance(ok, Exception):
                tell(self.win, str(ok), error=True)
            else:
                self.done(self.t("cache_exported", file=target) if ok else self.t("cache_export_empty"),
                          error=not ok)

        in_background(self, lambda: cache_store.export_json(cfg.CACHE_DIR / f"{doc}.json", target), done)

    def _delete(self) -> None:
        doc, name = self.doc, plain(self.t("cache_name_" + self.doc))
        if ask(self.win, self.t("cache_delete_confirm", name=name)):
            self._empty([doc], lambda _n: self.t("cache_deleted", name=name))

    def _delete_all(self) -> None:
        if ask(self.win, self.t("cache_delete_all_confirm")):
            self._empty(list(cm.CACHES), lambda n: self.t("cache_deleted_all", n=n), everything=True)

    def _empty(self, docs: list[str], text, everything: bool = False) -> None:
        folder = cfg.CACHE_DIR

        def work() -> int:
            n = sum(bool(cache_store.delete(folder / f"{doc}.json")) for doc in docs)
            if everything:
                n = max(n, cache_store.delete_all(folder))
            cache_store.vacuum(folder)
            return n

        def done(result: Any) -> None:
            if isinstance(result, Exception):
                tell(self.win, str(result), error=True)
            else:
                self.done(text(result))
            self.reload()

        in_background(self, work, done)
