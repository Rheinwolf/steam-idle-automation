"""The window's life around the edges: icon next to the clock, closing, and the remembered place on the screen.

Analogy: closing the window only shuts the shop door; the icon next to the clock is the light that
stays on in the back room. A click on it shows what is going on, the menu opens the door again.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, QRectF, Qt, QTimer
from PySide6.QtGui import QAction, QColor, QCursor, QGuiApplication, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QMenu, QSystemTrayIcon, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, MessageBoxBase, PrimaryPushButton, ProgressBar,
                                PushButton, StrongBodyLabel, SubtitleLabel, isDarkTheme)

from .. import __version__, config as cfg, tray_places, window_memory
from ..debug_log import dlog_info, dlog_warn
from ..tray_info import mode_lines, panel_position, summary_line
from .common import ask, mnemonic_safe, plain, tell
from .full_screen import FullScreen, normal_rect

STATUS_MS = 3000
NOTE_ICON_MS = 25_000       # a borrowed icon stays this long for its notification
STATUS_MS_OPEN = 10_000            # while the window itself shows everything
RETRY_MS = 15_000
PLACE_MS = 60_000           # how often to look whether the icon is still switched on in the taskbar settings
FIRST_PLACE_MS = 5_000      # a new icon needs a moment until Windows has an entry for it
PANEL_WIDTH = 380
REOPEN_SECONDS = 0.3        # the click that closed the overview must not open it again
STATE_COLORS = {"running": "#6ccb5f", "standby": "#f0b429", "off": "#8a8a8a"}


def window_file() -> Path:
    """Own file: Qt counts in scaled pixels, other parts in real ones."""
    return cfg.WINDOW_FILE.with_name("window_qt.json")


def monitors() -> list[window_memory.Monitor]:
    primary = QGuiApplication.primaryScreen()
    out = []
    for screen in QGuiApplication.screens():
        g, w = screen.geometry(), screen.availableGeometry()
        out.append(window_memory.Monitor(g.x(), g.y(), g.width(), g.height(), (w.x(), w.y(), w.width(), w.height()),
                                         screen is primary, screen.name()))
    return out


class ModeCard(QWidget):
    """One mode in the overview: name, state, bar and one line of numbers."""

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 6)
        lay.setSpacing(3)
        row = QHBoxLayout()
        self.title, self.state = BodyLabel("", self), CaptionLabel("", self)
        row.addWidget(self.title)
        row.addStretch(1)
        row.addWidget(self.state)
        lay.addLayout(row)
        self.bar = ProgressBar(self, useAni=False)
        self.bar.setRange(0, 1000)
        lay.addWidget(self.bar)
        self.detail = CaptionLabel("", self)
        self.detail.setTextColor("#606060", "#a5a5a5")
        lay.addWidget(self.detail)

    def show_card(self, card: dict, state: str) -> None:
        self.title.setText(card["title"])
        self.state.setText(state)
        color = STATE_COLORS[card["state"]]
        self.state.setTextColor(color, color)
        self.bar.setValue(round(max(0.0, min(1.0, card["fraction"])) * 1000))
        self.detail.setText(card["detail"])


class TrayPanel(QWidget):
    """The small overview above the icon. A click elsewhere or Esc closes it."""

    def __init__(self, background: "Background") -> None:
        super().__init__(None, Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint
                         | Qt.WindowType.NoDropShadowWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.background, t = background, background.t
        self.closed_at = 0.0
        self.setFixedWidth(PANEL_WIDTH)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(18, 14, 18, 14)
        lay.setSpacing(4)
        row = QHBoxLayout()
        row.addWidget(StrongBodyLabel(plain(t("title")), self))
        row.addStretch(1)
        self.pill = CaptionLabel("", self)
        row.addWidget(self.pill)
        lay.addLayout(row)
        self.cards = [ModeCard(self) for _ in range(3)]
        for card in self.cards:
            lay.addWidget(card)
        row = QHBoxLayout()
        self.open_btn = PrimaryPushButton(mnemonic_safe(plain(t("tray_open"))), self)
        self.open_btn.clicked.connect(lambda: (self.close(), background.show_window()))
        self.quit_btn = PushButton(mnemonic_safe(plain(t("tray_quit"))), self)
        self.quit_btn.clicked.connect(lambda: (self.close(), background.quit()))
        row.addWidget(self.open_btn, 1)
        row.addWidget(self.quit_btn, 1)
        lay.addLayout(row)
        self.hint = CaptionLabel(t("tray_panel_hint"), self)        # v3.8.5
        self.hint.setWordWrap(True)
        self.hint.setTextColor("#606060", "#a5a5a5")
        lay.addWidget(self.hint)

    def paintEvent(self, _e) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        dark = isDarkTheme()
        p.setPen(QPen(QColor(255, 255, 255, 40) if dark else QColor(0, 0, 0, 45)))
        p.setBrush(QColor("#2b2b2b" if dark else "#f9f9f9"))
        p.drawRoundedRect(QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5), 9, 9)

    def refresh(self, status: dict) -> None:
        t = self.background.t
        cards = mode_lines(status, t)
        for widget, card in zip(self.cards, cards):
            widget.show_card(card, t("tray_state_" + card["state"]))
        active = any(c["state"] != "off" for c in cards)
        color = STATE_COLORS["running" if active else "off"]
        self.pill.setTextColor(color, color)
        self.pill.setText(t("tray_pill_active" if active else "tray_pill_idle"))

    def open_at(self, pos: QPoint) -> None:
        screen = QGuiApplication.screenAt(pos) or QGuiApplication.primaryScreen()
        work = screen.availableGeometry()
        self.adjustSize()
        self.move(*panel_position(pos.x(), pos.y(), self.width(), self.height(),
                                  (work.x(), work.y(), work.width(), work.height())))
        self.show()

    def hideEvent(self, e) -> None:  # noqa: N802
        self.closed_at = time.monotonic()
        super().hideEvent(e)


class CloseDialog(MessageBoxBase):
    """Keep running next to the clock, quit, or stay."""

    def __init__(self, win) -> None:
        super().__init__(win)
        t = win.t
        self.action = ""
        text = BodyLabel(t("close_ask_text"), self)
        text.setWordWrap(True)
        text.setMinimumWidth(440)
        self.remember = CheckBox(plain(t("close_ask_remember")), self)
        for w in (SubtitleLabel(plain(t("close_ask_title")), self), text, self.remember):
            self.viewLayout.addWidget(w)
        self.yesButton.setText(plain(t("close_ask_tray")))
        self.quit_btn = PushButton(plain(t("close_ask_quit")), self.buttonGroup)
        self.quit_btn.clicked.connect(lambda: self.choose("quit"))
        self.buttonLayout.insertWidget(1, self.quit_btn, 1)
        self.cancelButton.setText(plain(t("close_ask_cancel")))

    def choose(self, action: str) -> None:
        self.action = action
        self.accept()

    def validate(self) -> bool:
        self.action = self.action or "tray"
        return True


class Background(QObject):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.hidden = False             # the window is only an icon now
        self.icon: Optional[QSystemTrayIcon] = None
        self.panel: Optional[TrayPanel] = None
        self.status: dict = {}
        self._asked = False
        self._menu_spec: list = []
        self._wanted: Optional[tuple] = None    # place and state a maximized window was left with
        self._menu = QMenu(win)
        self._timer = QTimer(self, interval=STATUS_MS)
        self._timer.timeout.connect(self.ask_status)
        self._retry = QTimer(self, interval=RETRY_MS)
        self._retry.timeout.connect(self.sync)
        self._place = QTimer(self, interval=PLACE_MS)
        self._place.timeout.connect(self.check_place)
        self.full = FullScreen(win)
        win.installEventFilter(self)

    # -- the remembered place ------------------------------------------------------------
    def restore_window(self) -> None:
        if not self.win.settings.remember_window:
            return
        saved = window_memory.load(window_file())
        if saved is None:
            return
        low = self.win.minimumSize()
        (x, y, w, h), mon, how = window_memory.restore_rect(saved, monitors(), low.width(), low.height())
        self.win.setGeometry(x, y, w, h)
        dlog_info("window", f"restored {saved.state} at {x},{y} {w}x{h} on {mon.name or 'monitor'} ({how})")
        flag = {"zoomed": Qt.WindowState.WindowMaximized, "fullscreen": Qt.WindowState.WindowFullScreen}
        if saved.state in flag:
            self.win.setWindowState(flag[saved.state])
            self._wanted = (QRect(x, y, w, h), flag[saved.state])
            self.full.remember(QRect(x, y, w, h), False)

    def check_monitor(self) -> None:
        """Shown for the first time: a maximized window must be on the monitor it was left on."""
        wanted, self._wanted = self._wanted, None
        if wanted is None:
            return
        rect, state = wanted
        want = QGuiApplication.screenAt(rect.center())
        if want is None or self.win.windowState() != state or want.geometry().contains(self.win.geometry().center()):
            return
        dlog_info("window", f"opened on the wrong monitor, moving it to {want.name()}")
        self.win.showNormal()
        self.win.setGeometry(rect)
        self.win.setWindowState(state)

    def save_window(self) -> None:
        win = self.win
        if not win.settings.remember_window:
            return
        rect = self.full.rect if win.isFullScreen() and self.full.rect is not None else normal_rect(win)
        x, y, w, h = rect.getRect()
        mon = window_memory.monitor_of(x, y, w, h, monitors())
        state = "fullscreen" if win.isFullScreen() else "zoomed" if win.isMaximized() else "normal"
        if not window_memory.save(window_file(), window_memory.WindowState(
                x, y, w, h, state, mon.name if mon else "", [mon.x, mon.y, mon.w, mon.h] if mon else [])):
            dlog_warn("window", "could not save the window position")

    # -- the icon -------------------------------------------------------------------------------
    @staticmethod
    def possible() -> bool:
        return QSystemTrayIcon.isSystemTrayAvailable()

    def sync(self) -> None:
        """Show the icon while it is wanted, remove it otherwise."""
        s = self.win.settings
        wanted = s.tray_always or s.close_action == "tray" or s.minimize_to_tray or self.hidden
        if wanted and self.icon is None and not self.possible():
            self._retry.start()         # right after signing in the taskbar may not be there yet
            return
        self._retry.stop()
        if wanted and self.icon is None:
            self.icon = QSystemTrayIcon(QGuiApplication.windowIcon(), self)
            self.icon.setToolTip(f"{plain(self.t('title'))} v{__version__}")
            self.icon.activated.connect(self._activated)
            self.icon.messageClicked.connect(self.show_window)
            self._fill_menu()
            self.icon.setContextMenu(self._menu)
            self.check_place()          # before Windows sees the icon: it reads the entry right then
            self.icon.show()
            self._timer.start()
            self._place.start()
            QTimer.singleShot(FIRST_PLACE_MS, self, self.check_place)
            self.ask_status()
        elif not wanted and self.icon is not None:
            self.remove_icon()
        self._timer.setInterval(STATUS_MS if self.hidden else STATUS_MS_OPEN)

    def remove_icon(self) -> None:
        self._timer.stop()
        self._retry.stop()
        self._place.stop()
        icon, self.icon = self.icon, None
        if icon is not None:
            icon.hide()
            icon.deleteLater()

    def check_place(self) -> None:
        """One entry in the taskbar settings, switched on if the user had switched it on."""
        s = self.win.settings
        shown, ticked = tray_places.tidy(s.tray_shown, s.tray_keep_shown)
        if shown is not None and shown != s.tray_shown:
            self.win.set_option("tray_shown", shown)
        if ticked and self.icon is not None and self.icon.isVisible():
            self.icon.hide()            # Windows looks at the entry when an icon arrives
            self.icon.show()

    def ask_status(self) -> None:
        if self._asked:
            return
        self._asked = True
        self.win.live.call(self.win.live.engine.remote_status, self, self._got_status)

    def _got_status(self, status: Any) -> None:
        self._asked = False
        if not isinstance(status, dict):
            return
        self.status = status
        if self.icon is not None and not self.win.updates.swapping:     # renamed file: Windows could make a new entry
            self.icon.setToolTip(f"{plain(self.t('title'))} – {summary_line(status, self.t)}")
            self._fill_menu()
        if self.panel is not None and self.panel.isVisible():
            self.panel.refresh(status)

    def menu_spec(self) -> list[tuple[str, str]]:
        """(text, action); no action = information, no text = a line."""
        t = self.t
        cards = mode_lines(self.status, t)
        spec = [(f"{t('title')} v{__version__}", ""), ("", "")]
        for card in cards:
            pct = "" if card["state"] == "off" else f" – {card['fraction'] * 100:.0f} %"
            spec.append((f"{card['title']}: {t('tray_state_' + card['state'])}{pct}", ""))
        on = {c["key"]: c["state"] != "off" for c in cards}
        spec += [("", ""), (t("tray_show_overview"), "overview"), (t("tray_open"), "open")]
        if self.win.isFullScreen():
            spec.append((t("full_leave"), "full_leave"))
        spec.append(("", ""))
        for mode in ("playtime", "achievements"):
            word = "stop" if on.get(mode) else "start"
            spec.append((t(f"tray_{word}_{mode}"), f"{mode}_{word}"))
        if self.win.settings.font_shuffle:      # the system writes this menu, so it can be read with any font
            spec += [("", ""), (t("fonts_shuffle_back"), "font_back")]
        return [*spec, ("", ""), (t("stopall_btn"), "stop_all"), (t("stopall_quit_btn"), "stop_all_quit")]

    def _fill_menu(self) -> None:
        spec = self.menu_spec()
        if spec == self._menu_spec or self._menu.isVisible():
            return                      # never rebuild it under the mouse
        self._menu_spec = spec
        self._menu.clear()
        for text, action in spec:
            if not text:
                self._menu.addSeparator()
                continue
            item = QAction(mnemonic_safe(text), self._menu)
            item.setEnabled(bool(action))
            item.triggered.connect(lambda _c=False, a=action: self.act(a))
            self._menu.addAction(item)
            if action == "open":
                self._menu.setDefaultAction(item)

    def _activated(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show_window()
        elif reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.toggle_panel()

    def toggle_panel(self) -> None:
        if self.panel is None:
            self.panel = TrayPanel(self)
        if self.panel.isVisible():
            self.panel.close()
        elif time.monotonic() - self.panel.closed_at > REOPEN_SECONDS:
            self.panel.refresh(self.status)
            self.panel.open_at(QCursor.pos())

    def act(self, action: str) -> None:
        live = self.win.live
        if action == "open":
            self.show_window()
        elif action == "overview":
            self.toggle_panel()
        elif action == "full_leave":
            self.full.leave("the menu of the icon")
        elif action == "quit":
            self.quit()
        elif action == "font_back":
            self.win.font_dice.home()
        elif action == "stop_all":
            self.win.stopper.stop()
        elif action == "stop_all_quit":
            self.win.stopper.quit()
        elif action == "achievements_start":
            # unlocking is never started blindly from a menu: show the window and ask like the button does
            self.show_window()
            if ask(self.win, self.t("tray_confirm_achievements")):
                live.start_mode("achievements")
        else:
            live.post(lambda: live.engine.remote_action(action, {}))
        QTimer.singleShot(400, self.ask_status)

    def notify(self, title: str, text: str, always: bool = False) -> None:
        """``always``: also while the window is only minimized."""
        if self.icon is not None and (self.hidden or always):
            self.icon.showMessage(title, text, QGuiApplication.windowIcon(), 10_000)

    def system_note(self, title: str, text: str, instead: bool = True) -> None:
        """A notification of the system even while the window is open; it needs an icon to come from."""
        if self.icon is not None:
            self.icon.showMessage(title, text, QGuiApplication.windowIcon(), 15_000)
            return
        if not QSystemTrayIcon.isSystemTrayAvailable():
            if instead:         # not wanted when the window shows it already
                tell(self.win, text, title=title)
            return
        icon = QSystemTrayIcon(QGuiApplication.windowIcon(), self.win)
        icon.setToolTip(plain(self.t("title")))
        icon.messageClicked.connect(self.show_window)
        icon.activated.connect(lambda _reason: self.show_window())
        icon.show()
        icon.showMessage(title, text, QGuiApplication.windowIcon(), 15_000)
        QTimer.singleShot(NOTE_ICON_MS, icon.deleteLater)

    # -- hide, show, close --------------------------------------------------------------------------
    def hide_window(self) -> bool:
        """Only the icon stays. False: this system has no place for icons."""
        self.hidden = True
        self.sync()
        if self.icon is None:
            self.hidden = False
            return False
        self.save_window()
        self.win.hide()
        if not self.win.settings.tray_hint_shown:
            self.win.set_option("tray_hint_shown", True)
            self.notify(plain(self.t("title")), self.t("tray_hint_bubble"))
        live = self.win.live
        live.post(lambda: live.engine.log(self.t("tray_hidden_log")))
        return True

    def show_window(self) -> None:
        self.hidden = False
        win = self.win
        win.setWindowState(win.windowState() & ~Qt.WindowState.WindowMinimized)
        win.show()
        win.raise_()
        win.activateWindow()
        self.sync()
        QTimer.singleShot(100, self.check_monitor)

    def second_start(self, version: str, by_system: bool) -> None:
        """Somebody started the program once more; only this window came of it (see one_window.py)."""
        if by_system:
            return                      # signing in must not throw a window at anybody
        self.show_window()
        self.full.leave("a second start")
        if version == __version__:
            tell(self.win, self.t("one_running"))
        else:
            tell(self.win, self.t("one_other", new=version, old=__version__), error=True)

    def start_quietly(self) -> None:
        """After an autostart: next to the clock if that is in use, else the taskbar."""
        s = self.win.settings
        if not ((s.close_action == "tray" or s.minimize_to_tray) and self.hide_window()):
            self.win.showMinimized()

    def state(self) -> str:
        """How the window stands on the screen right now, for the next version of the program."""
        if self.hidden:
            return "tray"
        if self.win.isMinimized():
            return "minimized"
        return "front" if QGuiApplication.applicationState() == Qt.ApplicationState.ApplicationActive else "behind"

    def come_back(self, state: str) -> None:
        """After a change of version: stand where the old window stood, and never jump into the picture."""
        if state == "tray" and self.hide_window():
            return
        if state in ("tray", "minimized"):
            self.win.showMinimized()
            return
        behind = state == "behind"
        self.win.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, behind)
        self.win.show()
        if behind:
            self.win.lower()
            self.win.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, False)
        QTimer.singleShot(100, self.check_monitor)

    def quit(self) -> None:
        if self.hidden and self.win.live.busy():
            self.show_window()          # the question needs a window behind it
        self.win.leave()

    def closing(self) -> str:
        """The window's X: "quit", "stay" (nothing happens) or "hide" (already done)."""
        action = self.win.settings.close_action
        if action == "ask":
            if not self.possible():
                return "quit"
            dialog = CloseDialog(self.win)
            if not dialog.exec():
                return "stay"
            action = dialog.action
            if dialog.remember.isChecked():
                self.win.set_option("close_action", action)
        if action != "tray":
            return "quit"
        if not self.hide_window():
            self.win.showMinimized()
        return "hide"

    def eventFilter(self, obj: QObject, e: QEvent) -> bool:  # noqa: N802
        if obj is self.win and e.type() == QEvent.Type.WindowStateChange and self.win.isMinimized() \
                and self.win.settings.minimize_to_tray and not self.hidden:
            # let the system finish its animation, then hide next to the clock
            QTimer.singleShot(10, lambda: self.hide_window() if self.win.isMinimized() and not self.hidden else None)
        return False
