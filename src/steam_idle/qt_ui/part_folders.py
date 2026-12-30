"""Settings group "Folders" (v1.8.3): every folder in one table, moved after one question. See :mod:`folder_desk`."""
from __future__ import annotations

import contextlib
import io
import threading
from typing import Any, Callable, Optional

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import QApplication, QLabel, QProgressBar, QVBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import BodyLabel, FluentIcon as FIF, MessageBox, ProgressBar, PushButton, StrongBodyLabel

from .. import config as cfg, folder_desk as fd, folder_merge, folder_move as fm, update_auto, window_choice, window_memory
from ..cache_manager import describe_bytes
from .background import monitors, window_file
from .common import ask, mnemonic_safe, plain, show_path, tell
from .part_base import Part
from .part_cache import three_answers


class _Later(QObject):
    """Runs a call from another thread in the thread of the window."""
    run = Signal(object)

    def __init__(self, parent: QObject) -> None:
        super().__init__(parent)
        self.run.connect(lambda call: call(), Qt.ConnectionType.QueuedConnection)


class FoldersPart(Part):
    def build(self) -> None:
        self._later = _Later(self)
        self.desk = fd.Desk(lambda: self.s, cfg.save_settings, self._later.run.emit,
                            lambda on: self.win.live.engine.store_pictures.hold(on))
        self.rows: dict[str, tuple[StrongBodyLabel, Any, BodyLabel]] = {}
        self.choosers: list[PushButton] = []
        for place in fm.PLACES:
            name = StrongBodyLabel(self)
            name.setWordWrap(True)
            self.lay.addWidget(name)
            path = self.note()
            new = BodyLabel(self)
            new.setWordWrap(True)
            new.setTextColor("#4f7a00", "#a4d007")
            self.lay.addWidget(new)
            self.row(self._chooser("fold_new", lambda p=place: self.browse(p), FIF.FOLDER_ADD),
                     self._chooser("cache_dir_default_btn", lambda p=place: self._do(self.desk.standard, p)),
                     self.button("storage_open", lambda p=place: self._open(p), FIF.FOLDER))
            if place == fm.DATA:
                self.row(*(self._chooser("storage_" + mode, lambda v=target: self._do(self.desk.target, fm.DATA, v))
                           for target, mode in ((fm.APPDATA, "appdata"), (fm.LOCAL, "local"))))
            self.rows[place] = (name, path, new)
        self.row(self._chooser("fold_all", self._all, FIF.FOLDER_ADD),
                 self._chooser("fold_all_standard", lambda: self._do(self.desk.all_in_one, "")))
        self.row(self._chooser("fold_connect", self.connect_folder, FIF.LINK))
        self.note(self.t("fold_connect_hint"))
        self.apply = self.button("fold_apply", self.confirm, FIF.ACCEPT, primary=True)
        self.discard = self.button("fold_discard", self._stop)
        self.row(self.apply, self.discard)
        self.line = self.note()
        self.bar = ProgressBar(self)
        self.bar.setRange(0, 1000)
        self.bar.hide()
        self.lay.addWidget(self.bar)
        self._clock = QTimer(self, interval=150)
        self._clock.timeout.connect(self._progress)

    def _chooser(self, key: str, fn: Callable[[], object], icon=None) -> PushButton:
        b = self.button(key, fn, icon)
        self.choosers.append(b)
        return b

    # -- showing ---------------------------------------------------------------------------
    def sync(self) -> None:
        self.show_rows()
        if not self.desk.busy:
            self.desk.count(self.show_rows)

    def show_rows(self) -> None:
        busy = self.desk.busy
        for row in self.desk.rows():
            name, path, new = self.rows[row.place]
            files, size = self.desk.sizes.get(row.place, (0, 0))
            name.setText(self.t("fold_" + row.place) + (f"  ·  {describe_bytes(size)}" if files else ""))
            self.say(path, row.path + (" " + self.t("fold_is_standard") if row.default else ""))
            self.say(new, "→ " + row.target if row.target else "")
        for b in self.choosers:
            b.setEnabled(not busy)
        self.apply.setEnabled(bool(self.desk.targets) and not self.desk.error and not busy)
        self.discard.setEnabled(bool(self.desk.targets) or busy)
        self.discard.setText(mnemonic_safe(plain(self.t("fold_cancel" if busy else "fold_discard"))))
        self.bar.setVisible(busy)
        if not busy:
            self.say(self.line, self.desk.error_text(self.t))

    def _progress(self) -> None:
        mover = self.desk.mover
        if mover is None:
            self._clock.stop()
            return
        self.say(self.line, fd.progress_text(self.t, mover.progress))
        self.bar.setValue(round(1000 * mover.progress.share))

    # -- choosing --------------------------------------------------------------------------
    def _do(self, call: Callable[..., None], *args: Any) -> None:
        call(*args)
        self.show_rows()

    def browse(self, place: str) -> None:
        folder = self.pick_folder("fold_" + place, str(fm.current(place, self.s)))
        if folder:
            self._do(self.desk.choose, place, folder)

    def _all(self) -> None:
        folder = self.pick_folder("fold_all", str(cfg.DATA_DIR))
        if folder:
            self._do(self.desk.all_in_one, folder)

    def _stop(self) -> None:
        if self.desk.busy:
            self.desk.cancel()
        else:
            self._do(self.desk.discard)

    def _open(self, place: str) -> None:
        show_path(self.win, fm.nearest(place, self.s))

    # -- moving ----------------------------------------------------------------------------
    def _tied_up(self) -> bool:
        live = self.win.live
        return live.tied_up() or live.free_state() == update_auto.FREE_BUSY

    def confirm(self) -> None:
        t, title = self.t, plain(self.t("fold_title"))
        self.win.flush()          # a change that waits for its save belongs into the old folder's file
        try:
            plan = self.desk.plan()
        except fm.MoveError as exc:
            tell(self.win, fd.error_text(t, exc), error=True, title=title)
            return
        engine = self.win.live.engine
        if engine.account_busy or engine.account_moved() or engine.save_guard.running or engine.shot_guard.running or (plan.restart and self._tied_up()):
            tell(self.win, t("fold_busy"), error=True, title=title)
            return
        if plan.taken():
            both = self._three_ways(fd.merge_question(t, plan))
            if both is None:
                return
            if both:
                self._join(lambda: self.desk.merge(plan))
                return
            use = self._three_ways(fd.taken_text(t, plan))
            if use is None:
                return
            plan.answer(fm.ADOPT if use else fm.REPLACE)
        if ask(self.win, self.desk.question(t, plan), title):
            self._start(plan)

    def connect_folder(self) -> None:
        folder = self.pick_folder("fold_connect", str(cfg.DATA_DIR.parent))
        if folder:
            self.win.flush()
            self._join(lambda: self.desk.connect(folder))

    def _join(self, look: Callable[[], tuple[fm.Plan, folder_merge.Found]]) -> None:
        """Say what was found, then merge."""
        t, title = self.t, plain(self.t("fold_title"))
        try:
            plan, found = look()
        except fm.MoveError as exc:
            tell(self.win, fd.error_text(t, exc), error=True, title=title)
            return
        engine = self.win.live.engine
        if engine.account_busy or engine.account_moved() or engine.save_guard.running or engine.shot_guard.running or (plan.restart and self._tied_up()):
            tell(self.win, t("fold_busy"), error=True, title=title)
            return
        if ask(self.win, fd.connect_text(t, plan, found), title):
            self._start(plan)

    def _start(self, plan: fm.Plan) -> None:
        self.desk.start(plan, self._done)
        self.show_rows()
        self._clock.start()

    def _three_ways(self, text: str) -> Optional[bool]:
        """True = the first answer of the question, False = the second one, None = change nothing."""
        yes, no, cancel = three_answers(text)
        box = MessageBox(plain(self.t("fold_title")), text, self.win)
        box.yesButton.setText(yes)
        box.cancelButton.setText(cancel)
        other = PushButton(no, box.buttonGroup)
        other.clicked.connect(lambda _c=False: box.done(2))
        box.buttonLayout.insertWidget(1, other, 1, Qt.AlignmentFlag.AlignVCenter)
        return {1: True, 2: False}.get(box.exec())

    def _done(self, result: Any) -> None:
        t, title = self.t, plain(self.t("fold_title"))
        self._clock.stop()
        if result == fd.RESTART:
            if self.win.stopper.quitting:
                return                           # the next start finishes it
            if self._tied_up():                  # started while we copied
                tell(self.win, t("fold_busy"), error=True, title=title)
                self.desk.give_up()
                self.show_rows()
                return
            self.say(self.line, t("fold_wait"))
            self.log(t("fold_wait"))
            self.win.updates.restart(window_choice.restart_command(), card=False)
            return
        self.sync()
        if isinstance(result, fm.MoveError):
            self.done(fd.error_text(t, result), error=True, title=title)
        else:
            self.done(fd.result_text(t, result), error=bool(result.left), title=title)


