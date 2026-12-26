"""Tools around the Steam account: redeem keys, clean up licenses, wishlist, trading cards."""
from __future__ import annotations

import contextlib
import io
import threading
import time
import webbrowser
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QWidget

with contextlib.redirect_stdout(io.StringIO()):  # QFluentWidgets prints an advert on import
    from qfluentwidgets import (BodyLabel, CaptionLabel, CheckBox, ComboBox, LineEdit, MessageBoxBase, PlainTextEdit,
                                PrimaryPushButton, PushButton, SearchLineEdit, SubtitleLabel)

from .. import card_farming as cf, config as cfg, key_redeem, license_cleanup as lc, wishlist
from ..cache_manager import age_text
from ..freepackages import SteamWebSession, parse_subid_import
from ..i18n import TEXTS
from ..library import find_steam_folder, read_owned_package_ids
from .common import DecimalBox, IntBox, ask, guard_wheel, in_background, mnemonic_safe, plain, tell
from .side_panel import CheckLine
from .tables import Column, ListTable

GREEN, GREY, AMBER, RED = "#4caf50", "#8a8a8a", "#e0a030", "#e5605a"
STEAMDB_URL = "https://steamdb.info/freepackages/"


def cookies(win) -> Optional[SteamWebSession]:
    """The web login, or ``None`` after telling the person that it is missing."""
    s = win.settings
    session = SteamWebSession(s.free_sessionid, s.free_steam_login_secure)
    if session.is_configured:
        return session
    tell(win, win.t("free_need_cookies"), error=True)
    return None


class ToolDialog(MessageBoxBase):
    """A page on top of the window: hint, options, list, status line and its own buttons."""

    def __init__(self, win, title: str, hint: str = "", width: int = 860, height: int = 560) -> None:
        super().__init__(win)
        self.win, self.t = win, win.t
        self.closed = False
        self.finished.connect(self._finished)
        self.viewLayout.setSpacing(8)
        self.viewLayout.addWidget(SubtitleLabel(plain(self.t(title) if title in TEXTS["en"] else title), self))
        if hint:
            label = CaptionLabel(self.t(hint), self)
            label.setWordWrap(True)
            self.viewLayout.addWidget(label)
        self.widget.setFixedSize(min(width, win.width() - 60), min(height, win.height() - 60))
        self.yesButton.hide()
        self.cancelButton.setText(plain(self.t("free_skipped_close")))
        self.status = CaptionLabel("", self)
        self.status.setWordWrap(True)

    def stoppable(self, name: str, stop: Callable[[], Any], busy: Callable[[], bool]) -> None:
        """"Stop everything" reaches the work of this page as well, also after it was closed."""
        self.win.live.engine.stop_tools[name] = (stop, busy)

    @property
    def s(self) -> cfg.Settings:
        return self.win.settings

    def _finished(self, _code: int) -> None:
        self.closed = True
        self.on_close()
        self.deleteLater()

    def on_close(self) -> None:
        pass

    def button(self, key: str, fn: Callable[[], Any], primary: bool = False) -> PushButton:
        """A button in the bottom row, left of "Close"."""
        btn = (PrimaryPushButton if primary else PushButton)(mnemonic_safe(plain(self.t(key))), self.buttonGroup)
        btn.clicked.connect(lambda _c=False: fn())
        self.buttonLayout.insertWidget(self.buttonLayout.indexOf(self.cancelButton), btn, 1)
        return btn

    def row(self, *parts: Any) -> QHBoxLayout:
        """Texts and controls side by side."""
        lay = QHBoxLayout()
        lay.setSpacing(8)
        for part in parts:
            lay.addWidget(BodyLabel(part, self) if isinstance(part, str) else part)
        lay.addStretch(1)
        self.viewLayout.addLayout(lay)
        return lay

    def number(self, key: str, low: int, high: int, step: int = 1) -> IntBox:
        box = IntBox(self)
        box.setRange(low, high)
        box.setSingleStep(step)
        box.setValue(int(getattr(self.s, key)))
        box.setFixedWidth(130)
        box.valueChanged.connect(lambda v: self.win.set_option(key, int(v)))
        return box

    def list(self, columns: Iterable[Column], key: Callable[[Any], Any], multi: bool = False) -> ListTable:
        table = ListTable(columns, key, self.t, self, search=False, multi=multi)
        table.apply_look(self.s)
        self.viewLayout.addWidget(table, 1)
        self.viewLayout.addWidget(self.status)
        return table


