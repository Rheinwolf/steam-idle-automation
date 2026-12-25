"""One message of the messenger, drawn by hand: texts of other people are plain text here, never HTML."""
from __future__ import annotations

import contextlib
import io
import time
from dataclasses import dataclass

from PySide6.QtCore import QDateTime, QLocale, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QTextDocument, QTextOption, QAbstractTextDocumentLayout, QPalette
from PySide6.QtWidgets import QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import isDarkTheme, themeColor

PAD, SIDE, GAP = 12, 8, 4


@dataclass(frozen=True)
class View:
    """What one message looks like right now; equal views are not drawn again."""
    id: str
    text: str
    mine: bool
    who: str = ""           # name above it, in groups
    when: int = 0
    state: str = ""         # sent, waiting, read …
    covered: bool = False
    secret: bool = False
    end: int = 0            # the second it destroys itself, 0 = it does not burn


def moment(stamp: int) -> str:
    when, here = QDateTime.fromSecsSinceEpoch(stamp), QLocale()
    if when.date() == QDateTime.currentDateTime().date():
        return here.toString(when.time(), QLocale.FormatType.ShortFormat)
    return here.toString(when, QLocale.FormatType.ShortFormat)


def left(seconds: int) -> str:
    return f"{seconds // 3600}:{seconds % 3600 // 60:02}:{seconds % 60:02}" if seconds >= 3600 else f"{seconds // 60}:{seconds % 60:02}"


class Bubble(QWidget):
    tapped = Signal(str)            # id of a covered message
    menu = Signal(str, object)      # id, place on the screen

    def __init__(self, view: View, size: int, parent=None) -> None:
        super().__init__(parent)
        self.view, self.size_px = view, size
        self.doc = QTextDocument(self)
        self.doc.setDocumentMargin(0)
        option = QTextOption()
        option.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
        self.doc.setDefaultTextOption(option)
        self._room = 0
        self.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.show_view(view, size)

    def show_view(self, view: View, size: int) -> None:
        self.view, self.size_px = view, size
        font = QFont(self.font())
        font.setPixelSize(size)
        font.setItalic(view.covered)
        self.doc.setDefaultFont(font)
        self.doc.setPlainText(view.text)
        self.setCursor(Qt.CursorShape.PointingHandCursor if view.covered else Qt.CursorShape.ArrowCursor)
        self.setAccessibleName(f"{view.who} {view.text} {self.foot()}".strip())
        self._fit()

    def foot(self) -> str:
        v = self.view
        fuse = left(max(0, v.end - int(time.time()))) if v.end else ""
        return " · ".join(x for x in (moment(v.when) if v.when else "", v.state, fuse) if x)

    def _small(self, bold: bool = False) -> QFont:
        font = QFont(self.font())
        font.setPixelSize(max(9, self.size_px - 3))
        font.setBold(bold)
        return font

    def set_room(self, width: int) -> None:
        if width != self._room:
            self._room = width
            self._fit()

    def _fit(self) -> None:
        """As wide as its text, at most three quarters of the page."""
        if self._room <= 0:
            return
        small, bold = QFontMetrics(self._small()), QFontMetrics(self._small(True))
        most = max(120, self._room * 3 // 4 - 2 * PAD)
        self.doc.setTextWidth(-1)
        need = max(self.doc.idealWidth() + 2, small.horizontalAdvance(self.foot()) + 6,
                   bold.horizontalAdvance(self.view.who) if self.view.who else 0, 40)
        self._wide = min(most, int(need) + 1)
        self.doc.setTextWidth(self._wide)
        self._name = bold.height() + 2 if self.view.who else 0
        self._foot = small.height() + 3
        self.setFixedHeight(int(self.doc.size().height()) + self._name + self._foot + 2 * SIDE + GAP)
        self.update()

    def box(self) -> QRectF:
        wide = self._wide + 2 * PAD
        mine_right = self.view.mine != (self.layoutDirection() == Qt.LayoutDirection.RightToLeft)
        return QRectF(self.width() - wide - 2 if mine_right else 2, 0, wide, self.height() - GAP)

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self._room <= 0:
            return
        p, dark, v = QPainter(self), isDarkTheme(), self.view
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        box = self.box()
        back = QColor(themeColor()) if v.mine else QColor(255, 255, 255) if dark else QColor(0, 0, 0)
        back.setAlpha(70 if v.mine and dark else 48 if v.mine else 24 if dark else 14)
        p.setPen(themeColor() if self.hasFocus() else Qt.PenStyle.NoPen)
        p.setBrush(back)
        p.drawRoundedRect(box.adjusted(.5, .5, -.5, -.5), 10, 10)
        ink = QColor(255, 255, 255) if dark else QColor(20, 20, 20)
        faint = QColor(ink)
        faint.setAlpha(165)
        x, y = box.x() + PAD, box.y() + SIDE
        if v.who:
            p.setFont(self._small(True))
            p.setPen(ink)
            p.drawText(QRectF(x, y, self._wide, self._name), int(Qt.AlignmentFlag.AlignLeading | Qt.AlignmentFlag.AlignTop),
                       QFontMetrics(p.font()).elidedText(v.who, Qt.TextElideMode.ElideRight, self._wide))
            y += self._name
        p.save()
        p.translate(QPointF(x, y))
        look = QAbstractTextDocumentLayout.PaintContext()
        look.palette.setColor(QPalette.ColorRole.Text, ink)
        self.doc.documentLayout().draw(p, look)
        p.restore()
        p.setFont(self._small())
        p.setPen(faint)
        p.drawText(QRectF(x, box.bottom() - SIDE - self._foot + 2, self._wide, self._foot),
                   int(Qt.AlignmentFlag.AlignTrailing | Qt.AlignmentFlag.AlignVCenter), self.foot())

    def mouseReleaseEvent(self, e) -> None:  # noqa: N802
        if e.button() == Qt.MouseButton.LeftButton and self.view.covered and self.box().contains(e.position()):
            self.tapped.emit(self.view.id)

    def keyPressEvent(self, e) -> None:  # noqa: N802
        if self.view.covered and e.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            self.tapped.emit(self.view.id)
        else:
            super().keyPressEvent(e)

    def contextMenuEvent(self, e) -> None:  # noqa: N802
        self.menu.emit(self.view.id, e.globalPos())
