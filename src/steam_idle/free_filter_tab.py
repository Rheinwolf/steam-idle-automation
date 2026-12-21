"""The "Fine filter" box of the Free Packages tab (v3.9.4) – the Tk side of :mod:`free_filter`.

A mixin of :class:`app.App`. Rating, tags, languages and playtests filter the list; "While I play"
holds the claimer back as long as a game runs that this app did not start.
"""

from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk
from typing import Any, Callable, Optional

from . import config as cfg
from . import free_filter as ff
from . import play_detect
from . import store_search as ss
from .debug_log import dlog_warn

# well-known tags offered by the "Pick" menus (shown only when Steam's tag list has them)
POPULAR_TAGS = (19, 21, 122, 9, 599, 597, 492, 1664, 1625, 1774, 1662, 1667, 1695, 3859, 1685, 4182,
                4085, 3964, 4166, 1742, 21978, 6650, 12095, 24904, 9130)


def pick_tag(tags: ss.TagNames, word: str) -> Optional[int]:
    """One tag for what was typed: the exact name (or #id), else the shortest name containing it."""
    hits = tags.find_tags(word)
    if not hits:
        return None
    w = word.strip().lower()
    return min(hits, key=lambda i: (not tags.tag_name(i).lower().startswith(w), len(tags.tag_name(i)), i))


