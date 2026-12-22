"""Gives a page of the Qt window an exact size, whatever screen the tests run on.

Windows makes no window larger than its screen, and the screen of GitHub's Windows computers is small.
A widget inside the window has no such limit."""


def on_a_box(win, page, width: int, height: int):
    from PySide6.QtWidgets import QVBoxLayout, QWidget
    box = QWidget(win)
    layout = QVBoxLayout(box)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(page)
    box.resize(width, height)
    box.show()
    page.show()
    box.raise_()
    return box
