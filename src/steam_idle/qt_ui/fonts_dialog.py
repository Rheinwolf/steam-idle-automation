"""The window "Fonts" (v3.6.1): find one among thousands, see it, use it, load it, read one's own folders.

Where fonts are and how they get here is in :mod:`steam_idle.font_store`, putting them into the window in :mod:`font_use`.
"""
from __future__ import annotations

import contextlib
import io
import threading
from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import QDateTime, QLocale, Qt, QTimer, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QFileDialog, QHBoxLayout

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (Action, BodyLabel, CaptionLabel, CheckBox, ComboBox, FluentIcon as FIF, LineEdit, PushButton, RoundMenu,
                                SearchLineEdit, SwitchButton, ToolButton)

from .. import config as cfg, font_files as ff, font_shuffle as fsh, font_store as fs
from ..cache_manager import describe_bytes
from ..i18n import TEXTS
from . import font_use
from .common import IntBox, ask, guard_wheel, in_background, locale_of, mnemonic_safe, open_path, plain, tell
from .font_dice import BACK_KEY
from .tables import Column, ListTable
from .tool_dialogs import ToolDialog, show

ROLE_TEXT = {fs.TEXT: "fonts_for_text", fs.TITLE: "fonts_for_title", fs.LIST: "fonts_for_list", fs.FIXED: "fonts_for_mono"}
MINE = "mine"
STAR = "★"
# more to try a font with than a sentence: does the zero look like an O, the one like an l?
FIGURES = "0O 1lI| 5S 2Z 8B 6b · 0123456789 · 1.234,56 € · 100 % · a@b.de"
# how each script calls itself, so nobody has to translate it
SCRIPT_NAMES = {
    "latin_ext": "Ąčęłńőřşž", "vietnamese": "Tiếng Việt", "greek": "Ελληνικά", "cyrillic": "Кириллица", "cyrillic_ext": "Українська",
    "arabic": "العربية", "urdu": "اردو", "hebrew": "עברית", "devanagari": "देवनागरी", "bengali": "বাংলা", "gurmukhi": "ਗੁਰਮੁਖੀ",
    "gujarati": "ગુજરાતી", "tamil": "தமிழ்", "telugu": "తెలుగు", "kannada": "ಕನ್ನಡ", "malayalam": "മലയാളം", "sinhala": "සිංහල", "thai": "ไทย",
    "lao": "ລາວ", "khmer": "ខ្មែរ", "myanmar": "မြန်မာ", "georgian": "ქართული", "armenian": "Հայերեն", "ethiopic": "ግዕዝ", "japanese": "日本語",
    "korean": "한국어", "chinese_s": "简体中文", "chinese_t": "繁體中文"}


