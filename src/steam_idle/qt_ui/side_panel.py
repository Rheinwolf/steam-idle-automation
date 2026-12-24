"""Building blocks of the filter panels beside the lists: folding parts, check boxes, numbers, tick lists."""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable, Iterable

from PySide6.QtCore import QEvent, QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QListWidgetItem, QSizePolicy, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, ListWidget,
                                MessageBoxBase, PushButton, ScrollArea, SearchLineEdit, SubtitleLabel,
                                TransparentPushButton)

from .. import config as cfg
from ..i18n import TEXTS
from .common import IntBox, apply_scrolling, guard_wheel, mnemonic_safe, plain


def name_of(t, key: str) -> str:
    """Label without its icon and the colon at the end."""
    text = plain(t(key)).rstrip(" :：")
    return text[:1].upper() + text[1:]


class CheckLine(QWidget):
    """A check box whose text may take several lines."""
    changed = Signal(bool)

    def __init__(self, text: str, parent=None) -> None:
        super().__init__(parent)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 2)
        lay.setSpacing(6)
        self.box = CheckBox("", self)
        self.box.setFixedWidth(22)
        self.box.setAccessibleName(text)
        self.label = BodyLabel(text, self)
        self.label.setWordWrap(True)
        self.label.installEventFilter(self)
        lay.addWidget(self.box, 0, Qt.AlignmentFlag.AlignTop)
        lay.addWidget(self.label, 1)
        self.box.toggled.connect(self.changed)

    def eventFilter(self, obj, event) -> bool:  # noqa: N802
        if event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton \
                and self.isEnabled():
            self.box.toggle()
            return True
        return super().eventFilter(obj, event)

    def show_value(self, on: bool) -> None:
        self.box.blockSignals(True)
        self.box.setChecked(on)
        self.box.blockSignals(False)


class PickDialog(MessageBoxBase):
    """Tick entries of a long list; a search box narrows it down."""

    def __init__(self, title: str, entries: Iterable[tuple[int, str]], chosen: Iterable[int], win, search: str,
                 ok: str, cancel: str) -> None:
        super().__init__(win)
        chosen = set(chosen)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(search)
        self.list = ListWidget(self)
        self.list.setMinimumSize(420, 360)
        for value, name in entries:
            item = QListWidgetItem(name, self.list)
            item.setData(Qt.ItemDataRole.UserRole, value)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Checked if value in chosen else Qt.CheckState.Unchecked)
        self.list.itemClicked.connect(self._clicked)
        self._state_before: dict[int, Any] = {}
        self.list.itemPressed.connect(lambda it: self._state_before.__setitem__(id(it), it.checkState()))
        self.search.textChanged.connect(self._search)
        for w in (SubtitleLabel(title, self), self.search, self.list):
            self.viewLayout.addWidget(w)
        self.yesButton.setText(ok)
        self.cancelButton.setText(cancel)

    def _clicked(self, item: QListWidgetItem) -> None:
        """A click on the name ticks it too; Qt itself only reacts to the little box."""
        if self._state_before.pop(id(item), None) == item.checkState():
            item.setCheckState(Qt.CheckState.Unchecked if item.checkState() == Qt.CheckState.Checked
                               else Qt.CheckState.Checked)

    def _search(self, text: str) -> None:
        words = text.casefold().split()
        for i in range(self.list.count()):
            item = self.list.item(i)
            item.setHidden(not all(w in item.text().casefold() for w in words))

    def chosen(self) -> list[int]:
        items = (self.list.item(i) for i in range(self.list.count()))
        return sorted(it.data(Qt.ItemDataRole.UserRole) for it in items if it.checkState() == Qt.CheckState.Checked)


NARROW = 1000            # a page narrower than this has no room for a list and a panel side by side


class Panels:
    """Several panels that open and close together."""

    def __init__(self, panels: Iterable[QWidget]) -> None:
        self.panels = tuple(panels)

    def setVisible(self, on: bool) -> None:  # noqa: N802 (Qt name)
        for panel in self.panels:
            panel.setVisible(on)


