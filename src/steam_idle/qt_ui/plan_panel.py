"""The Playtime plan in the Qt window (v3.1.7): its blocks one below the other, then what counts for the whole run.

It replaces the page "Playtime" of the settings and stands on the Playtime page itself, in place of the list. What is in a
block says :mod:`plan_fields`; here it becomes cards with the controls of the settings. Changes wait for "Save" (v3.1.6).
"""
from __future__ import annotations

import contextlib
import io
from typing import Any, Optional

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QHBoxLayout, QSizePolicy, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import CaptionLabel, FluentIcon as FIF, PushButton, StrongBodyLabel, TransparentPushButton, TransparentToolButton

from .. import plans
from . import plan_fields as pf, settings_fields as sf
from .common import ask, mnemonic_safe, plain
from .settings_page import Card, Drafts, GroupPage, NoteLabel, Row, muted

ICONS = {pf.UP: FIF.UP, pf.DOWN: FIF.DOWN, pf.DROP: FIF.CLOSE}


class BlockCard(QWidget):
    """One block: its name with the buttons, the questions, and the rare options folded away."""

    def __init__(self, panel: "PlanPanel", block: pf.Block, first: bool, parent=None) -> None:
        super().__init__(parent)
        t = panel.t
        self.shape = block.shape()
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)
        self.then = CaptionLabel("↓ " + t("plan_then_word"), self)
        self.then.setContentsMargins(18, 2, 0, 0)
        lay.addWidget(self.then)
        top = QHBoxLayout()
        top.setSpacing(4)
        self.title = StrongBodyLabel("", self)
        self.title.setWordWrap(True)
        top.addWidget(self.title, 1)
        self.buttons: dict[str, TransparentToolButton] = {}
        for step in block.steps:
            btn = self.buttons[step.word] = TransparentToolButton(ICONS[step.word], self)
            btn.setToolTip(plain(t(step.text)))
            btn.setAccessibleName(plain(t(step.text)))
            btn.clicked.connect(lambda _c=False, word=step.word: panel.step(block.ident, word))
            top.addWidget(btn)
        lay.addLayout(top)
        self.card = Card(panel, block.basic, self)
        lay.addWidget(self.card)
        self.more = TransparentPushButton(FIF.CHEVRON_RIGHT, plain(t("pace_advanced")), self)
        self.more.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        self.more.clicked.connect(lambda: panel.fold(block.ident))
        lay.addWidget(self.more)
        self.rare = Card(panel, block.more, self)
        lay.addWidget(self.rare)
        self.show_block(block, first)

    def show_block(self, block: pf.Block, first: bool) -> None:
        """New values, the same controls."""
        self.title.setText(plain(block.title))
        self.then.setVisible(not first)
        for card, items in ((self.card, block.basic), (self.rare, block.more)):
            for (w, _line, _item), item in zip(card.entries, items):
                if isinstance(w, NoteLabel):
                    w.note = item           # its words belong to the values of now
            card.sync()

    def set_open(self, on: bool) -> None:
        self.rare.setVisible(on)
        self.more.setIcon(FIF.CHEVRON_DOWN_MED if on else FIF.CHEVRON_RIGHT)

    def rows(self) -> dict[str, Row]:
        return {w.field.key: w for card in (self.card, self.rare) for w, _l, _i in card.entries if isinstance(w, Row)}


class PlanPage(GroupPage):
    """The settings of a whole run, with a place for the blocks above them."""

    def _build(self, body: QWidget, lay: QVBoxLayout, blocks):
        self.above = QVBoxLayout()
        self.above.setSpacing(10)
        lay.addLayout(self.above)
        yield from super()._build(body, lay, blocks)


