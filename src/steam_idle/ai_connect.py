"""AI assistants: the "Connect Claude" window (v3.9.9).

Before, the button wrote an entry into Claude's settings and that was it: nothing visible happened. This window
shows three lamps instead – the program answers, extension handed over, Claude was here – and looks again every
second. ``steps`` decides what they show (no window needed, tested); the rest is Tk.
"""
from __future__ import annotations

import threading
import time
import tkinter as tk
from tkinter import ttk
from typing import Any, Callable, Optional

from . import ai_server, mcp_setup

GREEN, YELLOW, RED, GREY = "#57d38c", "#f2c14e", "#ff6b6b", "#7c8aa0"  # Tk on Windows has no coloured emoji


def steps(t: Callable[..., str], test: Optional[tuple[bool, str]], server: Any, opened: bool,
          clock: Callable[[float], str]) -> list[tuple[str, str]]:
    """(lamp colour, text) of the three steps. ``test``: result of ``ai_server.self_test``, None while it runs."""
    if test is None:
        first = (GREY, "…")
    elif test[0]:
        first = (GREEN, t("ai_wiz_answers", n=test[1]))
    else:
        first = (RED, t("ai_wiz_no_answer", error=test[1]))
    here = server is not None and server.bridge_seen > 0
    if here:
        second = (GREEN, f"✔ {mcp_setup.EXTENSION_NAME} {server.last_bridge.partition('/')[2]}".rstrip())
    elif opened:
        second = (YELLOW, t("ai_wiz_opened"))
    else:
        second = (GREY, t("ai_wiz_open_hint"))
    if here:
        third = (GREEN, t("ai_wiz_connected", client=server.last_client or "Claude", time=clock(server.bridge_seen)))
    elif server is not None and server.last_seen > 0:
        third = (YELLOW, t("ai_wiz_direct", client=server.last_client or "?", time=clock(server.last_seen)))
    else:
        third = (GREY, t("ai_wiz_waiting"))
    return [first, second, third]


