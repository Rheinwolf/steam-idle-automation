"""The messenger (v2.5.8): chats on the left, the open one on the right. Its keys and letters live in :mod:`chat_desk`.

This page only shows and asks. It holds the desk's lock while it reads, and everything it changes goes through
``desk.do``, which also sends the letters.
"""
from __future__ import annotations

import contextlib
import io
from typing import Any, Callable

from PySide6.QtCore import QEvent, QSize, Qt, QTimer
from PySide6.QtGui import QAction, QFont, QFontMetrics
from PySide6.QtWidgets import QApplication, QHBoxLayout, QListWidgetItem, QStackedWidget, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, ListWidget,
                                MessageBoxBase, PlainTextEdit, PrimaryPushButton, PushButton, RoundMenu, SmoothScrollArea,
                                StrongBodyLabel, SubtitleLabel, TitleLabel, ToolTipFilter, TransparentToolButton)

from ..chat_client import BURN, GROUP, MAX_NAME, MAX_TEXT
from ..chat_sync import YES
from .chat_bubbles import Bubble, View
from .common import ask, guard_wheel, list_text_percent, mnemonic_safe, plain, tell

STEP = 100          # so many messages are on the page at first, and so many more with every press
WHERE = {"off": ("ch_off_pc", "chat"), "library": ("ch_need_library", ""), "key": ("ch_need_key", ""), "busy": ("ch_need_key", "")}


def pure(label):
    """Names and messages of others are never read as HTML."""
    label.setTextFormat(Qt.TextFormat.PlainText)
    return label


def safe_text(t) -> str:
    return "\n\n".join(t(f"ch_safe_{i}") for i in (1, 2, 3, 4, 6, 5))      # 5 has the last word


class SafeDialog(MessageBoxBase):
    """What is protected, and what is not."""

    def __init__(self, win) -> None:
        super().__init__(win)
        self.viewLayout.addWidget(SubtitleLabel(win.t("ch_safe"), self))
        text = pure(BodyLabel(safe_text(win.t), self))
        text.setWordWrap(True)
        text.setMinimumWidth(560)
        self.viewLayout.addWidget(text)
        self.yesButton.setText(win.t("coll_close"))
        self.hideCancelButton()


class NumberDialog(MessageBoxBase):
    """The 60 digits both devices show. ``choice`` = "", "same" or "accept"."""

    def __init__(self, win, name: str, digits: str, new: bool) -> None:
        super().__init__(win)
        t, self.choice = win.t, ""
        self.viewLayout.addWidget(pure(SubtitleLabel(f"{t('ch_number')} · {name}", self)))
        groups = digits.split()
        lines = "\n".join("  ".join(groups[i:i + 4]) for i in range(0, len(groups), 4))
        self.digits = pure(StrongBodyLabel(lines, self))
        font = QFont("Consolas")
        font.setStyleHint(QFont.StyleHint.Monospace)
        font.setPixelSize(22)
        self.digits.setFont(font)
        self.digits.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.digits.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        for text in ([t("ch_key_new", name=name)] if new else []) + [t("ch_number_hint")]:
            label = pure(BodyLabel(text, self))
            label.setWordWrap(True)
            label.setMinimumWidth(420)
            self.viewLayout.addWidget(label)
        self.viewLayout.addWidget(self.digits)
        self.yesButton.setText(t("ch_number_same"))
        self.yesButton.clicked.connect(lambda: setattr(self, "choice", "same"))
        self.cancelButton.setText(t("close_ask_cancel"))
        if new:
            self.take = PushButton(t("ch_key_accept"), self)
            self.take.clicked.connect(self._accept)
            self.viewLayout.addWidget(self.take)

    def _accept(self) -> None:
        self.choice = "accept"
        self.accept()


