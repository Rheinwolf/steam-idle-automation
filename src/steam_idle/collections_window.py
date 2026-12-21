"""Window "Tidy up collections" – the Tk side of :mod:`collections_tidy` and :mod:`collection_rules`.

A mixin of :class:`app.App`. The user's own collections are never touched. Nothing reaches Steam
without the preview, a confirmation that names the games moving in and out, and a verified backup.
As long as store facts are missing, writing is locked: a rule that knows only half of the library
would otherwise throw the other half out of its collection.
"""

from __future__ import annotations

import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any, Callable, Optional

from . import catalog, collection_rules as cr, collections_tidy, config as cfg, savegames
from .i18n import steam_language

# condition field -> text; the rest is "cr_f_<field>"
FIELD_TEXT = {"kind": "ss_col_kind", "tag": "ss_col_tags", "platform": "ss_col_platforms", "deck": "ss_sort_deck",
              "reviews": "ss_sort_reviews", "votes": "ss_sort_votes", "price": "ss_sort_price", "f2p": "ss_f2p_short",
              "cards": "ss_col_cards", "name": "ss_sort_name", "dev": "ss_sort_dev", "pub": "ss_sort_pub",
              "installed": "coll_installed", "free_license": "coll_kind_free"}
SPLIT_TEXT = {"": "cr_split_none", "genre": "cr_f_genre", "reviews": "cr_tpl_levels", "kind": "ss_col_kind",
              "year": "cr_f_year", "dev": "ss_sort_dev", "deck": "ss_sort_deck"}
OP_TEXT = {"is": "cr_op_is", "not": "cr_op_not", "has": "cr_op_has", "hasnot": "cr_op_hasnot",
           "yes": "cr_op_yes", "no": "cr_op_no"}
OP_SIGN = {">=": "≥", "<=": "≤", "=": "="}
LIST_FIELDS = ("kind", "platform", "deck", "genre")      # values picked from a menu instead of typed


