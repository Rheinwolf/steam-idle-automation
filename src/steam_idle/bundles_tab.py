"""Tab "Store search", second half (v4.5.4): cheap packs, marked rows and the Steam cart.

A mixin of :class:`app.App` next to :class:`store_search_tab.StoreSearchTabMixin`. The rules are in
:mod:`bundles` and :mod:`cart`, the words in :mod:`bundles_view`.
"""

from __future__ import annotations

import threading
import tkinter as tk
import webbrowser
from dataclasses import replace
from tkinter import messagebox, ttk
from typing import Any, Callable, Optional

from . import bundles, bundles_view as view, button_rows, cart, engine_packages, steam_packages
from . import config as cfg
from . import store_search as ss
from .i18n import steam_language
from .library import own_appids
from .virtual_table import VirtualTable

GAMES, PACKS = "games", "packs"
GREEN = "#a4d007"
NUMBERS = (("min_games", "bd_min_games", 4), ("max_price", "bd_max_price", 6), ("max_per_game", "bd_max_per", 6),
           ("min_discount", "ss_discount_min", 4), ("min_reviews", "ss_reviews_min", 4), ("min_votes", "ss_votes_min", 6))


class BundlesTabMixin:
    """Expects the attributes of :class:`app.App` and of the store search."""

    # -- building ----------------------------------------------------------------------------
    def _build_store_views(self, tab: ttk.Frame) -> ttk.Frame:
        """The switch "Games | Packs" on top, the cart below. Returns the place of the game search."""
        t = self.t
        self._cart_marks = cart.Marks()
        self._cart_busy = False
        self._bd_shelf: Optional[bundles.Shelf] = None
        self._bd_reading = False
        self._bd_stop: Optional[list[bool]] = None      # set while Steam is being asked
        self._bd_hits: list[bundles.Hit] = []
        self._bd_shown: list[bundles.Hit] = []
        self._bd_gen = 0
        self._bd_job: Optional[str] = None
        self._bd_filling = False
        self._bd_failed = ""
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(1, weight=1)
        bar = ttk.Frame(tab)
        bar.grid(row=0, column=0, sticky="w", pady=(0, 8))
        self._store_view = tk.StringVar(value=GAMES)
        for value, key in ((GAMES, "ss_kind_game"), (PACKS, "bd_tab_packs")):
            ttk.Radiobutton(bar, text=f"  {t(key)}  ", value=value, variable=self._store_view, style="Toolbutton",
                            command=self._store_view_changed).pack(side="left", padx=(0, 6))
        self._store_games, self._store_packs = ttk.Frame(tab), ttk.Frame(tab)
        self._store_games.grid(row=1, column=0, sticky="nsew")
        self._build_packs(self._store_packs)
        self._build_cart(tab)
        return self._store_games

    def _store_view_changed(self) -> None:
        packs = self._store_view.get() == PACKS
        (self._store_games if packs else self._store_packs).grid_remove()
        (self._store_packs if packs else self._store_games).grid(row=1, column=0, sticky="nsew")
        if packs:
            self._bd_on_shown()

    def _build_packs(self, tab: ttk.Frame) -> None:
        t, q = self.t, bundles.Query.from_dict(self.settings.bundles_query)
        tab.columnconfigure(0, weight=1)
        ttk.Label(tab, text=t("bd_hint"), style="Hint.TLabel", wraplength=980,
                  justify="left").grid(row=0, column=0, sticky="ew")
        row = ttk.Frame(tab)
        row.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        ttk.Label(row, text=t("ss_presets")).pack(side="left")
        self._bd_preset_map = {t(f"bd_preset_{k}"): k for k in bundles.PRESETS}
        self._bd_preset = tk.StringVar()
        box = ttk.Combobox(row, textvariable=self._bd_preset, values=list(self._bd_preset_map), width=38, state="readonly")
        box.pack(side="left", padx=(6, 12))
        box.bind("<<ComboboxSelected>>", lambda _e: self._bd_use(
            bundles.preset_query(self._bd_preset_map.get(self._bd_preset.get(), ""))))
        v = self._bd_vars = {"text": tk.StringVar(value=q.text)}
        ttk.Label(row, text=t("bd_text")).pack(side="left")
        entry = ttk.Entry(row, textvariable=v["text"], width=24)
        entry.pack(side="left", padx=(6, 12))
        entry.bind("<Return>", lambda _e: self._bd_run())
        self._bd_load_btn = ttk.Button(row, text=t("bd_load"), style="Accent.TButton", command=self._bd_load_clicked)
        self._bd_load_btn.pack(side="right")
        ttk.Button(row, text=t("ss_reset"), style="Compact.TButton",
                   command=lambda: (self._bd_preset.set(""), self._bd_use(bundles.Query()))).pack(side="right", padx=(0, 6))
        button_rows.wrap(row)

        row = ttk.Frame(tab)
        row.grid(row=2, column=0, sticky="ew", pady=(6, 0))
        for name, key, width in NUMBERS:
            v[name] = tk.StringVar()
            ttk.Label(row, text=t(key)).pack(side="left", padx=(0, 4))
            entry = ttk.Entry(row, textvariable=v[name], width=width)
            entry.pack(side="left", padx=(0, 10))
            entry.bind("<Return>", lambda _e: self._bd_run())
        button_rows.wrap(row)
        row = ttk.Frame(tab)
        row.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        self._bd_choices = {"owned": {t(f"bd_owned_{k}"): k for k in bundles.OWNED},
                            "kind": {t("ss_tri_any") if k == "any" else t(f"bd_kind_{k}"): k for k in bundles.KINDS}}
        for name, text, width in (("owned", t("bd_owned"), 26), ("kind", t("ss_col_kind") + ":", 14)):
            v[name] = tk.StringVar()
            ttk.Label(row, text=text).pack(side="left", padx=(0, 4))
            box = ttk.Combobox(row, textvariable=v[name], values=list(self._bd_choices[name]), width=width,
                               state="readonly")
            box.pack(side="left", padx=(0, 12))
            box.bind("<<ComboboxSelected>>", lambda _e: self._bd_run())
        v["adult"] = tk.BooleanVar()
        ttk.Checkbutton(row, text=t("bd_adult"), variable=v["adult"], command=self._bd_run).pack(side="left")
        self._bd_opts_open = tk.BooleanVar(value=False)
        options = ttk.Frame(tab)

        def fold() -> None:
            if self._bd_opts_open.get():
                options.grid(row=5, column=0, sticky="ew", pady=(4, 0))
            else:
                options.grid_remove()
        ttk.Checkbutton(row, text="▸ " + t("ss_options"), variable=self._bd_opts_open, style="Toolbutton",
                        command=fold).pack(side="left", padx=(12, 0))
        button_rows.wrap(row)
        self._bd_build_options(options)
        self._bd_status = tk.StringVar(value=t("bd_first"))
        ttk.Label(tab, textvariable=self._bd_status, style="Hint.TLabel", wraplength=980,
                  justify="left").grid(row=6, column=0, sticky="ew", pady=(6, 4))

        self._bd_table: VirtualTable = VirtualTable(
            tab, columns=(("mark", view.ON, 36, "center", False), *(
                (c, t(view.HEADS[c]), view.WIDTHS[c], "w" if c in ("name", "kind") else "e", c == "name")
                for c in bundles.COLUMNS)),
            height=14, row_height=max(24, int(round(26 * getattr(self, "_ui_scale", 1.0)))), selectmode="browse",
            on_activate=self._bd_activate, on_context_menu=self._bd_menu, column_filters=True,
            filter_placeholder=t("col_filter_placeholder"), mark_column="mark",
            on_mark=lambda rows, extend: self._cart_toggle([cart.of_pack(h.pack) for h in rows], extend))
        self._bd_table.tag_configure("marked", foreground=GREEN)
        for c in bundles.COLUMNS:
            if c != "kind":
                self._bd_table.tree.heading(c, command=lambda k=c: self._bd_sort(k))
        self._bd_table.frame.grid(row=7, column=0, sticky="nsew")
        tab.rowconfigure(7, weight=1)
        self._bd_sorting = (q.sort, q.desc)
        self._bd_fill(q)
        for name in ("text", *(n[0] for n in NUMBERS)):
            v[name].trace_add("write", lambda *_a: self._bd_typed())

    def _bd_build_options(self, box: ttk.Frame) -> None:
        """Options of the pack list and of the cart, all in config.json."""
        t, s = self.t, self.settings
        self._bd_opts: dict[str, tuple[Any, Optional[dict[str, str]]]] = {}

        def line() -> ttk.Frame:
            row = ttk.Frame(box)
            row.pack(fill="x", pady=(3, 0))
            return row

        def check(row: ttk.Frame, key: str, text: str) -> None:
            var = tk.BooleanVar(value=bool(getattr(s, key)))
            self._bd_opts[key] = (var, None)
            ttk.Checkbutton(row, text=t(text), variable=var, command=self._bd_options_changed).pack(side="left", padx=(0, 14))

        def number(row: ttk.Frame, key: str, text: str, low: float, high: float, step: float) -> None:
            var = tk.StringVar(value=f"{getattr(s, key):g}")
            self._bd_opts[key] = (var, None)
            ttk.Label(row, text=t(text)).pack(side="left", padx=(0, 4))
            spin = ttk.Spinbox(row, from_=low, to=high, increment=step, width=8, textvariable=var,
                               command=self._bd_options_changed)
            spin.pack(side="left", padx=(0, 14))
            for event in ("<FocusOut>", "<Return>"):
                spin.bind(event, lambda _e: self._bd_options_changed())

        def choice(row: ttk.Frame, key: str, text: str, names: dict[str, str]) -> None:
            var = tk.StringVar(value=names[getattr(s, key)])
            self._bd_opts[key] = (var, {text_: k for k, text_ in names.items()})
            ttk.Label(row, text=t(text)).pack(side="left", padx=(0, 4))
            combo = ttk.Combobox(row, textvariable=var, values=list(names.values()), width=34, state="readonly")
            combo.pack(side="left", padx=(0, 14))
            combo.bind("<<ComboboxSelected>>", lambda _e: self._bd_options_changed())

        row = line()
        check(row, "bundles_auto", "bd_opt_auto")
        number(row, "bundles_cache_hours", "bd_opt_hours", 1, 720, 1)
        number(row, "bundles_full_days", "bd_opt_full", 1, 365, 1)
        button_rows.wrap(row)
        row = line()
        number(row, "bundles_pause_ms", "bd_opt_pause", 250, 10000, 250)
        number(row, "bundles_limit", "ss_opt_limit", 0, 1_000_000, 1000)
        choice(row, "bundles_double", "ss_opt_double", {
            "store": t("ss_dbl_store"), "content": t("bd_dbl_content"), "mark": t("bd_dbl_mark"),
            "steamdb": t("ss_dbl_steamdb")})
        button_rows.wrap(row)
        row = line()
        check(row, "cart_confirm", "cart_opt_confirm")
        number(row, "cart_warn_total", "cart_opt_warn", 0, 10000, 10)
        check(row, "cart_unmark", "cart_opt_unmark")
        button_rows.wrap(row)
        row = line()
        number(row, "cart_max_items", "cart_opt_max", 1, 200, 10)
        number(row, "cart_batch", "cart_opt_batch", 1, 50, 1)
        number(row, "cart_pause_ms", "cart_opt_pause", 250, 10000, 250)
        choice(row, "cart_open", "cart_opt_open", {k: t(f"cart_open_{k}") for k in cart.OPEN})
        button_rows.wrap(row)

    def _bd_options_changed(self) -> None:
        s = self.settings
        for key, (var, names) in self._bd_opts.items():
            value = var.get()
            if names is not None:
                value = names.get(value, getattr(s, key))
            elif isinstance(value, str):
                value = ss._num(value)
                value = getattr(s, key) if value is None else value
            setattr(s, key, value)
        for key, value in {**bundles.options_from(s), **cart.options_from(s)}.items():
            setattr(s, key, value)
        self._save_settings(s)
        self._cart_all_btn.configure(text=view.mark_all_text(self.t, s))
        self._bd_show()

    # -- the form ----------------------------------------------------------------------------
    def _bd_fill(self, q: bundles.Query) -> None:
        self._bd_filling = True
        try:
            v = self._bd_vars
            v["text"].set(q.text)
            for name, _key, _width in NUMBERS:
                value = getattr(q, name)
                v[name].set("" if value is None else f"{value:g}")
            for name in ("owned", "kind"):
                v[name].set(next(text for text, k in self._bd_choices[name].items() if k == getattr(q, name)))
            v["adult"].set(q.adult)
            self._bd_sorting = (q.sort, q.desc)
        finally:
            self._bd_filling = False

    def _bd_query(self) -> bundles.Query:
        v = self._bd_vars
        raw: dict[str, Any] = {name: ss._num(v[name].get()) for name, _key, _width in NUMBERS}
        return bundles.Query.from_dict({
            **raw, "text": v["text"].get().strip(), "adult": bool(v["adult"].get()),
            **{name: self._bd_choices[name].get(v[name].get(), "") for name in ("owned", "kind")},
            "sort": self._bd_sorting[0], "desc": self._bd_sorting[1]})

    def _bd_use(self, q: bundles.Query) -> None:
        self._bd_fill(q)
        self._bd_run()

    def _bd_typed(self) -> None:
        if self._bd_filling or not self.settings.store_search_live:
            return
        if self._bd_job is not None:
            self.root.after_cancel(self._bd_job)
        self._bd_job = self.root.after(max(0, self.settings.store_search_delay_ms), self._bd_run)

    def _bd_sort(self, column: str) -> None:
        key, desc = self._bd_sorting
        self._bd_sorting = (column, not desc if key == column else column in bundles.HIGH_FIRST)
        self._bd_run()

    # -- loading -----------------------------------------------------------------------------
    def _bd_on_shown(self) -> None:
        """The packs became visible: read the cache once, then ask Steam if it is too old."""
        if self._bd_shelf is not None and (self._bd_shelf.current or self._bd_stop is not None):
            self._bd_run()
            self._bd_auto()
            return
        if self._bd_reading:
            return
        self._bd_reading = True
        folder, settings = cfg.CACHE_DIR, replace(self.settings)

        def work() -> None:
            shelf = steam_packages.shelf(folder, settings)

            def done() -> None:
                self._bd_reading = False
                self._bd_shelf = shelf
                self._bd_run()
                self._bd_auto()
            self.events.put(("call", done))
        threading.Thread(target=work, name="packs-read", daemon=True).start()

    def _bd_follow(self) -> None:
        """Once a second (v4.6.2): the package catalog has news for the list on show."""
        shelf = getattr(self, "_bd_shelf", None)
        if shelf is None or not self._store_packs.winfo_viewable():
            return
        if not shelf.current and self._bd_stop is None:
            self._bd_on_shown()
        elif self.settings.pkgs_on:
            self._bd_state()

    def _bd_auto(self) -> None:
        s = self.settings
        if s.bundles_auto and not s.pkgs_on and not self._bd_failed and self._bd_shelf.due(s.bundles_cache_hours):
            self._bd_load()

    def _bd_load_clicked(self) -> None:
        if self._bd_stop is not None:
            self._bd_stop[0] = True
        elif self.settings.pkgs_on:                 # v4.6.2: the package catalog provides the list
            self._pkgs_pause() if self.packages.status.state == steam_packages.RUNNING else self._pkgs_start()
            self._bd_state()
        elif self._bd_shelf is not None:
            self._bd_load(force=not self._bd_shelf.walk)

    def _bd_load(self, force: bool = False) -> None:
        if self._bd_stop is not None or self._bd_shelf is None:
            return
        t, shelf, settings = self.t, self._bd_shelf, replace(self.settings)
        stop = self._bd_stop = [False]
        self._bd_failed = ""
        path, language = cfg.CACHE_DIR / bundles.CACHE_FILE, steam_language(t.language)
        self._bd_load_btn.configure(text=t("xt_stop"))
        self._stop_tools["packs"] = (lambda: stop.__setitem__(0, True), lambda: self._bd_stop is stop)

        def moved(done: int, total: int, found: int) -> None:
            def show() -> None:
                if self._bd_stop is stop:
                    self._bd_progress = t("bd_loading", done=done, total=total, n=self._fmt_int(found))
                    if done == 1 or done % 20 == 0:
                        self._bd_run()          # there is more to find now
                    self._bd_state()
            self.events.put(("call", show))

        def work() -> None:
            try:
                error = bundles.refresh(path, shelf, settings, language=language, force=force, on_progress=moved,
                                        should_stop=lambda: stop[0])
            except Exception as exc:  # noqa: BLE001 - a broken answer must not take the app down
                error = exc.__class__.__name__

            def done() -> None:
                self._bd_stop, self._bd_progress, self._bd_failed = None, "", error
                if error:
                    self.log(t("bd_failed", error=error))
                self._bd_run()
            self.events.put(("call", done))
        threading.Thread(target=work, name="packs", daemon=True).start()

    # -- searching ---------------------------------------------------------------------------
    def _bd_run(self) -> None:
        if self._bd_filling or self._bd_shelf is None:
            return
        if self._bd_job is not None:
            self.root.after_cancel(self._bd_job)
            self._bd_job = None
        query = self._bd_query()
        if self.settings.bundles_query != query.to_dict():
            self.settings.bundles_query = query.to_dict()
            self._ss_save_later()
        self._bd_gen += 1
        gen, packs, owned = self._bd_gen, self._bd_shelf.packs, own_appids(self.games or [])

        def work() -> None:
            hits = bundles.search(packs, query, owned)

            def done() -> None:
                if gen == self._bd_gen:
                    self._bd_hits = hits
                    self._bd_show()
            self.events.put(("call", done))
        threading.Thread(target=work, name="pack-search", daemon=True).start()

    def _bd_show(self) -> None:
        limit = self.settings.bundles_limit
        self._bd_shown = self._bd_hits[:limit] if limit else self._bd_hits
        self._bd_table.set_data(self._bd_shown, self._bd_format, key_fn=lambda h: h.pack.key)
        self._bd_state()

    def _bd_state(self) -> None:
        t, shelf = self.t, self._bd_shelf
        parts = []
        if shelf is not None and shelf.packs:
            parts.append(t("bd_state", hits=self._fmt_int(len(self._bd_hits)), n=self._fmt_int(len(shelf.packs)),
                           when=view.day(shelf.fetched, clock=True) or "…"))
            if len(self._bd_shown) < len(self._bd_hits):
                parts.append(t("bd_shown", n=self._fmt_int(len(self._bd_shown))))
        elif self._bd_stop is None:
            parts.append(t("bd_first"))
        if self._bd_stop is not None:
            parts.append(getattr(self, "_bd_progress", "") or t("ss_searching"))
        elif self._bd_failed:
            parts.append(t("bd_failed", error=self._bd_failed))
        button = "xt_stop" if self._bd_stop is not None else "bd_refresh" if shelf is not None and shelf.fetched else "bd_load"
        if self.settings.pkgs_on and self._bd_stop is None and self.packages is not None:
            parts.append(engine_packages.pack_state(t, self.packages.status))
            button = engine_packages.pack_button(self.packages.status)
        self._bd_status.set(" · ".join(parts))
        self._bd_load_btn.configure(text=t(button))

    # -- rows --------------------------------------------------------------------------------
    def _bd_format(self, _index: int, h: bundles.Hit) -> tuple:
        on = h.pack.key in self._cart_marks
        return ((view.ON if on else view.OFF, *(view.cell(self.t, h, c, self._fmt_int) for c in bundles.COLUMNS)),
                ("marked",) if on else ())

    def _bd_activate(self, _index: int, h: bundles.Hit) -> None:
        self._bd_do(self.settings.bundles_double, h.pack)

    def _bd_do(self, action: str, pack: bundles.Pack) -> None:
        if action == "content":
            self._bd_contents(pack)
        elif action == "mark":
            self._cart_toggle([cart.of_pack(pack)])
        elif action == "steamdb":
            webbrowser.open(f"https://steamdb.info/{pack.kind}/{pack.id}/")
        else:
            webbrowser.open(pack.url)

    def _bd_menu(self, _index: int, h: bundles.Hit, event: tk.Event) -> None:
        t, menu = self.t, tk.Menu(self.root, tearoff=0)
        for key, action in (("cart_unmark" if h.pack.key in self._cart_marks else "cart_mark", "mark"),
                            ("bd_ctx_content", "content"), ("ss_ctx_store", "store"), ("ss_ctx_steamdb", "steamdb")):
            menu.add_command(label=t(key), command=lambda a=action: self._bd_do(a, h.pack))
        menu.add_separator()
        menu.add_command(label=t("ss_ctx_copy_name"), command=lambda: self._ss_copy(h.pack.name))
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _bd_contents(self, pack: bundles.Pack) -> None:
        t = self.t
        text = self._store_text_window(t("bd_content_title", name=pack.name), t("ss_searching"))[1]
        mine, language = own_appids(self.games or []), steam_language(t.language)

        def work() -> None:
            try:
                body = view.content_text(t, bundles.contents(pack, language=language), mine)
            except bundles.BundleError as exc:
                body = t("cart_err_network", error=str(exc))
            self.events.put(("call", lambda: self._store_set_text(text, body)))
        threading.Thread(target=work, name="pack-content", daemon=True).start()

    def _bd_find_game(self, appid: int) -> None:
        """From the game list: which packs hold this game?"""
        self._store_view.set(PACKS)
        self._bd_fill(bundles.Query(text=f"app:{appid}", owned="any", min_games=None, adult=True))
        self._store_view_changed()

    # -- small windows -----------------------------------------------------------------------
    def _store_text_window(self, title: str, body: str, head: str = "") -> tuple[tk.Toplevel, tk.Text, ttk.Frame]:
        win = tk.Toplevel(self.root)
        win.title(title)
        win.transient(self.root)
        win.bind("<Escape>", lambda _e: win.destroy())
        buttons = ttk.Frame(win, padding=(12, 4, 12, 10))
        buttons.pack(side="bottom", fill="x")
        ttk.Button(buttons, text=self.t("ss_close"), command=win.destroy).pack(side="right")
        if head:
            ttk.Label(win, text=head, wraplength=640, justify="left", padding=(12, 10, 12, 4)).pack(fill="x")
        holder = ttk.Frame(win, padding=(12, 6))
        holder.pack(fill="both", expand=True)
        text = tk.Text(holder, wrap="word", width=78, height=20, padx=10, pady=8, background="#1b2838",
                       foreground="#e3eaf0", insertbackground="#e3eaf0", relief="flat")
        scroll = ttk.Scrollbar(holder, orient="vertical", command=text.yview)
        text.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        text.pack(side="left", fill="both", expand=True)
        self._store_set_text(text, body)
        return win, text, buttons

    @staticmethod
    def _store_set_text(text: tk.Text, body: str) -> None:
        try:
            text.configure(state="normal")
            text.delete("1.0", "end")
            text.insert("1.0", body)
            text.configure(state="disabled")
        except tk.TclError:
            pass                            # closed in the meantime

    # -- marks and the cart ------------------------------------------------------------------
    def _build_cart(self, tab: ttk.Frame) -> None:
        t = self.t
        self._cart_text = tk.StringVar(value=t("cart_none"))
        bar = ttk.Frame(tab)
        bar.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        ttk.Label(bar, textvariable=self._cart_text, style="Hint.TLabel", wraplength=980,
                  justify="left").pack(anchor="w")
        row = ttk.Frame(bar)
        row.pack(fill="x", pady=(4, 0))
        self._cart_add_btn = ttk.Button(row, text="🛒 " + t("cart_add"), style="Accent.TButton", command=self._cart_add,
                                        state="disabled")
        self._cart_add_btn.pack(side="left")
        ttk.Button(row, text=t("cart_open_btn"), command=lambda: self._cart_show("")).pack(side="left", padx=(6, 0))
        self._cart_all_btn = ttk.Button(row, text=view.mark_all_text(t, self.settings), style="Compact.TButton",
                                        command=self._cart_mark_all)
        self._cart_all_btn.pack(side="left", padx=(12, 0))
        self._cart_clear_btn = ttk.Button(row, text=t("cart_unmark_all"), style="Compact.TButton",
                                          command=self._cart_clear, state="disabled")
        self._cart_clear_btn.pack(side="left", padx=(6, 0))
        button_rows.wrap(row)

    def _cart_toggle(self, marks: list[cart.Mark], extend: bool = False) -> None:
        """One row: the other way round. Several (Shift): all of them marked."""
        if extend:
            self._cart_marks.set(marks)
        else:
            for mark in marks:
                self._cart_marks.toggle(mark)
        self._cart_changed()

    def _cart_mark_all(self) -> None:
        if self._store_view.get() == PACKS:
            marks = [cart.of_pack(h.pack) for h in self._bd_table.shown_items()]
        else:
            marks = [cart.of_app(h.appid, h.app) for h in self._ss_vtable.shown_items() if not h.owned]
        self._cart_marks.set(marks[:self.settings.cart_max_items])
        self._cart_changed()

    def _cart_clear(self) -> None:
        self._cart_marks.clear()
        self._cart_changed()

    def _cart_changed(self) -> None:
        t, marks = self.t, self._cart_marks
        self._cart_text.set(t("cart_marked", n=len(marks), sum=view.money(t, marks.total)) if len(marks)
                            else t("cart_none"))
        self._cart_buttons()
        for table in (self._bd_table, self._ss_vtable):
            if table is not None:
                table.repaint()

    def _cart_buttons(self) -> None:
        state = "normal" if len(self._cart_marks) and not self._cart_busy else "disabled"
        self._cart_add_btn.configure(state=state)
        self._cart_clear_btn.configure(state=state)

    def _cart_client(self) -> cart.Client:
        key = "free_steam_login_secure"
        login = self.vars[key].get() if key in self.vars else getattr(self.settings, key)
        return cart.Client(login, self.settings.price_country)

    def _cart_work(self, name: str, status: str, work: Callable[[], Any], then: Callable[[Any], None]) -> None:
        """Run ``work`` beside the window; its answer or its error comes back on the Tk thread."""
        self._cart_busy = True
        self._cart_buttons()
        self._cart_text.set(status)

        def run() -> None:
            try:
                answer = work()
            except Exception as exc:  # noqa: BLE001 - shown to the person
                answer = exc

            def done() -> None:
                self._cart_busy = False
                self._cart_changed()
                if isinstance(answer, Exception):
                    text = view.error_text(self.t, answer)
                    self.log(text)
                    messagebox.showwarning(self.t("cart_title"), text, parent=self.root)
                else:
                    then(answer)
            self.events.put(("call", done))
        threading.Thread(target=run, name=name, daemon=True).start()

    def _cart_add(self) -> None:
        """First today's prices and the list, then the cart. Buying is never part of it."""
        if self._cart_busy or not len(self._cart_marks):
            return
        t, client, marks = self.t, self._cart_client(), self._cart_marks.all()
        if not client.signed_in:
            messagebox.showwarning(t("cart_title"), t("cart_err_login"), parent=self.root)
            return
        owned, limit, language = own_appids(self.games or []), self.settings.cart_max_items, steam_language(t.language)
        self._cart_work("cart-check", t("cart_checking"),
                        lambda: cart.check(marks, owned, client.content(), limit, language=language),
                        lambda plan: self._cart_checked(client, plan))

    def _cart_checked(self, client: cart.Client, plan: cart.Plan) -> None:
        t, s = self.t, self.settings
        if not plan.lines:
            text = view.plan_text(t, plan, s.cart_max_items).strip()
            self._store_text_window(t("cart_title"), text, t("cart_nothing"))
            return
        if not s.cart_confirm:
            self._cart_go(client, plan)
            return
        head = t("cart_head", n=len(plan.lines), sum=view.money(t, plan.total))
        win, _text, buttons = self._store_text_window(t("cart_title"), view.plan_text(t, plan, s.cart_max_items), head)

        def go() -> None:
            win.destroy()
            self._cart_go(client, plan)
        button = ttk.Button(buttons, text=t("cart_go"), style="Accent.TButton", command=go)
        button.pack(side="right", padx=(0, 6))
        button.focus_set()
        self._cart_window = win, go

    def _cart_go(self, client: cart.Client, plan: cart.Plan) -> None:
        t, s = self.t, replace(self.settings)
        if self._cart_busy:
            return
        if 0 < s.cart_warn_total * 100 < plan.total and not messagebox.askyesno(
                t("cart_title"), t("cart_warn", sum=view.money(t, s.cart_warn_total * 100)), parent=self.root):
            return
        stop = [False]
        self._stop_tools["cart"] = (lambda: stop.__setitem__(0, True), lambda: self._cart_busy)

        def moved(done: int, total: int) -> None:
            self.events.put(("call", lambda: self._cart_busy and self._cart_text.set(
                t("cart_adding", done=done, total=total))))
        self._cart_work("cart", t("cart_adding", done=0, total=len(plan.lines)),
                        lambda: client.add(plan.lines, batch=s.cart_batch, wait=s.cart_pause_ms / 1000,
                                           should_stop=lambda: stop[0], on_progress=moved),
                        lambda added: self._cart_added(plan, added))

    def _cart_added(self, plan: cart.Plan, added: cart.Added) -> None:
        text = view.result_text(self.t, added)
        if self.settings.cart_unmark:
            self._cart_marks.drop(x.mark.key for x in added.done)
            self._cart_marks.drop(m.key for m, why in plan.left_out if why in (cart.IN_CART, cart.OWNED))
            self._cart_changed()
        self.log(text)
        self._cart_text.set(text)
        if added.done:
            self._cart_show(self.settings.cart_open)

    def _cart_show(self, where: str) -> None:
        """Open the cart; "" = the button, which always opens something."""
        address = view.cart_address(where or ("steam" if self.settings.cart_open == "steam" else "browser"))
        if address:
            webbrowser.open(address)