class SyncAsk(QWidget):
    """Another device wants to have the same settings everywhere: yes or no (:mod:`steam_idle.chat_sync`)."""

    def __init__(self, win, desk: Callable[[], Any], parent=None) -> None:
        super().__init__(parent)
        self.win, self.desk, self.who = win, desk, ""
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.text = pure(BodyLabel("", self))
        self.text.setWordWrap(True)
        row.addWidget(self.text, 1)
        self.yes = PrimaryPushButton(FIF.SYNC, mnemonic_safe(win.t("ch_sync_yes")), self)
        self.yes.clicked.connect(lambda: self._say(True))
        self.no = PushButton(mnemonic_safe(win.t("ch_sync_no")), self)
        self.no.clicked.connect(lambda: self._say(False))
        row.addWidget(self.yes)
        row.addWidget(self.no)
        self.show_()

    def show_(self) -> None:
        desk, name = self.desk(), ""
        if desk.client is not None and not desk.problem():
            with desk.lock:
                self.who = next(iter(desk.client.circle.asking()), "")
                name = desk.client.people[self.who]["name"] if self.who else ""
        self.text.setText(self.win.t("ch_sync_ask", name=name) if name else "")
        self.setVisible(bool(name))

    def _say(self, yes: bool) -> None:
        who = self.who
        self.desk().do(lambda c: c.circle.join(who) if yes else c.circle.refuse(who))
        self.show_()


class MoreAsk(QWidget):
    """This device agreed when only the messenger was shared (v2.9.5): the other settings too? ``always``: also after a no."""

    def __init__(self, win, desk: Callable[[], Any], parent=None, always: bool = False) -> None:
        super().__init__(parent)
        self.desk, self.always = desk, always
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.text = pure(BodyLabel(win.t("ch_sync_more"), self))
        self.text.setWordWrap(True)
        row.addWidget(self.text, 1)
        self.yes = PrimaryPushButton(FIF.SYNC, mnemonic_safe(win.t("ch_sync_more_yes")), self)
        self.yes.clicked.connect(lambda: self._say(True))
        self.no = PushButton(mnemonic_safe(win.t("ch_sync_no")), self)
        self.no.clicked.connect(lambda: self._say(False))
        row.addWidget(self.yes)
        row.addWidget(self.no)
        self.show_()

    def show_(self) -> None:
        desk, shown, waits = self.desk(), False, False
        if desk.client is not None and not desk.problem():
            with desk.lock:
                circle = desk.client.circle
                waits = circle.offers_more
                shown = waits or self.always and circle.on and circle.wide != YES
        self.no.setVisible(waits)
        self.setVisible(shown)

    def _say(self, yes: bool) -> None:
        self.desk().do(lambda c: c.circle.widen(yes))
        self.show_()


class GroupDialog(MessageBoxBase):
    def __init__(self, win, title: str, people: list[tuple[str, str]], name: str = "", inside=(), owner: str = "") -> None:
        super().__init__(win)
        self.viewLayout.addWidget(SubtitleLabel(title, self))
        self.box = LineEdit(self)
        self.box.setText(name)
        self.box.setMaxLength(MAX_NAME)
        self.box.setMinimumWidth(360)
        self.box.setPlaceholderText(win.t("ch_group_name"))
        self.box.setAccessibleName(win.t("ch_group_name"))
        self.box.textChanged.connect(lambda _t: self._check())
        self.viewLayout.addWidget(self.box)
        self.ticks: dict[str, CheckBox] = {}
        for who, text in people:
            tick = self.ticks[who] = CheckBox(mnemonic_safe(text), self)
            tick.setChecked(who in inside or who == owner)
            tick.setEnabled(who != owner)               # without it there is no group
            tick.stateChanged.connect(lambda _v: self._check())
            self.viewLayout.addWidget(tick)
        self.yesButton.setText(win.t("save_button"))
        self.cancelButton.setText(win.t("close_ask_cancel"))
        self._check()
        self.box.setFocus()

    def members(self) -> list[str]:
        return [who for who, tick in self.ticks.items() if tick.isChecked()]

    def _check(self) -> None:
        self.yesButton.setEnabled(bool(self.box.text().strip()) and bool(self.members()))


