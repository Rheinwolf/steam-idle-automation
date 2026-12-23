"""The Inventory tab (v4.3.6) of the classic window. Lists, options and the question come from the market window."""
from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Any, Callable, Optional, Union

from . import button_rows, inventory as inv, market as mk, market_window as mw

FILTERS = (("game", "mk_col_game"), ("kind", "mk_col_kind"), ("state", "mk_col_state"))


class InventoryTab(mw.MarketWindow):
    """Lives in ``tab``; the desk is made when the tab is opened and again for another account."""
    label = staticmethod(inv.option_label)
    limits = staticmethod(inv.option_range)
    desk: Optional[inv.InventoryDesk]           # type: ignore[assignment]

    def __init__(self, app: Any, tab: ttk.Frame) -> None:
        self.app, self.win, self.desk, self.t = app, tab, None, app.t
        t = self.t
        self.work_buttons: list[ttk.Button] = []
        self.buttons: dict[str, ttk.Button] = {}
        self.pages: dict[str, ttk.Frame] = {}
        self.columns: dict[str, tuple] = {}
        self.rows: dict[str, dict[str, Any]] = {}
        self.sort: dict[str, tuple[int, bool]] = {}
        self._waiting = False
        self._asking = False
        app._stop_tools["inventory"] = (lambda: self.desk and self.desk.stop(),
                                        lambda: bool(self.desk and self.desk.busy))      # v4.4.0

        self.hint = ttk.Label(tab, style="Muted.TLabel", wraplength=1000, justify="left")
        self.hint.pack(anchor="w")
        tab.bind("<Configure>", lambda e: self._wrap(e.width), add="+")
        self._filter_row(tab)
        self.numbers = tk.StringVar()
        ttk.Label(tab, textvariable=self.numbers).pack(anchor="w", pady=(4, 0))
        bottom = ttk.Frame(tab)
        bottom.pack(side="bottom", fill="x", pady=(6, 0))
        self.stop_btn = ttk.Button(bottom, text=t("mk_stop"), command=lambda: self.desk and self.desk.stop())
        self.stop_btn.pack(side="right")
        self.status = tk.StringVar()
        self.status_label = ttk.Label(bottom, textvariable=self.status, style="Muted.TLabel", wraplength=900,
                                      justify="left")
        self.status_label.pack(side="left", anchor="w")

        nb = self.tabs = ttk.Notebook(tab)
        nb.pack(fill="both", expand=True, pady=(6, 0))
        self.items = self._list("items", (
            ("mk_col_name", 190, lambda i: i.name, None), ("mk_col_game", 150, lambda i: i.game, None),
            ("mk_col_kind", 100, lambda i: t("mk_kind_" + i.kind), None),
            ("mk_col_count", 60, lambda i: str(i.count), lambda i: i.count),
            ("mk_col_price", 95, lambda i: self._money(self._offer(i)), lambda i: self._offer(i) or -1),
            ("mk_col_order", 95, lambda i: self._money(self._order(i)), lambda i: self._order(i) or -1),
            ("mk_col_net", 85, lambda i: self._money(self._net(i)), lambda i: self._net(i) or -1),
            ("inv_col_total", 80, lambda i: self._money(self._total(i)), lambda i: self._total(i) or -1),
            ("mk_col_gems", 75, lambda i: "–" if self._gems(i) is None else str(self._gems(i)),
             lambda i: self._gems(i) or -1),
            ("mk_col_state", 130, lambda i: t("inv_state_" + self._state(i)), None)), (
            ("mk_load", self.load), ("mk_prices", self.load_prices), ("mk_orders", self.load_orders),
            ("inv_sell_all", self.sell_all), ("inv_sell_some", self.sell_some),
            ("mk_sell_order", self.sell_order), ("inv_protect", self.protect), ("inv_never_game", self.never_sell),
            ("mk_grind", self.grind), ("mk_open_market", lambda: self._browse(
                i.market_key for i in self.chosen("items"))), ("ss_export", self.export),
            ("mk_tab_badges", lambda: mw.open_market(self.app))), "inv_view_items")
        self.items.bind("<Double-1>", self._double)
        self.games = self._list("games", (
            ("mk_col_game", 320, lambda x: x.name, None),
            ("mk_col_count", 100, lambda x: str(x.pieces), lambda x: x.pieces),
            ("inv_card_sellable", 120, lambda x: str(x.sellable), lambda x: x.sellable),
            ("inv_card_value", 180, lambda x: self._money(x.value), lambda x: x.value)), (
            ("inv_sell_all", self.sell_all), ("inv_sell_some", self.sell_some)), "inv_view_games")
        self.games.bind("<Double-1>", lambda _e: self.show_game())
        comma = t("mk_comma") == ","

        def money(entry: dict, field: str) -> str:
            return mk.money_text(mk.to_number(entry.get(field), 0), mk.to_number(entry.get("currency"), 0), comma)

        self.sold = self._list("sold", (
            ("inv_col_time", 160, inv.when, None), ("mk_col_name", 320, lambda e: str(e.get("name") or ""), None),
            ("mk_col_ask", 130, lambda e: money(e, "price"), lambda e: mk.to_number(e.get("price"), 0)),
            ("mk_col_net", 130, lambda e: money(e, "net"), lambda e: mk.to_number(e.get("net"), 0))), (
            ("mk_tab_listings", lambda: mw.open_market(self.app)),), "inv_view_sold")
        self._options_tab()
        nb.bind("<<NotebookTabChanged>>", lambda _e: self.refresh())
        self.refresh()

    # -- building ----------------------------------------------------------------------------------
    def _wrap(self, width: int) -> None:
        self.hint.configure(wraplength=max(300, width - 40))
        self.status_label.configure(wraplength=max(250, width - 200))

    def _filter_row(self, tab: ttk.Frame) -> None:
        t, wanted = self.t, inv.Filter.from_dict(self.app.settings.inventory_filter)
        row = ttk.Frame(tab)
        row.pack(fill="x", pady=(6, 0))
        self.names: dict[str, dict[str, str]] = {
            "game": {t("inv_all_games"): ""},
            "kind": {t("inv_all_kinds"): "", **{t("mk_kind_" + k): k for k in mk.KINDS}},
            "state": {t("inv_state_" + s): s for s in inv.STATES}}
        self.filter_vars: dict[str, Any] = {}
        self.boxes: dict[str, ttk.Combobox] = {}
        self.fields: dict[str, ttk.Entry] = {}
        for key, _title in FILTERS:
            var = self.filter_vars[key] = tk.StringVar()
            box = self.boxes[key] = ttk.Combobox(row, textvariable=var, state="readonly", width=20,
                                                 values=list(self.names[key]))
            box.bind("<<ComboboxSelected>>",
                     lambda _e, k=key: self.set_filter(k, self.names[k][self.filter_vars[k].get()]))
            box.pack(side="left", padx=(0, 8))
        for key, title in (("low", "inv_low"), ("high", "inv_high")):
            ttk.Label(row, text=t(title)).pack(side="left")
            var = self.filter_vars[key] = tk.StringVar()
            field = self.fields[key] = ttk.Entry(row, textvariable=var, width=7)
            field.bind("<Return>", lambda _e, k=key: self.set_filter(k, mk.to_number(self.filter_vars[k].get(), 0.0)))
            field.bind("<FocusOut>", lambda _e, k=key: self.set_filter(k, mk.to_number(self.filter_vars[k].get(), 0.0)))
            field.pack(side="left", padx=(4, 8))
        twice = self.filter_vars["twice"] = tk.BooleanVar(value=wanted.twice)
        ttk.Checkbutton(row, text=t("inv_twice"), variable=twice,
                        command=lambda: self.set_filter("twice", bool(twice.get()))).pack(side="left", padx=(0, 8))
        ttk.Button(row, text=t("inv_reset"), command=self.reset, style="Compact.TButton").pack(side="left")
        button_rows.wrap(row)

    option_groups = (inv.SELL_OPTIONS, inv.MORE_OPTIONS + inv.VIEW_OPTIONS)

    def clean(self, key: str) -> Any:
        return inv.clean(key, getattr(self.app.settings, key))

    def choices(self, key: str, kind: str) -> dict[str, Any]:
        if key == "inventory_double":
            return {self.t("inv_double_" + v): v for v in inv.DOUBLE_ACTIONS}
        return super().choices(key, kind)

    # -- the desk ----------------------------------------------------------------------------------
    def _changed(self) -> None:
        """From the worker thread; many steps a second fill the lists only once."""
        if not self._waiting:
            self._waiting = True
            self.app.events.put(("call", self.refresh))

    def open_desk(self) -> Optional[inv.InventoryDesk]:
        self.app._sync_free_vars_to_settings()
        self.desk = inv.desk_for(self.desk, lambda: self.app.settings, self.t, changed=self._changed,
                                 allowed=lambda: not self.app._account_busy)
        return self.desk

    def shown(self) -> None:
        """The tab was opened."""
        desk = self.open_desk()
        self.refresh()
        if desk is not None and not desk.loaded and not desk.busy and not desk.problem \
                and self.app.settings.inventory_autoload:
            desk.load()

    def _need_desk(self) -> Optional[inv.InventoryDesk]:
        desk = self.open_desk()
        if desk is None:
            self._tell("free_need_cookies")
        elif desk.busy:
            return None
        return desk

    # -- cells -------------------------------------------------------------------------------------
    def _money(self, cents: Optional[int]) -> str:
        return self.desk.money(cents) if self.desk is not None else "–"

    def _net(self, item: mk.Item) -> Optional[int]:
        return self.desk.net_of(item) if self.desk is not None and item.marketable else None

    def _order(self, item: mk.Item) -> Optional[int]:
        return self.desk.highest_order(item.market_key) if self.desk is not None else None

    def _total(self, item: mk.Item) -> Optional[int]:
        net = self._net(item)
        return None if net is None else net * item.count

    def _gems(self, item: mk.Item) -> Optional[int]:
        return self.desk.gems_of(item) if self.desk is not None else None

    def _state(self, item: mk.Item) -> str:
        return self.desk.state(item) if self.desk is not None else "locked"

    def _tag(self, row: Any) -> str:
        return {"protected": "near", "locked": "off"}.get(self._state(row), "") if isinstance(row, mk.Item) else ""

    # -- filter ------------------------------------------------------------------------------------
    @property
    def wanted(self) -> inv.Filter:
        return inv.Filter.from_dict(self.app.settings.inventory_filter)

    def set_filter(self, key: str, value: Any) -> None:
        new = inv.Filter.from_dict({**self.app.settings.inventory_filter, key: value}).to_dict()
        if new != self.app.settings.inventory_filter:
            self._keep("inventory_filter", new)
        self.refresh()

    def reset(self) -> None:
        self._keep("inventory_filter", {})
        self.refresh()

    def _keep(self, key: str, value: Any) -> None:
        setattr(self.app.settings, key, value)
        try:
            self.app._save_settings(self.app.settings)
        except OSError:
            pass

    def _show_filter(self, games: set[str]) -> None:
        wanted = self.wanted
        names = sorted({g for g in games if g} | ({wanted.game} - {""}), key=str.casefold)
        self.names["game"] = {self.t("inv_all_games"): "", **{n: n for n in names}}
        self.boxes["game"].configure(values=list(self.names["game"]))
        for key, _title in FILTERS:
            self.filter_vars[key].set(next(n for n, v in self.names[key].items() if v == getattr(wanted, key)))
        for key in ("low", "high"):
            if self.win.focus_get() is not self.fields[key]:        # never while somebody types there
                value = getattr(wanted, key)
                self.filter_vars[key].set(f"{value:g}" if value else "")
        self.filter_vars["twice"].set(wanted.twice)

    # -- showing -----------------------------------------------------------------------------------
    def view(self) -> str:
        return ("items", "games", "sold", "options")[self.tabs.index("current")]

    def refresh(self) -> None:
        self._waiting = False
        if not self.win.winfo_exists() or not hasattr(self, "controls"):
            return
        desk, t = self.desk, self.t
        everything = desk.items if desk is not None else []
        self._show_filter({i.game for i in everything})
        found = desk.shown(self.wanted) if desk is not None else []
        self._fill("items", found, lambda i: i.key)
        self._fill("games", inv.by_game(found, self._net), lambda x: x.name or "?")
        history = desk.history() if desk is not None else []
        self._fill("sold", history, lambda e, n=iter(range(len(history))): str(next(n)))
        sums = inv.totals(found, self._net)
        self.numbers.set("   ·   ".join((
            f"{t('inv_card_shown')}: {sums.pieces}", f"{t('inv_card_sellable')}: {sums.sellable}",
            f"{t('inv_card_value')}: {self._money(sums.value) if found else '–'}"
            + (f" ({t('inv_unpriced', n=sums.unpriced)})" if sums.unpriced else ""))))
        self.hint.configure(text=t("inv_hint" if desk is not None else "inv_need_login"))
        busy = desk is not None and bool(desk.busy)
        text = "" if desk is None else desk.history_text(history) if self.view() == "sold" and not busy else desk.status
        self.status.set(" · ".join(x for x in (text, desk.progress() if desk is not None and busy else "") if x))
        for btn in self.work_buttons:
            btn.state(["disabled"] if busy else ["!disabled"])
        self.stop_btn.state(["!disabled"] if busy else ["disabled"])
        if desk is not None and not busy and not self._asking and (plan := desk.take_plan()) is not None:
            self.confirm_sale(plan)

    # -- work --------------------------------------------------------------------------------------
    def visible_items(self) -> list[mk.Item]:
        return self.desk.shown(self.wanted) if self.desk is not None else []

    def picked(self) -> list[mk.Item]:
        """The selected items, on the page by game those of the selected games."""
        if self.view() != "games":
            return self.chosen("items")
        names = {x.name for x in self.chosen("games")}
        return [i for i in self.visible_items() if i.game in names]

    def load(self) -> None:
        if (desk := self._need_desk()) is not None:
            desk.load()

    def load_prices(self) -> None:
        if (desk := self._need_desk()) is not None:
            desk.load_prices(self.chosen("items") or self.visible_items() or desk.items)

    def load_orders(self) -> None:
        if (desk := self._need_desk()) is not None:
            desk.load_orders(self.chosen("items") or self.visible_items() or desk.items)

    def sell_all(self) -> None:
        if (desk := self._need_desk()) is not None:
            self._prepare(desk, desk.for_sale(self.visible_items()))

    def sell_some(self) -> None:
        if (desk := self._need_desk()) is None:
            return
        rows = self.picked()
        if rows:
            self._prepare(desk, rows)
        else:
            self._tell("mk_select_first")

    def sell_order(self) -> None:
        """At once to whoever pays the most, instead of waiting for a buyer."""
        if (desk := self._need_desk()) is None:
            return
        if not (rows := self.picked()):
            self._tell("mk_select_first")
        elif self._selling_allowed():
            desk.prepare_orders(rows)

    def _prepare(self, desk: inv.InventoryDesk, rows: list[mk.Item]) -> None:
        if not rows:
            self._tell("inv_nothing")
        elif self._selling_allowed():
            desk.prepare(rows)          # refresh() shows the finished plan

    def _selling_allowed(self) -> bool:
        if not self.app.settings.market_sell_enabled:
            if not messagebox.askyesno(self.t("mk_plan_title"), self.t("inv_allow_ask"), default="no", parent=self.win):
                return False
            self._keep("market_sell_enabled", True)
            self.controls["market_sell_enabled"].set(True)
        return True

    def confirm_sale(self, plan: Union[mk.Plan, mk.PricePlan]) -> None:
        self._asking = True         # the lists may go on changing behind the question
        try:
            super().confirm_sale(plan)
        finally:
            self._asking = False

    def protect(self) -> None:
        self._toggle(self.chosen("items"))

    def _toggle(self, rows: list[mk.Item]) -> None:
        if not rows:
            self._tell("mk_select_first")
            return
        self._keep("inventory_protect", inv.toggled(self.app.settings.inventory_protect, rows))
        self.refresh()

    def never_sell(self) -> None:
        rows = self.chosen("items")
        if not rows:
            self._tell("mk_select_first")
            return
        games = (mk.app_ids(self.app.settings.market_exclude) | {i.game_appid for i in rows}) - {0}
        text = ", ".join(str(n) for n in sorted(games))
        self.controls["market_exclude"].set(self._put("market_exclude", text))

    def grind(self) -> None:
        desk, rows = self._need_desk(), self.chosen("items")
        if desk is None:
            return
        if self.app.settings.market_destroy_enabled and any(i.gem_type[0] and desk.gems_of(i) is None for i in rows):
            desk.load_gems(rows)            # first the values, then the person can decide
            return
        super().grind()

    def show_game(self) -> None:
        rows = self.chosen("games")
        if rows:
            self.set_filter("game", rows[0].name)
            self.tabs.select(0)

    def _double(self, event: Any) -> None:
        if self.items.identify_region(event.x, event.y) != "cell":
            return
        self.activate(self.chosen("items")[:1])

    def activate(self, rows: list[mk.Item]) -> None:
        action = self.app.settings.inventory_double
        if not rows:
            return
        if action == "protect":
            self._toggle(rows)
        elif action == "sell":
            if self.desk is not None and not self.desk.busy:
                self._prepare(self.desk, rows)
        else:
            self._browse([rows[0].market_key])

    def export(self) -> None:
        target = filedialog.asksaveasfilename(parent=self.win, defaultextension=".csv", filetypes=[("CSV", "*.csv")],
                                              initialfile="steam-inventory.csv")
        if target:
            self.write_csv(Path(target))

    def write_csv(self, path: Path) -> None:
        columns = self.columns["items"]
        rows = [tuple(c[2](i) for c in columns) for i in self.visible_items()]
        try:
            inv.export_csv(path, rows, [self.t(c[0]) for c in columns])
        except OSError as exc:
            messagebox.showwarning(self.t("mk_title"), str(exc), parent=self.win)

    def close(self) -> None:
        if self.desk is not None:
            self.desk.release()
