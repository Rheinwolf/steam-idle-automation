"""Main tab "Store search" (v3.9.2) – the Tk side of :mod:`store_search`.

A mixin of :class:`app.App`: everything here uses the app's translator, settings, event queue
and the Steam catalog it keeps in ``self._catalog``. The search itself runs in a thread
(280,000 apps take about a second), only the result is drawn on the Tk thread.
"""

from __future__ import annotations

import threading
import tkinter as tk
import webbrowser
from dataclasses import replace
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog, ttk
from typing import Any, Optional

from . import beat_times, bundles_view, cart, catalog, game_facts, protondb
from . import config as cfg
from . import store_search as ss
from .i18n import steam_language
from .virtual_table import VirtualTable

GREEN = "#a4d007"
AMBER = "#f0b429"
MUTED = "#8f98a0"

KIND_CHOICES = ("game", "dlc", "demo", "software", "music", "mod", "video", "tool")
ROW_KINDS = KIND_CHOICES + ("no_store", "unknown")   # singular names in the table ("Game", not "Games")
COL_WIDTH = {"appid": 80, "name": 260, "kind": 80, "ach": 70, "price": 96, "orig": 78, "discount": 60, "ppa": 80,
             "reviews": 92, "votes": 80, "released": 90, "platforms": 96, "deck": 76, "beat": 130, "proton": 110, "cards": 50, "tags": 220,
             "dev": 150, "pub": 150, "owned": 54}
COL_ANCHOR = {"appid": "e", "ach": "e", "price": "e", "orig": "e", "discount": "e", "ppa": "e", "reviews": "e",
              "votes": "e", "beat": "e", "cards": "center", "owned": "center", "deck": "center"}
COL_SORT = {"platforms": None, "cards": None, "tags": None, "owned": "owned"}   # columns -> sort key
FACT_OPTIONS = {"opt_facts": "store_search_facts_limit", "opt_proton_days": "proton_cache_days",
                "opt_proton_pause": "proton_pause_ms"}


