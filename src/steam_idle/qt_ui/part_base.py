"""Base of the settings blocks with their own code (see :mod:`settings_parts`)."""
from __future__ import annotations

import contextlib
import io
from pathlib import Path
from typing import Callable, Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractButton, QApplication, QFileDialog, QHBoxLayout, QLayout, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, PrimaryPushButton, PushButton

from .common import flow_row, mnemonic_safe, plain, tell


class Part(QWidget):
    """One block of a card. ``sync`` = the settings changed, ``tick`` = once a second while visible."""

    def __init__(self, page, parent=None) -> None:
        super().__init__(parent)
        self.page, self.win, self.t = page, page.win, page.t
        self.lay = QVBoxLayout(self)
        self.lay.setContentsMargins(18, 10, 14, 12)
        self.lay.setSpacing(8)
        self.build()

    @property
    def s(self):
        return self.win.settings

    def build(self) -> None:
        raise NotImplementedError

    def shown(self) -> bool:
        return True

    def sync(self) -> None:
        pass

    def tick(self) -> None:
        pass

    # -- building blocks -------------------------------------------------------------------
    def button(self, key: str, fn: Callable[[], object], icon=None, primary: bool = False) -> PushButton:
        kind = PrimaryPushButton if primary else PushButton
        text = mnemonic_safe(plain(self.t(key)))
        b = kind(icon, text, self) if icon is not None else kind(text, self)
        b.clicked.connect(lambda _c=False: fn())
        return b

    def row(self, *widgets, title: str = "") -> QLayout:
        """Controls side by side; with ``title`` its text stands on the left and the controls on the right.

        Buttons go on in a second line in a narrow window: side by side they were wider than the page, and it cut
        off the last one and every field below it.
        """
        if not title and all(isinstance(w, QAbstractButton) for w in widgets):
            flow = flow_row()
            for w in widgets:
                flow.addWidget(w)
            self.lay.addLayout(flow)
            return flow
        lay = QHBoxLayout()
        lay.setSpacing(8)
        if title:
            label = BodyLabel(title, self)
            label.setWordWrap(True)
            lay.addWidget(label, 1)
        for w in widgets:
            lay.addWidget(w, 0, Qt.AlignmentFlag.AlignVCenter)
        if not title:
            lay.addStretch(1)
        self.lay.addLayout(lay)
        return lay

    def note(self, text: str = "") -> CaptionLabel:
        label = CaptionLabel(text, self)
        label.setWordWrap(True)
        label.setTextColor("#606060", "#a5a5a5")
        label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        label.setVisible(bool(text))
        self.lay.addWidget(label)
        return label

    @staticmethod
    def say(label, text: str) -> None:
        """Text of a line that disappears when there is nothing to say."""
        if label.text() != text:
            label.setText(text)
        label.setVisible(bool(text))

    # -- small jobs ------------------------------------------------------------------------
    def log(self, text: str) -> None:
        self.win.live.engine.log(text)

    def done(self, text: str, *, error: bool = False, title: str = "") -> None:
        self.log(text)
        tell(self.win, text, error=error, title=title)

    def copy(self, text: str) -> None:
        QApplication.clipboard().setText(text)
        tell(self.win, self.t("ai_copied"))

    def pick_folder(self, key: str, start: str) -> str:
        return QFileDialog.getExistingDirectory(self.win, plain(self.t(key)).rstrip(":"), start)

    def pick_file(self, key: str, pattern: str) -> Optional[Path]:
        name, _f = QFileDialog.getOpenFileName(self.win, plain(self.t(key)), "", pattern)
        return Path(name) if name else None

    def pick_target(self, key: str, start: str, pattern: str) -> Optional[Path]:
        name, _f = QFileDialog.getSaveFileName(self.win, plain(self.t(key)), start, pattern)
        return Path(name) if name else None
