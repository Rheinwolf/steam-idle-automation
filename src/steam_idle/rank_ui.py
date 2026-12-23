"""The rank hunter in the classic window (v4.4.4): the card on the statistics tab and the settings group.

Rules: :mod:`rank_hunter`. Sentences: :mod:`rank_words`. Reading the library's numbers: :mod:`rank_engine`.
"""
from __future__ import annotations

import datetime as _dt
import threading
import time
import tkinter as tk
import webbrowser
from tkinter import font as tkfont, ttk
from typing import Callable, Optional

from . import config as cfg, rank_engine, rank_hunter as rh, stats_dashboard
from .debug_log import dlog_warn
from .library import Game
from .rank_words import CLOCK_KEYS, CLOCK_PARTS, REFRESH_SECONDS, Words, live_total

WARN = "#e5a823"
_DATES = {"en": "%Y-%m-%d", "fr": "%d/%m/%Y", "es": "%d/%m/%Y", "it": "%d/%m/%Y", "pt-BR": "%d/%m/%Y",
          "ar": "%d/%m/%Y", "hi": "%d/%m/%Y", "nl": "%d-%m-%Y", "ja": "%Y/%m/%d", "zh-CN": "%Y/%m/%d",
          "zh-TW": "%Y/%m/%d", "ko": "%Y. %m. %d."}
_NUMBERS_BASIC = ("rank_step_hours", "rank_step_rows")
_NUMBERS_MORE = ("rank_window_days", "rank_min_hours", "rank_history_days")
_NUMBERS_LADDER = ("rank_ladder_hours", "rank_ladder_rows")
_PICKS = {"rank_goal_mode": rh.GOAL_MODES, "rank_clock": rh.CLOCKS, "rank_pace": rh.PACES,
          "rank_ladder_area": rh.AREAS}
_CHECKS_BASIC = ("rank_card", "rank_titles")
_CHECKS_MORE = ("rank_count_free", "rank_count_apps", "rank_count_family")


def date_text(days: int, lang: str, today: Optional[_dt.date] = None) -> str:
    day = (today or _dt.date.today()) + _dt.timedelta(days=days)
    return day.strftime(_DATES.get(lang, "%d.%m.%Y"))


def time_text(at: float, lang: str) -> str:
    return _dt.datetime.fromtimestamp(at).strftime(_DATES.get(lang, "%d.%m.%Y") + " %H:%M")


