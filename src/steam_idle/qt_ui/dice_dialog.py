"""The dice "What do I play today?": choices on the left, the die and the drawn game on the right.

What may come up and how it is drawn is in :mod:`steam_idle.game_dice`, the facts come from :mod:`steam_idle.dice_desk`.
"""
from __future__ import annotations

import contextlib
import io
import random
import webbrowser
from typing import Any, Callable, Optional

from PySide6.QtCore import QDateTime, QLocale, QPointF, QRectF, QSize, Qt, QTimer, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, ComboBox, FluentIcon as FIF, MessageBoxBase, PrimaryPushButton,
                                PushButton, RoundMenu, ScrollArea, StrongBodyLabel, SubtitleLabel, ToolButton, themeColor)

from .. import collection_rules as cr, dlc_sets, game_dice as gd, hidden_games
from ..collection_extras import Run
from ..dice_desk import Desk
from ..rank_engine import played_now
from ..i18n import decimal_comma, steam_language
from ..library import Game
from . import playlists_dialog
from .collections_dialog import CondLine
from .common import IntBox, apply_scrolling, flow_row, guard_wheel, in_background, locale_of, mnemonic_safe, plain, tell
from .list_pictures import read_picture
from .side_panel import CheckLine, Fold, PickDialog, name_of
from .tool_dialogs import ToolDialog, show

INSTALL_LINK = "steam://install/{}"
STORE_LINK = "https://store.steampowered.com/app/{}/"
PICTURE = QSize(414, 194)
SPIN_MS, TICK_MS = 1200, 40
PIPS = {1: (4,), 2: (0, 8), 3: (0, 4, 8), 4: (0, 2, 6, 8), 5: (0, 2, 4, 6, 8), 6: (0, 2, 3, 5, 6, 8)}     # of a 3 x 3 grid


