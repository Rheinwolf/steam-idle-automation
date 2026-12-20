"""The small overview that pops up above the notification-area icon (left click).

A borderless dark card in the app's Steam colours: three mode cards (Playtime,
Achievements, Free Packages) with a coloured status stripe, a rounded progress bar and
one line of numbers each, plus "Open window" and "Quit". It closes again when you click
somewhere else or press Esc – like the volume or Wi-Fi flyout of Windows.

It only reads the same status dictionary the phone remote uses (``App.remote_status``),
so the numbers always match the main window and the phone.
"""
from __future__ import annotations

import sys
import tkinter as tk
from typing import Callable, Optional

BG = "#171a21"
PANEL = "#1b2838"
CARD = "#22344a"
TRACK = "#32465e"
ACCENT = "#66c0f4"
GREEN = "#a4d007"
AMBER = "#f0b429"
TEXT = "#e3eaf0"
MUTED = "#8f98a0"

PANEL_W = 380
MARGIN = 10


def panel_position(cx: int, cy: int, w: int, h: int,
                   work: tuple[int, int, int, int]) -> tuple[int, int]:
    """Top-left corner for the flyout: above the mouse, centred on it, kept inside the
    monitor's work area (so it never hides behind the taskbar, wherever the taskbar is)."""
    ax, ay, aw, ah = work
    x = cx - w // 2
    y = cy - h - 14
    if y < ay + MARGIN:            # taskbar at the top: open below the mouse instead
        y = cy + 14
    x = min(max(x, ax + MARGIN), ax + aw - w - MARGIN)
    y = min(max(y, ay + MARGIN), ay + ah - h - MARGIN)
    return x, y


def mode_state(block: dict) -> str:
    """'running' | 'standby' | 'off' for one mode block of ``remote_status``."""
    if not block.get("running"):
        return "off"
    return "standby" if block.get("standby") else "running"


def mode_lines(status: dict, t: Callable[..., str]) -> list[dict]:
    """The three cards as plain data (title, state, fraction 0..1, detail text)."""
    pt = status.get("playtime") or {}
    ach = status.get("achievements") or {}
    free = status.get("free") or {}
    cards = []
    pt_total = int(pt.get("total") or 0)
    pt_detail = t("tray_pt_detail", done=int(pt.get("done") or 0), total=pt_total,
                  active=int(pt.get("active") or 0), slots=int(pt.get("slots") or 0))
    if pt.get("running") and pt.get("eta") not in (None, "", "–"):
        pt_detail += " · " + t("tray_eta", eta=pt.get("eta"))
    cards.append({"key": "playtime", "title": t("tray_mode_playtime"), "state": mode_state(pt),
                  "fraction": float(pt.get("progress") or 0.0), "detail": pt_detail})
    a_total = int(ach.get("total") or 0)
    a_unl = int(ach.get("unlocked") or 0)
    a_detail = t("tray_ach_detail", unlocked=a_unl, total=a_total, active=int(ach.get("active") or 0),
                 slots=int(ach.get("slots") or 0))
    if ach.get("running") and ach.get("eta") not in (None, "", "–"):
        a_detail += " · " + t("tray_eta", eta=ach.get("eta"))
    cards.append({"key": "achievements", "title": t("tray_mode_achievements"), "state": mode_state(ach),
                  "fraction": (a_unl / a_total) if a_total else 0.0, "detail": a_detail})
    f_total = int(free.get("total") or 0)
    f_claimed = int(free.get("claimed") or 0)
    f_detail = t("tray_free_detail", claimed=f_claimed, total=f_total, waiting=int(free.get("waiting") or 0))
    cards.append({"key": "free", "title": t("tray_mode_free"),
                  "state": "running" if free.get("running") else "off",
                  "fraction": (f_claimed / f_total) if f_total else 0.0, "detail": f_detail})
    return cards


def summary_line(status: dict, t: Callable[..., str]) -> str:
    """One short line for the icon's tooltip, e.g. 'Playtime 45 % · Achievements off'."""
    parts = []
    for card in mode_lines(status, t):
        if card["state"] == "off":
            continue
        word = t("tray_state_standby") if card["state"] == "standby" else f"{card['fraction'] * 100:.0f} %"
        parts.append(f"{card['title']} {word}")
    return " · ".join(parts) if parts else t("tray_all_off")