class KeysDialog(ToolDialog):
    answered = Signal(object)           # from the worker thread
    COLORS = {key_redeem.STATE_REDEEMED: GREEN, key_redeem.STATE_WAITING: GREY, key_redeem.STATE_OWNED: GREY}

    def __init__(self, win, session: SteamWebSession) -> None:
        super().__init__(win, "keys_title", "keys_hint")
        t, self.session = self.t, session
        self.results: dict[str, key_redeem.RedeemResult] = {}
        self.busy = self.stopped = False
        self.text = PlainTextEdit(self)
        self.text.setFixedHeight(110)
        self.found = CaptionLabel(t("keys_found", n=0), self)
        self.text.textChanged.connect(lambda: self.found.setText(t("keys_found", n=len(self.keys()))))
        self.viewLayout.addWidget(self.text)
        self.viewLayout.addWidget(self.found)
        self.table = self.list((
            Column(t("keys_col_key"), lambda r: r.key, 230),
            Column(t("keys_col_state"), lambda r: t("keys_state_" + r.state), 190,
                   color=lambda r: self.COLORS.get(r.state, RED)),
            Column(t("keys_col_title"), lambda r: r.title or r.detail)), lambda r: r.key)
        self.start_btn = self.button("keys_start", self.start, primary=True)
        self.stop_btn = self.button("cards_stop", self.stop)
        self.stop_btn.setText(mnemonic_safe(plain(t("free_stop"))))
        self.stop_btn.setEnabled(False)
        self.answered.connect(self._show)
        self.stoppable("keys", lambda: setattr(self, "stopped", True), lambda: self.busy)
        self.text.setFocus()

    def keys(self) -> list[str]:
        return key_redeem.extract_keys(self.text.toPlainText())

    def _show(self, result: key_redeem.RedeemResult) -> None:
        self.results[result.key] = result
        self.table.set_rows(self.results.values())

    def start(self) -> None:
        keys = self.keys()
        if not keys or self.busy or not ask(self.win, self.t("keys_confirm", n=len(keys)), self.t("keys_title")):
            return
        self.busy, self.stopped = True, False
        self.results = {k: key_redeem.RedeemResult(k, key_redeem.STATE_WAITING) for k in keys}
        self.table.set_rows(self.results.values())
        self.start_btn.setEnabled(False)
        self.stop_btn.setEnabled(True)
        self.status.setText(self.t("keys_running"))
        session, log = self.session, self.win.live.engine.log

        def on_result(result: key_redeem.RedeemResult) -> None:
            if result.state != key_redeem.STATE_WAITING:
                log(f"Key {key_redeem.mask(result.key)}: {result.state} {result.title or result.detail}")
            with contextlib.suppress(RuntimeError):      # the dialog is gone
                self.answered.emit(result)

        def work() -> list[key_redeem.RedeemResult]:
            results = key_redeem.redeem_all(keys, lambda k: key_redeem.redeem_key(k, session), on_result=on_result,
                                            should_stop=lambda: self.stopped)
            with contextlib.suppress(OSError):
                key_redeem.append_history(cfg.DATA_DIR, results)
            return results

        in_background(self.win, work, self._done)

    def _done(self, results: Any) -> None:
        self.busy = False
        if self.closed:
            return
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        if isinstance(results, Exception):
            self.status.setText(str(results))
            return
        t, counts = self.t, key_redeem.summary(results)
        text = t("keys_done", ok=counts.get(key_redeem.STATE_REDEEMED, 0), owned=counts.get(key_redeem.STATE_OWNED, 0),
                 waiting=counts.get(key_redeem.STATE_WAITING, 0))
        if counts.get(key_redeem.STATE_RATE_LIMIT):
            text += " " + t("keys_rate_limited")
        if counts.get(key_redeem.STATE_AUTH):
            text += " " + t("free_need_cookies")
        self.status.setText(text)

    def stop(self) -> None:
        self.stopped = True
        self.stop_btn.setEnabled(False)

    def on_close(self) -> None:
        self.stopped = True