class PlanPanel(Drafts, QWidget):
    def __init__(self, win, parent=None) -> None:
        super().__init__(parent)
        self.win, self.t = win, win.t
        self.drafts: dict[str, Any] = {}
        self.blocks: dict[str, BlockCard] = {}
        self.opened: set[str] = set()           # blocks whose rare options are unfolded
        self._heads: tuple = ()
        t = self.t
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(8)
        outer.addWidget(muted(plain(t("plan_hint")), self))
        whole = [(plain(t(s.title)).rstrip(":") if s.title else "", plain(t(s.hint)) if s.hint else "", s.items, s.advanced, None)
                 for s in sf.group("run").sections]
        boom = [(plain(t("plan_boom_options")), plain(t(s.hint)) if s.hint else "", s.items, True, None) for s in sf.group("boom").sections]
        self.page = PlanPage(self, "", [*whole, *boom], self)
        outer.addWidget(self.page, 1)
        outer.addWidget(self._make_bar())
        body, above = self.page.widget(), self.page.above
        self.heads: list[Card] = []             # the name, and below the blocks how games are sorted
        self.head_box, self.sort_box = QVBoxLayout(), QVBoxLayout()
        above.addLayout(self.head_box)
        self.stack = QVBoxLayout()
        self.stack.setSpacing(10)
        above.addLayout(self.stack)
        line = QHBoxLayout()
        self.add_btn = PushButton(FIF.ADD, mnemonic_safe(plain(t("plan_add")).lstrip("+ ")), body)
        self.add_btn.clicked.connect(lambda _c=False: self.step("", pf.ADD))
        self.roll_btn = PushButton(FIF.ROTATE, mnemonic_safe(plain(t("plan_roll"))), body)
        self.roll_btn.clicked.connect(lambda _c=False: self.roll())
        self.gone_btn = PushButton(FIF.DELETE, mnemonic_safe(plain(t("plan_gone"))), body)
        self.gone_btn.clicked.connect(lambda _c=False: self.step("", pf.GONE))
        for btn in (self.add_btn, self.roll_btn, self.gone_btn):
            line.addWidget(btn)
        line.addStretch(1)
        above.addLayout(line)
        above.addLayout(self.sort_box)
        self._later = QTimer(self, singleShot=True, interval=0)
        self._later.timeout.connect(self._rebuild)
        self._tick = QTimer(self, interval=1000)
        self._tick.timeout.connect(self._refresh_parts)
        self._rebuild()

    # -- showing -------------------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self.sync()
        self._tick.start()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self._tick.stop()
        self.tell_left()

    def _refresh_parts(self) -> None:
        for part in self.page.made_parts().values():
            part.tick()

    def sync(self) -> None:
        """Show what the settings and the drafts say. Another goal needs other controls: those are made a moment later,
        because the box that asked for them is still at work."""
        self._sync_bar()
        self.page.sync()
        shown = self.shown()
        if self._head_items(shown) != self._heads or [b.shape() for b in pf.blocks(self.t, shown)] != [c.shape for c in self.blocks.values()]:
            self._later.start()
        else:
            self._show(shown)
        self.win.overview.show_plans()

    def _head_items(self, shown: Any) -> tuple:
        return (tuple(i for i in pf.head(self.t, shown) if i.key != pf.ACTIVE), tuple(pf.sorting(shown)))   # the box above says which plan

    def _show(self, shown: Any) -> None:
        for i, block in enumerate(pf.blocks(self.t, shown)):
            self.blocks[block.ident].show_block(block, not i)
        for card in self.heads:
            card.sync()
        self.add_btn.setEnabled(pf.add_step(shown) is not None)
        self.gone_btn.setVisible(pf.gone_step(shown) is not None)
        self.roll_btn.setVisible(plans.uses_dice(shown))

    def finish(self) -> None:
        """Somebody needs the right controls now."""
        self.page.finish()
        if self._later.isActive():
            self._later.stop()
            self._rebuild()

    def _rebuild(self) -> None:
        """Only what is another block now gets new controls."""
        shown, body = self.shown(), self.page.widget()
        wanted = pf.blocks(self.t, shown)
        old, self.blocks = self.blocks, {}
        for i, block in enumerate(wanted):
            card = old.get(block.ident)
            if card is not None and card.shape == block.shape():
                del old[block.ident]
            else:
                card = BlockCard(self, block, not i, body)
                card.set_open(block.ident in self.opened)
            self.blocks[block.ident] = card
            self.stack.insertWidget(i, card)
        for card in old.values():
            self.stack.removeWidget(card)
            card.hide()
            card.deleteLater()
        items = self._head_items(shown)
        if items != self._heads:
            for card in self.heads:
                card.hide()
                card.deleteLater()
            self._heads, self.heads = items, []
            for some, place in zip(items, (self.head_box, self.sort_box)):
                if some:
                    self.heads.append(Card(self, some, body))
                    place.addWidget(self.heads[-1])
        self._show(shown)
        for card in (*self.heads, *self.blocks.values()):   # a control says its real height only once it has its style
            for w in card.findChildren(QWidget):
                w.ensurePolished()
                w.updateGeometry()

    def rows(self) -> dict[str, Row]:
        self.finish()
        found = {**self.page.rows(), **{w.field.key: w for card in self.heads for w, _l, _i in card.entries if isinstance(w, Row)}}
        for card in self.blocks.values():
            found.update(card.rows())
        return found

    def show_section(self, section: str) -> None:
        self.finish()
        if section.startswith("=") or section == "plan_title":      # a block: they stand at the top
            self.page.verticalScrollBar().setValue(0)
            return
        heading = "plan_boom_options" if section == "boom_name" else section
        self.page.show_section(plain(self.t(heading)).rstrip(":"))

    # -- clicks ----------------------------------------------------------------------------------------
    def change(self, key: str, value: Any) -> None:
        if sf.waits(key):
            self.drafts[key] = value
            self.sync()
            return
        if key == "boom_phone" and value and not ask(self.win, self.t("boom_phone_ask")):
            self.sync()
            return
        self.win.set_option(key, value)
        self.sync()

    def step(self, ident: str, word: str) -> None:
        """One of the buttons: up, down, remove, one more block, delete the plan."""
        shown = self.shown()
        if ident:
            block = next((b for b in pf.blocks(self.t, shown) if b.ident == ident), None)
            found = next((s for s in block.steps if s.word == word), None) if block is not None else None
        else:
            found = pf.add_step(shown) if word == pf.ADD else pf.gone_step(shown)
        if found is not None:
            self.change(found.key, found.value)

    def fold(self, ident: str) -> None:
        self.opened ^= {ident}
        self.blocks[ident].set_open(ident in self.opened)

    def choose(self, ident: str) -> None:
        """Another plan from the box beside the start button. A new one is only a draft until it is saved."""
        self.drafts.pop(pf.ACTIVE, None)
        if ident.startswith(plans.NEW):
            fresh = plans.new_plan(self.win.settings)
            for key in [k for k in self.drafts if k.startswith(f"plan.{fresh}.")]:
                del self.drafts[key]
            self.change(pf.ACTIVE, ident)
            return
        if ident != self.win.settings.plan_active:
            self.win.save_options({pf.ACTIVE: ident})
        self.sync()

    def roll(self) -> None:
        if ask(self.win, self.t("plan_roll_ask")):
            live = self.win.live
            live.post(lambda: live.engine.roll_again())
