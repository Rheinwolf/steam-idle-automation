"""The paired phones in the settings: who is there, what each may do, and signing one off (v2.5.7)."""
from __future__ import annotations

import contextlib
import io
from typing import Any

from PySide6.QtCore import QDate, QDateTime, QLocale, Qt
from PySide6.QtWidgets import QGridLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, MessageBoxBase, SubtitleLabel

from .. import phones
from ..remote_relay import way_name
from .common import ask, plain, tell
from .part_base import Part


class NameDialog(MessageBoxBase):
    def __init__(self, win, name: str) -> None:
        super().__init__(win)
        self.viewLayout.addWidget(SubtitleLabel(win.t("ph_name"), self))
        self.edit = LineEdit(self)
        self.edit.setMaxLength(phones.NAME_MAX)
        self.edit.setMinimumWidth(320)
        self.edit.setText(name)
        self.edit.selectAll()
        self.edit.returnPressed.connect(self.yesButton.click)
        self.viewLayout.addWidget(self.edit)
        self.yesButton.setText(plain(win.t("ph_rename")))
        self.cancelButton.setText(plain(win.t("transfer_cancel")))


class PhonesPart(Part):
    def build(self) -> None:
        self.list = self.win.live.engine.phones
        self.locale_ = QLocale(self.t.language.replace("-", "_"))
        self.place = QWidget(self)
        self.grid = QGridLayout(self.place)
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setHorizontalSpacing(10)
        self.grid.setVerticalSpacing(2)
        self.grid.setColumnStretch(0, 1)
        self.lay.addWidget(self.place)
        self.none = self.note(self.t("ph_nobody"))
        self.note(self.t("ph_roles"))
        self.ntfy = self.note(self.t("ph_ntfy"))
        self.lines: dict[str, CaptionLabel] = {}
        self.boxes: dict[str, ComboBox] = {}
        self._seen: Any = None

    # -- drawing: the rows are only made again when something but "last seen" has changed
    def tick(self) -> None:
        rows, shared = self.list.rows(), self.list.shared_row()
        now = (self.list.version, shared["role"], {r["id"] for r in rows}, bool(shared["seen"]))
        if now != self._seen:
            self._seen = now
            self._draw(rows, shared)
        for row in [*rows, shared]:
            if row["id"] in self.lines:
                self.say(self.lines[row["id"]], self._facts(row))
        self.none.setVisible(not rows)
        self.ntfy.setVisible(bool(self.s.push_enabled))

    sync = tick

    def _facts(self, row: dict[str, Any]) -> str:
        seen = self.t("ph_never")
        if row["seen"]:
            when = self.locale_.toString(QDateTime.fromSecsSinceEpoch(int(row["seen"])), QLocale.FormatType.ShortFormat)
            seen = self.t("ph_seen", time=when, way=way_name(self.t, row["way"]))
        model = row.get("model") if row.get("model") != row.get("name") else ""
        day, old = phones.patch_of(row, self.list.options())
        if day:
            date = self.locale_.toString(QDate.fromString(day, Qt.DateFormat.ISODate), QLocale.FormatType.ShortFormat)
            day = self.t("ph_patch_old" if old else "ph_patch", date=date)
        return " · ".join(x for x in (seen, model, row.get("os"), day, row.get("app") and "v" + row["app"]) if x)

    def _draw(self, rows: list[dict[str, Any]], shared: dict[str, Any]) -> None:
        while self.grid.count():
            w = self.grid.takeAt(0).widget()
            if w is not None:
                w.hide()
                w.deleteLater()
        self.lines, self.boxes = {}, {}
        for i, row in enumerate(rows):
            self._head(i, row["id"], row["name"])
            box = ComboBox(self.place)
            for role in phones.ROLES:
                box.addItem(self.t("ph_role_" + role), userData=role)
            box.setCurrentIndex(phones.ROLES.index(row["role"]))
            box.setAccessibleName(row["name"])
            box.currentIndexChanged.connect(lambda n, r=row: self._role(r, phones.ROLES[n]))
            self.boxes[row["id"]] = box
            self.grid.addWidget(box, 2 * i, 1)
            self.grid.addWidget(self.button("ph_rename", lambda r=row: self._rename(r), FIF.EDIT), 2 * i, 2)
            self.grid.addWidget(self.button("ph_remove", lambda r=row: self._remove(r), FIF.REMOVE_FROM), 2 * i, 3)
        if shared["seen"]:      # nobody uses it: nothing to see
            i = len(rows)
            self._head(i, phones.SHARED, self.t("ph_shared"))
            self.grid.addWidget(BodyLabel(self.t("ph_role_" + shared["role"]), self.place), 2 * i, 1)
            self.grid.addWidget(self.button("ph_remove", self._renew, FIF.REMOVE_FROM), 2 * i, 3)

    def _head(self, i: int, ident: str, name: str) -> None:
        title = BodyLabel(self.place)
        title.setTextFormat(title.textFormat().PlainText)       # the phone chose this name
        title.setText(name)
        title.setWordWrap(True)
        self.grid.addWidget(title, 2 * i, 0)
        line = CaptionLabel(self.place)
        line.setTextFormat(line.textFormat().PlainText)
        line.setWordWrap(True)
        line.setTextColor("#606060", "#a5a5a5")
        line.setContentsMargins(0, 0, 0, 10)
        self.grid.addWidget(line, 2 * i + 1, 0, 1, 4)          # below the buttons, so that it has the whole width (v2.9.4)
        self.lines[ident] = line

    # -- doing
    def _do(self, what: str, ident: str, **body) -> bool:
        try:
            self.list.manage(what, ident, body)
        except phones.PhoneError as exc:
            tell(self.win, self.t("ph_err_" + exc.code), error=True)
            return False
        finally:
            self._seen = None
            self.tick()
        return True

    def _role(self, row: dict[str, Any], role: str) -> None:
        if role == phones.ADMIN and not ask(self.win, self.t("ph_admin_ask", name=row["name"])):
            self._seen = None
            self.tick()
            return
        self._do("role", row["id"], role=role)

    def _rename(self, row: dict[str, Any]) -> None:
        dialog = NameDialog(self.win, row["name"])
        if dialog.exec():
            self._do("rename", row["id"], name=dialog.edit.text())

    def _remove(self, row: dict[str, Any]) -> None:
        if ask(self.win, self.t("ph_remove_ask", name=row["name"])) and self._do("remove", row["id"]):
            self.done(self.t("ph_removed", name=row["name"]))

    def _renew(self) -> None:
        if ask(self.win, self.t("ph_shared_ask")):
            self._do("remove", phones.SHARED)
