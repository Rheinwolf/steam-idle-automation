"""The page "Fonts" of the settings (v3.6.6): the way to the window "Fonts", and the buttons of the shuffle."""
from __future__ import annotations

import contextlib
import io

from PySide6.QtCore import QDateTime, QLocale

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from . import font_use
from .common import locale_of
from .font_dice import BACK_KEY
from .part_base import Part


class FontsPart(Part):
    def build(self) -> None:
        self.say(self.note(), self.t("fonts_hint"))
        self.row(self.button("fonts_open", self.open, FIF.FONT, primary=True))

    def open(self) -> None:
        from .fonts_dialog import open_fonts
        open_fonts(self.win)


class DicePart(Part):
    def build(self) -> None:
        dice = self.win.font_dice
        self.next, self.back = self.button("fonts_shuffle_next", dice.roll, FIF.SYNC), self.button("fonts_shuffle_back", dice.home, FIF.RETURN)
        self.back.setToolTip(BACK_KEY)
        font_use.safe(self.back)            # stays readable, whatever the dice has picked
        self.row(self.next, self.back)
        self.now = self.note()
        dice.changed.connect(self.sync)

    def shown(self) -> bool:
        return self.s.font_shuffle

    def sync(self) -> None:
        dice = self.win.font_dice
        when = locale_of(self.t.language).toString(QDateTime.fromSecsSinceEpoch(int(dice.next_time())), QLocale.FormatType.ShortFormat)
        self.say(self.now, self.t("fonts_shuffle_state", name=", ".join(dice.names), time=when) if dice.names else "")
