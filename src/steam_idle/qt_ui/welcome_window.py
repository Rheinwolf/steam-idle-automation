"""The welcome screen (v4.7.9): a little 3D room to look into, and the setup assistant on a card in front of it.

A program of its own, started by :mod:`steam_idle.welcome`. It says ``go`` or ``stop`` on its
standard output and closes when its standard input ends, i.e. when the main window is there.
Opened from the settings (``--again``) it saves nothing itself, it says what was chosen as one line of JSON:
the main window is running then, and only one program may write the settings.
"""
from __future__ import annotations

import copy
import json
import os
import sys
import threading
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QPoint, QPropertyAnimation, QRect, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QIcon, QPixmap
from PySide6.QtWidgets import QApplication, QWidget

from .. import account_switch, autostart, config as cfg, setup_guide as sg, welcome
from ..i18n import Translator, decimal_comma
from ..library import find_steam_folder, read_local_playtimes
from . import designs
from .welcome_cards import Card, CloseButton, is_dark
from .welcome_film import Film
from .welcome_screen import Look

SIZE, LEAST = QSize(1180, 720), QSize(800, 540)
MARGIN = 22
CARD_WIDTH = 486
WAIT_FOR_WINDOW = 45_000        # ms; then the screen goes even without an answer
# where the camera looks at every step
STOPS = {"start": "room", "look": "monitor", sg.PHONE: "phone", sg.AI: "robot", sg.PICTURES: "chest",
         sg.PROGRAM: "cat", "end": "end"}


