"""Settings: groups on the left, their options on the right, a search over everything.

The options themselves are listed in :mod:`settings_fields`; blocks that need their own code
(QR code, schedule rules, cache table …) live in :mod:`settings_parts`. Every change is saved
at once, except for what builds the list of a run anew (:data:`settings_fields.SAVE_KEYS`, v3.1.6): those wait in
``SettingsPage.drafts`` for the Save button, because with thousands of games every single click used to rebuild the list.
"""
from __future__ import annotations

import contextlib
import io
import time
from typing import Any, Callable, Optional

from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (QFrame, QHBoxLayout, QListWidgetItem, QSizePolicy, QStackedWidget, QVBoxLayout,
                               QWidget)

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, ListWidget,
                                PasswordLineEdit, PrimaryPushButton, PushButton, ScrollArea, SearchLineEdit, SimpleCardWidget, StrongBodyLabel,
                                SwitchButton, TitleLabel, TransparentPushButton, TransparentToolButton, qconfig)

from .. import plans
from ..i18n import LANGUAGE_NAMES, Translator, language_files
from ..engine_market_history import market_daily_ask
from ..plain_text import title as plain_title
from . import plan_fields as pf, settings_fields as sf, settings_parts
from .common import DecimalBox, IntBox, apply_scrolling, ask, mnemonic_safe, plain, tell
from .part_base import Part

BUILD_S = 0.03      # a page with many options shows its first cards after this time


def muted(text: str, parent) -> CaptionLabel:
    label = CaptionLabel(text, parent)
    label.setWordWrap(True)
    label.setTextColor("#606060", "#a5a5a5")
    return label


class Row(QWidget):
    """One option: name and explanation on the left, its control on the right."""

    def __init__(self, page: "SettingsPage", f: sf.Field, parent=None) -> None:
        super().__init__(parent)
        self.page, self.field = page, f
        t = page.t
        lay = QHBoxLayout(self)
        lay.setContentsMargins(18, 10, 14, 10)
        lay.setSpacing(12)
        words = QVBoxLayout()
        words.setSpacing(1)
        self.name = plain_title(t(f.text))
        self.title = BodyLabel(self.name, self)
        self.title.setWordWrap(True)
        words.addWidget(self.title)
        if f.hint:
            words.addWidget(muted(plain(t(f.hint_now() if f.hint_now is not None else f.hint)), self))
        lay.addLayout(words, 1)
        self.back = TransparentToolButton(FIF.RETURN, self)
        self.back.setFixedSize(28, 28)
        self.back.setIconSize(QSize(12, 12))
        keep = self.back.sizePolicy()
        keep.setRetainSizeWhenHidden(True)
        self.back.setSizePolicy(keep)
        hint = t("qt_set_back", value=plain(sf.value_text(t, f, f.default)))
        self.back.setToolTip(hint)
        self.back.setAccessibleName(hint)
        self.back.clicked.connect(lambda: self.commit(f.default))
        lay.addWidget(self.back, 0, Qt.AlignmentFlag.AlignVCenter)
        self.control = getattr(self, "_make_" + f.kind)()
        self.control.setAccessibleName(self.name)
        lay.addWidget(self.control, 0, Qt.AlignmentFlag.AlignVCenter)
        self.sync()

    # -- one maker per kind; each sets self._show = "value -> control" ---------------------
    def _make_switch(self) -> QWidget:
        sw = SwitchButton(self)
        sw.setOnText(self.page.t("qt_on"))
        sw.setOffText(self.page.t("qt_off"))
        self._show: Callable[[Any], None] = lambda v: sw.setChecked(bool(v))
        sw.checkedChanged.connect(lambda v: self.commit(bool(v)))
        return sw

    def _make_number(self) -> QWidget:
        f = self.field
        box: Any = DecimalBox(self, f.digits, trim=f.digits < 2) if f.digits else IntBox(self)
        cast = float if f.digits else int
        box.setRange(cast(f.low), cast(f.high))
        box.setSingleStep(cast(f.step))
        box.setFixedWidth(170)
        self._show = lambda v: box.setValue(cast(v))
        box.valueChanged.connect(lambda v: self.commit(cast(v)))
        return box

    def _make_choice(self) -> QWidget:
        box = ComboBox(self)
        values = [v for v, _k in self.field.choices]
        box.addItems([plain(sf.choice_text(self.page.t, k)) for _v, k in self.field.choices])
        box.setMaximumWidth(560)      # the longest choices (French, Russian) need about 520
        box.setMinimumWidth(170)
        self._show = lambda v: box.setCurrentIndex(values.index(v) if v in values else 0)
        box.currentIndexChanged.connect(lambda i: self.commit(values[i]) if i >= 0 else None)
        return box

    def _line(self, edit: LineEdit) -> LineEdit:
        edit.setFixedWidth(280)

        def show(v: Any) -> None:
            edit.setText(", ".join(map(str, v)) if isinstance(v, (list, tuple)) else str(v or ""))
            edit.setError(False)

        def finished() -> None:
            f, text = self.field, edit.text().strip()
            bad = f.check is not None and not f.check(text)
            edit.setError(bad)
            if bad:
                self.page.complain(self.name)
            else:
                self.commit(f.clean(text) if f.clean else text)

        self._show = show
        edit.editingFinished.connect(finished)
        return edit

    def _make_text(self) -> QWidget:
        return self._line(LineEdit(self))

    _make_ids = _make_words = _make_text

    def _make_secret(self) -> QWidget:
        return self._line(PasswordLineEdit(self))

    def _make_multi(self) -> QWidget:
        frame = QWidget(self)
        lay = QVBoxLayout(frame)
        lay.setContentsMargins(0, 0, 0, 0)
        boxes = {}
        for value, key in self.field.choices:
            boxes[value] = CheckBox(plain(self.page.t(key)), frame)
            lay.addWidget(boxes[value])
            boxes[value].stateChanged.connect(
                lambda _s: self.commit([v for v, b in boxes.items() if b.isChecked()]))

        def show(chosen: Any) -> None:
            for value, box in boxes.items():
                box.blockSignals(True)
                box.setChecked(value in chosen)
                box.blockSignals(False)

        self._show = show
        return frame

    # -- values ----------------------------------------------------------------------------
    def commit(self, value: Any) -> None:
        if value != getattr(self.page.shown(), self.field.key):
            self.page.change(self.field.key, value)

    def sync(self) -> None:
        """Show what the settings say; also used when a value was changed elsewhere."""
        s, f = self.page.shown(), self.field
        value = getattr(s, f.key)
        editing = isinstance(self.control, LineEdit) and self.control.hasFocus()
        if not editing:
            self.control.blockSignals(True)
            self._show(value)
            self.control.blockSignals(False)
        kinds = (sf.SWITCH, sf.NUMBER, sf.MULTI) if plans.is_draft(f.key) else (sf.SWITCH, sf.NUMBER, sf.CHOICE, sf.MULTI)
        self.back.setVisible(f.kind in kinds and value != f.default)        # the answers of a block have no recommendation
        usable = f.needs is None or f.needs(s)
        for w in (self.title, self.control, self.back):
            w.setEnabled(usable)


