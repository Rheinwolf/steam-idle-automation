"""Window „Cheats & plain text" (v4.0.0, Tk). All rules are in :mod:`game_cheats` and :mod:`game_mods`;
this file only draws them, so the move to another window toolkit replaces nothing but this file.
"""
from __future__ import annotations

import threading
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any, Optional

from . import game_cheats as gc
from . import game_mods, ludusavi, play_detect, save_editor

BASIC = ("cheats_confirm", "cheats_clamp")
ADVANCED = ("cheats_prefer", "cheats_verify", "cheats_check_running", "cheats_group_digits", "cheats_mod_updates")


def install_folder(steam: Optional[Path], appid: int) -> Optional[Path]:
    """The Steam folder of an installed game."""
    if steam is None:
        return None
    from .library import library_folders
    for root in library_folders(steam):
        name = ludusavi.installdirs_of([root]).get(appid)
        if name:
            path = Path(root) / "steamapps" / "common" / name
            if path.is_dir():
                return path
    return None


class CheatWindow:
    """``app`` is the main window (settings, translations, savegame search, expert editor)."""

    def __init__(self, app: Any, parent: tk.Misc, appid: int = 0, save: Any = None):
        self.app, self.st, self.lang = app, app.settings, app.t.language
        self.opts = gc.options_from(self.st)
        self.defs = gc.Definitions.load(own=self.opts["cheats_own_file"])
        self.extra_save = save
        self.game: Optional[dict] = None
        self.appid = 0
        self.lock = ""
        self.doc: Optional[gc.PlainDocument] = None
        self.slot_list: list[gc.Slot] = []
        self.rows: list[gc.MenuRow] = []
        self.folders: dict[int, Optional[Path]] = {}
        self.entries: dict[str, tk.StringVar] = {}
        self.mod_vars: dict[str, dict] = {}
        self.releases: dict[str, game_mods.ModRelease] = {}
        self.busy = False
        self.open_error = ""
        self._build(parent)
        self._fill_games()
        self.win.after(50, self._need_saves)
        if appid:
            self.select(appid)
        for err in self.defs.errors:
            self.status.set(self.tx("own_errors", error=err))

    # ---- helpers
    def tx(self, key: str, **args: Any) -> str:
        return self.defs.text(key, self.lang, **args)

    def num(self, value: float | int) -> str:
        return gc.format_number(value, self.lang, self.opts["cheats_group_digits"])

    def _saves(self) -> list:
        found = list(getattr(self.app, "_savetab_saves", []) or [])
        if self.extra_save is not None:
            found = [self.extra_save] + [s for s in found if s.appid != self.extra_save.appid]
        return found

    def _library(self) -> set[int]:
        return {int(g.appid) for g in getattr(self.app, "games", []) or []}

    def alive(self) -> bool:
        try:
            return bool(self.win.winfo_exists())
        except tk.TclError:
            return False

    def _later(self, fn) -> None:
        """Run ``fn`` in the window's thread (from a worker)."""
        self.app.events.put(("call", lambda: fn() if self.alive() else None))

    # ---- layout
    def _build(self, parent: tk.Misc) -> None:
        self.win = win = tk.Toplevel(parent)
        win.title(self.tx("title"))
        win.geometry("1180x820")
        win.minsize(860, 560)
        win.transient(parent)
        win.protocol("WM_DELETE_WINDOW", self.close)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=self.tx("intro"), style="Muted.TLabel", wraplength=1120,
                  justify="left").pack(anchor="w", pady=(0, 6))

        self.status = tk.StringVar(value="")
        bottom = ttk.Frame(frame)
        bottom.pack(side="bottom", fill="x", pady=(8, 0))
        self.btn_save = ttk.Button(bottom, text=self.tx("save"), style="Accent.TButton", command=self.save)
        self.btn_save.pack(side="left")
        self.btn_undo = ttk.Button(bottom, text=self.tx("undo"), command=self.undo)
        self.btn_undo.pack(side="left", padx=(6, 0))
        self.adv_btn = ttk.Button(bottom, text=self.tx("advanced") + " ▸", command=self._toggle_advanced)
        self.adv_btn.pack(side="right")
        self.v_opts = {k: tk.BooleanVar(value=self.opts[k]) for k in BASIC + ADVANCED}
        for k in reversed(BASIC):
            ttk.Checkbutton(bottom, text=self.tx(k.replace("cheats_", "opt_")), variable=self.v_opts[k],
                            command=self._options_changed).pack(side="right", padx=(0, 12))
        ttk.Label(frame, textvariable=self.status, style="Muted.TLabel", wraplength=1120,
                  justify="left").pack(side="bottom", anchor="w", pady=(6, 0))
        self.adv = ttk.LabelFrame(frame, text=self.tx("advanced"), padding=6)
        names = {"cheats_mod_updates": "opt_mods"}
        for i, k in enumerate(ADVANCED):
            ttk.Checkbutton(self.adv, text=self.tx(names.get(k, k.replace("cheats_", "opt_"))), variable=self.v_opts[k],
                            command=self._options_changed).grid(row=i, column=0, sticky="w", pady=1)
        own = ttk.Frame(self.adv)
        own.grid(row=len(ADVANCED), column=0, sticky="w", pady=(4, 0))
        ttk.Label(own, text=self.tx("opt_own_file")).pack(side="left")
        self.v_own = tk.StringVar(value=self.opts["cheats_own_file"])
        ttk.Entry(own, textvariable=self.v_own, width=60).pack(side="left", padx=(6, 6))
        ttk.Button(own, text=self.tx("choose"), command=self._choose_own).pack(side="left")

        self.left = left = ttk.Frame(frame)
        left.pack(side="left", fill="y", padx=(0, 10))
        self.query = tk.StringVar()
        row = ttk.Frame(left)
        row.pack(fill="x")
        ttk.Label(row, text="🔍").pack(side="left")
        ttk.Entry(row, textvariable=self.query, width=34).pack(side="left", fill="x", expand=True, padx=(4, 0))
        self.query.trace_add("write", lambda *_: self._fill_games())
        self.v_only = tk.BooleanVar(value=self.opts["cheats_only_library"])
        ttk.Checkbutton(left, text=self.tx("only_library"), variable=self.v_only,
                        command=self._options_changed).pack(anchor="w", pady=(4, 4))
        ttk.Button(left, text=self.tx("suggest"),
                   command=lambda: webbrowser.open(gc.SUGGEST_URL)).pack(side="bottom", anchor="w", pady=(6, 0))
        box = ttk.Frame(left)
        box.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(box, show="tree", selectmode="browse")
        self.tree.column("#0", width=300)
        sb = ttk.Scrollbar(box, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._on_pick)

        right = ttk.Frame(frame)
        right.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(right, highlightthickness=0, bd=0, background=ttk.Style().lookup("TFrame", "background"))
        vsb = ttk.Scrollbar(right, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.body = ttk.Frame(self.canvas)
        item = self.canvas.create_window((0, 0), window=self.body, anchor="nw")
        self.body.bind("<Configure>", lambda _e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(item, width=e.width))
        self._show()

    def _wheel(self, event) -> str:
        if self.body.winfo_height() > self.canvas.winfo_height():
            step = -1 if (getattr(event, "num", 0) == 4 or event.delta > 0) else 1
            self.canvas.yview_scroll(step * 2, "units")
        return "break"

    def _bind_wheel(self, widget: tk.Misc) -> None:
        for ev in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            widget.bind(ev, self._wheel)
        for child in widget.winfo_children():
            self._bind_wheel(child)

    def _toggle_advanced(self) -> None:
        if self.adv.winfo_ismapped():
            self.adv.pack_forget()
            self.adv_btn.configure(text=self.tx("advanced") + " ▸")
        else:
            self.adv.pack(side="bottom", fill="x", pady=(6, 0), before=self.left)
            self.adv_btn.configure(text=self.tx("advanced") + " ▾")

    def _options_changed(self) -> None:
        for k, var in self.v_opts.items():
            setattr(self.st, k, bool(var.get()))
        self.st.cheats_only_library = bool(self.v_only.get())
        self.st.cheats_own_file = self.v_own.get().strip()
        before = self.opts
        self.opts = gc.options_from(self.st)
        self.app._save_settings(self.st)
        if self.doc is not None:
            self.doc.opts = self.opts
        if before["cheats_own_file"] != self.opts["cheats_own_file"]:
            self.defs = gc.Definitions.load(own=self.opts["cheats_own_file"])
            self.status.set(self.tx("own_errors", error=" · ".join(self.defs.errors)) if self.defs.errors else "")
        self._fill_games()
        self._refresh_values()

    def _choose_own(self) -> None:
        path = filedialog.askopenfilename(parent=self.win, filetypes=[("JSON", "*.json")])
        if path:
            self.v_own.set(path)
            self._options_changed()

    # ---- games
    def _need_saves(self) -> None:
        """Look for saves with the savegame tab's own search, then wait for it."""
        if not getattr(self.app, "_savetab_scanned", False):
            self.app._savetab_scan()
            if getattr(self.app, "_savetab_busy", False):
                self.status.set(self.tx("scanning"))
            self._wait_saves()

    def _wait_saves(self) -> None:
        if not self.alive():
            return
        if getattr(self.app, "_savetab_busy", False):
            self.win.after(200, self._wait_saves)
            return
        self.status.set("")
        self._fill_games()
        if self.game is not None and self.doc is None:
            self._load_slots()

    def _fill_games(self) -> None:
        self.rows = gc.menu_rows(self.defs, self._library(), self._saves(), query=self.query.get(),
                                 only_library=bool(self.v_only.get()))
        self.tree.delete(*self.tree.get_children())
        for r in self.rows:
            icon = {"locked": "🔒", "values": "💾", "cheats": "🎮"}[r.offers]
            self.tree.insert("", "end", iid=r.game["id"], text=f"{icon} {r.game['name']}"
                             + (" ✓" if r.in_library or r.has_save else ""))
        if self.game is not None and self.tree.exists(self.game["id"]):
            self.tree.selection_set(self.game["id"])

    def _on_pick(self, _e: Any = None) -> None:
        sel = self.tree.selection()
        row = next((r for r in self.rows if sel and r.game["id"] == sel[0]), None)
        if row is None or (self.game is not None and row.game["id"] == self.game["id"]):
            return
        if not self._may_leave():
            self.tree.selection_set(self.game["id"])
            return
        self._open_game(row.game, row.appid)

    def select(self, appid: int) -> bool:
        game = self.defs.game(appid)
        if game is None:
            return False
        self._open_game(game, appid)
        if self.tree.exists(game["id"]):
            self.tree.selection_set(game["id"])
            self.tree.see(game["id"])
        return True

    def _open_game(self, game: dict, appid: int) -> None:
        self.game, self.appid, self.doc = game, appid, None
        self.lock = self.defs.lock_reason(appid)
        self.status.set("")
        self._load_slots(show=False)
        self._show()
        self._look_up_folder()

    def _look_up_folder(self) -> None:
        """Install folder (anti-cheat check, mods) and the newest mod versions, in the background."""
        game, appid = self.game, self.appid
        mods = [m for m in game.get("mods", []) if not game_mods.check_mod(m)]
        ask = self.opts["cheats_mod_updates"]

        def work() -> None:
            from .library import find_steam_folder
            try:
                folder = install_folder(find_steam_folder(self.st.steam_path), appid)
            except OSError:
                folder = None
            lock = self.defs.lock_reason(appid, folder)
            found = {}
            for m in mods:
                if ask and m["id"] not in self.releases:
                    try:
                        found[m["id"]] = game_mods.fetch_latest(m)
                    except (OSError, ValueError):
                        pass

            def done() -> None:
                self.folders[appid] = folder
                self.releases.update(found)
                if self.game is not game:
                    return
                if lock and lock != self.lock:
                    self.lock, self.doc = lock, None
                    self._show()
                self._refresh_mods()
            self._later(done)
        threading.Thread(target=work, daemon=True).start()

    # ---- one game
    def _show(self) -> None:
        for w in self.body.winfo_children():
            w.destroy()
        self.entries, self.mod_vars = {}, {}
        self.canvas.yview_moveto(0)
        game = self.game
        if game is None:
            ttk.Label(self.body, text=self.tx("pick"), style="Muted.TLabel").pack(anchor="w", pady=20)
            self._buttons()
            return
        ttk.Label(self.body, text=game["name"], style="Section.TLabel").pack(anchor="w")
        if self.lock:
            self._para("🔒 " + self.tx("locked_" + self.lock))
            self._buttons()
            self._bind_wheel(self.body)
            return
        for m in game.get("mods", []):
            if not game_mods.check_mod(m):
                self._mod_box(m)
        if game.get("fields"):
            self._values_box()
        if game.get("import"):
            self._import_box()
        if game.get("codes"):
            self._codes_box()
        for n in game.get("notes", []):
            self._para("ℹ " + self.tx(n))
        for url in game.get("links", []):
            ttk.Button(self.body, text="🌐 " + url.split("/")[2], command=lambda u=url: webbrowser.open(u)).pack(
                anchor="w", pady=(6, 0))
        self._buttons()
        self._bind_wheel(self.canvas)

    def _para(self, text: str, parent: Optional[tk.Misc] = None) -> None:
        ttk.Label(parent or self.body, text=text, style="Hint.TLabel", wraplength=760,
                  justify="left").pack(anchor="w", pady=(6, 0))

    def _box(self, title: str) -> ttk.LabelFrame:
        box = ttk.LabelFrame(self.body, text=title, padding=8)
        box.pack(fill="x", pady=(8, 0))
        return box

    def _buttons(self) -> None:
        can = self.doc is not None and not self.lock and not self.busy
        self.btn_save.state(["!disabled"] if can and self.doc.dirty else ["disabled"])
        self.btn_undo.state(["!disabled"] if can else ["disabled"])

    # -- values
    def _values_box(self) -> None:
        box = self._box(self.tx("values"))
        bar = ttk.Frame(box)
        bar.pack(fill="x", pady=(0, 6))
        ttk.Label(bar, text=self.tx("slot")).pack(side="left")
        self.v_slot = tk.StringVar()
        self.slot_cb = ttk.Combobox(bar, textvariable=self.v_slot, state="readonly", width=38)
        self.slot_cb.pack(side="left", padx=(6, 6))
        self.slot_cb.bind("<<ComboboxSelected>>", self._on_slot)
        ttk.Button(bar, text=self.tx("reload"), style="Compact.TButton", command=self.reload).pack(side="left")
        ttk.Button(bar, text=self.tx("choose"), style="Compact.TButton",
                   command=self._choose_file).pack(side="left", padx=(6, 0))
        ttk.Button(bar, text=self.tx("expert"), style="Compact.TButton",
                   command=self._expert).pack(side="left", padx=(6, 0))
        labels = self._slot_labels()
        self.slot_cb.configure(values=labels)
        if self.doc is None:
            busy = getattr(self.app, "_savetab_busy", False)
            self._para(self.tx("scanning") if busy else (self.open_error or self.tx("no_saves")), box)
            return
        self.slot_cb.current(next((i for i, s in enumerate(self.slot_list) if s.path == self.doc.path), 0))
        grid = ttk.Frame(box)
        grid.pack(fill="x")
        for r, (fid, f) in enumerate(self.doc.fields.items()):
            ttk.Label(grid, text=self.tx(f["label"])).grid(row=r, column=0, sticky="w", pady=2)
            var = tk.StringVar(value=self.num(self.doc.value(fid)))
            self.entries[fid] = var
            e = ttk.Entry(grid, textvariable=var, width=20, justify="right")
            e.grid(row=r, column=1, padx=(12, 8), pady=2)
            for ev in ("<Return>", "<FocusOut>"):
                e.bind(ev, lambda _e, k=fid: self._typed(k))
            quick = ttk.Frame(grid)
            quick.grid(row=r, column=2, sticky="w")
            for q in f.get("quick", []):
                ttk.Button(quick, text=gc.quick_label(q, self.tx, self.lang, self.opts["cheats_group_digits"]),
                           style="Compact.TButton", command=lambda k=fid, q=q: self._quick(k, q)).pack(side="left",
                                                                                                        padx=(0, 4))
        cheats = self.doc.cheats()
        if cheats:
            ttk.Label(box, text=self.tx("ready")).pack(anchor="w", pady=(8, 2))
            for c in cheats:
                ttk.Button(box, text="★ " + self.defs.item_text(c, "label", self.lang, self.opts["cheats_group_digits"]),
                           command=lambda c=c: self._cheat(c)).pack(anchor="w", pady=1)

    def _slot_labels(self) -> list[str]:
        import time
        return [s.label + (time.strftime("  (%d.%m.%Y %H:%M)", time.localtime(s.modified)) if s.modified else "")
                for s in self.slot_list]

    def _load_slots(self, show: bool = True) -> None:
        game = self.game
        self.open_error = ""
        save = next((s for s in self._saves() if s.appid in game["appids"]), None)
        self.slot_list = gc.slots(save, game) if game.get("fields") and not self.lock else []
        if self.slot_list:
            self._open_path(self.slot_list[0].path)
        if show:
            self._show()

    def _open_path(self, path: Path) -> bool:
        try:
            self.doc = gc.open_plain(path, self.game, save_editor.options_from(self.st), self.opts)
            return True
        except (OSError, save_editor.EditorError) as exc:
            self.doc = None
            self.open_error = self.tx("open_failed", error=exc)
            self.status.set(self.open_error)
            return False

    def _may_leave(self) -> bool:
        return self.doc is None or not self.doc.dirty or messagebox.askyesno(
            self.tx("title"), self.tx("discard"), parent=self.win)

    def _on_slot(self, _e: Any = None) -> None:
        i = self.slot_cb.current()
        if self._may_leave():
            self._open_path(self.slot_list[i].path)
        self._show()

    def reload(self) -> None:
        if not self._may_leave():
            return
        path = self.doc.path if self.doc is not None else None
        self.status.set("")
        if path is not None:
            self._open_path(path)
            self._show()
        else:
            self._load_slots()

    def _choose_file(self) -> None:
        if not self._may_leave():
            return
        path = filedialog.askopenfilename(parent=self.win, title=self.tx("slot"))
        if path and self._open_path(Path(path)):
            if all(s.path != self.doc.path for s in self.slot_list):
                self.slot_list.insert(0, gc.Slot(self.doc.path, gc.slot_label(self.game, self.doc.path)))
        self._show()

    def _expert(self) -> None:
        save = next((s for s in self._saves() if s.appid in self.game["appids"]), None)
        self.app._open_save_editor(self.win, save, file=None if save else (self.doc.path if self.doc else None),
                                   plain=False)

    def _refresh_values(self) -> None:
        if self.doc is not None:
            for fid, var in self.entries.items():
                var.set(self.num(self.doc.value(fid)))
            n = len(self.doc.changes)
            self.status.set(self.tx("unsaved", n=n) if n else "")
        self._buttons()

    def _typed(self, fid: str) -> None:
        if self.doc is None or fid not in self.entries:
            return
        text = self.entries[fid].get()
        if text == self.num(self.doc.value(fid)):
            return
        low, high = self.doc.limits(fid)
        try:
            self.doc.set_value(fid, gc.parse_number(text, self.doc.fields[fid].get("kind", "int")))
        except (ValueError, save_editor.EditorError):
            self._refresh_values()
            self.status.set(self.tx("bad_value", min=self.num(low), max=self.num(high)))
            return
        self._refresh_values()

    def _quick(self, fid: str, q: dict) -> None:
        self.doc.change(fid, q["op"], q.get("value", 0))
        self._refresh_values()

    def _cheat(self, cheat: dict) -> None:
        self.doc.apply(cheat)
        self._refresh_values()

    def _running(self) -> bool:
        if not self.opts["cheats_check_running"]:
            return False
        try:
            ours = set(self.app.slot_pool.active_appids())
            return bool((play_detect.running_appids() - ours) & set(self.game["appids"]))
        except Exception:  # noqa: BLE001 – no answer from Steam: nothing to refuse
            return False

    def save(self) -> bool:
        focus = self.win.focus_get()
        for fid in self.entries:                       # a number typed without leaving the field
            if focus is not None:
                self._typed(fid)
        doc = self.doc
        if doc is None or not doc.dirty:
            return False
        if self._running():
            self.status.set(self.tx("running"))
            return False
        if self.opts["cheats_confirm"] and not messagebox.askyesno(
                self.tx("title"), self.tx("confirm") + "\n\n"
                + gc.describe_changes(doc, self.defs, self.lang, self.opts["cheats_group_digits"]), parent=self.win):
            return False
        try:
            made = doc.save(self.app._save_editor_root(), appid=self.appid)
        except save_editor.ChangedOnDisk:
            self.status.set(self.tx("changed_on_disk"))
            return False
        except (OSError, save_editor.EditorError) as exc:
            self.status.set(self.tx("verify_failed") if str(exc) == "verify" else self.tx("failed", error=exc))
            return False
        self._refresh_values()
        self.status.set(self.tx("saved") + " " + self.tx("cloud_hint"))
        self.app.log(f"{self.game['name']}: {self.tx('saved')} {made or ''}".rstrip())
        return True

    def undo(self) -> None:
        if self.doc is None:
            return
        if self._running():
            self.status.set(self.tx("running"))
            return
        path = self.doc.path
        try:
            done = save_editor.restore_last(self.app._save_editor_root(), path, self.appid)
        except (OSError, save_editor.EditorError) as exc:
            self.status.set(self.tx("failed", error=exc))
            return
        if done is not None:
            self._open_path(path)
            self._show()
        self.status.set(self.tx("undone" if done is not None else "no_backup"))

    # -- finished save
    def _import_box(self) -> None:
        box = self._box(self.tx("slot"))
        save = next((s for s in self._saves() if s.appid in self.game["appids"]), None)
        targets = gc.slots(save, self.game, key="import")
        if not targets:
            self._para(self.tx("scanning") if getattr(self.app, "_savetab_busy", False) else self.tx("no_saves"), box)
            return
        var = tk.StringVar()
        cb = ttk.Combobox(box, textvariable=var, state="readonly", width=46, values=[s.label for s in targets])
        cb.current(0)
        cb.pack(side="left")
        ttk.Button(box, text=self.tx("import"),
                   command=lambda: self._import(targets[cb.current()].path)).pack(side="left", padx=(8, 0))
        ttk.Button(box, text=self.tx("undo"),
                   command=lambda: self._undo_file(targets[cb.current()].path)).pack(side="left", padx=(6, 0))

    def _import(self, target: Path) -> None:
        if self._running():
            self.status.set(self.tx("running"))
            return
        path = filedialog.askopenfilename(parent=self.win, title=self.tx("import"))
        if not path or not messagebox.askyesno(self.tx("title"), self.tx("import_confirm", file=target.name),
                                               parent=self.win):
            return
        try:
            gc.import_file(Path(path), target, backup_root=self.app._save_editor_root(), appid=self.appid,
                           keep=save_editor.options_from(self.st).backup_keep)
        except (OSError, save_editor.EditorError) as exc:
            self.status.set(self.tx("failed", error=exc))
            return
        self.status.set(self.tx("import_done") + " " + self.tx("cloud_hint"))

    def _undo_file(self, target: Path) -> None:
        try:
            done = save_editor.restore_last(self.app._save_editor_root(), target, self.appid)
        except (OSError, save_editor.EditorError) as exc:
            self.status.set(self.tx("failed", error=exc))
            return
        self.status.set(self.tx("undone" if done is not None else "no_backup"))

    # -- the game's own cheats
    def _codes_box(self) -> None:
        box = self._box(self.tx("own"))
        cols = ("code", "effect", "where")
        tree = ttk.Treeview(box, columns=cols, show="headings", selectmode="browse",
                            height=min(12, len(self.game["codes"])))
        for col, width in zip(cols, (190, 330, 300)):
            tree.heading(col, text=self.tx("col_" + col))
            tree.column(col, width=width, anchor="w")
        for i, c in enumerate(self.game["codes"]):
            group = self.opts["cheats_group_digits"]
            tree.insert("", "end", iid=str(i), values=(c["code"], self.defs.item_text(c, "effect", self.lang, group),
                                                       self.defs.item_text(c, "where", self.lang, group)))
        tree.pack(fill="x")
        detail = tk.StringVar()
        ttk.Label(box, textvariable=detail, style="Hint.TLabel", wraplength=740, justify="left").pack(anchor="w",
                                                                                                       pady=(6, 0))

        def show(_e: Any = None) -> None:
            code, effect, where = tree.item(tree.selection()[0], "values") if tree.selection() else ("", "", "")
            detail.set(f"{code}  →  {effect}\n{where}")
        tree.bind("<<TreeviewSelect>>", show)
        tree.selection_set("0")

        def copy(_e: Any = None) -> None:
            sel = tree.selection()
            if sel:
                code = self.game["codes"][int(sel[0])]["code"]
                self.win.clipboard_clear()
                self.win.clipboard_append(code)
                self.status.set(self.tx("copied", code=code))
        tree.bind("<Double-1>", copy)
        tree.bind("<Return>", copy)
        ttk.Button(box, text=self.tx("copy"), style="Compact.TButton", command=copy).pack(anchor="w", pady=(6, 0))
        self.codes_tree = tree

    # -- mods from their own GitHub repository
    def _mod_box(self, mod: dict) -> None:
        box = self._box(f"🧩 {self.tx('m_mod')}: {mod['name']}")
        ttk.Label(box, text=self.tx(mod["about"]), style="Hint.TLabel", wraplength=740,
                  justify="left").pack(anchor="w")
        var = tk.StringVar(value=self.tx("m_working"))
        ttk.Label(box, textvariable=var).pack(anchor="w", pady=(4, 4))
        bar = ttk.Frame(box)
        bar.pack(anchor="w")
        go = ttk.Button(bar, text=self.tx("m_install"), style="Accent.TButton", command=lambda: self._mod_run(mod))
        go.pack(side="left")
        rm = ttk.Button(bar, text=self.tx("m_remove"), command=lambda: self._mod_run(mod, remove=True))
        rm.pack(side="left", padx=(6, 0))
        ttk.Button(bar, text="🌐 " + self.tx("m_page"),
                   command=lambda: webbrowser.open(game_mods.page_url(mod))).pack(side="left", padx=(6, 0))
        self.mod_vars[mod["id"]] = {"mod": mod, "text": var, "go": go, "remove": rm}
        self._refresh_mods()

    def _mod_folder(self, mod: dict) -> Optional[Path]:
        return game_mods.game_folder(mod, self.folders.get(self.appid))

    def _refresh_mods(self) -> None:
        for mid, w in self.mod_vars.items():
            if self.busy or self.appid not in self.folders:
                w["text"].set(self.tx("m_working"))
                w["go"].state(["disabled"])
                w["remove"].state(["disabled"])
                continue
            folder = self._mod_folder(w["mod"])
            now, rel = game_mods.installed_version(w["mod"], folder), self.releases.get(mid)
            bits = [self.tx("m_installed", v=now) if now else self.tx("m_not_installed" if folder else "m_no_game")]
            if rel is not None:
                bits.append(self.tx("m_latest", v=rel.version))
            w["text"].set(" · ".join(bits))
            newer = rel is not None and game_mods.has_update(now, rel.version)
            w["go"].configure(text=self.tx("m_update" if now else "m_install"))
            w["go"].state(["!disabled"] if folder and (not now or newer or rel is None) else ["disabled"])
            w["remove"].state(["!disabled"] if now else ["disabled"])

    def _mod_run(self, mod: dict, remove: bool = False) -> None:
        folder = self._mod_folder(mod)
        if self._running():
            self.status.set(self.tx("running"))
            return
        rel = self.releases.get(mod["id"])
        text = self.tx("m_remove_confirm", name=mod["name"]) if remove else \
            self.tx("m_confirm", name=mod["name"], v=rel.version if rel else "", repo=mod["repo"])
        if not messagebox.askyesno(self.tx("title"), text, parent=self.win):
            return
        self.busy = True
        self._refresh_mods()
        self._buttons()

        def work() -> None:
            try:
                release = rel or game_mods.fetch_latest(mod)
                self.releases[mod["id"]] = release
                game_mods.run_setup(mod, release, folder, remove=remove)
                msg = self.tx("m_removed") if remove else self.tx("m_done", key=mod["key"])
            except game_mods.ModError as exc:
                msg = self.tx({"windows": "m_windows", "no_game": "m_no_game"}.get(exc.code, "failed"), error=exc)
            except (OSError, ValueError) as exc:
                msg = self.tx("failed", error=exc)

            def done() -> None:
                self.busy = False
                self._refresh_mods()
                self._buttons()
                self.status.set(msg)
            self.app.log(f"{mod['name']}: {msg}")
            self._later(done)
        threading.Thread(target=work, daemon=True).start()

    def close(self) -> None:
        if self._may_leave():
            self.win.destroy()
