"""One game in detail: unlock or lock single achievements, change its stats, set an own price.

The rules are in :mod:`steam_idle.achievement_view`, :mod:`steam_idle.stats_editor` and
:mod:`steam_idle.price_target`; every answer from Steam comes from a short-lived worker process.
"""
from __future__ import annotations

import contextlib
import io
import time
import webbrowser
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QItemSelection, QItemSelectionModel, QPoint, Qt
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QHBoxLayout, QStackedWidget, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FlowLayout, FluentIcon as FIF, LineEdit,
                                MessageBoxBase, PrimaryPushButton, PushButton, RoundMenu, SearchLineEdit,
                                SegmentedWidget, SubtitleLabel)

from .. import ach_extras, achievement_view as av, config as cfg, price_target, stats_editor as se
from .common import ask, in_background, mnemonic_safe, plain, show_path, tell
from .pace_dialog import PaceDialog
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY, ToolDialog, show

SHOWN_LINES = 25                    # changes named one by one in a question


class TextQuestion(MessageBoxBase):
    """Asks for one short text; an empty answer is allowed."""

    def __init__(self, win, title: str, text: str, value: str = "") -> None:
        super().__init__(win)
        note = BodyLabel(text, self)
        note.setWordWrap(True)
        self.box = LineEdit(self)
        self.box.setText(value)
        self.box.selectAll()
        self.box.setAccessibleName(plain(title))
        self.box.returnPressed.connect(lambda: self.yesButton.click())
        for part in (SubtitleLabel(plain(title), self), note, self.box):
            self.viewLayout.addWidget(part)
        self.widget.setMinimumWidth(460)
        self.yesButton.setText("OK")
        self.cancelButton.setText(plain(win.t("free_skipped_close")))
        self.box.setFocus()


def ask_text(win, title: str, text: str, value: str = "") -> Optional[str]:
    """What was typed, or ``None`` if the person closed the question."""
    dialog = TextQuestion(win, title, text, value)
    return dialog.box.text() if dialog.exec() else None


class GamePage(QWidget):
    """What both tabs share: head line, search, "show" filter, list, and one job at a time."""
    SHOW: tuple[str, ...] = ()
    SHOW_TEXT = ""

    def __init__(self, dialog: "AchievementsDialog", hint: str, columns: Iterable[Column], first: str) -> None:
        super().__init__(dialog)
        self.dialog, self.win, self.t = dialog, dialog.win, dialog.t
        self.rows: list = []
        self.busy = self.loaded = False
        self.locked: list[QWidget] = []         # waits while a job runs
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(0, 4, 0, 0)
        self.lay.setSpacing(8)
        self.head = BodyLabel("", self)
        note = CaptionLabel(self.t(hint), self)
        for label in (self.head, note):
            label.setWordWrap(True)
            self.lay.addWidget(label)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(plain(self.t("achv_search")).rstrip(" :") + " …")
        self.search.setFixedWidth(260)
        self.search.textChanged.connect(lambda _x: self.fill())
        self.show_box = ComboBox(self)
        self.show_box.addItems([plain(self.t(self.SHOW_TEXT + key)) for key in self.SHOW])
        self.show_box.setCurrentIndex(self.SHOW.index(first))
        self.show_box.currentIndexChanged.connect(lambda _i: self.fill())
        top = QHBoxLayout()
        top.addWidget(self.search)
        top.addWidget(self.show_box)
        top.addStretch(1)
        self.lay.addLayout(top)
        self.list = ListTable(columns, lambda r: r.name, self.t, self, search=False, multi=True)
        self.list.apply_look(self.win.settings)
        self.lay.addWidget(self.list, 1)

    @property
    def filter(self) -> str:
        return self.SHOW[max(0, self.show_box.currentIndex())]

    def bar(self, *buttons: tuple[str, Callable[[], Any], bool]) -> list[PushButton]:
        """A row of buttons that wraps in narrow windows: (text key, action, highlighted)."""
        holder = QWidget(self)
        flow = FlowLayout(holder, needAni=False)
        flow.setContentsMargins(0, 0, 0, 0)
        flow.setHorizontalSpacing(8)
        flow.setVerticalSpacing(6)
        made = []
        for key, fn, primary in buttons:
            btn = (PrimaryPushButton if primary else PushButton)(mnemonic_safe(plain(self.t(key))), holder)
            btn.clicked.connect(lambda _c=False, fn=fn: fn())
            flow.addWidget(btn)
            made.append(btn)
        self.lay.addWidget(holder)
        return made

    def set_busy(self, on: bool, text: str = "") -> None:
        self.busy = on
        for btn in self.locked:
            btn.setEnabled(not on)
        if text:
            self.head.setText(text)

    def run(self, text: str, work: Callable[[], Any], done: Callable[[Any], None]) -> None:
        """Ask Steam in the background. ``done`` also runs when the dialog is gone: the log wants to know."""
        self.set_busy(True, text)
        in_background(self.win, work, done)

    def report(self, text: str) -> None:
        self.win.live.engine.log(text)
        if not self.dialog.closed:
            self.load()

    def load(self) -> None:
        raise NotImplementedError

    def fill(self) -> None:
        raise NotImplementedError

    def arrived(self, result: Any, nothing: str) -> None:
        """The list from Steam is here (or the reason why not)."""
        if self.dialog.closed:
            return
        self.set_busy(False)
        failed = isinstance(result, Exception)
        self.rows = [] if failed else result.rows
        self.loaded = bool(self.rows)
        self.fill()
        if not self.rows:
            error = str(result) if failed else result.error
            self.head.setText(self.t("achv_error", error=error) if error else self.t(nothing, name=self.dialog.name))


