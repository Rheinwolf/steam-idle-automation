"""Settings block of the comparison with friends (v3.1.2): the way to the page, and the people who are never asked."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .friend_ach_dialog import open_friend_achievements
from .friends_dialog import open_friends
from .night_dialog import open_night
from .part_base import Part


class FriendHours(Part):
    def build(self) -> None:
        self.show_btn = self.button("sw_unhide", self.show_all, FIF.VIEW)
        self.row(self.button("fc_title", lambda: open_friends(self.win), FIF.PEOPLE, primary=True), self.show_btn)
        self.state = self.note()
        self.sync()

    def sync(self) -> None:
        hidden = len(self.s.fc_hidden)
        self.show_btn.setVisible(bool(hidden))
        self.say(self.state, self.t("sw_hidden", n=hidden) if hidden else "")

    def show_all(self) -> None:
        self.win.set_option("fc_hidden", [])
        self.sync()


class FriendAchievements(Part):
    """v3.2.6"""
    def build(self) -> None:
        self.row(self.button("fa_title", lambda: open_friend_achievements(self.win), FIF.CERTIFICATE, primary=True))


class GameNight(Part):
    """v3.6.7"""
    def build(self) -> None:
        self.row(self.button("ng_title", lambda: open_night(self.win), FIF.GAME, primary=True))