class WelcomeWindow(QWidget):
    answered = Signal(str)              # go \u00b7 stop \u00b7 a line of JSON

    def __init__(self, settings, replaying: bool = False, again: bool = False) -> None:
        super().__init__(None, Qt.WindowType.Window | Qt.WindowType.FramelessWindowHint)
        self.replaying, self.again = replaying, again
        try:                            # the system knows better than the file
            settings.autostart = autostart.is_enabled()
        except OSError:
            pass
        self.settings, self.old = settings, copy.deepcopy(settings)
        self.opts = welcome.options_from(settings)
        if welcome.system_wants_calm():
            self.opts["welcome_animation"] = False
        if replaying:
            self.opts.update(welcome_tour=True, welcome_auto_seconds=0)
        if again:
            self.opts.update(welcome_intro=False, welcome_tour=False, welcome_auto_seconds=0)
        self.t = Translator(settings.language)
        self.steam = find_steam_folder(settings.steam_path)
        self.accounts = account_switch.read_accounts(self.steam)
        steam_id = settings.steam_id or (self.accounts[0].steam_id if self.accounts else "")
        self.games = len(read_local_playtimes(self.steam, steam_id)) if self.steam else 0
        self.before = sg.read(settings)
        self.answers: dict[str, str] = {}       # only what was asked and not put off
        self.folder: Optional[str] = None
        self.quick = not (replaying or again) and self.opts["welcome_seen"] > 0     # not the first time: one click is enough
        self.page, self.last = 0, len(Card.STEPS) - 1
        self.over = False
        self.saw_account = False        # an account is only taken over when "Next" was pressed below it
        self.seconds = self.opts["welcome_auto_seconds"] if self.quick else 0
        self._icon = QPixmap(_icon_file())
        self.setWindowTitle("Steam Idle Automation")
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.film = Film(self, self.opts, self._look())
        self.card = Card(self)
        self.close_button = CloseButton(self)
        self.close_button.clicked.connect(self.close)
        self.film.opened.connect(self._opened)
        self.film.card_at.connect(self._move_card)
        self.card.hide()
        self._countdown = QTimer(self)
        self._countdown.setInterval(1000)
        self._countdown.timeout.connect(self._count)
        self._mouse = QTimer(self)      # also above the card, which takes the mouse events
        self._mouse.setInterval(60)
        self._mouse.timeout.connect(self._follow_mouse)
        room = self.screen().availableGeometry()
        self.setFixedSize(SIZE.boundedTo(QSize(round(room.width() * .94), round(room.height() * .94))).expandedTo(LEAST))
        self.move(room.center() - QPoint(self.width() // 2, self.height() // 2))
        self._apply_language()
        self._apply_design()

    def need(self, answer: str) -> int:
        return sg.need_bytes(answer, self.games, self.settings.spic_size)

    # -- look ----------------------------------------------------------------------------------
    @property
    def design(self) -> designs.Design:
        d = designs.get(self.settings)
        if d.key == "custom":
            return designs.Design("custom", "", d.mode, designs.background(self.settings),
                                  designs.valid_color(self.settings.qt_accent, d.accent), d.glow)
        return d

    def _look(self) -> Look:
        d, dark = self.design, is_dark(self.design)
        colors = d.bg if d.bg[0] else (("#20242d", "#0d0f14") if dark else ("#dfe8f3", "#b9c9de"))
        return Look(QColor(d.accent), [QColor(c) for c in d.glow], QFont(QApplication.font()), text=self.t,
                    comma=decimal_comma(self.t.language),
                    screen=colors, dark=dark, icon=self._icon, right_to_left=self.t.language == "ar")

    def _apply_design(self) -> None:
        d, dark = self.design, is_dark(self.design)
        self.film.set_look(self._look())
        ink, soft = ("#f2f5f9", "#b4bdca") if dark else ("#18202b", "#4f5a69")
        field = "rgba(255,255,255,0.08)" if dark else "rgba(255,255,255,0.9)"
        edge = "rgba(255,255,255,0.16)" if dark else "rgba(0,0,0,0.18)"
        accent = QColor(d.accent)
        on_accent = "#0c1018" if accent.lightnessF() > .45 else "#ffffff"
        listing = "#272c36" if dark else "#ffffff"
        self.card.dots.color = accent
        self.card.setStyleSheet(f"""
            QWidget {{ color: {ink}; font-size: 14px; }}
            QLabel, #page, QScrollArea, QStackedWidget {{ background: transparent; }}
            #title {{ font-size: 23px; font-weight: 800; }}
            #text, #why {{ color: {soft}; font-size: 13px; }}
            #name {{ font-size: 15px; font-weight: 700; }}
            #extra {{ color: {soft}; font-size: 12px; }}
            #pro {{ color: {'#7fe3b0' if dark else '#157347'}; font-size: 14px; font-weight: 800; }}
            #con {{ color: {'#ffb38a' if dark else '#a8480b'}; font-size: 14px; font-weight: 800; }}
            #caption {{ color: {accent.name() if dark else accent.darker(135).name()}; font-size: 12px; font-weight: 700; }}
            #problem {{ color: {'#ffa39e' if dark else '#b3261e'}; font-size: 13px; }}
            QComboBox, QLineEdit {{ background: {field}; border: 1px solid {edge}; border-radius: 9px; padding: 6px 11px; }}
            QComboBox:focus, QLineEdit:focus {{ border: 1px solid {accent.name()}; }}
            QComboBox::drop-down {{ border: none; width: 26px; }}
            QComboBox QAbstractItemView {{ background: {listing}; border: 1px solid {edge}; padding: 4px;
                                           selection-background-color: {accent.name()}; selection-color: {on_accent}; }}
            #main {{ background: {accent.name()}; color: {on_accent}; border: 2px solid transparent; border-radius: 12px;
                     padding: 9px 24px; font-size: 15px; font-weight: 700; }}
            #main:hover {{ background: {accent.lighter(112).name()}; }}
            #main:focus {{ border: 2px solid {ink}; }}
            #quiet, #place {{ background: {field}; border: 1px solid {edge}; border-radius: 10px; padding: 8px 13px; font-size: 13px; }}
            #place {{ padding: 5px 11px; }}
            #place:checked {{ border: 2px solid {accent.name()}; padding: 4px 10px; }}
            #answer {{ background: {field}; border: 2px solid transparent; border-radius: 13px; }}
            #answer:hover {{ border: 2px solid {edge}; }}
            #answer:focus {{ border: 2px dashed {accent.name()}; }}
            #answer:checked {{ border: 2px solid {accent.name()}; }}
            #line {{ background: {field}; border: 1px solid transparent; border-radius: 10px; padding: 8px 13px; text-align: left; }}
            #quiet:hover, #account:hover, #place:hover, #line:hover, #quiet:focus, #line:focus {{ border-color: {accent.name()}; }}
            #account {{ background: {field}; border: 1px solid {edge}; border-radius: 11px; padding: 5px 10px;
                        text-align: left; font-weight: 600; }}
            #account:checked {{ border: 2px solid {accent.name()}; }}
            QScrollBar:vertical {{ background: transparent; width: 6px; }}
            QScrollBar::handle:vertical {{ background: {edge}; border-radius: 3px; min-height: 24px; }}
            QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; }}
        """)
        self.card.update()

    def _apply_language(self) -> None:
        QApplication.setLayoutDirection(Qt.LayoutDirection.RightToLeft if self.t.language == "ar"
                                        else Qt.LayoutDirection.LeftToRight)
        self.card.retranslate()
        self.card.show_page(self.page)
        if self.film.over or self.card.isVisible():
            self._place_card()
        self.close_button.setAccessibleName(self.t("wel_close"))
        self.close_button.setToolTip(self.t("wel_close"))

    # -- places --------------------------------------------------------------------------------------
    def resizeEvent(self, _e) -> None:  # noqa: N802
        self.film.setGeometry(self.rect())
        self._place_card()
        self.close_button.move(self.width() - 50, 12)
        self.close_button.raise_()

    def _place_card(self) -> None:
        """As high as the longest question needs, in the middle of the left side."""
        wide = min(CARD_WIDTH, round(self.width() * .56))
        most = round(self.width() * .68)
        wide = max(wide, min(self.card.width_for_texts(), most))        # wide letters: more room
        room = self.height() - 2 * MARGIN
        while wide < most and self.card.height_for(wide) > room:        # wider lines are fewer lines
            wide = min(most, wide + 24)
        high = min(room, max(420, self.card.height_for(wide)))
        self._card_rect = QRect(MARGIN, MARGIN + (room - high) // 2, wide, high)
        self.card.setGeometry(self._card_rect)

    def _move_card(self, part: float) -> None:
        if part > 0 and not self.replaying and not self.over:
            r = self._card_rect
            self.card.move(round(r.x() - (1 - part) * (r.width() + 2 * MARGIN)), r.y())
            self.card.show()

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        if not self.film._clock.isValid():
            self.setFocus()             # not the first button: any key skips the introduction
            _round_corners(int(self.winId()))
            self.film.begin()
            if not self.film.calm:
                self._mouse.start()

    def _follow_mouse(self) -> None:
        at = self.mapFromGlobal(self.cursor().pos())
        if self.rect().contains(at):
            self.film.look_from(at.x() / max(1, self.width()))

    def load_pictures(self) -> None:
        self.film.load(*welcome.choose_pictures(self.settings, self.opts))

    # -- choices ----------------------------------------------------------------------------------------
    def choose_language(self, code: str) -> None:
        self.settings.language = code
        self.t = Translator(code)
        self._apply_language()
        self._apply_design()

    def choose_design(self, key: str) -> None:
        self.settings.qt_design = key
        self.settings.qt_accent = designs.BY_KEY[key].accent
        self._apply_design()

    # -- the way through ------------------------------------------------------------------------------------
    def go_to(self, page: int) -> None:
        self.quick = self.quick and page == 0
        self.page = max(0, min(self.last, page))
        self.card.show_page(self.page)
        self.film.fly_to(STOPS[Card.STEPS[self.page]])
        self.card.main.setFocus()

    def _take_answer(self) -> None:
        name = Card.STEPS[self.page]
        if name == "start":
            self.saw_account = True
        elif name in sg.QUESTIONS:
            self.answers[name] = self.card.answer(name)
            if name == sg.PICTURES:
                self.folder = self.card.folder if self.answers[name] != sg.OFF else None

    def forward(self) -> None:
        self._stop_counting()
        if self.page == 0 and not self.again and self.card.check():
            return
        if self.page == self.last or self.quick:
            self.finish()
            return
        self._take_answer()
        self.go_to(self.page + 1)

    def backward(self) -> None:
        self.go_to(self.page - 1)

    def other_way(self) -> None:
        """The quiet button: straight to the program, a question put off, or (not the first time) into the assistant."""
        self._stop_counting()
        if self.page == 0 and self.card.check():
            return
        if self.quick:
            self._take_answer()
            self.go_to(1)
        elif self.page == 0:
            self.finish()
        else:
            self.answers.pop(Card.STEPS[self.page], None)
            self.card.put_back(Card.STEPS[self.page])
            if Card.STEPS[self.page] == sg.PICTURES:
                self.folder = None
            self.go_to(self.page + 1)

    def _chosen(self) -> dict:
        """What is different now. Without an answer nothing changes, also not the list of things left to do."""
        out = {key: getattr(self.settings, key) for key in ("language", "qt_design", "qt_accent")
               if getattr(self.settings, key) != getattr(self.old, key)}
        if self.answers:
            out.update(sg.result(self.old, self.answers, self.folder))
        return out

    def finish(self) -> None:
        if self.over:
            return
        self.over = True
        if self.replaying:
            self.leave()
            return
        if self.again:
            self.answered.emit(json.dumps(self._chosen()))
            self.leave()
            return
        s, card = self.settings, self.card
        steam_id, key = card.chosen_id(), card.key.text().strip()
        chosen = self._chosen()
        if "autostart" in chosen:
            try:
                autostart.set_enabled(chosen["autostart"])
            except OSError as exc:
                del chosen["autostart"]
                print(f"autostart: {exc}", file=sys.stderr)
        for name, value in chosen.items():
            setattr(s, name, value)
        if self.saw_account and not s.steam_id and account_switch.valid_steam_id(steam_id):
            s.steam_id = steam_id
        if len(key) in (0, 32):
            s.api_key = key
        s.welcome_seen = welcome.EDITION
        try:
            cfg.save_settings(s)
        except Exception as exc:  # noqa: BLE001 - the program must open all the same
            print(f"could not save: {exc}", file=sys.stderr)
        self.card.hide()                # the monitor says what happens now
        self.close_button.hide()
        self.film.leave()
        QTimer.singleShot(WAIT_FOR_WINDOW, self.leave)
        self.answered.emit(welcome.GO)

    def leave(self) -> None:
        """Fade out and end."""
        self.over = True
        if self.film.calm or not self.isVisible():
            self._end()
            return
        self._fade = QPropertyAnimation(self, b"windowOpacity", self)
        self._fade.setDuration(280)
        self._fade.setEndValue(0.0)
        self._fade.finished.connect(self._end)
        self._fade.start()

    def _end(self) -> None:
        self.film.stop()
        self._mouse.stop()
        QApplication.quit()

    def closeEvent(self, e) -> None:  # noqa: N802
        if not self.over:
            self.over = True
            self.answered.emit(welcome.STOP)
        self._end()
        e.accept()

    # -- start by itself after some seconds -----------------------------------------------------------------
    def _opened(self) -> None:
        if self.replaying:              # only the introduction was wanted
            QTimer.singleShot(0, self.finish)
            return
        self.card.main.setFocus()
        if self.seconds:
            self._count_text()
            self._countdown.start()

    def _count_text(self) -> None:
        self.card.main.setText(f"{self.t('wel_start')}  ({self.seconds})")

    def _count(self) -> None:
        self.seconds -= 1
        self._count_text()
        if self.seconds <= 0:
            self._countdown.stop()
            self.finish()

    def _stop_counting(self) -> None:
        if self._countdown.isActive():
            self._countdown.stop()
            self.card.show_page(self.page)

    # -- mouse and keyboard -------------------------------------------------------------------------------------
    def mousePressEvent(self, e) -> None:  # noqa: N802
        self._stop_counting()
        if not self.film.over:
            self.film.skip()
        elif e.button() == Qt.MouseButton.LeftButton and self.windowHandle():
            self.windowHandle().startSystemMove()

    def keyPressEvent(self, e) -> None:  # noqa: N802
        key = e.key()
        if not self.film.over:
            self.film.skip()
        elif self.over:
            return
        elif key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.forward()
        elif key == Qt.Key.Key_Escape and self._countdown.isActive():
            self._stop_counting()
        elif key == Qt.Key.Key_Escape and self.again:
            self.close()
        elif key == Qt.Key.Key_PageDown and self.page < self.last:
            self.forward()
        elif key == Qt.Key.Key_PageUp:
            self.backward()
        else:
            super().keyPressEvent(e)


def _icon_file() -> str:
    from .main import _find_icon
    icon = Path(_find_icon() or "")
    png = icon.with_name("icon.png")
    return str(png if png.is_file() else icon)


def _round_corners(hwnd: int) -> None:
    """Windows 11 rounds a frameless window only when asked."""
    if sys.platform != "win32":
        return
    import ctypes
    try:
        value = ctypes.c_int(2)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 33, ctypes.byref(value), 4)
    except (AttributeError, OSError):
        pass


def _let_the_program_come_to_front() -> None:
    """Windows lets only the program in front open another window in front."""
    if sys.platform == "win32":
        import ctypes
        try:
            ctypes.windll.user32.AllowSetForegroundWindow(ctypes.c_uint(0xFFFFFFFF))
        except (AttributeError, OSError):
            pass


class Ear(QWidget):
    """Hears when the program that opened us is done (its end of the pipe closes)."""
    ended = Signal()

    def listen(self) -> None:
        def wait() -> None:
            if sys.stdin is None:
                return
            try:
                while sys.stdin.buffer.read(1):
                    pass
            except (AttributeError, OSError, ValueError):
                return
            try:
                self.ended.emit()
            except RuntimeError:
                pass
        threading.Thread(target=wait, daemon=True).start()


def main(argv: Optional[list[str]] = None) -> int:
    from .main import set_window_zoom
    argv = list(sys.argv[1:] if argv is None else argv)
    for var in ("QT_WIDGETS_RHI", "QT_WIDGETS_RHI_BACKEND", "QT_QUICK_BACKEND"):
        os.environ.pop(var, None)       # software painting only, see main.py
    cfg.ensure_data_dir()
    settings = cfg.load_settings()
    cfg.set_cache_dir(settings.cache_dir)
    set_window_zoom(settings.qt_ui_zoom)
    QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)
    app = QApplication(["steam-idle-welcome"])
    app.setStyle("Fusion")              # the same controls everywhere; the colours come from the design
    app.setApplicationName("Steam Idle Automation")
    app.setQuitOnLastWindowClosed(False)
    icon = _icon_file()
    if icon:
        app.setWindowIcon(QIcon(icon))
    replaying, again = welcome.REPLAY in argv, welcome.AGAIN in argv
    win = WelcomeWindow(settings, replaying, again)
    ear = Ear()

    def answer(word: str) -> None:
        if word == welcome.GO:
            _let_the_program_come_to_front()
        try:
            print(word, flush=True)
        except (AttributeError, OSError, ValueError):
            pass

    if not replaying:
        win.answered.connect(answer)
    if not (replaying or again):
        ear.ended.connect(win.leave)
        ear.listen()
    win.show()
    win.activateWindow()
    QTimer.singleShot(0, win.load_pictures)
    code = app.exec()
    sys.stdout and sys.stdout.flush()
    os._exit(code)                      # the listening thread may still wait
