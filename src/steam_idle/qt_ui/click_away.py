"""A click on empty space takes the mark off a list, as in the classic window.

Empty space is the list itself below or beside its entries, and everything around it that does nothing with a
click. Buttons, boxes and other lists keep a click to themselves, so what is marked stays marked for them.

A click nobody wants wanders up to the window on its own; that is why looking there is enough, and no filter
has to see every event of the program.
"""
from __future__ import annotations

from PySide6.QtCore import QEvent, QModelIndex, QObject, Qt
from PySide6.QtWidgets import QAbstractItemView, QWidget

SWEEP = Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier     # a larger selection is being made


class ClickAway(QObject):
    def __init__(self, view: QAbstractItemView) -> None:
        super().__init__(view)
        self.view = view
        self._window: QWidget | None = None
        view.viewport().installEventFilter(self)
        view.installEventFilter(self)

    def eventFilter(self, obj, e) -> bool:  # noqa: N802
        kind = e.type()
        if kind == QEvent.Type.MouseButtonPress:
            if e.button() == Qt.MouseButton.LeftButton and not e.modifiers() & SWEEP and self.view.isVisible():
                if obj is self._window or (obj is self.view.viewport()
                                           and not self.view.indexAt(e.position().toPoint()).isValid()):
                    self.clear()
        elif kind == QEvent.Type.Show and obj is self.view and self.view.window() is not self._window:
            if self._window is not None:
                self._window.removeEventFilter(self)
            self._window = self.view.window()
            self._window.installEventFilter(self)
        return False

    def clear(self) -> None:
        if self.view.selectionModel() is not None and self.view.selectionModel().hasSelection():
            self.view.clearSelection()
            self.view.selectionModel().setCurrentIndex(QModelIndex(), self.view.selectionModel().SelectionFlag.NoUpdate)
