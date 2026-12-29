"""The catch-up calculator: when do I pass somebody in the playtime ranking of one game? Rules: :mod:`steam_idle.chase`."""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Callable, Optional

from PySide6.QtCore import QDate, QLocale, Qt
from PySide6.QtWidgets import QCompleter, QHBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, HyperlinkButton, LineEdit, MessageBoxBase,
                                PushButton, RoundMenu, StrongBodyLabel, SubtitleLabel)

from .. import chase, hidden_games, playlists
from ..eta import format_eta_duration
from ..i18n import decimal_comma
from ..library import Game
from ..rank_words import FAR_DAYS
from ..scheduler import game_target
from ..stats_dashboard import hours_text
from .common import IntBox, guard_wheel, in_background, mnemonic_safe, plain, tell
from .side_panel import CheckLine, Fold, name_of
from .tables import Column
from .tool_dialogs import AMBER, GREEN, GREY, RED, ToolDialog, show

RANKING = "https://steamladder.com/ladder/playtime/{}/"
PROFILE = "https://steamcommunity.com/profiles/{}"
ROUGH_DAYS = 30                 # from here on hours say nothing any more
FAR = 1e12                      # sorts "never" to the end


class RivalBox(MessageBoxBase):
    """Name, hours and pace of one player."""

    def __init__(self, win, line: chase.Line, own_day: Optional[float], hours: Callable[[float], str]) -> None:
        super().__init__(win)
        t = win.t
        self.day: Optional[float] = own_day
        self.hours = line.hours
        self.viewLayout.addWidget(SubtitleLabel(plain(t("cr_edit")).rstrip(" …"), self))
        self.boxes = []
        for text, value in ((t("chase_col_name"), line.name), (t("rk_col_hours"), hours(line.hours)),
                            (t("chase_day"), "" if own_day is None else hours(own_day))):
            box = LineEdit(self)
            box.setText(value)
            box.setMaxLength(80)
            box.setMinimumWidth(380)
            box.setAccessibleName(text)
            self.viewLayout.addWidget(BodyLabel(text, self))
            self.viewLayout.addWidget(box)
            self.boxes.append(box)
        self.name_box, self.hours_box, self.day_box = self.boxes
        self.untouched = self.hours_box.text()
        self.hours_box.setEnabled(not line.steam_id)        # those come from Steam
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        self.viewLayout.addWidget(self.note)
        self.t = t
        self.yesButton.setText(plain(t("save_button")))
        self.cancelButton.setText(plain(t("schedule_cancel")))

    @property
    def new_hours(self) -> bool:
        return self.hours_box.text().strip() != self.untouched

    def validate(self) -> bool:
        if self.new_hours:
            hours = chase.hours_of(self.hours_box.text())
            if hours is None:
                self.note.setText(self.t("chase_bad", text=self.hours_box.text()))
                return False
            self.hours = hours
        text = self.day_box.text().strip()
        day = chase.hours_of(text) if text not in ("0", "0 h", "") else 0.0
        if day is None or day > chase.DAY_HOURS:
            self.note.setText(self.t("chase_bad", text=text))
            return False
        self.day = day if text else None
        return True


