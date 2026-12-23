"""Playlists and "paid games only" (v4.5.1) in the classic window.

A mixin like the shared places: ``app.py`` builds the line above the table, calls :meth:`_playlist_loaded`
after every library load and :meth:`_playlist_waits` before a start. The rules live in :mod:`playlists`.
"""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from typing import Any, Callable, Iterable, Optional

from . import autostart, button_rows, config as cfg, playlists as pl, price_target, slot_share
from .debug_log import dlog_info, dlog_warn
from .library import Game
from .scheduler import select_games

PANEL = "#1b2838"
RESULTS = 200               # rows of the search; nobody scrolls through 3,600 games
APPLY_MS = 600              # a running list follows this long after the last click


class PlaylistsMixin:
    # class-level defaults: light-weight test doubles never run the builder
    _pl_box: Optional[ttk.Combobox] = None
    _pl_window: Optional["PlaylistWindow"] = None
    _pl_waiting: Optional[tuple] = None         # a start that waits until it is known which games cost money
    _pl_loading = False
    _pl_gen = 0

    # -- the line above the table -----------------------------------------------------------------
    def _build_playlist_bar(self, parent: ttk.Frame) -> ttk.Frame:
        bar = ttk.Frame(parent)
        ttk.Label(bar, text=self.t("pl_what"), style="Muted.TLabel").pack(side="left")
        self._pl_var = tk.StringVar()
        self._pl_box = ttk.Combobox(bar, width=28, state="readonly", textvariable=self._pl_var)
        self._pl_box.pack(side="left", padx=(6, 8))
        self._pl_box.bind("<<ComboboxSelected>>", lambda _e: self._playlist_picked())
        ttk.Button(bar, text="♫ " + self.t("pl_manage"), style="Compact.TButton",
                   command=self._open_playlists).pack(side="left")
        self._playlist_labels()
        return bar

    def _playlist_labels(self) -> None:
        if self._pl_box is None:
            return
        self._pl_choices = pl.choices(self.t, self.settings)
        self._pl_box.configure(values=[text for _id, text in self._pl_choices])
        self._pl_var.set(next((text for ident, text in self._pl_choices if ident == self.settings.playlist_active),
                              self._pl_choices[0][1]))

    def _playlist_picked(self) -> None:
        self._pl_box.selection_clear()
        text = self._pl_var.get()
        self._playlist_choose(next((ident for ident, name in self._pl_choices if name == text), ""))

    # -- choosing ---------------------------------------------------------------------------------
    def _playlist_choose(self, ident: str) -> None:
        """Every start from now on takes this; a running Playtime run changes over at once."""
        if ident == self.settings.playlist_active:
            return
        self.settings.playlist_active = pl.normalize_active(ident, self.settings.playlists)
        self._save_settings(self.settings)
        self._playlist_labels()
        dlog_info("ui", f"Playlist chosen -> {ident or 'library'}")
        self.status.set(self.t("pl_what") + " " + pl.label(self.t, self.settings))
        self._playlist_apply()

    def _playlist_apply(self) -> None:
        if pl.needs_prices(self.settings) and self.games is not None:
            self._playlist_prices(self.games, self._playlist_retarget)
        else:
            self._playlist_retarget()

    def _playlist_retarget(self) -> None:
        """The running games follow the chosen list; without a run only the display changes."""
        sched = self.playtime_scheduler
        if sched is not None and self.games is not None and self._live_target_run() \
                and not pl.waits_for_prices(self.settings):
            sched.retarget(self.games)
            snap = self.playtime_snapshot = sched.snapshot()
            if pl.active(self.settings) is None:
                self._append(self.t("pl_back"))
            else:
                self._append(pl.start_text(self.t, self.settings, len(snap.running) + len(snap.pending),
                                           slot_share.playtime_slots(pl.view(self.settings))))
        self._update_total_eta(force=True)
        self._render()

    # -- which games cost money ----------------------------------------------------------------------
    def _playlist_prices(self, games: Iterable[Game], then: Callable[[], None]) -> None:
        """Look the prices up in the background, then ``then()`` in the window's thread (only for the last call)."""
        self._pl_gen = gen = self._pl_gen + 1
        self._pl_loading = True
        s, games = self.settings, list(games)
        source, country, key, unsold = s.price_source, s.price_country, s.itad_key, bool(s.playlist_paid.get("unsold"))
        data_dir, cache_dir = cfg.DATA_DIR, cfg.CACHE_DIR

        def work() -> None:
            own: dict[int, float] = {}
            store: dict[int, Any] = {}
            try:
                own = price_target.load_own(data_dir / price_target.OWN_FILE_NAME)
                store = price_target.refresh_prices([g.appid for g in games if g.kind not in ("free", "family")], cache_dir,
                                                    source=source, country=country, itad_key=key, log=self.log,
                                                    max_age=price_target.CACHE_MAX_AGE)
            except Exception as exc:  # noqa: BLE001 - the start must not wait forever
                dlog_warn("price", f"prices for the paid games failed: {exc}")
            found = pl.paid_ids(games, store, own, unsold)

            def ready() -> None:
                if gen != self._pl_gen:
                    return
                self._pl_loading = False
                pl.set_paid(found)
                self._append(self.t("pl_paid_count", n=len(found)))
                then()
                if self._pl_window is not None:
                    self._pl_window.refresh()
            self.events.put(("call", ready))
        threading.Thread(target=work, daemon=True).start()

    def _playlist_loaded(self, games: list[Game]) -> None:
        """The library was loaded (again): new games may cost money too."""
        if pl.needs_prices(self.settings):
            self._playlist_prices(games, self._playlist_prices_there)
        if self._pl_window is not None:
            self._pl_window.refresh()

    def _playlist_prices_there(self) -> None:
        waiting, self._pl_waiting = self._pl_waiting, None
        if self.playtime_scheduler is not None:
            if self.games is not None:
                self._feed_active_schedulers(self.games)
        elif waiting is not None:
            self._start_run(*waiting)
        self._render()

    def _playlist_waits(self, games: list[Game], dll: str) -> bool:
        """``True``: this start has to wait for the prices and goes on by itself."""
        if not pl.waits_for_prices(self.settings):
            return False
        self._pl_waiting = (games, dll)
        self._append(self.t("pl_paid_unknown"))
        self.status.set(self.t("pl_paid_unknown"))
        if not self._pl_loading:
            self._playlist_prices(games, self._playlist_prices_there)
        return True

    # -- starting and stopping ------------------------------------------------------------------------
    def _playlist_start(self, ident: str) -> None:
        self._playlist_choose(ident)
        if self.playtime_scheduler is None:
            self._set_view_mode("playtime")
            self.on_start()

    def _playlist_stop(self) -> None:
        sched = self.playtime_scheduler
        if sched is not None:
            self._append(self.t("stopping_playtime"))
            self.status.set(self.t("stopping_playtime"))
            autostart.mark_stopped("playtime")
            threading.Thread(target=sched.stop, daemon=True).start()

    # -- right-click menu -------------------------------------------------------------------------------
    def _playlist_menu(self, menu: tk.Menu, appid: int) -> None:
        sub = tk.Menu(menu, tearoff=0, bg=menu.cget("bg"), fg=menu.cget("fg"), relief="flat", bd=1,
                      activebackground=menu.cget("activebackground"), activeforeground=menu.cget("activeforeground"))
        for p in self.settings.playlists:
            inside = appid in p["games"]
            sub.add_command(label=("✓ " if inside else "") + f"{p['name']} ({len(p['games'])})",
                            command=lambda i=p["id"]: self._playlist_toggle_game(i, appid))
        if self.settings.playlists:
            sub.add_separator()
        sub.add_command(label=self.t("pl_menu_new"), command=lambda: self._playlist_new([appid]))
        menu.add_cascade(label="♫ " + self.t("pl_menu_add"), menu=sub)

    def _playlist_toggle_game(self, ident: str, appid: int) -> None:
        p = pl.find(self.settings.playlists, ident)
        if p is None:
            return
        if appid in p["games"]:
            self._playlist_edit(ident, games=[a for a in p["games"] if a != appid])
        else:
            self._playlist_add(ident, [appid])

    # -- changing lists (the window and the menu use these) ------------------------------------------------
    def _playlist_edit(self, ident: str, **values: Any) -> None:
        if ident == pl.PAID:
            self.settings.playlist_paid = pl.normalize_paid({**self.settings.playlist_paid, **values})
        else:
            self.settings.playlists = pl.normalize_playlists(
                [{**p, **values} if p["id"] == ident else p for p in self.settings.playlists])
        self._playlist_changed(ident)

    def _playlist_changed(self, ident: str) -> None:
        self._save_settings(self.settings)
        self._playlist_labels()
        if ident == self.settings.playlist_active:      # many clicks in a row: one change for the games
            waiting = getattr(self, "_pl_after", None)
            if waiting is not None:
                self.root.after_cancel(waiting)
            self._pl_after = self.root.after(APPLY_MS, self._playlist_apply_later)
        if self._pl_window is not None:
            self._pl_window.refresh()

    def _playlist_apply_later(self) -> None:
        self._pl_after = None
        self._playlist_apply()

    def _playlist_add(self, ident: str, appids: Iterable[int]) -> None:
        p = pl.find(self.settings.playlists, ident)
        if p is None:
            return
        games, left = pl.add_games(p, appids)
        added = len(games) - len(p["games"])
        self._playlist_edit(ident, games=games)
        self.status.set(self.t("pl_full", name=p["name"], n=left) if left else self.t("pl_added", name=p["name"], n=added))

    def _playlist_ask_name(self, start: str) -> str:
        parent = self._pl_window.win if self._pl_window is not None else self.root
        return pl.clean_name(simpledialog.askstring(self.t("pl_title"), self.t("pl_name_ask"), initialvalue=start,
                                                    parent=parent) or "")

    def _playlist_new(self, appids: Iterable[int] = (), like: Optional[dict] = None) -> str:
        name = self._playlist_ask_name(like["name"] if like else self.t("pl_new_name"))
        if not name:
            return ""
        fresh = pl.create(self.settings.playlists, name, appids)
        if like is not None:
            fresh = {**like, "id": fresh["id"], "name": name, "games": list(like["games"])}
        self.settings.playlists = [*self.settings.playlists, fresh]
        if self._pl_window is not None:
            self._pl_window.shown = fresh["id"]
        self._playlist_changed(fresh["id"])
        self.status.set(self.t("pl_added", name=name, n=len(fresh["games"])))
        return fresh["id"]

    def _playlist_delete(self, ident: str) -> None:
        p = pl.find(self.settings.playlists, ident)
        if p is None:
            return
        chosen = ident == self.settings.playlist_active
        text = self.t("pl_delete_ask", name=p["name"])
        if chosen and self.playtime_scheduler is not None:
            text += "\n\n" + self.t("pl_delete_running")
        parent = self._pl_window.win if self._pl_window is not None else self.root
        if not messagebox.askyesno(self.t("pl_title"), text, parent=parent):
            return
        if chosen:                  # never let the whole library take over from a deleted list
            self._playlist_stop()
            self.settings.playlist_active = ""
        self.settings.playlists = [x for x in self.settings.playlists if x["id"] != ident]
        self._playlist_changed("-")

    def _open_playlists(self) -> None:
        if self._pl_window is not None:
            self._pl_window.win.lift()
            return
        self._pl_window = PlaylistWindow(self)
        if self.games is None:
            self._load_library(lambda _games: self._pl_window and self._pl_window.refresh(), silent=True)