def finish_move(app: QApplication) -> Optional[fm.Result]:
    """Before the window is built: finish a move of the settings or caches, with a word of comfort if it takes long."""
    latest: list[fm.Progress] = [fm.Progress()]
    out: list[Any] = []
    saved = window_memory.load(window_file())       # the file with the place of the window moves along

    def report(p: fm.Progress) -> None:
        latest[0] = p

    worker = threading.Thread(target=lambda: out.append(fd.finish_at_start(report)), name="folder-move")
    worker.start()
    worker.join(0.4)
    if worker.is_alive():
        t = fd.start_texts()
        box = QWidget(None, Qt.WindowType.Window | Qt.WindowType.CustomizeWindowHint | Qt.WindowType.WindowTitleHint)
        box.setWindowTitle(plain(t("fold_title")))      # without a close button: it is about their files
        lay = QVBoxLayout(box)
        lay.setContentsMargins(24, 20, 24, 20)
        bar, line = QProgressBar(box), QLabel(box)
        bar.setRange(0, 1000)
        bar.setTextVisible(False)
        line.setWordWrap(True)
        line.setMinimumHeight(48)
        for w in (QLabel(t("fold_wait"), box), bar, line):
            lay.addWidget(w)
        box.setFixedWidth(520)
        box.adjustSize()
        screens = monitors()
        if screens:
            over = window_memory.last_place(saved, screens)
            x, y, w, h = over
            size = box.size()
            box.move(*window_memory.keep_inside(x + (w - size.width()) // 2, y + (h - size.height()) // 2,
                                                size.width(), size.height(), over, screens))
        box.show()
        while worker.is_alive():
            bar.setValue(round(1000 * latest[0].share))
            line.setText(fd.progress_text(t, latest[0]))
            app.processEvents()
            worker.join(0.05)
        box.close()
        box.deleteLater()
    return out[0] if out else None
