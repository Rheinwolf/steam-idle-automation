"""A small card while the window is away for an update (v4.7.3).

The program ends and starts again, for a few seconds there was simply nothing: it looked like a crash.
Now the old program puts a card in the place of its window, the new one lays its own exactly on top as the
very first thing it does, and only then the old program leaves. The hand-over runs through one variable of
the environment (an older version simply ignores it) and an empty file as the sign "mine is up".
"""
from __future__ import annotations

import contextlib
import os
import time
from dataclasses import dataclass
from typing import Callable, Optional

from PySide6.QtCore import QEventLoop, QPoint, QRect, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QGuiApplication, QPainter
from PySide6.QtWidgets import QApplication, QWidget

from .. import __version__, config as cfg, safe_store, updater
from ..debug_log import dlog_info

MARK = "SIA_UPDATE_CARD"
SIGN = "update_card.up"
FIRST = "4.7.3"             # older versions do not lay a card of their own
WAIT = 45.0                 # seconds at most for the card of the new one; a virus scanner may look at it first
SIZE = (480, 176)
STEPS = 3
UPDATE, RESTART = "update", "restart"


@dataclass(frozen=True)
class Note:
    """What the new program has to know: middle of the card, reason, and whether it lies behind other windows."""
    x: int
    y: int
    why: str = UPDATE
    behind: bool = False

    def pack(self) -> str:
        return f"{self.x},{self.y},{self.why},{int(self.behind)}"


def unpack(raw: Optional[str]) -> Optional[Note]:
    try:
        x, y, why, behind = str(raw or "").split(",")
        return Note(int(x), int(y), RESTART if why == RESTART else UPDATE, behind == "1")
    except ValueError:
        return None


def is_up() -> bool:
    """Has the new program laid its card?"""
    try:
        return os.path.exists(safe_store.inside(cfg.DATA_DIR, SIGN))
    except OSError:
        return False


def _forget() -> None:
    with contextlib.suppress(OSError):      # not there, or the folder cannot be written to
        os.unlink(safe_store.inside(cfg.DATA_DIR, SIGN))


class UpdateCard(QWidget):
    """Painted by hand: it stands before the look of the program is loaded."""

    def __init__(self, t, note: Note, version: str, step: int, *, dark: bool = True, accent: str = "#66c0f4") -> None:
        super().__init__(None, Qt.WindowType.SplashScreen | Qt.WindowType.FramelessWindowHint
                         | (Qt.WindowType.Widget if note.behind else Qt.WindowType.WindowStaysOnTopHint))
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.t, self.note, self.step, self.dark, self.accent = t, note, step, dark, QColor(accent)
        self.title = t("uc_update", version=version) if note.why == UPDATE else t("uc_restart")
        self.icon = QGuiApplication.windowIcon()
        self.setWindowTitle(self.title)
        self.setAccessibleName(self.title + ". " + t("uc_text"))
        self.setFixedSize(*SIZE)
        middle = QPoint(note.x, note.y)
        room = (QGuiApplication.screenAt(middle) or QGuiApplication.primaryScreen()).availableGeometry()
        x, y = middle.x() - SIZE[0] // 2, middle.y() - SIZE[1] // 2
        self.move(max(room.left(), min(x, room.right() - SIZE[0])), max(room.top(), min(y, room.bottom() - SIZE[1])))

    def put_up(self) -> None:
        self.show()
        if self.note.behind:
            self.lower()
        self.paint_now()

    def go_on(self, step: int) -> None:
        self.step = step
        self.paint_now()

    def paint_now(self) -> None:
        """What comes next keeps this thread busy, so the picture has to be on the screen before."""
        self.repaint()
        QApplication.processEvents(QEventLoop.ProcessEventsFlag.ExcludeUserInputEvents, 50)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        p.setPen(QColor(255, 255, 255, 40) if self.dark else QColor(0, 0, 0, 45))
        p.setBrush(QColor("#1f2430" if self.dark else "#f9f9f9"))
        p.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5), 10, 10)
        w, rtl = self.width(), QGuiApplication.layoutDirection() == Qt.LayoutDirection.RightToLeft
        self.icon.paint(p, QRect(w - 24 - 48 if rtl else 24, 24, 48, 48))
        words = QRect(24 if rtl else 88, 20, w - 112, 100)
        side = Qt.AlignmentFlag.AlignLeft       # Qt turns it round for Arabic by itself
        big, small = QFont(self.font()), QFont(self.font())
        big.setPixelSize(19)
        big.setBold(True)
        small.setPixelSize(13)
        ink, pale = QColor("#ffffff" if self.dark else "#1a1a1a"), QColor("#b9c0cc" if self.dark else "#5a5a5a")
        p.setPen(ink)
        p.setFont(big)
        p.drawText(QRect(words.x(), words.y(), words.width(), 28), side | Qt.AlignmentFlag.AlignVCenter, self.title)
        p.setPen(pale)
        p.setFont(small)
        p.drawText(QRect(words.x(), words.y() + 32, words.width(), 56),
                   int(side | Qt.AlignmentFlag.AlignTop) | int(Qt.TextFlag.TextWordWrap), self.t("uc_text"))
        p.drawText(QRect(24, 116, w - 48, 20), side | Qt.AlignmentFlag.AlignVCenter, self.t(f"uc_step{self.step}"))
        gap, y = 6, 146
        part = (w - 48 - gap * (STEPS - 1)) / STEPS
        p.setPen(Qt.PenStyle.NoPen)
        for n in range(STEPS):
            done = (STEPS - 1 - n if rtl else n) < self.step
            p.setBrush(self.accent if done else QColor(255, 255, 255, 36) if self.dark else QColor(0, 0, 0, 30))
            p.drawRoundedRect(QRectF(24 + n * (part + gap), y, part, 5), 2.5, 2.5)


