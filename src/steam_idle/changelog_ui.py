"""Update settings and the change log of the classic window (v4.1.4); see :mod:`changelog`."""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import scrolledtext, ttk
from typing import Callable, Iterable, Optional

from . import changelog, config as cfg, update_auto, update_tools, updater, version_back
from .i18n import LANGUAGE_NAMES

# Shown at once; everything else is behind "Advanced".
BASIC = ("update_mode", "update_check_start", "update_check_plan", "update_check_every", "update_check_unit",
         "update_unfinished")
HINTS = {"update_mode": "update_mode_hint", "update_check_plan": "update_check_plan_hint",
         "update_check_unit": "update_check_unit_hint"}


LOOK_MS = 3 * 60 * 1000         # how often an open window looks whether a version is finished


class ChangelogFrame(ttk.Frame):
    """Versions on the left, their text on the right. ``post`` runs a function in the window's thread.

    v4.6.3: ``fetch`` asks GitHub which versions are finished, ``go_back(version, say)`` changes to an older one.
    """

    def __init__(self, parent: tk.Misc, t: Callable, settings: object, upto: str,
                 releases: Iterable[updater.ReleaseInfo], post: Callable[[Callable[[], None]], None],
                 colors: dict[str, str], fetch: Optional[Callable[[], list[updater.ReleaseInfo]]] = None,
                 go_back: Optional[Callable[[str, Callable[[str], None]], None]] = None) -> None:
        super().__init__(parent)
        self.t, self.settings, self.post = t, settings, post
        self.releases = list(releases)
        self.upto = changelog.newest(self.releases, upto)
        self.fetch, self.go_back, self.picked = fetch, go_back, ""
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
        self.below = ttk.Frame(right)           # what can be done with the version that is shown
        self.back = ttk.Button(self.below, command=self._back)
        self.said = ttk.Label(self.below, style="Muted.TLabel", wraplength=560, justify="left")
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

        self._load()
        self._look()

    def _load(self) -> None:
        settings, t, upto, releases = self.settings, self.t, self.upto, self.releases

        def work() -> None:
            try:
                kept = changelog.stored(settings, upto, t.language, cfg.CACHE_DIR, releases)
                if kept is not None:                    # v4.5.6: at once; what is new comes a moment later
                    self.post(lambda: self.loaded(kept))
            except Exception:  # noqa: BLE001 - then it is loaded
                pass
            try:
                log = changelog.read(settings, upto, t.language, cfg.CACHE_DIR, releases)
            except Exception:  # noqa: BLE001 - the release texts are still there
                log = changelog.Log(changelog.with_releases([], releases, upto), True, True)
            self.post(lambda: self.loaded(log))

        threading.Thread(target=work, name="changelog", daemon=True).start()

    # -- v4.6.3: finished yet? ---------------------------------------------------------------
    def _look(self) -> None:
        fetch = self.fetch
        if fetch is None:
            return

        def work() -> None:
            try:
                found = fetch()
            except Exception:  # noqa: BLE001 - the marks stay as they are
                found = []
            self.post(lambda: self.looked(found))

        threading.Thread(target=work, name="changelog-look", daemon=True).start()

    def looked(self, releases: list[updater.ReleaseInfo]) -> None:
        """New answer of GitHub: marks change by themselves, a version that just came is added."""
        if not self._alive():
            return
        if releases:
            self.releases, before = releases, self.upto
            self.upto = changelog.newest(releases, before)
            if self.upto != before or not self.entries:
                self._load()
            else:
                self._fill_again()
        if any(r.unfinished for r in self.releases):
            self.after(LOOK_MS, self._look)

    def _alive(self) -> bool:
        try:
            return bool(self.winfo_exists())
        except tk.TclError:
            return False

    def loaded(self, log: changelog.Log) -> None:
        if not self._alive():
            return
        same, self.entries = self.entries == log.entries, log.entries
        note = "upd_log_offline" if log.offline else "upd_log_english" if log.english else ""
        self.note.configure(text=self.t(note) if note else "")
        if not same or not log.entries:
            self._fill_again()

    def _fill_again(self) -> None:
        """New rows, but whoever is reading stays where they are."""
        chosen = self.list.curselection()
        before = self.rows[chosen[0]] if chosen and chosen[0] else None
        top = self.text.yview()[0]
        self.fill()
        again = next((i for i, row in enumerate(self.rows) if len(row) == 1 and before is not None
                      and row[0].version == before[0].version), 0)
        if again:
            self.list.selection_clear(0, "end")
            self.list.selection_set(again)
            self.list.see(again)
            self.show()
        self.text.yview_moveto(top)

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
            self.rows.append([entry])
            self.list.insert("end", f" v{entry.version}" + changelog.mark(entry.version, self.releases, self.t))
        if self.rows:
            self.list.selection_set(0)
            self.show()
        else:
            self._write([("p", [(self.t("upd_log_empty"), "")])])
            self._offer("")

    def show(self) -> None:
        chosen = self.list.curselection()
        if chosen:
            row = self.rows[chosen[0]]
            self._write(changelog.lines(changelog.markdown(row, self.t("upd_log_nothing"))))
            self._offer(row[0].version if len(row) == 1 else "")

    # -- v4.6.3: what can be done with this version ---------------------------------------------
    def _offer(self, version: str) -> None:
        waits = [r.version for r in self.releases if r.unfinished]
        self.picked = version if self.go_back is not None and version_back.possible(version, unfinished=waits) else ""
        self.back.pack_forget()
        if self.picked:
            self.back.configure(text=self.t("vb_btn", version=version))
            self.back.pack(side="left", padx=(0, 10))
            self.said.pack(side="left", fill="x")
            self.below.pack(side="bottom", fill="x", pady=(6, 0), before=self.text.frame)
        else:
            self.below.pack_forget()

    def _back(self) -> None:
        if self.go_back is not None and self.picked:
            self.go_back(self.picked, self._say)

    def _say(self, text: str) -> None:
        if self._alive():
            self.said.configure(text=text)
            self.back.state(["disabled"] if text else ["!disabled"])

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
        self._update_choices = {key: {v: t(f"{key}_{v}") for v in values} for key, values in updater.CHOICES.items()}
        self._update_choices["update_log_language"] = {"": t("update_log_language_app"), **LANGUAGE_NAMES}
        self._update_widgets: dict[str, ttk.Widget] = {}
        more = ttk.Frame(parent)

        self._update_rows: dict[str, tuple[ttk.Frame, ttk.Frame]] = {}

        def draw(key: str, box: ttk.Frame) -> None:
            if key.startswith(("update_check_", "update_push_")):
                # v4.2.8: what does not count is not there; greyed out it still looked as if it did.
                place = ttk.Frame(box)
                place.pack(anchor="w", fill="x")
                box = ttk.Frame(place)
                box.pack(anchor="w", fill="x")
                self._update_rows[key] = place, box
            if isinstance(updater.OPTIONS[key], bool):
                self.vars[key] = tk.BooleanVar(value=opts[key])
                widget: ttk.Widget = ttk.Checkbutton(box, text=t(key), variable=self.vars[key],
                                                     command=self._fit_update_options)
                widget.pack(anchor="w", pady=(2, 0))
            else:
                row = ttk.Frame(box)
                row.pack(anchor="w", pady=(2, 0))
                ttk.Label(row, text=t(key)).pack(side="left", padx=(0, 6))
                if key in updater.LIMITS:
                    self.vars[key] = tk.StringVar(value=str(opts[key]))
                    low, high = updater.LIMITS[key]
                    widget = ttk.Spinbox(row, from_=low, to=high, width=6, textvariable=self.vars[key])
                else:
                    texts = self._update_choices[key]
                    self.vars[key] = tk.StringVar(value=texts.get(opts[key], texts[updater.OPTIONS[key]]))
                    widget = ttk.Combobox(row, values=list(texts.values()), state="readonly", width=46,
                                          textvariable=self.vars[key])
                    widget.bind("<<ComboboxSelected>>", lambda _e: self._fit_update_options(), add="+")
                widget.pack(side="left")
            self._update_widgets[key] = widget
            if key in HINTS:
                ttk.Label(box, text=t(HINTS[key]), style="Muted.TLabel", wraplength=780, justify="left"
                          ).pack(anchor="w", padx=(22, 0))

        for key in BASIC:
            draw(key, parent)
            if key == "update_mode":
                self._update_widgets["check_updates"] = box = ttk.Checkbutton(
                    parent, text=t("check_updates_only"), variable=self.vars["check_updates"], command=self._fit_update_options)
                box.pack(anchor="w", pady=(2, 0))
                self._build_update_permission(parent)
        for key in updater.OPTIONS:
            if key not in BASIC:
                draw(key, more)

        def fold() -> None:
            if more.winfo_manager():
                more.pack_forget()
            else:
                more.pack(anchor="w", padx=(22, 0), after=btn)
            btn.configure(text=t("schedule_advanced") + (" ▾" if more.winfo_manager() else " ▸"))

        btn = ttk.Button(parent, text=t("schedule_advanced") + " ▸", style="Compact.TButton", command=fold)
        btn.pack(anchor="w", pady=(4, 0))
        self._fit_update_options()

    def _fit_update_options(self) -> None:
        """Grey out what changes nothing at the moment."""
        opts = self._read_update_options()
        off = opts["update_mode"] == update_auto.OFF
        looking = not off or bool(self.vars["check_updates"].get())
        for key, widget in self._update_widgets.items():
            fits = off if key == "check_updates" else update_auto.fits(key, opts, looking)
            widget.state(["!disabled"] if fits else ["disabled"])
            if key in self._update_rows:
                place, box = self._update_rows[key]
                if fits:
                    box.pack(anchor="w", fill="x")
                else:
                    box.pack_forget()
                    place.configure(height=1)       # an empty frame keeps its old height otherwise

    def _read_update_options(self) -> dict:
        raw = {key: self.vars[key].get() for key in updater.OPTIONS}
        for key, texts in self._update_choices.items():
            raw[key] = next((value for value, text in texts.items() if text == raw[key]), updater.OPTIONS[key])
        return updater.options_from(raw)

    def _sync_update_options(self) -> None:
        for key, value in self._read_update_options().items():
            setattr(self.settings, key, value)
        update_tools.set_mode(self.settings, self.settings.update_mode)
