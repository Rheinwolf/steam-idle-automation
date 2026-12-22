"""Rows of buttons that go on in a second line when they do not fit side by side.

Tk's packer cuts off whatever is too wide. Long languages (French, Russian) or a
small window then showed half a button. ``wrap(frame)`` keeps every button whole:
like words in a sentence, the ones that no longer fit move to the next line.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk


def _pads(value) -> tuple[int, int]:
    pair = list(value) if isinstance(value, (tuple, list)) else [value, value]
    return tuple(int(float(str(v or 0))) for v in (pair + pair)[:2])  # type: ignore[return-value]


def plan(widths: list[int], avail: int) -> list[int]:
    """The line of every piece, when each line holds at most ``avail`` pixels."""
    lines, line, x = [], 0, 0
    for width in widths:
        if x and x + width > avail:
            line, x = line + 1, 0
        lines.append(line)
        x += width
    return lines


def groups(items: list) -> list[list]:
    """Pieces that stay together: a label and the field it names ("Search: [____]")."""
    out: list[list] = []
    for item in items:
        widget, right, _pad = item
        last = out[-1][-1] if out else None
        together = last is not None and last[1] == right and (
            # from the left: label, field – from the right end: field, label
            isinstance(widget, ttk.Label) and not isinstance(last[0], ttk.Label) if right
            else isinstance(last[0], ttk.Label) and not isinstance(widget, ttk.Label))
        if together:
            out[-1].append(item)
        else:
            out.append([item])
    return out


def wrap(frame: ttk.Frame, gap: int = 4) -> None:
    """Call once, after the last child was packed (``side="left"`` or ``"right"``)."""
    items = []
    for child in frame.pack_slaves():
        info = child.pack_info()
        items.append((child, info.get("side") == "right", _pads(info.get("padx", 0))))
    items.sort(key=lambda item: item[1])    # those at the right end come last
    lines: list[ttk.Frame] = []
    seen: list = [None]
    waiting = [False]

    def layout() -> None:
        waiting[0] = False
        try:
            avail = frame.winfo_width()
            widths = [w.winfo_reqwidth() + sum(pad) for w, _right, pad in items]
            if avail < 50 or seen[0] == (avail, widths):
                return
            seen[0] = (avail, widths)
            blocks = groups(items)
            sizes = iter(widths)
            where = [no for no, block in zip(plan([sum(next(sizes) for _ in b) for b in blocks], avail), blocks)
                     for _ in block]
            while len(lines) <= max(where, default=0):
                lines.append(ttk.Frame(frame))
            for child, _right, _pad in items:
                child.pack_forget()
            for i, line in enumerate(lines):
                line.pack_forget()
                if i <= max(where, default=0):
                    line.pack(side="top", fill="x", pady=(gap if i else 0, 0))
            first: set[int] = set()
            for (child, right, pad), no in zip(items, where):
                # no gap at the start of a further line, so that the lines are flush
                left = 0 if no and no not in first and not right else pad[0]
                first.add(no)
                child.pack(in_=lines[no], side="right" if right else "left", padx=(left, pad[1]))
                child.lift()
        except tk.TclError:     # the window is being closed
            pass

    def soon(_event=None) -> None:
        # Not from inside Tk's own geometry pass: repacking there can crash Tk.
        if not waiting[0]:
            waiting[0] = True
            frame.after_idle(layout)

    frame.bind("<Configure>", soon, add="+")
    for child, _right, _pad in items:
        child.bind("<Configure>", soon, add="+")