class LicensesDialog(ToolDialog):
    progress = Signal(str)              # from the worker thread

    def __init__(self, win, session: SteamWebSession) -> None:
        super().__init__(win, "lic_title", "lic_hint", 940, 640)
        t, self.session = self.t, session
        self.all: list[lc.FreeLicense] = []
        self.busy = False
        self.search = SearchLineEdit(self)
        self.search.setPlaceholderText(plain(t("free_search_term")).rstrip(" :"))
        self.search.setFixedWidth(200)
        self.only_claimed = CheckBox(mnemonic_safe(t("lic_only_claimed")), self)
        self.protect = CheckBox(mnemonic_safe(t("lic_protect")), self)
        self.kinds = (lc.FILTER_ALL, *lc.KINDS)
        self.kind = ComboBox(self)
        self.kind.addItems([t(f"lic_kind_{k}") for k in self.kinds])
        for box in (self.only_claimed, self.protect):
            box.setChecked(True)
            box.toggled.connect(lambda _on: self.fill())
        self.kind.currentIndexChanged.connect(lambda _i: self.fill())
        self.search.textChanged.connect(lambda _t: self.fill())
        self.row(self.search, t("lic_filter_kind"), self.kind)
        self.row(self.only_claimed, self.protect)

        def ach(lic: lc.FreeLicense) -> str:
            return "?" if lic.achievements is None else "✓" if lic.achievements else "–"

        self.table = self.list((
            Column(t("lic_col_name"), lambda x: x.name, color=lambda x: GREY if x.protected(self.protect.isChecked())
                   else ""),
            Column(t("lic_col_packageid"), lambda x: str(x.packageid), 100, key=lambda x: x.packageid, right=True),
            Column(t("lic_col_kind"), lambda x: t(f"lic_kind_{x.kind}"), 130),
            Column(t("lic_col_ach"), ach, 110),
            Column(t("lic_col_acquired"), lambda x: x.acquired, 120),
            Column(t("lic_col_app"), lambda x: "✓" if x.claimed_by_app else "", 110)), lambda x: x.packageid, multi=True)
        self.remove_btn = self.button("lic_remove", self.remove, primary=True)
        self.reload_btn = self.button("lic_reload", self.load)
        self.progress.connect(self.status.setText)
        self.load()

    def _busy(self, on: bool) -> None:
        self.busy = on
        self.remove_btn.setEnabled(not on)
        self.reload_btn.setEnabled(not on)

    def _say(self, text: str) -> None:
        with contextlib.suppress(RuntimeError):          # the dialog is gone
            self.progress.emit(text)

    def fill(self) -> None:
        shown = lc.filter_licenses(self.all, self.search.text(), self.only_claimed.isChecked(),
                                   self.kinds[max(0, self.kind.currentIndex())])
        self.table.set_rows(shown)
        if not self.busy:
            self.status.setText(self.t("lic_count", shown=len(shown), total=len(self.all)))

    def load(self) -> None:
        if self.busy:
            return
        t, session, free = self.t, self.session, self.win.live.engine.free
        self._busy(True)
        self.status.setText(t("lic_loading"))

        def work() -> Optional[list[lc.FreeLicense]]:
            found = lc.fetch_free_licenses(session)
            if found:
                self._say(t("lic_kinds_loading"))
                lc.apply_kinds(found, cfg.CACHE_DIR)
            return None if found is None else lc.mark_claimed(found, free.history().subids)

        def done(found: Any) -> None:
            if self.closed:
                return
            self._busy(False)
            if found is None or isinstance(found, Exception):
                self.status.setText(t("lic_error", error=t("free_auth_failed") if found is None
                                      else str(found) or found.__class__.__name__))
                return
            self.all = found
            self.fill()

        in_background(self.win, work, done)

    def remove(self) -> None:
        t, win = self.t, self.win
        selected = self.table.selected()
        if self.busy:
            return
        if not selected:
            self.status.setText(t("lic_pick_first"))
            return
        picked = lc.removable(selected, self.protect.isChecked())
        left_out = t("lic_protected_skipped", n=len(selected) - len(picked)) if len(picked) < len(selected) else ""
        if not picked:
            self.status.setText(t("lic_all_protected"))
            return
        names = "\n".join(f"• {x.name}" for x in picked[:12]) + ("\n…" if len(picked) > 12 else "")
        if not ask(win, t("lic_confirm", n=len(picked), names=names + (f"\n\n{left_out}" if left_out else "")),
                   t("lic_title")):
            return
        session, log, free = self.session, win.live.engine.log, win.live.engine.free
        if left_out:
            log(left_out)
        self._busy(True)
        stop, running = threading.Event(), [True]
        self.stoppable("licences", stop.set, lambda: running[0])

        def work() -> set[int]:
            removed: set[int] = set()
            for i, lic in enumerate(picked, 1):
                if stop.is_set():
                    break
                self._say(t("lic_removing", i=i, n=len(picked), name=lic.name))
                result, detail = lc.remove_free_license(lic.packageid, session)
                if result == lc.REMOVE_OK:
                    removed.add(lic.packageid)
                    log(t("lic_removed_one", name=lic.name, id=lic.packageid))
                else:
                    log(t("lic_failed_one", name=lic.name, id=lic.packageid, detail=detail))
                    if result == lc.REMOVE_AUTH:
                        break
                if i < len(picked):
                    stop.wait(lc.REMOVE_DELAY_SECONDS)
            log(t("lic_done", removed=len(removed), n=len(picked)))
            free.forget_owned()
            return removed

        def done(removed: Any) -> None:
            running[0] = False
            if self.closed:
                return
            self._busy(False)
            if isinstance(removed, Exception):
                self.status.setText(t("lic_error", error=str(removed)))
                return
            self.all = [x for x in self.all if x.packageid not in removed]
            self.fill()
            self.status.setText(t("lic_done", removed=len(removed), n=len(picked)))

        in_background(win, work, done)


class WishlistDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "wish_title", "wish_hint", 940, 640)
        t, s = self.t, self.s
        self.price = DecimalBox(self)
        self.price.setRange(0, 10_000)
        self.price.setValue(s.wishlist_max_price)
        self.price.setFixedWidth(140)
        self.price.valueChanged.connect(lambda v: self._rule("wishlist_max_price", round(float(v), 2)))
        self.country = LineEdit(self)
        self.country.setText(s.wishlist_country)
        self.country.setPlaceholderText(wishlist.default_country())
        self.country.setMaxLength(2)
        self.country.setFixedWidth(60)
        self.country.editingFinished.connect(self._country_changed)
        discount = self.number("wishlist_min_discount", 0, 100, 5)
        discount.valueChanged.connect(lambda _v: self.table.table.viewport().update())
        self.row(t("wish_every"), self.number("wishlist_check_hours", 0, wishlist.HOURS_MAX), t("wish_hours_off"),
                 t("wish_country"), self.country)
        self.row(t("wish_min_discount"), discount, t("wish_max_price"), self.price)
        self.table = self.list((
            Column(t("wish_col_name"), lambda x: x.display_name, color=self._color),
            Column(t("wish_col_price"), lambda x: x.price_text, 110, right=True, color=self._color),
            Column(t("wish_col_was"), lambda x: x.original_text if x.on_sale else "", 110, right=True),
            Column(t("wish_col_discount"), lambda x: f"-{x.discount_pct} %" if x.on_sale else "", 100,
                   key=lambda x: x.discount_pct, right=True),
            Column(t("wish_col_ends"), lambda x: time.strftime("%d.%m. %H:%M", time.localtime(x.discount_end))
                   if x.discount_end else "", 130, key=lambda x: x.discount_end or 0)), lambda x: x.appid)
        self.table.activated.connect(lambda x: webbrowser.open(x.url))
        self.status.setText(t("wish_press_check"))
        self.check_btn = self.button("wish_check_now", self.check, primary=True)
        self.button("wish_open_store", self.open_store)
        self.button("cal_btn", self.open_calendar)
        win.live.wishlist.connect(self.show_result)
        last = win.last_wishlist
        if last is not None:
            self.show_result(last)
        else:       # v4.5.7: the list of the last time, until "Check now" is pressed
            in_background(self, win.live.engine.kept_wishlist, self._show_kept)

    def _show_kept(self, res) -> None:
        if res is None or isinstance(res, Exception) or self.closed or self.win.last_wishlist is not None \
                or not self.check_btn.isEnabled():
            return
        self.show_result(res)
        self.status.setText(self.t("kept_from", age=age_text(res.fetched)))

    def _color(self, item: wishlist.WishItem) -> str:
        return GREEN if wishlist.is_deal(item, self.s.wishlist_min_discount, self.s.wishlist_max_price) else ""

    def _rule(self, key: str, value: Any) -> None:
        self.win.set_option(key, value)
        self.table.table.viewport().update()

    def _country_changed(self) -> None:
        value = wishlist.normalize_country(self.country.text())
        self.country.setText(value)
        if value != self.s.wishlist_country:
            self.win.set_option("wishlist_country", value)

    def check(self) -> None:
        self._country_changed()
        self.check_btn.setEnabled(False)
        self.status.setText(self.t("wish_loading"))
        self.win.live.post(lambda: self.win.live.engine.check_wishlist(manual=True))

    def show_result(self, res) -> None:
        if self.closed:
            return
        self.check_btn.setEnabled(True)
        if res.error:
            self.status.setText(res.error)
            return
        self.table.set_rows(res.items)
        self.status.setText(self.t("wish_checked", total=len(res.items), sale=sum(1 for x in res.items if x.on_sale),
                                   new=len(res.deals)))

    def open_store(self) -> None:
        for item in self.table.selected():
            webbrowser.open(item.url)

    def open_calendar(self) -> None:
        from .releases_dialog import open_releases      # that page is built on this module
        self.done(0)
        open_releases(self.win)


