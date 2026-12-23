"""Inventory, badges, boosters and market (v4.0.4, v4.3.2) in the classic window. What may be sent is decided in :mod:`market_desk`."""
from __future__ import annotations

import tkinter as tk
import webbrowser
from tkinter import messagebox, ttk
from typing import Any, Callable, Iterable, Optional, Union

from . import market as mk, market_desk as md, trade_stock as ts

TABS = ("items", "badges", "boosters", "listings", "options")
LINKS = ("mk_open_market", "mk_trade_open", "mk_trade_matcher")       # only open the browser, always possible
GREEN, AMBER, RED, GREY = "#4caf50", "#e0a030", "#e5605a", "#8a8a8a"


class MarketWindow:
    """``app`` is the main window: settings, texts and its event queue."""

    def __init__(self, app: Any, desk: md.MarketDesk) -> None:
        self.app, self.desk, self.t = app, desk, app.t
        t = self.t
        desk.changed = lambda: app.events.put(("call", self.refresh))
        win = self.win = tk.Toplevel(app.root)
        win.title(t("mk_title"))
        win.geometry("1180x720")
        win.transient(app.root)
        win.protocol("WM_DELETE_WINDOW", self.close)
        frame = ttk.Frame(win, padding=10)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=t("mk_hint"), style="Muted.TLabel", wraplength=1140, justify="left").pack(anchor="w")
        bottom = ttk.Frame(frame)
        bottom.pack(side="bottom", fill="x", pady=(8, 0))
        self.status = tk.StringVar()
        ttk.Label(frame, textvariable=self.status, style="Muted.TLabel", wraplength=1140, justify="left").pack(
            side="bottom", anchor="w", pady=(6, 0))
        self.stop_btn = ttk.Button(bottom, text=t("mk_stop"), command=desk.stop)
        self.stop_btn.pack(side="left")
        ttk.Button(bottom, text=t("free_skipped_close"), command=self.close).pack(side="right")
        self.work_buttons: list[ttk.Button] = []
        self.buttons: dict[str, ttk.Button] = {}
        self.pages: dict[str, ttk.Frame] = {}
        self.columns: dict[str, tuple] = {}
        self.rows: dict[str, dict[str, Any]] = {}
        self.sort: dict[str, tuple[int, bool]] = {}
        self.set_badge: Optional[mk.Badge] = None
        nb = self.tabs = ttk.Notebook(frame)
        nb.pack(fill="both", expand=True, pady=(8, 0))
        self.items = self._list("items", (
            ("mk_col_name", 220, lambda i: i.name, None), ("mk_col_game", 160, lambda i: i.game, None),
            ("mk_col_kind", 90, lambda i: t("mk_kind_" + i.kind), None),
            ("mk_col_count", 60, lambda i: str(i.count), lambda i: i.count),
            ("mk_col_price", 150, lambda i: desk.money(self._offer(i)), lambda i: self._offer(i) or -1),
            ("mk_col_order", 130, lambda i: desk.money(desk.highest_order(i.market_key)),
             lambda i: desk.highest_order(i.market_key) or -1),
            ("mk_col_net", 110, lambda i: desk.money(desk.net_of(i)), lambda i: desk.net_of(i) or -1),
            ("mk_col_gems", 80, lambda i: "–" if desk.gems_of(i) is None else str(desk.gems_of(i)),
             lambda i: desk.gems_of(i) or -1),
            ("mk_col_better", 130, desk.better_text, None), ("mk_col_note", 150, lambda i: i.note, None)), (
            ("mk_load", desk.load), ("mk_prices", lambda: desk.load_prices(self.chosen("items") or desk.items)),
            ("mk_orders", lambda: desk.load_orders(self.chosen("items") or desk.items)),
            ("mk_gems", lambda: desk.load_gems(self.chosen("items") or desk.items)), ("mk_suggest", self.suggest),
            ("mk_sell", self.sell), ("mk_sell_order", self.sell_order), ("mk_unpack", self.unpack),
            ("mk_grind", self.grind),
            ("mk_open_market", lambda: self._browse(i.market_key for i in self.chosen("items")))))
        self.badges = self._list("badges", (
            ("mk_col_game", 300, lambda b: b.name, None),
            ("mk_col_kind", 130, lambda b: t("mk_kind_foil" if b.foil else "mk_kind_card"), None),
            ("mk_col_level", 80, lambda b: str(b.level), lambda b: b.level),
            ("mk_col_set", 100, lambda b: f"{b.have} / {b.total}", lambda b: b.have),
            ("mk_col_state", 170, desk.badge_state, lambda b: (not b.ready, b.missing)),
            ("mk_trade_col", 170, desk.trade_text, desk.trade_rank)), (
            ("mk_load", desk.load_badges), ("mk_set", self.show_set), ("mk_craft", self.craft),
            ("mk_trade_load", desk.load_trade), ("mk_trade_open", self.open_bot),
            ("mk_trade_matcher", lambda: webbrowser.open(ts.MATCHER_URL))))
        self.trade_hint = ttk.Label(self.pages["badges"], text=t("mk_trade_hint"), style="Muted.TLabel", justify="left",
                                    wraplength=1100)
        self.cards_text = tk.StringVar()
        ttk.Label(self.pages["badges"], textvariable=self.cards_text, justify="left", wraplength=1100).pack(
            side="bottom", anchor="w", pady=(4, 0))
        def least(value: Optional[int]) -> int:
            return -10 ** 9 if value is None else value

        self.boosters = self._list("boosters", (
            ("mk_col_game", 320, lambda b: b.name, None), ("mk_col_cost", 120, lambda b: str(b.gems), lambda b: b.gems),
            ("mk_col_worth", 130, lambda b: desk.money(desk.gem_money(b.gems)),
             lambda b: least(desk.gem_money(b.gems))),
            ("mk_col_net", 110, lambda b: desk.money(desk.booster_net(b)), lambda b: least(desk.booster_net(b))),
            ("mk_col_profit", 110, lambda b: desk.money(desk.booster_profit(b)),
             lambda b: least(desk.booster_profit(b))),
            ("mk_col_state", 230, desk.booster_state, None)), (
            ("mk_load", desk.load_boosters),
            ("mk_prices", lambda: desk.load_booster_prices(self.chosen("boosters") or desk.boosters)),
            ("mk_create", self.create),
            ("mk_open_market", lambda: self._browse(b.hash_name for b in self.chosen("boosters")))))
        self.listings = self._list("listings", (
            ("mk_col_name", 280, lambda x: x.name, None), ("mk_col_game", 230, lambda x: x.game, None),
            ("mk_col_ask", 110, lambda x: desk.money(x.price), lambda x: x.price),
            ("mk_col_price", 130, lambda x: desk.money(desk.listing_offer(x)), lambda x: desk.listing_offer(x) or -1),
            ("mk_col_net", 100, lambda x: desk.money(x.net), lambda x: x.net),
            ("mk_col_state", 190, desk.listing_state, None)), (
            ("mk_load", desk.load_listings), ("mk_prices", desk.load_listing_prices), ("mk_reprice", self.reprice),
            ("mk_cancel", self.cancel),
            ("mk_open_market", lambda: self._browse(x.hash_name for x in self.chosen("listings")))))
        self._options_tab()
        nb.bind("<<NotebookTabChanged>>", self._tab)
        self.refresh()
        desk.load()

    # -- building ----------------------------------------------------------------------------------
    def _list(self, name: str, columns: Iterable[tuple], buttons: Iterable[tuple],
              title: str = "") -> ttk.Treeview:
        columns = tuple(columns)
        page = ttk.Frame(self.tabs, padding=6)
        self.tabs.add(page, text=self.t(title or "mk_tab_" + name))
        row = ttk.Frame(page)
        row.pack(side="bottom", fill="x", pady=(6, 0))
        for i, (key, fn) in enumerate(buttons):
            if i % 5 == 0:
                line = ttk.Frame(row)
                line.pack(anchor="w", pady=2)
            btn = ttk.Button(line, text=self.t(key), command=fn,
                             style="Accent.TButton" if key in ("mk_sell", "inv_sell_all") else "TButton")
            btn.pack(side="left", padx=(0, 6))
            self.buttons[key] = btn
            if key not in LINKS:
                self.work_buttons.append(btn)
        area = ttk.Frame(page)
        area.pack(fill="both", expand=True)
        tree = ttk.Treeview(area, columns=[c[0] for c in columns], show="headings", selectmode="extended")
        for i, (key, width, _text, order) in enumerate(columns):
            tree.heading(key, text=self.t(key), command=lambda n=name, c=i: self._sort_by(n, c))
            tree.column(key, width=width, anchor="w" if order is None else "center")
        bar = ttk.Scrollbar(area, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        for tag, color in (("good", GREEN), ("near", AMBER), ("dear", RED), ("off", GREY)):
            tree.tag_configure(tag, foreground=color)
        self.columns[name] = columns
        self.pages[name] = page
        return tree

    def _options_tab(self) -> None:
        page = ttk.Frame(self.tabs, padding=10)
        self.tabs.add(page, text=self.t("mk_tab_options"))
        self.controls: dict[str, Any] = {}
        basic, more = ttk.Frame(page), ttk.Frame(page)
        basic.pack(anchor="w", fill="x")
        shown = tk.BooleanVar(value=False)

        def toggle() -> None:
            shown.set(not shown.get())
            head.configure(text=("▾ " if shown.get() else "▸ ") + self.t("pace_advanced"))
            if shown.get():
                more.pack(anchor="w", fill="x")
            else:
                more.pack_forget()

        head = ttk.Button(page, text="▸ " + self.t("pace_advanced"), command=toggle, style="Compact.TButton")
        head.pack(anchor="w", pady=8)
        for parent, options in zip((basic, more), self.option_groups):
            for row, (key, kind) in enumerate(options):
                self._option(parent, row, key, kind)

    # the Inventory tab (inventory_tab.py) has some options of its own
    label = staticmethod(md.option_label)
    option_groups: tuple = (md.BASIC_OPTIONS, md.MORE_OPTIONS)
    limits = staticmethod(lambda key: mk._RANGES[key])

    def clean(self, key: str) -> Any:
        return mk.options_from(self.app.settings)[key]

    def choices(self, key: str, kind: str) -> dict[str, Any]:
        """Text and value of every entry."""
        if kind in md.CHOICES:
            values, start = md.CHOICES[kind]
            return {self.t(start + v): v for v in values}
        return {name: number for number, name in sorted(mk.CURRENCIES.items(), key=lambda c: c[1])}

    def _put(self, key: str, value: Any) -> Any:
        """Clean the value, save it and show the new prices."""
        s = self.app.settings
        setattr(s, key, value)
        clean = self.clean(key)
        setattr(s, key, clean)
        try:
            self.app._save_settings(s)
        except OSError:
            pass
        self.refresh()
        return clean

    def _option(self, parent: ttk.Frame, row: int, key: str, kind: str) -> None:
        t, value, label = self.t, getattr(self.app.settings, key), self.label(self.t, key)
        if kind == "check":
            on = tk.BooleanVar(value=bool(value))
            self.controls[key] = on
            ttk.Checkbutton(parent, text=label, variable=on, command=lambda: self._put(key, bool(on.get()))).grid(
                row=row, column=0, columnspan=2, sticky="w", pady=3)
            return
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=3)
        box: Any
        if kind in md.CHOICES or kind == "currency":
            names = self.choices(key, kind)
            var = tk.StringVar(value=next(n for n, v in names.items() if v == value))
            box = ttk.Combobox(parent, textvariable=var, values=list(names), state="readonly", width=44)
            box.bind("<<ComboboxSelected>>", lambda _e: self._put(key, names[var.get()]))
        elif kind == "kinds":
            box, var = ttk.Frame(parent), {}
            for i, name in enumerate(mk.KINDS):
                on = var[name] = tk.BooleanVar(value=name in value.split(","))
                ttk.Checkbutton(box, text=t("mk_kind_" + name), variable=on, command=lambda: self._put(
                    key, ",".join(k for k, v in var.items() if v.get()))).grid(row=0, column=i, padx=(0, 10))
        else:
            var = tk.StringVar(value=value if kind == "text" else f"{value:g}")

            def take(_event: Any = None) -> None:
                raw = var.get()
                if kind != "text":
                    raw = mk.to_number(raw, getattr(self.app.settings, key))
                clean = self._put(key, raw)
                var.set(clean if kind == "text" else f"{clean:g}")

            if kind == "text":
                box = ttk.Entry(parent, textvariable=var, width=46)
            else:
                low, high = self.limits(key)
                box = ttk.Spinbox(parent, from_=low, to=high, increment=1 if kind == "int" else 0.5, width=12,
                                  textvariable=var, command=take)
            box.bind("<FocusOut>", take)
            box.bind("<Return>", take)
        self.controls[key] = var
        box.grid(row=row, column=1, sticky="w", padx=(10, 0), pady=3)

    # -- showing -----------------------------------------------------------------------------------
    def _offer(self, item: mk.Item) -> Optional[int]:
        price = self.desk.price_of(item)
        return price.lowest if price is not None else None

    def _tab(self, _event: Any = None) -> None:
        name = TABS[self.tabs.index("current")]
        if name == "badges" and not self.desk.young("badges"):
            self.desk.load_badges()
        elif name == "boosters" and not self.desk.young("boosters"):
            self.desk.load_boosters()
        elif name == "listings" and not self.desk.young("listings"):
            self.desk.load_listings()

    def _sort_by(self, name: str, column: int) -> None:
        old, reverse = self.sort.get(name, (-1, False))
        self.sort[name] = (column, not reverse if old == column else False)
        self.refresh()

    def _tag(self, row: Any) -> str:
        if isinstance(row, mk.Badge):
            return "good" if row.ready else "near" if row.missing == 1 else ""
        if isinstance(row, mk.Listing):
            offer = self.desk.listing_offer(row)
            return "near" if not row.active else "" if offer is None else "dear" if row.price > offer else "good"
        if isinstance(row, mk.Booster):
            profit = self.desk.booster_profit(row)
            return "off" if not row.ready else "" if profit is None else "good" if profit > 0 else "dear"
        return "" if row.marketable else "off"

    def _fill(self, name: str, rows: Iterable[Any], key: Callable[[Any], str]) -> None:
        tree: ttk.Treeview = getattr(self, name)
        columns = self.columns[name]
        rows = list(rows)
        if name in self.sort:
            column, reverse = self.sort[name]
            _key, _width, text, order = columns[column]
            rows.sort(key=order or (lambda r: text(r).casefold()), reverse=reverse)
        self.rows[name] = {key(r): r for r in rows}
        chosen, top = set(tree.selection()), tree.yview()[0]
        tree.delete(*tree.get_children())
        for ident, row in self.rows[name].items():
            tree.insert("", "end", iid=ident, values=[c[2](row) for c in columns], tags=(self._tag(row),))
        tree.selection_set([i for i in self.rows[name] if i in chosen])
        tree.yview_moveto(top)

    def refresh(self) -> None:
        if not self.win.winfo_exists():
            return
        desk = self.desk
        self._fill("items", desk.items, lambda i: i.key)
        self._fill("badges", desk.shown_badges(), lambda b: b.key)
        self._show_trade(bool(self.app.settings.market_trade_bot))
        self._fill("boosters", desk.boosters, lambda b: str(b.appid))
        self._fill("listings", desk.listings, lambda x: x.listing_id)
        if self.set_badge is not None:
            self.cards_text.set("   ·   ".join(
                f"{'✓' if c.owned else '✗'} {c.name}" + ("" if c.owned else
                                                         f" ({self._card_facts(c)})")
                for c in desk.sets.get(self.set_badge.key, [])))
        self.status.set(desk.status)
        for btn in self.work_buttons:
            btn.state(["disabled"] if desk.busy else ["!disabled"])
        self.stop_btn.state(["!disabled"] if desk.busy else ["disabled"])
        if not desk.busy and (plan := desk.take_plan()) is not None:
            self.confirm_sale(plan)

    def _card_facts(self, card: mk.SetCard) -> str:
        """Market price and, once read, the stock of the exchange bot."""
        price, bot = self.desk.money(self.desk.card_price(self.set_badge, card)), ""
        if self.app.settings.market_trade_bot:
            bot = self.desk.bot_card_text(self.set_badge, card)
        return f"{price}; {self.t('mk_trade_col')}: {bot}" if bot else price

    def _show_trade(self, on: bool) -> None:
        names = [c[0] for c in self.columns["badges"]]
        self.badges.configure(displaycolumns=names if on else names[:-1])
        if on == bool(self.trade_hint.winfo_manager()):
            return
        for key in ("mk_trade_load", "mk_trade_open", "mk_trade_matcher"):
            if on:
                self.buttons[key].pack(side="left", padx=(0, 6))
            else:
                self.buttons[key].pack_forget()
        if on:
            self.trade_hint.pack(side="bottom", anchor="w", pady=(4, 0), before=self.badges.master)
        else:
            self.trade_hint.pack_forget()

    def open_bot(self) -> None:
        """The bot's page of the marked game; the trade itself happens there."""
        rows = self.chosen("badges")
        if self._may("", "", rows):
            webbrowser.open(ts.game_url(rows[0].appid))

    def chosen(self, name: str) -> list[Any]:
        return [self.rows[name][i] for i in getattr(self, name).selection() if i in self.rows[name]]

    def _browse(self, names: Iterable[str]) -> None:
        for name in list(dict.fromkeys(n for n in names if n))[:5]:
            webbrowser.open(mk.market_url(name))

    def suggest(self) -> None:
        self.items.selection_set([i.key for i in self.desk.suggested()])

    def close(self) -> None:
        self.desk.stop()
        self.win.destroy()

    # -- sending -----------------------------------------------------------------------------------
    def _tell(self, key: str) -> None:
        messagebox.showwarning(self.t("mk_title"), self.t(key), parent=self.win)

    def _may(self, option: str, off: str, rows: list[Any]) -> bool:
        if option and not getattr(self.app.settings, option):
            self._tell(off)
            self.tabs.select(TABS.index("options"))
            return False
        if not rows:
            self._tell("mk_select_first")
        return bool(rows)

    def _send(self, fn: Callable[[], bool]) -> None:
        try:
            fn()
        except md.NotAllowed as exc:
            self._tell({"wallet": "mk_no_wallet", "busy": "acc_busy", "market_destroy_enabled": "mk_destroy_off"}.get(
                str(exc), "mk_sell_off"))

    def ask_list(self, title: str, head: str, rows: str, yes: str) -> bool:
        """The exact list with a yes button; without ``yes`` it can only be closed."""
        win, answer = tk.Toplevel(self.win), {"yes": False}
        win.title(title)
        win.transient(self.win.winfo_toplevel())
        frame = ttk.Frame(win, padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=head, wraplength=640, justify="left").pack(anchor="w")
        row = ttk.Frame(frame)
        row.pack(side="bottom", fill="x", pady=(8, 0))
        box = tk.Text(frame, width=90, height=20, wrap="word")
        box.insert("1.0", rows)
        box.configure(state="disabled")
        box.pack(fill="both", expand=True, pady=(8, 0))

        def go() -> None:
            answer["yes"] = True
            win.destroy()

        if yes:
            ttk.Button(row, text=yes, style="Accent.TButton", command=go).pack(side="left")
        ttk.Button(row, text=self.t("free_skipped_close"), command=win.destroy).pack(side="right")
        win.grab_set()
        self.win.wait_window(win)
        return answer["yes"]

    def sell(self) -> None:
        rows = self.chosen("items")
        if self._may("market_sell_enabled", "mk_sell_off", rows):
            self.desk.prepare(rows)         # refresh() shows the finished plan

    def sell_order(self) -> None:
        rows = self.chosen("items")
        if self._may("market_sell_enabled", "mk_sell_off", rows):
            self.desk.prepare_orders(rows)

    def reprice(self) -> None:
        rows = self.chosen("listings")
        if self._may("market_sell_enabled", "mk_sell_off", rows):
            self.desk.prepare_reprice(rows)

    def confirm_sale(self, plan: Union[mk.Plan, mk.PricePlan]) -> None:
        head, rows = self.desk.preview(plan)
        title, yes = ("mk_price_title", "mk_price_yes") if isinstance(plan, mk.PricePlan) else (
            "mk_plan_title", "mk_plan_yes")
        if self.ask_list(self.t(title), head, rows, self.t(yes) if plan.lines else ""):
            self._send(lambda: self.desk.reprice(plan, confirmed=True) if isinstance(plan, mk.PricePlan) else
                       self.desk.sell(plan, confirmed=True))

    def unpack(self) -> None:
        rows = self.chosen("items")
        if not self._may("market_destroy_enabled", "mk_destroy_off", rows):
            return
        plan = self.desk.unpack_plan(rows)
        if not plan:
            self._tell("mk_plan_empty")
            return
        text = "\n".join(f"{len(assets)} × {item.name} ({item.game})" for item, assets in plan)
        head = self.t("mk_ask_unpack", n=sum(len(assets) for _item, assets in plan))
        if self.ask_list(self.t("mk_title"), head, text, self.t("mk_unpack")):
            self._send(lambda: self.desk.unpack(plan, confirmed=True))

    def create(self) -> None:
        rows = self.chosen("boosters")
        if not self._may("market_destroy_enabled", "mk_destroy_off", rows):
            return
        take, head, text = self.desk.booster_preview(rows)
        if self.ask_list(self.t("mk_title"), head, text, self.t("mk_create") if take else "") and take:
            self._send(lambda: self.desk.create_boosters(take, confirmed=True))

    def grind(self) -> None:
        rows = self.chosen("items")
        if not self._may("market_destroy_enabled", "mk_destroy_off", rows):
            return
        plan = self.desk.gem_plan(rows)
        if not plan:
            self._tell("mk_plan_empty")
            return
        text = "\n".join(f"{len(assets)} × {item.name} ({item.game}): {gems}" for item, assets, gems in plan)
        head = self.t("mk_ask_grind", n=sum(len(a) for _i, a, _g in plan), gems=sum(len(a) * g for _i, a, g in plan))
        if self.ask_list(self.t("mk_title"), head, text, self.t("mk_grind")):
            self._send(lambda: self.desk.to_gems(plan, confirmed=True))

    def show_set(self) -> None:
        rows = self.chosen("badges")
        if self._may("", "", rows):
            self.set_badge = rows[0]
            self.desk.load_set(rows[0])

    def craft(self) -> None:
        rows = [b for b in self.chosen("badges") if b.ready]
        if self._may("market_destroy_enabled", "mk_destroy_off", rows) and messagebox.askyesno(
                self.t("mk_title"), self.t("mk_ask_craft", name=rows[0].name), default="no", parent=self.win):
            self._send(lambda: self.desk.craft(rows[0], confirmed=True))

    def cancel(self) -> None:
        rows = self.chosen("listings")
        if self._may("", "", rows) and messagebox.askyesno(
                self.t("mk_title"), self.t("mk_ask_cancel", n=len(rows)), default="no", parent=self.win):
            self._send(lambda: self.desk.cancel(rows, confirmed=True))


def open_market(app: Any) -> Optional[MarketWindow]:
    old = getattr(app, "_market_win", None)
    if old is not None and old.win.winfo_exists():
        old.win.lift()
        return old
    app._sync_free_vars_to_settings()
    desk = md.open_desk(lambda: app.settings, app.t, changed=lambda: None, allowed=lambda: not app._account_busy)
    if desk is None:
        messagebox.showwarning(app.t("title"), app.t("free_need_cookies"))
        return None
    app._market_win = MarketWindow(app, desk)
    app._stop_tools["market"] = (desk.stop, lambda: bool(desk.busy))     # v4.4.0
    return app._market_win