class RankPanel(ttk.Frame):
    """The headline of the statistics tab. It is fed by the window and counts on by itself."""

    def __init__(self, parent: tk.Misc, t: Callable[..., str], open_settings: Callable[[], None],
                 ask: Callable[[], None], on_total: Callable[[float], None], resized: Callable[[], None]) -> None:
        super().__init__(parent, style="Card.TFrame", padding=(14, 8))
        self.t, self.words = t, Words(t)
        self.on_total, self.resized = on_total, resized
        look = ttk.Style(self)
        self.back = look.lookup("Card.TFrame", "background")
        self.ink = look.lookup("CardValue.TLabel", "foreground")
        self.muted = look.lookup("CardTitle.TLabel", "foreground")
        self.accent = look.lookup("CardSub.TLabel", "foreground")
        self.dark = look.lookup("TFrame", "background")
        self.family = tkfont.Font(self, font=look.lookup("CardValue.TLabel", "font") or "TkDefaultFont").actual("family")
        self.report: Optional[rh.Report] = None
        self.running, self.read_at, self.shown = 0, 0.0, 4
        self.parts: tuple[int, ...] = ()
        self._way: tuple[float, str, str, str] = (0.0, "", "", "")
        self.columnconfigure(1, weight=1)

        ttk.Label(self, text="🏆 " + t("rk_title").upper(), style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        buttons = ttk.Frame(self, style="Card.TFrame")
        buttons.grid(row=0, column=1, sticky="e")
        ttk.Button(buttons, text=t("tab_settings").strip(), style="Compact.TButton", command=open_settings
                   ).pack(side="right")
        self.ask = ttk.Button(buttons, text=t("rk_ladder_btn"), style="Compact.TButton", command=ask)

        numbers = ttk.Frame(self, style="Card.TFrame")
        numbers.grid(row=1, column=0, sticky="nw", padx=(0, 20), pady=(4, 0))
        self.total = self._label(numbers, "CardValue.TLabel")
        self._label(numbers, "CardTitle.TLabel", t("rk_total"), before=self.total)
        self.rank_box = ttk.Frame(numbers, style="Card.TFrame")
        self.rank_box.pack(anchor="w", pady=(6, 0))
        self._label(self.rank_box, "CardTitle.TLabel", t("rk_rank"))
        self.rank = self._label(self.rank_box, "MiniCardValue.TLabel")
        self.rank_next = self._label(self.rank_box, "CardSub.TLabel")

        right = ttk.Frame(self, style="Card.TFrame")
        right.grid(row=1, column=1, sticky="nsew", pady=(4, 0))
        self.until = ttk.Label(right, style="CardTitle.TLabel", anchor="center")
        self.until.pack(fill="x")
        self.clock = tk.Canvas(right, height=74, bg=self.back, highlightthickness=0, bd=0)
        self.way = tk.Canvas(right, height=34, bg=self.back, highlightthickness=0, bd=0)
        self.clock.pack(fill="x", pady=(2, 6))
        self.way.pack(fill="x")
        self.clock.bind("<Configure>", lambda _e: self._draw_clock())
        self.way.bind("<Configure>", lambda _e: self._draw_way())

        self.notes = [ttk.Label(self, style="CardTitle.TLabel", justify="left", wraplength=700) for _ in range(2)]
        self.notes[1].configure(foreground=WARN)
        self.goals = ttk.Frame(self, style="Card.TFrame")
        self.goals.columnconfigure(0, weight=1)
        self.goals.grid(row=6, column=0, columnspan=2, sticky="we", pady=(6, 0))
        self._rows: list[list[ttk.Label]] = []

        self.places = ttk.Frame(self, style="Card.TFrame")
        self.place_boxes: dict[str, tuple[ttk.Frame, ttk.Label, ttk.Label]] = {}
        for key in ("country", "region", "world"):
            box = ttk.Frame(self.places, style="Card.TFrame")
            self.place_boxes[key] = (box, self._label(box, "CardTitle.TLabel", t("rk_" + key)),
                                     self._label(box, "MiniCardValue.TLabel"))
        about = ttk.Frame(self, style="Card.TFrame")
        about.grid(row=5, column=0, columnspan=2, sticky="w", pady=(6, 0))
        self.ladder = ttk.Label(about, style="CardTitle.TLabel", justify="left", wraplength=700)
        self.ladder.pack(anchor="w")
        self.link = ttk.Label(about, text="steamladder.com", style="MiniCardLink.TLabel", cursor="hand2")
        self.link.pack(anchor="w")          # a condition of their API: a link wherever its numbers are shown
        self.link.bind("<Button-1>", lambda _e: webbrowser.open(rh.LADDER_SITE))
        self.bind("<Configure>", self._wrap)

    @staticmethod
    def _label(parent: tk.Misc, style: str, text: str = "–", before: Optional[tk.Misc] = None) -> ttk.Label:
        label = ttk.Label(parent, text=text, style=style)
        label.pack(anchor="w", **({"before": before} if before is not None else {}))
        return label

    def _wrap(self, e: tk.Event) -> None:
        width = max(200, e.width - 32)
        if int(str(self.notes[0].cget("wraplength"))) != width:
            for note in (*self.notes, self.ladder):
                note.configure(wraplength=width)
            self.resized()

    # -- showing -----------------------------------------------------------------------------------
    def show(self, report: rh.Report, running: int, read_at: float, titles: bool, clock: str) -> None:
        self.report, self.running, self.read_at, self.shown = report, running, read_at, CLOCK_PARTS[clock]
        w = self.words
        self.until.configure(text=w.until(report))
        for canvas in (self.clock, self.way):
            if report.next is None:
                canvas.pack_forget()
            elif not canvas.winfo_manager():
                canvas.pack(fill="x", pady=(2, 6) if canvas is self.clock else 0)
        value, sub = w.rank(report.total)
        self.rank.configure(text=value)
        self.rank_next.configure(text=sub)
        if titles:
            self.rank_box.pack(anchor="w", pady=(6, 0))
        else:
            self.rank_box.pack_forget()
        for i, (note, text) in enumerate(zip(self.notes, (w.pace(report, running), w.limit(report)))):
            note.configure(text=text)
            if text:
                note.grid(row=2 + i, column=0, columnspan=2, sticky="w", pady=(6 if i == 0 else 2, 0))
            else:
                note.grid_remove()
        self._show_goals(w.rows(report, lambda days: date_text(days, self.t.language)))
        self.count()
        self.resized()

    def show_ladder(self, s: cfg.Settings, keeper: rh.Keeper) -> None:
        """Places from Steam Ladder, and what there is to say about it."""
        ladder = self.report.ladder if self.report is not None else None
        any_place = False
        for key, (box, head, value) in self.place_boxes.items():
            place = getattr(ladder, key) if ladder is not None else 0
            box.pack_forget()
            if place > 0:
                any_place = True
                head.configure(text=self.t("rk_" + key) + (f" ({ladder.code})" if key == "country" and ladder.code else ""))
                value.configure(text=self.words.place(place))
                box.pack(side="left", padx=(0, 36))
        if any_place:
            self.places.grid(row=4, column=0, columnspan=2, sticky="w", pady=(6, 0))
        else:
            self.places.grid_remove()
        self.ladder.configure(text=self.words.ladder(s, keeper.error, ladder, lambda at: time_text(at, self.t.language)))
        if s.rank_ladder and s.ladder_key.strip():
            self.ask.pack(side="right", padx=(0, 6))
        else:
            self.ask.pack_forget()
        self.ask_state(keeper)
        self.resized()

    def ask_state(self, keeper: rh.Keeper) -> None:
        self.ask.state(["!disabled" if keeper.can_ask() else "disabled"])

    def _show_goals(self, rows: list[tuple[str, ...]]) -> None:
        while len(self._rows) < len(rows):
            line = len(self._rows)
            self._rows.append([ttk.Label(self.goals, style="CardTitle.TLabel" if not line else "CardRow.TLabel")
                               for _ in range(4)])
            for col, label in enumerate(self._rows[line]):
                label.grid(row=line, column=col, sticky="e" if col else "w", padx=(18 if col else 0, 0), pady=1)
        for i, labels in enumerate(self._rows):
            for col, label in enumerate(labels):
                if i < len(rows):
                    label.configure(text=rows[i][col])
                    label.grid()
                else:
                    label.grid_remove()

    def count(self) -> bool:
        """This second's numbers. ``True``: a goal was just reached, the list is out of date."""
        r = self.report
        if r is None:
            return False
        total = live_total(r, self.running, time.monotonic() - self.read_at)
        self.total.configure(text=self.words.hours(total, 2 if self.running else 0))
        self.on_total(total)
        if r.next is None:
            return False
        seconds = r.seconds_to(r.next.goal, total)
        parts = () if seconds is None else rh.clock_parts(seconds)
        if parts != self.parts:
            self.parts = parts
            self._draw_clock()
        way = self.words.way(r, total)
        if way != self._way:
            self._way = way
            self._draw_way()
        return total >= r.next.goal.hours

    def _draw_clock(self) -> None:
        c, count, gap = self.clock, self.shown, 8
        c.delete("all")
        width = min(130.0, (c.winfo_width() - gap * (count - 1)) / count)
        height = c.winfo_height()
        if width < 20:
            return
        left = (c.winfo_width() - width * count - gap * (count - 1)) / 2
        for i in range(count):
            x = left + i * (width + gap)
            value = "–" if not self.parts else str(self.parts[i]) if i == 0 else f"{self.parts[i]:02d}"
            c.create_rectangle(x, 0, x + width, height, fill=self.dark, width=0)
            c.create_rectangle(x, height - 3, x + width, height, fill=self.accent, width=0)
            c.create_text(x + width / 2, height * 0.38, text=value, fill=self.ink,
                          font=(self.family, 24 if len(value) < 5 else 16, "bold"))
            c.create_text(x + width / 2, height * 0.79, text=self.t(CLOCK_KEYS[i]), fill=self.muted,
                          font=(self.family, 9))

    def _draw_way(self) -> None:
        c = self.way
        share, left, middle, right = self._way
        width, height = c.winfo_width(), c.winfo_height()
        c.delete("all")
        c.create_rectangle(0, 0, width, 10, fill=self.dark, width=0)
        c.create_rectangle(0, 0, width * share, 10, fill=self.accent, width=0)
        for x, text, anchor in ((0, left, "w"), (width / 2, middle, "center"), (width, right, "e")):
            c.create_text(x, (height + 12) / 2, text=text, anchor=anchor, fill=self.muted, font=(self.family, 9))


class RankUiMixin:
    """Expects the attributes of :class:`app.App`."""

    def _rank_init(self) -> None:
        self._rank = rh.Keeper(lambda: cfg.DATA_DIR / rh.FILE)
        self._rank_next = 0.0           # the next look for the hourly sample
        self._rank_writing = False
        self._rank_reading = False
        self._rank_asking = False       # Steam Ladder is being asked, the card waits for it
        self._rank_panel: Optional[RankPanel] = None

    # -- numbers -----------------------------------------------------------------------------------
    def _rank_games(self) -> list[Game]:
        """The library with the hours of right now."""
        sched = self.playtime_scheduler
        return rank_engine.live_games(self.games, self.session_hours, sched.snapshot() if sched is not None else None)

    def _rank_running(self) -> int:
        sched = self.playtime_scheduler
        if sched is None or sched.is_paused:
            return 0
        return rank_engine.running_games(self.games, sched.snapshot(), rh.options_from(self.settings))

    def _rank_open(self) -> bool:
        try:
            return self._rank_panel is not None and self.settings.rank_card \
                and self.tabs.select() == str(self.stats_tab) and self.root.state() not in ("iconic", "withdrawn")
        except tk.TclError:
            return False

    def _rank_tick(self, now: float) -> None:
        """Every second: count on while somebody looks, and note the total now and then."""
        if self._rank_open():
            asked, self._rank_asking = self._rank_asking, self._rank.busy
            self._rank_panel.ask_state(self._rank)
            if self._rank_panel.count() or asked and not self._rank_asking or now - self._rank_panel.read_at >= REFRESH_SECONDS:
                self._rank_refresh()
        if now < self._rank_next or self._rank_writing or self.loading or not self.games:
            return
        self._rank_next, self._rank_writing = now + rank_engine.LOOK_SECONDS, True
        settings, games = self.settings, self._rank_games()

        def work() -> None:
            try:
                rank_engine.take_sample(self._rank, games, settings)
                if not self._stop_holds("scans"):
                    rank_engine.look_at_ladder(self._rank, settings)
            except OSError as exc:
                dlog_warn("rank", f"{rh.FILE}: {exc.__class__.__name__}")
            finally:
                self._rank_writing = False

        threading.Thread(target=work, name="rank-sample", daemon=True).start()

    def _rank_ask(self) -> None:
        if rank_engine.ask_ladder(self._rank, self.settings):
            self._rank_asking = True
            self._rank_panel.ask_state(self._rank)

    def _rank_refresh(self) -> None:
        """Read the report on a thread (it looks into files), then show it."""
        if self._rank_open():
            self._rank_panel.count()
        if self._rank_reading or not self._rank_open() or not self.games:
            return
        self._rank_reading = True
        panel, settings, done = self._rank_panel, self.settings, set(self.done)
        read_at, running, games = time.monotonic(), self._rank_running(), self._rank_games()

        def work() -> None:
            report = None
            try:
                report = rank_engine.make_report(games, done, settings, self._rank)
            except Exception as exc:  # noqa: BLE001 - a broken file must not stop the page for good
                dlog_warn("rank", f"rank hunter: {exc.__class__.__name__}: {exc}")
            self.events.put(("call", lambda: show(report)))

        def show(report: Optional[rh.Report]) -> None:
            self._rank_reading = False
            try:
                if report is not None and panel is self._rank_panel:
                    panel.show(report, running, read_at, settings.rank_titles, settings.rank_clock)
                    panel.show_ladder(settings, self._rank)
                    self._rank_place()
                elif report is None:
                    panel.read_at = read_at     # try again in a minute, not every second
            except tk.TclError:     # the window was built again meanwhile
                pass

        threading.Thread(target=work, name="rank-report", daemon=True).start()

    # -- the card on the statistics tab ------------------------------------------------------------
    def _build_rank_panel(self, page: ttk.Frame, before: tk.Misc) -> None:
        self._rank_before = before
        self._rank_reading = False
        self._rank_panel = RankPanel(page, self.t, self._open_rank_settings, self._rank_ask, self._rank_show_total,
                                     self._stats_fit)

    def _rank_place(self) -> None:
        panel = self._rank_panel
        if panel is None:
            return
        wanted = self.settings.rank_card and panel.report is not None and bool(self.games)
        if wanted and not panel.winfo_manager():
            panel.pack(fill="x", pady=(0, 10), before=self._rank_before)
        elif not wanted and panel.winfo_manager():
            panel.pack_forget()
        self._stats_fit()

    def _rank_show_total(self, total: float) -> None:
        """One truth for "total playtime": the card below shows what the rank hunter counts."""
        value, sub = self.stats_cards["st_hours"]
        text, small = stats_dashboard.hours_card(total, self.t, self._rank_panel.words.german)
        if value.get() != text:
            value.set(text)
            sub.set(small)

    # -- settings ----------------------------------------------------------------------------------
    def _open_rank_settings(self) -> None:
        self.tabs.select(self.settings_tab)

        def scroll(left: int = 12, before: tuple = ()) -> None:
            """The first look at the settings lays the columns out in several rounds: follow until it is quiet."""
            try:
                canvas, inner = self._settings_canvas, self._settings_inner
                if self.tabs.select() != str(self.settings_tab):
                    return
                top = self._settings_groups["rank_group"].winfo_rooty() - inner.winfo_rooty()
                now = (top, inner.winfo_height(), canvas.cget("scrollregion"))
                if now != before:       # untouched once nothing moves any more, so the user can scroll away
                    canvas.yview_moveto(max(0, top - 8) / max(1, inner.winfo_height()))
                if left > 0:
                    self.root.after(100, scroll, left - 1, now)
            except (tk.TclError, KeyError):
                pass
        self.root.after(150, scroll)

    def _build_rank_group(self, inner: ttk.Frame) -> None:
        t, s = self.t, self.settings
        grp = ttk.Labelframe(inner, text=t("rk_title"), padding=(10, 6))
        self._settings_groups["rank_group"] = grp
        grp.columnconfigure(1, weight=1)
        adv = ttk.Frame(grp)
        adv.columnconfigure(1, weight=1)
        self._rank_picks = {key: {value: t(f"{key}_{value}") for value in values} for key, values in _PICKS.items()}
        self._rank_boxes: dict[str, ttk.Widget] = {}

        def save(_e: object = None) -> None:
            self._rank_save()

        def check(parent: ttk.Frame, line: int, key: str) -> None:
            self.vars[key] = tk.BooleanVar(value=getattr(s, key))
            ttk.Checkbutton(parent, text=t(key), variable=self.vars[key], command=save
                            ).grid(row=line, column=0, columnspan=2, sticky="w")

        def field(parent: ttk.Frame, line: int, key: str, box: ttk.Widget, sticky: str = "w") -> None:
            ttk.Label(parent, text=t(key), wraplength=420, justify="left").grid(row=line, column=0, sticky="w", pady=2)
            box.grid(row=line, column=1, sticky=sticky, padx=(8, 0), pady=2)
            self._rank_boxes[key] = box
            for event in ("<FocusOut>", "<Return>", "<<ComboboxSelected>>"):
                box.bind(event, save)

        def number(parent: ttk.Frame, line: int, key: str) -> None:
            low, high = rh.LIMITS[key]
            self.vars[key] = tk.StringVar(value=str(getattr(s, key)))
            field(parent, line, key, ttk.Spinbox(parent, from_=low, to=high, width=9, textvariable=self.vars[key],
                                                 increment=500 if key == "rank_step_hours" else 1, command=save))

        def pick(parent: ttk.Frame, line: int, key: str) -> None:
            labels = self._rank_picks[key]
            self.vars[key] = tk.StringVar(value=labels[rh.options_from(s)[key]])
            field(parent, line, key, ttk.Combobox(parent, textvariable=self.vars[key], state="readonly", width=38,
                                                  values=list(labels.values())))

        def hint(parent: ttk.Frame, line: int, key: str) -> ttk.Label:
            label = ttk.Label(parent, text=t(key), style="Muted.TLabel", wraplength=780, justify="left")
            label.grid(row=line, column=0, columnspan=2, sticky="w", pady=(0, 3))
            return label

        for line, key in enumerate(_CHECKS_BASIC):
            check(grp, line, key)
        pick(grp, 2, "rank_goal_mode")
        for line, key in enumerate(_NUMBERS_BASIC, 3):
            number(grp, line, key)
        self.vars["rank_goals"] = tk.StringVar(value=s.rank_goals)
        field(grp, 5, "rank_goals", ttk.Entry(grp, textvariable=self.vars["rank_goals"]), "we")
        self._rank_goals_hint = hint(grp, 6, "rk_goals_hint")
        pick(grp, 7, "rank_clock")
        pick(grp, 8, "rank_pace")
        adv_btn = ttk.Button(grp, text=t("schedule_advanced") + " ▸", style="Compact.TButton")
        adv_btn.grid(row=15, column=0, sticky="w", pady=(6, 0))

        ttk.Separator(grp).grid(row=9, column=0, columnspan=2, sticky="we", pady=6)
        check(grp, 10, "rank_ladder")
        hint(grp, 11, "rk_ladder_hint")
        key_row = ttk.Frame(grp)
        key_row.columnconfigure(0, weight=1)
        self.vars["ladder_key"] = tk.StringVar(value=s.ladder_key)
        ladder_key = ttk.Entry(key_row, textvariable=self.vars["ladder_key"], show="•")
        ladder_key.grid(row=0, column=0, sticky="we")
        ttk.Button(key_row, text=t("rk_key_btn"), style="Compact.TButton",
                   command=lambda: webbrowser.open(rh.LADDER_KEY_PAGE)).grid(row=0, column=1, padx=(6, 0))
        field(grp, 12, "ladder_key", key_row, "we")
        self._rank_boxes["ladder_key"] = ladder_key
        for event in ("<FocusOut>", "<Return>"):
            ladder_key.bind(event, save)
        hint(grp, 13, "rk_key_hint")
        pick(grp, 14, "rank_ladder_area")

        for line, key in enumerate(_NUMBERS_MORE):
            number(adv, line, key)
        hint(adv, 3, "rk_history_hint")
        for line, key in enumerate(_CHECKS_MORE, 4):
            check(adv, line, key)
        number(adv, 7, "rank_ladder_hours")
        hint(adv, 8, "rk_hours_hint")
        number(adv, 9, "rank_ladder_rows")

        def toggle_adv() -> None:
            closed = not adv.winfo_manager()
            if closed:
                adv.grid(row=16, column=0, columnspan=2, sticky="we", pady=(6, 0))
            else:
                adv.grid_remove()
            adv_btn.configure(text=t("schedule_advanced") + (" ▾" if closed else " ▸"))
        adv_btn.configure(command=toggle_adv)
        self._rank_show_needs()

    def _rank_show_needs(self) -> None:
        """Grey out what has no effect with the present choice."""
        s = self.settings
        steps, measured = s.rank_goal_mode == "step", s.rank_pace in ("auto", "measured")
        for key, on in (("rank_step_hours", steps), ("rank_step_rows", steps),
                        ("rank_window_days", measured), ("rank_min_hours", s.rank_pace == "auto"),
                        *((key, s.rank_ladder) for key in ("ladder_key", "rank_ladder_area", *_NUMBERS_LADDER))):
            self._rank_boxes[key].state(["!disabled" if on else "disabled"])

    def _rank_apply(self) -> None:
        s, v = self.settings, self.vars
        if "rank_count_family" not in v:
            return
        raw = {**{key: getattr(s, key) for key in rh.DEFAULTS},
               **{key: v[key].get() for key in (
                   *_CHECKS_BASIC, *_CHECKS_MORE, "rank_ladder", *_NUMBERS_BASIC, *_NUMBERS_MORE, *_NUMBERS_LADDER)}}
        for key, labels in self._rank_picks.items():
            raw[key] = next((value for value, label in labels.items() if label == v[key].get()), "")
        fine = rh.goals_ok(v["rank_goals"].get())
        self._rank_goals_hint.configure(foreground=WARN if not fine else ttk.Style(self.root).lookup(
            "Muted.TLabel", "foreground"))
        if fine:        # else the last list that could be read stays in force
            raw["rank_goals"] = v["rank_goals"].get()
        before = (s.rank_ladder, s.ladder_key)
        for key, value in rh.options_from(raw).items():
            setattr(s, key, value)
        s.ladder_key = v["ladder_key"].get().strip()
        if (s.rank_ladder, s.ladder_key) != before:
            self._rank_next = 0.0       # do not let anybody wait ten minutes for the first answer
        for key in (*_NUMBERS_BASIC, *_NUMBERS_MORE, *_NUMBERS_LADDER):
            v[key].set(str(getattr(s, key)))
        self._rank_show_needs()

    def _rank_save(self) -> None:
        self._rank_apply()
        self._save_settings(self.settings)
        self._rank_place()
        if self._rank_panel is not None and self._rank_panel.report is not None:
            self._rank_panel.show_ladder(self.settings, self._rank)
