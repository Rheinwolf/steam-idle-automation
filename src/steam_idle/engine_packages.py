"""The package catalog as both windows show it (v4.6.2), and its place in the engine of the Qt window.

The rules are in :mod:`steam_packages`; here is what it says and :class:`PackagesMixin`.
"""
from __future__ import annotations

import time
from typing import Any

from . import config as cfg, steam_packages as sp
from .engine_catalog import num
from .eta import format_eta_duration
from .i18n import steam_language

BASIC = ("pkgs_scope", "pkgs_stream")
ADVANCED = ("pkgs_minutes", "pkgs_full_days", "pkgs_recent", "pkgs_pause_ms", "pkgs_single")


def _day(t: Any, stamp: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(stamp)) if stamp > 0 else t("pk_never")


def state_text(t: Any, st: sp.Status) -> str:
    """What the catalog is doing, one line."""
    if st.state == sp.RUNNING:
        done, total = min(st.done, st.total), max(1, st.total)
        return t("pk_running", phase=t("pk_ph_" + (st.phase or sp.P_LISTED)), done=num(t, done), total=num(t, total),
                 percent=int(100 * done / total), left=format_eta_duration(t, st.seconds) if st.seconds > 0 else "…")
    if st.state == sp.WAITING:
        return t("pk_st_waiting", error=st.error, when=time.strftime("%H:%M", time.localtime(st.until)))
    return t("pk_st_" + st.state, n=num(t, st.waiting))


def stock_text(t: Any, st: sp.Status) -> str:
    """What is in the database, up to four lines."""
    if not (st.bundles or st.subs or st.hidden):
        return ""
    lines = [t("pk_counts", bundles=num(t, st.bundles), subs=num(t, st.subs), hidden=num(t, st.hidden))]
    if st.exist:
        lines.append(t("pk_exist", n=num(t, st.exist)))
    lines.append(t("pk_dates", when=_day(t, st.updated), full=_day(t, st.full)))
    if st.live_at > 0:
        lines.append(t("pk_stream", when=_day(t, st.live_at), n=num(t, st.live)))
    return "\n".join(lines)


def buttons(st: sp.Status, settings: Any) -> dict[str, bool]:
    """Which buttons make sense now."""
    on, busy, some = settings.pkgs_on, st.state == sp.RUNNING, bool(st.bundles or st.subs or st.hidden)
    open_walk = bool(st.walk)
    return {"start": not busy and not some and not open_walk, "go_on": not busy and open_walk,
            "update": not busy and some and not open_walk, "full": not busy and some and st.full > 0,
            "pause": on and (busy or not settings.pkgs_paused and (some or open_walk)), "delete": some}


def share(st: sp.Status) -> int:
    """Of 1000."""
    return round(1000 * min(st.done, st.total) / max(1, st.total)) if st.state == sp.RUNNING else 0


# -- in the pack search ----------------------------------------------------------------------------------
def pack_state(t: Any, st: sp.Status) -> str:
    """Stands below the pack search while the catalog provides its list."""
    return t("bd_kept") + (": " + state_text(t, st) if st.state != sp.IDLE else "")


def pack_button(st: sp.Status) -> str:
    """Key of the button that loads the packs."""
    return "pk_pause" if st.state == sp.RUNNING else "pk_go_on" if st.walk else "pk_update" if st.subs else "pk_start"


class PackagesMixin:
    def _packages_init(self) -> None:
        self._pkgs_next = 0.0
        self.packages = sp.PackageCatalog(
            lambda: cfg.CACHE_DIR / sp.CACHE_FILE, self.settings,
            changed=lambda: self._emit("packages", self.packages.status),
            save=lambda: cfg.save_settings(self.settings), language=lambda: steam_language(self.t.language))
        self.packages.look_up()

    def _packages_tick(self, now: float) -> None:
        if now >= self._pkgs_next:
            self._pkgs_next = now + 1.0
            self.packages.held = self._holds("scans")
            self.packages.tick()

    def _packages_options(self, keys: set[str]) -> None:
        if "pkgs_on" in keys and self.settings.pkgs_on:
            self.start_packages()                    # the switch is the start
        elif any(k.startswith("pkgs_") for k in keys):
            self.packages.options_changed()

    def start_packages(self, full: bool = False) -> None:
        """By hand."""
        self.by_hand("scans")
        self.packages.held = False
        self.packages.start(full)

    def refresh_packages(self, manual: bool) -> str:
        """The refresh of the cache table. A walk that is due by its rule starts by itself (:meth:`tick`)."""
        if not manual:
            return ""
        if not self.settings.pkgs_on:
            return self.t("pk_off")
        self.start_packages()
        return ""
