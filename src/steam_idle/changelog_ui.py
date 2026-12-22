"""Update settings and the change log of the classic window (v4.1.4); see :mod:`changelog`."""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import scrolledtext, ttk
from typing import Callable, Iterable

from . import __version__, changelog, config as cfg, updater
from .i18n import LANGUAGE_NAMES

NUMBERS = ("update_check_hours", "update_pending_minutes")
SWITCHES = ("update_log_others", "update_log_tests")


class ChangelogFrame(ttk.Frame):
    """Versions on the left, their text on the right. ``post`` runs a function in the window's thread."""

    def __init__(self, parent: tk.Misc, t: Callable, settings: object, upto: str,
                 releases: Iterable[updater.ReleaseInfo], post: Callable[[Callable[[], None]], None],
                 colors: dict[str, str]) -> None:
        super().__init__(parent)
        self.t, self.upto, self.releases = t, upto, list(releases)
        self.entries: list[changelog.Entry] = []
        self.rows: list[list[changelog.Entry]] = []
        side = ttk.Frame(self)
        side.pack(side="left", fill="y", padx=(0, 10))
        ttk.Label(side, text=t("upd_log_search"), style="Muted.TLabel").pack(anchor="w")
        self.search = tk.StringVar(self)
        self.search.trace_add("write", lambda *_a: self.fill())
        ttk.Entry(side, textvariable=self.search, width=30).pack(fill="x", pady=(2, 6))
        box = ttk.Frame(side)
        box.pack(fill="both", expand=True)
        bar = ttk.Scrollbar(box, orient="vertical")
        self.list = tk.Listbox(box, width=30, activestyle="none", exportselection=False, relief="flat",
                               highlightthickness=0, bg=colors["field"], fg=colors["text"],
                               selectbackground=colors["accent"], selectforeground=colors["panel"],
                               yscrollcommand=bar.set, font=("Segoe UI", 10))
        bar.configure(command=self.list.yview)
        bar.pack(side="right", fill="y")
        self.list.pack(side="left", fill="both", expand=True)
        self.list.bind("<<ListboxSelect>>", lambda _e: self.show())
        right = ttk.Frame(self)
        right.pack(side="left", fill="both", expand=True)
        self.note = ttk.Label(right, style="Muted.TLabel", wraplength=640, justify="left")
        self.note.pack(side="bottom", fill="x", pady=(4, 0))
        self.text = scrolledtext.ScrolledText(right, wrap="word", bg=colors["field"], fg=colors["text"], relief="flat",
                                              padx=12, pady=8, font=("Segoe UI", 10), width=60, height=10)
        self.text.pack(fill="both", expand=True)
        for tag, options in {
            "h2": {"font": ("Segoe UI", 14, "bold"), "foreground": colors["accent"], "spacing1": 12, "spacing3": 4},
            "h3": {"font": ("Segoe UI", 11, "bold"), "spacing1": 8, "spacing3": 2},
            "h4": {"font": ("Segoe UI", 11, "bold"), "spacing1": 8, "spacing3": 2},
            "li": {"lmargin1": 8, "lmargin2": 22, "spacing3": 4}, "p": {"spacing3": 4},
            "b": {"font": ("Segoe UI", 10, "bold")}, "i": {"font": ("Segoe UI", 10, "italic")},
            "code": {"font": ("Consolas", 10), "foreground": colors["accent"]},
        }.items():
            self.text.tag_configure(tag, **options)
        self._write([("p", [(t("upd_log_loading"), "")])])

        def work() -> None:
            try:
                log = changelog.read(settings, upto, t.language, cfg.CACHE_DIR, self.releases)
            except Exception:  # noqa: BLE001 - the release texts are still there
                log = changelog.Log(changelog.with_releases([], self.releases, upto), True, True)
            post(lambda: self.loaded(log))

        threading.Thread(target=work, name="changelog", daemon=True).start()

    def loaded(self, log: changelog.Log) -> None:
        try:
            if not self.winfo_exists():
                return
        except tk.TclError:
            return
        self.entries = log.entries
        note = "upd_log_offline" if log.offline else "upd_log_english" if log.english else ""
        self.note.configure(text=self.t(note) if note else "")
        self.fill()

    def fill(self) -> None:
        if not self.entries:
            self._write([("p", [(self.t("update_no_notes"), "")])])
            return
        found = [e for e in self.entries if changelog.matches(e, self.search.get())]
        new = [e for e in found if updater.is_newer(e.version)]
        self.list.delete(0, "end")
        self.rows = []
        if len(new) > 1:
            self.rows.append(new)
            self.list.insert("end", " " + self.t("upd_log_new", count=len(new)))
        for entry in found:
            mark = (self.t("upd_log_is_new") if updater.is_newer(entry.version)
                    else self.t("upd_log_installed") if entry.version == __version__ else "")
            self.rows.append([entry])
            self.list.insert("end", f" v{entry.version}" + (f"  ·  {mark}" if mark else ""))
        if self.rows:
            self.list.selection_set(0)
            self.show()
        else:
            self._write([("p", [(self.t("upd_log_empty"), "")])])

    def show(self) -> None:
        chosen = self.list.curselection()
        if chosen:
            self._write(changelog.lines(changelog.markdown(self.rows[chosen[0]], self.t("upd_log_nothing"))))

    def _write(self, lines: list) -> None:
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        for kind, spans in lines:
            if kind == "li":
                self.text.insert("end", "• ", kind)
            for text, style in spans:
                self.text.insert("end", text, (kind, style) if style else kind)
            self.text.insert("end", "\n", kind)
        self.text.configure(state="disabled")


class UpdateOptionsMixin:
    """The options of :data:`updater.OPTIONS` in the settings of the classic window."""

    def _build_update_options(self, parent: ttk.Frame) -> None:
        t, opts = self.t, updater.options_from(self.settings)
        self._update_choices = {
            "update_unfinished": {v: t(f"update_unfinished_{v}") for v in updater.UNFINISHED},
            "update_log_language": {"": t("update_log_language_app"), **LANGUAGE_NAMES},
        }

        def line(key: str) -> ttk.Frame:
            row = ttk.Frame(parent)
            row.pack(anchor="w", pady=(2, 0))
            ttk.Label(row, text=t(key)).pack(side="left", padx=(0, 6))
            return row

        for key in updater.OPTIONS:
            if key in SWITCHES:
                self.vars[key] = tk.BooleanVar(value=opts[key])
                ttk.Checkbutton(parent, text=t(key), variable=self.vars[key]).pack(anchor="w", pady=(2, 0))
            elif key in NUMBERS:
                self.vars[key] = tk.StringVar(value=str(opts[key]))
                low, high = updater.LIMITS[key]
                ttk.Spinbox(line(key), from_=low, to=high, width=6, textvariable=self.vars[key]).pack(side="left")
            else:
                texts = self._update_choices[key]
                self.vars[key] = tk.StringVar(value=texts.get(opts[key], texts[updater.OPTIONS[key]]))
                ttk.Combobox(line(key), values=list(texts.values()), state="readonly", width=46,
                             textvariable=self.vars[key]).pack(side="left")

    def _sync_update_options(self) -> None:
        raw = {key: self.vars[key].get() for key in updater.OPTIONS}
        for key, texts in self._update_choices.items():
            raw[key] = next((value for value, text in texts.items() if text == raw[key]), updater.OPTIONS[key])
        for key, value in updater.options_from(raw).items():
            setattr(self.settings, key, value)
