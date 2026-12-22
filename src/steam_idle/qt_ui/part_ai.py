"""Settings block "AI assistants": connect Claude and other AI apps, and say what they may use."""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path
from typing import Any

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QGridLayout, QHBoxLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, MessageBoxBase, PlainTextEdit,
                                PrimaryPushButton, PushButton, StrongBodyLabel, SubtitleLabel)

from .. import ai_server, config as cfg, mcp_core, mcp_setup
from ..ai_steps import steps
from .common import IntBox, ask, in_background, mnemonic_safe, open_path, plain, tell
from .part_base import Part
from .side_panel import CheckLine
from .tool_dialogs import ToolDialog, show


class ConnectDialog(ToolDialog):
    """Three lamps that turn green on their own while the person follows them."""

    def __init__(self, win) -> None:
        super().__init__(win, "ai_wiz_title", "ai_wiz_intro", 720, 620)
        t = self.t
        self.test: Any = None                   # answer of the self test
        self.opened = self.cleaned = False
        self.lamps: list[tuple[BodyLabel, BodyLabel]] = []
        self._lamp()
        self._lamp()
        self._buttons(("ai_wiz_open", self.hand_over, FIF.ROBOT), ("ai_wiz_folder", self.show_file, FIF.FOLDER))
        self.by_hand = self._text("")
        self._lamp()
        self.old = self._text("")
        self._text(f"{t('ai_wiz_ask')} „{t('ai_wiz_question')}“")
        self._buttons(("ai_copy", lambda: self.copy(t("ai_wiz_question")), FIF.COPY))
        self.viewLayout.addWidget(StrongBodyLabel(t("ai_wiz_plugin_title"), self))
        self._text(t("ai_wiz_plugin", repo=mcp_setup.MARKETPLACE, cmd=mcp_setup.PLUGIN_COMMAND))
        self._buttons(("ai_wiz_copy_repo", lambda: self.copy(mcp_setup.MARKETPLACE, link=True), FIF.COPY),
                      ("ai_wiz_copy_cmd", lambda: self.copy(mcp_setup.PLUGIN_COMMAND, link=True), FIF.COPY))
        self.viewLayout.addWidget(self.status)
        self.viewLayout.addStretch(1)
        port, key = int(self.s.ai_port), self.s.ai_key
        in_background(win, lambda: ai_server.self_test(port, key), self._tested)
        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.refresh)
        self.timer.start()
        self.refresh()

    # -- building blocks -------------------------------------------------------------------------
    def _lamp(self) -> None:
        dot, text = BodyLabel("●", self), BodyLabel("…", self)
        text.setWordWrap(True)
        line = QHBoxLayout()
        line.setSpacing(10)
        line.addWidget(dot, 0, Qt.AlignmentFlag.AlignTop)
        line.addWidget(text, 1)
        self.viewLayout.addLayout(line)
        self.lamps.append((dot, text))

    def _text(self, text: str) -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        label.setVisible(bool(text))
        self.viewLayout.addWidget(label)
        return label

    def _buttons(self, *buttons) -> None:
        made = []
        for i, (key, fn, icon) in enumerate(buttons):
            kind = PrimaryPushButton if key == "ai_wiz_open" else PushButton
            btn = kind(icon, mnemonic_safe(plain(self.t(key))), self)
            btn.clicked.connect(lambda _c=False, fn=fn: fn())
            made.append(btn)
        self.row(*made)

    # -- what happens ----------------------------------------------------------------------------
    def _tested(self, result: Any) -> None:
        if not self.closed:
            self.test = (False, str(result)) if isinstance(result, Exception) else result
            self.refresh()

    def refresh(self) -> None:
        server = self.win.live.engine._ai
        clock = lambda stamp: time.strftime("%H:%M:%S", time.localtime(stamp))  # noqa: E731
        for (dot, text), (color, words) in zip(self.lamps, steps(self.t, self.test, server, self.opened, clock)):
            dot.setTextColor(color, color)
            if text.text() != words:
                text.setText(words)
        if server is not None and server.bridge_seen > 0 and not self.cleaned:
            self.cleaned = True
            with contextlib.suppress(OSError):
                if mcp_setup.remove_direct_entry():
                    Part.say(self.old, "ℹ " + self.t("ai_wiz_cleaned"))

    def prepare(self) -> Path | None:
        """Write the extension and the file in which it finds port and key."""
        try:
            file = Path(mcp_setup.export_extension())
        except (mcp_setup.SetupError, OSError, ValueError) as exc:
            Part.say(self.by_hand, self.t("ai_wiz_failed", error=exc))
            return None
        self.win.set_option("ai_plugin_link", True)
        Part.say(self.by_hand, self.t("ai_wiz_by_hand", file=file))
        return file

    def hand_over(self) -> None:
        file = self.prepare()
        if file is not None:
            self._open(file)
            self.opened = True
            self.win.live.engine.log(self.t("ai_log_opened", file=file))
            self.refresh()

    def show_file(self) -> None:
        file = self.prepare()
        if file is not None:
            self._open(file.parent)

    def _open(self, target: Path) -> None:
        with contextlib.suppress(OSError):      # no program for it: the text below says how to go on by hand
            open_path(target)

    def copy(self, text: str, link: bool = False) -> None:
        if link:
            self.prepare()
        QApplication.clipboard().setText(text)
        self.status.setText(self.t("ai_copied"))