class CardsDialog(ToolDialog):
    def __init__(self, win) -> None:
        super().__init__(win, "cards_title", "cards_hint")
        t = self.t
        self.running: frozenset[int] = frozenset()
        self.row(t("cards_parallel"), self.number("cards_parallel", 1, 32), t("cards_check_minutes"),
                 self.number("cards_check_minutes", cf.MIN_CHECK_MINUTES, cf.MAX_CHECK_MINUTES, 5))
        order = ComboBox(self)
        order.addItems([plain(t("cards_order_" + k)) for k in cf.ORDERS])
        order.setCurrentIndex(cf.ORDERS.index(cf.normalize_order(self.s.cards_order)))
        order.currentIndexChanged.connect(self._order_changed)
        guard_wheel(order)
        self.order = order
        self.row(t("cards_order"), order, t("cards_warmup_parallel"), self.number("cards_warmup_parallel", 1, 32))
        warm = DecimalBox(self, 1)
        warm.setRange(0, cf.WARMUP_MAX_HOURS)
        warm.setSingleStep(0.5)
        warm.setValue(self.s.cards_warmup_hours)
        warm.setFixedWidth(130)
        warm.valueChanged.connect(lambda v: win.set_option("cards_warmup_hours", float(v)))
        self.row(t("cards_warmup_hours"), warm)
        self.table = self.list((
            Column(t("cards_col_name"), lambda g: g.name),
            Column(t("cards_col_appid"), lambda g: str(g.appid), 100, key=lambda g: g.appid, right=True),
            Column(t("cards_col_drops"), lambda g: str(g.drops), 110, key=lambda g: g.drops, right=True),
            Column(t("cards_col_hours"), lambda g: f"{g.hours:g}", 90, key=lambda g: g.hours, right=True),
            Column(t("cards_col_state"), lambda g: t("cards_state_running") if g.appid in self.running else "", 130,
                   color=lambda _g: AMBER)), lambda g: g.appid)
        self.start_btn = self.button("cards_start", self.start, primary=True)
        self.stop_btn = self.button("cards_stop", lambda: win.live.post(win.live.engine.stop_cards))
        self.reload_btn = self.button("lic_reload", lambda: win.live.post(win.live.engine.load_cards))
        win.live.cards.connect(self.show_status)
        win.live.call(win.live.engine.card_status, self, self._first)

    def _order_changed(self, index: int) -> None:
        self.win.set_option("cards_order", cf.ORDERS[index])
        self.win.flush()
        self.win.live.call(self.win.live.engine.card_status, self, self.show_status)

    def _first(self, status) -> None:
        self.show_status(status)
        if not status.on and not status.games:
            self.win.live.post(self.win.live.engine.load_cards)

    def start(self) -> None:
        self.win.flush()
        self.win.live.call(self.win.live.engine.start_cards_by_hand, self,
                           lambda missing: self.status.setText(missing) if isinstance(missing, str) and missing else None)

    def show_status(self, st) -> None:
        if self.closed or isinstance(st, Exception):
            return
        t, self.running = self.t, st.running
        self.table.set_rows(st.games)
        if st.loading:
            text = t("cards_loading")
        elif st.on:
            text = t("cards_status_running", running=len(st.running), games=len(st.games), drops=st.drops)
        else:
            text = st.error or t("cards_status_idle", games=len(st.games), drops=st.drops)
        self.status.setText(text)
        self.start_btn.setEnabled(not st.on)
        self.stop_btn.setEnabled(st.on and not st.stopping)
        self.reload_btn.setEnabled(not st.loading and not st.on)