class CollectionsWindowMixin:
    """Builds and drives the collections window. Expects the attributes of :class:`app.App`."""

    def _collections_folder(self) -> tuple[Optional[Path], int, Optional[Path]]:
        """(Steam folder, account id, cloudstorage folder) – folder is None when missing."""
        from .library import find_steam_folder
        steam = find_steam_folder(self.settings.steam_path)
        if steam is None:
            return None, 0, None
        account = savegames.account_id(self._wishlist_steam_id())
        if not account:
            found = savegames.accounts(steam)
            account = found[0] if len(found) == 1 else 0
        folder = collections_tidy.cloud_dir(steam, account) if account else None
        if folder is not None and not (folder / collections_tidy.NS_FILE).is_file():
            folder = None
        return steam, account, folder

    # -- texts -----------------------------------------------------------------------------------
    def _cr_field_text(self, name: str) -> str:
        return "VR" if name == "vr" else self.t(FIELD_TEXT.get(name, f"cr_f_{name}"))

    def _cr_split_text(self, split: str) -> str:
        return self.t(SPLIT_TEXT.get(split, f"cr_split_{split}"))

    def _cr_value_name(self, name: str, value: Any) -> str:
        if name == "kind":
            return self.t(f"ss_row_kind_{value}")
        if name == "platform":
            return self.t(f"ss_plat_{value}")
        if name == "deck":
            return self.t(f"cr_deck_{value}")
        if name == "cat":
            return self._ss_tag_names().cat_name(value)
        return self._cr_tag_name(value)

    def _cr_tag_name(self, tagid: int) -> str:
        return self._ss_tag_names().tags.get(tagid) or cr.GENRES.get(tagid) or f"#{tagid}"

    def _cr_label(self, key: str) -> str:
        """Names of the part collections (see ``cr.split_keys``)."""
        if key.startswith("pt_"):
            return self.t(f"coll_{key}")
        if key == "kind_no_store":
            return self.t("ss_row_kind_no_store")
        if key.startswith("kind_") and key != "kind_other":
            return self.t(f"ss_{key}")
        return self.t(f"cr_{key}")

    def _cr_cond_text(self, cond: dict) -> str:
        name, op, value = cond["f"], cond["op"], cond["v"]
        field = self._cr_field_text(name)
        typ = cr.FIELDS[name]
        if typ == cr.NUMBER:
            return f"{field} {OP_SIGN[op]} {value:g}" if isinstance(value, float) else f"{field} {OP_SIGN[op]} {value}"
        if typ == cr.FLAG:
            return f"{field}: {self.t(OP_TEXT[op])}"
        if typ == cr.CHOICE:
            value = ", ".join(self._cr_value_name(name, v) for v in value)
        return f"{field} {self.t(OP_TEXT[op])} {value or '…'}"

    def _cr_rule_text(self, rule: dict) -> str:
        joint = "  +  " if rule["match"] == "all" else "  /  "
        parts = [joint.join(self._cr_cond_text(c) for c in rule["conds"]) or self.t("cr_no_conds")]
        if rule["split"]:
            parts.append(f"{self.t('cr_split')} {self._cr_split_text(rule['split'])}")
        if rule["limit"]:
            parts.append(f"{self.t('cr_limit')} {rule['limit']}")
        return " · ".join(parts)

    # -- the window ------------------------------------------------------------------------------
    def _open_collections(self) -> None:
        """Extra Steam collections from built-in and own rules; the user's own ones are never touched."""
        from .cleanup import installed_appids, steam_is_running
        t = self.t
        steam, account, folder = self._collections_folder()
        if steam is None or not account:
            messagebox.showwarning(t("title"), t("coll_no_steam"))
            return
        if folder is None:
            messagebox.showwarning(t("title"), t("coll_no_folder", acc=account))
            return
        if not self.games:
            messagebox.showinfo(t("title"), t("coll_need_games"))
            return
        games = list(self.games)
        names = {g.appid: g.name for g in games}
        installed = installed_appids(steam)
        language = steam_language(t.language)
        state: dict[str, Any] = {"plan": None, "existing": [], "tags": None, "busy": False, "store": {},
                                 "loaded": False, "locked": "", "closed": False, "rows": {}, "waiting": []}

        win = tk.Toplevel(self.root)
        win.title(t("coll_title"))
        win.geometry(f"1040x{min(860, max(620, win.winfo_screenheight() - 120))}")
        win.minsize(820, 600)
        win.transient(self.root)

        def on_destroy(event: tk.Event) -> None:
            if event.widget is win:
                state["closed"] = True
        win.bind("<Destroy>", on_destroy)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        buttons = ttk.Frame(frame)                       # first, so a small screen never hides them
        buttons.pack(side="bottom", fill="x", pady=(8, 0))
        status = tk.StringVar(value="")
        ttk.Label(frame, textvariable=status, style="Muted.TLabel", wraplength=1000,
                  justify="left").pack(side="bottom", anchor="w", pady=(4, 0))
        ttk.Label(frame, text=t("coll_hint"), style="Muted.TLabel", wraplength=1000,
                  justify="left").pack(anchor="w", pady=(0, 6))

        # built-in rules
        rules_box = ttk.LabelFrame(frame, text=t("coll_rules"), padding=6)
        rules_box.pack(fill="x")
        chosen = set(self.settings.collections_rules)
        v_rules = {r: tk.BooleanVar(value=r in chosen) for r in collections_tidy.RULES}
        for i, r in enumerate(collections_tidy.RULES):
            ttk.Checkbutton(rules_box, text=t(f"coll_rule_{r}"), variable=v_rules[r],
                            command=lambda: preview()).grid(row=i // 3, column=i % 3, sticky="w", padx=(0, 20))
        min_row = ttk.Frame(rules_box)
        min_row.grid(row=2, column=0, columnspan=3, sticky="w", pady=(4, 0))
        ttk.Label(min_row, text=t("cr_min_builtin")).pack(side="left")
        v_min = tk.StringVar(value=str(self.settings.collections_min_size))
        ttk.Spinbox(min_row, from_=1, to=9999, textvariable=v_min, width=6,
                    command=lambda: preview()).pack(side="left", padx=(6, 0))

        # own rules
        auto_box = ttk.LabelFrame(frame, text=t("cr_rules"), padding=6)
        auto_box.pack(fill="x", pady=(8, 0))
        ttk.Label(auto_box, text=t("cr_hint"), style="Muted.TLabel", wraplength=980,
                  justify="left").pack(anchor="w", pady=(0, 4))
        auto_rows = ttk.Frame(auto_box)
        auto_rows.pack(fill="x")
        auto_tree = ttk.Treeview(auto_rows, columns=("on", "rule", "conds"), show="headings", height=5,
                                 selectmode="browse")
        for col, width, stretch in (("on", 50, False), ("rule", 230, False), ("conds", 640, True)):
            auto_tree.heading(col, text=t(f"cr_col_{col}"))
            auto_tree.column(col, width=width, stretch=stretch, anchor="center" if col == "on" else "w")
        auto_bar = ttk.Scrollbar(auto_rows, orient="vertical", command=auto_tree.yview)
        auto_tree.configure(yscrollcommand=auto_bar.set)
        auto_bar.pack(side="right", fill="y")
        auto_tree.pack(side="left", fill="x", expand=True)
        auto_buttons = ttk.Frame(auto_box)
        auto_buttons.pack(fill="x", pady=(6, 0))

        def auto_rules() -> list[dict]:
            return self.settings.collections_auto_rules

        def selected() -> Optional[int]:
            sel = auto_tree.selection()
            return int(sel[0]) if sel else None

        def draw_rules(select: Optional[int] = None) -> None:
            auto_tree.delete(*auto_tree.get_children())
            for i, rule in enumerate(auto_rules()):
                auto_tree.insert("", "end", iid=str(i), values=("✓" if rule["on"] else "–", rule["name"],
                                                                self._cr_rule_text(rule)))
            if select is not None and auto_rules():
                iid = str(max(0, min(select, len(auto_rules()) - 1)))
                auto_tree.selection_set(iid)
                auto_tree.see(iid)

        def store_rules(rules: list[dict], select: Optional[int] = None) -> None:
            self.settings.collections_auto_rules = cr.normalize_auto_rules(rules)
            self._save_settings(self.settings)
            draw_rules(select)
            preview()

        def free_name(name: str) -> str:
            taken = {r["name"] for r in auto_rules()}
            while name in taken:
                name = t("cr_copy_name", name=name)
                if len(name) > 80:
                    break
            return name

        def add_rule(rule: dict) -> None:
            store_rules([*auto_rules(), rule], len(auto_rules()))

        def new_rule() -> None:
            self._cr_edit_rule(win, None, add_rule, ctx)

        def edit_rule() -> None:
            i = selected()
            if i is None:
                return

            def done(rule: dict) -> None:
                rules = list(auto_rules())
                rules[i] = rule
                store_rules(rules, i)
            self._cr_edit_rule(win, auto_rules()[i], done, ctx)

        def copy_rule() -> None:
            i = selected()
            if i is not None:
                rule = {**auto_rules()[i], "name": free_name(auto_rules()[i]["name"])}
                rules = list(auto_rules())
                store_rules([*rules[:i + 1], rule, *rules[i + 1:]], i + 1)

        def toggle_rule() -> None:
            i = selected()
            if i is not None:
                rules = list(auto_rules())
                rules[i] = {**rules[i], "on": not rules[i]["on"]}
                store_rules(rules, i)

        def delete_rule() -> None:
            i = selected()
            if i is not None and messagebox.askyesno(
                    t("title"), t("cr_confirm_delete", name=auto_rules()[i]["name"]), parent=win):
                store_rules([r for k, r in enumerate(auto_rules()) if k != i], i)

        ttk.Button(auto_buttons, text=t("cr_new"), style="Compact.TButton", command=new_rule).pack(side="left")
        tpl_btn = ttk.Menubutton(auto_buttons, text=t("cr_tpl_btn"), style="Compact.TButton")
        tpl_menu = tk.Menu(tpl_btn, tearoff=False)
        for key in cr.TEMPLATES:
            tpl_menu.add_command(label=t(f"cr_tpl_{key}"), command=lambda k=key: add_rule(
                cr.template(k, free_name(t(f"cr_tpl_{k}")))))
        tpl_btn["menu"] = tpl_menu
        tpl_btn.pack(side="left", padx=(6, 0))
        for text, command in (("cr_edit", edit_rule), ("cr_copy", copy_rule), ("cr_toggle", toggle_rule),
                              ("ss_preset_delete", delete_rule)):
            ttk.Button(auto_buttons, text=t(text), style="Compact.TButton", command=command).pack(
                side="left", padx=(6, 0))

        def on_double(event: tk.Event) -> None:
            if auto_tree.identify_row(event.y):
                toggle_rule() if auto_tree.identify_column(event.x) == "#1" else edit_rule()
        auto_tree.bind("<Double-1>", on_double)

        # preview
        opts = ttk.Frame(frame)
        opts.pack(fill="x", pady=(8, 6))
        ttk.Label(opts, text=t("coll_prefix")).pack(side="left")
        v_prefix = tk.StringVar(value=self.settings.collections_prefix)
        ttk.Entry(opts, textvariable=v_prefix, width=16).pack(side="left", padx=(6, 0))
        ttk.Button(opts, text=t("coll_preview"), command=lambda: preview()).pack(side="left", padx=(8, 0))
        retry_btn = ttk.Button(opts, text=t("cr_retry"), command=lambda: retry())
        panes = ttk.Frame(frame)
        panes.pack(fill="both", expand=True)
        panes.columnconfigure(0, weight=3)
        panes.columnconfigure(1, weight=2)
        panes.rowconfigure(1, weight=1)
        cols = ("name", "count", "state", "change")
        left = ttk.Frame(panes)
        left.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=(0, 8))
        tree = ttk.Treeview(left, columns=cols, show="headings", selectmode="browse", height=6)
        for col, width in zip(cols, (270, 70, 140, 100)):
            tree.heading(col, text=t("cr_col_change" if col == "change" else f"coll_col_{col}"))
            tree.column(col, width=width, anchor="w" if col == "name" else "center")
        bar = ttk.Scrollbar(left, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        games_title = tk.StringVar(value="")
        ttk.Label(panes, textvariable=games_title, wraplength=380, justify="left").grid(row=0, column=1, sticky="w")
        right = ttk.Frame(panes)
        right.grid(row=1, column=1, sticky="nsew")
        games_list = ttk.Treeview(right, columns=("game",), show="", selectmode="browse", height=5)
        games_list.column("game", width=340, anchor="w")
        bar2 = ttk.Scrollbar(right, orient="vertical", command=games_list.yview)
        games_list.configure(yscrollcommand=bar2.set)
        bar2.pack(side="right", fill="y")
        games_list.pack(side="left", fill="both", expand=True)

        def show_games(_event: Any = None) -> None:
            games_list.delete(*games_list.get_children())
            sel = tree.selection()
            entry = state["rows"].get(sel[0]) if sel else None
            if entry is None:
                games_title.set("")
                return
            old, new = entry
            now, then = set(new.added if new else ()), set(old.added if old else ())
            col = new or old
            games_title.set(t("cr_games_in", name=col.name, n=len(col.added)))
            marks = [("＋ ", now - then), ("− ", then - now), ("", now & then)] if new else [("", then)]
            for mark, ids in marks:
                for name in sorted((names.get(a, f"#{a}") for a in ids), key=str.lower):
                    games_list.insert("", "end", values=(mark + name,))
        tree.bind("<<TreeviewSelect>>", show_games)

        def rules_now() -> list[str]:
            return [r for r in collections_tidy.RULES if v_rules[r].get()]

        def min_now() -> int:
            return cr._whole(v_min.get(), 1, 9999, 2)

        def save_choice() -> None:
            self.settings.collections_rules = rules_now()
            self.settings.collections_prefix = collections_tidy.normalize_prefix(v_prefix.get())
            self.settings.collections_min_size = min_now()
            self._save_settings(self.settings)

        def facts() -> cr.Facts:
            mine: dict[str, set[int]] = {}
            for c in state["existing"]:
                if not c.own:
                    mine.setdefault(c.name, set()).update(c.added)
            return cr.Facts(store=state["store"], installed=installed, mine=mine, label=self._cr_label,
                            tag_name=self._cr_tag_name)

        def show() -> None:
            if state["closed"]:
                return
            existing = collections_tidy.read_collections(folder)
            state["existing"] = existing
            active = auto_rules()
            prefix = collections_tidy.normalize_prefix(v_prefix.get())
            wanted = cr.merge(
                collections_tidy.build(games, rules_now(), prefix=prefix, installed=installed,
                                       tags=state["tags"] or {}, labels=lambda k: t(f"coll_{k}"), min_size=min_now()),
                cr.build_auto(games, active, facts(), prefix=prefix))
            p = collections_tidy.plan(existing, wanted)
            state["plan"] = p
            old = {c.cid: c for c in existing if c.own}
            same = {c.cid for c in p.same}
            keep = tree.item(tree.selection()[0], "values")[0] if tree.selection() else None
            tree.delete(*tree.get_children())
            state["rows"] = rows = {}

            def row(before: Optional[collections_tidy.Collection], after: Optional[collections_tidy.Collection],
                    what: str) -> None:
                col = after or before
                assert col is not None
                came, went = collections_tidy.change(before, after)
                text = "" if what == "coll_state_user" else "  ".join(
                    x for x in (f"+{came}" if came else "", f"−{went}" if went else "") if x)
                iid = tree.insert("", "end", values=(col.name, len(col.added), t(what), text))
                rows[iid] = (before, after)
                if col.name == keep:
                    tree.selection_set(iid)
            for c in wanted:
                row(old.get(c.cid), c, "coll_state_new" if c.cid not in old else
                    "cr_state_same" if c.cid in same else "coll_state_update")
            for cid in p.delete:
                row(old[cid], None, "coll_state_delete")
            mine = [c for c in existing if not c.own]
            for c in mine:
                row(c, None, "coll_state_user")
            lines = [t("coll_summary", w=len(wanted), g=sum(len(c.added) for c in wanted), d=len(p.delete),
                       u=len(mine))]
            missing = len(cr.missing_store(games, state["store"])) if cr.needs_store(active) else 0
            if collections_tidy.RULE_TAG in rules_now() and not any((state["tags"] or {}).values()):
                missing = len(games)
            if not self._ss_tag_names().tags and any(r["on"] and r["split"] == "tag" for r in active):
                missing = len(games)                     # the collections would be called "#19", "#122" …
            state["locked"] = t("cr_missing", n=missing) if missing else ""
            if missing:
                lines.append(state["locked"])
                retry_btn.pack(side="left", padx=(8, 0))
            else:
                retry_btn.pack_forget()
            if cr.needs_achievements(active):
                n = cr.missing_achievements(games)
                if n:
                    lines.append(t("cr_ach_missing", n=n))
            write_btn.configure(state="disabled" if missing else "normal")
            status.set("\n".join(lines))
            show_games()

        def load(then: Callable[[], None], want_tags: bool, want_store: bool) -> None:
            """Fetch what is missing in a thread, then call ``then`` (on the Tk thread)."""
            state["waiting"].append(then)
            if state["busy"]:
                return
            state["busy"] = True
            write_btn.configure(state="disabled")
            status.set(t("coll_loading"))
            ids = [g.appid for g in games]
            known = {**(self._catalog.apps if self._catalog is not None else {}), **self._coll_store}
            tag_names, tag_lang = self._ss_tag_names(), self._ss_tag_language()

            def work() -> None:
                tags: Optional[dict[int, str]] = None
                store: Optional[dict[int, catalog.CatalogApp]] = None
                try:
                    if want_tags:
                        tags = collections_tidy.main_tags(ids, cfg.CACHE_DIR, language)
                    if want_store:
                        if tag_names.is_due(tag_lang):
                            try:
                                tag_names.refresh(tag_lang)
                            except (OSError, ValueError):
                                pass                     # genres have a fallback name, other tags show as numbers
                        store = cr.load_store(ids, known, should_stop=lambda: state["closed"],
                                              on_progress=lambda done, total: self.events.put(
                                                  ("call", lambda: progress(done, total))))
                finally:
                    # an unexpected error counts as "nothing found": writing stays locked, no endless retry
                    self.events.put(("call", lambda: finish(({} if want_tags else None) if tags is None else tags,
                                                            ({} if want_store else None) if store is None else store)))
            threading.Thread(target=work, name="collections", daemon=True).start()

        def progress(done: int, total: int) -> None:
            if not state["closed"]:
                status.set(t("cr_loading", done=done, total=total))

        def finish(tags: Optional[dict[int, str]], store: Optional[dict[int, catalog.CatalogApp]]) -> None:
            state["busy"] = False
            if tags is not None:
                state["tags"] = tags
            if store is not None:
                self._coll_store.update(store)
                state.update(store=store, loaded=True)
            waiting, state["waiting"] = state["waiting"], []
            if not state["closed"]:
                draw_rules(selected())                   # tag names may have arrived
                for call in dict.fromkeys(waiting):
                    call()

        def preview() -> None:
            want_tags = collections_tidy.RULE_TAG in rules_now() and state["tags"] is None
            want_store = cr.needs_store(auto_rules()) and not state["loaded"]
            if state["busy"] or want_tags or want_store:
                load(preview, want_tags, want_store)
            else:
                show()

        def retry() -> None:
            if not any((state["tags"] or {}).values()):
                state["tags"] = None
            state["loaded"] = False
            preview()

        def steam_closed() -> bool:
            if steam_is_running():
                messagebox.showwarning(t("title"), t("coll_steam_running"), parent=win)
                return False
            return True

        def write() -> None:
            if state["plan"] is None or state["busy"]:
                return
            preview()                                    # Steam's file or the options may have changed since
            if state["busy"]:
                return
            if state["locked"]:
                messagebox.showwarning(t("title"), state["locked"], parent=win)
                return
            p = state["plan"]
            if not p.write and not p.delete:
                save_choice()
                messagebox.showinfo(t("title"), t("cr_nothing"), parent=win)
                return
            if not steam_closed():
                return
            old = {c.cid: c for c in state["existing"] if c.own}
            moves = [collections_tidy.change(old.get(c.cid), c) for c in p.write]
            moves += [collections_tidy.change(old[cid], None) for cid in p.delete]
            if not messagebox.askyesno(t("title"), t("coll_confirm_write", w=len(p.write), d=len(p.delete)) + "\n"
                                       + t("cr_confirm_games", a=sum(m[0] for m in moves), r=sum(m[1] for m in moves)),
                                       parent=win):
                return
            save_choice()
            commit(p)

        def commit(p: collections_tidy.Plan) -> None:
            try:
                bak = collections_tidy.backup(folder, cfg.DATA_DIR)
                w, d = collections_tidy.apply(folder, p)
            except (OSError, ValueError) as exc:
                messagebox.showerror(t("title"), t("coll_err", err=exc), parent=win)
                return
            self.log(f"Collections: {w} written, {d} removed (backup {bak})")
            messagebox.showinfo(t("title"), t("coll_done_write", w=w, d=d, path=bak), parent=win)
            show()

        def remove_all() -> None:
            own = [c.cid for c in collections_tidy.read_collections(folder) if c.own]
            if not own:
                messagebox.showinfo(t("title"), t("coll_nothing"), parent=win)
                return
            if steam_closed() and messagebox.askyesno(t("title"), t("coll_confirm_remove", n=len(own)), parent=win):
                commit(collections_tidy.Plan([], own))

        def restore() -> None:
            backups = collections_tidy.list_backups(cfg.DATA_DIR)
            if not backups:
                messagebox.showinfo(t("title"), t("coll_no_backup"), parent=win)
                return
            path = filedialog.askdirectory(parent=win, initialdir=str(backups[0].parent),
                                           title=t("coll_restore"))
            if not path:
                return
            chosen_dir = Path(path)
            if not (chosen_dir / collections_tidy.NS_FILE).is_file() or not steam_closed():
                return
            if not messagebox.askyesno(t("title"), t("coll_confirm_restore", when=chosen_dir.name), parent=win):
                return
            try:
                n = collections_tidy.restore(chosen_dir, folder)
            except OSError as exc:
                messagebox.showerror(t("title"), t("coll_err", err=exc), parent=win)
                return
            self.log(f"Collections: backup {chosen_dir} restored")
            messagebox.showinfo(t("title"), t("coll_done_restore", n=n), parent=win)
            show()

        def count(rule: dict, answer: Callable[[int, int], None]) -> None:
            """How many games and collections ``rule`` gives right now (loads store data when needed)."""
            def run() -> None:
                if cr.needs_store([rule]) and not state["loaded"]:
                    load(run, False, True)
                    return
                found = cr.build_auto(games, [rule], facts())
                answer(len({a for c in found for a in c.added}), len(found))
            run()
        ctx = {"count": count}

        write_btn = ttk.Button(buttons, text=t("coll_write"), command=write, style="Accent.TButton")
        write_btn.pack(side="left")
        ttk.Button(buttons, text=t("coll_remove"), command=remove_all).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("coll_restore"), command=restore).pack(side="left", padx=(6, 0))
        ttk.Button(buttons, text=t("coll_close"), command=win.destroy).pack(side="right")
        win._sia = {"preview": preview, "show": show, "state": state, "rules": v_rules,  # type: ignore[attr-defined]
                    "tree": tree, "write": write, "remove": remove_all, "status": status, "auto": auto_tree,
                    "add": add_rule, "toggle": toggle_rule, "copy": copy_rule, "delete": delete_rule,
                    "new": new_rule, "edit": edit_rule, "games": games_list, "write_btn": write_btn}
        draw_rules(0)
        preview()

    # -- rule editor -----------------------------------------------------------------------------
    def _cr_edit_rule(self, parent: tk.Misc, rule: Optional[dict], done: Callable[[dict], None], ctx: dict) -> None:
        """Dialog for one rule. ``done`` gets the finished rule; Cancel changes nothing."""
        t = self.t
        base = rule or {"name": "", "on": True, "match": "all", "conds": [{"f": "kind", "op": "is", "v": ["game"]}],
                        "split": "", "min": 1, "limit": 0, "by": "name", "skip": [], "add": []}
        dlg = tk.Toplevel(parent)
        dlg.title(t("cr_editor"))
        dlg.transient(parent)
        dlg.minsize(760, 420)
        frame = ttk.Frame(dlg, padding=12)
        frame.pack(fill="both", expand=True)

        top = ttk.Frame(frame)
        top.pack(fill="x")
        ttk.Label(top, text=t("cr_name")).pack(side="left")
        v_name = tk.StringVar(value=base["name"])
        name_entry = ttk.Entry(top, textvariable=v_name, width=44)
        name_entry.pack(side="left", padx=(6, 0))
        match_row = ttk.Frame(frame)
        match_row.pack(fill="x", pady=(10, 4))
        ttk.Label(match_row, text=t("cr_match")).pack(side="left")
        v_match = tk.StringVar(value=base["match"])
        for value in ("all", "any"):
            ttk.Radiobutton(match_row, text=t(f"cr_match_{value}"), value=value, variable=v_match,
                            command=lambda: later()).pack(side="left", padx=(10, 0))

        fields = list(cr.FIELDS)
        field_texts = [self._cr_field_text(f) for f in fields]
        conds_box = ttk.Frame(frame)
        conds_box.pack(fill="x")
        none_label = ttk.Label(conds_box, text=t("cr_no_conds"), style="Muted.TLabel")
        rows: list[dict[str, Any]] = []

        def refresh_none() -> None:
            none_label.pack_forget() if rows else none_label.pack(anchor="w")

        def add_cond(cond: dict) -> None:
            line = ttk.Frame(conds_box)
            line.pack(fill="x", pady=2)
            row: dict[str, Any] = {"frame": line, "picked": {}}
            field_box = ttk.Combobox(line, values=field_texts, state="readonly", width=34)
            field_box.current(fields.index(cond["f"]))
            field_box.pack(side="left")
            op_box = ttk.Combobox(line, state="readonly", width=14)
            op_box.pack(side="left", padx=(6, 0))

            def remove() -> None:
                rows.remove(row)
                line.destroy()
                refresh_none()
                later()
            ttk.Button(line, text="✕", width=3, style="Compact.TButton", command=remove).pack(side="right")
            holder = ttk.Frame(line)
            holder.pack(side="left", fill="x", expand=True, padx=(6, 6))

            def fill(value: Any, op: str) -> None:
                name = fields[field_box.current()]
                typ = cr.FIELDS[name]
                row.update(field=name, picked={}, text=None)
                ops = cr.OPS[typ]
                op_box.configure(values=[OP_SIGN[o] if o in OP_SIGN else t(OP_TEXT[o]) for o in ops])
                op_box.current(ops.index(op) if op in ops else 0)
                for child in holder.winfo_children():
                    child.destroy()
                if typ == cr.FLAG:
                    return
                if name in LIST_FIELDS:
                    options: list[Any] = list({"kind": cr.KIND_VALUES, "platform": cr.PLATFORM_VALUES,
                                               "deck": cr.DECK_VALUES, "genre": tuple(cr.GENRES)}[name])
                    chosen = set(value or ())
                    options += [v for v in sorted(chosen, key=str) if v not in options]
                    button = ttk.Menubutton(holder, style="Compact.TButton")
                    menu = tk.Menu(button, tearoff=False)
                    picked = {v: tk.BooleanVar(value=v in chosen) for v in options}

                    def label() -> None:
                        on = [self._cr_value_name(name, v) for v, var in picked.items() if var.get()]
                        button.configure(text=(", ".join(on[:4]) + (" …" if len(on) > 4 else "")) or "…")
                    for v, var in picked.items():
                        menu.add_checkbutton(label=self._cr_value_name(name, v), variable=var,
                                             command=lambda: (label(), later()))
                    button["menu"] = menu
                    button.pack(side="left")
                    label()
                    row["picked"] = picked
                    return
                if name in cr.ID_FIELDS:
                    parts = [self._cr_value_name(name, v) for v in value or ()]
                    value = ", ".join(f"#{v}" if "," in p else p for v, p in zip(value or (), parts))
                text = tk.StringVar(value="" if value is None else f"{value:g}" if isinstance(value, float) else str(value))
                text.trace_add("write", lambda *_: later())
                ttk.Entry(holder, textvariable=text, width=10 if typ == cr.NUMBER else 34).pack(
                    side="left", fill="x", expand=typ != cr.NUMBER)
                if name in cr.ID_FIELDS:
                    ttk.Label(holder, text=t("cr_value_hint"), style="Muted.TLabel").pack(side="left", padx=(6, 0))
                row["text"] = text

            field_box.bind("<<ComboboxSelected>>", lambda _e: (fill(None, ""), later()))
            op_box.bind("<<ComboboxSelected>>", lambda _e: later())
            row.update(op=op_box, fill=fill, box=field_box)
            fill(cond["v"], cond["op"])
            rows.append(row)
            refresh_none()

        cond_buttons = ttk.Frame(frame)
        cond_buttons.pack(fill="x", pady=(4, 0))
        ttk.Button(cond_buttons, text=t("cr_add_cond"), style="Compact.TButton", command=lambda: (
            add_cond({"f": "kind", "op": "is", "v": []}) if len(rows) < cr.MAX_CONDS else None,
            later())).pack(side="left")

        split_row = ttk.Frame(frame)
        split_row.pack(fill="x", pady=(10, 0))
        ttk.Label(split_row, text=t("cr_split")).pack(side="left")
        split_box = ttk.Combobox(split_row, values=[self._cr_split_text(x) for x in cr.SPLITS], state="readonly",
                                 width=30)
        split_box.current(cr.SPLITS.index(base["split"]))
        split_box.pack(side="left", padx=(6, 0))
        split_box.bind("<<ComboboxSelected>>", lambda _e: later())

        adv_open = tk.BooleanVar(value=bool(base["limit"] or base["skip"] or base["add"] or base["min"] > 1))
        adv = ttk.Frame(frame)

        def toggle_adv() -> None:
            adv.pack(fill="x", pady=(6, 0), after=adv_btn) if adv_open.get() else adv.pack_forget()
        adv_btn = ttk.Checkbutton(frame, text=t("cr_advanced"), variable=adv_open, style="Toolbutton",
                                  command=toggle_adv)
        adv_btn.pack(anchor="w", pady=(10, 0))
        v_min, v_limit = tk.StringVar(value=str(base["min"])), tk.StringVar(value=str(base["limit"]))
        v_skip = tk.StringVar(value=", ".join(map(str, base["skip"])))
        v_add = tk.StringVar(value=", ".join(map(str, base["add"])))
        ttk.Label(adv, text=t("cr_min")).grid(row=0, column=0, sticky="w", pady=2)
        ttk.Spinbox(adv, from_=1, to=9999, textvariable=v_min, width=8).grid(row=0, column=1, sticky="w", padx=6)
        ttk.Label(adv, text=t("cr_limit")).grid(row=1, column=0, sticky="w", pady=2)
        ttk.Spinbox(adv, from_=0, to=99999, textvariable=v_limit, width=8).grid(row=1, column=1, sticky="w", padx=6)
        ttk.Label(adv, text=t("cr_by")).grid(row=1, column=2, sticky="w", padx=(6, 0))
        by_box = ttk.Combobox(adv, values=[t(f"cr_by_{b}") for b in cr.BY], state="readonly", width=32)
        by_box.current(cr.BY.index(base["by"]))
        by_box.grid(row=1, column=3, sticky="w", padx=6)
        by_box.bind("<<ComboboxSelected>>", lambda _e: later())
        for i, (text, var) in enumerate((("cr_skip", v_skip), ("cr_add", v_add)), start=2):
            ttk.Label(adv, text=t(text)).grid(row=i, column=0, sticky="w", pady=2)
            ttk.Entry(adv, textvariable=var, width=60).grid(row=i, column=1, columnspan=3, sticky="ew", padx=6)
        for var in (v_min, v_limit, v_skip, v_add):
            var.trace_add("write", lambda *_: later())
        toggle_adv()

        fits = tk.StringVar(value="")
        buttons = ttk.Frame(frame)
        buttons.pack(side="bottom", fill="x", pady=(10, 0))
        ttk.Label(frame, textvariable=fits, style="Muted.TLabel", wraplength=720,
                  justify="left").pack(side="bottom", anchor="w", pady=(10, 0))

        def read_cond(row: dict[str, Any]) -> Optional[dict]:
            name = row["field"]
            value: Any = None
            if row["picked"]:
                value = [v for v, var in row["picked"].items() if var.get()]
            elif row["text"] is not None:
                value = row["text"].get()
                if name in cr.ID_FIELDS:
                    tags = self._ss_tag_names()
                    find = tags.find_cats if name == "cat" else tags.find_tags
                    words = [w for w in value.split(",") if w.strip()]
                    found = [find(w) for w in words]
                    if not all(found):                   # a word nobody knows: say so instead of ignoring it
                        return None
                    value = sorted(set().union(*found)) if found else []
            return cr.normalize_cond({"f": name, "op": cr.OPS[cr.FIELDS[name]][row["op"].current()], "v": value})

        def read(name: str) -> tuple[Optional[dict], str]:
            conds = []
            for i, row in enumerate(rows, start=1):
                cond = read_cond(row)
                if cond is None:
                    return None, t("cr_err_cond", n=i)
                conds.append(cond)

            def ids(var: tk.StringVar) -> list[str]:
                return var.get().replace(";", ",").replace(" ", ",").split(",")
            made = cr.normalize_rule({"name": name, "on": base["on"], "match": v_match.get(), "conds": conds,
                                      "split": cr.SPLITS[split_box.current()], "min": v_min.get(),
                                      "limit": v_limit.get(), "by": cr.BY[by_box.current()],
                                      "skip": ids(v_skip), "add": ids(v_add)})
            return made, "" if made else t("cr_err_name")

        job: dict[str, Any] = {"id": None}

        def later() -> None:
            """Count again half a second after the last change."""
            if job["id"] is not None:
                dlg.after_cancel(job["id"])
            job["id"] = dlg.after(400, recount)

        def recount() -> None:
            job["id"] = None
            made, error = read(v_name.get().strip() or "?")
            if made is None:
                fits.set(error)
                return
            fits.set("…")

            def answer(n: int, c: int) -> None:
                if dlg.winfo_exists():
                    fits.set(t("cr_fits", n=n, c=c))
            ctx["count"]({**made, "on": True}, answer)

        def save() -> None:
            made, error = read(v_name.get())
            if made is None:
                messagebox.showwarning(t("title"), error, parent=dlg)
                return
            close()
            done(made)

        def close() -> None:
            if job["id"] is not None:
                dlg.after_cancel(job["id"])
            dlg.destroy()

        ttk.Button(buttons, text=t("save_button"), style="Accent.TButton", command=save).pack(side="left")
        ttk.Button(buttons, text=t("schedule_cancel"), command=close).pack(side="left", padx=(6, 0))
        dlg.protocol("WM_DELETE_WINDOW", close)
        for cond in base["conds"]:
            add_cond(cond)
        refresh_none()
        dlg._sia = {"name": v_name, "rows": rows, "add": add_cond, "save": save, "recount": recount,  # type: ignore[attr-defined]
                    "fits": fits, "match": v_match, "split": split_box, "read": read}
        name_entry.focus_set()
        recount()
