"""Settings block "Browser extension" (v5.1.6): the connection code, and the steps to load the extension."""
from __future__ import annotations

import contextlib
import io
import time
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, LineEdit, PushButton

from .. import __version__, ai_server, browser_link
from .common import IntBox, ask, mnemonic_safe, open_path, plain
from .part_base import Part
from .tool_dialogs import GREEN, GREY, ToolDialog, show

PAGES = {"chrome": "chrome://extensions", "edge": "edge://extensions", "firefox": "about:debugging#/runtime/this-firefox"}
NAMES = (("chrome", "Chrome, Brave, Opera, Vivaldi"), ("edge", "Microsoft Edge"), ("firefox", "Firefox"))


def seen_text(t, server) -> str:
    """"Connected: Chrome 5.1.6 (12:30:05)", or that nobody has been here yet."""
    if server is None or not server.last_seen:
        return t("bx_not_seen")
    name = server.last_client.replace("/", " ").capitalize() or "–"
    return t("bx_seen", client=name, time=time.strftime("%H:%M:%S", time.localtime(server.last_seen)))


class SetupDialog(ToolDialog):
    """Three steps with everything to copy; the lamp turns green when the extension has knocked."""

    def __init__(self, win) -> None:
        super().__init__(win, "bx_title", "bx_setup_hint", 720, 560)
        t = self.t
        self.browser = ComboBox(self)
        for name, label in NAMES:
            self.browser.addItem(label, userData=name)
        self.row(t("bx_browser"), self.browser)
        self.page = self._step("bx_step_page")
        self.load = CaptionLabel("", self)
        self.path = self._step("", self.load, ("bx_open_folder", self.open_folder, FIF.FOLDER))
        self.code = self._step("bx_step_code")
        self.lamp = BodyLabel("", self)
        self.viewLayout.addWidget(self.lamp)
        self.viewLayout.addWidget(self.status)
        self.viewLayout.addStretch(1)
        self.browser.currentIndexChanged.connect(lambda _i: self._chosen())
        self._chosen()
        self.timer = QTimer(self, interval=1000)
        self.timer.timeout.connect(self.refresh)
        self.timer.start()
        self.refresh()

    def _step(self, key: str, label: CaptionLabel | None = None, *more) -> LineEdit:
        label = label or CaptionLabel(self.t(key), self)
        label.setWordWrap(True)
        self.viewLayout.addWidget(label)
        line = LineEdit(self)
        line.setReadOnly(True)
        line.setMinimumWidth(360)
        line.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        buttons = []
        for name, fn, icon in (("ai_copy", lambda: self.copy(line.text()), FIF.COPY), *more):
            btn = PushButton(icon, mnemonic_safe(plain(self.t(name))), self)
            btn.clicked.connect(lambda _c=False, fn=fn: fn())
            buttons.append(btn)
        self.row(line, *buttons)
        return line

    def _chosen(self) -> None:
        name = self.browser.currentData() or "chrome"
        self.page.setText(PAGES[name])
        kind = "firefox" if name == "firefox" else "chrome"
        self.load.setText(self.t("bx_step_" + kind))
        self.status.setText("")
        try:
            self.path.setText(str(browser_link.write_folder(kind, __version__)))
        except (OSError, ValueError) as exc:
            self.path.setText("")
            self.status.setText(self.t("bx_failed", error=exc))

    def refresh(self) -> None:
        server = self.win.live.engine._browser
        self.code.setText(browser_link.connection_code(self.s.browser_port, self.s.browser_key))
        text = "● " + seen_text(self.t, server)
        if self.lamp.text() != text:
            self.lamp.setText(text)
            color = GREEN if server is not None and server.last_seen else GREY
            self.lamp.setTextColor(color, color)

    def open_folder(self) -> None:
        if self.path.text():
            with contextlib.suppress(OSError):
                open_path(Path(self.path.text()))

    def copy(self, text: str) -> None:
        QApplication.clipboard().setText(text)
        self.status.setText(self.t("ai_copied"))

    def on_close(self) -> None:
        self.timer.stop()


class Browser(Part):
    def build(self) -> None:
        t = self.t
        self.state = self.note()
        self.body = QWidget(self)
        outer, self.lay = self.lay, QVBoxLayout(self.body)      # row() and note() below fill the body
        self.lay.setContentsMargins(0, 0, 0, 0)
        self.lay.setSpacing(8)
        self.row(self.button("bx_setup", lambda: show(SetupDialog(self.win)), FIF.GLOBE, primary=True))
        self.code = BodyLabel("", self)
        self.eye = self.button("ai_show", self._eye, FIF.VIEW)
        self.row(self.code, title=plain(t("bx_code")))
        self.row(self.eye,
                 self.button("ai_copy", lambda: self.copy(browser_link.connection_code(self.s.browser_port, self.s.browser_key)), FIF.COPY),
                 self.button("ai_new_key", self._new_key, FIF.SYNC))
        self.client = self.note()
        self.lay = outer
        self.lay.addWidget(self.body)
        self.visible_key = False

    def tick(self) -> None:
        s, t, server = self.s, self.t, self.win.live.engine._browser
        running = bool(server and server.running)
        self.body.setVisible(bool(s.browser_enabled and running))
        self.say(self.state, t("remote_off") if s.browser_enabled and not running else "")
        key = s.browser_key if self.visible_key else ai_server.mask_key(s.browser_key)
        self.code.setText(browser_link.connection_code(s.browser_port, key))
        self.eye.setText(plain(t("ai_hide" if self.visible_key else "ai_show")))
        self.say(self.client, seen_text(t, server))

    sync = tick

    def _eye(self) -> None:
        self.visible_key = not self.visible_key
        self.tick()

    def _new_key(self) -> None:
        if ask(self.win, self.t("bx_new_confirm")):
            self.win.set_option("browser_key", browser_link.generate_key())


class BrowserRules(Part):
    """How many wrong keys lock the door, and for how long."""

    KEYS = (("browser_lock_tries", "ai_lock_tries", 3, 100, 10), ("browser_lock_seconds", "ai_lock_seconds", 10, 3600, 60))

    def build(self) -> None:
        self.limits: dict[str, IntBox] = {}
        for key, words, low, high, best in self.KEYS:
            box = self.limits[key] = IntBox(self)
            box.setRange(low, high)
            box.setFixedWidth(150)
            box.valueChanged.connect(lambda v, k=key: self.win.set_option(k, int(v)))
            self.row(box, title=self.t(words, n=best))

    def sync(self) -> None:
        for key, box in self.limits.items():
            box.blockSignals(True)
            box.setValue(int(getattr(self.s, key)))
            box.blockSignals(False)
