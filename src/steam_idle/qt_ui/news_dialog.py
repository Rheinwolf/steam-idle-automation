"""News and patch notes of the own games (v3.2.4): the list on the left, the chosen post on the right."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from html import escape
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QDate, QLocale, QTimer
from PySide6.QtWidgets import QHBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import Action, FluentIcon as FIF, RoundMenu, SegmentedWidget, TextBrowser

from .. import game_news as gn, hidden_games
from .common import add_tabs, in_background, mnemonic_safe, plain
from .side_panel import CheckLine
from .tables import Column, ListTable
from .tool_dialogs import GREY, ToolDialog, show

SOON_MS = 400                   # many games are read at once: draw the list only now and then
DOT, STAR = "● ", "★ "
TAGS = {"h": "h3", "p": "p", "q": "blockquote"}


def article_html(head: str, about: str, blocks: Iterable[gn.Block], note: str = "") -> str:
    """Our own few tags around text that is always escaped: nothing a post contains can load or start anything."""
    out, listed = [f"<h2>{escape(head)}</h2><p style='color:{GREY}'>{escape(about)}</p>"], False
    for b in blocks:
        if (b.kind == "li") != listed:
            listed = not listed
            out.append("<ul>" if listed else "</ul>")
        tag = "li" if b.kind == "li" else TAGS.get(b.kind, "p")
        out.append(f"<{tag}>{escape(b.text).replace(chr(10), '<br>')}</{tag}>")
    if listed:
        out.append("</ul>")
    if note:
        out.append(f"<p style='color:{GREY}'>{escape(note)}</p>")
    return "".join(out)


def status_text(t, desk) -> str:
    """How far the reading is, for this page and for the settings."""
    state = desk.state()
    if state["running"]:
        return t("gn_reading", n=min(state["done"] + 1, state["total"]), total=state["total"])
    lines = [t("gn_progress", n=state["read"], total=state["games"])]
    if state["last"]:
        lines[0] += " · " + t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(state["last"])))
    if state["error"]:
        lines.append(t(gn.ERRORS[state["error"]]))
    return "\n".join(lines)


class NewsDialog(ToolDialog):
    def __init__(self, win, appid: int = 0, name: str = "") -> None:
        super().__init__(win, name or "gn_title", "" if appid else "gn_hint", 1180, 780)
        t, self.desk, self.appid, self.name = self.t, win.live.engine.news, appid, name
        self.locale_ = QLocale(t.language.replace("-", "_"))
        self.open_row: Optional[gn.Row] = None
        self.why = ""                   # why Steam gave nothing for this one game
        self.asking = bool(appid)
        opts = self.desk.options
        self.view = gn.ALL if appid else opts["gn_view"]
        if self.view == gn.PRESS and not opts["gn_press"]:
            self.view = gn.ALL
        self.tabs = SegmentedWidget(self)
        add_tabs(self.tabs, [(v, t("gn_view_" + v)) for v in gn.VIEWS if v != gn.PRESS or opts["gn_press"]], self.set_view)
        self.unread = CheckLine(t("gn_only_unread"), self)
        self.unread.show_value(not appid and opts["gn_unread"])
        self.stars = CheckLine(t("gn_only_stars"), self)
        for box in (self.unread, self.stars):
            box.changed.connect(lambda _on: self.fill())
        self.stars.setVisible(not appid)
        self.row(self.tabs, self.unread, self.stars)
        self.table = ListTable((
            Column(t("gn_col_date"), lambda r: self.date(r.post.date), 110, key=lambda r: r.post.date, search=False),
            Column(t("dlcs_col_game"), lambda r: (STAR if r.star else "") + r.game, 190, key=lambda r: r.game.casefold()),
            Column(t("gn_col_title"), lambda r: ("" if r.read else DOT) + r.post.name, key=lambda r: r.post.name.casefold(),
                   color=lambda r: GREY if r.read else "")),
            lambda r: r.post.gid, t, self)
        self.table.apply_look(self.s)
        if appid:
            self.table.show_columns(lambda i: i != 1)
        else:
            self.table.show_pictures(win.pictures, 1, lambda r: r.post.appid)
        self.table.table.selectionModel().currentRowChanged.connect(lambda ix, _old: self._chosen(ix.row()))
        self.table.activated.connect(lambda r: self.web(r))
        self.table.menu.connect(lambda r, pos: self.post_menu(r).exec(pos))
        self.text = TextBrowser(self)
        self.text.setOpenLinks(False)
        both = QHBoxLayout()
        both.setSpacing(10)
        both.addWidget(self.table, 6)
        both.addWidget(self.text, 5)
        self.viewLayout.addLayout(both, 1)
        self.viewLayout.addWidget(self.status)
        self.look_btn = self.button("cal_look", lambda: win.live.post(self.desk.start), primary=True)
        self.look_btn.setVisible(not appid)
        self.all_btn = self.button("gn_all_read", self.read_all)
        self.web_btn = self.button("gn_web", lambda: self.open_row and self.web(self.open_row))
        self.button("tab_settings", self.open_options)
        self.soon = QTimer(self, singleShot=True, interval=SOON_MS)
        self.soon.timeout.connect(self.fill)
        win.live.news.connect(self._told)
        self.show_text()
        self.set_view(self.view)
        if appid:
            in_background(self, lambda: self.desk.read_one(appid, name), self._asked)

    def _told(self, _none: Any = None) -> None:
        if not self.closed and not self.soon.isActive():
            self.soon.start()

    def on_close(self) -> None:
        self.soon.stop()
        with contextlib.suppress(RuntimeError, TypeError):
            self.win.live.news.disconnect(self._told)

    def open_options(self) -> None:
        self.done(0)
        self.win.open_settings("news")

    def date(self, stamp: int) -> str:
        day = time.localtime(stamp)
        return self.locale_.toString(QDate(day.tm_year, day.tm_mon, day.tm_mday), QLocale.FormatType.ShortFormat)

    # -- the list --------------------------------------------------------------------------------------
    def set_view(self, view: str) -> None:
        self.view = view
        self.tabs.setCurrentItem(view)
        self.fill()

    def _asked(self, answer: Any) -> None:
        self.asking = False
        self.why = "" if answer == "" else self.t(gn.ERRORS.get(answer, "gn_err_changed"))
        self.fill()

    def fill(self) -> None:
        if self.closed:
            return
        t, opened = self.t, self.open_row.post.gid if self.open_row else ""
        rows = self.desk.rows(hidden_games.TOOLS, view=self.view, stars=self.stars.box.isChecked(), appid=self.appid)
        fresh = sum(not r.read for r in rows)
        if self.unread.box.isChecked():             # the post that is open stays until another one is chosen
            rows = [r for r in rows if not r.read or r.post.gid == opened]
        self.table.set_rows(rows)
        self.table.repaint_rows()
        if opened:
            self.open_row = next((r for r in rows if r.post.gid == opened), self.open_row)
            self.table.select(lambda r: r.post.gid == opened)
        lines = [t("gn_sum", n=len(rows), unread=fresh)]
        if self.appid:
            if self.asking:
                lines = [t("gn_loading")]
            elif self.why:
                lines.append(self.why)
            elif not rows and not self.unread.box.isChecked() and self.view == gn.ALL:
                lines = [t("gn_none")]
        else:
            lines.append(status_text(t, self.desk))
            if not self.desk.state()["read"]:
                lines.append(t("gn_empty"))
        self.status.setText("\n".join(lines))
        self.look_btn.setEnabled(not self.desk.running)
        self.all_btn.setEnabled(bool(fresh))
        self.web_btn.setEnabled(self.open_row is not None)

    def read_all(self) -> None:
        if self.appid:
            self.desk.set_read(r.post for r in self.desk.rows(appid=self.appid))
        else:
            self.desk.read_all()
        self.fill()

    # -- one post --------------------------------------------------------------------------------------
    def _chosen(self, i: int) -> None:
        rows = self.table.model.rows()
        if 0 <= i < len(rows) and (self.open_row is None or rows[i].post.gid != self.open_row.post.gid):
            self.open_post(rows[i])

    def open_post(self, r: gn.Row) -> None:
        self.open_row = r
        self.show_text(note=self.t("gn_loading"))
        if self.desk.options["gn_open_reads"] and not r.read:
            self.desk.set_read([r.post])
        gid = r.post.gid

        def done(answer: Any) -> None:
            if self.closed or self.open_row is None or self.open_row.post.gid != gid:
                return
            if isinstance(answer, gn.Article):
                self.show_text(answer)
            else:
                code = answer.code if isinstance(answer, gn.SourceError) else gn.CHANGED
                self.show_text(note=self.t(gn.ERRORS[code]))
        in_background(self, lambda: self.desk.article(r.post.appid, gid), done)
        self.fill()

    def show_text(self, article: Optional[gn.Article] = None, note: str = "") -> None:
        t, r = self.t, self.open_row
        if r is None:
            self.text.setHtml(f"<p style='color:{GREY}'>{escape(t('gn_pick'))}</p>")
            return
        post = article.post if article else r.post
        blocks = article.blocks if article else (gn.Block("p", post.text),) if post.text else ()
        if article:
            note = t("gn_no_text") if not blocks else t("gn_cut") if article.cut else ""
        about = " · ".join(x for x in (r.game, self.date(post.date), t("gn_view_" + post.kind), post.source) if x)
        self.text.setHtml(article_html(post.name, about, blocks, note))

    def web(self, r: gn.Row) -> None:
        webbrowser.open(gn.post_url(r.post))

    def post_menu(self, r: gn.Row) -> RoundMenu:
        menu, appid = RoundMenu(parent=self), r.post.appid

        def add(icon, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a: (fn(), self.fill()))
            menu.addAction(action)
        add(FIF.GLOBE, "gn_web", lambda: self.web(r))
        add(FIF.ACCEPT, "gn_mark_unread" if r.read else "gn_mark_read", lambda: self.desk.set_read([r.post], not r.read))
        menu.addSeparator()
        add(FIF.HEART, "gn_unstar" if r.star else "gn_star", lambda: self.desk.set_star(appid, not r.star))
        if not self.appid:
            add(FIF.HIDE, "gn_hide", lambda: self.desk.set_hidden(appid, True))
        return menu


def open_news(win, appid: int = 0, name: str = "") -> NewsDialog:
    dialog = NewsDialog(win, appid, name)
    show(dialog)
    return dialog