class ImportDialog(ToolDialog):
    """Paste the SteamDB script or a list of SubIDs."""

    def __init__(self, win, imported: Iterable[int]) -> None:
        super().__init__(win, "free_import_title", "free_import_desc", 720, 460)
        imported = list(imported)
        self.known: set[int] = set()
        self.box = PlainTextEdit(self)
        self.box.setPlainText(", ".join(map(str, imported)))
        self.box.textChanged.connect(self.count)
        self.viewLayout.addWidget(self.box, 1)
        self.viewLayout.addWidget(self.status)
        self.button("free_import_apply", self.apply, primary=True)
        self.button("free_import_clear", self.clear)
        self.button("free_import_open_steamdb", lambda: webbrowser.open(STEAMDB_URL))
        self.count()

        def owned() -> set[int]:
            steam = find_steam_folder(self.s.steam_path)
            return set(read_owned_package_ids(steam)) if steam is not None else set()

        in_background(win, owned, self._owned)

    def _owned(self, found: Any) -> None:
        if not self.closed and not isinstance(found, Exception):
            self.known = found
            self.count()

    def subids(self) -> list[int]:
        return parse_subid_import(self.box.toPlainText())

    def count(self) -> None:
        ids = self.subids()
        owned = sum(1 for i in ids if i in self.known)
        self.status.setText(self.t("free_import_status", total=len(ids), new=len(ids) - owned, owned=owned))

    def apply(self) -> None:
        self.win.live.engine.free.set_imported(self.subids())
        self.accept()

    def clear(self) -> None:
        self.box.clear()
        self.win.live.engine.free.set_imported([])


class ReloadDialog(ToolDialog):
    """What to forget before the whole Store is searched again. The choice is remembered."""
    PARTS = ("search", "details", "auto_skips", "manual_skips")

    def __init__(self, win) -> None:
        super().__init__(win, "free_reload_title", "free_reload_intro", 640, 360)
        self.boxes: dict[str, CheckLine] = {}
        for part in self.PARTS:
            box = self.boxes[part] = CheckLine(plain(self.t("free_reload_opt_" + part)), self)
            key = "free_reload_" + part
            box.show_value(bool(getattr(self.s, key)))
            box.changed.connect(lambda on, k=key: win.set_option(k, bool(on)))
            self.viewLayout.addWidget(box)
        note = CaptionLabel(self.t("free_reload_keep_note"), self)
        note.setWordWrap(True)
        self.viewLayout.addWidget(note)
        self.viewLayout.addStretch(1)
        self.button("free_reload_ok", self.go, primary=True)
        self.cancelButton.setText(plain(self.t("free_reload_cancel")))

    def go(self) -> None:
        self.win.live.engine.free.rescan(**{part: line.box.isChecked() for part, line in self.boxes.items()})
        self.accept()


def show(dialog: Optional[QWidget]) -> None:
    if dialog is not None:
        dialog.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, False)
        dialog.open()


def open_keys(win) -> None:
    session = cookies(win)
    show(KeysDialog(win, session) if session else None)


def open_licenses(win) -> None:
    session = cookies(win)
    show(LicensesDialog(win, session) if session else None)


def open_wishlist(win) -> None:
    show(WishlistDialog(win))


def open_cards(win) -> None:
    show(CardsDialog(win) if cookies(win) else None)