class RoomForList(QObject):
    """Folds the panel beside a list away while the page is narrow, and brings it back when it is wide again.

    Only the view changes, not the saved choice. A click on the button still opens the panel.
    """

    def __init__(self, page: QWidget, panel: Any, button) -> None:
        super().__init__(page)
        self.page, self.panel, self.button = page, panel, button
        self.narrow = False
        self.folded = False
        page.installEventFilter(self)

    def eventFilter(self, obj, event) -> bool:  # noqa: N802
        if event.type() == QEvent.Type.Resize and obj is self.page:
            narrow = event.size().width() < NARROW
            if narrow != self.narrow:
                self.narrow = narrow
                QTimer.singleShot(0, self, self.fit)
        return False

    def fit(self) -> None:
        if self.narrow and self.button.isChecked():
            self.folded = True
            self._show(False)
        elif not self.narrow and self.folded:
            self.folded = False
            self._show(True)

    def _show(self, on: bool) -> None:
        self.button.blockSignals(True)
        self.button.setChecked(on)
        self.button.blockSignals(False)
        self.panel.setVisible(on)


TITLE_WIDTH = 250       # a longer heading would push the whole column out of view


class Fold(QWidget):
    """A heading that opens and closes the options below it."""
    toggled = Signal(bool)

    def __init__(self, title: str, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 4)
        lay.setSpacing(2)
        self.head = TransparentPushButton(FIF.CHEVRON_RIGHT, "", self)
        short = self.head.fontMetrics().elidedText(title, Qt.TextElideMode.ElideRight, TITLE_WIDTH)
        self.head.setText(mnemonic_safe(short))
        self.head.setAccessibleName(title)
        if short != title:
            self.head.setToolTip(title)
        self.head.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        self.head.clicked.connect(lambda: self.toggled.emit(self.body.isHidden()))
        self.hint = CaptionLabel("", self)
        self.hint.setWordWrap(True)
        self.hint.setTextColor("#606060", "#a5a5a5")
        self.hint.setContentsMargins(12, 0, 6, 2)
        self.hint.hide()
        self.body = QWidget(self)
        self.lay = QVBoxLayout(self.body)
        self.lay.setContentsMargins(12, 0, 6, 4)
        self.lay.setSpacing(4)
        for w in (self.head, self.hint, self.body):
            lay.addWidget(w)
        self.set_open(False)

    def set_open(self, on: bool) -> None:
        self.body.setVisible(on)
        self.head.setIcon(FIF.CHEVRON_DOWN_MED if on else FIF.CHEVRON_RIGHT)

    def say(self, text: str) -> None:
        self.hint.setText(text)
        self.hint.setVisible(bool(text))


