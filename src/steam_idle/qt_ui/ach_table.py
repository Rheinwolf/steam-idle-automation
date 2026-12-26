"""New window: the table "what is possible" above the list of the achievements view (v4.6.4)."""
from __future__ import annotations

import contextlib
import io
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QVBoxLayout

with contextlib.redirect_stdout(io.StringIO()):
    from qfluentwidgets import BodyLabel, CaptionLabel, SimpleCardWidget

from ..ach_reach import Table


class AchTable(SimpleCardWidget):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 8, 16, 8)
        lay.setSpacing(4)
        self.grid = QGridLayout()
        self.grid.setHorizontalSpacing(28)
        self.grid.setVerticalSpacing(1)
        lay.addLayout(self.grid)
        self.notes = CaptionLabel("", self)
        self.notes.setWordWrap(True)
        lay.addWidget(self.notes)
        self.cells: list[list[CaptionLabel | BodyLabel]] = []
        self.shown: Optional[Table] = None
        self.tight = False
        self.hide()

    def show_table(self, table: Optional[Table]) -> None:
        if table is None:
            self.hide()
            return
        self.fill(table)
        self.show()

    def fill(self, table: Table) -> None:
        if table == self.shown:
            return
        lines, same = (table.head, *table.rows), self.shown
        self.shown = table
        self._show_notes()
        if same is None or [self._spans(x) for x in lines] != [self._spans(x) for x in (same.head, *same.rows)]:
            self._build(lines)
        for labels, texts in zip(self.cells, lines):
            for label, text in zip(labels, texts):
                if label.text() != text:
                    label.setText(text)
        self._keep_height()

    def _keep_height(self) -> None:
        """A low window must not squeeze the lines into each other."""
        lay = self.layout()
        need = lay.totalHeightForWidth(max(300, self.width())) if lay.hasHeightForWidth() else lay.sizeHint().height()
        if need != self.minimumHeight():
            self.setMinimumHeight(need)

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self._keep_height()

    def set_tight(self, tight: bool) -> None:
        """Without the notes (they are in the tooltip then), for a low window."""
        if tight != self.tight:
            self.tight = tight
            self._show_notes()
            self._keep_height()

    def _show_notes(self) -> None:
        text = "\n".join(self.shown.notes) if self.shown else ""
        self.notes.setText(text)
        self.notes.setVisible(bool(text) and not self.tight)
        self.setToolTip(text if self.tight else "")

    @staticmethod
    def _spans(line: tuple[str, ...]) -> tuple[int, bool]:
        """How many cells, and whether a sentence takes the place of all numbers."""
        return len(line), len(line) > 2 and not any(line[2:])

    def _build(self, lines: tuple[tuple[str, ...], ...]) -> None:
        for label in (label for line in self.cells for label in line):
            self.grid.removeWidget(label)
            label.hide()
            label.deleteLater()
        self.cells = []
        for r, line in enumerate(lines):
            count, sentence = self._spans(line)
            labels = []
            for c in range(2 if sentence else count):
                label = (BodyLabel if r else CaptionLabel)("", self)
                left = c == 0 or sentence
                label.setAlignment((Qt.AlignmentFlag.AlignLeft if left else Qt.AlignmentFlag.AlignRight)
                                   | Qt.AlignmentFlag.AlignVCenter)
                label.setMinimumHeight(label.fontMetrics().height() + 1)
                self.grid.addWidget(label, r, c, 1, count - 1 if sentence and c else 1)
                labels.append(label)
            self.cells.append(labels)
        self.grid.setColumnStretch(20, 1)       # the numbers stay together on the left
