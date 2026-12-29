"""Achievements compared with the own Steam friends (v3.2.6): everybody, one friend, game by game, and one game in full."""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any, Iterable, Optional

from PySide6.QtCore import QTimer

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, ComboBox

from .. import friend_achievements as fa, friend_hours as fh, hidden_games
from ..i18n import steam_language
from .common import guard_wheel, in_background, tell
from .friends_dialog import ERRORS, STATES, THEIRS, FriendsPage, status_text as hours_status
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show


def status_text(t, desk: fa.Desk) -> str:
    if desk.running:
        if desk.total:
            return t("fc_reading", n=min(desk.done + 1, desk.total), total=desk.total)
        return hours_status(t, desk.hours) if desk.hours.running else t("sw_loading_friends")
    lines = [t(ERRORS[desk.error])] if desk.error else []
    when = desk.book.sheet(desk.me).time
    if when:
        states = [desk.book.sheet(f.id).state for f in desk.friends()]
        lines.append(t("fa_done", n=states.count(fa.OK), closed=len(states) - states.count(fa.OK)) + " "
                     + t("gw_checked", date=time.strftime("%Y-%m-%d %H:%M", time.localtime(when))))
    return "\n".join(lines) or t("fc_never")


class FriendAchievementsDialog(FriendsPage):
    BY, VIEW, OPEN = "fa_by", "fa_view", "fa_open"
    MEASURES = fa.MEASURES

    def __init__(self, win, desk: fa.Desk) -> None:
        super().__init__(win, desk, "fa_title", "fa_hint")

    def state_of(self, steam_id: str) -> str:
        return self.desk.book.sheet(steam_id).state

    def filters(self) -> tuple:
        self.which = self.choice("fa_show", fa.SHOWS, "fa_show")
        self.started = self.tick("fa_started")
        return self.which, self.started

    def show_filters(self, view: str) -> None:
        self.by.setVisible(view == fh.FRIENDS)          # places in one game always count its achievements
        self.which.setVisible(view == fh.TOGETHER)
        self.started.setVisible(view != fh.FRIENDS)

    def amount(self, value: float) -> str:
        """By the measure chosen: ``120`` or ``62,5 %``."""
        if self.opts["fa_by"] == fa.AVERAGE:
            return self.percent(value)
        return str(int(value))

    def percent(self, value: float) -> str:
        text = f"{value:.1f} %"
        return text.replace(".", ",") if self.words.comma else text

    def tables(self) -> tuple[ListTable, ListTable, ListTable]:
        t = self.t

        def ahead(r: fa.Row) -> str:
            if r.me or not r.counted:
                return ""
            return ("+" if r.ahead > 0 else "−" if r.ahead < 0 else "") + self.amount(abs(r.ahead))

        def signed(n: int) -> str:
            return f"+{n}" if n > 0 else f"−{-n}" if n < 0 else "0"

        def tint(n: float) -> str:              # what the friend has more
            return AMBER if n > 0 else GREEN if n < 0 else ""

        def of(n: int, total: int) -> str:
            return f"{n} / {total}"
        people = self._table((
            Column(t("fc_col_place"), lambda r: str(r.place) if r.place else "", 70, key=lambda r: r.place or 10 ** 9, right=True, search=False),
            Column(t("sw_col_person"), lambda r: f"{r.name} ({t('fc_me')})" if r.me and r.name != t("fc_me") else r.name,
                   color=lambda r: GREEN if r.me else "" if r.counted else GREY),
            Column(t("fa_col_unlocked"), lambda r: str(r.unlocked) if r.counted else t(STATES[r.state]), 130,
                   key=lambda r: r.unlocked if r.counted else -1, right=True, color=lambda r: "" if r.counted else GREY, search=False),
            Column(t("fa_col_perfect"), lambda r: str(r.perfect) if r.counted else "", 110, key=lambda r: r.perfect, right=True, search=False),
            Column(t("fa_col_average"), lambda r: self.percent(r.average) if r.counted else "", 110, key=lambda r: r.average, right=True,
                   search=False),
            Column(t("fc_col_ahead"), ahead, 150, key=lambda r: r.ahead if r.counted else -10 ** 12, right=True, search=False),
            Column(t("fa_col_started"), lambda r: str(r.started) if r.counted else "", 100, key=lambda r: r.started, right=True, search=False),
            Column(t("fc_col_shared"), lambda r: str(r.shared) if r.shared else "", 100, key=lambda r: r.shared, right=True, search=False),
        ), lambda r: r.id)
        shared = self._table((
            Column(t("dlcs_col_game"), lambda g: g.name),
            Column(t("fc_me"), lambda g: of(g.mine, g.total), 130, key=lambda g: g.mine, right=True, search=False,
                   color=lambda g: GREEN if g.mine == g.total else ""),
            Column(t("sw_col_person"), lambda g: of(g.theirs, g.total), 160, key=lambda g: g.theirs, right=True, search=False,
                   color=lambda g: GREEN if g.theirs == g.total else ""),
            Column(t("fc_col_ahead"), lambda g: signed(g.ahead), 150, key=lambda g: g.ahead, right=True,
                   color=lambda g: tint(g.ahead), search=False)), lambda g: g.appid)
        games = self._table((
            Column(t("dlcs_col_game"), lambda g: g.name),
            Column(t("fc_me"), lambda g: of(g.mine, g.total), 120, key=lambda g: g.mine, right=True, search=False),
            Column(t("fc_col_place"), lambda g: f"{g.place} / {g.owners}" if g.mine else f"– / {g.owners}", 100,
                   key=lambda g: (not g.mine, g.place, -g.owners), right=True, color=lambda g: GREEN if g.mine and g.place == 1 else "",
                   search=False),
            Column(t("fa_col_best"), lambda g: g.best, 200),
            Column(t("fa_col_unlocked"), lambda g: of(g.best_count, g.total), 130, key=lambda g: g.best_count, right=True,
                   search=False)), lambda g: g.appid)
        return people, shared, games

    # -- what is shown -------------------------------------------------------------------------------
    def fill(self) -> None:
        if self.closed:
            return
        desk = self.desk
        desk.book.look_again()
        desk.hours.book.look_again()
        friends, opts, shelves = desk.friends(), self.opts, desk.hours.book.shelves
        self._names(friends)
        if self.view == fh.FRIENDS:
            rows = fa.ranking(fh.Friend(desk.me, self.t("fc_me")), friends, desk.book, shelves, desk.skip, opts, self.s.fc_private)
            self.people.set_rows(rows)
            self.line.setText(self.place_text(rows))
        elif self.view == fh.TOGETHER:
            self._fill_together(friends, opts)
        else:
            rows = fa.by_game(desk.hours.book.shelf(desk.me).games, friends, desk.book, shelves, desk.hours.book.names, desk.skip, opts)
            self.games.set_rows(hidden_games.shown(rows, self.s, hidden_games.TOOLS))
            self.line.setText(self.t("fa_detail_hint"))
        self.line.setVisible(bool(self.line.text()))
        self.status.setText(status_text(self.t, desk))
        self.load_btn.setEnabled(not desk.running)
        self.stop_btn.setEnabled(desk.running)

    def _fill_together(self, friends: list[fh.Friend], opts: dict[str, Any]) -> None:
        t, desk, who = self.t, self.desk, next((f for f in friends if f.id == self.friend), None)
        sheet, hours = desk.book.sheet(self.friend), desk.hours.book
        rows = fa.together(hours.shelf(desk.me).games, hours.shelf(self.friend).games, desk.book.sheet(desk.me), sheet, desk.book.totals,
                           hours.names, desk.skip, opts) if sheet.state == fa.OK else []
        self.shared.set_title(THEIRS, who.title if who else t("sw_col_person"))
        self.shared.set_rows(hidden_games.shown(fa.pick(rows, opts["fa_show"]), self.s, hidden_games.TOOLS))
        if who is None:
            text = ""
        elif sheet.state == fa.OK:
            text = t("fa_line_two", n=len(rows), name=who.title, a=sum(g.ahead < 0 for g in rows),
                     b=sum(g.ahead > 0 for g in rows)) + " " + t("fa_detail_hint")
        elif sheet.state == fa.PRIVATE:
            text = t("fa_why_private", name=who.title)
        else:
            text = t(STATES[sheet.state])
        self.line.setText(text)

    def place_text(self, rows: list[fa.Row]) -> str:
        above, me, below = fh.around(rows)
        if me is None:
            return ""
        parts = [self.t("fc_line_place", place=me.place, n=sum(r.counted for r in rows))]
        if above is not None:
            parts.append(self.t("fa_line_above", name=above.name, n=self.amount(above.ahead)))
        if below is not None and below.ahead < 0:
            parts.append(self.t("fa_line_below", name=below.name, n=self.amount(-below.ahead)))
        return " ".join(parts)

    def open_game(self, g: Any) -> None:
        show(GameDialog(self, g.appid, g.name, self.friend if self.view == fh.TOGETHER else g.best_id))