class FontsDialog(ToolDialog):
    step = Signal(str)              # from the thread that loads
    shuffle_may = True              # v3.6.6: a new font may come while this window is open

    def __init__(self, win) -> None:
        super().__init__(win, "fonts_title", "fonts_hint", 1060, 860)
        t = self.t
        self.language, self.fonts, self.stopped = t.language, [], threading.Event()
        self.previews, self.busy, self.round = font_use.Previews(), False, 0
        self.role, self.search = ComboBox(self), SearchLineEdit(self)
        for role in fs.ROLES:
            self.role.addItem("")
        self.role.setMinimumWidth(330)
        self.role.currentIndexChanged.connect(lambda _i: self._chosen())
        self.usual = PushButton(plain(t("fonts_usual")), self)
        font_use.safe(self.usual)                       # stays readable, whatever somebody has chosen
        self.usual.clicked.connect(lambda _c=False: self.use_usual())
        self.folders_btn = PushButton(FIF.FOLDER, mnemonic_safe(plain(t("fonts_folders"))), self)
        self.folders_btn.clicked.connect(lambda _c=False: self.folder_menu().exec(self.folders_btn.mapToGlobal(self.folders_btn.rect().bottomLeft())))
        self.row(plain(t("fonts_use_for")), self.role, self.usual, self.folders_btn)

        self.kind, self.source, self.script = ComboBox(self), ComboBox(self), ComboBox(self)
        for box, first, keys in ((self.kind, "fonts_kind_all", [t("fonts_kind_" + k) for k in fs.KINDS]),
                                 (self.source, "fonts_from_all", [*(t("fonts_from_" + s) for s in fs.SOURCES), f"{STAR} {t('fonts_favourites')}"]),
                                 (self.script, "fonts_script_all", [t("fonts_script_mine"), *SCRIPT_NAMES.values()])):
            box.addItems([plain(t(first)), *(plain(k) for k in keys)])
            box.setMaxVisibleItems(12)
            box.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.setPlaceholderText(t("fonts_search"))
        self.search.setMinimumWidth(230)
        self._typing = QTimer(self, singleShot=True, interval=120)
        self._typing.timeout.connect(self.fill)
        self.search.textChanged.connect(lambda _x: self._typing.start())
        self.row(self.search, self.kind, self.source, self.script)

        self.table = ListTable((
            Column(t("fonts_col_name"), lambda f: f"{STAR} {f.family}" if self._starred(f) else f.family, 230, key=lambda f: f.family.casefold()),
            Column(t("fonts_col_look"), lambda f: f.family),
            Column(t("fonts_col_kind"), lambda f: t("fonts_kind_" + f.kind), 130),
            Column(t("fonts_col_from"), self._from, 210, key=lambda f: (fs.SOURCES.index(f.source), f.family.casefold())),
            Column(t("fonts_col_language"), lambda f: "✓" if ff.covers(f.scripts, self.language) else "", 120)),
            lambda f: f.key, t, self, search=False, multi=True)
        self.table.table.delegate.own_cells[1] = self.previews.paint
        self.table.apply_look(self.s)
        self.table.activated.connect(lambda _f: self.use())
        self.viewLayout.addWidget(self.table, 1)

        self.sample, self.pixels = LineEdit(self), IntBox(self)
        self.sample.setMaxLength(fsh.SAMPLE)
        self.sample.setText(self.s.font_sample or plain(t("fonts_sample")))
        self.sample.setPlaceholderText(t("fonts_sample_own"))
        self._writing = QTimer(self, singleShot=True, interval=250)
        self._writing.timeout.connect(self._sampled)
        self.sample.textChanged.connect(lambda _x: (self.show_one(), self._writing.start()))
        self.pixels.setRange(8, 72)
        self.pixels.setValue(self.s.font_sample_size)
        self.pixels.setFixedWidth(130)
        self.pixels.valueChanged.connect(lambda v: (self.win.set_option("font_sample_size", int(v)), self.show_one()))
        self.samples = ToolButton(FIF.MENU, self)
        self.samples.setToolTip(t("fonts_samples"))
        self.samples.setAccessibleName(t("fonts_samples"))
        self.samples.clicked.connect(lambda _c=False: self.sample_menu().exec(self.samples.mapToGlobal(self.samples.rect().bottomLeft())))
        self.in_list = CheckBox(mnemonic_safe(plain(t("font_sample_list"))), self)
        self.in_list.setChecked(self.s.font_sample_list)
        self.in_list.toggled.connect(lambda on: (self.win.set_option("font_sample_list", bool(on)), self._sampled()))
        line = QHBoxLayout()
        line.setSpacing(8)
        line.addWidget(self.sample, 1)
        line.addWidget(self.samples)
        line.addWidget(self.in_list)
        line.addWidget(self.pixels)
        self.viewLayout.addLayout(line)
        self.look = BodyLabel("", self)
        self.look.setWordWrap(True)
        self.look.setTextFormat(Qt.TextFormat.PlainText)
        self.look.setFixedHeight(84)
        self.look.setAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeading)
        self.viewLayout.addWidget(self.look)
        self.about = CaptionLabel("", self)
        self.about.setWordWrap(True)
        self.viewLayout.addWidget(self.about)
        self._shuffle_rows()
        self.viewLayout.addWidget(self.status)

        self.use_btn = self.button("fonts_use", self.use, primary=True)
        self.load_btn = self.button("fonts_load", self.load)
        self.delete_btn = self.button("fonts_delete", self.delete)
        self.star_btn = self.button("fonts_star", self.star)
        self._pick = QTimer(self, singleShot=True, interval=90)         # holding an arrow key does not open every font on the way
        self._pick.timeout.connect(self.show_one)
        self.table.table.selectionModel().selectionChanged.connect(lambda *_a: self._pick.start())
        self.table.shown.connect(self._pick.start)
        self.step.connect(self.status.setText)
        self._role_names()
        self._sampled()
        self._shuffled()
        self.read()

    def on_close(self) -> None:
        self.stopped.set()

    # -- the list ------------------------------------------------------------------------------------
    def _from(self, font: fs.Font) -> str:
        text = self.t("fonts_from_" + font.source)
        return f"{text} ({describe_bytes(font.size)})" if font.source == fs.WEB else text

    def read(self) -> None:
        """Everything there is. The folders are read in the background, the list is there at once."""
        self.known = fs.catalogue()
        if not self.s.font_web:
            self.known = [f for f in self.known if f.here]
        self.installed = font_use.installed()
        self.own: list[fs.Font] = []
        self._merge()
        self.status.setText(self.t("fonts_reading"))
        self.round += 1                 # an older round that is still reading other folders has nothing more to say
        now = self.round
        fs.changed()
        folders, skip = [*fs.roots(), *map(Path, self.s.font_folders)], fs.listed(self.known)
        kinds, index = {f.family.casefold(): f.kind for f in self.known}, Path(cfg.CACHE_DIR) / fs.INDEX_FILE
        in_background(self, lambda: fs.scan(folders, index, kinds, skip=skip, stop=lambda: self.stopped.is_set() or self.round != now),
                      lambda got: self._read(got, now))

    def _read(self, got: Any, number: int) -> None:
        if self.closed or number != self.round:
            return
        if isinstance(got, Exception):
            self.status.setText(str(got))
            return
        self.own, broken = got
        self._merge()
        if broken:
            self.win.live.engine.log("[fonts] " + self.t("fonts_broken", n=broken))      # skipped, nothing to worry about

    def _merge(self) -> None:
        self.fonts = fs.merge(self.known, self.own, self.installed)
        self.fill()

    def fill(self) -> None:
        kind, source, at = self.kind.currentIndex(), self.source.currentIndex(), self.script.currentIndex()
        starred = source > len(fs.SOURCES)
        words = self.search.text().casefold().split()
        script = list(SCRIPT_NAMES)[at - 2] if at > 1 else ""
        found = [f for f in self.fonts if fs.fits(f, words, fs.KINDS[kind - 1] if kind > 0 else "", fs.SOURCES[source - 1] if source > 0 and not starred else "", script)
                 and (at != 1 or ff.covers(f.scripts, self.language)) and (not starred or self._starred(f))]
        self.table.set_rows(found)
        self.status.setText(self.t("fonts_count", n=len(found), all=len(self.fonts)))

    # -- the chosen one ------------------------------------------------------------------------------
    def picked(self) -> list[fs.Font]:
        return self.table.selected()

    def show_one(self) -> None:
        if self.closed:
            return
        t, rows = self.t, self.picked()
        web = [f for f in rows if f.source == fs.WEB]
        one: Optional[fs.Font] = rows[0] if len(rows) == 1 else None
        self.use_btn.setEnabled(one is not None and not self.busy)
        self.use_btn.setText(mnemonic_safe(plain(t("fonts_load_use" if one and web else "fonts_use"))))
        self.load_btn.setEnabled(bool(web) and not self.busy)
        size = f" ({describe_bytes(sum(f.size for f in web))})" if web else ""
        self.load_btn.setText(mnemonic_safe(plain(t("fonts_load"))) + size)
        self.star_btn.setEnabled(bool(rows))
        self.star_btn.setText(mnemonic_safe(plain(t("fonts_unstar" if rows and all(map(self._starred, rows)) else "fonts_star"))))
        self.delete_btn.setEnabled(any(f.source == fs.LOADED for f in rows) and not self.busy)
        if one is None:
            self.look.setText("")
            self.about.setText("")
            return
        notes = []
        if one.source == fs.WEB:
            self.look.setFont(self.usual.font())
            self.look.setText(t("fonts_need_load"))
        else:
            name = font_use.register(one.family, one.files) if one.files else one.family
            font = QFont()
            font.setFamilies([name, *font_use.behind(self.language)])
            font.setPixelSize(self.pixels.value())
            self.look.setFont(font)
            self.look.setText(ff.sample(one.scripts, self.language, self.sample.text()) if one.scripts else self.sample.text())
        if one.scripts and not ff.covers(one.scripts, self.language):
            notes.append(t("fonts_gap"))
        if one.licence or one.copyright:
            notes.append(" · ".join(filter(None, (fs.LICENCE_NAMES.get(one.licence, one.licence), one.copyright))))
        self.about.setText("\n".join(notes))

    def _role_names(self) -> None:
        for i, role in enumerate(fs.ROLES):
            usual = "fonts_usual" if role in (fs.TEXT, fs.FIXED) else "fonts_same"
            self.role.setItemText(i, plain(f"{self.t(ROLE_TEXT[role])}: {getattr(self.s, role) or self.t(usual)}"))
        self.role.setText(self.role.itemText(self.role.currentIndex()))
        self._chosen()

    @property
    def role_key(self) -> str:
        return fs.ROLES[max(0, self.role.currentIndex())]

    def _chosen(self) -> None:
        self.usual.setEnabled(bool(getattr(self.s, self.role_key)))

    # -- buttons -------------------------------------------------------------------------------------
    def use(self) -> None:
        rows = self.picked()
        if len(rows) == 1 and not self.busy:
            if rows[0].source == fs.WEB:
                self._load(rows, then=self._use)
            else:
                self._use(rows[0])

    def _use(self, font: fs.Font) -> None:
        self.win.font_dice.home()               # who chooses one wants to see that one
        chosen = {getattr(self.s, r) for r in fs.ROLES if r != self.role_key} - {""}
        files = []
        for path in self.s.qt_font_files:
            try:
                mine = fs.clean_family(ff.read_font(path).family) in chosen
            except ff.NotAFont:
                continue
            except OSError:
                mine = bool(chosen)             # its drive is not plugged in: another role may still want it
            if mine:
                files.append(path)
        if font.source == fs.OWN:
            files += [str(p) for p in font.files]
        self.win.set_option("qt_font_files", fs.clean_paths(files))
        self.win.set_option(self.role_key, fs.clean_family(font.family))
        self._changed()

    def use_usual(self) -> None:
        self.win.font_dice.home()
        self.win.set_option(self.role_key, "")
        self._changed()

    def _changed(self) -> None:
        self._role_names()
        self.table.apply_look(self.s)
        self.show_one()

    # -- the test text and favourites (v3.6.6) ---------------------------------------------------------
    def _sampled(self) -> None:
        """Somebody has written another test text."""
        if self.closed:
            return
        text = self.sample.text().strip()
        kept = "" if text == plain(self.t("fonts_sample")) else text
        if kept != self.s.font_sample:
            self.win.set_option("font_sample", kept)
        shown = text if self.in_list.isChecked() else ""
        if shown != self.previews.sample:
            self.previews.sample = shown
            self.table.apply_look(self.s)

    def sample_menu(self) -> RoundMenu:
        menu = RoundMenu(parent=self)
        for key, text in (("fonts_sample_usual", plain(self.t("fonts_sample"))), ("fonts_sample_letters", fsh.alphabet(fsh.letters(TEXTS[self.language]))),
                          ("fonts_sample_figures", FIGURES)):
            action = Action(FIF.FONT, mnemonic_safe(plain(self.t(key))), menu)
            action.triggered.connect(lambda *_a, x=text[:fsh.SAMPLE]: self.sample.setText(x))
            menu.addAction(action)
        return menu

    def _starred(self, font: fs.Font) -> bool:
        return fs.clean_family(font.family) in self.s.font_favourites

    def star(self) -> None:
        rows = self.picked()
        self.win.font_dice.star([f.family for f in rows], not all(map(self._starred, rows)))

    # -- another font every now and then (v3.6.6) ------------------------------------------------------
    def _shuffle_rows(self) -> None:
        t, s = self.t, self.s
        self.shuffle = SwitchButton(self)
        self.shuffle.setOnText(t("font_shuffle"))
        self.shuffle.setOffText(t("font_shuffle"))
        self.every = self.number("font_shuffle_every", *fsh.EVERY)
        self.unit, self.pool = (self._choice(key, keys) for key, keys in (("font_shuffle_unit", fsh.UNITS), ("font_shuffle_from", fsh.SOURCES)))
        self.shuffle.setChecked(s.font_shuffle)
        self.shuffle.checkedChanged.connect(lambda on: self.win.set_option("font_shuffle", bool(on)))
        self.next_btn = PushButton(FIF.SYNC, mnemonic_safe(plain(t("fonts_shuffle_next"))), self)
        self.next_btn.clicked.connect(lambda _c=False: self.win.font_dice.roll())
        self.back_btn = PushButton(FIF.RETURN, mnemonic_safe(plain(t("fonts_shuffle_back"))), self)
        self.back_btn.clicked.connect(lambda _c=False: self.win.font_dice.home())
        self.back_btn.setToolTip(BACK_KEY)
        font_use.safe(self.back_btn)
        self.row(self.shuffle, t("font_shuffle_every"), self.every, self.unit, t("font_shuffle_from"), self.pool)
        self.now = CaptionLabel("", self)
        lay = self.row(self.next_btn, self.back_btn, self.now)
        lay.setStretchFactor(self.now, 1)
        self.win.font_dice.changed.connect(self._shuffled)

    def _choice(self, key: str, keys: tuple[str, ...]) -> ComboBox:
        box = ComboBox(self)
        box.addItems([plain(self.t(f"{key}_{k}")) for k in keys])
        box.setCurrentIndex(keys.index(getattr(self.s, key)))
        box.currentIndexChanged.connect(lambda i: self.win.set_option(key, keys[i]))
        guard_wheel(box)
        return box

    def _shuffled(self) -> None:
        """The shuffle has done something, or somebody has changed it, perhaps on a phone."""
        if self.closed:
            return
        s, dice = self.s, self.win.font_dice
        for box, show in ((self.shuffle, lambda: self.shuffle.setChecked(s.font_shuffle)), (self.every, lambda: self.every.setValue(s.font_shuffle_every)),
                          (self.unit, lambda: self.unit.setCurrentIndex(fsh.UNITS.index(s.font_shuffle_unit))),
                          (self.pool, lambda: self.pool.setCurrentIndex(fsh.SOURCES.index(s.font_shuffle_from)))):
            box.blockSignals(True)
            show()
            box.blockSignals(False)
        for box in (self.every, self.unit, self.pool, self.next_btn, self.back_btn):
            box.setEnabled(s.font_shuffle)
        when = locale_of(self.language).toString(QDateTime.fromSecsSinceEpoch(int(dice.next_time())), QLocale.FormatType.ShortFormat)
        self.now.setText(self.t("fonts_shuffle_state", name=", ".join(dice.names), time=when) if dice.names else "")
        if self.source.currentIndex() > len(fs.SOURCES):        # only favourites are listed, and one more or less is one now
            keys = {f.key for f in self.picked()}
            self.fill()
            self.table.select(lambda f: f.key in keys)
        self.table.apply_look(self.s)
        self.show_one()

    def load(self) -> None:
        self._load([f for f in self.picked() if f.source == fs.WEB])

    def _load(self, fonts: list[fs.Font], then: Any = None) -> None:
        if not fonts or self.busy:
            return
        self.busy = True
        self.show_one()

        def work() -> tuple[list[fs.Font], str]:
            done: list[fs.Font] = []
            for i, font in enumerate(fonts):
                if self.stopped.is_set():
                    break
                self.step.emit(self.t("fonts_loading", name=font.family, n=i + 1, all=len(fonts)))
                try:
                    done.append(fs.load(font, stop=self.stopped.is_set))
                except fs.Failed as exc:
                    if str(exc) in ("fonts_no_net", "fonts_no_write") or len(fonts) == 1:
                        return done, f"{font.family}: {self.t(str(exc))}"
            return done, ""

        def ready(got: Any) -> None:
            self.busy = False
            self.win.font_dice.fonts_changed()
            done, problem = ([], str(got)) if isinstance(got, Exception) else got
            if self.closed:
                return
            new = {f.family: f for f in done}
            self.known = [new.get(f.family, f) for f in self.known]
            names = set(new)
            self._merge()
            self.table.select(lambda f: f.family in names)
            if problem:
                tell(self.win, problem, error=True)
            elif then is not None and done:
                then(done[0])
            else:
                self.status.setText(self.t("fonts_loaded", n=len(done), all=len(fonts)))
            self.show_one()

        in_background(self, work, ready)

    def delete(self) -> None:
        fonts = [f for f in self.picked() if f.source == fs.LOADED]
        if not fonts or not ask(self.win, self.t("fonts_delete_ask", n=len(fonts))):
            return
        gone = {}
        for font in fonts:
            for role in fs.ROLES:
                if getattr(self.s, role) == fs.clean_family(font.family):
                    self.win.set_option(role, "")
            font_use.forget(font.family)
            try:
                gone[font.family] = fs.remove(font)
            except OSError as exc:
                tell(self.win, str(exc), error=True)
        self.known = [gone.get(f.family, f) for f in self.known]
        self._merge()
        self._changed()
        self.win.font_dice.gone(list(gone))

    # -- own folders ---------------------------------------------------------------------------------
    def folder_menu(self) -> RoundMenu:
        menu = RoundMenu(parent=self)

        def item(icon: Any, text: str, fn: Any) -> None:
            action = Action(icon, mnemonic_safe(plain(text)), menu)
            action.triggered.connect(lambda *_a: fn())
            menu.addAction(action)

        item(FIF.FOLDER_ADD, self.t("fonts_folder_add"), self.add_folder)
        item(FIF.FOLDER, self.t("fonts_folder_open"), self.open_folder)
        for path in self.s.font_folders:
            item(FIF.REMOVE_FROM, self.t("fonts_folder_off", path=path), lambda p=path: self.set_folders([f for f in self.s.font_folders if f != p]))
        return menu

    def add_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(self.win, plain(self.t("fonts_folder_add")))
        if folder:
            self.set_folders([*self.s.font_folders, str(Path(folder))])

    def set_folders(self, folders: list[str]) -> None:
        self.win.set_option("font_folders", fs.clean_paths(folders, 20))
        self.read()

    def open_folder(self) -> None:
        fs.loaded_dir().mkdir(parents=True, exist_ok=True)
        open_path(fs.loaded_dir())


def open_fonts(win) -> FontsDialog:
    dialog = FontsDialog(win)
    show(dialog)
    return dialog
