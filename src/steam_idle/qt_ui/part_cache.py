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
from .click_away import ClickAway
from .common import IntBox, ask, in_background, plain, show_path, tell
from .part_base import Part


def three_answers(text: str) -> list[str]:
    """The names of the buttons, from the "Yes = …", "No = …", "Cancel = …" lines of the question itself."""
    return [line.split("=", 1)[0].strip() for line in text.splitlines() if "=" in line][:3]


class CachePlace(Part):
    def build(self) -> None:
        t = self.t
        title = plain(t("cache_dir")).rstrip(":")
        self.row(self.button("fold_manage", lambda: self.page.open("folders"), FIF.FOLDER_ADD),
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
            show_path(self.win, cfg.CACHE_DIR)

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
        engine = self.win.live.engine

        def work() -> None:
            engine.save_caches()
            cache_store.switch_storage(cfg.CACHE_DIR, memory, delete_file=delete)

        def done(error: Any) -> None:
            if isinstance(error, Exception):
                tell(self.win, str(error), error=True)
            else:
                self.win.set_option("cache_storage", value)
                self.done(self.t("cache_storage_changed_" + value))
            self.page.sync()

        self.win.live.call(work, self, done)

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

    def build(self) -> None:
        t = self.t
        self.table = TableWidget(self)
        ClickAway(self.table)
        self.table.setColumnCount(len(self.COLUMNS))
        self.table.setRowCount(len(cm.TABLE))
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
        for row, doc in enumerate(cm.TABLE):
            for col in range(len(self.COLUMNS)):
                item = QTableWidgetItem(plain(t("cache_name_" + doc)) if col == 0 else "–")
                if col in (1, 2):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(row, col, item)
        self.table.setMinimumHeight(len(cm.TABLE) * 38 + 48)
        self.table.setAccessibleName(plain(t("cache_sec_table")))
        self.table.itemSelectionChanged.connect(self._selected)
        self.lay.addWidget(self.table)
        self.about = self.note()
        self.refresh = self.button("cache_refresh_btn", self._refresh, FIF.SYNC)
        self.export = self.button("cache_export_btn", self._export, FIF.SAVE)
        self.row(self.refresh, self.export,
                 self.button("cache_delete_btn", self._delete, FIF.DELETE))
        self.row(self.button("cache_refresh_all_btn", self._refresh_all, FIF.SYNC),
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
        self._reading = self._again = False
        self._wait = 0
        self.table.selectRow(0)

    @property
    def doc(self) -> str:
        return cm.TABLE[max(0, self.table.currentRow())]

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
        for row, doc in enumerate(cm.TABLE):
            text = self.rule_text(doc)
            self.table.item(row, 4).setText(text)
            self.table.item(row, 4).setToolTip(text)
        self._again = self._reading     # something changed while it was counting: count once more
        if self._reading:
            return
        self._reading = True
        folder, busy = cfg.CACHE_DIR, self.win.live.engine.cache_busy()
        others = {cm.PICTURES: self.win.live.engine.store_pictures, cm.HISTORY: self.win.live.engine.market_history}

        def info() -> dict:
            rows = {doc: owner.overview() for doc, owner in others.items()}
            return {**cache_store.info(folder), **{doc: row for doc, row in rows.items() if row}}

        in_background(self, lambda: (info(), cache_store.file_size(folder),
                                     cache_store.legacy_json_files(folder, [d + ".json" for d in cm.CACHES]), busy),
                      self._show)

    def _show(self, result: Any) -> None:
        self._reading = False
        if self._again:
            self.reload()
            return
        info, size, legacy, busy = ({}, 0, [], {}) if isinstance(result, Exception) else result
        t = self.t
        for row, doc in enumerate(cm.TABLE):
            data = info.get(doc)
            texts = ("–", "–", "–") if not data else (
                f"{int(data.get('rows', 0)):,}", cm.describe_bytes(int(data.get("bytes", 0))),
                cm.age_text(float(data.get("updated_at") or 0.0)) or "–")
            if busy.get(doc):
                texts = (*texts[:2], t("cache_running"))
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
        rule = cm.rule_for(self.s.cache_refresh, doc)
        for w in (self.unit, self.every):
            w.blockSignals(True)
        self.unit.setCurrentIndex(cm.UNITS.index(rule.unit))
        self.every.setValue(rule.every)
        for w in (self.unit, self.every):
            w.blockSignals(False)
        inside = doc in cm.CACHES           # the pictures have a file and rules of their own, just below
        self.unit.setEnabled(inside)
        self.every.setEnabled(inside and rule.unit in cm.UNIT_SECONDS)
        self.export.setEnabled(inside)

    # -- changing --------------------------------------------------------------------------
    def _rule_changed(self) -> None:
        if self.doc not in cm.CACHES:
            return
        rule = cm.normalize_rule({"unit": cm.UNITS[max(0, self.unit.currentIndex())], "every": self.every.value()})
        rules = cm.normalize_rules({**self.s.cache_refresh, self.doc: rule.to_json()})
        if rules != self.s.cache_refresh:
            self.win.set_option("cache_refresh", rules)
        self.sync()

    def _refresh(self) -> None:
        doc, engine = self.doc, self.win.live.engine

        def done(why: Any) -> None:
            if why:
                tell(self.win, str(why), error=True)
            else:
                self.done(self.t("cache_refreshed", name=plain(self.t("cache_name_" + doc))))
            self.page.sync()

        self.win.live.call(lambda: engine.refresh_cache(doc), self, done)

    def _refresh_all(self) -> None:
        if ask(self.win, self.t("cache_refresh_all_confirm")):
            engine = self.win.live.engine
            self.win.live.call(engine.refresh_all_caches, self, lambda n: (
                tell(self.win, self.t("cache_refreshed_all", n=n)), self.page.sync()))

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

        engine = self.win.live.engine

        def saved(_nothing: Any) -> None:
            in_background(self, lambda: cache_store.export_json(cfg.CACHE_DIR / f"{doc}.json", target), done)

        self.win.live.call(engine.save_caches, self, saved)

    def _delete(self) -> None:
        if self.doc == cm.PICTURES:         # asks with the size and tells the lists
            self.page.group_page("cache").parts()["store_pictures"].delete()
            return
        if self.doc == cm.PACKAGES:
            self.page.group_page("cache").parts()["packages"].delete()
            return
        if self.doc == cm.MARKET:
            self.page.group_page("cache").parts()["market"].delete()
            return
        if self.doc == cm.HISTORY:
            self.page.group_page("cache").parts()["market_history"].delete()
            return
        doc, name = self.doc, plain(self.t("cache_name_" + self.doc))
        # the whole catalog takes half an hour to come back, so that question says more (v3.8.5)
        if ask(self.win, self.t("cache_delete_catalog_confirm" if doc == "steam_catalog" else "cache_delete_confirm", name=name)):
            self._empty([doc], lambda _n: self.t("cache_deleted", name=name))

    def _delete_all(self) -> None:
        if ask(self.win, self.t("cache_delete_all_confirm")):
            self._empty(list(cm.CACHES), lambda n: self.t("cache_deleted_all", n=n))

    def _empty(self, docs: list[str], text) -> None:
        engine = self.win.live.engine

        def done(result: Any) -> None:
            if isinstance(result, Exception):
                tell(self.win, str(result), error=True)
            else:
                self.done(text(result))
            self.reload()

        self.win.live.call(lambda: engine.delete_caches(docs), self, done)
