"""Playlists, "paid games only" (v2.0.8) and free and paid games apart (v3.0.3) in the Qt window: the page to edit them and what the overview needs.

The rules live in :mod:`steam_idle.playlists`; a change goes through ``win.set_option`` like every setting,
so the engine hears of it and a running list follows at once. The options of a list wait for the Save button (v3.1.6): a click
on a number used to count the whole library again and to rebuild the running list, which took minutes with 5,000 games.
"""
from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass
from typing import Any, Iterable, Optional

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, PushButton, RoundMenu,
                                SearchLineEdit)

from .. import hidden_games, plans, playlists as pl
from ..library import Game
from ..scheduler import select_games
from . import boom, settings_fields as sf
from .common import DecimalBox, IntBox, NameDialog, ask, flow_row, guard_wheel, mnemonic_safe, plain, tell
from .side_panel import CheckLine
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, ToolDialog, show

PLAYTIME = "playtime"
RUNNING = "running"
RESULTS = 200


# -- changing the lists (the page, the box in the overview and the right-click menu use these) -----------
def edit(win, ident: str, **values: Any) -> None:
    for key, value in changed(win.settings, ident, **values).items():
        win.set_option(key, value)
    win.overview.sync_playlists()


def changed(s: Any, ident: str, **values: Any) -> dict[str, Any]:
    """The settings that are different with these options of a list, with their new values."""
    if ident == pl.PAID:
        new = {"playlist_paid": pl.normalize_paid({**s.playlist_paid, **values})}
    elif ident == pl.TOUCH:
        new = pl.touch_options({**{k: getattr(s, k) for k in pl.TOUCH_DEFAULTS}, **values})
    elif ident in pl.MODES:
        new = {"playlist_split": pl.normalize_split({**s.playlist_split, **values})}
    else:
        new = {"playlists": pl.normalize_playlists([{**p, **values} if p["id"] == ident else p for p in s.playlists])}
    return {key: value for key, value in new.items() if value != getattr(s, key)}


def add(win, ident: str, appids: Iterable[int]) -> str:
    """Returns what to tell: how many games came in, or that the list is full."""
    p = pl.find(win.settings.playlists, ident)
    if p is None:
        return ""
    games, left = pl.add_games(p, appids)
    n = len(games) - len(p["games"])
    edit(win, ident, games=games)
    return win.t("pl_full", name=p["name"], n=left) if left else win.t("pl_added", name=p["name"], n=n)


def ask_name(win, start: str) -> str:
    t = win.t
    dialog = NameDialog(plain(t("pl_title")), plain(t("pl_name_ask")), win, "OK", plain(t("sed_cancel")), start)
    return pl.clean_name(dialog.name()) if dialog.exec() else ""


def create(win, appids: Iterable[int] = (), like: Optional[dict] = None) -> str:
    """Asks for the name; the id of the new list, "" when the person changed their mind."""
    s = win.settings
    name = ask_name(win, like["name"] if like else win.t("pl_new_name"))
    if not name:
        return ""
    fresh = pl.create(s.playlists, name, appids)
    if like is not None:
        fresh = {**like, "id": fresh["id"], "name": name, "games": list(like["games"])}
    win.set_option("playlists", [*s.playlists, fresh])
    win.overview.sync_playlists()
    return fresh["id"]


def choose(win, ident: str) -> None:
    if ident != win.settings.playlist_active:
        win.set_option("playlist_active", ident)
        win.overview.sync_playlists()


def in_use(s: Any) -> set[str]:
    """What a run takes its games from: the lists in the blocks of the plan (v3.1.7), or the chosen list."""
    plan = plans.active(s)
    if plan is None:
        return {s.playlist_active}
    return {b["games"][len(plans.LIST):] for b in plan["blocks"] if b["games"].startswith(plans.LIST)}