class GameDialog(ToolDialog):
    """One game: every achievement with who has it since when. Steam is asked when the page opens, not before."""

    def __init__(self, page: FriendAchievementsDialog, appid: int, name: str, steam_id: str = "") -> None:
        super().__init__(page.win, name, "", 1000, 740)
        t, self.desk, self.appid = self.t, page.desk, appid
        self.answer: Optional[fa.Game] = None
        self.asked = 0                          # only the latest question counts
        self.owners = self._owners()
        ids = [f.id for f in self.owners]
        self.friend = steam_id if steam_id in ids else ids[0] if ids else ""
        self.who = ComboBox(self)
        self.who.setAccessibleName(t("fc_view_together"))
        self.who.setMinimumWidth(200)
        for f in self.owners:
            self.who.addItem(f"{f.title} ({self.desk.book.sheet(f.id).count(appid)})", userData=f.id)
        if ids:
            self.who.setCurrentIndex(ids.index(self.friend))
        self.who.currentIndexChanged.connect(self._chosen)
        self.has = ComboBox(self)
        self.has.addItems([t("fa_has_" + p) for p in fa.PICKS])
        self.has.setAccessibleName(t("fa_col_achievement"))
        self.has.currentIndexChanged.connect(lambda _i: self.fill())
        for box in (self.who, self.has):
            guard_wheel(box)
        self.row(self.who, self.has)
        self.line = BodyLabel("", self)
        self.line.setWordWrap(True)
        self.viewLayout.addWidget(self.line)
        self.table = self.list((
            Column(t("fa_col_achievement"), lambda r: r.what.title, 230),
            Column(t("fa_col_text"), self._text, color=lambda r: GREY if self._secret(r) else ""),
            Column(t("fa_col_rare"), lambda r: page.percent(r.what.percent), 120, key=lambda r: r.what.percent, right=True),
            Column(t("fc_me"), lambda r: self._when(r.mine), 120, key=lambda r: self._order(r.mine), right=True,
                   color=lambda r: GREEN if r.mine is not None else GREY),
            Column(t("sw_col_person"), lambda r: self._when(r.theirs), 150, key=lambda r: self._order(r.theirs), right=True,
                   color=lambda r: GREY if r.theirs is None else AMBER if r.mine is None else GREEN),
        ), lambda r: r.what.name)
        self.load_btn = self.button("fc_load", lambda: self.ask(True))
        QTimer.singleShot(0, self, self.ask)
        self.fill()

    def _owners(self) -> list[fh.Friend]:
        """The friends who own the game and show their achievements, most unlocked first."""
        book, hours = self.desk.book, self.desk.hours.book
        found = [f for f in self.desk.friends() if book.sheet(f.id).state == fa.OK and self.appid in hours.shelf(f.id).games]
        return sorted(found, key=lambda f: (-book.sheet(f.id).count(self.appid), f.title.casefold()))

    def _secret(self, r: fa.Line) -> bool:
        return r.what.hidden and r.mine is None and not self.desk.options["fa_secret"]

    def _text(self, r: fa.Line) -> str:
        return self.t("achv_hidden") if self._secret(r) else r.what.text

    def _when(self, when: Optional[int]) -> str:
        if when is None:
            return "–"
        return time.strftime("%Y-%m-%d", time.localtime(when)) if when else self.t("fa_yes")

    @staticmethod
    def _order(when: Optional[int]) -> int:
        return -1 if when is None else when

    def _chosen(self, i: int) -> None:
        chosen = self.who.itemData(i)
        if chosen and chosen != self.friend:
            self.friend = chosen
            self.ask()

    def ask(self, again: bool = False) -> None:
        if self.closed or not self.friend:
            return
        self.asked += 1
        mine, friend, language = self.asked, self.friend, steam_language(self.t.language)
        self.answer = None
        self.fill()

        def done(answer: Any) -> None:
            if mine == self.asked and not self.closed:
                self.answer = answer if isinstance(answer, fa.Game) else fa.Game(self.appid, error="unknown")
                self.fill()
        in_background(self, lambda: self.desk.look(self.appid, friend, language, again), done)

    def rows(self) -> Iterable[fa.Line]:
        a = self.answer
        return fa.lines(a.what, a.mine or {}, a.theirs or {}) if a is not None else []

    def fill(self) -> None:
        t, a, rows = self.t, self.answer, list(self.rows())
        name = next((f.title for f in self.owners if f.id == self.friend), "")
        chosen = fa.PICKS[max(0, self.has.currentIndex())]
        self.table.set_title(4, name or t("sw_col_person"))
        self.table.set_rows(r for r in rows if chosen == fa.ALL or r.group == chosen)
        self.load_btn.setEnabled(a is not None)
        notes = []
        if a is None:
            text = t("fa_loading") if self.friend else ""
        elif a.error:
            text = t(ERRORS[a.error])
        elif not a.what:
            text = t("fa_no_achievements")
        else:
            groups = [r.group for r in rows]
            both = groups.count(fa.BOTH)
            text = t("fa_line_game", a=groups.count(fa.MINE) + both, b=groups.count(fa.THEIRS) + both, total=len(rows), name=name, both=both)
            if a.mine is None:
                notes.append(t("fa_mine_closed"))
            if a.theirs is None:
                notes.append(t("fa_why_private", name=name))
        self.line.setText(" ".join([text, *notes]))


def desk_of(win) -> Optional[fa.Desk]:
    return win.live.engine.friend_ach.get()


def open_friend_achievements(win) -> Optional[FriendAchievementsDialog]:
    desk = desk_of(win)
    if desk is None:
        tell(win, win.t("fc_err_key"), error=True)
        return None
    dialog = FriendAchievementsDialog(win, desk)
    show(dialog)
    return dialog
