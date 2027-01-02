"""What Steam thinks of the program (v4.1.9): said once to everybody before anything else, and in the settings ever after.

Only the button confirms it. Esc puts it away until the next start, nothing in the program is locked meanwhile.
The words are those of the README, see :mod:`steam_idle.setup_guide` for when it is shown.
"""
from __future__ import annotations

import contextlib
import io
import webbrowser
from typing import Any

from PySide6.QtCore import Qt

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, CaptionLabel, MessageBoxBase, SubtitleLabel

from .. import licences, setup_guide as sg
from ..i18n import Translator, right_to_left
from .common import mnemonic_safe, open_path
from .tool_dialogs import show

WIDTH = 560


class RiskDialog(MessageBoxBase):
    def __init__(self, win) -> None:
        super().__init__(win)
        self.win = win
        t = Translator(win.settings.language)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft if right_to_left(t.language) else Qt.LayoutDirection.LeftToRight)
        self.widget.setFixedWidth(min(WIDTH, win.width() - 40))
        self.title, self.text, self.mark = SubtitleLabel(t("risk_title"), self), BodyLabel(t("risk_text"), self), CaptionLabel(t("risk_not_valve"), self)
        self.mark.setTextColor("#606060", "#a5a5a5")
        for label in (self.title, self.text, self.mark):
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.yesButton.setText(mnemonic_safe(t("risk_ok")))
        self.cancelButton.setText(mnemonic_safe(t("risk_rules")))
        self.cancelButton.clicked.disconnect()      # it opens the page and leaves the notice where it is
        self.cancelButton.clicked.connect(lambda _c=False: webbrowser.open(sg.RULES_PAGE))
        self.accepted.connect(self._confirmed)
        self.finished.connect(lambda _code: self.deleteLater())

    def _confirmed(self) -> None:
        if self.win.settings.risk_seen < sg.RISK_EDITION:
            self.win.set_option("risk_seen", sg.RISK_EDITION)


def open_risk(win) -> RiskDialog:
    dialog = RiskDialog(win)
    show(dialog)
    return dialog


def open_licences() -> Any:
    """The folder that came with the program. Started from the source there is none, so the page on GitHub."""
    folder = licences.folder()
    return open_path(folder) if folder else webbrowser.open(licences.PAGE)
