"""The languages on this PC (v3.6.0): the list on their page of the settings, to fetch and remove them and to get to one's own (v3.6.5)."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF, StrongBodyLabel

from .. import language_files as lf, language_store as store
from ..i18n import LANGUAGE_NAMES, Translator, detect_language
from .common import open_path, plain, tell
from .part_base import Part
from .tables import Column, ListTable
from .tool_dialogs import AMBER, GREEN, GREY


def news(win, code: str, reason: str) -> None:
    """A language has arrived, or not: say so if it is the one that was picked."""
    if code != win.settings.language or reason == store.KNOWN:
        return
    if reason:
        tell(win, win.t("lang_fail_" + reason, name=LANGUAGE_NAMES[code]), error=True)
    elif Translator(code).language != win.t.language:       # not the one the window speaks already
        tell(win, Translator(code)("language_restart"))


class LanguagesPart(Part):
    """v3.6.6: the list stands right in the settings, on the page "Languages". Dialects have one of their own below it."""
    DIALECTS, ROWS = False, 14          # that many rows are seen at once, more are scrolled

    def build(self) -> None:
        t = self.t
        self.desk = self.win.live.engine.languages
        if self.DIALECTS:
            self.lay.addWidget(StrongBodyLabel(plain(t("lang_dialects")), self))
            self.say(self.note(), t("lang_dialects_hint"))
            self.system = None
        else:
            self.say(self.note(), t("lang_hint"))
            self.system = self.note()
        self.table = ListTable((
            Column(t("lang_col_language"), lambda c: LANGUAGE_NAMES[c]),
            Column(t("lang_col_english"), self.english, 160),
            Column(t("lang_col_state"), self.state_text, 182, color=self.state_color),
            Column(t("lang_col_size"), lambda c: f"{max(1, round(store.size(c) / 1024))} KB" if store.size(c) else "", 84, key=store.size, right=True)),
            lambda c: c, t, self, search=False, multi=True)
        self.table.table.setAccessibleName(plain(t("lang_dialects" if self.DIALECTS else "lang_title")))
        self.table.activated.connect(lambda c: self.fetch([c]))
        self.lay.addWidget(self.table)
        self.row(self.button("lang_fetch", lambda: self.fetch(self.table.selected()), FIF.DOWNLOAD, primary=True),
                 self.button("lang_remove", self.remove, FIF.DELETE), self.button("lang_folder", self.open_folder, FIF.FOLDER))
        self.status = self.note()
        self.win.live.languages.connect(self.arrived)
        self.refresh()

    def codes(self) -> list[str]:
        return [c for c in LANGUAGE_NAMES if bool(lf.dialect_of(c)) == self.DIALECTS]

    def shown(self) -> bool:
        return not self.DIALECTS or bool(self.codes())

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        if not self.DIALECTS:
            lf.rescan()         # somebody may have put a file there since the last look
            self.page.sync()    # perhaps the first dialect: its list appears

    def sync(self) -> None:
        self.refresh()
        if self.system is None:
            return
        system = detect_language()
        self.say(self.system, "" if self.s.language or lf.available(system) else self.t("lang_system", name=LANGUAGE_NAMES[system]))

    @staticmethod
    def english(code: str) -> str:
        known = lf.catalog().get(code)          # its file can go while the page is open
        return known.english if known else code

    def state_text(self, code: str) -> str:
        return self.t("lang_state_busy" if code in self.desk.busy else "lang_state_" + store.place(code))

    def state_color(self, code: str) -> str:
        return AMBER if code in self.desk.busy else GREY if store.place(code) == store.NONE else GREEN

    def refresh(self) -> None:
        codes = self.codes()
        self.table.apply_look(self.s)
        self.table.set_rows(codes)
        table = self.table.table
        self.table.setFixedHeight(table.horizontalHeader().sizeHint().height()
                                  + table.verticalHeader().defaultSectionSize() * max(1, min(len(codes), self.ROWS)) + 4)

    def open_folder(self) -> None:
        """Where a file of one's own goes: the one that no update touches."""
        folder = lf.data_dir()
        try:
            folder.mkdir(parents=True, exist_ok=True)
            open_path(folder)
        except OSError as exc:
            self.say(self.status, str(exc))

    def fetch(self, codes: list[str]) -> None:
        if not codes:
            self.say(self.status, self.t("lang_pick_first"))
            return
        missing = [c for c in codes if not lf.available(c)]
        if missing:
            self.desk.fetch(missing)
            self.say(self.status, self.t("lang_fetching", name=self.names(missing)))
        self.refresh()

    def remove(self) -> None:
        codes, reason = self.table.selected(), ""
        gone = []
        for code in codes:
            try:
                store.remove(code, self.s.language)
                gone.append(code)
            except store.StoreError as exc:
                reason = reason or self.t("lang_keep_" + exc.reason, name=LANGUAGE_NAMES[code])
        text = self.t("lang_removed", name=self.names(gone)) if gone else "" if codes else self.t("lang_pick_first")
        self.say(self.status, " ".join(filter(None, (text, reason))))
        self.page.sync()

    def arrived(self, code: str, reason: str) -> None:
        if reason != store.KNOWN and code in self.codes():
            self.say(self.status, self.t("lang_fail_" + reason if reason else "lang_done", name=LANGUAGE_NAMES[code]))
        self.sync()

    @staticmethod
    def names(codes: list[str]) -> str:
        return ", ".join(plain(LANGUAGE_NAMES[c]) for c in codes)


class DialectsPart(LanguagesPart):
    DIALECTS = True
