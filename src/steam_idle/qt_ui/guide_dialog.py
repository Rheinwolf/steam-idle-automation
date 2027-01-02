"""The setup assistant (v2.9.1): the most important settings one after the other, plainly on top of the window.

One question per step. Everything counts at once, exactly as in the settings, and uses the same controls where there
are some; "Next" without a click changes nothing. "Skip", Esc and the last button only close it. What the answers
mean stands in :mod:`steam_idle.setup_guide`, what is left to do afterwards comes from :mod:`setup_rest`.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any, Callable, Optional

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtWidgets import (QAbstractButton, QApplication, QButtonGroup, QFileDialog, QGridLayout, QHBoxLayout,
                               QLineEdit, QStackedWidget, QVBoxLayout, QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, FluentIcon as FIF, HyperlinkButton, LineEdit, MessageBoxBase,
                                PasswordLineEdit, ProgressBar, PushButton, ScrollArea, StrongBodyLabel,
                                SubtitleLabel)

from .. import account_switch, autostart, cache_manager, plans, setup_guide as sg, window_choice
from ..i18n import LANGUAGE_NAMES, Translator, language_files, right_to_left
from ..library import find_steam_folder
from . import designs, plan_fields, settings_fields as sf
from .common import Radio, keep_ltr, mnemonic_safe, plain, tell
from .part_ai import ConnectDialog
from .part_pair import PairPart
from .part_relay import RelayPart
from .risk_dialog import open_risk
from .settings_page import Row
from .setup_rest import SetupRest
from .tool_dialogs import show

KEY_PAGE = "https://steamcommunity.com/dev/apikey"
STEPS = ("start", "account", "goal", "look", "phone", sg.AI, sg.PICTURES, sg.PROGRAM, "end")
WIDTH, HEIGHT = 720, 640


def place(t: Translator) -> str:
    """Where the assistant is found again."""
    return plain(t("set_general"))


def _field(key: str) -> sf.Field:
    return next(i for g in sf.GROUPS for _s, i in g.items() if isinstance(i, sf.Field) and i.key == key)


class GuideDialog(MessageBoxBase):
    """It is also the ``page`` of the blocks it borrows from the settings: they only want ``win``, ``t`` and ``sync``."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        self.t = Translator(win.settings.language)
        self.started_in = win.t.language        # the window itself speaks this language until the restart
        self.step = 0
        self.closed = False
        self.accounts = account_switch.read_accounts(find_steam_folder(win.settings.steam_path))
        self.widget.setFixedSize(min(WIDTH, win.width() - 40), min(HEIGHT, win.height() - 40))
        self.viewLayout.setContentsMargins(28, 20, 28, 12)
        self.viewLayout.setSpacing(8)
        self.count = CaptionLabel("", self)
        self.count.setTextColor("#606060", "#a5a5a5")
        self.bar = ProgressBar(self)
        self.bar.setRange(0, len(STEPS) - 1)
        self.title, self.text = SubtitleLabel("", self), BodyLabel("", self)
        for label in (self.title, self.text):
            label.setWordWrap(True)
        self.stack = QStackedWidget(self)
        for w in (self.count, self.bar, self.title, self.text):
            self.viewLayout.addWidget(w)
        self.viewLayout.addWidget(self.stack, 1)

        self.back = PushButton(self.buttonGroup)
        self.back.clicked.connect(lambda _c=False: self.go(self.step - 1))
        self.buttonLayout.removeWidget(self.yesButton)
        self.buttonLayout.removeWidget(self.cancelButton)
        self.buttonLayout.addWidget(self.cancelButton)
        self.buttonLayout.addStretch(1)
        self.buttonLayout.addWidget(self.back)
        self.buttonLayout.addWidget(self.yesButton)
        for b in (self.cancelButton, self.back, self.yesButton):
            b.setMinimumWidth(130)
            b.setAutoDefault(False)     # Enter belongs to the field somebody types in, see keyPressEvent
            b.setDefault(False)
        self.pages: dict[str, QWidget] = {}
        self.finished.connect(self._finished)
        win.live.languages.connect(self._language_here)
        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.tick)
        self.timer.start()
        self._speak()

    @property
    def s(self) -> Any:
        return self.win.settings

    # -- steps ---------------------------------------------------------------------------------
    @property
    def name(self) -> str:
        return STEPS[self.step]

    def _speak(self) -> None:
        """Everything in the chosen language: the steps are simply made again."""
        t = self.t = Translator(self.s.language)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft if right_to_left(t.language) else Qt.LayoutDirection.LeftToRight)
        for page in self.pages.values():
            self.stack.removeWidget(page)
            page.hide()
            page.deleteLater()
        self.pages = {}
        self.cancelButton.setText(mnemonic_safe(t("sg_skip")))
        self.back.setText(mnemonic_safe(t("sg_back")))
        self.go(self.step)

    def _language_here(self, code: str, reason: str) -> None:
        """The language that was picked first had to be fetched."""
        if not self.closed and code == self.s.language and not reason:
            self._speak()

    def go(self, step: int) -> None:
        self.step = max(0, min(step, len(STEPS) - 1))
        name, t, last = self.name, self.t, self.step == len(STEPS) - 1
        if name == "end" and name in self.pages:        # it tells what was chosen, so it is always a new one
            old = self.pages.pop(name)
            self.stack.removeWidget(old)
            old.deleteLater()
        if name not in self.pages:
            self.pages[name] = self._make(name)
            self.stack.addWidget(self.pages[name])
        self.stack.setCurrentWidget(self.pages[name])
        title, text = self._words(name)
        self.title.setText(title)
        self.text.setText(text)
        self.text.setVisible(bool(text))
        self.count.setText(t("sg_step", n=self.step + 1, all=len(STEPS)))
        self.bar.setValue(self.step)
        self.back.setVisible(self.step > 0)
        self.cancelButton.setVisible(not last)
        self.yesButton.setText(mnemonic_safe(t("sg_start" if last else "sg_next")))
        self.sync()

    def _words(self, name: str) -> tuple[str, str]:
        t = self.t
        if name == "account":
            return t("sg_account"), t("sg_account_pick" if self.accounts else "sg_account_none")
        return {"start": (t("sg_title"), t("sg_text")), "goal": (t("sg_goal"), t("sg_goal_text")),
                "look": (t("sg_look"), t("sg_look_text")), "phone": (t("sg_phone"), ""),
                sg.AI: (t("sg_ai"), t("sg_ai_text")), "end": (t("sg_end"), t("sg_end_text"))}.get(
                    name, (t("sg_" + name), ""))

    def validate(self) -> bool:
        """The right button: one step on. Only the last one closes the assistant."""
        if self.name == "account" and not self._take_account():
            return False
        if self.step == len(STEPS) - 1:
            return True
        self.go(self.step + 1)
        return False

    def keyPressEvent(self, e) -> None:  # noqa: N802
        if e.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            now = self.focusWidget()
            if isinstance(now, QAbstractButton):
                now.click()
            elif isinstance(now, QLineEdit) and self.name == "account":
                self.yesButton.click()
            return
        super().keyPressEvent(e)

    # -- one page per step -----------------------------------------------------------------------
    def _make(self, name: str) -> QWidget:
        area = ScrollArea(self.stack)
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        body = QWidget()
        area.setWidget(body)
        area.enableTransparentBackground()
        lay = QVBoxLayout(body)
        lay.setContentsMargins(0, 8, 14, 8)
        lay.setSpacing(6)
        self.syncs: dict[str, list[Callable[[], None]]] = getattr(self, "syncs", {})
        self.syncs[name] = []
        make = getattr(self, "_make_" + name, None)
        if make is not None:
            make(body, lay)
        else:
            self._make_question(name, body, lay)
        lay.addStretch(1)
        return area

    def _row(self, name: str, key: "str | sf.Field", body: QWidget, lay: QVBoxLayout) -> Row:
        row = Row(self, _field(key) if isinstance(key, str) else key, body)
        keep_ltr(row.control)
        self.syncs[name].append(row.sync)
        lay.addWidget(row)
        return row

    @staticmethod
    def _note(text: str, body: QWidget, indent: int = 0) -> CaptionLabel:
        label = CaptionLabel(text, body)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        label.setContentsMargins(indent, 0, 0, 6 if indent else 0)
        return label

    def _make_start(self, body: QWidget, lay: QVBoxLayout) -> None:
        self._row("start", "language", body, lay)
        if self.s.language in LANGUAGE_NAMES and not language_files.available(self.s.language):
            lay.addWidget(self._note(self.t("lang_fetching", name=LANGUAGE_NAMES[self.s.language]), body))
        elif self.t.language != self.started_in:
            lay.addWidget(self._note(self.t("sg_restarts"), body))
        lay.addSpacing(10)
        lay.addWidget(self._note(self.t("sg_where_again", place=place(self.t)), body))

    def _make_account(self, body: QWidget, lay: QVBoxLayout) -> None:
        t, s = self.t, self.s
        self.account_group = QButtonGroup(body)
        known = [a.steam_id for a in self.accounts]
        for i, account in enumerate(self.accounts):
            b = Radio(account.name, body)      # the public name, never the one of the login
            b.setChecked(account.steam_id == s.steam_id if s.steam_id in known else not s.steam_id and i == 0)
            self.account_group.addButton(b, i)
            lay.addWidget(b)
        self.id_edit = LineEdit(body)
        self.id_edit.setPlaceholderText("7656119…")
        self.id_edit.setAccessibleName("SteamID64")
        self.id_edit.setMaxLength(17)
        self.id_edit.setText(s.steam_id)
        self.id_edit.setVisible(not self.accounts or bool(s.steam_id) and s.steam_id not in known)
        self.account_group.idClicked.connect(lambda _i: self.id_edit.hide())
        lay.addWidget(self.id_edit)
        lay.addSpacing(14)
        lay.addWidget(StrongBodyLabel(t("sg_key"), body))
        lay.addWidget(self._note(t("sg_key_text"), body))
        self.key_edit = PasswordLineEdit(body)
        self.key_edit.setText(s.api_key)
        self.key_edit.setAccessibleName(t("sg_key"))
        get = PushButton(FIF.LINK, mnemonic_safe(t("sg_key_get")), body)
        get.setAutoDefault(False)
        get.clicked.connect(lambda _c=False: webbrowser.open(KEY_PAGE))
        line = QHBoxLayout()
        line.addWidget(self.key_edit, 1)
        line.addWidget(get)
        lay.addLayout(line)

    def _take_account(self) -> bool:
        """"Next" takes the account over. Nothing is saved that cannot be right."""
        t, i = self.t, self.account_group.checkedId()
        steam_id = self.accounts[i].steam_id if i >= 0 else self.id_edit.text().strip()
        key = self.key_edit.text().strip()
        bad_id = bool(steam_id) and not account_switch.valid_steam_id(steam_id)
        bad_key = len(key) not in (0, 32)
        self.id_edit.setError(bad_id)
        self.key_edit.setError(bad_key)
        if bad_id or bad_key:
            tell(self.win, t("sg_id_bad" if bad_id else "sg_key_bad"), error=True)
            return False
        for name, value in (("steam_id", steam_id), ("api_key", key)):
            if value != getattr(self.s, name):
                self.win.set_option(name, value)
        return True

    def _make_goal(self, body: QWidget, lay: QVBoxLayout) -> None:
        for block in plan_fields.blocks(self.t, self.s)[:1]:        # how many hours; everything else is on the Playtime page
            for f in block.basic:
                if isinstance(f, sf.Field) and f.key.endswith(".hours"):
                    self._row("goal", f, body, lay)
        self._row("goal", "max_parallel", body, lay)

    def _make_look(self, body: QWidget, lay: QVBoxLayout) -> None:
        from .window import DesignTile
        grid = QGridLayout()
        grid.setSpacing(8)
        shown = [d for d in designs.DESIGNS if d.key != "custom"]
        for i, design in enumerate(shown):
            tile = DesignTile(design, design.name, self.win, body)
            tile.clicked.connect(self._design)
            self.syncs["look"].append(tile.update)
            grid.addWidget(tile, i // 4, i % 4)
        grid.setColumnStretch(4, 1)
        lay.addLayout(grid)

    def _design(self, key: str) -> None:
        self.win.set_design(key)
        self.sync()

    def _make_phone(self, body: QWidget, lay: QVBoxLayout) -> None:
        self._row("phone", "remote_enabled", body, lay)
        self.relay, self.pair = RelayPart(self, body), PairPart(self, body)
        lay.addWidget(self.relay)
        lay.addWidget(self.pair)

        def sync() -> None:
            on = bool(self.s.remote_enabled)
            for part in (self.relay, self.pair):
                part.setVisible(on)
                if on:
                    part.sync()
        self.syncs["phone"].append(sync)

    def _make_question(self, name: str, body: QWidget, lay: QVBoxLayout) -> None:
        t, group = self.t, QButtonGroup(body)
        for i, answer in enumerate(sg.QUESTIONS[name]):
            title = t("close_action_ask") if answer == "ask" else t(f"sg_{name}_{answer}")
            if sg.RECOMMENDED[name] == answer:
                title += f"  ({t('sg_recommended')})"
            b = Radio(title, body)
            group.addButton(b, i)
            lay.addWidget(b)
            if answer == "ask":
                lay.addSpacing(8)
            else:
                a, z = sg.STORE_HOURS
                lay.addWidget(self._note(f"+ {t(f'sg_{name}_{answer}_pro')}\n− {t(f'sg_{name}_{answer}_con', a=a, b=z)}",
                                         body, 28))
        group.idClicked.connect(lambda i: self.answer(name, sg.QUESTIONS[name][i]))

        def sync() -> None:
            group.button(sg.QUESTIONS[name].index(sg.read(self.s)[name])).setChecked(True)
        self.syncs[name].append(sync)
        if name == sg.AI:
            connect = PushButton(FIF.ROBOT, mnemonic_safe(t("ai_wiz_title")), body)
            connect.setAutoDefault(False)
            connect.clicked.connect(lambda _c=False: show(ConnectDialog(self.win)))
            lay.addWidget(connect, 0, Qt.AlignmentFlag.AlignLeft)
            self.syncs[name].append(lambda: connect.setVisible(bool(self.s.ai_enabled)))
        elif name == sg.PICTURES:
            self._make_folder(body, lay)

    def _make_folder(self, body: QWidget, lay: QVBoxLayout) -> None:
        t = self.t
        lay.addSpacing(6)
        lay.addWidget(StrongBodyLabel(t("sg_where"), body))
        where, said = BodyLabel("", body), self._note("", body)
        where.setWordWrap(True)
        standard = PushButton(mnemonic_safe(t("sg_standard")), body)
        pick = PushButton(FIF.FOLDER, mnemonic_safe(t("sg_pick")), body)
        standard.clicked.connect(lambda _c=False: self._folder("", ""))
        pick.clicked.connect(lambda _c=False: self._pick())
        line = QHBoxLayout()
        for b in (pick, standard):
            b.setAutoDefault(False)
            line.addWidget(b)
        line.addStretch(1)
        for w in (where, said):
            lay.addWidget(w)
        lay.addLayout(line)
        self.folder_said = ""

        def sync() -> None:
            folder, answer = sg.folder_now(self.s), sg.read(self.s)[sg.PICTURES]
            need = sg.need_bytes(answer, self.s.spic_size)
            where.setText((folder or t("sg_standard")) +
                          (f"  ·  {t('sg_about', size=cache_manager.describe_bytes(need))}" if need else ""))
            text = self.folder_said or (t("sg_moves") if sg.MOVE_CACHE in self.s.setup_todo else "")
            said.setText(text)
            said.setVisible(bool(text))
            standard.setEnabled(bool(folder))
        self.syncs[sg.PICTURES].append(sync)

    def _pick(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self, self.t("sg_where"), sg.folder_now(self.s))
        if chosen:
            found = sg.look_at(chosen, sg.need_bytes(sg.read(self.s)[sg.PICTURES], self.s.spic_size))
            self._folder(None if found.problem else found.folder,
                         self.t("sg_" + found.problem) if found.problem else self.t("sg_cloud") if found.cloud else "")

    def _folder(self, folder: Optional[str], said: str) -> None:
        self.folder_said = said
        if folder is not None:
            for key, value in sg.folder_changes(folder, self.s).items():
                self.win.set_option(key, value)
        self.sync()

    def _make_end(self, body: QWidget, lay: QVBoxLayout) -> None:
        t, s, now = self.t, self.s, sg.read(self.s)
        name = next((a.name for a in self.accounts if a.steam_id == s.steam_id), s.steam_id) or "–"
        phone = "sg_ai_off" if not s.remote_enabled else "rl_reach_road" if s.remote_relay else "rl_reach_home"

        def said(question: str) -> str:
            return t("close_action_ask") if now[question] == "ask" else t(f"sg_{question}_{now[question]}")
        for step, what, value in (("start", t("language"), sf.value_text(t, _field("language"), s.language)),
                                  ("account", t("sg_account"), name),
                                  ("look", t("qt_design"), designs.get(s).name or t("qt_design_custom")),
                                  ("phone", t("sg_n_phone"), t(phone)), (sg.AI, t("sg_n_ai"), said(sg.AI)),
                                  (sg.PICTURES, t("sg_n_pictures"), said(sg.PICTURES)),
                                  (sg.PROGRAM, t("sg_n_program"), said(sg.PROGRAM))):
            b = HyperlinkButton(body)
            b.setText(mnemonic_safe(f"{plain(what).rstrip(':')}: {value if step == 'account' else plain(value)}"))  # a name keeps its emojis, and without one stands "–"
            b.setAutoDefault(False)
            b.clicked.connect(lambda _c=False, i=STEPS.index(step): self.go(i))
            lay.addWidget(b, 0, Qt.AlignmentFlag.AlignLeft)
        lay.addSpacing(8)
        todo = sg.clean_todo(s.setup_todo)
        if todo:
            lay.addWidget(StrongBodyLabel(t("sg_then"), body))
            for x in todo:
                lay.addWidget(BodyLabel("• " + t("sg_todo_" + x), body))
        lines = [t("sg_go", start=plain(t("tray_start_playtime"))), t("sg_where_again", place=place(t))]
        if self.t.language != self.started_in:
            lines.insert(0, t("sg_restarts"))
        for text in lines:
            lay.addWidget(self._note(text, body))

    # -- answers ---------------------------------------------------------------------------------
    def answer(self, question: str, answer: str) -> None:
        for key, value in sg.changes(question, answer, self.s).items():
            if key == "autostart":
                try:
                    autostart.set_enabled(value)
                except OSError as exc:
                    tell(self.win, self.t("autostart_failed", error=str(exc)), error=True)
                    continue
            if key == "ai_control" and value:
                self.win.settings_page.change(key, value)       # it asks once more, as in the settings
            elif value != getattr(self.s, key):
                self.win.set_option(key, value)
        self.sync()

    def shown(self) -> Any:
        """What a :class:`Row` shows: here every change counts at once, only the settings page has a Save button."""
        return self.s

    def change(self, key: str, value: Any) -> None:
        """A row from the settings was used."""
        if key == "language":
            self.win.set_option(key, value)
            QTimer.singleShot(0, self._speak)           # the box that said so goes with the old page
            return
        if plans.is_draft(key):
            for name, new in plans.drafted(self.s, {key: value}).items():
                self.win.set_option(name, new)
            self.win.overview.sync_playlists()
        else:
            self.win.settings_page.change(key, value)
        self.sync()

    def complain(self, name: str) -> None:
        tell(self.win, self.t("invalid", fields=name), error=True)

    def sync(self) -> None:
        for fn in self.syncs.get(self.name, ()):
            fn()

    def tick(self) -> None:
        if self.name == "phone" and self.s.remote_enabled and not self.closed:
            self.relay.tick()
            self.pair.tick()

    # -- the end -----------------------------------------------------------------------------------
    def _finished(self, code: int) -> None:
        win, t = self.win, self.t
        self.closed = True
        self.timer.stop()
        win.set_option("setup_seen", sg.EDITION)
        win.flush()
        if win.pages.made("settings") is not None:
            win.settings_page.sync()
        win.guide = None
        self.deleteLater()
        if t.language != self.started_in:       # what is left to do comes after the restart
            win.updates.restart(window_choice.restart_command())
            return
        if not code:
            tell(win, t("sg_where_again", place=place(t)), title=t("sg_title"))
        QTimer.singleShot(300, win.guide_rest.show)


def _rest(win) -> SetupRest:
    if getattr(win, "guide_rest", None) is None:
        win.guide_rest, win.guide = SetupRest(win), None
    return win.guide_rest


def open_guide(win) -> GuideDialog:
    """The assistant on top of the window; a second call only finds the open one."""
    rest = _rest(win)
    if win.guide is None:
        rest.put_away()
        win.guide = GuideDialog(win)
        show(win.guide)
    return win.guide


class _Waiting(QObject):
    """Opens one of ``steps`` after the other, as soon as nothing else stands in the way, e.g. a question of the start.

    The assistant gives up after a while. The notice about Steam's rules does not: with the autostart the window
    may stay next to the clock for hours, and it is there when somebody opens it."""

    def __init__(self, win, steps: tuple[Callable[[Any], Any], ...]) -> None:
        super().__init__(win)
        self.win, self.steps, self.left = win, list(steps), 60
        self.busy = False       # the dialogs lie inside the window, so Qt does not know them as modal windows
        self.timer = QTimer(self, interval=700)
        self.timer.timeout.connect(self.look)
        self.timer.start()

    def look(self) -> None:
        win = self.win
        if self.busy:
            return
        if win.isVisible() and not win.isMinimized() and QApplication.activeModalWidget() is None:
            dialog, self.left = self.steps.pop(0)(win), 60
            if self.steps:
                self.busy = True
                dialog.finished.connect(self.go_on)
        elif self.steps[0] is not open_risk:
            self.left -= 1
        if not self.steps or self.left <= 0:
            self.timer.stop()
            self.deleteLater()

    def go_on(self, _code: int = 0) -> None:
        self.busy = False


def begin(win, argv: list[str]) -> None:
    """At every start: the notice about Steam's rules until it is confirmed, then the assistant for new users, or the points it left behind."""
    rest = _rest(win)
    quiet = autostart.started_by_autostart(argv) or "--after-update" in argv
    guide = not quiet and sg.wanted(win.settings)
    steps = (*((open_risk,) if sg.risk_wanted(win.settings) else ()), *((open_guide,) if guide else ()))
    if steps:
        _Waiting(win, steps)
    if not guide and not autostart.started_by_autostart(argv):
        QTimer.singleShot(1500, rest.show)
