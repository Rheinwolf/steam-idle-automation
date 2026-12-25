"""One entry for this program in the taskbar settings of Windows, and it stays switched on (v5.0.8).

Windows 11 keeps a card index of every icon that was ever next to the clock (``NotifyIconSettings``): one card
per program *path* and icon number, with a tick "always show". The updater renames a program file that is still
running to ``….exe.sia-old7``; the window of v4.3 to v4.6 put its icon back every few seconds and so got a card
under each of those names, none of them ticked. Nobody ever threw the cards away.

This module only touches cards of the program folder it runs from: it removes the ones of renamed files and of
the old window's icon, and it writes the tick back if the user had set it and Windows lost it. "Lost" means the
tick is *missing*. A tick the user took away is stored as 0 and stays that way.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from typing import Any, Iterable, Optional

from .debug_log import dlog_info, dlog_warn

KEY = r"Control Panel\NotifyIconSettings"
TICK = "IsPromoted"
OLD_NAME = re.compile(r"\.sia-old\d*$", re.IGNORECASE)
KNOWN_FOLDER = re.compile(r"^\{[0-9A-F-]{36}\}(?=\\)", re.IGNORECASE)   # Windows writes "Program Files" as a number
OLD_WINDOW = 1      # number of the icon of the window until v4.6.9; the one of today has 0


@dataclass(frozen=True)
class Card:
    key: str
    path: str
    uid: Optional[int]
    tick: Optional[int]     # None: never set, or lost


def same_file(path: str, exe: str) -> bool:
    """``path`` as Windows writes it on a card: whole, or the known folder as a number and the rest."""
    short = KNOWN_FOLDER.sub("", path)
    if short != path:
        return len(short) > 1 and exe.casefold().endswith(short.casefold())
    return path.casefold() == exe.casefold()


def sort_out(cards: Iterable[Card], exe: str) -> tuple[list[Card], list[Card]]:
    """(the program's own cards, those to throw away). Cards of other programs are in neither list."""
    own, old = [], []
    for card in cards:
        if same_file(card.path, exe):
            (old if card.uid == OLD_WINDOW else own).append(card)
        elif OLD_NAME.search(card.path) and same_file(OLD_NAME.sub("", card.path), exe):
            old.append(card)
    return own, old


def wanted(own: Iterable[Card], old: Iterable[Card], remembered: bool) -> bool:
    """Does the user want to see the icon all the time? What the program's own card says counts most."""
    ticks = [c.tick for c in own if c.tick is not None]
    if ticks:
        return any(ticks)
    return remembered or any(c.tick for c in old)


class Registry:  # pragma: no cover - Windows only, see tests/test_tray_places.py
    def cards(self) -> list[Card]:
        import winreg
        out: list[Card] = []
        try:
            root = winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY)
        except OSError:
            return out          # Windows 10 has no such index
        with root:
            for i in range(winreg.QueryInfoKey(root)[0]):
                try:
                    name = winreg.EnumKey(root, i)
                    with winreg.OpenKey(root, name) as key:
                        out.append(Card(name, str(self._value(key, "ExecutablePath") or ""), self._value(key, "UID"),
                                        self._value(key, TICK)))
                except OSError:
                    continue
        return out

    @staticmethod
    def _value(key: Any, name: str) -> Any:
        import winreg
        try:
            return winreg.QueryValueEx(key, name)[0]
        except OSError:
            return None

    def remove(self, card: Card) -> None:
        import winreg
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, KEY + "\\" + card.key)

    def set_tick(self, card: Card) -> None:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, KEY + "\\" + card.key, 0, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, TICK, 0, winreg.REG_DWORD, 1)


def tidy(remembered: bool, keep: bool = True, exe: str = "", registry: Any = None) -> tuple[Optional[bool], bool]:
    """Remove old cards, put a lost tick back.

    ``remembered``: the tick was set last time. ``keep``: the setting ``tray_keep_shown``.
    Returns (is the icon to be shown all the time; ``None``: Windows has no card of it yet, was a tick put back).
    """
    if registry is None:
        if sys.platform != "win32" or not getattr(sys, "frozen", False):
            return None, False      # from the source code the path is Python's, which other programs share
        registry = Registry()
    exe = exe or sys.executable
    try:
        own, old = sort_out(registry.cards(), exe)
    except OSError as exc:
        dlog_warn("tray", f"taskbar entries not readable: {exc}")
        return None, False
    want, ticked = wanted(own, old, remembered), False
    if keep and want:
        for card in own:
            if card.tick is None:
                try:
                    registry.set_tick(card)
                    ticked = True
                except OSError as exc:
                    dlog_warn("tray", f"could not switch the taskbar entry on: {exc}")
    if not own and any(c.tick for c in old):
        return True, False          # the only card with the tick: remember it first, thrown away next time
    removed = 0
    for card in old:
        try:
            registry.remove(card)
            removed += 1
        except OSError as exc:
            dlog_warn("tray", f"old taskbar entry not removed: {exc}")
    if removed or ticked:
        dlog_info("tray", f"taskbar entries: {removed} old ones removed" + (", switched on again" if ticked else ""))
    return (want if own else None), ticked