class AiAppsDialog(MessageBoxBase):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        t = win.t
        self.viewLayout.addWidget(SubtitleLabel(plain(t("ai_other_apps")), self))
        intro = CaptionLabel(t("ai_setup_intro"), self)
        intro.setWordWrap(True)
        self.viewLayout.addWidget(intro)
        self.app = ComboBox(self)
        self.app.addItems([mcp_setup.CLIENT_NAMES[c] for c in mcp_setup.CLIENTS])
        self.viewLayout.addWidget(self.app)
        self.place, self.hint = CaptionLabel("", self), CaptionLabel("", self)
        self.text = PlainTextEdit(self)
        self.text.setReadOnly(True)
        self.text.setLineWrapMode(PlainTextEdit.LineWrapMode.NoWrap)
        self.text.setStyleSheet(self.text.styleSheet() + "\nPlainTextEdit{font-family:Consolas,monospace}")
        self.text.setMinimumSize(620, 240)
        for w in (self.place, self.text, self.hint):
            self.viewLayout.addWidget(w)
        self.place.setWordWrap(True)
        self.hint.setWordWrap(True)
        self.yesButton.setText(plain(t("ai_copy")))
        self.cancelButton.setText(plain(t("coll_close")))
        self.app.currentIndexChanged.connect(self._show)
        self._show(0)

    def _show(self, i: int) -> None:
        client = mcp_setup.CLIENTS[max(0, i)]
        s = self.win.settings
        self.text.setPlainText(mcp_setup.snippet(client, *mcp_setup.stdio_command(),
                                                 ai_server.endpoint_url(s.ai_port), s.ai_key))
        self.place.setText(mcp_setup.CLIENT_PLACES[client])
        kind = {"http": "http", "claude_code": "cli"}.get(client, "file")
        self.hint.setText(self.t("ai_setup_hint_" + kind))


class Ai(Part):
    def build(self) -> None:
        t = self.t
        self.state = self.note()
        self.body = QWidget(self)
        outer, self.lay = self.lay, QVBoxLayout(self.body)   # row() and note() below fill the body
        self.lay.setContentsMargins(0, 0, 0, 0)
        self.lay.setSpacing(8)
        self.row(self.button("ai_wiz_title", self._connect, FIF.ROBOT, primary=True),
                 self.button("ai_other_apps", self._others, FIF.APPLICATION))
        self.note(t("ai_connect_hint"))
        self.address = BodyLabel("", self)
        self.address.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.row(self.address, self.button("ai_copy", lambda: self.copy(ai_server.endpoint_url(self.s.ai_port)),
                                           FIF.COPY), title=plain(t("ai_address")))
        self.key = BodyLabel("", self)
        self.eye = self.button("ai_show", self._eye, FIF.VIEW)
        self.row(self.key, self.eye, self.button("ai_copy", lambda: self.copy(self.s.ai_key), FIF.COPY),
                 self.button("ai_new_key", self._new_key, FIF.SYNC), title=plain(t("ai_key")))
        self.client = self.note()
        self.lay = outer
        self.lay.addWidget(self.body)
        self.visible_key = False

    def tick(self) -> None:
        s, t, server = self.s, self.t, self.win.live.engine._ai
        running = bool(server and server.running)
        self.body.setVisible(bool(s.ai_enabled and running))
        mode = t("ai_mode_control" if s.ai_control else "ai_mode_read")
        self.say(self.state, "" if not s.ai_enabled else f"{t('ai_active')} · {mode}" if running else t("remote_off"))
        self.address.setText(ai_server.endpoint_url(s.ai_port))
        self.key.setText(s.ai_key if self.visible_key else ai_server.mask_key(s.ai_key))
        self.eye.setText(plain(t("ai_hide" if self.visible_key else "ai_show")))
        if server is not None and server.last_client:
            when = time.strftime("%H:%M", time.localtime(server.last_seen)) if server.last_seen else "–"
            self.say(self.client, t("ai_last_client", client=server.last_client, time=when))
        else:
            self.say(self.client, t("ai_no_client"))

    sync = tick

    def _eye(self) -> None:
        self.visible_key = not self.visible_key
        self.tick()

    def _new_key(self) -> None:
        if ask(self.win, self.t("ai_new_key_confirm")):
            self.win.set_option("ai_key", ai_server.generate_key())

    def _connect(self) -> None:
        show(ConnectDialog(self.win))

    def _others(self) -> None:
        dialog = AiAppsDialog(self.win)
        if dialog.exec():
            self.copy(dialog.text.toPlainText().strip())