class NoteLabel(CaptionLabel):
    def __init__(self, page: "SettingsPage", note: sf.Note, parent=None) -> None:
        super().__init__(parent)
        self.page, self.note = page, note
        self.setWordWrap(True)
        self.setContentsMargins(18, 4, 18, 10)
        self.sync()

    def sync(self) -> None:
        s = self.page.shown()
        warn = self.note.warn is not None and self.note.warn(s)
        self.setTextColor("#b3261e" if warn else "#0b6a3c", "#ff9c94" if warn else "#7fd8a6")
        self.setText(self.note.text(self.page.t, s))


class Line(QFrame):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setFixedHeight(1)
        self.setStyleSheet("background:rgba(128,128,128,45);border:none")


class Card(SimpleCardWidget):
    """The options of one section, with thin lines between them."""

    def __init__(self, page: "SettingsPage", items, parent=None) -> None:
        super().__init__(parent)
        self.entries: list[tuple[QWidget, Optional[QWidget], Any]] = []
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 2, 0, 2)
        lay.setSpacing(0)
        for item in items:
            line = None
            if self.entries and not isinstance(item, sf.Note):
                line = Line(self)
                lay.addWidget(line)
            if isinstance(item, sf.Field):
                w: QWidget = Row(page, item, self)
            elif isinstance(item, sf.Note):
                w = NoteLabel(page, item, self)
            else:
                w = settings_parts.PARTS[item.name](page, self)
            lay.addWidget(w)
            self.entries.append((w, line, item))
        self.page = page
        self.sync()

    def sync(self) -> None:
        s, first = self.page.shown(), True
        for w, line, item in self.entries:
            w.sync()
            shown = getattr(item, "when", None) is None or item.when(s)
            if isinstance(w, NoteLabel):
                shown = bool(w.text())
            elif isinstance(w, Part):
                shown = w.shown()
            w.setVisible(shown)
            if line is not None:
                line.setVisible(shown and not first)
            first = first and not shown