class AchievementsPage(GamePage):
    SHOW, SHOW_TEXT = se.ACHV_FILTERS, "achv_show_"

    def __init__(self, dialog: "AchievementsDialog") -> None:
        t = dialog.t
        super().__init__(dialog, "achv_hint", (
            Column(t("achv_col_state"), lambda r: ("🔒" if r.protected else "") + ("✓" if r.achieved else "✗"), 62,
                   key=lambda r: (r.achieved, r.protected), color=lambda r: GREEN if r.achieved else GREY),
            Column(t("achv_col_display"), lambda r: r.display, 230),
            Column(t("achv_col_desc"), lambda r: r.desc or (t("achv_hidden") if r.hidden else "")),
            Column(t("achv_col_when"), lambda r: av.format_unlock_time(r.unlocktime), 140, key=lambda r: r.unlocktime),
            Column(t("achv_col_percent"), lambda r: "" if r.percent is None else f"{r.percent:.1f} %", 90, right=True,
                   key=lambda r: -1.0 if r.percent is None else r.percent)), dialog.opts["achv_default_filter"])
        self.bar(("achv_select_all", self.list.table.selectAll, False), ("achv_select_invert", self.invert, False),
                 ("achv_select_none", self.list.table.clearSelection, False))
        self.locked = self.bar(("achv_unlock", lambda: self.change(True), True),
                               ("achv_lock", lambda: self.change(False), False), ("achv_reload", self.load, False))
        self.bar(("xt_guide_btn", self.guide, False), ("pace_view", self.pace, False))
        self.list.menu.connect(self.row_menu)

    def guide(self, row: Optional[av.AchievementRow] = None) -> None:
        """Search a guide for one achievement in the browser."""
        picked = row or next(iter(self.list.selected()), None)
        if picked is None:
            tell(self.win, self.t("xt_guide_pick"), error=True)
            return
        d = self.dialog
        webbrowser.open(ach_extras.guide_url(d.appid, d.name, picked.display, ach_extras.options_from(d.s)))

    def pace(self) -> None:
        """How the app would unlock this game after a public profile (v4.9.2)."""
        if not self.rows:
            tell(self.win, self.t("achv_none", name=self.dialog.name), error=True)
            return
        show(PaceDialog(self.win, self.dialog.appid, self.dialog.name, self.rows))

    def row_menu(self, row: av.AchievementRow, pos: QPoint) -> None:
        menu = RoundMenu(parent=self)
        menu.addAction(Action(FIF.SEARCH, mnemonic_safe(plain(self.t("xt_guide_btn"))), menu,
                              triggered=lambda *_a: self.guide(row)))
        menu.exec(pos)

    def invert(self) -> None:
        model, table = self.list.model, self.list.table
        if model.rowCount():
            everything = QItemSelection(model.index(0, 0), model.index(model.rowCount() - 1, 0))
            flags = QItemSelectionModel.SelectionFlag
            table.selectionModel().select(everything, flags.Toggle | flags.Rows)
            table.updateSelectedRows()

    def fill(self) -> None:
        needle, wanted = self.search.text().strip().lower(), self.filter
        self.list.set_rows(r for r in self.rows if (wanted == "all" or r.achieved == (wanted == "unlocked"))
                           and needle in f"{r.display} {r.desc} {r.name}".lower())
        if self.rows and not self.busy:
            got, total, protected = av.summary(self.rows)
            self.head.setText(self.t("achv_summary", name=self.dialog.name, got=got, total=total, protected=protected))

    def load(self) -> None:
        d = self.dialog

        def work() -> av.WorkerResult:
            result = av.run_worker(d.appid, list_all=True, dll=d.dll, steam_path=d.s.steam_path)
            if result.rows and d.opts["achv_fetch_percent"]:
                av.apply_percentages(result.rows, self.win.live.engine.extras.percentages(
                    d.appid, d.s.ach_rates_days, av.fetch_global_percentages))
            return result

        self.run(self.t("achv_loading", name=d.name), work, self.counted)

    def counted(self, result: Any) -> None:
        """The list is here: its count is also the right one for the overview (v4.6.1)."""
        self.arrived(result, "achv_none")
        if not isinstance(result, Exception) and result.rows:
            unlocked, total, _protected = av.summary(result.rows)
            engine, appid = self.win.live.engine, self.dialog.appid
            engine.post(lambda: engine.achievements_read(appid, unlocked, total))

    def change(self, unlock: bool) -> None:
        d, t = self.dialog, self.t
        if self.busy:
            return
        allow = bool(d.opts["achv_allow_protected"])
        names = av.plan_changes(self.rows, [r.name for r in self.list.selected()], unlock, allow_protected=allow)
        if not names:
            tell(self.win, t("achv_nothing_selected"), error=True)
            return
        question = t("achv_confirm_unlock" if unlock else "achv_confirm_lock", n=len(names), name=d.name)
        if d.opts["achv_confirm"] and not ask(self.win, question, plain(t("achv_unlock" if unlock else "achv_lock"))):
            return

        def done(result: Any) -> None:
            error = str(result) if isinstance(result, Exception) else result.error
            if error:
                self.report(t("achv_error", error=error))
                return
            ok = sum(answer in av.RESULTS_OK for _name, answer in result.changes)
            self.report(t("achv_changed", ok=ok, n=len(names), name=d.name))

        self.run(t("achv_saving"), lambda: av.run_worker(
            d.appid, unlock=names if unlock else (), lock=() if unlock else names, dll=d.dll,
            steam_path=d.s.steam_path, allow_protected=allow), done)