class ChatPage(QWidget):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.setObjectName("chat")
        self.win, self.t = win, win.t
        self.desk = win.live.engine.chat
        self.chat = ""                  # the open one
        self.limit = STEP
        self.bubbles: dict[str, Bubble] = {}
        self._filling = False
        self._listed: list = []
        self._drafts: dict[str, str] = {}
        self._build()
        win.live.chat.connect(lambda _news: self.refresh())
        QApplication.instance().applicationStateChanged.connect(lambda _s: self._look())
        win.installEventFilter(self)
        self.clock = QTimer(self, interval=1000)
        self.clock.timeout.connect(self._second)
        self.apply_look()
        self.refresh()

    @property
    def s(self):
        return self.win.settings

    def delegates(self) -> tuple:
        return self.list.scrollDelegate, self.area.delegate

    # -- layout ------------------------------------------------------------------------------------
    def _tool(self, icon, key: str, fn) -> TransparentToolButton:
        b = TransparentToolButton(icon, self)
        b.setToolTip(plain(self.t(key)))
        b.setAccessibleName(plain(self.t(key)))
        b.installEventFilter(ToolTipFilter(b))
        b.clicked.connect(lambda _c=False: fn())
        return b

    def _build(self) -> None:
        t, root = self.t, QVBoxLayout(self)
        root.setContentsMargins(28, 20, 28, 16)
        root.setSpacing(10)
        top = QHBoxLayout()
        top.addWidget(TitleLabel(t("ch_title"), self))
        top.addStretch(1)
        self.group_new = PushButton(FIF.PEOPLE, mnemonic_safe(t("ch_group_new")), self)
        self.group_new.clicked.connect(self._new_group)
        safe = PushButton(FIF.CERTIFICATE, mnemonic_safe(t("ch_safe")), self)
        safe.clicked.connect(lambda: SafeDialog(self.win).exec())
        gear = self._tool(FIF.SETTING, "tab_settings", lambda: self.win.open_settings("chat"))
        for b in (self.group_new, safe, gear):
            top.addWidget(b)
        root.addLayout(top)
        self.ask = SyncAsk(self.win, lambda: self.desk, self)
        root.addWidget(self.ask)
        self.more = MoreAsk(self.win, lambda: self.desk, self)
        root.addWidget(self.more)

        self.pages = QStackedWidget(self)
        root.addWidget(self.pages, 1)
        # nothing to show: why, and where to change it
        empty = QWidget(self)
        lay = QVBoxLayout(empty)
        lay.addStretch(1)
        self.why = BodyLabel("", empty)
        self.why.setWordWrap(True)
        self.why.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(self.why)
        self.fix = PrimaryPushButton(FIF.SETTING, mnemonic_safe(plain(t("tab_settings"))), empty)
        self.fix.clicked.connect(lambda: self.win.open_settings(self._where))
        self._where = "chat"
        lay.addWidget(self.fix, 0, Qt.AlignmentFlag.AlignHCenter)
        lay.addStretch(2)
        self.pages.addWidget(empty)

        body = QWidget(self)
        both = QHBoxLayout(body)
        both.setContentsMargins(0, 0, 0, 0)
        both.setSpacing(14)
        self.list = ListWidget(body)
        self.list.setFixedWidth(250)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list.setAccessibleName(t("ch_title"))
        self.list.currentItemChanged.connect(self._picked)
        both.addWidget(self.list)
        self.right = QStackedWidget(body)
        both.addWidget(self.right, 1)
        pick = BodyLabel(t("ch_pick"), body)
        pick.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.right.addWidget(pick)
        self.right.addWidget(self._build_talk())
        self.pages.addWidget(body)

    def _build_talk(self) -> QWidget:
        t, talk = self.t, QWidget(self)
        lay = QVBoxLayout(talk)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(8)
        head = QHBoxLayout()
        names = QVBoxLayout()
        names.setSpacing(0)
        self.name = pure(StrongBodyLabel("", talk))
        self.under = pure(CaptionLabel("", talk))
        self.under.setTextColor("#606060", "#a5a5a5")
        self.under.setWordWrap(True)
        names.addWidget(self.name)
        names.addWidget(self.under)
        head.addLayout(names, 1)
        self.number = PushButton(FIF.FINGERPRINT, mnemonic_safe(t("ch_number")), talk)
        self.number.clicked.connect(lambda: self._number(self.chat))
        self.edit = self._tool(FIF.EDIT, "ch_group_edit", self._edit_group)
        self.drop = self._tool(FIF.DELETE, "ch_delete_chat", self._forget)
        for b in (self.number, self.edit, self.drop):
            head.addWidget(b)
        lay.addLayout(head)

        self.alarm = QWidget(talk)
        row = QHBoxLayout(self.alarm)
        row.setContentsMargins(0, 0, 0, 0)
        self.alarm_text = pure(BodyLabel("", self.alarm))
        self.alarm_text.setWordWrap(True)
        self.alarm_text.setTextColor("#9d5d00", "#fce100")
        row.addWidget(self.alarm_text, 1)
        self.alarm_button = PushButton(FIF.FINGERPRINT, mnemonic_safe(t("ch_number")), self.alarm)
        self.alarm_button.clicked.connect(lambda: self._number(self._suspect))
        self._suspect = ""
        row.addWidget(self.alarm_button)
        lay.addWidget(self.alarm)

        self.area = SmoothScrollArea(talk)
        self.area.setWidgetResizable(True)
        self.area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area.setStyleSheet("QScrollArea{border:none;background:transparent}")
        inner = QWidget(self.area)
        inner.setObjectName("chatInner")
        inner.setStyleSheet("#chatInner{background:transparent}")
        self.flow = QVBoxLayout(inner)
        self.flow.setContentsMargins(0, 0, 10, 0)
        self.flow.setSpacing(2)
        self.earlier = PushButton(mnemonic_safe(t("ch_earlier")), inner)
        self.earlier.clicked.connect(self._more)
        self.flow.addWidget(self.earlier, 0, Qt.AlignmentFlag.AlignHCenter)
        self.silence = BodyLabel(t("ch_no_msgs"), inner)
        self.silence.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.flow.addWidget(self.silence)
        self.flow.addStretch(1)
        self.area.setWidget(inner)
        self.area.viewport().installEventFilter(self)
        self._stick = True              # follow the newest message
        bar = self.area.verticalScrollBar()
        bar.valueChanged.connect(lambda v: setattr(self, "_stick", v >= bar.maximum() - 24))
        bar.rangeChanged.connect(lambda _a, top: bar.setValue(top) if self._stick else None)
        lay.addWidget(self.area, 1)

        self.why_not = pure(CaptionLabel("", talk))
        self.why_not.setWordWrap(True)
        lay.addWidget(self.why_not)
        self.compose = QWidget(talk)
        column = QVBoxLayout(self.compose)
        column.setContentsMargins(0, 0, 0, 0)
        self.box = PlainTextEdit(self.compose)
        self.box.setPlaceholderText(t("ch_input"))
        self.box.setAccessibleName(t("ch_input"))
        self.box.setFixedHeight(76)
        self.box.textChanged.connect(self._typed)
        self.box.installEventFilter(self)
        column.addWidget(self.box)
        row = QHBoxLayout()
        self.secret = CheckBox(mnemonic_safe(t("ch_secret")), self.compose)
        row.addWidget(self.secret)
        row.addSpacing(12)
        row.addWidget(BodyLabel(t("ch_burn"), self.compose))
        self.burn = ComboBox(self.compose)
        self.burn.addItems([t(f"ch_burn_{n}") for n in BURN])
        self.burn.setAccessibleName(t("ch_burn"))
        guard_wheel(self.burn)
        row.addWidget(self.burn)
        row.addStretch(1)
        self.count = CaptionLabel("", self.compose)
        row.addWidget(self.count)
        self.send = PrimaryPushButton(FIF.SEND, mnemonic_safe(t("ch_send")), self.compose)
        self.send.clicked.connect(self._send)
        row.addWidget(self.send)
        column.addLayout(row)
        lay.addWidget(self.compose)
        return talk

    def apply_look(self) -> None:
        self._size = max(10, round(13 * list_text_percent(self.s) / 100))
        font = QFont(self.list.font())
        font.setPixelSize(self._size)
        self.list.setFont(font)
        self._show_talk()

    # -- showing -------------------------------------------------------------------------------------
    def refresh(self) -> None:
        self.ask.show_()
        self.more.show_()
        problem = self.desk.problem()
        if not problem and not self.s.remote_enabled and not self.desk.client.chats:
            text, self._where = "ch_need_remote", "remote"
        elif problem:
            text, self._where = WHERE[problem]
        else:
            with self.desk.lock:
                text, self._where = ("" if self.desk.client.order() else "ch_empty"), "remote"
        self.why.setText(self.t(text) if text else "")
        self.fix.setVisible(bool(self._where))
        self.pages.setCurrentIndex(0 if text else 1)
        self.group_new.setEnabled(not text)
        if text:
            self.desk.watched = ""
            return
        self._show_list()
        self._show_talk()
        self._look()

    def _show_list(self) -> None:
        with self.desk.lock:
            c, rows = self.desk.client, []
            for cid in c.order():
                chat = c.chats.get(cid) or {}
                last = (chat.get("msgs") or [None])[-1]
                line = "" if last is None else self.t("ch_secret") if last["sec"] and not last["open"] else " ".join(last["x"].split())
                if last is not None and last["f"] == c.me:
                    line = f"{self.t('ch_you')}: {line}"
                rows.append((cid, c.title(cid), line[:80], chat.get("unread", 0)))
        if self.chat and all(r[0] != self.chat for r in rows):
            self.chat = ""
        if rows == self._listed:
            self._mark()
            return
        self._listed, self._filling = rows, True
        self.list.clear()
        for cid, name, line, unread in rows:
            item = QListWidgetItem((FIF.PEOPLE if cid.startswith(GROUP) else FIF.PHONE).icon(),
                                   f"{name}{f' ({unread})' if unread else ''}\n{line}")
            item.setData(Qt.ItemDataRole.UserRole, cid)
            font = QFont(self.list.font())
            font.setBold(bool(unread))
            item.setFont(font)
            item.setSizeHint(QSize(0, 2 * QFontMetrics(font).height() + 18))
            self.list.addItem(item)
        self._filling = False
        self._mark()

    def _mark(self) -> None:
        self._filling = True
        self.list.setCurrentRow(next((i for i, r in enumerate(self._listed) if r[0] == self.chat), -1))
        self._filling = False

    def _picked(self, item, _old=None) -> None:
        if not self._filling and item is not None:
            self.open(item.data(Qt.ItemDataRole.UserRole))

    def open(self, cid: str) -> None:
        if cid != self.chat:
            if self.chat:
                self._drafts[self.chat] = self.box.toPlainText()
            self.chat, self.limit, self._stick = cid, STEP, True
            o = self.desk.options()
            self.secret.setChecked(o["chat_secret"])
            self.burn.setCurrentIndex(BURN.index(o["chat_burn"]))
            self.box.setPlainText(self._drafts.pop(cid, ""))
            self._clear()
        self._mark()
        self._show_talk()
        self._look()
        self.box.setFocus()

    def _state(self, c, m: dict) -> str:
        t = self.t
        if m["f"] != c.me:
            return ""
        if not m["to"]:
            return t("ch_failed")
        if c.waiting(m["i"]):
            return t("ch_waiting")
        if not m["read"]:
            return t("ch_sent")
        return t("ch_read") + (f" {len(m['read'])}/{len(m['to'])}" if len(m["to"]) > 1 else "")

    def _show_talk(self) -> None:
        c, cid, t = self.desk.client, self.chat, self.t
        self.right.setCurrentIndex(1 if cid and c is not None else 0)
        if not cid or c is None:
            return
        with self.desk.lock:
            group, chat = cid.startswith(GROUP), c.chats.get(cid) or {}
            person = c.people.get(cid) or {}
            msgs = chat.get("msgs") or []
            more = len(msgs) > self.limit
            views = [View(m["i"], t("ch_covered") if m["sec"] and not m["open"] else m["x"], m["f"] == c.me,
                          c.people.get(m["f"], {}).get("name", "?") if group and m["f"] != c.me else "", m["t"],
                          self._state(c, m), m["sec"] and not m["open"], m["sec"], m["end"]) for m in msgs[-self.limit:]]
            title, reach = c.title(cid), c.others(cid)
            inside = [w for w in chat.get("m", {}) if w != c.me] if group else [cid]
            self._suspect = next((w for w in inside if (c.people.get(w) or {}).get("new")), "")
            suspect = c.people[self._suspect]["name"] if self._suspect else ""
            names = ", ".join(c.people[w]["name"] for w in reach) if group else ""
            owner = group and c.can_change(cid)
        self.name.setText(title)
        self.under.setText(names if group else t("ch_checked" if person.get("checked") else "ch_unchecked"))
        self.number.setVisible(not group and bool(person) and not suspect)
        self.edit.setVisible(group and not chat.get("out", False))
        self.edit.setEnabled(owner)
        self.edit.setToolTip(t("ch_group_edit" if owner else "ch_group_owner"))
        self.drop.setVisible(bool(chat))
        self.alarm.setVisible(bool(suspect))
        self.alarm_text.setText(t("ch_key_new", name=suspect) if suspect else "")
        self.compose.setVisible(bool(reach))
        stop = "" if reach or suspect else t("ch_group_left") if group and chat.get("out") else t("ch_gone")
        if reach and not self.s.remote_enabled:
            stop = t("ch_need_remote")
        self.why_not.setText(stop)
        self.why_not.setVisible(bool(stop))
        self.earlier.setVisible(more)
        self.silence.setVisible(not views)
        self._show_bubbles(views)
        self._typed()

    def _remove(self, bubble: Bubble) -> None:
        self.flow.removeWidget(bubble)
        bubble.hide()
        bubble.deleteLater()

    def _clear(self) -> None:
        for bubble in self.bubbles.values():
            self._remove(bubble)
        self.bubbles = {}

    def _show_bubbles(self, views: list[View]) -> None:
        there = {v.id for v in views}
        for gone in [i for i in self.bubbles if i not in there]:
            self._remove(self.bubbles.pop(gone))
        if [i for i in self.bubbles] != [v.id for v in views[:len(self.bubbles)]]:
            self._clear()               # older ones came in at the top
        room = self.area.viewport().width() - 10
        for v in views:
            bubble = self.bubbles.get(v.id)
            if bubble is None:
                bubble = self.bubbles[v.id] = Bubble(v, self._size, self.area.widget())
                bubble.tapped.connect(self._uncover)
                bubble.menu.connect(self._menu)
                self.flow.insertWidget(self.flow.count() - 1, bubble)
            elif bubble.view != v or bubble.size_px != self._size:
                bubble.show_view(v, self._size)
            bubble.set_room(room)

    def _more(self) -> None:
        self.limit += STEP
        self._stick = False
        self._show_talk()

    def _second(self) -> None:
        for bubble in self.bubbles.values():
            if bubble.view.end:
                bubble.update()

    def _look(self) -> None:
        """What is on the screen counts as read; what is behind another window does not."""
        app = QApplication.instance()
        sees = (bool(self.chat) and self.isVisible() and not self.win.isMinimized()
                and app.applicationState() == Qt.ApplicationState.ApplicationActive and self.desk.client is not None)
        self.desk.watched = self.chat if sees else ""
        if sees:
            with self.desk.lock:
                changed = self.desk.client.read(self.chat)
            if changed:
                self.desk.wake()        # its answer refreshes the page

    # -- doing ----------------------------------------------------------------------------------------
    def _typed(self) -> None:
        size = len(self.box.toPlainText().strip().encode("utf-8", "ignore"))
        self.count.setText(f"{size:,} / {MAX_TEXT:,}" if size > MAX_TEXT * 3 // 4 else "")
        self.send.setEnabled(0 < size <= MAX_TEXT)

    def _send(self) -> None:
        if not self.send.isEnabled() or not self.compose.isVisibleTo(self):
            return
        text, secret, burn, cid = self.box.toPlainText(), self.secret.isChecked(), BURN[self.burn.currentIndex()], self.chat
        self._stick = True
        if self.desk.do(lambda c: c.write(cid, text, secret=secret, burn=burn)) is not None:
            self.box.clear()
        self.refresh()

    def _uncover(self, msg_id: str) -> None:
        self.desk.do(lambda c: c.uncover(self.chat, msg_id))
        self.refresh()

    def _menu(self, msg_id: str, place) -> None:
        bubble, menu = self.bubbles.get(msg_id), RoundMenu(parent=self)
        if bubble is None:
            return
        if not bubble.view.covered:
            copy = QAction(FIF.COPY.icon(), self.t("ch_copy"), menu)
            copy.triggered.connect(lambda: QApplication.clipboard().setText(bubble.view.text))
            menu.addAction(copy)
        drop = QAction(FIF.DELETE.icon(), self.t("ch_delete_msg"), menu)
        drop.triggered.connect(lambda: self._take_back(msg_id))
        menu.addAction(drop)
        menu.exec(place)

    def _take_back(self, msg_id: str) -> None:
        cid = self.chat
        if ask(self.win, self.t("ch_delete_msg_ask"), self.t("ch_delete_msg")):
            self.desk.do(lambda c: c.take_back(cid, msg_id))
            self.refresh()

    def _forget(self) -> None:
        cid = self.chat
        if ask(self.win, self.t("ch_delete_chat_ask"), self.t("ch_delete_chat")):
            self.desk.do(lambda c: c.forget(cid))
            self._drafts.pop(cid, None)
            self._clear()
            self.refresh()

    def _number(self, who: str) -> None:
        with self.desk.lock:
            person = self.desk.client.people.get(who)
            if person is None:
                return
            name, digits, new = person["name"], self.desk.client.number(who), person["new"]
        dialog = NumberDialog(self.win, name, digits, new is not None)
        dialog.exec()
        choice = dialog.choice

        def work(c) -> None:
            if c.people.get(who, {}).get("new") != new or c.number(who) != digits:
                return                  # another key came while the numbers were compared
            if new is not None:
                c.accept(who)
            c.check(who, choice == "same")

        if choice:
            self.desk.do(work)
            self.refresh()

    def _friends(self) -> list[tuple[str, str]]:
        with self.desk.lock:
            c = self.desk.client
            return sorted(((w, p["name"]) for w, p in c.people.items() if c.can_write(w)), key=lambda x: x[1].casefold())

    def _new_group(self) -> None:
        dialog = GroupDialog(self.win, self.t("ch_group_new"), self._friends())
        if dialog.exec():
            cid = self.desk.do(lambda c: c.make_group(dialog.box.text(), dialog.members()))
            self.refresh()
            if cid:
                self.open(cid)

    def _edit_group(self) -> None:
        cid = self.chat
        with self.desk.lock:
            c = self.desk.client
            name, inside, owner = c.title(cid), set(c.others(cid)), c.chats[cid]["owner"]
        dialog = GroupDialog(self.win, self.t("ch_group_edit"), self._friends(), name, inside, owner)
        if dialog.exec():
            name, who = dialog.box.text(), dialog.members()
            self.desk.do(lambda c: c.change_group(cid, name, who))
            if owner != c.me:
                tell(self.win, self.t("ch_sync_sent", name=c.title(owner)))
            self.refresh()

    # -- events ------------------------------------------------------------------------------------------
    def eventFilter(self, obj, e) -> bool:  # noqa: N802
        kind = e.type()
        if obj is self.box and kind == QEvent.Type.KeyPress and e.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            shift = bool(e.modifiers() & Qt.KeyboardModifier.ShiftModifier)
            ctrl = bool(e.modifiers() & Qt.KeyboardModifier.ControlModifier)
            if ctrl or self.s.chat_enter and not shift:
                self._send()
                return True
        elif kind == QEvent.Type.Resize and obj is self.area.viewport():
            for bubble in self.bubbles.values():
                bubble.set_room(self.area.viewport().width() - 10)
        elif obj is self.win and kind == QEvent.Type.WindowStateChange:
            QTimer.singleShot(0, self._look)
        return False

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.clock.start()
        self.refresh()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.clock.stop()
        self.desk.watched = ""