# -- the old program -------------------------------------------------------------------------------
class OldCard:
    """Put up before the window goes, taken away when the new program has its own card."""

    def __init__(self, win, version: str, why: str, dark: bool) -> None:
        state = win.background.state()
        middle = win.mapToGlobal(win.rect().center())
        self.version = version
        self.card: Optional[UpdateCard] = None
        if state in ("front", "behind") and win.settings.qt_update_card:        # hidden before, hidden after
            self.card = UpdateCard(win.t, Note(middle.x(), middle.y(), why, state == "behind"), version, 1, dark=dark,
                                   accent=win.settings.qt_accent or "#66c0f4")
            self.card.put_up()

    def pass_on(self, start: Callable[[], None]) -> None:
        """Start the new program and wait for its card."""
        if self.card is None:
            start()
            return
        knows = updater.parse_version(self.version) >= updater.parse_version(FIRST)
        try:
            self.card.go_on(2)
            if knows:
                _forget()
                os.environ[MARK] = self.card.note.pack()
            start()
            end = time.monotonic() + WAIT
            while knows and time.monotonic() < end and not is_up():
                QApplication.processEvents(QEventLoop.ProcessEventsFlag.ExcludeUserInputEvents, 50)
                time.sleep(0.03)
        finally:
            os.environ.pop(MARK, None)
            self.card.close()
            self.card = None


# -- the new program -------------------------------------------------------------------------------
def left_behind(env=None) -> Optional[Note]:
    """The note of the old program. Taken out at once, the games we start must not inherit it."""
    return unpack((os.environ if env is None else env).pop(MARK, None))


def say_up() -> None:
    """The old program may go now."""
    try:
        with open(safe_store.inside(cfg.DATA_DIR, SIGN), "w", encoding="utf-8"):
            pass
    except OSError as exc:
        dlog_info("update", f"the old program was not told that the card is up: {exc}")


def take_over(note: Note, t, dark: bool, accent: str) -> UpdateCard:
    card = UpdateCard(t, note, __version__, 2, dark=dark, accent=accent)
    card.put_up()
    return card


def put_away(card: UpdateCard) -> None:
    """The window stands; the old program has read the sign and is gone."""
    card.close()
    _forget()