class StatsPage(GamePage):
    SHOW, SHOW_TEXT = ("all", "changed", "nondefault"), "stats_show_"

    def __init__(self, dialog: "AchievementsDialog") -> None:
        t = dialog.t
        self.pending: dict[str, float] = {}
        self.decimals = int(dialog.opts["stats_float_decimals"])

        def number(value: Callable[[se.StatRow], Optional[float]]) -> Callable[[se.StatRow], float]:
            return lambda r: float("-inf") if value(r) is None else value(r)

        def color(row: se.StatRow) -> str:
            return AMBER if row.name in self.pending else GREY if self.reason(row) else ""

        super().__init__(dialog, "stats_hint", (
            Column(t("stats_col_flags"), lambda r: ("🔒" if r.protected else "") + ("⤒" if r.increment_only else "")
                   + ("⌀" if r.kind == se.KIND_AVGRATE else ""), 62),
            Column(t("stats_col_display"), lambda r: r.display, color=color),
            Column(t("stats_col_name"), lambda r: r.name, 170, color=lambda _r: GREY),
            Column(t("stats_col_value"), lambda r: self.text(r.value, r.kind), 110, right=True, color=color,
                   key=number(lambda r: r.value)),
            Column(t("stats_col_new"), lambda r: self.text(self.pending[r.name], r.kind) if r.name in self.pending
                   else "", 110, right=True, color=lambda _r: AMBER, key=number(lambda r: self.pending.get(r.name))),
            Column(t("stats_col_default"), lambda r: self.text(r.default, r.kind), 90, right=True,
                   key=number(lambda r: r.default)),
            Column(t("stats_col_range"), self.range_text, 150)), "all")
        self.list.activated.connect(self.edit)
        for key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            QShortcut(QKeySequence(key), self.list.table, activated=self._edit_first,
                      context=Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self.locked = self.bar(("stats_set_default", self.to_default, False), ("stats_add", self.add_amount, False),
                               ("stats_discard", self.discard, False), ("stats_restore", self.restore, False))
        last = [("stats_save", self.save, True), ("achv_reload", self.load, False)]
        if dialog.opts["stats_reset_enabled"]:
            last.append(("stats_reset_all", self.reset_all, False))
        self.locked += self.bar(*last)

    # -- texts ---------------------------------------------------------------------------------
    def text(self, value: Optional[float], kind: str) -> str:
        return se.format_value(value, kind, self.decimals)

    def range_text(self, row: se.StatRow) -> str:
        if row.min is None and row.max is None:
            return self.t("stats_range_any")
        low = "−∞" if row.min is None else self.text(row.min, row.kind)
        high = "∞" if row.max is None else self.text(row.max, row.kind)
        return f"{low} … {high}"

    def reason(self, row: se.StatRow) -> str:
        """Why this stat is read-only, or nothing."""
        if row.kind == se.KIND_AVGRATE:
            return self.t("stats_reason_avgrate")
        if row.protected and not self.dialog.opts["stats_edit_protected"]:
            return self.t("stats_reason_protected")
        return ""

    def lines(self, plan: list[se.PlannedChange]) -> str:
        out = []
        for p in plan[:SHOWN_LINES]:
            why = ", ".join(self.t(f"stats_reason_{r}") for r in p.reasons)
            out.append(f"• {p.display}: {self.text(p.old, p.kind)} → {self.text(p.new, p.kind)}"
                       + (f"  ({why})" if why else ""))
        return "\n".join(out) + (f"\n… +{len(plan) - SHOWN_LINES}" if len(plan) > SHOWN_LINES else "")

    # -- list ----------------------------------------------------------------------------------
    def fill(self) -> None:
        self.list.set_rows(se.visible_rows(self.rows, self.dialog.opts, self.search.text(), self.filter, self.pending))
        if self.rows and not self.busy:
            self.head.setText(self.t("stats_summary", name=self.dialog.name, total=len(self.rows),
                                     changed=len(self.pending)))

    def load(self) -> None:
        d = self.dialog

        def done(result: Any) -> None:
            self.pending = {}
            self.arrived(result, "stats_none")

        self.run(self.t("stats_loading", name=d.name),
                 lambda: se.run_worker(d.appid, list_all=True, dll=d.dll, steam_path=d.s.steam_path), done)

    # -- pending changes ------------------------------------------------------------------------
    def _edit_first(self) -> None:
        rows = self.list.selected()
        if rows:
            self.edit(rows[0])

    def edit(self, row: Optional[se.StatRow]) -> None:
        t = self.t
        if self.busy or row is None:
            return
        reason = self.reason(row)
        if reason:
            tell(self.win, t("stats_readonly", display=row.display, reason=reason), error=True)
            return
        now, kind = self.pending.get(row.name, row.value), t(f"stats_kind_{row.kind}")
        answer = ask_text(self.win, t("stats_edit_title"),
                          t("stats_edit_prompt", display=row.display, name=row.name, kind=kind,
                            value=self.text(row.value, row.kind), range=self.range_text(row)),
                          "" if now is None else se.format_value(now, row.kind, max(self.decimals, 6)))
        if answer is None:
            return
        value = se.parse_value(answer, row.kind)
        if value is None:
            tell(self.win, t("stats_bad_value", text=answer, kind=kind), error=True)
            return
        self.set_pending(row, value)
        self.fill()

    def set_pending(self, row: se.StatRow, value: float) -> None:
        if row.kind == se.KIND_INT:
            value = float(int(round(value)))
        if value == row.value:
            self.pending.pop(row.name, None)
        else:
            self.pending[row.name] = value

    def _picked(self) -> list[se.StatRow]:
        return [r for r in self.list.selected() if not self.reason(r)]

    def to_default(self) -> None:
        for row in self._picked():
            self.set_pending(row, row.default)
        self.fill()

    def add_amount(self) -> None:
        rows, t = self._picked(), self.t
        answer = ask_text(self.win, t("stats_edit_title"), t("stats_add_prompt")) if rows else None
        if answer is None:
            return
        amount = se.parse_value(answer, se.KIND_FLOAT)
        if amount is None:
            tell(self.win, t("stats_bad_value", text=answer, kind=t("stats_kind_float")), error=True)
            return
        for row in rows:
            self.set_pending(row, (self.pending.get(row.name, row.value) or 0.0) + amount)
        self.fill()

    def discard(self) -> None:
        self.pending = {}
        self.fill()

    def restore(self) -> None:
        backups = se.list_backups(cfg.DATA_DIR, self.dialog.appid)
        if backups:
            show(BackupsDialog(self, backups))
        else:
            tell(self.win, self.t("stats_no_backups"), error=True)

    def take_backup(self, backup: se.Backup) -> None:
        pending = se.pending_from_backup(self.rows, backup)
        if not pending:
            tell(self.win, self.t("stats_backup_none_differ"))
            return
        self.pending = pending
        self.show_box.setCurrentIndex(self.SHOW.index("changed"))
        self.fill()

    # -- to Steam ------------------------------------------------------------------------------
    def _back_up(self, reason: str) -> None:
        d, log = self.dialog, self.win.live.engine.log
        if not d.opts["stats_backup"]:
            return
        try:
            path = se.save_backup(cfg.DATA_DIR, d.appid, d.name, self.rows, keep=int(d.opts["stats_backup_keep"]),
                                  reason=reason)
        except OSError as exc:
            log(self.t("achv_error", error=exc))
            return
        if path is not None:
            log(self.t("stats_backup_saved", path=path))

    def save(self) -> None:
        d, t = self.dialog, self.t
        if self.busy:
            return
        if not self.pending:
            tell(self.win, t("stats_nothing"), error=True)
            return
        plan = se.plan_stat_changes(self.rows, self.pending, d.opts)
        good, blocked = se.sendable(plan), [p for p in plan if p.verdict == se.BLOCK]
        if not good:
            tell(self.win, t("stats_blocked_only", lines=self.lines(blocked)), error=True)
            return
        if se.needs_confirm(plan, d.opts):
            text = t("stats_confirm", n=len(good), name=d.name, lines=self.lines(good))
            if blocked:
                text += t("stats_confirm_blocked", m=len(blocked), lines=self.lines(blocked))
            if not ask(self.win, text, plain(t("stats_save"))):
                return
        self._back_up("edit")

        def done(result: Any) -> None:
            error = str(result) if isinstance(result, Exception) else result.error
            ok = 0 if error else sum(answer == "set" for _name, answer in result.changes)
            self.report(t("achv_error", error=error) if error
                        else t("stats_changed", ok=ok, n=len(good), name=d.name))

        self.run(t("stats_saving"), lambda: se.run_worker(
            d.appid, plan=good, save_wait=int(d.opts["stats_save_wait_seconds"]), dll=d.dll,
            steam_path=d.s.steam_path), done)

    def reset_all(self) -> None:
        d, t = self.dialog, self.t
        too = bool(d.opts["stats_reset_achievements_too"])
        if self.busy or not ask(self.win, t("stats_reset_confirm", name=d.name,
                                            ach=t("stats_reset_confirm_ach") if too else ""),
                                plain(t("stats_reset_all"))):
            return
        self._back_up("reset")

        def done(result: Any) -> None:
            error = str(result) if isinstance(result, Exception) else result.error
            self.report(t("achv_error", error=error) if error
                        else t("stats_reset_done" if result.reset == "ok" else "stats_reset_failed", name=d.name))

        self.run(t("stats_saving"), lambda: se.run_worker(
            d.appid, reset=True, reset_achievements=too, save_wait=int(d.opts["stats_save_wait_seconds"]), dll=d.dll,
            steam_path=d.s.steam_path), done)


class BackupsDialog(ToolDialog):
    """Pick an older state of the stats."""

    def __init__(self, page: StatsPage, backups: list[se.Backup]) -> None:
        super().__init__(page.win, "stats_restore", "stats_backup_pick", 620, 460)
        t, self.page = self.t, page
        self.table = self.list((Column("", lambda b: t(
            "stats_backup_row", when=time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(b.time)) if b.time
            else b.path.stem, count=len(b.values), reason=b.reason)),), lambda b: str(b.path))
        self.table.table.horizontalHeader().hide()
        self.table.set_rows(backups)
        self.table.table.selectRow(0)
        self.table.activated.connect(lambda _b: self.take())
        self.button("stats_restore", self.take, primary=True)
        self.button("stats_open_backups", lambda: show_path(page.dialog.win, se.backup_dir(cfg.DATA_DIR, page.dialog.appid)))

    def take(self) -> None:
        picked = self.table.selected()
        self.accept()
        if picked:
            self.page.take_backup(picked[0])


