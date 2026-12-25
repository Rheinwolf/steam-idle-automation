"""Finished style sheets are kept instead of made again for every single widget (v4.9.5).

QFluentWidgets opens the same few files and works out the same nine shades of the accent colour each time it
styles a label or a button, about 2,000 times for all pages. The files never change while the program runs, and the
text only depends on the theme, the accent colour and the font.
"""
from __future__ import annotations

from qfluentwidgets.common import style_sheet
from qfluentwidgets.common.config import qconfig

KEEP = 600      # finished texts; more than all pages need in two themes

_files: dict = {}
_done: dict = {}
_read, _render = style_sheet.getStyleSheetFromFile, style_sheet.renderQss


def read(file) -> str:
    if not isinstance(file, str):
        return _read(file)
    if file not in _files:
        _files[file] = _read(file)
    return _files[file]


def render(qss: str) -> str:
    if not qss.strip():
        return qss
    key = (qss, qconfig.theme, qconfig.get(qconfig.themeColor).rgba(), tuple(qconfig.get(qconfig.fontFamilies)))
    text = _done.get(key)
    if text is None:
        if len(_done) >= KEEP:
            _done.clear()
        text = _done[key] = _render(qss)
    return text


def install() -> None:
    style_sheet.getStyleSheetFromFile, style_sheet.renderQss = read, render