class StoreSearchTabMixin:
    """Builds and drives the "Store search" tab. Expects the attributes of :class:`app.App`."""

    # -- building ------------------------------------------------------------------------------
    def _build_store_search(self, tab: ttk.Frame) -> None:
        t = self.t
        s = self.settings
        self._ss_gen = 0
        self._ss_busy = False
        self._ss_job: Optional[str] = None
        self._ss_hits: list = []
        self._ss_all_hits: list = []
        self._ss_tags: Optional[ss.TagNames] = None
        self._ss_tags_busy = False
        self._ss_vtable: Optional[VirtualTable] = None
        self._ss_vars: dict[str, Any] = {}
        self._ss_result: Optional[ss.Result] = None
        self._ss_facts = game_facts.GameFacts()
        self._ss_facts_stop: Optional[list[bool]] = None    # set while times and ratings are being loaded
        tab = self._build_store_views(tab)      # v4.5.4: games | packs, and the cart below
        tab.columnconfigure(0, weight=1)

        top = ttk.Frame(tab)
        top.grid(row=0, column=0, sticky="ew")
        ttk.Label(top, text=t("ss_title"), style="Section.TLabel").pack(side="left")
        ttk.Button(top, text=t("ss_export"), style="Compact.TButton",
                   command=self._ss_export).pack(side="right")
        ttk.Button(top, text=t("ss_help_btn"), style="Compact.TButton",
                   command=self._ss_show_help).pack(side="right", padx=(0, 6))
        self._ss_catalog_btn = ttk.Button(top, text=t("ss_catalog_on"), style="Accent.TButton",
                                          command=self._ss_enable_catalog)
        self._ss_info_var = tk.StringVar(value="")
        ttk.Label(tab, textvariable=self._ss_info_var, style="Hint.TLabel", wraplength=980,
                  justify="left").grid(row=1, column=0, sticky="ew", pady=(4, 6))

        # basic row 1: ready-made searches
        row1 = ttk.Frame(tab)
        row1.grid(row=2, column=0, sticky="ew")
        ttk.Label(row1, text=t("ss_presets")).pack(side="left")
        self._ss_preset_var = tk.StringVar(value="")
        self._ss_preset_combo = ttk.Combobox(row1, textvariable=self._ss_preset_var, width=46, state="readonly")
        self._ss_preset_combo.pack(side="left", padx=(6, 6))
        self._ss_preset_combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_apply_preset())
        ttk.Button(row1, text=t("ss_preset_save"), style="Compact.TButton",
                   command=self._ss_save_preset).pack(side="left")
        ttk.Button(row1, text=t("ss_preset_delete"), style="Compact.TButton",
                   command=self._ss_delete_preset).pack(side="left", padx=(6, 0))
        self._ss_facts_btn = ttk.Button(row1, text=t("ss_facts_btn"), style="Compact.TButton",
                                        command=self._ss_load_facts)
        self._ss_facts_btn.pack(side="right")
        self._ss_refresh_presets()

        # basic row 2: the search line
        row2 = ttk.Frame(tab)
        row2.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        row2.columnconfigure(1, weight=1)
        ttk.Label(row2, text=t("ss_line")).grid(row=0, column=0, sticky="w")
        q = ss.Query.from_dict(s.store_search_query)
        self._ss_text = tk.StringVar(value=q.text)
        entry = ttk.Entry(row2, textvariable=self._ss_text)
        entry.grid(row=0, column=1, sticky="ew", padx=(6, 6))
        entry.bind("<Return>", lambda _e: self._ss_run())
        self._ss_text.trace_add("write", lambda *_: self._ss_typed())
        ttk.Button(row2, text=t("ss_search"), style="Accent.TButton", command=self._ss_run).grid(row=0, column=2)
        ttk.Button(row2, text=t("ss_reset"), style="Compact.TButton",
                   command=self._ss_reset).grid(row=0, column=3, padx=(6, 0))
        ttk.Label(row2, text=t("ss_line_hint"), style="Muted.TLabel", wraplength=900,
                  justify="left").grid(row=1, column=1, columnspan=3, sticky="w", pady=(2, 0))

        # "Advanced": the whole form + display options
        self._ss_adv_open = tk.BooleanVar(value=False)
        self._ss_adv_btn = ttk.Checkbutton(tab, text=t("ss_advanced"), variable=self._ss_adv_open,
                                           style="Toolbutton", command=self._ss_toggle_advanced)
        self._ss_adv_btn.grid(row=4, column=0, sticky="w", pady=(6, 0))
        self._ss_adv = ttk.Frame(tab)
        self._ss_build_form(self._ss_adv, q)

        self._ss_status = tk.StringVar(value="")
        ttk.Label(tab, textvariable=self._ss_status, style="Hint.TLabel").grid(row=6, column=0, sticky="w",
                                                                                pady=(6, 4))
        self._ss_table_holder = ttk.Frame(tab)
        self._ss_table_holder.grid(row=7, column=0, sticky="nsew")
        tab.rowconfigure(7, weight=1)
        self._ss_build_table()
        self._ss_update_info()

    def _ss_build_form(self, box: ttk.Frame, q: ss.Query) -> None:
        t = self.t
        s = self.settings
        v = self._ss_vars
        tags = self._ss_tag_names()

        def num(name: str, value: Any, width: int = 8) -> ttk.Entry:
            v[name] = tk.StringVar(value="" if value is None else f"{value:g}" if isinstance(value, float) else str(value))
            ent = ttk.Entry(grid_row, textvariable=v[name], width=width)
            ent.bind("<Return>", lambda _e: self._ss_run())
            v[name].trace_add("write", lambda *_: self._ss_typed())
            return ent

        def label(text_key: str) -> None:
            ttk.Label(grid_row, text=t(text_key)).pack(side="left", padx=(10, 4))

        def tri(name: str, text_key: str, value: str) -> None:
            labels = {k: t(f"ss_tri_{k}") for k in ss.TRI}
            v[name] = tk.StringVar(value=labels.get(value, labels["any"]))
            v[name + "_map"] = {lab: k for k, lab in labels.items()}
            label(text_key)
            combo = ttk.Combobox(grid_row, textvariable=v[name], values=list(labels.values()), width=14,
                                 state="readonly")
            combo.pack(side="left")
            combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_run())

        # 1: kinds
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        ttk.Label(grid_row, text=t("ss_kinds")).pack(side="left")
        for kind in KIND_CHOICES:
            var = tk.BooleanVar(value=kind in q.kinds)
            v["kind_" + kind] = var
            ttk.Checkbutton(grid_row, text=t(f"ss_kind_{kind}"), variable=var,
                            command=self._ss_run).pack(side="left", padx=(8, 0))
        # 2: numbers
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        ttk.Label(grid_row, text=t("ss_ach")).pack(side="left")
        num("ach_min", q.ach_min).pack(side="left", padx=(4, 2))
        ttk.Label(grid_row, text="–").pack(side="left")
        num("ach_max", q.ach_max).pack(side="left", padx=(2, 0))
        label("ss_price")
        num("price_min", q.price_min).pack(side="left", padx=(0, 2))
        ttk.Label(grid_row, text="–").pack(side="left")
        num("price_max", q.price_max).pack(side="left", padx=(2, 0))
        label("ss_discount_min")
        num("discount_min", q.discount_min, 5).pack(side="left")
        label("ss_ppa_max")
        num("ppa_max", q.ppa_max).pack(side="left")
        # 3: reviews, year
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        ttk.Label(grid_row, text=t("ss_reviews_min")).pack(side="left")
        num("reviews_min", q.reviews_min, 5).pack(side="left", padx=(4, 0))
        label("ss_votes_min")
        num("votes_min", q.votes_min).pack(side="left")
        label("ss_year")
        num("year_from", q.year_from, 6).pack(side="left", padx=(0, 2))
        ttk.Label(grid_row, text="–").pack(side="left")
        num("year_to", q.year_to, 6).pack(side="left", padx=(2, 0))
        # 4 + 5: three-way switches
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        tri("owned", "ss_owned", q.owned)
        tri("f2p", "ss_f2p", q.f2p)
        tri("free", "ss_free", q.free)
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        tri("soon", "ss_soon", q.soon)
        tri("cards", "ss_cards", q.cards)
        tri("vr", "ss_vr", q.vr)
        # 6: platforms + deck
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        ttk.Label(grid_row, text=t("ss_platforms")).pack(side="left")
        for plat in ("windows", "mac", "linux"):
            var = tk.BooleanVar(value=plat in q.platforms)
            v["plat_" + plat] = var
            ttk.Checkbutton(grid_row, text=t(f"ss_plat_{plat}"), variable=var,
                            command=self._ss_run).pack(side="left", padx=(8, 0))
        deck_labels = {k: t(f"ss_deck_{k}") for k in ss.DECK}
        v["deck"] = tk.StringVar(value=deck_labels.get(q.deck, deck_labels["any"]))
        v["deck_map"] = {lab: k for k, lab in deck_labels.items()}
        label("ss_deck")
        combo = ttk.Combobox(grid_row, textvariable=v["deck"], values=list(deck_labels.values()), width=16,
                             state="readonly")
        combo.pack(side="left")
        combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_run())
        # playthrough time + ProtonDB
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(4, 0))
        ttk.Label(grid_row, text=t("ss_beat")).pack(side="left")
        num("beat_min", q.beat_min).pack(side="left", padx=(4, 2))
        ttk.Label(grid_row, text="–").pack(side="left")
        num("beat_max", q.beat_max).pack(side="left", padx=(2, 0))
        proton_labels = {k: t(f"ss_proton_{k}") for k in ss.PROTON_MIN}
        v["proton"] = tk.StringVar(value=proton_labels.get(q.proton, proton_labels["any"]))
        v["proton_map"] = {lab: k for k, lab in proton_labels.items()}
        label("ss_proton")
        combo = ttk.Combobox(grid_row, textvariable=v["proton"], values=list(proton_labels.values()), width=16,
                             state="readonly")
        combo.pack(side="left")
        combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_run())
        # 7: tags, categories, developer, publisher
        for key, value in (("tags_all", ", ".join(tags.tag_name(x) for x in q.tags_all)),
                           ("tags_none", ", ".join(tags.tag_name(x) for x in q.tags_none)),
                           ("cats_all", ", ".join(tags.cat_name(x) for x in q.cats_all)),
                           ("dev", q.dev), ("pub", q.pub)):
            grid_row = ttk.Frame(box)
            grid_row.pack(fill="x", pady=(4, 0))
            ttk.Label(grid_row, text=t(f"ss_{key}"), width=24).pack(side="left")
            v[key] = tk.StringVar(value=value)
            ent = ttk.Entry(grid_row, textvariable=v[key])
            ent.pack(side="left", fill="x", expand=True)
            ent.bind("<Return>", lambda _e: self._ss_run())
            v[key].trace_add("write", lambda *_: self._ss_typed())
        ttk.Label(box, text=t("ss_tags_hint"), style="Muted.TLabel", wraplength=900,
                  justify="left").pack(fill="x", pady=(2, 0))
        # 8: sorting + limit + details only
        grid_row = ttk.Frame(box)
        grid_row.pack(fill="x", pady=(6, 0))
        sort_labels = {k: t(f"ss_sort_{k}") for k in ss.SORTS}
        v["sort"] = tk.StringVar(value=sort_labels.get(q.sort, sort_labels["relevance"]))
        v["sort_map"] = {lab: k for k, lab in sort_labels.items()}
        ttk.Label(grid_row, text=t("ss_sort")).pack(side="left")
        combo = ttk.Combobox(grid_row, textvariable=v["sort"], values=list(sort_labels.values()), width=24,
                             state="readonly")
        combo.pack(side="left", padx=(4, 0))
        combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_run())
        v["desc"] = tk.BooleanVar(value=q.desc)
        ttk.Checkbutton(grid_row, text=t("ss_desc"), variable=v["desc"],
                        command=self._ss_run).pack(side="left", padx=(8, 0))
        v["needs_details"] = tk.BooleanVar(value=q.needs_details)
        ttk.Checkbutton(grid_row, text=t("ss_needs_details"), variable=v["needs_details"],
                        command=self._ss_run).pack(side="left", padx=(12, 0))

        # display options (config.json, recommended defaults) – folded away, so the table stays in view
        self._ss_opts_open = tk.BooleanVar(value=False)
        opts = ttk.LabelFrame(box, text=t("ss_options"), padding=8)

        def toggle_opts() -> None:
            if self._ss_opts_open.get():
                opts.pack(fill="x", pady=(4, 0))
            else:
                opts.pack_forget()
        ttk.Checkbutton(box, text="▸ " + t("ss_options"), variable=self._ss_opts_open, style="Toolbutton",
                        command=toggle_opts).pack(anchor="w", pady=(8, 0))
        line = ttk.Frame(opts)
        line.pack(fill="x")
        v["opt_limit"] = tk.StringVar(value=str(s.store_search_limit))
        ttk.Label(line, text=t("ss_opt_limit")).pack(side="left")
        ttk.Spinbox(line, from_=0, to=1_000_000, increment=1000, width=9, textvariable=v["opt_limit"],
                    command=self._ss_options_changed).pack(side="left", padx=(4, 12))
        v["opt_live"] = tk.BooleanVar(value=s.store_search_live)
        ttk.Checkbutton(line, text=t("ss_opt_live"), variable=v["opt_live"],
                        command=self._ss_options_changed).pack(side="left")
        v["opt_delay"] = tk.StringVar(value=str(s.store_search_delay_ms))
        ttk.Label(line, text=t("ss_opt_delay")).pack(side="left", padx=(12, 4))
        ttk.Spinbox(line, from_=0, to=5000, increment=100, width=6, textvariable=v["opt_delay"],
                    command=self._ss_options_changed).pack(side="left")
        line = ttk.Frame(opts)
        line.pack(fill="x", pady=(4, 0))
        dbl_labels = {k: t(f"ss_dbl_{k}") for k in ss.DOUBLE_ACTIONS}
        v["opt_double"] = tk.StringVar(value=dbl_labels[s.store_search_double])
        v["opt_double_map"] = {lab: k for k, lab in dbl_labels.items()}
        ttk.Label(line, text=t("ss_opt_double")).pack(side="left")
        combo = ttk.Combobox(line, textvariable=v["opt_double"], values=list(dbl_labels.values()), width=26,
                             state="readonly")
        combo.pack(side="left", padx=(4, 12))
        combo.bind("<<ComboboxSelected>>", lambda _e: self._ss_options_changed())
        v["opt_tags"] = tk.StringVar(value=str(s.store_search_tag_count))
        ttk.Label(line, text=t("ss_opt_tag_count")).pack(side="left")
        ttk.Spinbox(line, from_=0, to=20, width=4, textvariable=v["opt_tags"],
                    command=self._ss_options_changed).pack(side="left", padx=(4, 12))
        v["opt_owned"] = tk.BooleanVar(value=s.store_search_mark_owned)
        ttk.Checkbutton(line, text=t("ss_opt_mark_owned"), variable=v["opt_owned"],
                        command=self._ss_options_changed).pack(side="left")
        line = ttk.Frame(opts)
        line.pack(fill="x", pady=(4, 0))
        v["opt_cheap"] = tk.StringVar(value=f"{s.store_search_cheap_max:g}")
        ttk.Label(line, text=t("ss_opt_cheap_max")).pack(side="left")
        ent = ttk.Entry(line, textvariable=v["opt_cheap"], width=7)
        ent.pack(side="left", padx=(4, 12))
        ent.bind("<FocusOut>", lambda _e: self._ss_options_changed())
        v["opt_lang"] = tk.StringVar(value=s.store_search_tag_language)
        ttk.Label(line, text=t("ss_opt_tag_lang")).pack(side="left")
        ent = ttk.Entry(line, textvariable=v["opt_lang"], width=12)
        ent.pack(side="left", padx=(4, 6))
        ent.bind("<FocusOut>", lambda _e: self._ss_options_changed())
        ttk.Button(line, text=t("ss_tags_refresh"), style="Compact.TButton",
                   command=lambda: self._ss_refresh_tags(force=True)).pack(side="left", padx=(6, 0))
        for key, text, low, high, step in (("opt_facts", "ss_opt_facts_limit", 10, 5000, 50),
                                           ("opt_proton_days", "ss_opt_proton_days", 1, 365, 1),
                                           ("opt_proton_pause", "ss_opt_proton_pause", 100, 5000, 100)):
            line = ttk.Frame(opts)
            line.pack(fill="x", pady=(4, 0))
            v[key] = tk.StringVar(value=str(getattr(s, FACT_OPTIONS[key])))
            ttk.Label(line, text=t(text)).pack(side="left")
            spin = ttk.Spinbox(line, from_=low, to=high, increment=step, width=6, textvariable=v[key],
                               command=self._ss_options_changed)
            spin.pack(side="left", padx=(4, 0))
            spin.bind("<FocusOut>", lambda _e: self._ss_options_changed())
        line = ttk.Frame(opts)
        line.pack(fill="x", pady=(4, 0))
        ttk.Label(line, text=t("ss_opt_columns")).pack(side="left")
        for col in ss.COLUMNS:
            if col == "name":
                continue
            var = tk.BooleanVar(value=col in s.store_search_columns)
            v["col_" + col] = var
            ttk.Checkbutton(line, text=t(f"ss_col_{col}"), variable=var,
                            command=self._ss_columns_changed).pack(side="left", padx=(6, 0))

    def _ss_build_table(self) -> None:
        t = self.t
        for child in self._ss_table_holder.winfo_children():
            child.destroy()
        cols = [c for c in self.settings.store_search_columns if c in ss.COLUMNS]
        self._ss_cols = cols
        self._ss_vtable = VirtualTable(
            self._ss_table_holder,
            columns=(("mark", bundles_view.ON, 36, "center", False), *(
                (c, t(f"ss_col_{c}"), COL_WIDTH.get(c, 90), COL_ANCHOR.get(c, "w"), c in ("name", "tags")) for c in cols)),
            height=14,
            row_height=max(24, int(round(26 * getattr(self, "_ui_scale", 1.0)))),
            selectmode="browse",
            on_activate=self._ss_activate,
            on_context_menu=self._ss_context_menu,
            column_filters=True,
            filter_placeholder=t("col_filter_placeholder"),
            mark_column="mark",
            on_mark=lambda rows, extend: self._cart_toggle([cart.of_app(h.appid, h.app) for h in rows], extend),
        )
        self._ss_vtable.tag_configure("owned", foreground=GREEN)
        self._ss_vtable.tag_configure("soon", foreground=AMBER)
        self._ss_vtable.tag_configure("nostore", foreground=MUTED)
        self._ss_vtable.frame.pack(fill="both", expand=True)
        for col in cols:
            key = COL_SORT.get(col, col)
            if key is not None:
                self._ss_vtable.tree.heading(col, command=lambda k=key: self._ss_sort_by(k))
        self._ss_vtable.set_data(self._ss_hits, self._ss_format, key_fn=lambda h: str(h.appid))

    # -- reading the form ---------------------------------------------------------------------
    def _ss_query(self) -> ss.Query:
        v = self._ss_vars
        tags = self._ss_tag_names()

        def opt_int(name: str) -> Optional[int]:
            val = ss._num(v[name].get()) if name in v else None
            return None if val is None else int(val)

        def opt_float(name: str) -> Optional[float]:
            return ss._num(v[name].get()) if name in v else None

        def ids(text: str, finder) -> list:
            out: set = set()
            for part in text.split(","):
                if part.strip():
                    out |= finder(part.strip())
            return sorted(out)

        q = ss.Query(text=self._ss_text.get().strip())
        if not v:
            return q
        q.kinds = [k for k in KIND_CHOICES if v["kind_" + k].get()]
        q.ach_min, q.ach_max = opt_int("ach_min"), opt_int("ach_max")
        q.price_min, q.price_max = opt_float("price_min"), opt_float("price_max")
        q.discount_min, q.ppa_max = opt_int("discount_min"), opt_float("ppa_max")
        q.reviews_min, q.votes_min = opt_int("reviews_min"), opt_int("votes_min")
        q.year_from, q.year_to = opt_int("year_from"), opt_int("year_to")
        for key in ("owned", "f2p", "free", "soon", "cards", "vr"):
            q.__dict__[key] = v[key + "_map"].get(v[key].get(), "any")
        q.platforms = [p for p in ("windows", "mac", "linux") if v["plat_" + p].get()]
        q.deck = v["deck_map"].get(v["deck"].get(), "any")
        q.beat_min, q.beat_max = opt_float("beat_min"), opt_float("beat_max")
        q.proton = v["proton_map"].get(v["proton"].get(), "any")
        q.tags_all = ids(v["tags_all"].get(), tags.find_tags)
        q.tags_none = ids(v["tags_none"].get(), tags.find_tags)
        q.cats_all = ids(v["cats_all"].get(), tags.find_cats)
        q.dev, q.pub = v["dev"].get().strip(), v["pub"].get().strip()
        q.sort = v["sort_map"].get(v["sort"].get(), "relevance")
        q.desc = bool(v["desc"].get())
        q.needs_details = bool(v["needs_details"].get())
        return q

    def _ss_fill_form(self, q: ss.Query) -> None:
        """Put a query into the form (preset picked, reset)."""
        v = self._ss_vars
        tags = self._ss_tag_names()
        t = self.t
        self._ss_loading = True
        try:
            self._ss_text.set(q.text)
            for k in KIND_CHOICES:
                v["kind_" + k].set(k in q.kinds)
            for name in ("ach_min", "ach_max", "price_min", "price_max", "discount_min", "ppa_max", "reviews_min",
                         "votes_min", "year_from", "year_to", "beat_min", "beat_max"):
                val = getattr(q, name)
                v[name].set("" if val is None else f"{val:g}" if isinstance(val, float) else str(val))
            for key in ("owned", "f2p", "free", "soon", "cards", "vr"):
                v[key].set(t(f"ss_tri_{getattr(q, key)}"))
            for p in ("windows", "mac", "linux"):
                v["plat_" + p].set(p in q.platforms)
            v["deck"].set(t(f"ss_deck_{q.deck}"))
            v["proton"].set(t(f"ss_proton_{q.proton}"))
            v["tags_all"].set(", ".join(tags.tag_name(x) for x in q.tags_all))
            v["tags_none"].set(", ".join(tags.tag_name(x) for x in q.tags_none))
            v["cats_all"].set(", ".join(tags.cat_name(x) for x in q.cats_all))
            v["dev"].set(q.dev)
            v["pub"].set(q.pub)
            v["sort"].set(t(f"ss_sort_{q.sort}"))
            v["desc"].set(q.desc)
            v["needs_details"].set(q.needs_details)
        finally:
            self._ss_loading = False

    # -- running --------------------------------------------------------------------------------
    def _ss_typed(self) -> None:
        if getattr(self, "_ss_loading", False) or not self.settings.store_search_live:
            return
        if self._ss_job is not None:
            try:
                self.root.after_cancel(self._ss_job)
            except tk.TclError:
                pass
        self._ss_job = self.root.after(max(0, self.settings.store_search_delay_ms), self._ss_run)

    def _ss_run(self) -> None:
        """Start a search in the background; an older one still running is dropped when it ends."""
        if getattr(self, "_ss_loading", False):
            return
        self._ss_job = None
        t = self.t
        if not self.settings.catalog_cache:
            self._ss_update_info()
            return
        query = self._ss_query()
        self.settings.store_search_query = query.to_dict()
        self._ss_save_later()
        self._ss_gen += 1
        gen = self._ss_gen
        owned = {g.appid for g in (self.games or [])}
        tags = self._ss_tag_names()
        cat = self._catalog
        path, settings = self._catalog_path(), replace(self.settings)
        self._ss_status.set(t("ss_searching"))

        def work() -> None:
            nonlocal cat
            if cat is None:
                loader = self._catalog_loader   # v3.9.9: the start may be reading it right now
                if loader is not None and loader[1] == path:
                    loader[0].join()
                    cat = loader[2].get("cat")
            if cat is None:
                cat = catalog.SteamCatalog(path, gentle=True)
            try:
                facts = game_facts.load(cfg.CACHE_DIR, cfg.DATA_DIR, settings)
                result = ss.search(cat, query, owned, tags, should_stop=lambda: gen != self._ss_gen, facts=facts)
            except Exception as exc:  # noqa: BLE001 – never let a search take the app down
                text = t("ss_failed", error=str(exc))
                self.events.put(("call", lambda: self._ss_status.set(text)))
                return

            def done() -> None:
                if self._catalog is None:
                    self._catalog = cat
                if gen == self._ss_gen:
                    self._ss_facts = facts
                    self._ss_show(result)
            self.events.put(("call", done))

        threading.Thread(target=work, name="store-search", daemon=True).start()

    def _ss_show(self, result: ss.Result) -> None:
        t = self.t
        self._ss_result, self._ss_all_hits = result, result.hits
        limit = self.settings.store_search_limit
        self._ss_hits = result.hits[:limit] if limit > 0 else list(result.hits)
        if self._ss_vtable is not None:
            self._ss_vtable.set_data(self._ss_hits, self._ss_format, key_fn=lambda h: str(h.appid), reset_scroll=True)
        parts = [t("ss_status", hits=self._fmt_int(result.total), apps=self._fmt_int(result.searched),
                   sec=f"{result.seconds:.2f}")]
        if limit > 0 and result.total > limit:
            parts.append(t("ss_status_limit", n=self._fmt_int(limit)))
        if result.missing_details:
            parts.append(t("ss_status_missing", n=self._fmt_int(result.missing_details)))
        if result.warnings:
            parts.append(t("ss_status_unknown", words=" ".join(result.warnings)))
        if result.open_facts:
            parts.append(t("ss_facts_open", n=self._fmt_int(ss.open_count(result))))
            if game_facts.BEAT in result.open_facts and not beat_times.has_key(self.settings):
                parts.append(t("ss_facts_no_key"))
        self._ss_status.set(" · ".join(parts))

    def _ss_load_facts(self) -> None:
        """Playthrough times and ProtonDB ratings of this search; a second click stops, what is there stays."""
        t = self.t
        if self._ss_facts_stop is not None:
            self._ss_facts_stop[0] = True
            return
        if self._ss_result is None:
            return
        settings = replace(self.settings)
        beat, proton = ss.to_load(self._ss_result, self._ss_facts, settings.store_search_facts_limit,
                                  beat_times.has_key(settings))
        if not beat and not proton:
            self._ss_status.set(t("ss_facts_nothing"))
            return
        stop = self._ss_facts_stop = [False]
        self._ss_facts_btn.configure(text=t("xt_stop"))
        self._stop_tools["store-facts"] = (lambda: stop.__setitem__(0, True),
                                           lambda: self._ss_facts_stop is stop)     # v4.4.0

        def moved(done: int, total: int) -> None:
            self.events.put(("call", lambda: self._ss_status.set(t("fx_loading", done=done, total=total))))

        def work() -> None:
            try:
                errors = game_facts.fetch(beat, proton, cfg.CACHE_DIR, cfg.DATA_DIR, settings,
                                          should_stop=lambda: stop[0], on_progress=moved)[1]
            except Exception as exc:  # noqa: BLE001 - extra facts are a bonus
                errors = {"": f"{exc.__class__.__name__}: {exc}"}
            self.events.put(("call", lambda: done(errors)))

        def done(errors: dict[str, str]) -> None:
            self._ss_facts_stop = None
            self._ss_facts_btn.configure(text=t("ss_facts_btn"))
            names = {game_facts.BEAT: "IGDB", game_facts.PROTON: "ProtonDB"}
            if errors:
                self.log(t("ss_facts_failed", error=", ".join(f"{names.get(k, k)} ({e})".strip()
                                                              for k, e in errors.items())))
            elif not stop[0]:
                self.log(t("ss_facts_done", n=self._fmt_int(len({*beat, *proton}))))
            self._ss_run()

        threading.Thread(target=work, name="store-facts", daemon=True).start()

    def _fmt_int(self, n: int) -> str:
        sep = "." if self.t.language in ("de", "es", "it", "pt-BR", "nl", "tr", "pl", "ru", "uk") else ","
        return f"{n:,}".replace(",", sep)

    def _ss_format(self, _idx: int, h: ss.Hit) -> tuple:
        a = h.app
        t = self.t
        comma = self.t.language not in ("en", "ja", "zh-CN", "zh-TW", "ko", "hi")
        tags = self._ss_tag_names()
        n_tags = self.settings.store_search_tag_count
        out: list = [bundles_view.ON if f"{cart.APP}:{h.appid}" in self._cart_marks else bundles_view.OFF]
        for c in self._ss_cols:
            if c == "appid":
                out.append(h.appid)
            elif c == "name":
                out.append(a.name or f"App {h.appid}")
            elif c == "kind":
                out.append(t(f"ss_row_kind_{a.kind_name}") if a.kind_name in ROW_KINDS else a.kind_name)
            elif c == "ach":
                out.append("" if a.achievements is None else a.achievements)
            elif c == "price":
                out.append(t("ss_f2p_short") if a.free and a.price < 0 else ss.fmt_price(a.price, comma))
            elif c == "orig":
                out.append(ss.fmt_price(a.orig if a.orig >= 0 else a.price, comma))
            elif c == "discount":
                out.append(f"-{a.discount} %" if a.discount else "")
            elif c == "ppa":
                out.append("" if h.ppa is None else ss.fmt_ppa(h.ppa, comma))
            elif c == "reviews":
                out.append("" if a.rv_pct < 0 else f"{a.rv_pct} %")
            elif c == "votes":
                out.append(self._fmt_int(a.rv_count) if a.rv_count else "")
            elif c == "released":
                out.append(t("ss_soon_short") if a.coming_soon else ss.fmt_date(a.released))
            elif c == "platforms":
                out.append(ss.platforms_text(a.platforms))
            elif c == "deck":
                out.append({3: "✔", 2: "◐", 1: "✖"}.get(a.deck, ""))
            elif c == "beat":
                out.append(ss.beat_text(h.beat, comma))
            elif c == "proton":
                out.append("" if h.proton is None else t(f"proton_{h.proton.tier}"))
            elif c == "cards":
                out.append("🃏" if a.cards else "")
            elif c == "tags":
                out.append(", ".join(tags.tag_name(x) for x in a.tags[:n_tags]))
            elif c == "dev":
                out.append(a.dev)
            elif c == "pub":
                out.append(a.pub)
            elif c == "owned":
                out.append("✔" if h.owned else "")
        tag: tuple = ()
        if h.owned and self.settings.store_search_mark_owned:
            tag = ("owned",)
        elif a.coming_soon:
            tag = ("soon",)
        elif a.kind == catalog.KIND_NO_STORE:
            tag = ("nostore",)
        return tuple(out), tag

    def _ss_sort_by(self, key: str) -> None:
        """Header click: sort by this column; a second click turns the direction around."""
        v = self._ss_vars
        if not v:
            return
        current = v["sort_map"].get(v["sort"].get(), "relevance")
        if current == key:
            v["desc"].set(not v["desc"].get())
        else:
            v["sort"].set(self.t(f"ss_sort_{key}") if key in ss.SORTS else self.t("ss_sort_relevance"))
            v["desc"].set(key in ("ach", "discount", "reviews", "votes", "released", "proton", "owned"))
        if key == "owned":
            hits = ss.sort_hits(list(self._ss_all_hits), "owned", bool(v["desc"].get()))
            self._ss_all_hits = hits
            limit = self.settings.store_search_limit
            self._ss_hits = hits[:limit] if limit > 0 else hits
            self._ss_vtable.set_data(self._ss_hits, self._ss_format, key_fn=lambda h: str(h.appid), reset_scroll=True)
            return
        self._ss_run()

    def _ss_reset(self) -> None:
        self._ss_fill_form(ss.Query())
        self._ss_preset_var.set("")
        self._ss_run()

    def _ss_toggle_advanced(self) -> None:
        if self._ss_adv_open.get():
            self._ss_adv.grid(row=5, column=0, sticky="ew")
        else:
            self._ss_adv.grid_remove()

    # -- presets ---------------------------------------------------------------------------------
    def _ss_refresh_presets(self) -> None:
        t = self.t
        self._ss_preset_map: dict[str, tuple[str, Any]] = {}
        for key in ss.PRESETS:
            self._ss_preset_map[t(f"ss_preset_{key}")] = ("builtin", key)
        for p in self.settings.store_search_presets:
            self._ss_preset_map["⭐ " + p["name"]] = ("own", p)
        self._ss_preset_combo.configure(values=list(self._ss_preset_map))

    def _ss_apply_preset(self) -> None:
        kind, ref = self._ss_preset_map.get(self._ss_preset_var.get(), ("", None))
        if kind == "builtin":
            q = ss.preset_query(ref, cheap_max=self.settings.store_search_cheap_max)
        elif kind == "own":
            q = ss.Query.from_dict(ref.get("query"))
        else:
            return
        self._ss_fill_form(q)
        self._ss_run()

    def _ss_save_preset(self) -> None:
        t = self.t
        name = simpledialog.askstring(t("ss_preset_save"), t("ss_preset_name"), parent=self.root)
        name = (name or "").strip()
        if not name:
            return
        presets = [p for p in self.settings.store_search_presets if p["name"] != name]
        presets.append({"name": name[:80], "query": self._ss_query().to_dict()})
        self.settings.store_search_presets = presets
        self._save_settings(self.settings)
        self._ss_refresh_presets()
        self._ss_preset_var.set("⭐ " + name[:80])
        self.log(t("ss_preset_saved", name=name))

    def _ss_delete_preset(self) -> None:
        t = self.t
        kind, ref = self._ss_preset_map.get(self._ss_preset_var.get(), ("", None))
        if kind != "own":
            messagebox.showinfo(t("ss_preset_delete"), t("ss_preset_only_own"), parent=self.root)
            return
        self.settings.store_search_presets = [p for p in self.settings.store_search_presets if p["name"] != ref["name"]]
        self._save_settings(self.settings)
        self._ss_preset_var.set("")
        self._ss_refresh_presets()

    # -- options ----------------------------------------------------------------------------------
    def _ss_options_changed(self) -> None:
        v = self._ss_vars
        s = self.settings
        raw = {"store_search_limit": v["opt_limit"].get(), "store_search_live": v["opt_live"].get(),
               "store_search_delay_ms": v["opt_delay"].get(), "store_search_tag_count": v["opt_tags"].get(),
               "store_search_mark_owned": v["opt_owned"].get(),
               "store_search_double": v["opt_double_map"].get(v["opt_double"].get(), "store"),
               "store_search_cheap_max": (ss._num(v["opt_cheap"].get()) or 1.0),
               "store_search_tag_language": v["opt_lang"].get(),
               **{name: v[key].get() for key, name in FACT_OPTIONS.items()}}
        old_lang = s.store_search_tag_language
        for key, value in raw.items():
            setattr(s, key, value)
        for key, value in {**ss.options_from(s), **protondb.options_from(s)}.items():
            setattr(s, key, value)
        self._save_settings(s)
        if s.store_search_tag_language != old_lang:
            self._ss_refresh_tags(force=True)
        if self._ss_all_hits:
            limit = s.store_search_limit
            self._ss_hits = self._ss_all_hits[:limit] if limit > 0 else list(self._ss_all_hits)
            self._ss_vtable.set_data(self._ss_hits, self._ss_format, key_fn=lambda h: str(h.appid))

    def _ss_columns_changed(self) -> None:
        cols = ["name"] + [c for c in ss.COLUMNS if c != "name" and self._ss_vars["col_" + c].get()]
        order = [c for c in ss.COLUMNS if c in cols]
        if "appid" in order:     # AppID first, then name, as before
            order.remove("appid")
            order.insert(0, "appid")
        self.settings.store_search_columns = order
        self._save_settings(self.settings)
        self._ss_build_table()

    def _ss_save_later(self) -> None:
        """The last search is kept in config.json, but not at every key press."""
        job = getattr(self, "_ss_save_job", None)
        if job is not None:
            try:
                self.root.after_cancel(job)
            except tk.TclError:
                pass
        self._ss_save_job = self.root.after(3000, lambda: self._save_settings(self.settings))

    # -- catalog + tag names ---------------------------------------------------------------------
    def _ss_enable_catalog(self) -> None:
        if "catalog_cache" in self.vars:
            self.vars["catalog_cache"].set(True)
        self._on_catalog_toggle()
        self._ss_update_info()

    def _ss_update_info(self) -> None:
        t = self.t
        if not self.settings.catalog_cache:
            self._ss_info_var.set(t("ss_need_catalog"))
            self._ss_catalog_btn.pack(side="right", padx=(0, 6))
        else:
            self._ss_catalog_btn.pack_forget()
            cat = self._catalog
            if cat is not None:
                upgrade = sum(1 for e in list(cat.core.values())
                              if e.kind is not None and e.kind >= 0 and e.dv < catalog.DETAILS_VERSION)
                if upgrade:
                    self._ss_info_var.set(t("ss_hint") + "\n" + t("ss_upgrading", n=self._fmt_int(upgrade)))
                    return
            self._ss_info_var.set(t("ss_hint"))

    def _ss_tag_language(self) -> str:
        return self.settings.store_search_tag_language or steam_language(self.t.language)

    def _ss_tag_names(self) -> ss.TagNames:
        if self._ss_tags is None:
            self._ss_tags = ss.TagNames(cfg.CACHE_DIR / ss.TAGS_FILE)
        return self._ss_tags

    def _ss_refresh_tags(self, force: bool = False) -> None:
        tags = self._ss_tag_names()
        lang = self._ss_tag_language()
        if self._ss_tags_busy or (not force and not tags.is_due(lang)):
            return
        self._ss_tags_busy = True

        def work() -> None:
            error = ""
            try:
                tags.refresh(lang)
            except (OSError, ValueError) as exc:
                error = str(exc)

            def done() -> None:
                self._ss_tags_busy = False
                if error:
                    self.log(self.t("ss_tags_failed", error=error))
                    return
                self._ff_tags_loaded()   # v3.9.4: the Free Packages fine filter shows the same names
                if self._ss_vtable is not None:
                    self._ss_vtable.set_data(self._ss_hits, self._ss_format, key_fn=lambda h: str(h.appid))
            self.events.put(("call", done))

        threading.Thread(target=work, name="store-tags", daemon=True).start()

    def _ss_on_tab_shown(self) -> None:
        """The tab became visible: fetch tag names once a week, search once."""
        self._ss_update_info()
        if self._store_view.get() == "packs":
            self._bd_on_shown()
        if self.settings.catalog_cache:
            self._ss_refresh_tags()
            if not self._ss_all_hits:
                self._ss_run()

    # -- rows -------------------------------------------------------------------------------------
    def _ss_activate(self, _idx: int, h: ss.Hit) -> None:
        action = self.settings.store_search_double
        if action == "steamdb":
            webbrowser.open(f"https://steamdb.info/app/{h.appid}/")
        elif action == "achievements":
            self._open_achievement_view(h.appid, h.app.name)
        elif action == "copy":
            self._ss_copy(str(h.appid))
        else:
            webbrowser.open(f"https://store.steampowered.com/app/{h.appid}/")

    def _ss_copy(self, text: str) -> None:
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
        except tk.TclError:
            pass

    def _ss_context_menu(self, _idx: int, h: ss.Hit, event: tk.Event) -> None:
        t = self.t
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label=t("ss_ctx_store"),
                         command=lambda: webbrowser.open(f"https://store.steampowered.com/app/{h.appid}/"))
        menu.add_command(label=t("ss_ctx_steamdb"),
                         command=lambda: webbrowser.open(f"https://steamdb.info/app/{h.appid}/"))
        menu.add_command(label=t("ss_ctx_protondb"),
                         command=lambda: webbrowser.open(protondb.PAGE_URL.format(appid=h.appid)))
        menu.add_command(label=t("ss_ctx_steam"), command=lambda: webbrowser.open(f"steam://store/{h.appid}"))
        if h.owned and h.app.achievements:
            menu.add_command(label=t("ss_ctx_achievements"),
                             command=lambda: self._open_achievement_view(h.appid, h.app.name))
        mark = cart.of_app(h.appid, h.app)
        menu.add_separator()
        menu.add_command(label=t("cart_unmark" if mark.key in self._cart_marks else "cart_mark"),
                         command=lambda: self._cart_toggle([mark]))
        menu.add_command(label=t("bd_ctx_find"), command=lambda: self._bd_find_game(h.appid))
        menu.add_separator()
        menu.add_command(label=t("ss_ctx_copy_id"), command=lambda: self._ss_copy(str(h.appid)))
        menu.add_command(label=t("ss_ctx_copy_name"), command=lambda: self._ss_copy(h.app.name))
        menu.add_command(label=t("ss_ctx_copy_ids"),
                         command=lambda: self._ss_copy("\n".join(str(x.appid) for x in self._ss_all_hits)))
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _ss_export(self) -> None:
        t = self.t
        if not self._ss_all_hits:
            messagebox.showinfo(t("ss_export"), t("ss_export_empty"), parent=self.root)
            return
        target = filedialog.asksaveasfilename(parent=self.root, title=t("ss_export"), defaultextension=".csv",
                                              initialfile="store-search.csv",
                                              filetypes=[("CSV", "*.csv"), ("*", "*.*")])
        if not target:
            return
        try:
            n = ss.export_csv(Path(target), self._ss_all_hits, self._ss_tag_names(), tag_count=20)
        except OSError as exc:
            messagebox.showerror(t("ss_export"), str(exc), parent=self.root)
            return
        self.log(t("ss_exported", n=self._fmt_int(n), path=target))

    def _ss_show_help(self) -> None:
        t = self.t
        win = tk.Toplevel(self.root)
        win.title(t("ss_help_title"))
        win.transient(self.root)
        text = tk.Text(win, wrap="word", width=96, height=30, padx=12, pady=10, background="#1b2838",
                       foreground="#e3eaf0", insertbackground="#e3eaf0", relief="flat")
        text.insert("1.0", t("ss_help"))
        text.configure(state="disabled")
        text.pack(fill="both", expand=True)
        ttk.Button(win, text=t("ss_close"), command=win.destroy).pack(pady=(4, 8))
