"""What the icon next to the clock tells: one card per mode, a tooltip line and the place of the overview.

Plain data without any window code, shared by the classic and the new interface.
"""
from __future__ import annotations

from typing import Callable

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
