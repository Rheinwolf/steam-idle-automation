"""What the setup assistant leaves for afterwards (v5.2.9): one point after the other, as a small message.

Moving the caches and loading the pictures of the whole store need their own questions, so they wait in the setting
``setup_todo`` until the assistant is closed. "Open" leads to the place in the settings that exists for it and starts
there; closing the message drops what is left. Nothing here moves or loads anything without the question of that place.
"""
from __future__ import annotations

from typing import Any, Optional

from PySide6.QtCore import Qt, QTimer
from qfluentwidgets import InfoBar, InfoBarPosition, PrimaryPushButton

from .. import folder_move, setup_guide as sg
from .common import mnemonic_safe

PLACES = {sg.MOVE_CACHE: "folders", sg.STORE_PICTURES: "cache"}     # where each point is at home in the settings


class SetupRest:
    def __init__(self, win) -> None:
        self.win = win
        self.bar: Optional[InfoBar] = None

    def put_away(self) -> None:
        bar, self.bar = self.bar, None
        if bar is not None:
            bar.close()

    def show(self) -> None:
        """The first point that is left, if there is one."""
        self.put_away()
        win = self.win
        todo = sg.clean_todo(win.settings.setup_todo)
        if not todo or getattr(win, "guide", None) is not None:
            return
        t, name = win.t, todo[0]
        title = t("sg_rest") + (f" (1/{len(todo)})" if len(todo) > 1 else "")
        bar = self.bar = InfoBar.info(title, t("sg_todo_" + name), orient=Qt.Orientation.Horizontal, isClosable=True,
                                      duration=-1, position=InfoBarPosition.BOTTOM, parent=win)
        button = PrimaryPushButton(mnemonic_safe(t("sg_open")), bar)
        button.clicked.connect(lambda _c=False: self.open(name))
        bar.addWidget(button)
        bar.closedSignal.connect(lambda: self._dropped(bar))

    def _dropped(self, bar: InfoBar) -> None:
        if bar is self.bar:             # closed by the user, not by us
            self.bar = None
            self._save([])

    def _save(self, todo: list[str]) -> None:
        self.win.set_option("setup_todo", todo)
        if sg.MOVE_CACHE not in todo:
            self.win.set_option("setup_folder", "")

    def open(self, name: str) -> None:
        win = self.win
        self.put_away()
        folder = win.settings.setup_folder
        self._save([x for x in sg.clean_todo(win.settings.setup_todo) if x != name])
        win.open_settings(PLACES[name])
        QTimer.singleShot(250, lambda: self._begin(name, folder))   # the page is on the screen first

    def _begin(self, name: str, folder: str) -> None:
        from .part_folders import FoldersPart
        from .part_store_pictures import StorePicturesPart
        self.win.settings_page.group_page(PLACES[name]).finish()
        part: Any = self.win.settings_page.group_page(PLACES[name]).findChild(
            FoldersPart if name == sg.MOVE_CACHE else StorePicturesPart)
        if name == sg.STORE_PICTURES:
            part._measure()
        else:
            if folder:
                part.desk.target(folder_move.CACHE, folder)
            else:
                part.desk.standard(folder_move.CACHE)
            part.confirm()
        QTimer.singleShot(150, self.show)       # the next point, once this one has been answered