class GroupPage(ScrollArea):
    """All options of one group; the rare ones are folded under "Advanced"."""

    def __init__(self, page: "SettingsPage", title: str, blocks, parent=None) -> None:
        """``blocks`` = list of (heading, hint, items, advanced, on_click for the heading)."""
        super().__init__(parent)
        self.page = page
        t = page.t
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setStyleSheet("QScrollArea{border:none;background:transparent}")
        body = QWidget(self)
        body.setObjectName("settingsBody")
        body.setStyleSheet("#settingsBody{background:transparent}")
        self.setWidget(body)
        lay = QVBoxLayout(body)
        lay.setContentsMargins(4, 0, 22, 20)
        lay.setSpacing(8)
        self.cards: list[Card] = []
        self.heads: dict[str, QWidget] = {}
        if title:
            head = StrongBodyLabel(title, body)
            head.setWordWrap(True)
            lay.addWidget(head)
        self.more: Optional[TransparentPushButton] = None
        self.fold: Optional[QWidget] = None
        apply_scrolling(page.win.settings, self.scrollDelagate, self)
        self.unmade = self._build(body, lay, blocks)       # what is still to be made
        self._follow = QTimer(self, interval=40)
        self._follow.timeout.connect(self._scroll)
        self._next = QTimer(self, singleShot=True, interval=0)
        self._next.timeout.connect(self._go_on)
        self._go_on()

    def _go_on(self) -> None:
        """Make cards for a moment, then let the window show them. The rest follows below them."""
        end = time.perf_counter() + BUILD_S
        while self.unmade is not None:
            if next(self.unmade, None) is None:
                self.unmade = None
            elif time.perf_counter() > end:
                self._next.start()
                return

    def finish(self) -> None:
        """Somebody needs all of it now."""
        while self.unmade is not None:
            if next(self.unmade, None) is None:
                self.unmade = None

    def _build(self, body: QWidget, lay: QVBoxLayout, blocks):
        page, t = self.page, self.page.t
        target, last = lay, ""
        # v2.1.9: the rare options stand last; what came after them used to be folded away with them
        for heading, hint, items, advanced, jump in sorted(blocks, key=lambda block: bool(block[3])):
            if advanced and self.fold is None:
                self.more = TransparentPushButton(FIF.CHEVRON_RIGHT, plain(t("pace_advanced")), body)
                self.more.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
                self.more.clicked.connect(lambda: self.set_open(not self.is_open()))
                lay.addWidget(self.more)
                self.fold = QWidget(body)
                target = QVBoxLayout(self.fold)
                target.setContentsMargins(0, 0, 0, 0)
                target.setSpacing(8)
                lay.addWidget(self.fold)
                self.fold.hide()
                last = ""
            home = self.fold if advanced and self.fold is not None else body
            if heading and heading != last:
                if jump is not None:
                    link = TransparentPushButton(FIF.CHEVRON_RIGHT, mnemonic_safe(heading), home)
                    link.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
                    link.clicked.connect(jump)
                    target.addWidget(link)
                    self.heads.setdefault(heading, link)
                else:
                    label = StrongBodyLabel(heading, home)
                    label.setWordWrap(True)
                    label.setContentsMargins(0, 8, 0, 0)
                    target.addWidget(label)
                    self.heads.setdefault(heading, label)
            last = heading
            if hint:
                target.addWidget(muted(hint, home))
            card = Card(page, items, home)
            target.addWidget(card)
            self.cards.append(card)
            yield card
        lay.addStretch(1)

    def is_open(self) -> bool:
        return self.fold is not None and not self.fold.isHidden()

    def set_open(self, on: bool) -> None:
        self.finish()
        if self.fold is not None and self.more is not None:
            self.fold.setVisible(on)
            self.more.setIcon(FIF.CHEVRON_DOWN_MED if on else FIF.CHEVRON_RIGHT)

    def show_section(self, heading: str) -> None:
        """Scroll to a heading, unfold the rare options if it only stands there."""
        self.finish()
        head = self.heads.get(heading)
        if head is None:
            return
        if self.fold is not None and self.fold.isAncestorOf(head):
            self.set_open(True)
        self._aim, self._steady, self._tall = head, 0, 0
        self._follow.start()

    def _scroll(self) -> None:
        """New cards get their height bit by bit: go on until the page has stopped growing."""
        tall = self.widget().height()
        self._steady = self._steady + 1 if tall == self._tall else 0
        self._tall = tall
        self.verticalScrollBar().setValue(self._aim.mapTo(self.widget(), self._aim.rect().topLeft()).y())
        if self._steady >= 4:
            self._follow.stop()

    def sync(self) -> None:
        for card in self.cards:
            card.sync()

    def rows(self) -> dict[str, Row]:
        self.finish()
        return {w.field.key: w for c in self.cards for w, _l, _i in c.entries if isinstance(w, Row)}

    def parts(self) -> dict[str, Part]:
        self.finish()
        return self.made_parts()

    def made_parts(self) -> dict[str, Part]:
        return {i.name: w for c in self.cards for w, _l, i in c.entries if isinstance(w, Part)}