class PlaylistWindow:
    """Lists on the left, the games of the chosen list on the right."""

    def __init__(self, app: Any) -> None:
        self.app, t = app, app.t
        self.shown = app.settings.playlist_active or (app.settings.playlists[0]["id"] if app.settings.playlists else pl.PAID)
        self.filling = False
        win = self.win = tk.Toplevel(app.root)
        win.title(t("pl_title"))
        win.configure(bg=PANEL)
        win.geometry("1200x720")
        win.minsize(820, 520)
        win.protocol("WM_DELETE_WINDOW", self.close)
        win.bind("<Escape>", lambda _e: self.close())

        foot = ttk.Frame(win, padding=(12, 6, 12, 12))
        foot.pack(side="bottom", fill="x")
        self.start_btn = ttk.Button(foot, text="▶ " + t("pl_start"), style="CompactAccent.TButton",
                                    command=lambda: app._playlist_start(self.shown))
        self.start_btn.pack(side="left")
        self.stop_btn = ttk.Button(foot, text=t("stop"), style="CompactDanger.TButton", command=app._playlist_stop)
        self.stop_btn.pack(side="left", padx=(8, 0))
        ttk.Button(foot, text=t("free_skipped_close"), style="Compact.TButton", command=self.close).pack(side="right")
        self.note = tk.StringVar()
        ttk.Label(foot, textvariable=self.note, style="Muted.TLabel").pack(side="left", padx=(12, 0))

        hint = ttk.Label(win, text=t("pl_hint"), style="Hint.TLabel", padding=(12, 10, 12, 4), justify="left")
        hint.pack(fill="x")
        hint.bind("<Configure>", lambda e: hint.configure(wraplength=max(200, e.width - 24)))

        body = ttk.Frame(win, padding=(12, 4))
        body.pack(fill="both", expand=True)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        left = ttk.Frame(body)
        left.grid(row=0, column=0, sticky="nsw", padx=(0, 12))
        lists = ttk.Frame(left)
        self.lists = self._tree(lists, (("name", t("pl_title"), 190, "w"), ("n", "", 50, "e")), "browse")
        self.lists.bind("<<TreeviewSelect>>", lambda _e: self._pick())
        lists.pack(fill="both", expand=True)
        keys = ttk.Frame(left)
        keys.pack(fill="x", pady=(6, 0))
        self.list_btns = {}
        for i, (key, command) in enumerate((("pl_new", lambda: app._playlist_new()), ("pl_rename", self._rename),
                                            ("pl_copy", self._copy), ("pl_delete", lambda: app._playlist_delete(self.shown)))):
            keys.columnconfigure(i % 2, weight=1)
            b = self.list_btns[key] = ttk.Button(keys, text=t(key), style="Compact.TButton", command=command)
            b.grid(row=i // 2, column=i % 2, sticky="ew", padx=(0 if i % 2 == 0 else 4, 0), pady=(0, 4))

        right = self.right = ttk.Frame(body)
        right.grid(row=0, column=1, sticky="nsew")
        self.head = tk.StringVar()
        ttk.Label(right, textvariable=self.head, style="TLabel",
                  font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self._options(right)
        self.paid_hint = ttk.Label(right, text=t("pl_paid_hint"), style="Muted.TLabel", justify="left")
        self.paid_hint.bind("<Configure>", lambda e: self.paid_hint.configure(wraplength=max(200, e.width - 8)))
        self._games(right)
        self.refresh()

    @staticmethod
    def _tree(parent: ttk.Frame, columns, mode: str) -> ttk.Treeview:
        tree = ttk.Treeview(parent, columns=[c[0] for c in columns], show="headings", selectmode=mode, height=6)
        for name, text, width, anchor in columns:
            tree.heading(name, text=text, anchor=anchor)
            tree.column(name, width=width, minwidth=40, anchor=anchor, stretch=name == "name")
        bar = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        return tree

    # -- the parts of the right side ------------------------------------------------------------------
    def _games(self, right: ttk.Frame) -> None:
        t = self.app.t
        both = self.both = ttk.Frame(right)
        both.columnconfigure((0, 1), weight=1, uniform="half")
        both.rowconfigure(1, weight=1)
        top = ttk.Frame(both)
        top.grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=(0, 4))
        ttk.Label(top, text=t("pl_find"), style="Muted.TLabel").pack(side="left")
        self.query = tk.StringVar()
        entry = ttk.Entry(top, textvariable=self.query)
        entry.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.query.trace_add("write", lambda *_a: self._search())
        self.count = tk.StringVar()
        ttk.Label(both, textvariable=self.count, style="Muted.TLabel").grid(row=0, column=1, sticky="w")

        hours = t("col_hours")
        found = ttk.Frame(both)
        found.grid(row=1, column=0, sticky="nsew", padx=(0, 6))
        self.found = self._tree(found, (("name", t("col_name"), 190, "w"), ("hours", hours, 120, "e")), "extended")
        self.found.bind("<Double-1>", lambda _e: self._add())
        self.found.bind("<Return>", lambda _e: self._add())
        mine = ttk.Frame(both)
        mine.grid(row=1, column=1, sticky="nsew")
        self.mine = self._tree(mine, (("name", t("col_name"), 150, "w"), ("hours", hours, 120, "e"),
                                      ("state", t("col_state"), 250, "w")), "extended")
        self.mine.tag_configure("off", foreground="#c9a23a")
        self.mine.tag_configure("running", foreground="#a4d007")
        self.mine.bind("<Delete>", lambda _e: self._remove())
        for column, buttons in ((0, (("pl_add", self._add), ("pl_top", self._fill))),
                                (1, (("pl_remove", self._remove), ("pl_up", lambda: self._move(-1)),
                                     ("pl_down", lambda: self._move(1))))):
            row = ttk.Frame(both)
            row.grid(row=2, column=column, sticky="ew", pady=(6, 0))
            for key, command in buttons:
                ttk.Button(row, text=t(key), style="Compact.TButton", command=command).pack(side="left", padx=(0, 6))
            button_rows.wrap(row)

    def _options(self, right: ttk.Frame) -> None:
        t = self.app.t
        self.goals = {g: t("pl_goal_" + g, hours="X") for g in pl.GOALS}
        self.orders = {o: t("pl_order_" + o) for o in pl.ORDERS}
        self.vars = {"goal": tk.StringVar(), "hours": tk.StringVar(), "parallel": tk.StringVar(), "order": tk.StringVar(),
                     "excluded": tk.BooleanVar(), "unsold": tk.BooleanVar()}
        row = ttk.Frame(right)
        row.pack(fill="x", pady=(6, 0))
        ttk.Label(row, text=t("pl_goal")).pack(side="left")
        box = ttk.Combobox(row, values=list(self.goals.values()), textvariable=self.vars["goal"], state="readonly", width=30)
        box.pack(side="left", padx=(6, 12))
        box.bind("<<ComboboxSelected>>", lambda _e: self._keep())
        ttk.Label(row, text=t("pl_hours")).pack(side="left")
        self.hours_box = ttk.Spinbox(row, from_=1, to=100000, increment=10, width=8, textvariable=self.vars["hours"],
                                     command=self._keep)
        self.hours_box.pack(side="left", padx=(6, 12))
        more = ttk.Button(row, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        more.pack(side="left")
        button_rows.wrap(row)
        holder = ttk.Frame(right)
        holder.pack(fill="x", pady=(4, 6))
        ttk.Frame(holder, height=1).pack()      # keeps the place small while the options are folded
        self.advanced = ttk.Frame(holder)

        def toggle() -> None:
            shown = bool(self.advanced.winfo_manager())
            self.advanced.pack_forget() if shown else self.advanced.pack(fill="x")
            more.configure(text=t("pace_advanced") + (" ▸" if shown else " ▾"))
        more.configure(command=toggle)
        line = ttk.Frame(self.advanced)
        line.pack(fill="x", pady=2)
        ttk.Label(line, text=t("pl_parallel")).pack(side="left")
        spin = ttk.Spinbox(line, from_=0, to=pl.MAX_GAMES, width=5, textvariable=self.vars["parallel"], command=self._keep)
        spin.pack(side="left", padx=(6, 0))
        for widget in (self.hours_box, spin):
            widget.bind("<Return>", lambda _e: self._keep())
            widget.bind("<FocusOut>", lambda _e: self._keep())
        self.order_line = ttk.Frame(self.advanced)
        ttk.Label(self.order_line, text=t("pl_order")).pack(side="left")
        order = ttk.Combobox(self.order_line, values=list(self.orders.values()), textvariable=self.vars["order"],
                             state="readonly", width=36)
        order.pack(side="left", padx=(6, 0))
        order.bind("<<ComboboxSelected>>", lambda _e: self._keep())
        self.excluded_box = ttk.Checkbutton(self.advanced, text=t("pl_excluded"), variable=self.vars["excluded"],
                                            command=self._keep)
        self.excluded_hint = ttk.Label(self.advanced, text=t("pl_excluded_hint"), style="Muted.TLabel", justify="left")
        self.excluded_hint.bind("<Configure>", lambda e: self.excluded_hint.configure(wraplength=max(200, e.width - 8)))
        self.unsold_box = ttk.Checkbutton(self.advanced, text=t("pl_unsold"), variable=self.vars["unsold"],
                                          command=self._keep)

    # -- filling ------------------------------------------------------------------------------------------
    def _playlist(self) -> Optional[dict]:
        return pl.find(self.app.settings.playlists, self.shown)

    def _known(self) -> dict[int, Game]:
        return {g.appid: g for g in self.app.games or []}

    def refresh(self) -> None:
        if not self.win.winfo_exists():
            return
        app, s, t = self.app, self.app.settings, self.app.t
        if self.shown != pl.PAID and self._playlist() is None:
            self.shown = s.playlists[0]["id"] if s.playlists else pl.PAID
        self.filling = True
        try:
            self.lists.delete(*self.lists.get_children())
            known = pl.paid()
            for ident, name, n in [(pl.PAID, t("pl_paid"), "" if known is None else str(len(known)))] + \
                    [(p["id"], p["name"], str(len(p["games"]))) for p in s.playlists]:
                self.lists.insert("", "end", iid=ident, values=(("▶ " if ident == s.playlist_active else "") + name, n))
            self.lists.selection_set(self.shown)
            self.lists.see(self.shown)
            paid = self.shown == pl.PAID
            options = pl.normalize_paid(s.playlist_paid) if paid else self._playlist()
            self.vars["goal"].set(self.goals[options["goal"]])
            self.vars["hours"].set(f"{options['hours']:g}")
            self.vars["parallel"].set(str(options["parallel"]))
            for key in ("excluded", "unsold"):
                self.vars[key].set(bool(options.get(key)))
            self.vars["order"].set(self.orders[options.get("order", pl.ORDER_LIST)])
            needs = options["goal"] in (pl.GOAL_TOTAL, pl.GOAL_EACH)
            self.hours_box.state(["!disabled"] if needs else ["disabled"])
            for widget in (self.order_line, self.excluded_box, self.excluded_hint, self.unsold_box, self.both, self.paid_hint):
                widget.pack_forget()
            if paid:
                self.head.set(t("pl_paid"))
                self.unsold_box.pack(anchor="w", pady=2)
                self.paid_hint.pack(fill="x", pady=(8, 0))
            else:
                self.head.set(self._playlist()["name"])
                self.order_line.pack(fill="x", pady=2)
                self.excluded_box.pack(anchor="w", pady=2)
                self.excluded_hint.pack(fill="x")
                self.both.pack(fill="both", expand=True)
                self._fill_mine()
                self._search()
            self.note.set(t("pl_empty") if not s.playlists else "" if not paid else
                          t("pl_paid_unknown") if known is None else t("pl_paid_count", n=len(known)))
        finally:
            self.filling = False
        for key in ("pl_rename", "pl_copy", "pl_delete"):
            self.list_btns[key].state(["disabled"] if paid else ["!disabled"])
        self.start_btn.state(["!disabled"] if paid or self._playlist()["games"] else ["disabled"])
        self.stop_btn.state(["disabled"] if app.playtime_scheduler is None else ["!disabled"])

    def _fill_mine(self) -> None:
        app, t, p, known = self.app, self.app.t, self._playlist(), self._known()
        marked = self.mine.selection()
        self.mine.delete(*self.mine.get_children())
        states = {}
        if app.games is not None:
            view = pl.view(pl.Preview(app.settings, self.shown))
            states = pl.game_states(p, select_games(app.games, app.done, view), known)
        snap = app.playtime_snapshot if app.playtime_scheduler is not None else None
        running = {j.appid for j in snap.running} if snap is not None else set()
        for appid in p["games"]:
            g = known.get(appid)
            state = "running" if appid in running else states.get(appid, "")
            self.mine.insert("", "end", iid=str(appid), tags=("running",) if state == "running" else
                             () if state in ("", pl.STATE_OK) else ("off",),
                             values=(g.name if g else f"App {appid}", f"{g.playtime_hours:.1f}" if g else "–",
                                     t("pl_state_" + state) if state else ""))
        self.mine.selection_set([i for i in marked if self.mine.exists(i)])
        self.count.set(t("pl_count", n=len(p["games"])))

    def _search(self) -> None:
        p = self._playlist()
        if p is None:
            return
        words, inside = self.query.get().lower().split(), set(p["games"])
        games = sorted((g for g in self.app.games or [] if g.appid not in inside
                        and all(w in g.name.lower() or w == str(g.appid) for w in words)),
                       key=lambda g: (-g.playtime_hours, g.name.lower()))
        self.found.delete(*self.found.get_children())
        for g in games[:RESULTS]:
            self.found.insert("", "end", iid=str(g.appid), values=(g.name, f"{g.playtime_hours:.1f}"))
        if self.app.games is None:
            self.found.insert("", "end", iid="-", values=(self.app.t("library_loading"), ""))

    # -- clicks ---------------------------------------------------------------------------------------------
    def _pick(self) -> None:
        chosen = self.lists.selection()
        if not self.filling and chosen and chosen[0] != self.shown:
            self.shown = chosen[0]
            self.refresh()

    def _keep(self) -> None:
        """Take the options over; nonsense in a number field falls back to what was there."""
        if self.filling or not self.win.winfo_exists():
            return
        old = self.app.settings.playlist_paid if self.shown == pl.PAID else self._playlist()
        if old is None:
            return
        fresh = {"goal": next(g for g, text in self.goals.items() if text == self.vars["goal"].get()),
                 "order": next(o for o, text in self.orders.items() if text == self.vars["order"].get()),
                 "excluded": self.vars["excluded"].get(), "unsold": self.vars["unsold"].get()}
        for key in ("hours", "parallel"):
            try:
                fresh[key] = float(self.vars[key].get().replace(",", "."))
            except ValueError:
                fresh[key] = old.get(key, pl.DEFAULTS[key])
        clean = pl.normalize_paid(fresh) if self.shown == pl.PAID else pl.normalize_playlists([{**old, **fresh}])[0]
        if clean != old:
            self.app._playlist_edit(self.shown, **fresh)
        else:
            self.refresh()

    @staticmethod
    def _ids(tree: ttk.Treeview) -> list[int]:
        return [int(i) for i in tree.selection() if i.isdigit()]

    def _add(self) -> None:
        ids = self._ids(self.found)
        if ids:
            self.app._playlist_add(self.shown, ids)
            self.note.set(self.app.status.get())

    def _fill(self) -> None:
        """The most played games that may run, until the list is full."""
        p, s = self._playlist(), self.app.settings
        blocked = set() if p["excluded"] else set(s.excluded)
        free = pl.MAX_GAMES - len(p["games"])
        games = sorted((g for g in self.app.games or [] if g.kind in ("game", "free") and g.playtime_hours > 0
                        and g.appid not in blocked and g.appid not in p["games"]), key=lambda g: -g.playtime_hours)
        if free and games:
            self.app._playlist_add(self.shown, [g.appid for g in games[:free]])
            self.note.set(self.app.status.get())

    def _remove(self) -> None:
        gone = set(self._ids(self.mine))
        if gone:
            self.app._playlist_edit(self.shown, games=[a for a in self._playlist()["games"] if a not in gone])

    def _move(self, step: int) -> None:
        marked = self._ids(self.mine)
        if marked:
            self.app._playlist_edit(self.shown, games=pl.move(self._playlist()["games"], marked, step))

    def _rename(self) -> None:
        name = self.app._playlist_ask_name(self._playlist()["name"])
        if name:
            self.app._playlist_edit(self.shown, name=name)

    def _copy(self) -> None:
        self.app._playlist_new(like=self._playlist())

    def close(self) -> None:
        self._keep()
        self.app._pl_window = None
        self.win.destroy()