class ChaseDialog(ToolDialog):
    def __init__(self, win, games: list[Game], appid: int = 0) -> None:
        super().__init__(win, "chase_title", "chase_hint", 1200, 700)
        self.games = {g.appid: g for g in games}
        self.locale_ = QLocale(self.t.language.replace("-", "_"))
        self.asking = False
        self.asked: set[tuple[int, str]] = set()       # read by itself in this window already
        self.errors: list[str] = []
        self.rows: list[chase.Line] = []
        t = self.t

        top = QHBoxLayout()
        self.title = StrongBodyLabel("", self)
        self.title.setTextFormat(Qt.TextFormat.PlainText)
        self.title.setMinimumWidth(1)
        self.find = LineEdit(self)
        self.find.setPlaceholderText(t("chase_find"))
        self.find.setAccessibleName(t("chase_find"))
        self.find.setFixedWidth(280)
        self.find.setClearButtonEnabled(True)
        self.names = self._names(games)
        completer = QCompleter(sorted(self.names, key=str.casefold), self.find)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setMaxVisibleItems(12)
        self.find.setCompleter(completer)
        completer.activated[str].connect(self._found)
        self.find.returnPressed.connect(lambda: self._found(self.find.text()))
        self.site = HyperlinkButton(self)
        self.site.setText(t("chase_site"))
        self.site.clicked.connect(lambda _c=False: webbrowser.open(RANKING.format(self.appid)))
        top.addWidget(self.title, 1)
        top.addWidget(self.site)
        top.addWidget(self.find)
        self.viewLayout.addLayout(top)

        self.mine = BodyLabel("", self)
        self.pace = ComboBox(self)
        self.pace.addItems([t("chase_pace_" + p) for p in chase.PACES])
        self.pace.setCurrentIndex(chase.PACES.index(self.opts["chase_pace"]))
        self.pace.setAccessibleName(t("chase_pace"))
        guard_wheel(self.pace)
        self.pace.currentIndexChanged.connect(lambda i: self._set("chase_pace", chase.PACES[max(0, i)]))
        self.pace_box = self._number("chase_pace_hours")
        mine = QHBoxLayout()
        mine.setSpacing(8)
        mine.addWidget(self.mine, 1)
        for part in (BodyLabel(t("chase_pace"), self), self.pace, self.pace_box):
            mine.addWidget(part)
        self.viewLayout.addLayout(mine)

        self.input = LineEdit(self)
        self.input.setPlaceholderText(t("chase_add_hint"))
        self.input.setAccessibleName(t("chase_add_hint"))
        self.input.setMaxLength(5000)
        self.input.setClearButtonEnabled(True)
        self.input.returnPressed.connect(self.add)
        self.add_btn = PushButton(FIF.ADD, mnemonic_safe(plain(t("pl_add"))), self)
        self.add_btn.clicked.connect(lambda _c=False: self.add())
        adding = QHBoxLayout()
        adding.addWidget(self.input, 1)
        adding.addWidget(self.add_btn)
        self.viewLayout.addLayout(adding)

        self.table = self.list((
            Column(t("chase_col_name"), lambda r: r.name or "–"),
            Column(t("rk_col_hours"), lambda r: self.hours(r.hours), 92, key=lambda r: r.hours, right=True),
            Column(t("chase_col_gap"), self._gap, 98, key=lambda r: r.gap, right=True),
            Column(t("chase_col_speed"), self._speed, 162, key=lambda r: -1.0 if r.speed is None else r.speed, right=True,
                   color=lambda r: GREY if r.speed is None else ""),
            *(Column(t("chase_" + case), lambda r, c=case: self.outcome(r.outcomes[c]), 193, right=True,
                     key=lambda r, c=case: FAR if r.outcomes[c].days is None else r.outcomes[c].days,
                     color=lambda r, c=case: self._color(r.outcomes[c])) for case in chase.CASES)), lambda r: r.index)
        self.table.activated.connect(self.edit)
        self.table.menu.connect(lambda r, pos: self.row_menu(r).exec(pos))
        self.status.setText("")
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        self.viewLayout.addWidget(self.note)
        self._more()
        self.read_btn = self.button("chase_read", lambda: self.read(self.saved()), primary=True)
        self.choose(appid if appid in self.games else self.opts["chase_game"])

    # -- options ---------------------------------------------------------------------------------------
    @property
    def opts(self) -> dict:
        return chase.options_from(self.s)

    def _set(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.fill()

    def _number(self, key: str) -> IntBox:
        box = IntBox(self)
        box.setRange(*chase.LIMITS[key])
        box.setValue(self.opts[key])
        box.setFixedWidth(130)
        box.valueChanged.connect(lambda v: self._set(key, int(v)))
        return box

    def _more(self) -> None:
        t, fold = self.t, Fold(name_of(self.t, "pace_advanced"), self)
        fold.toggled.connect(fold.set_open)
        self.more = fold
        self.checks: dict[str, CheckLine] = {}
        cases = QHBoxLayout()
        cases.addWidget(BodyLabel(t("chase_columns"), fold.body))
        for case in chase.CASES:
            box = CheckLine(t("chase_" + case), fold.body)
            box.show_value(self.opts["chase_" + case])
            box.changed.connect(lambda on, c=case: self._set("chase_" + c, on))
            self.checks[case] = box
            cases.addWidget(box, 1)
        fold.lay.addLayout(cases)
        self.sort = ComboBox(fold.body)
        self.sort.addItems([t("chase_sort_" + s) for s in chase.SORTS])
        self.sort.setCurrentIndex(chase.SORTS.index(self.opts["chase_sort"]))
        guard_wheel(self.sort)
        self.sort.currentIndexChanged.connect(lambda i: self._set("chase_sort", chase.SORTS[max(0, i)]))
        for key, part in (("chase_sort", self.sort), ("chase_lead", self._number("chase_lead")),
                          ("chase_refresh_hours", self._number("chase_refresh_hours"))):
            line = QHBoxLayout()
            line.addWidget(BodyLabel(t(key), fold.body), 1)
            part.setAccessibleName(t(key))
            line.addWidget(part)
            fold.lay.addLayout(line)
        self.viewLayout.addWidget(fold)

    # -- the game --------------------------------------------------------------------------------------
    @staticmethod
    def _names(games: list[Game]) -> dict[str, int]:
        out: dict[str, int] = {}
        for g in games:
            out[g.name if g.name not in out else f"{g.name} ({g.appid})"] = g.appid
        return out

    def _found(self, text: str) -> None:
        text = text.strip()
        appid = self.names.get(text) or next((a for n, a in self.names.items() if n.casefold() == text.casefold()), 0)
        if appid:
            self.choose(appid)

    def choose(self, appid: int) -> None:
        self.appid = appid if appid in self.games else 0
        self.errors = []
        if self.appid:
            self.title.setText(self.games[self.appid].name)
            if self.opts["chase_game"] != self.appid:
                self.win.set_option("chase_game", self.appid)
        else:
            self.title.setText(self.t("chase_find"))
        for part in (self.site, self.input, self.add_btn, self.read_btn):
            part.setEnabled(bool(self.appid))
        self.fill()
        self._read_due()

    def saved(self) -> list[dict]:
        return self.opts["chase_rivals"].get(str(self.appid), [])

    def save(self, appid: int, rivals: list[dict]) -> None:
        every = dict(self.opts["chase_rivals"])
        every[str(appid)] = rivals
        self.win.set_option("chase_rivals", {k: v for k, v in every.items() if v})
        self.fill()

    # -- showing ---------------------------------------------------------------------------------------
    def hours(self, value: float) -> str:
        return hours_text(value, decimal_comma(self.t.language))

    def _gap(self, r: chase.Line) -> str:
        return ("−" if r.gap < 0 else "+") + self.hours(abs(r.gap))

    def _speed(self, r: chase.Line) -> str:
        if r.speed is None:
            return self.t("chase_unknown")
        return f"{self.hours(r.speed)} · {self.t('chase_src_' + r.source)}"

    def outcome(self, o: chase.Outcome) -> str:
        if o.kind != chase.REACHED:
            return self.t("chase_" + o.kind)
        if ROUGH_DAYS <= o.days < 364.5:
            text = "≈ " + self.t("rk_days", n=round(o.days))
        else:
            text = "≈ " + format_eta_duration(self.t, (round(o.days) if o.days >= ROUGH_DAYS else o.days) * 86400)
        if o.days > FAR_DAYS:
            return text
        day = QDate.currentDate().addDays(round(o.days))
        return f"{text} · {self.locale_.toString(day, QLocale.FormatType.ShortFormat)}"

    @staticmethod
    def _color(o: chase.Outcome) -> str:
        return {chase.PASSED: GREEN, chase.KEEPS: AMBER, chase.GROWS: RED, chase.UNKNOWN: GREY}.get(o.kind, "")

    def fill(self) -> None:
        opts, game, t = self.opts, self.games.get(self.appid), self.t
        self.pace_box.setVisible(opts["chase_pace"] == "own")
        self.table.show_columns(lambda i: i < 4 or opts["chase_" + chase.CASES[i - 4]])
        if game is None:
            self.rows = []
            self.table.set_rows([])
            self.mine.setText("")
            self._say([])
            return
        pace = chase.own_pace(opts, game.recent_minutes)
        self.mine.setText(t("chase_mine", hours=self.hours(game.playtime_hours), day=self.hours(pace)))
        self.rows = chase.lines(self.saved(), game.playtime_hours, pace, opts, time.time())
        self.table.set_rows(self.rows)
        self.read_btn.setEnabled(not self.asking and any(r.steam_id for r in self.rows))
        self._say(self._notes(game, opts))

    def _notes(self, game: Game, opts: dict) -> list[str]:
        t = self.t
        if not self.rows:
            return [t("chase_empty")]
        notes, target = [], game_target(game.appid, playlists.table_view(self.s), game.playtime_hours)
        if 0 < target < max(r.hours for r in self.rows) + opts["chase_lead"]:
            notes.append(t("chase_note_target", hours=self.hours(target)))
        if opts["chase_nonstop"]:
            notes.append(t("chase_note_nonstop"))
        if opts["chase_same"] and any(r.speed is None for r in self.rows):
            notes.append(t("chase_note_unknown"))
        return notes

    def _say(self, notes: list[str]) -> None:
        self.note.setText("\n".join(notes))
        self.note.setVisible(bool(notes))
        self.status.setText(self.t("chase_reading") if self.asking else "\n".join(self.errors))
        self.status.setVisible(bool(self.status.text()))

    # -- the players -----------------------------------------------------------------------------------
    def add(self) -> None:
        if not self.appid or not self.input.text().strip():
            return
        good, bad = chase.parse(self.input.text())
        self.errors = [self.t("chase_bad", text=part) for part in bad[:5]]
        rivals, now = self.saved(), time.time()
        for e in good:
            if e.hours is not None:
                rivals = chase.noted(rivals, {"name": e.name, "hours": e.hours}, now)
        self.input.setText("; ".join(bad))
        self.save(self.appid, rivals)
        profiles = [{"name": e.name, "id": e.profile} for e in good if e.profile]
        if profiles:
            self.read(profiles)

    def _read_due(self) -> None:
        """Old hours of public profiles, once per window: one that does not answer is not asked again and again."""
        if self.asking or not self.s.api_key.strip():
            return
        old = [r for r in chase.due(self.saved(), self.opts) if (self.appid, r["id"]) not in self.asked]
        if old:
            self.asked.update((self.appid, r["id"]) for r in old)
            self.read(old)

    def read(self, rivals: list[dict]) -> None:
        """Ask Steam for the hours of these profiles (dicts with ``name`` and ``id``)."""
        wanted = [(r["name"], r["id"]) for r in rivals if r["id"]]
        if self.asking or not wanted:
            return
        self.asking, key, appid = True, self.s.api_key, self.appid
        self.add_btn.setEnabled(False)
        self.fill()

        def work() -> list[tuple[str, str, Any]]:
            out: list[tuple[str, str, Any]] = []
            for name, profile in wanted:
                if self.closed:
                    break
                try:
                    out.append((name, profile, chase.ask_steam(key, profile, appid)))
                except chase.NoAnswer as exc:
                    out.append((name, profile, exc.code))
                    if exc.code in ("key", "offline"):      # the others would get the same answer
                        break
            return out
        in_background(self.win, work, lambda answer: self._answered(appid, answer))

    def _answered(self, appid: int, answer: Any) -> None:
        self.asking = False
        if self.closed:
            return
        self.add_btn.setEnabled(bool(self.appid))
        if isinstance(answer, Exception):
            self.errors = [str(answer) or answer.__class__.__name__]
            self.fill()
            return
        rivals, now = self.opts["chase_rivals"].get(str(appid), []), time.time()
        for name, profile, found in answer:
            if isinstance(found, str):
                self.errors.append((f"{name or profile}: " if found not in ("key", "offline") else "") + self.t("chase_err_" + found))
            else:
                rivals = chase.noted(rivals, {"name": name or (profile if profile != found["id"] else ""), **found}, now)
        self.save(appid, rivals)
        self._read_due()                # another game may have been picked in the meantime

    def edit(self, line: chase.Line) -> None:
        rivals = [dict(r) for r in self.saved()]
        r = rivals[line.index]
        box = RivalBox(self.win, line, r["day"], self.hours)
        if box.exec():
            r["name"], r["day"] = box.name_box.text().strip(), box.day
            if box.new_hours:
                r["log"] = chase.add_reading(r["log"], time.time(), box.hours)
            self.save(self.appid, rivals)

    def remove(self, line: chase.Line) -> None:
        rivals = self.saved()
        del rivals[line.index]
        self.save(self.appid, rivals)

    def row_menu(self, line: chase.Line) -> RoundMenu:
        menu = RoundMenu(parent=self)

        def item(icon: Any, text: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        item(FIF.EDIT, self.t("cr_edit"), lambda: self.edit(line))
        if line.steam_id:
            item(FIF.PEOPLE, self.t("chase_profile"), lambda: webbrowser.open(PROFILE.format(line.steam_id)))
        item(FIF.DELETE, self.t("pl_remove"), lambda: self.remove(line))
        return menu


def open_chase(win, appid: int = 0) -> None:
    games = [g for g in hidden_games.shown(win.live.engine.games or [], win.settings, hidden_games.TOOLS) if g.kind != "family"]
    if not games:
        tell(win, win.t("coll_need_games"), error=True)
        return
    show(ChaseDialog(win, games, appid))