def open_window(app: Any, bg: str) -> tk.Toplevel:
    """``app``: the main window (settings, translations, server, clipboard)."""
    t, s = app.t, app.settings
    old = getattr(app, "_ai_wizard", None)
    if old is not None and old.winfo_exists():
        old.lift()
        old.focus_force()
        return old
    win = tk.Toplevel(app.root)
    app._ai_wizard = win
    win.title(t("ai_wiz_title"))
    win.configure(bg=bg)
    win.transient(app.root)
    frm = ttk.Frame(win, padding=16)
    frm.pack(fill="both", expand=True)
    width = 620

    def text(value: str = "", style: str = "TLabel", var: Optional[tk.StringVar] = None, pady: Any = (0, 6),
             parent: Any = None) -> None:
        kw: dict = {"textvariable": var} if var is not None else {"text": value}
        ttk.Label(parent or frm, style=style, wraplength=width, justify="left", **kw).pack(anchor="w", pady=pady)

    text(t("ai_wiz_intro"), pady=(0, 10))
    lamps: list[tuple[tk.Label, tk.StringVar]] = []

    def lamp_line(pady: Any) -> None:
        line = ttk.Frame(frm)
        line.pack(anchor="w", pady=pady)
        dot = tk.Label(line, text="●", fg=GREY, bg=bg, font=("Segoe UI", 16))
        dot.pack(side="left", anchor="n")
        var = tk.StringVar(value="…")
        ttk.Label(line, textvariable=var, wraplength=width - 30, justify="left").pack(side="left", padx=(8, 0))
        lamps.append((dot, var))

    state = {"test": None, "opened": False, "file": "", "cleaned": False}

    lamp_line((0, 4))
    lamp_line((0, 4))
    row = ttk.Frame(frm)
    row.pack(anchor="w", pady=(0, 4))
    by_hand = tk.StringVar(value="")

    def prepare() -> bool:
        try:
            state["file"] = str(mcp_setup.export_extension())
            app.ai_link_plugin(True)
        except (mcp_setup.SetupError, OSError, ValueError) as exc:
            by_hand.set(t("ai_wiz_failed", error=exc))
            return False
        by_hand.set(t("ai_wiz_by_hand", file=state["file"]))
        return True

    def hand_over() -> None:
        if prepare():
            app._open_path(mcp_setup.Path(state["file"]))
            state["opened"] = True
            app._append(t("ai_log_opened", file=state["file"]), component="remote")
            refresh()

    def show_file() -> None:
        if prepare():
            app._open_path(mcp_setup.Path(state["file"]).parent)

    ttk.Button(row, text="🧩 " + t("ai_wiz_open"), style="Accent.TButton", command=hand_over).pack(side="left")
    ttk.Button(row, text="📂 " + t("ai_wiz_folder"), command=show_file).pack(side="left", padx=(8, 0))
    text(var=by_hand, style="Muted.TLabel")
    lamp_line((0, 2))
    cleaned = tk.StringVar(value="")
    text(var=cleaned, style="Hint.TLabel")

    ask = ttk.Frame(frm)
    ask.pack(anchor="w", pady=(0, 10))
    ttk.Label(ask, text=t("ai_wiz_ask")).pack(side="left")
    ttk.Label(ask, text="„" + t("ai_wiz_question") + "“", style="Hint.TLabel").pack(side="left", padx=(6, 8))
    ttk.Button(ask, text="📋 " + t("ai_copy"), style="Compact.TButton",
               command=lambda: app._ai_copy(t("ai_wiz_question"))).pack(side="left")

    ttk.Separator(frm).pack(fill="x", pady=(0, 8))
    text(t("ai_wiz_plugin_title"))
    text(t("ai_wiz_plugin", repo=mcp_setup.MARKETPLACE, cmd=mcp_setup.PLUGIN_COMMAND), style="Muted.TLabel")

    def copy_for_plugin(value: str) -> None:
        prepare()
        app._ai_copy(value)

    plug = ttk.Frame(frm)
    plug.pack(anchor="w")
    ttk.Button(plug, text="📋 " + t("ai_wiz_copy_repo"), style="Compact.TButton",
               command=lambda: copy_for_plugin(mcp_setup.MARKETPLACE)).pack(side="left")
    ttk.Button(plug, text="📋 " + t("ai_wiz_copy_cmd"), style="Compact.TButton",
               command=lambda: copy_for_plugin(mcp_setup.PLUGIN_COMMAND)).pack(side="left", padx=(8, 0))
    ttk.Button(frm, text=t("coll_close"), command=win.destroy).pack(anchor="e", pady=(10, 0))

    def clock(stamp: float) -> str:
        return time.strftime("%H:%M:%S", time.localtime(stamp))

    def refresh() -> None:
        server = getattr(app, "_ai_server", None)
        for (dot, var), (colour, words) in zip(lamps, steps(t, state["test"], server, state["opened"], clock)):
            dot.configure(fg=colour)
            if var.get() != words:
                var.set(words)
        if server is not None and server.bridge_seen > 0 and not state["cleaned"]:
            state["cleaned"] = True
            try:
                if mcp_setup.remove_direct_entry():
                    cleaned.set("ℹ " + t("ai_wiz_cleaned"))
            except OSError:
                pass

    def tick() -> None:
        if win.winfo_exists():
            refresh()
            win.after(1000, tick)

    def tested(result: tuple[bool, str]) -> None:
        state["test"] = result
        if win.winfo_exists():
            refresh()

    def run_test() -> None:
        result = ai_server.self_test(int(s.ai_port), s.ai_key)
        app.events.put(("call", lambda: tested(result)))

    threading.Thread(target=run_test, name="ai-self-test", daemon=True).start()
    win.after(0, tick)
    return win