class TrayPanel:
    """The flyout window. One instance; :meth:`show` / :meth:`hide` / :meth:`refresh`."""

    def __init__(self, root: tk.Misc, t: Callable[..., str], title: str,
                 get_status: Callable[[], dict], on_open: Callable[[], None],
                 on_quit: Callable[[], None]) -> None:
        self.root = root
        self.t = t
        self.title = title
        self.get_status = get_status
        self.on_open = on_open
        self.on_quit = on_quit
        self.win: Optional[tk.Toplevel] = None
        self._after: Optional[str] = None
        self._cards: dict[str, dict] = {}
        self._shown_at = 0.0

    @property
    def visible(self) -> bool:
        try:
            return self.win is not None and bool(self.win.winfo_viewable())
        except tk.TclError:
            return False

    # -- build -------------------------------------------------------------------
    def _build(self) -> tk.Toplevel:
        win = tk.Toplevel(self.root)
        win.withdraw()
        win.overrideredirect(True)
        try:
            win.attributes("-topmost", True)
        except tk.TclError:
            pass
        win.configure(bg=ACCENT)                  # 1 px accent outline around the card
        body = tk.Frame(win, bg=PANEL, padx=14, pady=12)
        body.pack(fill="both", expand=True, padx=1, pady=1)

        head = tk.Frame(body, bg=PANEL)
        head.pack(fill="x")
        tk.Label(head, text="🎮  " + self.title, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 11, "bold")).pack(side="left")
        self._pill = tk.Label(head, text="", bg=CARD, fg=TEXT, font=("Segoe UI", 8, "bold"), padx=8, pady=1)
        self._pill.pack(side="right")

        for key in ("playtime", "achievements", "free"):
            card = tk.Frame(body, bg=CARD)
            card.pack(fill="x", pady=(9, 0))
            stripe = tk.Frame(card, bg=MUTED, width=4)
            stripe.pack(side="left", fill="y")
            inner = tk.Frame(card, bg=CARD, padx=10, pady=7)
            inner.pack(side="left", fill="both", expand=True)
            top = tk.Frame(inner, bg=CARD)
            top.pack(fill="x")
            title = tk.Label(top, text="", bg=CARD, fg=TEXT, font=("Segoe UI", 10, "bold"))
            title.pack(side="left")
            state = tk.Label(top, text="", bg=CARD, fg=MUTED, font=("Segoe UI", 9))
            state.pack(side="right")
            bar = tk.Canvas(inner, height=8, bg=CARD, highlightthickness=0, bd=0)
            bar.pack(fill="x", pady=(6, 4))
            detail = tk.Label(inner, text="", bg=CARD, fg=MUTED, font=("Segoe UI", 9), anchor="w", justify="left")
            detail.pack(fill="x")
            self._cards[key] = {"stripe": stripe, "title": title, "state": state, "bar": bar, "detail": detail}
            bar.bind("<Configure>", lambda _e, k=key: self._draw_bar(k))
            for w in (card, inner, top, title, state, bar, detail):
                w.bind("<Double-Button-1>", lambda _e: self._open())

        foot = tk.Frame(body, bg=PANEL)
        foot.pack(fill="x", pady=(12, 0))
        self._button(foot, self.t("tray_open"), self._open, accent=True).pack(side="left")
        self._button(foot, self.t("tray_quit"), self._quit).pack(side="right")
        tk.Label(body, text=self.t("tray_panel_hint"), bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8)).pack(fill="x", pady=(8, 0))

        win.bind("<Escape>", lambda _e: self.hide())
        win.bind("<FocusOut>", self._on_focus_out)
        return win

    def _button(self, parent: tk.Misc, text: str, command: Callable[[], None], accent: bool = False) -> tk.Label:
        bg, fg, hover = (ACCENT, BG, "#8fd3ff") if accent else (TRACK, TEXT, "#3e5874")
        btn = tk.Label(parent, text=text, bg=bg, fg=fg, font=("Segoe UI", 9, "bold"),
                       padx=14, pady=5, cursor="hand2")
        btn.bind("<Button-1>", lambda _e: command())
        btn.bind("<Enter>", lambda _e: btn.configure(bg=hover))
        btn.bind("<Leave>", lambda _e: btn.configure(bg=bg))
        return btn

    def _draw_bar(self, key: str) -> None:
        card = self._cards.get(key)
        if not card:
            return
        bar: tk.Canvas = card["bar"]
        w = max(bar.winfo_width(), 10)
        bar.delete("all")
        # thick lines with round caps = progress bar with rounded ends
        bar.create_line(4, 4, w - 4, 4, width=8, capstyle="round", fill=TRACK)
        frac = max(0.0, min(1.0, float(card.get("fraction", 0.0))))
        if frac > 0:
            bar.create_line(4, 4, 4 + max(1.0, (w - 8) * frac), 4, width=8, capstyle="round",
                            fill=card.get("color", ACCENT))

    # -- show / hide ---------------------------------------------------------------
    def show(self, cx: int, cy: int, work: tuple[int, int, int, int]) -> None:
        if self.win is None:
            self.win = self._build()
        self.refresh()
        win = self.win
        win.update_idletasks()
        w = max(PANEL_W, win.winfo_reqwidth())
        h = win.winfo_reqheight()
        x, y = panel_position(cx, cy, w, h, work)
        win.geometry(f"{w}x{h}+{x}+{y}")
        win.deiconify()
        win.lift()
        _round_corners(win)
        try:
            win.focus_force()
        except tk.TclError:
            pass
        self._schedule()

    def toggle(self, cx: int, cy: int, work: tuple[int, int, int, int]) -> None:
        if self.visible:
            self.hide()
        else:
            self.show(cx, cy, work)

    def hide(self) -> None:
        if self._after is not None:
            try:
                self.root.after_cancel(self._after)
            except tk.TclError:
                pass
            self._after = None
        if self.win is not None:
            try:
                self.win.withdraw()
            except tk.TclError:
                pass

    def destroy(self) -> None:
        self.hide()
        if self.win is not None:
            try:
                self.win.destroy()
            except tk.TclError:
                pass
            self.win = None

    def _schedule(self) -> None:
        self._after = self.root.after(1000, self._tick)

    def _tick(self) -> None:
        self._after = None
        if self.visible:
            self.refresh()
            self._schedule()

    def _on_focus_out(self, _event: tk.Event) -> None:
        # focus may just move between our own widgets: check a moment later
        self.root.after(150, self._maybe_hide)

    def _maybe_hide(self) -> None:
        try:
            focus = self.root.focus_get()
        except (tk.TclError, KeyError):
            focus = None
        if self.win is None:
            return
        if focus is None or not str(focus).startswith(str(self.win)):
            self.hide()

    def _open(self) -> None:
        self.hide()
        self.on_open()

    def _quit(self) -> None:
        self.hide()
        self.on_quit()

    # -- content -------------------------------------------------------------------
    def refresh(self) -> None:
        if self.win is None:
            return
        try:
            status = self.get_status()
        except Exception:  # noqa: BLE001 - the flyout must never break the app
            return
        cards = mode_lines(status, self.t)
        any_running = False
        for c in cards:
            ui = self._cards[c["key"]]
            color = {"running": GREEN, "standby": AMBER}.get(c["state"], MUTED)
            any_running = any_running or c["state"] != "off"
            ui["stripe"].configure(bg=color)
            ui["title"].configure(text=c["title"])
            ui["state"].configure(text=self.t("tray_state_" + c["state"]), fg=color)
            ui["detail"].configure(text=c["detail"])
            ui["fraction"] = c["fraction"]
            ui["color"] = GREEN if c["state"] == "running" else (AMBER if c["state"] == "standby" else ACCENT)
            self._draw_bar(c["key"])
        self._pill.configure(text=self.t("tray_pill_active" if any_running else "tray_pill_idle"),
                             bg=GREEN if any_running else CARD, fg=BG if any_running else TEXT)


def _round_corners(win: tk.Toplevel) -> None:
    """Windows 11: ask the window manager for rounded corners (ignored on older systems)."""
    if sys.platform != "win32":
        return
    try:  # pragma: no cover - Windows only
        import ctypes
        hwnd = ctypes.windll.user32.GetParent(win.winfo_id()) or win.winfo_id()
        pref = ctypes.c_int(2)  # DWMWCP_ROUND
        ctypes.windll.dwmapi.DwmSetWindowAttribute(ctypes.c_void_p(hwnd), 33, ctypes.byref(pref),
                                                   ctypes.sizeof(pref))
    except Exception:  # noqa: BLE001
        pass