class FreeFilterMixin:
    """Builds and drives the fine filter. Expects the attributes of :class:`app.App`."""

    def _ff_init(self) -> None:
        self._ff = ff.RefineFilter(lambda: self._catalog)
        self._ff_gate = ff.PlayGate()
        self._ff_detector = play_detect.PlayDetector()
        self._ff_next_check = 0.0
        self._ff_watch_after = 0.0
        self._ff_loading = False
        self._ff_again = False
        self._ff_filling = False
        self._ff_vars: dict[str, Any] = {}
        self._ff.set_options(ff.RefineOptions.from_settings(self.settings))

    # -- building ------------------------------------------------------------------------------
    def _ff_build(self, grp: ttk.Labelframe, row: int) -> None:
        t, s = self.t, self.settings
        v = self._ff_vars = {}
        head = ttk.Frame(grp)
        head.grid(row=row, column=0, columnspan=2, sticky="we", pady=(2, 1))
        self._ff_toggle_btn = ttk.Button(head, text="", style="Compact.TButton", command=self._ff_toggle)
        self._ff_toggle_btn.pack(side="left")
        v["status"] = tk.StringVar(value="")
        ttk.Label(head, textvariable=v["status"], style="Muted.TLabel").pack(side="left", padx=(8, 0))
        box = self._ff_box = ttk.Frame(grp)
        box.columnconfigure(1, weight=1)
        self._ff_box_row = row + 1
        line_no = [0]

        def line(text: str) -> ttk.Frame:
            ttk.Label(box, text=t(text)).grid(row=line_no[0], column=0, sticky="w", padx=(0, 8), pady=1)
            frame = ttk.Frame(box)
            frame.grid(row=line_no[0], column=1, sticky="we", pady=1)
            line_no[0] += 1
            return frame

        def check(parent: ttk.Frame, name: str, text: str) -> None:
            v[name] = tk.BooleanVar(value=getattr(s, name))
            ttk.Checkbutton(parent, text=t(text), variable=v[name],
                            command=self._ff_changed).pack(side="left", padx=(0, 10))

        def spin(parent: ttk.Frame, name: str, text: str, high: int, step: int, width: int) -> None:
            ttk.Label(parent, text=t(text)).pack(side="left", padx=(0, 4))
            v[name] = tk.StringVar(value=str(getattr(s, name)))
            sp = ttk.Spinbox(parent, from_=0, to=high, increment=step, width=width, textvariable=v[name],
                             command=self._ff_changed)
            sp.pack(side="left", padx=(0, 10))
            sp.bind("<Return>", lambda _e: self._ff_changed())
            sp.bind("<FocusOut>", lambda _e: self._ff_changed())

        def mode(parent: ttk.Frame, name: str) -> None:
            labels = {ff.MODE_ANY: t("ff_mode_any"), ff.MODE_ALL: t("ff_mode_all")}
            v[name] = tk.StringVar(value=labels[getattr(s, name)])
            combo = ttk.Combobox(parent, textvariable=v[name], values=list(labels.values()), width=22,
                                 state="readonly")
            combo.pack(side="left", padx=(0, 10))
            combo.bind("<<ComboboxSelected>>", lambda _e: self._ff_changed())

        # rating
        r = line("ff_rating")
        spin(r, "free_min_rating", "ff_rating_min", 100, 5, 5)
        spin(r, "free_min_reviews", "ff_reviews_min", ff.MAX_REVIEWS, 10, 8)
        r = ttk.Frame(box)
        r.grid(row=line_no[0], column=1, sticky="w", pady=1)
        line_no[0] += 1
        check(r, "free_keep_unrated", "ff_keep_unrated")
        check(r, "free_rating_from_base", "ff_rating_from_base")

        # tags
        r = line("ff_tags")
        for name, text in (("free_tags_include", "ff_tags_want"), ("free_tags_exclude", "ff_tags_not")):
            ttk.Label(r, text=t(text)).pack(side="left", padx=(0, 4))
            v[name] = tk.StringVar(value=self._ff_tag_text(getattr(s, name)))
            ent = ttk.Entry(r, textvariable=v[name], width=26)
            ent.pack(side="left", padx=(0, 2))
            ent.bind("<Return>", lambda _e: self._ff_changed())
            ent.bind("<FocusOut>", lambda _e: self._ff_changed())
            btn = ttk.Menubutton(r, text=t("ff_tags_pick"), style="Compact.TButton")
            btn.menu = tk.Menu(btn, tearoff=0, postcommand=lambda n=name, b=btn: self._ff_fill_tag_menu(n, b.menu))
            btn["menu"] = btn.menu
            btn.pack(side="left", padx=(0, 6))
            if name == "free_tags_include":
                mode(r, "free_tags_mode")
                r = ttk.Frame(box)              # the unwanted tags get their own line: small windows
                r.grid(row=line_no[0], column=1, sticky="w", pady=1)
                line_no[0] += 1
        ttk.Label(box, text=t("ff_tags_hint"), style="Muted.TLabel", wraplength=800, justify="left").grid(
            row=line_no[0], column=1, sticky="w")
        line_no[0] += 1

        # languages
        r = line("ff_languages")
        self._ff_lang_vars = {}
        self._ff_lang_btn = ttk.Menubutton(r, text="", style="Compact.TButton")
        menu = self._ff_lang_btn.menu = tk.Menu(self._ff_lang_btn, tearoff=0)
        for pos, (lang_id, name) in enumerate(sorted(ff.LANGUAGES.items(), key=lambda kv: kv[1].lower())):
            var = self._ff_lang_vars[lang_id] = tk.BooleanVar(value=lang_id in s.free_languages)
            menu.add_checkbutton(label=name, variable=var, command=self._ff_changed, columnbreak=pos in (10, 20))
        self._ff_lang_btn["menu"] = menu
        self._ff_lang_btn.pack(side="left", padx=(0, 10))
        mode(r, "free_languages_mode")
        check(r, "free_language_audio", "ff_language_audio")

        # everything else
        r = line("ff_other")
        check(r, "free_keep_unknown", "ff_keep_unknown")
        r = ttk.Frame(box)
        r.grid(row=line_no[0], column=1, sticky="w", pady=1)
        line_no[0] += 1
        check(r, "free_playtest_request", "ff_playtest_request")
        r = line("ff_pause")
        check(r, "free_pause_when_playing", "ff_pause_when")
        spin(r, "free_pause_resume_minutes", "ff_pause_resume", ff.MAX_RESUME_MINUTES, 1, 5)
        ttk.Button(r, text=t("ff_reset"), style="Compact.TButton", command=self._ff_reset).pack(side="right")

        self._ff_show_box()
        self._ff_draw_summary()

    def _ff_toggle(self) -> None:
        self.settings.free_refine_open = not self.settings.free_refine_open
        self._save_settings(self.settings)
        self._ff_show_box()
        self._ff_draw_summary()

    def _ff_show_box(self) -> None:
        if self.settings.free_refine_open:
            self._ff_box.grid(row=self._ff_box_row, column=0, columnspan=2, sticky="we", pady=(0, 2))
            self._ff_refresh_tag_names()
        else:
            self._ff_box.grid_remove()

    # -- tags ----------------------------------------------------------------------------------
    def _ff_tag_names(self) -> ss.TagNames:
        if getattr(self, "_ss_tags", None) is None:
            self._ss_tags = ss.TagNames(cfg.CACHE_DIR / ss.TAGS_FILE)
        return self._ss_tags

    def _ff_refresh_tag_names(self) -> None:
        """Tag names come from the Store search's cache; it asks Steam once a week."""
        if hasattr(self, "_ss_tags_busy"):
            self._ss_refresh_tags()

    def _ff_tag_text(self, ids: list) -> str:
        tags = self._ff_tag_names()
        return ", ".join(tags.tag_name(i) for i in ids)

    def _ff_tags_loaded(self) -> None:
        """Steam's tag names arrived: "#19" becomes "Action"."""
        if not self._ff_vars:
            return
        for name in ("free_tags_include", "free_tags_exclude"):
            self._ff_vars[name].set(self._ff_tag_text(getattr(self.settings, name)))
        self._ff_draw_summary()

    def _ff_read_tags(self, name: str) -> list:
        tags = self._ff_tag_names()
        text = self._ff_vars[name].get()
        if text == self._ff_tag_text(getattr(self.settings, name)):
            return list(getattr(self.settings, name))      # untouched: keep the IDs, names may be missing
        ids: set = set()
        for part in text.split(","):
            if not part.strip():
                continue
            hit = pick_tag(tags, part)
            if hit is None:
                self._ff_vars["status"].set(self.t("ff_tag_unknown", name=part.strip()))
            else:
                ids.add(hit)
        return sorted(ids)

    def _ff_fill_tag_menu(self, name: str, menu: tk.Menu) -> None:
        menu.delete(0, "end")
        tags = self._ff_tag_names()
        chosen = set(getattr(self.settings, name))
        ids = [i for i in dict.fromkeys(list(chosen) + list(POPULAR_TAGS)) if i in tags.tags or i in chosen]
        menu.vars = []
        for tag in sorted(ids, key=lambda i: tags.tag_name(i).lower()):
            var = tk.BooleanVar(value=tag in chosen)
            menu.vars.append(var)
            menu.add_checkbutton(label=tags.tag_name(tag), variable=var,
                                 command=lambda n=name, i=tag: self._ff_toggle_tag(n, i))

    def _ff_toggle_tag(self, name: str, tag: int) -> None:
        ids = set(getattr(self.settings, name)) ^ {tag}
        self._ff_vars[name].set(", ".join(self._ff_tag_names().tag_name(i) for i in sorted(ids)))
        setattr(self.settings, name, sorted(ids))
        self._ff_changed()

    # -- reading, saving, drawing ----------------------------------------------------------------
    def _ff_sync(self) -> None:
        """Form -> settings (wrong numbers become the nearest allowed one)."""
        v, s = self._ff_vars, self.settings
        if not v:
            return
        for name in ("free_keep_unrated", "free_rating_from_base", "free_language_audio", "free_keep_unknown",
                     "free_playtest_request", "free_pause_when_playing"):
            setattr(s, name, bool(v[name].get()))
        for name in ("free_min_rating", "free_min_reviews", "free_pause_resume_minutes"):
            setattr(s, name, v[name].get().strip() or 0)
        for name in ("free_tags_mode", "free_languages_mode"):
            setattr(s, name, ff.MODE_ALL if v[name].get() == self.t("ff_mode_all") else ff.MODE_ANY)
        for name in ("free_tags_include", "free_tags_exclude"):
            setattr(s, name, self._ff_read_tags(name))
        s.free_languages = [i for i, var in self._ff_lang_vars.items() if var.get()]
        if "free_include_playtests" in self.vars:
            s.free_include_playtests = bool(self.vars["free_include_playtests"].get())
        for key, value in ff.options_from(s).items():
            setattr(s, key, value)

    def _ff_changed(self) -> None:
        if self._ff_filling or not self._ff_vars:
            return
        before = ff.options_from(self.settings)
        self._ff_vars["status"].set("")
        self._ff_sync()
        s = self.settings
        self._ff_filling = True
        try:
            for name in ("free_min_rating", "free_min_reviews", "free_pause_resume_minutes"):
                if self._ff_vars[name].get() != str(getattr(s, name)):
                    self._ff_vars[name].set(str(getattr(s, name)))
            for name in ("free_tags_include", "free_tags_exclude"):
                text = self._ff_tag_text(getattr(s, name))
                if self._ff_vars[name].get() != text:
                    self._ff_vars[name].set(text)
        finally:
            self._ff_filling = False
        if ff.options_from(s) == before and not self._ff.set_options(ff.RefineOptions.from_settings(s)):
            return
        self._ff.set_options(ff.RefineOptions.from_settings(s))
        self._save_settings(s)
        self._ff_draw_summary()
        self._ff_load_missing()
        self._render_free_table(force=True)

    def _ff_reset(self) -> None:
        """Clear the filters; the pause and the playtest choice stay as they are."""
        s, v = self.settings, self._ff_vars
        empty = cfg.Settings()
        self._ff_filling = True
        try:
            for name in ("free_min_rating", "free_min_reviews"):
                v[name].set("0")
            for name in ("free_tags_include", "free_tags_exclude"):
                v[name].set("")
                setattr(s, name, [])
            for name in ("free_tags_mode", "free_languages_mode"):
                v[name].set(self.t("ff_mode_any"))
            for name in ("free_keep_unrated", "free_rating_from_base", "free_language_audio", "free_keep_unknown"):
                v[name].set(getattr(empty, name))
            for var in self._ff_lang_vars.values():
                var.set(False)
        finally:
            self._ff_filling = False
        self._ff_changed()
        self._ff.set_options(ff.RefineOptions.from_settings(s))
        self._save_settings(s)
        self._ff_draw_summary()
        self._render_free_table(force=True)

    def _ff_summary(self) -> str:
        t, s = self.t, self.settings
        parts = []
        if s.free_min_rating:
            parts.append(t("ff_sum_rating", n=s.free_min_rating))
        if s.free_min_reviews:
            parts.append(t("ff_sum_reviews", n=f"{s.free_min_reviews:,}"))
        if s.free_tags_include:
            parts.append(t("ff_sum_tags", names=self._ff_tag_text(s.free_tags_include)))
        if s.free_tags_exclude:
            parts.append(t("ff_sum_not", names=self._ff_tag_text(s.free_tags_exclude)))
        if s.free_languages:
            parts.append(t("ff_sum_languages", names=", ".join(ff.LANGUAGES[i] for i in s.free_languages)))
        return " · ".join(parts)

    def _ff_draw_summary(self) -> None:
        t, s = self.t, self.settings
        arrow = "▾" if s.free_refine_open else "▸"
        text = self._ff_summary() or t("ff_none")
        self._ff_toggle_btn.configure(text=f"{arrow} {t('ff_title')} {text if len(text) <= 110 else text[:109] + '…'}")
        names = [ff.LANGUAGES[i] for i in s.free_languages]
        label = ", ".join(names) if len(names) <= 3 else f"{', '.join(names[:3])} +{len(names) - 3}"
        self._ff_lang_btn.configure(text=label or t("ff_languages_any"))

    # -- details from Steam ----------------------------------------------------------------------
    def _ff_load_missing(self) -> None:
        """Ask Steam in the background about listed titles the catalog cannot answer yet."""
        if not self._ff.options.active or getattr(self, "_closing", False):
            return
        if self._ff_loading:
            self._ff_again = True
            return
        with self._free_lock:
            ids = [it.filter_appid for it in self._free_catalog_items if it.filter_appid is not None]
        if not self._ff.missing(ids):
            return
        self._ff_loading, self._ff_again = True, False

        def show(text: str) -> None:
            if self._ff_vars:
                self._ff_vars["status"].set(text)

        def on_batch(done: int, total: int) -> None:
            self.events.put(("call", lambda: show(self.t("ff_loading", done=f"{done:,}", total=f"{total:,}"))))
            self._schedule_free_table_render()

        def work() -> None:
            try:
                ok = self._ff.load(ids, on_batch=on_batch)
            except Exception as exc:  # noqa: BLE001 – a filter must never take the app down
                dlog_warn("free", f"fine filter: {exc}")
                ok = False

            def done() -> None:
                self._ff_loading = False
                show("" if ok else self.t("ff_load_failed"))
                self._render_free_table(force=True)
                if ok and self._ff_again:
                    self._ff_load_missing()
            self.events.put(("call", done))

        threading.Thread(target=work, name="free-fine-filter", daemon=True).start()

    def _ff_verdict_now(self, appid: Optional[int]) -> Optional[tuple[str, str]]:
        """Claimer thread: the verdict with details asked from Steam when they are missing."""
        if appid is None or not self._ff.options.active:
            return None
        if not self._ff.known(appid) and not self._ff.load([appid], delay=0):
            return ff.REASON_UNKNOWN, "rating, tags and languages could not be read – tried again in the next run"
        return self._ff.reason(appid)

    # -- pause while you play --------------------------------------------------------------------
    def _ff_check_play(self, now: float, force: bool = False) -> None:
        """Tk thread, every few seconds while claiming: is a game running that this app did not start?"""
        s, gate, det = self.settings, self._ff_gate, self._ff_detector
        if not self.pipeline_active or not s.free_pause_when_playing or play_detect.env_disabled():
            if det.paused or gate.blocked:
                det.reset()
                gate.open()
            return
        if not force and now < self._ff_next_check:
            return
        self._ff_next_check = now + play_detect.CHECK_SECONDS
        det.ignored = set(play_detect.DEFAULT_IGNORED) | set(s.pause_ignore)
        action, playing = det.check(self.slot_pool.active_appids())
        if playing:
            gate.playing(playing)
            if action == "pause":
                self._append(self.t("ff_pause_status", games=self._ff_game_names(playing)))
        elif action == "resume":
            gate.quiet(s.free_pause_resume_minutes)
            if s.free_pause_resume_minutes <= 0:
                self._append(self.t("ff_pause_done"))

    def _ff_game_names(self, appids: Any) -> str:
        return ", ".join(self._game_name(a) for a in sorted(appids))

    def _ff_wait_while_playing(self, stop: threading.Event,
                               set_phase: Callable[..., None], after: Callable[[], None]) -> None:
        """Claimer thread: block while the gate is closed and say why."""
        from .app import format_clock

        def tick(games: Any, left: float) -> None:
            if left > 0:
                text = self.t("ff_pause_buffer", clock=format_clock(left))
            else:
                text = self.t("ff_pause_status", games=self._ff_game_names(games))
            set_phase(self.t("ff_pause_phase"), text)

        if self._ff_gate.wait(stop, tick) and not stop.is_set():
            after()

    def _ff_playing_now(self) -> bool:
        """One look for the background watcher (it has no claimer running that watches along)."""
        s = self.settings
        if not s.free_pause_when_playing or play_detect.env_disabled():
            return False
        det = play_detect.PlayDetector(s.pause_ignore)
        return bool(det.foreign(self.slot_pool.active_appids()))