class Drafts:
    """What the settings and the Playtime page (v3.1.7) share: changes that wait for "Save", and the bar that says so."""
    win: Any
    t: Any
    drafts: dict[str, Any]

    def _make_bar(self) -> QWidget:
        """v3.1.6: what is not saved yet, with "Save" and "Discard". Only there while something waits."""
        t = self.t
        self.bar = SimpleCardWidget(self)
        lay = QHBoxLayout(self.bar)
        lay.setContentsMargins(18, 10, 14, 10)
        lay.setSpacing(10)
        words = QVBoxLayout()
        words.setSpacing(1)
        self.bar_count = StrongBodyLabel("", self.bar)
        self.bar_text = muted("", self.bar)
        words.addWidget(self.bar_count)
        words.addWidget(self.bar_text)
        lay.addLayout(words, 1)
        self.drop_btn = PushButton(mnemonic_safe(plain(t("save_drop"))), self.bar)
        self.drop_btn.clicked.connect(lambda _c=False: self.discard())
        self.save_btn = PrimaryPushButton(FIF.SAVE, mnemonic_safe(plain(t("save_do"))), self.bar)
        self.save_btn.clicked.connect(lambda _c=False: self.save())
        for btn in (self.drop_btn, self.save_btn):
            lay.addWidget(btn, 0, Qt.AlignmentFlag.AlignVCenter)
        self.bar.hide()
        return self.bar

    def complain(self, name: str) -> None:
        tell(self.win, self.t("invalid", fields=name), error=True)

    def shown(self) -> Any:
        """The settings as the page shows them: with the changes that are not saved yet."""
        return sf.drafted(self.win.settings, self.drafts)

    def _sync_bar(self) -> None:
        s, shown = self.win.settings, self.shown()
        for key in [k for k, v in self.drafts.items() if v == getattr(s, k, None) or plans.is_lost(s, shown, k)]:
            del self.drafts[key]            # put back, or set elsewhere
        anew = self.win.settings.run_save_restart == "all" and self.win.live.playtime_running()
        self.bar_count.setText(self.t("save_open", n=len(self.drafts)))
        self.bar_text.setText(self.t("save_open_run" if anew else "save_open_idle"))
        self.bar.setVisible(bool(self.drafts))

    def save(self) -> None:
        """All of it at once; a running Playtime run stops and begins again."""
        field = self.window().focusWidget()
        if field is not None:
            field.clearFocus()              # a text that is still being typed belongs to it
        drafts, self.drafts = self.drafts, {}
        self.win.save_options(sf.resolved(self.win.settings, drafts))
        self.win.overview.sync_playlists()
        self.sync()

    def discard(self) -> None:
        self.drafts = {}
        self.sync()

    def tell_left(self) -> None:
        """Another page was opened."""
        if self.drafts and self.win.isVisible() and not self.win.isMinimized():
            tell(self.win, self.t("save_left", n=len(self.drafts)), error=True)