class AiRules(Part):
    """What an AI may use, limits, the file for Claude's extension, test, and the old way to connect."""

    def build(self) -> None:
        t = self.t
        self.lay.addWidget(BodyLabel(t("ai_tools_title"), self))
        self.note(t("ai_tools_hint"))
        grid = QGridLayout()
        grid.setHorizontalSpacing(18)
        grid.setVerticalSpacing(2)
        self.tools: dict[str, CheckLine] = {}
        for i, name in enumerate(mcp_core.tool_names()):
            line = self.tools[name] = CheckLine(("🎮 " if name in mcp_core.CONTROL_TOOLS else "👁 ")
                                                + t("ai_tool_" + name), self)
            line.changed.connect(lambda _on: self.win.set_option(
                "ai_blocked_tools", sorted(n for n, x in self.tools.items() if not x.box.isChecked())))
            grid.addWidget(line, i // 2, i % 2)
        self.lay.addLayout(grid)
        self.limits: dict[str, IntBox] = {}
        for key, low, high, best in cfg.AI_LIMITS:
            box = self.limits[key] = IntBox(self)
            box.setRange(low, high)
            box.setFixedWidth(150)
            box.valueChanged.connect(lambda v, k=key: self.win.set_option(k, int(v)))
            self.row(box, title=t(key, n=best))
        self.link = CheckLine(t("ai_plugin_link"), self)
        self.link.changed.connect(lambda on: self.win.set_option("ai_plugin_link", bool(on)))
        self.lay.addWidget(self.link)
        self.test = self.button("ai_test", self._test, FIF.HEART)
        self.row(self.test, self.button("ai_direct", self._direct, FIF.LINK))
        self.result = self.note()

    def sync(self) -> None:
        s = self.s
        for name, line in self.tools.items():
            line.show_value(name not in s.ai_blocked_tools)
        self.link.show_value(bool(s.ai_plugin_link))
        for key, box in self.limits.items():
            box.blockSignals(True)
            box.setValue(int(getattr(s, key)))
            box.blockSignals(False)
        self.test.setEnabled(bool(s.ai_enabled))

    def _test(self) -> None:
        port, key = int(self.s.ai_port), self.s.ai_key
        self.say(self.result, "…")

        def done(result: Any) -> None:
            ok, info = (False, result) if isinstance(result, Exception) else result
            self.say(self.result, "✔ " + self.t("ai_wiz_answers", n=info) if ok
                     else "✖ " + self.t("ai_wiz_no_answer", error=info))

        in_background(self, lambda: ai_server.self_test(port, key), done)

    def _direct(self) -> None:
        try:
            files = mcp_setup.install_claude_desktop(*mcp_setup.stdio_command())
        except (mcp_setup.SetupError, OSError) as exc:
            tell(self.win, self.t("ai_connect_failed", error=exc), error=True)
            return
        self.log(self.t("ai_log_connected", file=", ".join(map(str, files))))
        tell(self.win, self.t("ai_connect_done", file=str(files[0]) if files else "–"))
