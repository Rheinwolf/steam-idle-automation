"""The year in review as a personnel file: turn the pages, choose the year, save pictures (v1.9.8)."""
from __future__ import annotations

import contextlib
import datetime as _dt
import io
import time
import webbrowser
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QEasingCurve, QRect, QRectF, Qt, QUrl, QVariantAnimation, Signal
from PySide6.QtGui import QDesktopServices, QImage, QPainter, QPixmap
from PySide6.QtWidgets import QFileDialog, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, ComboBox

from .. import config as cfg, hidden_games, idle_review, play_history, steam_replay
from .common import flow_row, guard_wheel, in_background, mnemonic_safe, plain, tell
from .extras_view import ReadBar, account
from .review_pages import H, PAGES, SHEET, W, Artist, draw, pages, spoken, tab_rect
from .tool_dialogs import ToolDialog, show

TURN_MS, STAMP_MS = 280, 260
SAVE_SCALE = 2          # saved pictures have 2400 × 1520 pixels


class FileView(QWidget):
    """Shows one page and turns to the next one. Painted once per page and size, then only copied."""
    turned = Signal(int)

    def __init__(self, tr, parent=None) -> None:
        super().__init__(parent)
        self.t = tr
        self.review: Optional[idle_review.Review] = None
        self.opts: dict = dict(idle_review.DEFAULTS)
        self.index = 0
        self.old: Optional[QPixmap] = None
        self._drawn: dict[int, QPixmap] = {}
        self.setMinimumSize(480, 304)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.turn = QVariantAnimation(self, startValue=0.0, endValue=1.0, duration=TURN_MS)
        self.turn.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.turn.valueChanged.connect(lambda _v: self.update())
        self.turn.finished.connect(self._turned)
        self.press = QVariantAnimation(self, startValue=2.4, endValue=1.0, duration=STAMP_MS)
        self.press.setEasingCurve(QEasingCurve.Type.InQuad)
        self.press.valueChanged.connect(lambda _v: self.update())

    @property
    def pages(self) -> tuple[str, ...]:
        return pages(self.opts)

    # -- what it shows
    def show_review(self, review: idle_review.Review, opts: dict) -> None:
        self.review, self.opts = review, opts
        self._drawn.clear()
        self.setAccessibleName(plain(self.t("rv_title", year=review.year)))
        self.setAccessibleDescription(spoken(self.t, review, opts))
        self.update()

    def go(self, index: int) -> None:
        index = max(0, min(len(self.pages) - 1, index))
        if index == self.index or self.review is None:
            return
        self.turn.stop()
        self.press.stop()
        self.old = self._page(self.index) if self.opts["review_animate"] else None
        self.index = index
        if self.old is not None:
            self.turn.start()
        self.turned.emit(index)
        self.update()

    def _turned(self) -> None:
        self.old = None
        if self._stamps():
            self.press.start()
        self.update()

    def _stamps(self) -> bool:
        return self.review is not None and self.pages[self.index] == "letter" and bool(self.opts["review_humor"]) \
            and not self.review.empty

    # -- painting
    def _frame(self) -> QRectF:
        scale = min(self.width() / W, self.height() / H)
        return QRectF((self.width() - W * scale) / 2, (self.height() - H * scale) / 2, W * scale, H * scale)

    def _page(self, index: int) -> QPixmap:
        """Without the stamp, which comes down on top of it."""
        page = self._drawn.get(index)
        if page is None:
            frame, ratio = self._frame(), self.devicePixelRatioF()
            page = QPixmap(max(1, round(frame.width() * ratio)), max(1, round(frame.height() * ratio)))
            p = QPainter(page)
            p.scale(page.width() / W, page.height() / H)
            assert self.review is not None
            draw(p, self.t, self.review, self.opts, self.pages[index], stamp=False)
            p.end()
            self._drawn[index] = page
        return page

    def paintEvent(self, _e) -> None:  # noqa: N802
        if self.review is None:
            return
        p, frame = QPainter(self), self._frame()
        page = self._page(self.index)
        p.drawPixmap(frame, page, QRectF(page.rect()))
        scale = frame.width() / W
        if self.old is not None:            # the old sheet folds away towards the middle of the folder
            left = 1.0 - float(self.turn.currentValue() or 0.0)
            grow = page.width() / W
            sheet = QRectF(SHEET.x() * grow, SHEET.y() * grow, SHEET.width() * grow, SHEET.height() * grow)
            target = QRectF(frame.x() + SHEET.x() * scale, frame.y() + SHEET.y() * scale,
                            SHEET.width() * scale * left, SHEET.height() * scale)
            p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
            p.drawPixmap(target, self.old, sheet)
        elif self._stamps():
            p.translate(frame.topLeft())
            p.scale(scale, scale)
            p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.TextAntialiasing)
            moving = self.press.state() == QVariantAnimation.State.Running
            size = float(self.press.currentValue()) if moving else 1.0
            Artist(p, self.t, self.review, self.opts).stamp(size, min(1.0, 1.7 - size / 2) if moving else 1.0)
        p.end()

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._drawn.clear()
        self.old = None

    # -- mouse and keys
    def tab_at(self, pos) -> Optional[int]:
        frame = self._frame()
        scale = frame.width() / W
        x, y = (pos.x() - frame.x()) / scale, (pos.y() - frame.y()) / scale
        return next((i for i in range(len(self.pages)) if tab_rect(i).contains(x, y)), None)

    def mouseMoveEvent(self, e) -> None:  # noqa: N802
        hand = self.tab_at(e.position()) is not None
        self.setCursor(Qt.CursorShape.PointingHandCursor if hand else Qt.CursorShape.ArrowCursor)

    def mousePressEvent(self, e) -> None:  # noqa: N802
        tab = self.tab_at(e.position())
        if tab is not None and e.button() == Qt.MouseButton.LeftButton:
            self.go(tab)

    def keyPressEvent(self, e) -> None:  # noqa: N802
        step = {Qt.Key.Key_Right: 1, Qt.Key.Key_Down: 1, Qt.Key.Key_PageDown: 1,
                Qt.Key.Key_Left: -1, Qt.Key.Key_Up: -1, Qt.Key.Key_PageUp: -1}.get(e.key())
        if step is None:
            super().keyPressEvent(e)
        else:
            self.go(self.index + step)


