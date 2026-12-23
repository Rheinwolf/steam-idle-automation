"""Settings group "Folders" (v4.2.6) of the classic window: every folder in one table, moved after one question.

A mixin like the store pictures; the table without its window is :mod:`folder_desk`.
"""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any, Callable, Optional

from . import config as cfg, dialog_place, folder_desk as fd, folder_merge, folder_move as fm, window_choice
from .cache_manager import describe_bytes


class FoldersMixin:
    folders_result: Optional[fm.Result] = None       # of a move that this start finished (set by finish_move)
    _desk: Optional[fd.Desk] = None

    def _folders_init(self) -> None:
        self._desk = fd.Desk(lambda: self.settings, cfg.save_settings, lambda call: self.events.put(("call", call)),
                             lambda on: self.store_pictures.hold(on))
        if self.folders_result is not None:
            self.root.after(800, self._folders_tell)

    def _folders_tell(self) -> None:
        result, type(self).folders_result = self.folders_result, None
        if result is None:
            return
        text = fd.result_text(self.t, result)
        self._append(text)
        if result.error is not None or result.left or result.lost:
            messagebox.showwarning(self.t("fold_title"), text, parent=self.root)
        elif result.merged:
            messagebox.showinfo(self.t("fold_title"), text, parent=self.root)

    # -- the form ------------------------------------------------------------------------------
    def _build_folders_group(self, inner: ttk.Frame) -> None:
        t = self.t
        grp = ttk.Labelframe(inner, text=t("fold_title"), padding=(10, 6))
        self._settings_groups["folders_group"] = grp
        ttk.Label(grp, text=t("fold_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(0, 4))
        self._fold_rows: dict[str, tuple[ttk.Label, ttk.Label, ttk.Label]] = {}
        self._fold_buttons: list[ttk.Button] = []

        def button(parent: ttk.Frame, text: str, command: Callable[[], Any], style: str = "Compact.TButton") -> ttk.Button:
            b = ttk.Button(parent, text=text, style=style, command=command)
            b.pack(side="left", padx=(0, 6))
            self._fold_buttons.append(b)
            return b

        for place in fm.PLACES:
            box = ttk.Frame(grp)
            box.pack(fill="x", anchor="w", pady=(4, 2))
            name = ttk.Label(box, style="Section.TLabel", wraplength=820, justify="left")
            path = ttk.Label(box, style="Muted.TLabel", wraplength=820, justify="left")
            new = ttk.Label(box, style="Hint.TLabel", foreground="#a4d007", wraplength=820, justify="left")
            name.pack(anchor="w")
            path.pack(anchor="w")
            line = ttk.Frame(box)
            line.pack(anchor="w", pady=(2, 0))
            button(line, t("fold_new"), lambda p=place: self._fold_browse(p))
            button(line, t("cache_dir_default_btn"), lambda p=place: self._fold_do(self._desk.standard, p))
            if place == fm.DATA:
                for target, mode in ((fm.APPDATA, "appdata"), (fm.LOCAL, "local")):
                    button(line, t("storage_" + mode), lambda v=target: self._fold_do(self._desk.target, fm.DATA, v))
            ttk.Button(line, text=t("storage_open"), style="Compact.TButton",
                       command=lambda p=place: self._fold_open(p)).pack(side="left")
            self._fold_rows[place] = (name, path, new)
        line = ttk.Frame(grp)
        line.pack(anchor="w", pady=(8, 2))
        button(line, t("fold_all"), self._fold_all)
        button(line, t("fold_all_standard"), lambda: self._fold_do(self._desk.all_in_one, ""))
        line = ttk.Frame(grp)
        line.pack(anchor="w", pady=(6, 0))
        button(line, t("fold_connect"), self._fold_connect)
        ttk.Label(grp, text=t("fold_connect_hint"), style="Muted.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w", pady=(2, 6))
        line = ttk.Frame(grp)
        line.pack(anchor="w", pady=(2, 2))
        self._fold_apply = ttk.Button(line, text=t("fold_apply"), style="Accent.TButton", command=self._fold_ask)
        self._fold_apply.pack(side="left", padx=(0, 6))
        self._fold_discard = ttk.Button(line, text=t("fold_discard"), command=self._fold_stop)
        self._fold_discard.pack(side="left")
        self.vars["fold_line"] = tk.StringVar()
        ttk.Label(grp, textvariable=self.vars["fold_line"], style="Hint.TLabel", wraplength=820, justify="left"
                  ).pack(anchor="w")
        self._fold_bar = ttk.Progressbar(grp, style="Green.Horizontal.TProgressbar", maximum=1000)
        toggle = ttk.Button(grp, text=t("pace_advanced") + " ▸", style="Compact.TButton")
        toggle.pack(anchor="w", pady=(4, 0))
        advanced = ttk.Frame(grp)
        for key, values in (("connect_settings", folder_merge.PREFER), ("move_compare", fm.COMPARE),
                             ("move_originals", fm.ORIGINALS)):
            line = ttk.Frame(advanced)
            line.pack(anchor="w", pady=1)
            ttk.Label(line, text=t(key)).pack(side="left")
            labels = {t(f"{key}_{v}"): v for v in values}
            box = ttk.Combobox(line, state="readonly", values=list(labels), width=max(map(len, labels)) + 2)
            box.set(t(f"{key}_{getattr(self.settings, key)}"))
            box.pack(side="left", padx=(6, 0))
            box.bind("<<ComboboxSelected>>", lambda _e, k=key, b=box, names=labels: self._fold_option(k, names[b.get()]))

        def flip() -> None:
            opened = bool(advanced.winfo_manager())
            advanced.pack_forget() if opened else advanced.pack(anchor="w", pady=(2, 0))
            toggle.configure(text=t("pace_advanced") + (" ▸" if opened else " ▾"))
        toggle.configure(command=flip)
        self._fold_group = grp
        self._fold_show()
        self._desk.count(self._fold_show)

    def _fold_show(self) -> None:
        if not getattr(self, "_fold_rows", None):
            return
        try:
            rows, busy = self._desk.rows(), self._desk.busy
            for row in rows:
                name, path, new = self._fold_rows[row.place]
                files, size = self._desk.sizes.get(row.place, (0, 0))
                name.configure(text=self.t("fold_" + row.place) + (f"  ·  {describe_bytes(size)}" if files else ""))
                path.configure(text=row.path + (" " + self.t("fold_is_standard") if row.default else ""))
                new.configure(text="→ " + row.target if row.target else "")
                new.pack_forget() if not row.target else new.pack(anchor="w", after=path)
            for b in self._fold_buttons:
                b.state(["disabled" if busy else "!disabled"])
            self._fold_apply.state(["!disabled" if self._desk.targets and not self._desk.error and not busy else "disabled"])
            self._fold_discard.state(["!disabled" if self._desk.targets or busy else "disabled"])
            self._fold_discard.configure(text=self.t("fold_cancel" if busy else "fold_discard"))
            if not busy:
                self._fold_bar.pack_forget()
                self.vars["fold_line"].set(self._desk.error_text(self.t))
        except tk.TclError:                          # the form was built anew meanwhile
            pass

    def _folders_show(self) -> None:
        """Bring the group into view (the "Move folders…" buttons elsewhere)."""
        canvas, inner = self._settings_canvas, self._settings_inner
        self.root.update_idletasks()
        y = self._fold_group.winfo_rooty() - inner.winfo_rooty()
        canvas.yview_moveto(max(0.0, (y - 8) / max(1, inner.winfo_height())))

    # -- choosing ------------------------------------------------------------------------------
    def _fold_do(self, call: Callable[..., None], *args: Any) -> None:
        call(*args)
        self._fold_show()

    def _fold_browse(self, place: str) -> None:
        chosen = filedialog.askdirectory(parent=self.root, initialdir=str(fm.current(place, self.settings)),
                                         title=self.t("fold_" + place))
        if chosen:
            self._fold_do(self._desk.choose, place, chosen)

    def _fold_all(self) -> None:
        chosen = filedialog.askdirectory(parent=self.root, initialdir=str(cfg.DATA_DIR), title=self.t("fold_all"))
        if chosen:
            self._fold_do(self._desk.all_in_one, chosen)

    def _fold_open(self, place: str) -> None:
        self._open_path(fm.nearest(place, self.settings))

    def _fold_option(self, key: str, value: str) -> None:
        setattr(self.settings, key, value)
        self._save_settings(self.settings)

    # -- moving --------------------------------------------------------------------------------
    def _fold_ask(self) -> None:
        t, title = self.t, self.t("fold_title")
        try:
            plan = self._desk.plan()
        except fm.MoveError as exc:
            messagebox.showwarning(title, fd.error_text(t, exc), parent=self.root)
            return
        if plan.restart and self._tied_up():
            messagebox.showinfo(title, t("fold_busy"), parent=self.root)
            return
        if plan.taken():
            both = messagebox.askyesnocancel(title, fd.merge_question(t, plan), parent=self.root)
            if both is None:
                return
            if both:
                self._fold_join(lambda: self._desk.merge(plan))
                return
            use = messagebox.askyesnocancel(title, fd.taken_text(t, plan), parent=self.root)
            if use is None:
                return
            plan.answer(fm.ADOPT if use else fm.REPLACE)
        if not messagebox.askokcancel(title, self._desk.question(t, plan), parent=self.root):
            return
        self._fold_start(plan)

    def _fold_connect(self) -> None:
        chosen = filedialog.askdirectory(parent=self.root, title=self.t("fold_connect").rstrip("…. "))
        if chosen:
            self._fold_join(lambda: self._desk.connect(chosen))

    def _fold_join(self, look: Callable[[], tuple[fm.Plan, folder_merge.Found]]) -> None:
        """Say what was found, then merge."""
        t, title = self.t, self.t("fold_title")
        try:
            plan, found = look()
        except fm.MoveError as exc:
            messagebox.showwarning(title, fd.error_text(t, exc), parent=self.root)
            return
        if plan.restart and self._tied_up():
            messagebox.showinfo(title, t("fold_busy"), parent=self.root)
            return
        if messagebox.askokcancel(title, fd.connect_text(t, plan, found), parent=self.root):
            self._fold_start(plan)

    def _fold_start(self, plan: fm.Plan) -> None:
        self._desk.start(plan, self._fold_done)
        self._fold_show()
        self._fold_bar.pack(anchor="w", fill="x", pady=2, before=self._fold_group.pack_slaves()[-1])
        self._fold_tick()

    def _fold_tick(self) -> None:
        if not self._desk.busy or self._closing:
            return
        p = self._desk.mover.progress
        self.vars["fold_line"].set(fd.progress_text(self.t, p))
        try:
            self._fold_bar.configure(value=round(1000 * p.share))
        except tk.TclError:
            pass
        self.root.after(150, self._fold_tick)

    def _fold_stop(self) -> None:
        if self._desk.busy:
            self._desk.cancel()
        else:
            self._fold_do(self._desk.discard)

    def _fold_done(self, result: Any) -> None:
        if result == fd.RESTART:
            if self._closing or self._stop_quitting:
                return                               # the next start finishes it
            if self._tied_up():                      # started while we copied: the next start finishes it
                messagebox.showinfo(self.t("fold_title"), self.t("fold_busy"), parent=self.root)
                self._desk.give_up()
                self._fold_show()
                return
            self._append(self.t("fold_wait"))
            self._restart_with(window_choice.restart_command())
            return
        self._fold_show()
        self._desk.count(self._fold_show)
        self._update_log_file_info()
        if isinstance(result, fm.MoveError):
            messagebox.showwarning(self.t("fold_title"), fd.error_text(self.t, result), parent=self.root)
            return
        text = fd.result_text(self.t, result)
        self._append(text)
        messagebox.showinfo(self.t("fold_title"), text, parent=self.root)


def finish_move(root: tk.Tk, app: type[FoldersMixin]) -> None:
    """Before the window is built: finish a move of the settings or caches, with a word of comfort if it takes long."""
    if not fm.pending():
        return
    t = fd.start_texts()
    over = dialog_place.before_the_window(root)              # the file with the place moves along
    latest: list[fm.Progress] = [fm.Progress()]
    out: list[Any] = []

    def report(p: fm.Progress) -> None:
        latest[0] = p

    worker = threading.Thread(target=lambda: out.append(fd.finish_at_start(report)), name="folder-move")
    worker.start()
    worker.join(0.4)
    if worker.is_alive():
        root.title(t("fold_title"))
        root.protocol("WM_DELETE_WINDOW", lambda: None)     # it is about their files: not half way
        frame = ttk.Frame(root, padding=24)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("fold_wait")).pack(anchor="w")
        bar = ttk.Progressbar(frame, style="Green.Horizontal.TProgressbar", maximum=1000, length=460)
        bar.pack(fill="x", pady=10)
        line = ttk.Label(frame, wraplength=460, justify="left")
        line.pack(anchor="w")
        line.configure(text=fd.progress_text(t, latest[0]))
        dialog_place.place_first(root, over)
        while worker.is_alive():
            bar.configure(value=round(1000 * latest[0].share))
            line.configure(text=fd.progress_text(t, latest[0]))
            root.update()
            worker.join(0.05)
        frame.destroy()
    app.folders_result = out[0] if out else None