class Die(QWidget):
    """A die that tumbles while the program thinks, and at least for a moment."""
    landed = Signal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.face, self.angle, self._left, self._held = 5, 0.0, 0, False
        self.setFixedSize(96, 96)
        self.timer = QTimer(self, interval=TICK_MS)
        self.timer.timeout.connect(self._tick)

    @property
    def rolling(self) -> bool:
        return self.timer.isActive()

    def hold(self) -> None:
        """Tumble until :meth:`land`."""
        self._held = True
        self.timer.start()

    def land(self, face: int, after: int) -> None:
        self._held, self._left, self._face = False, after, face
        if after > 0:
            self.timer.start()
        else:
            self._rest()

    def stop(self) -> None:
        self.timer.stop()
        self._held, self.angle = False, 0.0
        self.update()

    def _rest(self) -> None:
        self.stop()
        self.face = self._face
        self.landed.emit()

    def _tick(self) -> None:
        if not self._held:
            self._left -= TICK_MS
            if self._left <= 0:
                self._rest()
                return
        slow = 1.0 if self._held else max(0.15, self._left / SPIN_MS)
        self.angle = (self.angle + 34 * slow) % 360
        if random.random() < 0.5 * slow:
            self.face = random.randint(1, 6)
        self.update()

    def paintEvent(self, _event) -> None:  # noqa: N802
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.translate(self.width() / 2, self.height() / 2)
        p.rotate(self.angle)
        side = min(self.width(), self.height()) / 1.5
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(themeColor())
        p.drawRoundedRect(QRectF(-side / 2, -side / 2, side, side), side / 6, side / 6)
        p.setBrush(QColor("#1b1b1b" if themeColor().lightnessF() > 0.5 else "#ffffff"))
        for spot in PIPS[self.face]:
            p.drawEllipse(QPointF((spot % 3 - 1) * side / 3.6, (spot // 3 - 1) * side / 3.6), side / 11, side / 11)
        p.end()


class OwnConds(MessageBoxBase):
    """Own conditions, the same as in the collection rules."""

    def __init__(self, win, text: Any, opts: dict) -> None:
        super().__init__(win)
        self.win, self.t, self.text = win, win.t, text
        self.lines: list[CondLine] = []
        self.conds: list[dict] = []
        self.viewLayout.addWidget(SubtitleLabel(plain(self.t("dice_own")), self))
        self.match = ComboBox(self)
        self.match.addItems([self.t("cr_match_all"), self.t("cr_match_any")])
        self.match.setCurrentIndex(int(opts["dice_match"] == "any"))
        guard_wheel(self.match)
        line = QHBoxLayout()
        line.addWidget(BodyLabel(self.t("cr_match"), self))
        line.addWidget(self.match, 1)
        self.viewLayout.addLayout(line)
        area = ScrollArea(self)
        area.setWidgetResizable(True)
        inner = QWidget(area)
        self.rows = QVBoxLayout(inner)
        self.rows.setContentsMargins(0, 0, 8, 0)
        self.empty = CaptionLabel(self.t("cr_no_conds"), inner)
        self.rows.addWidget(self.empty)
        self.rows.addStretch(1)
        area.setWidget(inner)
        area.enableTransparentBackground()       # only works once the content is there
        apply_scrolling(win.settings, area.scrollDelagate, area)
        self.viewLayout.addWidget(area, 1)
        more = PushButton(plain(self.t("cr_add_cond")), self)
        more.clicked.connect(lambda _c=False: self.add({"f": "genre", "op": "is", "v": []}))
        self.viewLayout.addWidget(more, 0, Qt.AlignmentFlag.AlignLeft)
        self.note = CaptionLabel("", self)
        self.note.setWordWrap(True)
        self.viewLayout.addWidget(self.note)
        self.yesButton.setText(plain(self.t("save_button")))
        self.cancelButton.setText(plain(self.t("schedule_cancel")))
        self.widget.setFixedSize(min(820, win.width() - 60), min(520, win.height() - 60))
        for cond in opts["dice_conds"]:
            self.add(cond)

    def add(self, cond: dict) -> None:
        if len(self.lines) >= cr.MAX_CONDS:
            return
        line = CondLine(self, cond)
        line.removed.connect(self.drop)
        self.lines.append(line)
        self.rows.insertWidget(self.rows.count() - 1, line)
        self.empty.hide()

    def drop(self, line: CondLine) -> None:
        self.lines.remove(line)
        line.hide()
        line.deleteLater()
        self.empty.setVisible(not self.lines)

    def validate(self) -> bool:
        conds = [line.read() for line in self.lines]
        if None in conds:
            self.note.setText(self.t("cr_err_cond", n=conds.index(None) + 1))
            return False
        self.conds = [c for c in conds if c]
        return True


class DiceDialog(ToolDialog):
    said = Signal(str)          # from the worker's thread

    def __init__(self, win, desk: Desk) -> None:
        super().__init__(win, "dice_title", "dice_hint", 1040, 740)
        self.desk, self.text = desk, desk.text
        self.run: Optional[Run] = None
        self.drawn: list[Game] = []
        self.current: Optional[Game] = None
        self.locale_ = locale_of(self.t.language)
        self.later = QTimer(self, singleShot=True, interval=250)
        self.later.timeout.connect(self.count)
        self.look = QTimer(self, singleShot=True)
        self.look.timeout.connect(self._picture)
        self._looks = 0
        body = QHBoxLayout()
        body.setSpacing(20)
        body.addWidget(self._choices(), 0)
        body.addLayout(self._result(), 1)
        self.viewLayout.addLayout(body, 1)
        self.viewLayout.addWidget(self.status)
        self.roll_btn = self.button("dice_roll", self.roll, primary=True)
        self.roll_btn.setEnabled(False)
        self.said.connect(self.status.setText)
        self.die.landed.connect(self._landed)
        win.pictures.changed.connect(self._picture)
        self.stoppable("dice", self.stop, lambda: self.run is not None)
        self.status.setText(self.t("dice_loading"))
        in_background(win, desk.load, self._loaded)

    # -- the choices -----------------------------------------------------------------------------
    @property
    def opts(self) -> dict:
        return gd.options_from(self.s)

    def _set(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.later.start()

    def _choices(self) -> QWidget:
        area = ScrollArea(self)
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setFixedWidth(400)
        inner = QWidget(area)
        lay = QVBoxLayout(inner)
        lay.setContentsMargins(0, 0, 14, 0)
        lay.setSpacing(6)
        t, opts, egal = self.t, self.opts, self.t("ss_tri_any")
        self.boxes: dict[str, QWidget] = {}
        self._combo(lay, "dice_state", t("dice_state"), [t(f"dice_state_{s}") for s in gd.STATES])
        self._combo(lay, "dice_players", t("dice_players"), [egal, *(t(f"dice_players_{p}") for p in gd.PLAYERS if p != gd.ANY)])
        self._combo(lay, "dice_installed", name_of(t, "coll_installed"), [egal, t("cr_op_yes"), t("cr_op_no")])
        self.genres = PushButton("", inner)
        self.genres.clicked.connect(lambda _c=False: self.pick_genres())
        self._line(lay, name_of(t, "cr_f_genre"), self.genres)
        self._number(lay, "dice_time", t("dice_time"), egal)
        self._number(lay, "dice_reviews", t("dice_reviews"), egal, 5)
        self._number(lay, "dice_count", t("dice_count"))
        more = Fold(name_of(t, "pace_advanced"), inner)
        more.toggled.connect(more.set_open)
        self.more = more
        lay.addWidget(more)
        self._combo(more.lay, "dice_weight", t("dice_weight"), [t(f"dice_weight_{w}") for w in gd.WEIGHTS])
        self._number(more.lay, "dice_time_from", t("dice_time_from"), egal)
        for key in ("dice_new_hours", "dice_rest_days", "dice_repeat"):
            self._number(more.lay, key, t(key))
        for key in gd.SWITCHES:
            box = CheckLine(t(key), more.body)
            box.show_value(opts[key])
            box.changed.connect(lambda on, k=key: self._set(k, on))
            self.boxes[key] = box
            more.lay.addWidget(box)
            if key == "dice_demos":             # v4.0.6: a demo that is really played counts for Steam
                note = CaptionLabel(t("demo_warn_dice"), more.body)
                note.setWordWrap(True)
                note.setTextColor("#b3261e", "#ff9c94")
                note.setVisible(bool(opts[key]))
                box.changed.connect(note.setVisible)
                more.lay.addWidget(note)
        self.own_btn, self.never_btn, self.forget_btn = (PushButton("", more.body) for _i in range(3))
        for btn, fn in ((self.own_btn, self.edit_conds), (self.never_btn, self.edit_never), (self.forget_btn, self.forget)):
            btn.clicked.connect(lambda _c=False, f=fn: f())
            more.lay.addWidget(btn)
        lay.addStretch(1)
        area.setWidget(inner)
        area.enableTransparentBackground()       # only works once the content is there
        apply_scrolling(self.s, area.scrollDelagate, area)
        self._names()
        return area

    def _line(self, lay: QVBoxLayout, text: str, part: QWidget) -> None:
        line = QHBoxLayout()
        label = BodyLabel(text, self)
        label.setWordWrap(True)
        part.setAccessibleName(text)
        part.setFixedWidth(165)
        line.addWidget(label, 1)
        line.addWidget(part)
        lay.addLayout(line)

    def _combo(self, lay: QVBoxLayout, key: str, text: str, names: list[str]) -> None:
        values, box = gd.CHOICES[key], ComboBox(self)
        box.addItems(names)
        box.setCurrentIndex(values.index(self.opts[key]))
        guard_wheel(box)
        box.currentIndexChanged.connect(lambda i: self._set(key, values[max(0, i)]))
        self.boxes[key] = box
        self._line(lay, text, box)

    def _number(self, lay: QVBoxLayout, key: str, text: str, zero: str = "", step: int = 1) -> None:
        box = IntBox(self)
        _default, low, high = gd.LIMITS[key]
        box.setRange(int(low), int(high))
        box.setSingleStep(step)
        if zero:
            box.setSpecialValueText(zero)
        box.setValue(self.opts[key])
        box.valueChanged.connect(lambda v: self._set(key, int(v)))
        self.boxes[key] = box
        self._line(lay, text, box)

    def _names(self) -> None:
        """What the buttons say about their choices."""
        opts, t = self.opts, self.t
        names = ", ".join(self.text.value("genre", g) for g in opts["dice_genres"])
        self.genres.setText(mnemonic_safe(self.genres.fontMetrics().elidedText(names, Qt.TextElideMode.ElideRight, 130))
                            or t("ss_tri_any"))
        self.genres.setToolTip(names)
        self.own_btn.setText(mnemonic_safe(f"{t('dice_own')} ({len(opts['dice_conds'])}) …"))
        self.never_btn.setText(mnemonic_safe(f"{t('dice_never_list')} ({len(opts['dice_never'])}) …"))
        self.never_btn.setEnabled(bool(opts["dice_never"]))
        self.forget_btn.setText(mnemonic_safe(f"{t('dice_forget')} ({len(opts['dice_last'])})"))
        self.forget_btn.setEnabled(bool(opts["dice_last"]))

    def _pick(self, title: str, entries: list[tuple[int, str]], chosen: list[int]) -> Optional[list[int]]:
        dialog = PickDialog(title, sorted(entries, key=lambda e: e[1].casefold()), chosen, self.win,
                            name_of(self.t, "achv_search") + " …", "OK", plain(self.t("schedule_cancel")))
        return dialog.chosen() if dialog.exec() else None

    def pick_genres(self) -> None:
        found = self._pick(name_of(self.t, "cr_f_genre"), [(g, self.text.value("genre", g)) for g in cr.GENRES], self.opts["dice_genres"])
        if found is not None:
            self._set("dice_genres", found)
            self._names()

    def edit_never(self) -> None:
        """Unticked games may come up again."""
        names, never = {g.appid: g.name for g in self.desk.steam_games}, self.opts["dice_never"]
        found = self._pick(self.t("dice_never_list"), [(a, names.get(a, f"#{a}")) for a in never], never)
        if found is not None:
            self._set("dice_never", found)
            self._names()

    def edit_conds(self) -> None:
        dialog = OwnConds(self.win, self.text, self.opts)
        if dialog.exec():
            self._set("dice_match", "any" if dialog.match.currentIndex() else "all")
            self._set("dice_conds", dialog.conds)
            self._names()

    def forget(self) -> None:
        self._set("dice_last", [])
        self._names()

    # -- the result --------------------------------------------------------------------------------
    def _result(self) -> QVBoxLayout:
        t, col = self.t, QVBoxLayout()
        col.setSpacing(8)
        self.die = Die(self)
        col.addWidget(self.die, 0, Qt.AlignmentFlag.AlignHCenter)
        self.picture = QLabel(self)
        self.picture.setFixedSize(PICTURE)
        self.picture.setAlignment(Qt.AlignmentFlag.AlignCenter)
        col.addWidget(self.picture, 0, Qt.AlignmentFlag.AlignHCenter)
        self.name = SubtitleLabel("", self)
        self.facts = BodyLabel("", self)
        for label in (self.name, self.facts):
            label.setTextFormat(Qt.TextFormat.PlainText)
            label.setWordWrap(True)
            label.setAlignment(Qt.AlignmentFlag.AlignHCenter)
            col.addWidget(label)
        self.deeds = QWidget(self)
        line = QHBoxLayout(self.deeds)
        line.setContentsMargins(0, 4, 0, 4)
        self.play_btn = PrimaryPushButton(FIF.PLAY, "", self.deeds)
        self.play_btn.clicked.connect(lambda _c=False: self.play())
        store = PushButton(FIF.SHOPPING_CART, plain(t("dlcs_open_store")), self.deeds)
        store.clicked.connect(lambda _c=False: self.current and webbrowser.open(STORE_LINK.format(self.current.appid)))
        self.never_now = PushButton(FIF.REMOVE_FROM, plain(t("dice_never")), self.deeds)
        self.never_now.clicked.connect(lambda _c=False: self.never())
        self.more_btn = ToolButton(FIF.MORE, self.deeds)
        self.more_btn.setAccessibleName(name_of(t, "pace_advanced"))
        self.more_btn.clicked.connect(lambda _c=False: self.menu().exec(
            self.more_btn.mapToGlobal(self.more_btn.rect().bottomLeft())))
        line.addStretch(1)
        for btn in (self.play_btn, store, self.never_now, self.more_btn):
            line.addWidget(btn)
        line.addStretch(1)
        col.addWidget(self.deeds)
        self.others_title = StrongBodyLabel(t("dice_others"), self)
        col.addWidget(self.others_title)
        self.others = QWidget(self)
        self.others_row = flow_row()
        self.others.setLayout(self.others_row)
        col.addWidget(self.others)
        col.addStretch(1)
        self._show(None)
        return col

    def _show(self, game: Optional[Game]) -> None:
        self.current = game
        for part in (self.picture, self.deeds):
            part.setVisible(game is not None)
        self.look.stop()
        self.picture.clear()
        for w in (self.others_title, self.others):
            w.setVisible(game is not None and len(self.drawn) > 1)
        while self.others_row.count():
            self.others_row.takeAt(0).deleteLater()
        if game is None:
            self.name.setText("")
            self.facts.setText("")
            return
        for g in self.drawn:
            if g is not game:
                btn = PushButton(mnemonic_safe(self.fontMetrics().elidedText(g.name, Qt.TextElideMode.ElideRight, 220)), self.others)
                btn.setToolTip(g.name)
                btn.clicked.connect(lambda _c=False, g=g: self._show(g))
                self.others_row.addWidget(btn)
                btn.show()
        card = gd.card(game, self.desk.facts(self.opts))
        self.name.setText(card.name)
        self.facts.setText("\n".join(self._facts(card)))
        self.play_btn.setText(plain(self.t("dice_play" if card.installed else "dice_install")))
        self._looks = 0
        self._picture()

    def _hours(self, value: float) -> str:
        text = (f"{value:.1f}" if value < 100 else f"{value:.0f}").removesuffix(".0")
        return text.replace(".", ",") if decimal_comma(self.t.language) else text

    def _facts(self, card: gd.Card) -> list[str]:
        t = self.t
        lines = [t("dice_played", h=self._hours(card.hours))]
        if card.played:
            day = QDateTime.fromSecsSinceEpoch(int(card.played)).date()
            lines[0] += " · " + t("dice_last_played", day=self.locale_.toString(day, QLocale.FormatType.ShortFormat))
        more = []
        if card.beat:
            more.append(t("dice_beat", h=self._hours(card.beat)))
        if card.reviews is not None:
            more.append(t("dice_liked", p=card.reviews))
        lines += [" · ".join(more), ", ".join(self.text.value("genre", g) for g in card.genres[:5])]
        return [line for line in lines if line]

    def _picture(self) -> None:
        """The picture from the database; one that is missing is looked for, unless pictures are off."""
        if self.closed or self.current is None or not self.picture.pixmap().isNull():
            return
        appid, archive, ratio = self.current.appid, self.win.live.engine.store_pictures, self.devicePixelRatioF()

        def read() -> Any:
            data = archive.read(appid)
            return read_picture(data, PICTURE * ratio) if data else None

        def done(image: Any) -> None:
            if self.closed or self.current is None or self.current.appid != appid:
                return
            if image is not None and not isinstance(image, Exception) and not image.isNull():
                pix = QPixmap.fromImage(image)
                pix.setDevicePixelRatio(ratio)
                self.picture.setPixmap(pix)
            elif self.win.pictures.on and self._looks < 4:
                if not self._looks:
                    self.win.pictures.finder.want([appid])
                self._looks += 1
                self.look.start(1000 * self._looks)
        in_background(self.win, read, done)

    # -- what to do with it ------------------------------------------------------------------------
    def play(self) -> None:
        if self.current is not None:
            here = self.current.appid in self.desk.facts(self.opts).installed
            QDesktopServices.openUrl(QUrl((dlc_sets.RUN_LINK if here else INSTALL_LINK).format(self.current.appid)))

    def menu(self) -> RoundMenu:
        menu, game = RoundMenu(parent=self), self.current
        if game is None:
            return menu

        def item(icon: Any, key: str, fn: Callable[[], Any]) -> None:
            action = Action(icon, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)
        item(FIF.PLAY, "lib_ctx_start_playtime", lambda: self.win.live.start_single("playtime", game.appid))
        item(FIF.CERTIFICATE, "lib_ctx_ach_view", lambda: self.win.open_achievements(game.appid, game.name))
        menu.addMenu(playlists_dialog.menu(self.win, menu, game.appid))
        return menu

    def never(self) -> None:
        if self.current is None:
            return
        gone = self.current
        self._set("dice_never", [*self.opts["dice_never"], gone.appid])
        self._names()
        self.drawn = [g for g in self.drawn if g is not gone]
        self._show(self.drawn[0] if self.drawn else None)

    # -- the throw ---------------------------------------------------------------------------------
    def _loaded(self, answer: Any) -> None:
        if self.closed:
            return
        if isinstance(answer, Exception):
            self.status.setText(str(answer) or answer.__class__.__name__)
            return
        self.roll_btn.setEnabled(True)
        self.count()

    def count(self) -> None:
        """How many games fit, as far as this is known."""
        if self.closed or not self.desk.ready or self.run is not None or self.die.rolling:
            return
        opts = self.opts
        n, open_ = len(self.desk.pool(opts)), self.desk.store_missing or bool(self.desk.todo(opts))
        lines = [self.t("dice_fit_more" if open_ else "dice_fit" if n else "dice_none", n=n)]
        if self.desk.needs_key(opts):
            lines.append(self.t("ss_facts_no_key"))
        self.status.setText("\n".join(lines))

    def roll(self) -> None:
        if self.run is not None:
            self.stop()
            return
        if not self.desk.ready or self.die.rolling:
            return
        self.drawn = []
        self._show(None)
        opts = self.opts
        if opts["dice_animate"]:
            self.die.hold()
        if not self.desk.store_missing and not self.desk.todo(opts):
            self._throw()
            return
        run = self.run = Run({})
        self.roll_btn.setText(mnemonic_safe(plain(self.t("xt_stop"))))
        self.status.setText(self.t("dice_loading"))

        def moved(text: str) -> None:
            with contextlib.suppress(RuntimeError):      # the dialog is gone
                self.said.emit(text)

        def done(answer: Any) -> None:
            self.run = None
            if self.closed:
                return
            self.roll_btn.setText(mnemonic_safe(plain(self.t("dice_roll"))))
            if run.stopped or isinstance(answer, Exception):
                self.die.stop()
                self.count()
                if not run.stopped:
                    self.status.setText(str(answer) or answer.__class__.__name__)
                return
            self._throw()
        in_background(self.win, lambda: self.desk.fetch(opts, run, steam_language(self.t.language), moved), done)

    def _throw(self) -> None:
        opts = self.opts
        self.drawn = gd.roll(self.desk.pool(opts), opts, self.desk.facts(opts))
        if self.drawn:
            self._set("dice_last", gd.remember(opts["dice_last"], self.drawn))
        self._names()
        self.roll_btn.setEnabled(False)
        self.die.land(random.randint(1, 6), SPIN_MS if opts["dice_animate"] and self.drawn else 0)

    def _landed(self) -> None:
        self.roll_btn.setEnabled(True)
        self._show(self.drawn[0] if self.drawn else None)
        self.count()

    def stop(self) -> None:
        if self.run is not None:
            self.run.halt()

    def on_close(self) -> None:
        self.stop()
        self.die.stop()
        self.later.stop()
        self.look.stop()


def open_dice(win) -> None:
    engine = win.live.engine
    if not engine.games:
        tell(win, win.t("coll_need_games"), error=True)
        return
    desk = Desk(win.settings, win.t, hidden_games.shown(played_now(engine), win.settings, hidden_games.TOOLS), lambda: engine.tags,
                engine.catalog.apps if engine.catalog is not None else {}, win.store_facts)
    show(DiceDialog(win, desk))
