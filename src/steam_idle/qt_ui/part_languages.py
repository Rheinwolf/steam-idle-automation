"""The languages on this PC (v3.6.0): a line in the settings, and a page to fetch and remove them and to get to one's own (v3.6.5)."""
from __future__ import annotations

import contextlib
import io

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import FluentIcon as FIF

from .. import language_files as lf, language_store as store
from ..i18n import LANGUAGE_NAMES, Translator, detect_language
from .common import open_path, plain, tell
from .part_base import Part
from .tables import Column
from .tool_dialogs import GREEN, GREY, AMBER, ToolDialog, show


def news(win, code: str, reason: str) -> None:
    """A language has arrived, or not: say so if it is the one that was picked."""
    if code != win.settings.language or reason == store.KNOWN:
        return
    if reason:
        tell(win, win.t("lang_fail_" + reason, name=LANGUAGE_NAMES[code]), error=True)
    elif Translator(code).language != win.t.language:       # not the one the window speaks already
        tell(win, Translator(code)("language_restart"))


class LanguagesPart(Part):
    def build(self) -> None:
        self.row(self.button("lang_manage", lambda: open_languages(self.win), FIF.LANGUAGE))
        self.state, self.system = self.note(), self.note()
        self.win.live.languages.connect(lambda _code, _reason: self.sync())

    def sync(self) -> None:
        here = lf.installed()
        self.say(self.state, self.t("lang_on_pc", n=len(here), all=len(LANGUAGE_NAMES), names=", ".join(LANGUAGE_NAMES[c] for c in here)))
        system = detect_language()
        self.say(self.system, "" if self.s.language or lf.available(system) else self.t("lang_system", name=LANGUAGE_NAMES[system]))


class LanguagesDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "lang_title", "lang_hint", 820, 640)
        t = self.t
        self.desk = win.live.engine.languages
        self.table = self.list((
            Column(t("lang_col_language"), lambda c: LANGUAGE_NAMES[c]),
            Column(t("lang_col_english"), self.english, 190),
            Column(t("lang_col_state"), self.state_text, 210, color=self.state_color),
            Column(t("lang_col_size"), lambda c: f"{max(1, round(store.size(c) / 1024))} KB" if store.size(c) else "", 90, key=store.size, right=True)),
            lambda c: c, multi=True)
        self.table.activated.connect(lambda c: self.fetch([c]))
        self.button("lang_fetch", lambda: self.fetch(self.table.selected()), primary=True)
        self.button("lang_remove", self.remove)
        self.button("lang_folder", self.open_folder)
        win.live.languages.connect(self.arrived)
        lf.rescan()             # somebody may have put a file there since the start
        self.refresh()

    @staticmethod
    def english(code: str) -> str:
        known = lf.catalog().get(code)          # its file can go while the page is open
        return known.english if known else code

    def state_text(self, code: str) -> str:
        return self.t("lang_state_busy" if code in self.desk.busy else "lang_state_" + store.place(code))

    def state_color(self, code: str) -> str:
        return AMBER if code in self.desk.busy else GREY if store.place(code) == store.NONE else GREEN

    def refresh(self) -> None:
        if not self.closed:
            self.table.set_rows(list(LANGUAGE_NAMES))

    def open_folder(self) -> None:
        """Where a file of one's own goes: the one that no update touches."""
        folder = lf.data_dir()
        try:
            folder.mkdir(parents=True, exist_ok=True)
            open_path(folder)
        except OSError as exc:
            self.status.setText(str(exc))

    def fetch(self, codes: list[str]) -> None:
        if not codes:
            self.status.setText(self.t("lang_pick_first"))
            return
        missing = [c for c in codes if not lf.available(c)]
        if missing:
            self.desk.fetch(missing)
            self.status.setText(self.t("lang_fetching", name=self.names(missing)))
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
        self.status.setText(" ".join(filter(None, (text, reason))))
        self.changed()

    def arrived(self, code: str, reason: str) -> None:
        if not self.closed:
            name = LANGUAGE_NAMES[code]
            if reason == store.KNOWN:
                self.refresh()
                return
            self.status.setText(self.t("lang_fail_" + reason if reason else "lang_done", name=name))
            self.refresh()

    def changed(self) -> None:
        self.refresh()
        self.win.settings_page.sync()

    @staticmethod
    def names(codes: list[str]) -> str:
        return ", ".join(plain(LANGUAGE_NAMES[c]) for c in codes)


def open_languages(win) -> None:
    show(LanguagesDialog(win))