class SidePanel(ScrollArea):
    """A column of folding parts. ``value`` and ``change`` say where the options live."""
    WIDTH = 330
    OPEN_KEY = ""       # option that remembers the open parts

    def __init__(self, page: QWidget, win) -> None:
        super().__init__(page)
        self.win, self.t = win, win.t
        self._syncs: list[Callable[[], None]] = []
        self.folds: dict[str, Fold] = {}
        self.checks: dict[str, CheckLine] = {}
        self.numbers: dict[str, IntBox] = {}
        self.choices: dict[str, ComboBox] = {}
        self.lines: dict[str, LineEdit] = {}
        self.setFixedWidth(self.WIDTH)
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body = QWidget(self)
        body.setObjectName("sidePanelBody")
        body.setStyleSheet("#sidePanelBody{background:transparent}")
        self.setWidget(body)
        self.lay = QVBoxLayout(body)
        self.lay.setContentsMargins(0, 0, 14, 12)
        self.lay.setSpacing(2)
        self.apply_look()

    @property
    def s(self) -> cfg.Settings:
        return self.win.settings

    def value(self, key: str) -> Any:
        return getattr(self.s, key)

    def change(self, key: str, value: Any) -> None:
        if getattr(self.s, key) != value:
            self.win.set_option(key, value)
            self.sync()

    def sync(self) -> None:
        for show in self._syncs:
            show()

    def apply_look(self) -> None:
        apply_scrolling(self.s, self.scrollDelagate, self)

    # -- building blocks ---------------------------------------------------------------------------
    def _fold(self, key: str, title: str) -> Fold:
        fold = self.folds[key] = Fold(title, self)
        fold.toggled.connect(lambda on, k=key: self.open_fold(k, on))
        fold.set_open(key in getattr(self.s, self.OPEN_KEY))
        self.lay.addWidget(fold)
        return fold

    def open_fold(self, key: str, on: bool) -> None:
        self.folds[key].set_open(on)
        self.win.set_option(self.OPEN_KEY, [k for k in self.folds if not self.folds[k].body.isHidden()])

    def _check(self, fold: Fold, key: str, text: str) -> None:
        line = self.checks[key] = CheckLine(name_of(self.t, text), fold)
        line.changed.connect(lambda on: self.change(key, on))
        fold.lay.addWidget(line)
        self._syncs.append(lambda: line.show_value(bool(self.value(key))))

    def _label(self, fold: Fold, text: str) -> QLabel:
        label = CaptionLabel(text, fold)
        label.setWordWrap(True)
        fold.lay.addWidget(label)
        return label

    def _number(self, fold: Fold, key: str, text: str, high: int, step: int = 1, low: int = 0) -> None:
        self._label(fold, name_of(self.t, text))
        box = self.numbers[key] = IntBox(fold)
        box.setRange(low, high)
        box.setSingleStep(step)
        box.setAccessibleName(name_of(self.t, text))
        box.valueChanged.connect(lambda v: self.change(key, int(v)))
        fold.lay.addWidget(box)

        def show() -> None:
            box.blockSignals(True)
            box.setValue(int(self.value(key)))
            box.blockSignals(False)

        self._syncs.append(show)

    def _line(self, fold: Fold, key: str, text: str) -> None:
        """A text that counts once typing is finished."""
        self._label(fold, name_of(self.t, text))
        box = self.lines[key] = LineEdit(fold)
        box.setAccessibleName(name_of(self.t, text))
        box.editingFinished.connect(lambda: self.change(key, box.text().strip()))
        fold.lay.addWidget(box)
        self._syncs.append(lambda: box.setText(str(self.value(key))) if box.text() != str(self.value(key)) else None)

    def _choice(self, fold: Fold, key: str, texts: dict[str, str], title: str = "") -> None:
        """``texts``: value -> text key, or the text itself if there is no such key."""
        if title:
            self._label(fold, name_of(self.t, title))
        box, values = ComboBox(fold), list(texts)
        self.choices[key] = box
        box.addItems([plain(self.t(texts[v])) if texts[v] in TEXTS["en"] else texts[v] for v in values])
        box.currentIndexChanged.connect(lambda i: self.change(key, values[i]) if i >= 0 else None)
        box.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)     # long entries never widen the column
        guard_wheel(box)
        fold.lay.addWidget(box)

        def show() -> None:
            value = self.value(key)
            box.blockSignals(True)
            box.setCurrentIndex(values.index(value) if value in values else 0)
            box.blockSignals(False)

        self._syncs.append(show)

    def _to_cache(self, fold: Fold, section: str) -> PushButton:
        """v4.8.1: everything about caches stands in the settings; this leads there."""
        return self._button(fold, "cache_jump", lambda: self.win.open_settings("cache", section), FIF.SAVE)

    def _button(self, fold: Fold, text: str, fn: Callable[[], Any], icon=None) -> PushButton:
        label = mnemonic_safe(name_of(self.t, text))
        btn = PushButton(icon, label, fold) if icon is not None else PushButton(label, fold)
        btn.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        btn.setToolTip(name_of(self.t, text))
        btn.clicked.connect(lambda _c=False: fn())
        fold.lay.addWidget(btn)
        return btn
