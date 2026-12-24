"""Classic window: the table "what is possible" above the list of the Achievements tab (v4.6.4).

Text and numbers come ready from :mod:`ach_reach`; here they only get their places.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk
from typing import Any, Optional

from . import ach_reach
from .i18n import decimal_comma
from .library import KIND_FAMILY, own_appids

ROWS_LEFT = 90    # pixels at 96 dpi the list keeps; with less the table waits until somebody asks for it


class ReachCard(ttk.Frame):
    def __init__(self, parent: tk.Misc) -> None:
        super().__init__(parent, style="Card.TFrame", padding=(12, 6))
        self.grid_box = ttk.Frame(self, style="Card.TFrame")
        self.grid_box.pack(side="left", anchor="n")
        self.notes = ttk.Label(self, style="CardTitle.TLabel", justify="left")
        self.cells: list[list[ttk.Label]] = []
        self.shown: Optional[ach_reach.Table] = None
        self.bind("<Configure>", self._fit)

    def _fit(self, _event: Any = None) -> None:
        """The notes stand to the right of the numbers when there is a place, otherwise below them."""
        width, beside = self.winfo_width(), self.winfo_width() - self.grid_box.winfo_reqwidth() - 60
        right = beside >= 320
        self.notes.configure(wraplength=max(200, beside if right else width - 30))
        if self.notes.cget("text"):
            self.grid_box.pack(side="left" if right else "top", anchor="n" if right else "w")
            self.notes.pack(side="left" if right else "top", anchor="n" if right else "w",
                            padx=(30 if right else 0, 0), pady=(2 if right else 4, 0))
        else:
            self.notes.pack_forget()

    def show(self, table: ach_reach.Table) -> None:
        if table == self.shown:
            return
        self.shown = table
        lines = (table.head, *table.rows)
        if [len(line) for line in lines] != [len(line) for line in self.cells]:
            self._build(lines)
        for labels, texts in zip(self.cells, lines):
            for column, (label, text) in enumerate(zip(labels, texts)):
                if str(label.cget("text")) != text:
                    label.configure(text=text)
                # a sentence instead of numbers ("needs the Steam catalog") takes the whole row
                alone = column == 1 and labels is not self.cells[0] and not any(texts[2:]) and len(texts) > 2
                label.grid_configure(columnspan=len(texts) - 1 if alone else 1, sticky="w" if alone or not column else "e")
                label.grid() if text or not column else label.grid_remove()
        self.notes.configure(text="\n".join(table.notes))
        self.update_idletasks()
        self._fit()

    def _build(self, lines: tuple[tuple[str, ...], ...]) -> None:
        for label in (label for line in self.cells for label in line):
            label.destroy()
        self.cells = []
        for r, line in enumerate(lines):
            labels = []
            for c in range(len(line)):
                label = ttk.Label(self.grid_box, style="CardRow.TLabel" if r else "CardTitle.TLabel")
                label.grid(row=r, column=c, sticky="e" if c else "w", padx=(0 if not c else 22, 0), pady=1)
                labels.append(label)
            self.cells.append(labels)


class ReachMixin:
    """Mixin of :class:`app.App`."""

    def _reach_init(self) -> None:
        self._reach = ach_reach.Desk(lambda: self.events.put(("call", self._reach_done)))
        self._reach_rows: Optional[list] = None
        self._reach_asked = False       # shown by hand although the list gets short

    def _build_reach_button(self, bar: ttk.Frame) -> None:
        self.btn_ach_table = ttk.Button(bar, style="Compact.TButton", command=self.on_ach_table)
        self.btn_ach_table.pack(side="right", padx=(0, 5))
        self.ach_table = ReachCard(bar.master)
        self._name_reach_button()
        bar.master.bind("<Configure>", lambda _e: self.root.after_idle(self._place_reach), add="+")

    def _name_reach_button(self) -> None:
        self.btn_ach_table.configure(text=self.t("ar_btn") + (" ▴" if self.ach_table.winfo_manager() else " ▾"))

    def on_ach_table(self) -> None:
        """Fold the table away or bring it back; remembered."""
        self.settings.ach_table_on = self._reach_asked = not self.ach_table.winfo_manager()
        if "ach_table_on" in self.vars:
            self.vars["ach_table_on"].set(self.settings.ach_table_on)
        self._save_settings(self.settings)
        self._render()

    def _reach_done(self) -> None:
        if self.view_mode == "achievements":
            self._render()

    def _show_reach(self, rows: Optional[list]) -> None:
        """``rows``: the achievements view, ``None`` = another view or nothing loaded yet."""
        self._reach_rows = rows
        if rows is not None and self.settings.ach_table_on:
            self.ach_table.show(self._reach_table(rows))
        self._place_reach()

    def _place_reach(self) -> None:
        card, wanted = self.ach_table, self._reach_rows is not None and self.settings.ach_table_on
        shown, frame = bool(card.winfo_manager()), self.lib_vtable.frame
        if wanted and not self._reach_asked and self.library_panel.winfo_viewable():
            left = (frame.winfo_height() if frame.winfo_ismapped() else 0) - (0 if shown else card.winfo_reqheight() + 8)
            wanted = left >= ROWS_LEFT * self.root.winfo_fpixels("1i") / 96
        if wanted != shown:
            if wanted:
                card.pack(fill="x", pady=(8, 0), after=self.overall_bar)
            else:
                card.pack_forget()
        self._name_reach_button()

    def _reach_table(self, rows: list) -> ach_reach.Table:
        s: Any = self.settings
        o, cat = ach_reach.options_from(s), self._catalog
        state, statuses = ach_reach.catalog_state(s, cat), self._profile_statuses
        own = own_appids(self.games or []) | {r.appid for r in rows if r.kind != KIND_FAMILY}
        apps = cat if state == ach_reach.CATALOG_READY else None

        def work() -> ach_reach.Beyond:
            return ach_reach.beyond(own, ((a, n) for a, _name, n in self._free_apps()), apps.core if apps else {},
                                    statuses, gone=o["ach_table_gone"], only_games=o["ach_table_only_games"],
                                    complete=apps is None or apps.complete)

        rest = self._reach.get((frozenset(own), id(cat), state, bool(statuses), o["ach_table_gone"], o["ach_table_only_games"]), work)
        mine = ach_reach.own(((r.appid, r.unlocked or 0, r.total_achievements) for r in rows
                              if r.kind != KIND_FAMILY), statuses)
        return ach_reach.table(self.t, s, mine, rest, state, self._num, decimal_comma(self.t.language))

    def _build_reach_options(self, parent: ttk.Frame) -> ttk.Frame:
        box = ttk.Frame(parent)
        for key in ach_reach.DEFAULTS:
            self.vars[key] = tk.BooleanVar(value=getattr(self.settings, key))
            ttk.Checkbutton(box, text=self.t(key), variable=self.vars[key]).pack(anchor="w")
        ttk.Label(box, text=self.t("ach_table_hint"), style="Muted.TLabel", wraplength=820, justify="left").pack(anchor="w")
        return box

    def _read_reach_options(self, s: Any) -> None:
        for key in ach_reach.DEFAULTS:
            setattr(s, key, bool(self.vars[key].get()))
