"""What the setup assistant leaves to the main window (v4.7.9): one point after the other, as a small message.

The assistant (:mod:`welcome_window`) runs before this window or beside it, so everything that needs the running
program waits in the setting ``setup_todo``: the QR code for the phone, moving pictures, connecting an AI.
"Open" leads to the place in the settings that already exists for it and starts there; closing the message drops
what is left. Nothing here moves, loads or connects anything without the question that place asks anyway.
"""
from __future__ import annotations

from typing import Any, Mapping, Optional

from PySide6.QtCore import Qt, QTimer
from qfluentwidgets import InfoBar, InfoBarPosition, PrimaryPushButton

from .. import autostart, folder_move, setup_guide as sg
from ..i18n import Translator
from .common import tell

# where each point is at home in the settings
PLACES = {sg.MOVE_CACHE: "folders", sg.STORE_PICTURES: "cache", sg.PHONE_CODE: "remote", sg.PHONE_ROAD: "remote",
          sg.CONNECT_AI: "ai"}


class SetupRest:
    def __init__(self, win) -> None:
        self.win = win
        self.bar: Optional[InfoBar] = None

    def _put_away(self) -> None:
        bar, self.bar = self.bar, None
        if bar is not None:
            bar.close()

    def show(self) -> None:
        """The first point that is left, if there is one."""
        self._put_away()
        todo = sg.clean_todo(self.win.settings.setup_todo)
        if not todo:
            return
        t, name = self.win.t, todo[0]
        title = t("sg_rest") + (f" (1/{len(todo)})" if len(todo) > 1 else "")
        bar = self.bar = InfoBar.info(title, t("sg_todo_" + name), orient=Qt.Orientation.Horizontal, isClosable=True,
                                      duration=-1, position=InfoBarPosition.BOTTOM, parent=self.win)
        button = PrimaryPushButton(t("sg_open"), bar)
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
        self._put_away()
        folder = win.settings.setup_folder
        self._save([x for x in sg.clean_todo(win.settings.setup_todo) if x != name])
        win.open_settings(PLACES[name])
        # the page is on the screen first, then its question comes
        QTimer.singleShot(250, lambda: self._begin(name, folder))
        QTimer.singleShot(400, self.show)

    def _begin(self, name: str, folder: str) -> None:
        from .part_ai import Ai
        from .part_folders import FoldersPart
        from .part_store_pictures import StorePicturesPart
        page = self.win.settings_page.group_page(PLACES[name])
        kind = {sg.MOVE_CACHE: FoldersPart, sg.STORE_PICTURES: StorePicturesPart, sg.CONNECT_AI: Ai}.get(name)
        part: Any = page.findChild(kind) if kind else None
        if part is None:
            return                      # the phone: QR code and mailbox stand on the page itself
        if name == sg.CONNECT_AI:
            part._connect()
        elif name == sg.STORE_PICTURES:
            part._measure()
        elif folder:
            part.desk.target(folder_move.CACHE, folder)
            part.confirm()
        else:
            part.desk.standard(folder_move.CACHE)
            part.confirm()

    # -- the assistant once more, from the settings ------------------------------------------------
    def take(self, chosen: Mapping[str, Any]) -> None:
        """Changes the assistant has said (:func:`welcome.again`), each one checked like a line of the settings file."""
        win = self.win
        chosen = sg.trusted(chosen)
        if chosen.get("autostart") is not None:
            try:
                autostart.set_enabled(chosen["autostart"])
            except OSError as exc:
                del chosen["autostart"]
                tell(win, win.t("autostart_failed", error=str(exc)), error=True)
        old = win.settings.language
        for key, value in chosen.items():
            if key == "cache_dir":
                continue
            win.set_option(key, value)
        if "cache_dir" in chosen:       # the running program has its caches open: moving them is the way
            win.set_option("setup_folder", chosen["cache_dir"])
            win.set_option("setup_todo", sg.clean_todo([sg.MOVE_CACHE, *win.settings.setup_todo]))
        if "language" in chosen and Translator(chosen["language"]).language != Translator(old).language:
            tell(win, Translator(chosen["language"])("language_restart"))
        win.settings_page.sync()
        self.show()