def use(win, ident: str) -> None:
    """The next run plays this list: with the plan that has it, else with a new plan of one block."""
    s = win.settings
    if plans.active(s) is None:
        choose(win, ident)
    elif ident not in in_use(s):
        word = plans.LIST + ident
        plan = next((p["id"] for p in s.plans if any(b["games"] == word for b in p["blocks"])), plans.NEW + word)
        win.save_options(sf.resolved(s, {"plan_active": plan}))
        win.overview.sync_playlists()


def runs(win) -> bool:
    return PLAYTIME in win.live.engine.runners


def menu(win, parent: QWidget, appid: int) -> RoundMenu:
    """"Add to playlist" of the right-click menu; a tick marks the lists the game is in."""
    t = win.t
    sub = RoundMenu(mnemonic_safe(plain(t("pl_menu_add"))), parent)
    sub.setIcon(FIF.MUSIC)

    def item(icon, text: str, fn) -> None:
        action = Action(icon, mnemonic_safe(plain(text)), sub)
        action.triggered.connect(lambda *_a: fn())
        sub.addAction(action)

    def toggle(p: dict) -> None:
        if appid in p["games"]:
            edit(win, p["id"], games=[a for a in p["games"] if a != appid])
        else:
            tell(win, add(win, p["id"], [appid]))
    for p in win.settings.playlists:
        item(FIF.ACCEPT if appid in p["games"] else FIF.ADD, f"{p['name']} ({len(p['games'])})", lambda p=p: toggle(p))
    if win.settings.playlists:
        sub.addSeparator()
    item(FIF.FOLDER_ADD, t("pl_menu_new"), lambda: create(win, [appid]))
    return sub


@dataclass(frozen=True)
class Mine:
    appid: int
    place: int
    game: Optional[Game]
    state: str


class PlaylistsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "pl_title", "pl_hint", width=1160, height=800)
        t, s = self.t, self.s
        self.planned = plans.active(s) is not None      # then paid, free … are blocks of the plan, and here are only the lists
        self.shown = next((p["id"] for p in s.playlists if p["id"] in in_use(s)), "") or (
            "" if self.planned else s.playlist_active) or self._first()
        self.filling = False
        self.dirty = False                      # v3.1.6: options were changed and wait for "Save"
        self._counted: Any = None
        self._running: frozenset[int] = frozenset()

        head = flow_row()
        self.which = ComboBox(self)
        self.which.setMinimumWidth(260)
        self.which.currentIndexChanged.connect(self._pick)
        head.addWidget(self.which)
        self.list_buttons: dict[str, PushButton] = {}
        for key, icon, fn in (("pl_new", FIF.ADD, self._new), ("pl_rename", FIF.EDIT, self._rename),
                              ("pl_copy", FIF.COPY, self._copy), ("pl_delete", FIF.DELETE, self._delete)):
            btn = self.list_buttons[key] = PushButton(icon, mnemonic_safe(plain(t(key))), self)
            btn.clicked.connect(lambda _c=False, f=fn: f())
            head.addWidget(btn)
        self.viewLayout.addLayout(head)

        line = flow_row(12)
        self.goal = self._combo([t("pl_goal_" + g, hours="X") for g in pl.GOALS])
        self.goal_pair = self._pair("pl_goal", self.goal)
        line.addWidget(self.goal_pair)
        self.hours = DecimalBox(self, 1)
        self.hours.setRange(0.1, 100000)
        self.hours.setFixedWidth(150)
        self.hours_pair = self._pair("pl_hours", self.hours)
        line.addWidget(self.hours_pair)
        self.minutes = self._number("touch_minutes")
        self.touched = self._combo([t("pl_" + ident[1:] if ident else "touch_all") for ident in pl.TOUCH_GAMES.values()])
        self.touch_pairs = [self._pair("touch_minutes", self.minutes), self._pair("touch_games", self.touched)]
        for pair in self.touch_pairs:
            line.addWidget(pair)
        self.more = PushButton(plain(t("pace_advanced")) + " ▸", self)
        self.more.clicked.connect(lambda _c=False: self._fold(self.advanced.isHidden()))
        line.addWidget(self.more)
        self.viewLayout.addLayout(line)

        self.advanced = QWidget(self)
        box = QVBoxLayout(self.advanced)
        box.setContentsMargins(0, 0, 0, 0)
        box.setSpacing(6)
        extra = flow_row(12)
        self.parallel = IntBox(self)
        self.parallel.setRange(0, pl.MAX_GAMES)
        self.parallel.setFixedWidth(130)
        extra.addWidget(self._pair("pl_parallel", self.parallel))
        self.extra = self._number("touch_extra_minutes")
        self.extra.setToolTip(t("touch_extra_hint"))
        self.touch_pairs.append(self._pair("touch_extra_minutes", self.extra))
        extra.addWidget(self.touch_pairs[-1])
        self.order = self._combo([t("pl_order_" + o) for o in pl.ORDERS])
        self.order_pair = self._pair("pl_order", self.order)
        extra.addWidget(self.order_pair)
        box.addLayout(extra)
        self.excluded = CheckLine(t("pl_excluded"), self)
        self.unsold = CheckLine(t("pl_unsold"), self)
        self.excluded_hint = CaptionLabel(t("pl_excluded_hint"), self)
        self.excluded_hint.setWordWrap(True)
        self.fill = CheckLine(t("pl_fill"), self)
        for w in (self.excluded, self.excluded_hint, self.unsold, self.fill):
            box.addWidget(w)
        groups = [t("pl_group_" + g) for g in pl.GROUPS]
        self.unknown, self.family = self._combo(groups), self._combo(groups)
        self.unknown.setToolTip(t("pl_unknown_hint"))
        self.groups_pair = QWidget(self)
        sorts = flow_row(12)
        sorts.addWidget(self._pair("pl_unknown", self.unknown))
        sorts.addWidget(self._pair("pl_family", self.family))
        self.groups_pair.setLayout(sorts)
        box.addWidget(self.groups_pair)
        self.viewLayout.addWidget(self.advanced)
        self.advanced.hide()
        self.paid_hint = BodyLabel("", self)
        self.paid_hint.setWordWrap(True)
        self.viewLayout.addWidget(self.paid_hint)

        self.both = QWidget(self)
        sides = QHBoxLayout(self.both)
        sides.setContentsMargins(0, 0, 0, 0)
        sides.setSpacing(12)
        self.query = SearchLineEdit(self)
        self.query.setPlaceholderText(plain(t("pl_find")).rstrip(":： "))
        self.query.textChanged.connect(lambda _x: self._typing.start())
        self._typing = QTimer(self, singleShot=True, interval=150)
        self._typing.timeout.connect(self._search)
        hours = Column(t("col_hours"), lambda g: f"{g.playtime_hours:.1f}", 130, key=lambda g: g.playtime_hours, right=True)
        self.found = self._table([Column(t("col_name"), lambda g: g.name), hours], lambda g: g.appid)
        self.found.activated.connect(lambda g: self._add([g.appid]))
        self.count = BodyLabel("", self)
        self.mine = self._table([
            Column("#", lambda r: str(r.place), 50, key=lambda r: r.place, right=True),
            Column(t("col_name"), lambda r: r.game.name if r.game else f"App {r.appid}"),
            Column(t("col_hours"), lambda r: f"{r.game.playtime_hours:.1f}" if r.game else "–", 125,
                   key=lambda r: r.game.playtime_hours if r.game else -1.0, right=True),
            Column(t("col_state"), lambda r: t("pl_state_" + r.state) if r.state else "", 215,
                   color=lambda r: GREEN if r.state == RUNNING else "" if r.state in ("", pl.STATE_OK) else AMBER)],
            lambda r: r.appid)
        for top, table, buttons in (
                (self.query, self.found, (("pl_add", FIF.ADD, lambda: self._add(g.appid for g in self.found.selected())),
                                          ("pl_top", FIF.HISTORY, self._fill))),
                (self.count, self.mine, (("pl_remove", FIF.REMOVE, self._remove), ("pl_up", FIF.UP, lambda: self._move(-1)),
                                         ("pl_down", FIF.DOWN, lambda: self._move(1))))):
            side = QVBoxLayout()
            side.setSpacing(6)
            top.setFixedHeight(33)
            side.addWidget(top)
            side.addWidget(table, 1)
            row = flow_row()
            for key, icon, fn in buttons:
                btn = PushButton(icon, mnemonic_safe(plain(t(key))), self)
                btn.clicked.connect(lambda _c=False, f=fn: f())
                row.addWidget(btn)
            side.addLayout(row)
            sides.addLayout(side, 1)
        key = QShortcut(QKeySequence(QKeySequence.StandardKey.Delete), self.mine.table, context=Qt.ShortcutContext.WidgetShortcut)
        key.activated.connect(self._remove)         # v3.8.5
        self.viewLayout.addWidget(self.both, 1)
        self.boom_btn = boom.red_button(t("boom_name") + " …", self.buttonGroup)
        self.boom_btn.clicked.connect(lambda _c=False: self._boom())
        self.buttonLayout.insertWidget(0, self.boom_btn, 1)
        self.filler = QWidget(self)         # keeps the options at the top when there is no list to show
        self.viewLayout.addWidget(self.filler, 1)
        self.viewLayout.addWidget(self.status)
        self.save_btn = self.button("save_do", self._save)
        self.start_btn = self.button("pl_start", self._start, primary=True)
        self.stop_btn = self.button("stop", lambda: win.live.stop_mode(PLAYTIME))

        for signal in (self.goal.currentIndexChanged, self.order.currentIndexChanged, self.hours.valueChanged,
                       self.parallel.valueChanged, self.excluded.changed, self.unsold.changed, self.fill.changed,
                       self.unknown.currentIndexChanged, self.family.currentIndexChanged, self.minutes.valueChanged,
                       self.touched.currentIndexChanged, self.extra.valueChanged):
            signal.connect(lambda _v: self._keep())
        win.live.snapshot.connect(self._news)
        self.refresh()
        if win.live.engine.games is None:
            win.live.load(False, silent=True)

    # -- parts ------------------------------------------------------------------------------------------
    def _combo(self, texts: Iterable[str]) -> ComboBox:
        box = ComboBox(self)
        box.addItems([plain(x) for x in texts])
        box.setMinimumWidth(260)
        guard_wheel(box)
        return box

    def _number(self, key: str) -> IntBox:
        box = IntBox(self)
        box.setRange(*pl.TOUCH_LIMITS[key])
        box.setFixedWidth(130)
        return box

    def _pair(self, key: str, box: QWidget) -> QWidget:
        both = QWidget(self)
        lay = QHBoxLayout(both)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.addWidget(BodyLabel(plain(self.t(key)), both))
        lay.addWidget(box)
        return both

    def _table(self, columns: list[Column], key) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=True)
        table.apply_look(self.s)
        return table

    def _boom(self) -> None:
        self.done(0)                # one page at a time, and the red one wants all the attention
        self.win.boom.open()

    def _fold(self, out: bool) -> None:
        self.advanced.setVisible(out)
        self.more.setText(plain(self.t("pace_advanced")) + (" ▾" if out else " ▸"))

    # -- showing -------------------------------------------------------------------------------------------
    def playlist(self) -> Optional[dict]:
        return pl.find(self.s.playlists, self.shown)

    def _first(self) -> str:
        return self.s.playlists[0]["id"] if self.s.playlists else "" if self.planned else pl.PAID

    def refresh(self) -> None:
        s, t, engine = self.s, self.t, self.win.live.engine
        if self.shown not in pl.MODES and self.playlist() is None:
            self.shown = self._first()
        empty = not self.shown
        whole = self.shown in pl.MODES          # no list of single games, but a part of the library
        paid, touch = self.shown == pl.PAID, self.shown == pl.TOUCH
        self.filling = True
        try:
            if not self.dirty and not empty:
                self._show_options()
            self.which.clear()
            used = in_use(s)
            for ident, text in pl.choices(t, s)[1:]:
                if not (self.planned and ident in pl.MODES):
                    self.which.addItem(("▶ " if ident in used else "") + text, userData=ident)
            self.which.setCurrentIndex(self.which.findData(self.shown))
        finally:
            self.filling = False
        for w in self.touch_pairs:
            w.setVisible(touch)
        for w in (self.order_pair, self.excluded, self.excluded_hint, self.both):
            w.setVisible(not whole and not empty)
        self.paid_hint.setVisible(whole)
        self.filler.setVisible(whole or empty)
        self.which.setVisible(not empty)
        self.more.setVisible(not empty)
        if empty:
            self._fold(False)
        self.paid_hint.setText(t("pl_touch_hint" if touch else "pl_paid_hint" if paid else "pl_free_hint" if self.shown == pl.FREE else "pl_split_hint"))
        self.unsold.setVisible(paid)
        self._show_open()
        for key in ("pl_rename", "pl_copy", "pl_delete"):
            self.list_buttons[key].setEnabled(not whole and not empty)
        self.start_btn.setEnabled(whole or not empty and bool(self.playlist()["games"]))
        self.stop_btn.setEnabled(runs(self.win))
        self._show_status()
        if not whole and not empty:
            self._show_mine(engine)
            self._search()

    def _show_options(self) -> None:
        """The controls say what is saved."""
        s, whole = self.s, self.shown in pl.MODES
        paid, touch = self.shown == pl.PAID, self.shown == pl.TOUCH
        own = pl.touch_options(s)
        options = (pl.active(pl.Preview(s, pl.TOUCH)) if touch else pl.normalize_paid(s.playlist_paid) if paid else pl.normalize_split(s.playlist_split) if whole
                   else self.playlist())
        self.goal.setCurrentIndex(pl.GOALS.index(options["goal"]))
        self.hours.setValue(options["hours"])
        self.minutes.setValue(own["touch_minutes"])
        self.extra.setValue(own["touch_extra_minutes"])
        self.touched.setCurrentIndex(list(pl.TOUCH_GAMES).index(own["touch_games"]))
        self.parallel.setValue(options["parallel"])
        self.order.setCurrentIndex(pl.ORDERS.index(options.get("order", pl.ORDER_LIST)))
        self.excluded.box.setChecked(bool(options.get("excluded")))
        self.unsold.box.setChecked(bool(options.get("unsold")))
        self.fill.box.setChecked(bool(options.get("fill")))
        for key, box in (("unknown", self.unknown), ("family", self.family)):
            box.setCurrentIndex(pl.GROUPS.index(options.get(key, pl.SPLIT_DEFAULTS[key])))

    def _show_open(self) -> None:
        """Which options there are with what is chosen right now, and whether something waits for "Save"."""
        whole, touch = self.shown in pl.MODES, self.shown == pl.TOUCH
        self.goal_pair.setVisible(not touch and bool(self.shown))
        self.hours_pair.setVisible(not touch and bool(self.shown) and pl.GOALS[self.goal.currentIndex()] in (pl.GOAL_TOTAL, pl.GOAL_EACH))
        kinds = pl.TOUCH_GAMES[self._touch_games()] if touch else self.shown if whole else ""
        self.groups_pair.setVisible(kinds in pl.SPLITS or kinds == pl.FREE)
        self.fill.setVisible(kinds in pl.SPLITS)
        self.save_btn.setEnabled(self.dirty)

    def _touch_games(self) -> str:
        return list(pl.TOUCH_GAMES)[self.touched.currentIndex()]

    def _count_from(self) -> tuple:
        """What the numbers in the status line depend on, apart from the settings."""
        engine = self.win.live.engine
        return self.shown, id(engine.games), len(engine.games or ()), len(engine.done), id(pl.paid()), id(pl.groups())

    def _show_status(self) -> None:
        if self.dirty:
            anew = self.s.run_save_restart == "all" and self.win.live.playtime_running() and self.shown in in_use(self.s)
            self.status.setText(self.t("save_open_run" if anew else "save_open_idle"))
        elif self.shown in pl.MODES:
            self.status.setText(self._count_text())
        else:
            self.status.setText("" if self.s.playlists else self.t("pl_empty"))
        self._counted = self._count_from()

    def _count_text(self) -> str:
        """How many games of each kind there are, as soon as the prices are known."""
        if self.shown == pl.TOUCH:
            games = self.win.live.engine.games
            if games is None:
                return ""
            run = select_games(games, self.win.live.engine.done, pl.view(pl.Preview(self.s, pl.TOUCH)))
            return self.t("pl_touch_count", n=len(run.todo), never=sum(1 for g in run.todo if g.playtime_minutes <= 0))
        t, known = self.t, pl.paid() if self.shown == pl.PAID else pl.groups()
        if known is None:
            return t("pl_paid_unknown")
        if self.shown == pl.PAID:
            return t("pl_paid_count", n=len(known))
        kinds = list(known.values())
        return t("pl_split_count", free=kinds.count(pl.GROUP_FREE), paid=kinds.count(pl.GROUP_PAID))

    def _show_mine(self, engine) -> None:
        p, games = self.playlist(), list(engine.games or [])
        known = {g.appid: g for g in games}
        states = {}
        if engine.games is not None:
            states = pl.game_states(p, select_games(games, engine.done, pl.view(pl.Preview(self.s, self.shown))), known)
        self._running = self._playing()
        self.mine.set_rows([Mine(a, i, known.get(a), RUNNING if a in self._running else states.get(a, ""))
                            for i, a in enumerate(p["games"], 1) if a not in hidden_games.gone(self.s, hidden_games.TOOLS, self._running)])
        self.count.setText(self.t("pl_count", n=len(p["games"])))

    def _playing(self) -> frozenset[int]:
        run = self.win.live.engine.runners.get(PLAYTIME)
        return frozenset(j.appid for j in run.snapshot().running) if run is not None else frozenset()

    def _news(self, _snap: Any) -> None:
        """The engine has something new, several times a second. Games are only counted and listed again when that can change something."""
        if self.closed:
            return
        self.stop_btn.setEnabled(runs(self.win))
        if self.shown in pl.MODES:
            if self._counted != self._count_from():
                self._show_status()
        elif not self.shown:
            return
        elif (self._playing() != self._running or (
                not self.found.model.all_rows() and not self.query.text() and self.win.live.engine.games)):
            self._show_mine(self.win.live.engine)
            self._search()

    def _search(self) -> None:
        p = self.playlist()
        if p is None:
            return
        words, inside = self.query.text().lower().split(), set(p["games"])
        games = sorted((g for g in hidden_games.shown(self.win.live.engine.games or [], self.s, hidden_games.TOOLS) if g.appid not in inside
                        and all(w in g.name.lower() or w == str(g.appid) for w in words)),
                       key=lambda g: (-g.playtime_hours, g.name.lower()))
        self.found.set_rows(games[:RESULTS])

    # -- clicks -----------------------------------------------------------------------------------------------
    def _pick(self, _i: int) -> None:
        ident = self.which.currentData()
        if not self.filling and ident and ident != self.shown:
            self._settle()
            self.shown = ident
            self.refresh()

    def _values(self) -> dict[str, Any]:
        """The settings that "Save" would change."""
        sorts = {"fill": self.fill.box.isChecked(), "unknown": pl.GROUPS[self.unknown.currentIndex()], "family": pl.GROUPS[self.family.currentIndex()]}
        if self.shown == pl.TOUCH:
            return {**(changed(self.s, pl.FREE_FIRST, **sorts) if pl.TOUCH_GAMES[self._touch_games()] else {}),
                    **changed(self.s, pl.TOUCH, touch_minutes=self.minutes.value(), touch_extra_minutes=self.extra.value(),
                              touch_parallel=self.parallel.value(), touch_games=self._touch_games())}
        return changed(self.s, self.shown, goal=pl.GOALS[self.goal.currentIndex()], order=pl.ORDERS[self.order.currentIndex()],
                       hours=self.hours.value(), parallel=self.parallel.value(), excluded=self.excluded.box.isChecked(),
                       unsold=self.unsold.box.isChecked(), **sorts)

    def _keep(self) -> None:
        """An option was changed: it only waits (v3.1.6)."""
        if self.filling:
            return
        self.dirty = bool(self._values())
        self._show_open()
        self._show_status()

    def _save(self) -> None:
        """All options at once; if this list is the one that runs, the run stops and begins again."""
        values = self._values() if self.dirty else {}
        self.dirty = False
        self.win.save_options(values, fresh=self.shown in in_use(self.s))
        self.win.overview.sync_playlists()
        self.refresh()

    def _settle(self) -> None:
        """Before another list is shown or the page closes: nothing gets lost without a question."""
        if self.dirty:
            if ask(self.win, self.t("save_ask"), plain(self.t("pl_title"))):
                self._save()
            self.dirty = False

    def done(self, code: int) -> None:
        self._settle()
        super().done(code)

    def _start(self) -> None:
        win = self.win
        if self.dirty:
            self._save()
        use(win, self.shown)
        win.flush()
        if not runs(win):
            win.overview.set_mode(PLAYTIME)
            win.live.start_mode(PLAYTIME)
        self.refresh()

    def _add(self, appids: Iterable[int]) -> None:
        ids = list(appids)
        if ids:
            text = add(self.win, self.shown, ids)
            self.refresh()
            self.status.setText(text)

    def _fill(self) -> None:
        """The most played games that may run, until the list is full."""
        p = self.playlist()
        blocked = set() if p["excluded"] else set(hidden_games.left_alone(self.s))
        games = sorted((g for g in hidden_games.shown(self.win.live.engine.games or [], self.s, hidden_games.TOOLS) if g.kind in ("game", "free") and g.playtime_hours > 0
                        and g.appid not in blocked and g.appid not in p["games"]), key=lambda g: -g.playtime_hours)
        self._add(g.appid for g in games[:pl.MAX_GAMES - len(p["games"])])

    def _remove(self) -> None:
        gone = {r.appid for r in self.mine.selected()}
        if gone:
            edit(self.win, self.shown, games=[a for a in self.playlist()["games"] if a not in gone])
            self.refresh()

    def _move(self, step: int) -> None:
        marked = {r.appid for r in self.mine.selected()}
        if marked:
            edit(self.win, self.shown, games=pl.move(self.playlist()["games"], marked, step))
            self.refresh()
            self.mine.select(lambda r: r.appid in marked)

    def _new(self) -> None:
        self._show_new(create(self.win))

    def _copy(self) -> None:
        self._show_new(create(self.win, like=self.playlist()))

    def _show_new(self, ident: str) -> None:
        if ident:
            self._settle()
            self.shown = ident
            self.refresh()

    def _rename(self) -> None:
        name = ask_name(self.win, self.playlist()["name"])
        if name:
            edit(self.win, self.shown, name=name)
            self.refresh()

    def _delete(self) -> None:
        win, p, t = self.win, self.playlist(), self.t
        chosen = p["id"] in in_use(self.s)
        text = t("pl_delete_ask", name=p["name"])
        if chosen and runs(win):
            text += "\n\n" + t("pl_delete_running")
        if not ask(win, text, plain(t("pl_title"))):
            return
        self.dirty = False
        if chosen:                  # never let the whole library take over from a deleted list
            win.live.stop_mode(PLAYTIME)
            if not self.planned:    # a block without its list says so and runs nothing
                win.set_option("playlist_active", "")
        win.set_option("playlists", [x for x in self.s.playlists if x["id"] != p["id"]])
        win.overview.sync_playlists()
        self.refresh()


def open_playlists(win) -> PlaylistsDialog:
    dialog = PlaylistsDialog(win)
    show(dialog)
    return dialog