def picture(t, review: idle_review.Review, opts: dict, key: str) -> QImage:
    image = QImage(QRect(0, 0, int(W) * SAVE_SCALE, int(H) * SAVE_SCALE).size(), QImage.Format.Format_RGB32)
    p = QPainter(image)
    p.scale(SAVE_SCALE, SAVE_SCALE)
    draw(p, t, review, opts, key)
    p.end()
    return image


class ReviewDialog(ToolDialog):
    def __init__(self, win, year: Optional[int] = None) -> None:
        super().__init__(win, "rv_button", "rv_hint", width=1240, height=940)
        t = self.t
        self.opts = idle_review.options_from(win.settings)
        self.wanted = year
        self.data: Optional[tuple] = None
        self.replays: dict[int, steam_replay.Replay] = {}       # asked once per year while the window is open
        self.sid = ""
        row = flow_row()
        row.addWidget(BodyLabel(plain(t("rv_year")), self))
        self.pick = ComboBox(self)
        guard_wheel(self.pick)
        self.pick.setMinimumWidth(110)
        self.pick.currentIndexChanged.connect(self._year_changed)
        row.addWidget(self.pick)
        self.read = ReadBar(win, self)
        self.read.setMinimumWidth(420)
        self.read.changed.connect(self.load)
        row.addWidget(self.read)
        self.viewLayout.addLayout(row)
        self.view = FileView(t, self)
        self.viewLayout.addWidget(self.view, 1)
        self.viewLayout.addWidget(self.status)
        self.save_btn = self.button("rv_save", self.save_one, primary=True)
        self.all_btn = self.button("rv_save_all", self.save_all)
        self.steam_btn = self.button("rv_rp_open", self.open_steam)
        for btn in (self.save_btn, self.all_btn, self.steam_btn):
            btn.setEnabled(False)
        self.steam_btn.setVisible(self.opts["review_steam"])
        self.view.setFocus()
        self.load()

    def load(self) -> None:
        win, sid = self.win, play_history.account_of(self.win.settings)
        self.sid = sid
        owner = account(win.settings)
        names = {g.appid: g.name for g in win.games()}
        total = sum(g.achievements_unlocked > 0 for g in win.games())

        def work():
            history = idle_review.load(cfg.DATA_DIR, sid)
            return history, win.live.engine.extras.cache().times_of(owner), names, total

        in_background(self, work, self._loaded)

    def _loaded(self, answer) -> None:
        if self.closed:
            return
        if isinstance(answer, Exception):
            self.status.setText(str(answer))
            return
        self.data = answer
        years = [str(y) for y in idle_review.years(answer[0], answer[1], time.time())]
        chosen = self.pick.currentText() or str(self.wanted or years[0])
        self.pick.blockSignals(True)
        self.pick.clear()
        self.pick.addItems(years)
        self.pick.setCurrentIndex(years.index(chosen) if chosen in years else 0)
        self.pick.blockSignals(False)
        for btn in (self.save_btn, self.all_btn, self.steam_btn):
            btn.setEnabled(True)
        self._year_changed()

    def _year_changed(self, _index: int = 0) -> None:
        if self.data is None or not self.pick.currentText():
            return
        history, times, names, total = self.data
        year = int(self.pick.currentText())
        review = idle_review.build(history, times, year, time.time(), self.opts, names, total,
                                   hidden_games.gone(self.win.settings, hidden_games.TOOLS))
        if self.opts["review_steam"]:
            asked = year in self.replays
            review.replay = self.replays.setdefault(year, steam_replay.Replay(year))
            self.view.show_review(review, self.opts)
            if not asked:
                self._ask_steam(year)
        else:
            self.view.show_review(review, self.opts)

    # -- Steam Replay
    def _ask_steam(self, year: int) -> None:
        s, sid = self.win.settings, self.sid
        secure, key = s.free_steam_login_secure, s.api_key.strip()

        def done(answer) -> None:
            if self.closed:
                return
            found = answer if isinstance(answer, steam_replay.Replay) else steam_replay.Replay(year, steam_replay.CHANGED)
            self.replays[year] = found
            review = self.view.review
            if review is not None and review.year == year:
                review.replay = found
                self.view.show_review(review, self.opts)

        in_background(self, lambda: steam_replay.fetch(sid, year, secure, key), done)

    def open_steam(self) -> None:
        address = steam_replay.page_address(int(self.pick.currentText()), self.opts["review_steam_open"])
        if address.startswith("steam:"):
            QDesktopServices.openUrl(QUrl(address))
        else:
            webbrowser.open(address)

    # -- pictures
    def _name(self, key: str) -> str:
        assert self.view.review is not None
        return f"idle-review-{self.view.review.year}-{PAGES.index(key) + 1}-{key}.png"

    def _write(self, path: Path, key: str) -> bool:
        if picture(self.t, self.view.review, self.opts, key).save(str(path), "PNG"):
            return True
        tell(self.win, str(path), error=True)
        return False

    def save_one(self) -> None:
        key = self.view.pages[self.view.index]
        path, _kind = QFileDialog.getSaveFileName(self.win, plain(self.t("rv_save")), str(Path.home() / self._name(key)),
                                                  "PNG (*.png)")
        if path:
            target = Path(path if path.lower().endswith(".png") else path + ".png")
            if self._write(target, key):
                self.status.setText(self.t("rv_saved", path=target))

    def save_all(self) -> None:
        folder = QFileDialog.getExistingDirectory(self.win, plain(self.t("rv_save_all")), str(Path.home()))
        review = self.view.review
        steam = review is not None and review.replay is not None and review.replay.state == steam_replay.READY
        wanted = [key for key in self.view.pages if key != "replay" or steam]       # no picture of "nothing there"
        if folder and all(self._write(Path(folder) / self._name(key), key) for key in wanted):
            self.status.setText(self.t("rv_saved", path=folder))

    def on_close(self) -> None:
        self.view.turn.stop()
        self.view.press.stop()


def reminder(t, settings, today: Optional[_dt.date] = None) -> str:
    """The line on the statistics page around New Year, else ""."""
    year = idle_review.reminder_year(settings, today)
    return "" if year is None else mnemonic_safe(plain(t("rv_remind_line", year=year)))


def open_review(win) -> None:
    show(ReviewDialog(win, idle_review.season(_dt.date.today())))
