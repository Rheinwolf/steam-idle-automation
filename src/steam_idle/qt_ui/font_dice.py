"""The clock of the font shuffle (v3.6.6): waits, draws, tells, and always has a way back that can be read.

The rules are in :mod:`steam_idle.font_shuffle`. A change waits while somebody types, scrolls, holds the mouse or answers a question,
and while the window is not to be seen: nobody would notice, and the games have the computer to themselves.
"""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication, QLineEdit, QPlainTextEdit, QTextEdit

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import InfoBar, InfoBarIcon, InfoBarPosition, PushButton

from .. import config as cfg, font_shuffle as fsh, font_store as fs
from ..i18n import TEXTS
from . import font_use
from .common import in_background, mnemonic_safe, plain

BACK_KEY = "Ctrl+Shift+F"
LOOK_S = 60                 # look at the clock at least this often: a PC that slept or a changed clock is noticed
BUSY_S = 5                  # somebody is doing something: ask again after this
STILL_S = 10                # a text that did not change for so long is not being typed
AGAIN_S = 3600              # nothing fits: no new search before
LIST_S = 3600               # how long the list of fonts is good
MOST_LOOKED = 80            # fonts to look into for one change
NOTE_MS = 12_000
NEW_DRAW = ("font_shuffle_from", "font_shuffle_parts", "font_shuffle_kinds")