class SettingsPage(Drafts, QWidget):
    LOOK = "look"
    WIDTH = 1200        # menu and options together

    def __init__(self, win, look: ScrollArea) -> None:
        super().__init__(win)
        self.setObjectName("settings")
        self.win, self.t = win, win.t
        self.drafts: dict[str, Any] = {}        # v3.1.6: changed here, but not saved yet
        t = self.t
        # One block in the middle, as in the Windows settings: a name and its switch stay close together.
        whole = QHBoxLayout(self)
        whole.setContentsMargins(24, 16, 8, 0)
        self.block = QWidget(self)
        self.block.setMaximumWidth(self.WIDTH)
        whole.addWidget(self.block)
        outer = QVBoxLayout(self.block)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(10)
        top = QHBoxLayout()
        top.addWidget(TitleLabel(plain(t("tab_settings")), self))
        top.addStretch(1)
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(t("qt_set_search"))
        self.search.setFixedWidth(300)
        top.addWidget(self.search)
        top.addSpacing(14)
        outer.addLayout(top)
        body = QHBoxLayout()
        body.setSpacing(14)
        outer.addLayout(body, 1)
        self.menu = ListWidget(self)
        self.menu.setFixedWidth(224)
        self.menu.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.menu.setTextElideMode(Qt.TextElideMode.ElideRight)
        body.addWidget(self.menu)
        self.stack = QStackedWidget(self)
        body.addWidget(self.stack, 1)
        outer.addWidget(self._make_bar())
        self.look = look
        self.stack.addWidget(look)
        self.pages: dict[str, GroupPage] = {}
        self.results: Optional[GroupPage] = None
        self.keys: list[str] = []
        self._places: dict[int, str] = {}       # line of the menu -> group; headings are not in here
        for heading, keys in sf.AREAS:
            self._heading(plain(t(heading)))
            for key in keys:
                if key == self.LOOK:
                    self._entry(key, t("qt_settings_title"), FIF.PALETTE)
                else:
                    group = sf.group(key)
                    self._entry(key, sf.short_title(plain(t(group.title))), getattr(FIF, group.icon))
        self._paint_icons()
        qconfig.themeChanged.connect(self._paint_icons)
        self.current = ""
        self.menu.currentRowChanged.connect(lambda i: self.open(self._places[i]) if i in self._places else None)
        self._wait = QTimer(self, singleShot=True, interval=200)
        self._wait.timeout.connect(self._show_results)
        self.search.textChanged.connect(lambda _x: self._wait.start())
        self.search.clearSignal.connect(self._show_results)
        self._tick = QTimer(self, interval=1000)
        self._tick.timeout.connect(self._refresh_parts)

    def _heading(self, text: str) -> None:
        item = QListWidgetItem(text)
        item.setFlags(Qt.ItemFlag.NoItemFlags)
        item.setSizeHint(QSize(0, 34 if self.menu.count() else 26))
        item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignBottom)
        self.menu.addItem(item)

    def _row_of(self, key: str) -> int:
        return next(i for i, k in self._places.items() if k == key)

    def _entry(self, key: str, text: str, icon) -> None:
        item = QListWidgetItem(text)
        item.setData(Qt.ItemDataRole.UserRole, icon)
        item.setToolTip(text)
        item.setSizeHint(QSize(0, 38))
        self.menu.addItem(item)
        self._places[self.menu.count() - 1] = key
        self.keys.append(key)

    def _paint_icons(self, *_a) -> None:
        """List icons do not follow the theme by themselves, and Qt would tint the selected one."""
        for i in range(self.menu.count()):
            item = self.menu.item(i)
            if i not in self._places:
                continue
            pix = item.data(Qt.ItemDataRole.UserRole).icon().pixmap(QSize(18, 18), self.devicePixelRatioF())
            icon = QIcon(pix)
            icon.addPixmap(pix, QIcon.Mode.Selected)
            item.setIcon(icon)

    # -- pages -----------------------------------------------------------------------------
    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        if not self.current:
            self.menu.setCurrentRow(min(self._places))
        self.sync()
        self._tick.start()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self._tick.stop()
        self.tell_left()

    def resizeEvent(self, e) -> None:  # noqa: N802
        super().resizeEvent(e)
        self.menu.setFixedWidth(256 if self.width() >= 1000 else 224)     # room for the long names

    def wheelEvent(self, e) -> None:  # noqa: N802
        """The wheel over the empty space left and right of the block scrolls the options as well."""
        page = self.stack.currentWidget()
        if not self.block.geometry().contains(e.position().toPoint()) and isinstance(page, ScrollArea):
            page.scrollDelagate.verticalSmoothScroll.wheelEvent(e)
        e.accept()

    def open(self, key: str, section: str = "") -> None:
        """Show one group, from the heading ``section`` on; it is built the first time it is needed."""
        if key in pf.PAGES:             # v3.1.7: these stand on the Playtime page
            self.win.open_plan(section)
            return
        self.current = key
        if self.search.text():
            self.search.blockSignals(True)
            self.search.clear()
            self.search.blockSignals(False)
        if self.menu.currentRow() != self._row_of(key):
            self.menu.blockSignals(True)
            self.menu.setCurrentRow(self._row_of(key))
            self.menu.blockSignals(False)
        if key == self.LOOK:
            self.stack.setCurrentWidget(self.look)
            return
        self.stack.setCurrentWidget(self.group_page(key))
        self.pages[key].sync()
        if section:
            self.pages[key].show_section(plain(self.t(section)).rstrip(":"))

    def group_page(self, key: str) -> GroupPage:
        if key not in self.pages:
            t, group = self.t, sf.group(key)
            title = plain(t(group.title))
            blocks = [(plain(t(s.title)).rstrip(":") if s.title else "", plain(t(s.hint)) if s.hint else "", s.items,
                       s.advanced, None) for s in group.sections]
            page = self.pages[key] = GroupPage(self, title, blocks, self.stack)
            self.stack.addWidget(page)
        return self.pages[key]

    def _show_results(self) -> None:
        words = self.search.text().lower().split()
        if self.results is not None:
            self.stack.removeWidget(self.results)
            self.results.deleteLater()
            self.results = None
        if not words:
            self.open(self.current or self.keys[0])
            return
        t, blocks = self.t, []
        listed = [sf.group(k) for _h, keys in sf.AREAS for k in keys if k != self.LOOK]
        for group in (*listed, pf.run_group(t, self.win.settings), sf.group("boom")):
            name = plain(t(group.title))
            found = [(s, i) for s, i in group.items() if isinstance(i, (sf.Field, sf.Part))
                     and all(w in sf.search_words(t, group, i) for w in words)]
            if found or all(w in name.lower() for w in words):
                where = found[0][0].title if found else ""      # the heading leads to the first thing found
                blocks.append((name, "", [i for _s, i in found if isinstance(i, sf.Field) and not plans.is_draft(i.key)], False,
                               lambda _c=False, k=group.key, at=where: self.open(k, at)))
        self.results = GroupPage(self, "" if blocks else t("qt_set_none"), blocks, self.stack)
        self.results.finish()       # empty cards must not show up one after the other
        for card in self.results.cards:
            card.setVisible(bool(card.entries))
        self.stack.addWidget(self.results)
        self.stack.setCurrentWidget(self.results)

    def visible_page(self) -> Optional[GroupPage]:
        page = self.stack.currentWidget()
        return page if isinstance(page, GroupPage) else None

    def sync(self) -> None:
        page = self.visible_page()
        if page is not None:
            page.sync()
        self._sync_bar()

    def _refresh_parts(self) -> None:
        page = self.visible_page()
        if page is not None:
            for part in page.made_parts().values():
                part.tick()

    def apply_look(self) -> None:
        for page in (*self.pages.values(), *([self.results] if self.results else [])):
            apply_scrolling(self.win.settings, page.scrollDelagate, page)

    def delegates(self) -> list:
        page = self.visible_page()
        return [page.scrollDelagate] if page is not None else [self.look.scrollDelagate]

    # -- changes ---------------------------------------------------------------------------
    def change(self, key: str, value: Any) -> None:
        """A control was used: ask where it matters, then save. What has a Save button only waits for it."""
        win, s, t = self.win, self.win.settings, self.t
        if sf.waits(key):
            self.drafts[key] = value
            self.sync()
            return
        old = getattr(s, key)
        if key == "ai_control" and value and not ask(win, t("ai_control_confirm")):
            self.sync()
            return
        if key == "boom_phone" and value and not ask(win, t("boom_phone_ask")):
            self.sync()
            return
        if key == "mkt_days" and value == 1 and old != 1 and not ask(win, market_daily_ask(t)):
            self.sync()
            return
        if key == "mh_on" and value and not old:        # says what it takes and asks before anything starts
            self.group_page("cache").parts()["market_history"].start()
            self.sync()
            return
        if key.startswith(("inventory_", "market_sell_")):       # asks before history is lost, and starts the logbook at once
            win.inventory.panel.change(key, value)
        else:
            win.set_option(key, value)
        if key == "language" and value and not language_files.available(value):
            tell(win, t("lang_fetching", name=LANGUAGE_NAMES[value]))        # part_languages.news says when it is here
        elif key == "language" and value != old and Translator(value).language != t.language:
            tell(win, Translator(value)("language_restart"))
        self.sync()
