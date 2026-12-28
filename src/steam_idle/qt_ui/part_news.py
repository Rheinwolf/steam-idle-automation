"""The news of the own games in the settings (v3.2.4): how far the reading is and the buttons."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .news_dialog import open_news, status_text
from .part_base import Part


class GameNews(Part):
    def build(self) -> None:
        self.desk = self.win.live.engine.news
        self.look = self.button("cal_look", lambda: self.win.live.post(self.desk.start), FIF.UPDATE, primary=True)
        self.show_btn = self.button("gn_unhide", self.desk.show_all, FIF.VIEW)
        self.row(self.look, self.button("gn_title", lambda: open_news(self.win), FIF.DOCUMENT))
        self.row(self.show_btn)
        self.state = self.note()
        self.win.live.news.connect(lambda _none: self.sync())

    def sync(self) -> None:
        hidden = self.desk.state()["hidden"]
        self.show_btn.setVisible(bool(hidden))
        self.say(self.state, status_text(self.t, self.desk) + ("\n" + self.t("gn_hidden", n=hidden) if hidden else ""))
        self.look.setEnabled(not self.desk.running)