class AchievementsDialog(ToolDialog):
    def __init__(self, win, appid: int, name: str, dll: str) -> None:
        self.appid, self.name, self.dll = int(appid), name, dll
        self.opts = se.options_from(win.settings)
        super().__init__(win, win.t("achv_title", name=name), width=1160, height=780)
        self.pages = QStackedWidget(self)
        self.tabs = SegmentedWidget(self)
        self.achievements = AchievementsPage(self)
        self.pages.addWidget(self.achievements)
        self.tabs.addItem("ach", plain(self.t("achv_tab_ach")), lambda: self.open_tab(0))
        self.stats: Optional[StatsPage] = None
        if self.opts["stats_editor_enabled"]:
            self.stats = StatsPage(self)
            self.pages.addWidget(self.stats)
            self.tabs.addItem("stats", plain(self.t("achv_tab_stats")), lambda: self.open_tab(1))
        self.tabs.setCurrentItem("ach")
        self.tabs.setVisible(self.stats is not None)
        self.viewLayout.addWidget(self.tabs, 0, Qt.AlignmentFlag.AlignLeading)
        self.viewLayout.addWidget(self.pages, 1)
        self.achievements.load()

    def open_tab(self, i: int) -> None:
        """Stats are read when their tab is opened: Steam shows the game as running for every look."""
        self.pages.setCurrentIndex(i)
        page = self.pages.widget(i)
        if not page.loaded and not page.busy:
            page.load()


def open_achievements(win, appid: int, name: str) -> None:
    dll = win.live.engine._library_file()
    if dll is None:
        tell(win, win.t("dll_missing"), error=True)
        return
    show(AchievementsDialog(win, appid, name, dll))


def ask_own_price(win, appid: int, name: str) -> None:
    """What the person really paid for a game; it beats every price from the store."""
    t, path = win.t, cfg.DATA_DIR / price_target.OWN_FILE_NAME
    own = price_target.load_own(path)
    answer = ask_text(win, t("price_own_title"), t("price_own_prompt", name=name),
                      f"{own[appid]:.2f}" if appid in own else "")
    if answer is None:
        return
    price = price_target.parse_price(answer)
    if price is None:
        own.pop(appid, None)
    else:
        own[appid] = price
    try:
        price_target.save_own(path, own)
    except OSError as exc:
        tell(win, str(exc), error=True)
        return
    text = t("price_own_saved", name=name, price="–" if price is None else f"{price:.2f}")
    win.live.engine.log(text)
    tell(win, text)
    win.live.refresh_targets()
