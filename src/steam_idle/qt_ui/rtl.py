"""Arabic and Urdu run from right to left. Qt mirrors a window by itself, QFluentWidgets paints a few things on fixed places (v3.6.3).

Without this, rows of buttons began on the left, arrows and magnifying glasses stood on top of the text, headings of the menu
were cut off and the name of the program lay on the way back. Only called for languages that need it.
"""
from __future__ import annotations

from PySide6.QtCore import QRect, QRectF, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QApplication, QLineEdit, QPushButton
from qfluentwidgets import ComboBox, FlowLayout, FluentIcon as FIF, FluentWindow, LineEdit, isDarkTheme
from qfluentwidgets.common.color import autoFallbackThemeColor
from qfluentwidgets.common.icon import drawIcon
from qfluentwidgets.components.navigation.navigation_widget import NavigationItemHeader, NavigationPushButton
from qfluentwidgets.components.widgets.label import FluentLabelBase
from qfluentwidgets.components.widgets.spin_box import SpinBoxBase

_done = False


def mirror(app: QApplication) -> None:
    """Before the first window."""
    global _done
    app.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    if _done:
        return
    _done = True
    _rows()
    _fields()
    _texts()
    _menu()


def _rows() -> None:
    old = FlowLayout._doLayout

    def flow(self, rect: QRect, move: bool) -> int:
        height, parent = old(self, rect, move), self.parentWidget()
        if move and not self.needAni and parent is not None and parent.isRightToLeft():
            for item in self._items:
                if item.widget() is None or not item.widget().isHidden():
                    box = item.geometry()
                    item.setGeometry(QRect(rect.left() + rect.right() - box.right(), box.y(), box.width(), box.height()))
        return height

    FlowLayout._doLayout = flow


def _fields() -> None:
    old_paint, old_margins, old_spin = ComboBox.paintEvent, QLineEdit.setTextMargins, SpinBoxBase.__init__

    def paint(self, e) -> None:
        if not self.isRightToLeft():
            old_paint(self, e)
            return
        QPushButton.paintEvent(self, e)
        painter = QPainter(self)
        painter.setRenderHints(QPainter.RenderHint.Antialiasing)
        if self.isHover or self.isPressed:
            painter.setOpacity(0.8 if self.isHover else 0.7)
        place = QRectF(12, self.height() / 2 - 5 + self.arrowAni.y, 10, 10)
        FIF.ARROW_DOWN.render(painter, place, **({} if isDarkTheme() else {"fill": "#646464"}))

    def margins(self, left: int, top: int, right: int, bottom: int) -> None:
        old_margins(self, *((right, top, left, bottom) if self.isRightToLeft() else (left, top, right, bottom)))

    def spin(self, *args, **kw) -> None:
        old_spin(self, *args, **kw)
        self.setLayoutDirection(Qt.LayoutDirection.LeftToRight)     # a figure and its two arrows

    ComboBox.paintEvent = paint
    LineEdit.setTextMargins = margins
    SpinBoxBase.__init__ = spin


def _texts() -> None:
    old_label, old_header, old_size = FluentLabelBase._init, NavigationItemHeader.paintEvent, FluentWindow.resizeEvent

    def label(self):
        """A lone figure would stand on the left, under a heading on the right."""
        out = old_label(self)
        if self.isRightToLeft():
            self.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignAbsolute | Qt.AlignmentFlag.AlignVCenter)
        return out

    def header(self, e) -> None:
        if not self.isRightToLeft() or self.isCompacted or not self.height():
            old_header(self, e)
            return
        painter = QPainter(self)
        painter.setOpacity(min(1.0, self.height() / max(1, self._targetHeight)))
        painter.setFont(self.font())
        painter.setPen(self.textColor())
        painter.drawText(QRectF(0, 0, self.width() - 16, self.height()),
                         Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignAbsolute | Qt.AlignmentFlag.AlignVCenter, self.text())

    def size(self, e) -> None:
        old_size(self, e)
        if self.isRightToLeft():
            self.titleBar.move(0, 0)        # the 46 pixels for the way back are on the right

    FluentLabelBase._init = label
    NavigationItemHeader.paintEvent = header
    FluentWindow.resizeEvent = size


def _menu() -> None:
    """The menu at the side: the icon stands before its word, and that is on the right."""
    old, old_bar = NavigationPushButton.paintEvent, NavigationPushButton.indicatorRect

    def bar(self) -> QRectF:
        place = old_bar(self)
        return QRectF(self.width() - place.right(), place.y(), place.width(), place.height()) if self.isRightToLeft() else place

    def paint(self, e) -> None:
        if not self.isRightToLeft() or self.isCompacted:
            old(self, e)
            return
        painter, wide, tint = QPainter(self), self.width(), 255 if isDarkTheme() else 0
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        painter.setPen(Qt.PenStyle.NoPen)
        if self.isPressed or not self.isEnabled():
            painter.setOpacity(0.7 if self.isEnabled() else 0.4)
        chosen, near = self._canDrawIndicator(), self.isEnter or self.isAboutSelected
        if chosen or near and self.isEnabled():
            painter.setBrush(QColor(tint, tint, tint, 6 if chosen and self.isEnter or self.isAboutSelected else 10))
            painter.drawRoundedRect(self.rect(), 5, 5)
        if chosen:
            painter.setBrush(autoFallbackThemeColor(self.lightIndicatorColor, self.darkIndicatorColor))
            painter.drawRoundedRect(self.indicatorRect(), 1.5, 1.5)
        inset, icon = self._margins().left(), not self.icon().isNull()
        drawIcon(self._icon, painter, QRectF(wide - 27.5 - inset, 10, 16, 16))
        painter.setFont(self.font())
        painter.setPen(self.textColor())
        painter.drawText(QRectF(13, 0, wide - 13 - inset - (44 if icon else 16), self.height()),
                         Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignAbsolute | Qt.AlignmentFlag.AlignVCenter, self.text())

    NavigationPushButton.paintEvent = paint
    NavigationPushButton.indicatorRect = bar