class FontDice(QObject):
    changed = Signal()          # another font, or back

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.state = win, fsh.load()
        self.busy, self.bar = False, None
        self._begun = False
        self._letters = ""
        self._fonts: list[fs.Font] = []
        self._fonts_at = -LIST_S - 1.0
        self._system: Optional[dict] = None
        self._none_until = 0.0
        self._typed: tuple = ()
        self._typed_at = 0.0
        self._first = False         # the change that was asked for at every start
        self._timer = QTimer(self, singleShot=True)
        self._timer.timeout.connect(self.tick)
        self._new = QTimer(self, singleShot=True, interval=800)
        self._new.timeout.connect(self.roll)
        QShortcut(QKeySequence(BACK_KEY), win, self.home)

    @property
    def on(self) -> bool:
        return self.win.settings.font_shuffle

    @property
    def names(self) -> list[str]:
        """The fonts that are there because of the shuffle, each one once."""
        return list(dict.fromkeys(self.state["now"].values())) if self.on else []

    def begin(self) -> None:
        """The window is there."""
        self._begun, self._first = True, self.on and self.win.settings.font_shuffle_start
        self._plan(3 if self._first or self._left() <= 0 else None)

    def set(self, attr: str) -> None:
        """One of the settings has changed."""
        self._none_until = 0.0
        if attr == "font_favourites" or not self._begun:
            return
        if attr == "font_shuffle" and not self.on:
            self._restore()
        elif attr in NEW_DRAW and self.on:
            self._new.start()
        else:
            self._plan(0 if attr == "font_shuffle" else None)
        self.changed.emit()

    def fonts_changed(self) -> None:
        """Loaded, deleted, or other folders: read the list again next time."""
        self._fonts_at = -LIST_S - 1.0

    def gone(self, families: list[str]) -> None:
        """These were deleted. One that is in use makes room for the next."""
        self.fonts_changed()
        if self.on and set(fsh.clean_names(families)) & set(self.state["now"].values()):
            self.roll()

    # -- the clock -----------------------------------------------------------------------------------
    def _left(self) -> float:
        if self.state.get("language") != self.win.t.language:
            return 0.0
        return fsh.wait(self.state, fsh.options_from(self.win.settings))

    def next_time(self) -> float:
        """When it changes next, for the window "Fonts"."""
        return time.time() + self._left()

    def _plan(self, seconds: Optional[float] = None) -> None:
        self._timer.stop()
        if self.on and self._begun:
            left = self._left() if seconds is None else seconds
            self._timer.start(round(1000 * max(0.05, min(left, LOOK_S))))

    def tick(self) -> None:
        if not self.on or self.busy:
            return
        if (self._first or self._left() <= 0) and time.monotonic() >= self._none_until:
            if self._in_use():
                self._plan(BUSY_S)
                return
            self.roll()
        else:
            self._plan(None if self._left() > 0 else LOOK_S)

    def _in_use(self) -> bool:
        """Would a change right now get in somebody's way?"""
        win = self.win
        if not win.isVisible() or win.isMinimized() or QApplication.mouseButtons() != Qt.MouseButton.NoButton:
            return True
        if QApplication.activePopupWidget() is not None or win._scrolling():
            return True
        modal = QApplication.activeModalWidget()
        if modal is not None and not getattr(modal, "shuffle_may", False):
            return True
        box = QApplication.focusWidget()
        if isinstance(box, QLineEdit):
            now = (id(box), box.text(), box.cursorPosition())
        elif isinstance(box, (QTextEdit, QPlainTextEdit)) and not box.isReadOnly():
            now = (id(box), box.document().revision(), box.textCursor().position())
        else:
            return False
        if now != self._typed:
            self._typed, self._typed_at = now, time.monotonic()
        return time.monotonic() - self._typed_at < STILL_S

    # -- drawing -------------------------------------------------------------------------------------
    def roll(self) -> None:
        """Another font now."""
        self._new.stop()
        if self.busy or not self.on:
            return
        self.busy = True
        s = self.win.settings
        if time.monotonic() - self._fonts_at < LIST_S:
            self._draw(self._fonts)
            return
        if self._system is None and s.font_shuffle_from != fsh.PROGRAM:
            self._system = font_use.installed()         # has to be asked in the window
        folders, system = list(s.font_folders), self._system or {}
        in_background(self, lambda: fs.merge(fs.present(folders), [], system), self._listed)

    def _listed(self, got: Any) -> None:
        if isinstance(got, Exception):
            self.win.live.engine.log(f"[fonts] {got}")
            if not self._fonts:         # that says nothing about the fonts: another try soon, and nobody is told that none fits
                self.busy, self._none_until = False, time.monotonic() + LOOK_S
                self._plan(LOOK_S)
                return
            got = self._fonts
        else:
            self._fonts, self._fonts_at = got, time.monotonic()
            if self._system is None and (self.win.settings.font_shuffle_from != fsh.PROGRAM
                                         or fsh.few(got, self.win.t.language)):
                self._system = font_use.installed()     # chosen while the folders were being read, or hardly any of ours can write it
                self.fonts_changed()
                self.busy = False
                self.roll()
                return
        self._draw(got)

    def _draw(self, fonts: list[fs.Font]) -> None:
        self.busy = self._first = False
        if not self.on:             # switched off while the folders were being read
            return
        language, looked = self.win.t.language, 0
        self._letters = self._letters or fsh.letters(TEXTS[language])

        def good(font: fs.Font) -> bool:
            nonlocal looked
            looked += 1
            return looked <= MOST_LOOKED and font_use.has_letters(font, self._letters)

        mine = fs.options_from(self.win.settings)
        text = mine[fs.TEXT] or fs.clean_family(font_use.USUAL[0])
        own = {**{role: mine[role] or text for role in (fs.TEXT, fs.TITLE, fs.LIST)}, fs.FIXED: mine[fs.FIXED]}
        new = fsh.draw(fonts, fsh.options_from(self.win.settings), language, self.state, good, own=own)
        if new is None:
            self._none_until = time.monotonic() + AGAIN_S
            self._plan(LOOK_S)
            self._note(self.win.t("fonts_shuffle_none"), InfoBarIcon.WARNING)
            self.changed.emit()
            return
        self.state = {**new, "language": language}
        fsh.save(self.state)
        self._plan()
        if new["now"] != font_use.drawn():
            self._show()
            self.win.live.engine.log("[fonts] " + ", ".join(self.names))
            if self.win.settings.font_shuffle_tell and not getattr(QApplication.activeModalWidget(), "shuffle_may", False):   # that one says it itself
                self._note(self.win.t("fonts_shuffle_now", name=", ".join(self.names)))
        self.changed.emit()

    def _show(self) -> None:
        font_use.shuffled(self.state if self.on else None)
        self.win.fonts_changed()
        font_use.tidy(self.win.settings)

    # -- the way back --------------------------------------------------------------------------------
    def home(self) -> None:
        """One's own font, at once. That also ends the shuffle, or the next surprise would only be a matter of time."""
        if self.on:
            self.win.set_option("font_shuffle", False)
            if self.win.pages.made("settings") is not None:
                self.win.look.sync()

    def _restore(self) -> None:
        self._timer.stop()
        self._new.stop()
        self._close_note()
        self.state = {**self.state, "now": {}, "files": [], "last": 0.0}        # what was there already stays known
        fsh.save(self.state)
        self._show()

    def star(self, names: list[str], on: bool = True) -> None:
        now = self.win.settings.font_favourites
        cleaned = fsh.clean_names(names)
        self.win.set_option("font_favourites", fsh.clean_names([*now, *cleaned]) if on else [n for n in now if n not in cleaned])
        self.changed.emit()

    def _close_note(self) -> None:
        bar, self.bar = self.bar, None
        if bar is not None:
            with contextlib.suppress(RuntimeError):         # it has gone by itself
                bar.close()

    def _note(self, text: str, icon: InfoBarIcon = InfoBarIcon.INFORMATION) -> None:
        """The name in the new font, the buttons always in the usual one: they can be read whatever was drawn."""
        self._close_note()
        if not self.win.isVisible():
            return
        t = self.win.t
        bar = self.bar = InfoBar(icon, "", text, orient=Qt.Orientation.Vertical, duration=NOTE_MS, position=InfoBarPosition.TOP_RIGHT, parent=self.win)
        bar.contentLabel.setTextFormat(Qt.TextFormat.PlainText)
        bar.buttons = {}
        for key, act in (("fonts_shuffle_back", self.home), ("fonts_shuffle_next", self.roll), ("fonts_star", lambda: self.star(self.names))):
            if icon == InfoBarIcon.WARNING and act != self.home:
                continue
            button = bar.buttons[key] = PushButton(mnemonic_safe(plain(t(key))), bar)
            font_use.safe(button)
            button.clicked.connect(lambda _c=False, fn=act: (self._close_note(), fn()))
            bar.addWidget(button)
        bar.adjustSize()
        bar.show()
