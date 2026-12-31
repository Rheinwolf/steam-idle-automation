"""Puts the chosen fonts into the window (v3.6.1). Which fonts there are says :mod:`steam_idle.font_store`.

Only the chosen fonts are ever given to Qt. Each one Qt gets to know makes it look at every text of the window again, so a list
with 2,000 previews uses :class:`Previews`, which reads the files without telling anybody.
"""
from __future__ import annotations

import sys
import weakref
from collections import OrderedDict
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

from PySide6.QtCore import QPointF, QRect, Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QGlyphRun, QImage, QPainter, QPixmap, QRawFont, QTextLayout, QTextOption
from PySide6.QtWidgets import QApplication, QWidget
from qfluentwidgets import DisplayLabel, LargeTitleLabel, SubtitleLabel, TitleLabel, getFont, qconfig, setCustomStyleSheet

from .. import font_files as ff, font_store as fs

HEADS = (TitleLabel, SubtitleLabel, LargeTitleLabel, DisplayLabel)
USUAL = list(qconfig.fontFamilies.defaultValue)
CODE = ["Consolas", "Menlo", "monospace"]

_known: dict[str, str] = {}             # our name of a font -> how Qt calls it
_numbers: dict[str, list[int]] = {}     # … and Qt's numbers of its files
_mono: "weakref.WeakSet[QWidget]" = weakref.WeakSet()
_safe: "weakref.WeakSet[QWidget]" = weakref.WeakSet()
_digits: "weakref.WeakSet[QWidget]" = weakref.WeakSet()
_families: dict[str, list[str]] = {fs.TITLE: [], fs.LIST: [], fs.FIXED: list(CODE)}     # empty = like the text
_old_getters: dict[type, Callable] = {}
_drawn_before: set[str] = set()         # … and those Qt still knows from before
_drawn: dict[str, Any] = {}             # v3.6.6: the fonts of the shuffle, {} = everything as chosen (font_shuffle.load)


def there(family: str) -> bool:
    """Is it on this computer? ``QFontDatabase.hasFamily`` also says yes to names Linux only has a stand-in for."""
    return family in QFontDatabase.families()


def register(family: str, files: Iterable[Path]) -> str:
    """Tell Qt about a font. Returns its name there, "" when it cannot be read. "Inter" for example calls itself "Inter 18pt"."""
    if family in _known:
        return _known[family]
    name = ""
    for file in files:
        number = QFontDatabase.addApplicationFont(str(file))
        _numbers.setdefault(family, []).append(number)
        got = QFontDatabase.applicationFontFamilies(number) if number >= 0 else []
        name = name or (got[0] if got else "")
    if name:
        _known[family] = name
    return name


def forget(family: str) -> None:
    """Its files are about to be deleted."""
    _known.pop(family, None)
    for number in _numbers.pop(family, []):         # also of one that could not be read: a try leaves its numbers
        if number >= 0:
            QFontDatabase.removeApplicationFont(number)


def find(family: str, files: Iterable[str]) -> str:
    """The name Qt knows for a chosen font, "" when it is no longer there (a drive that is not plugged in)."""
    if not family:
        return ""
    # the settings keep the name without quotes and the like, the system has it with them
    return register(family, fs.files_of(family, files)) or next(
        (n for n in sorted(QFontDatabase.families()) if n == family or fs.clean_family(n) == family), "")


def behind(language: str) -> list[str]:
    """What stands behind a font and writes what it cannot."""
    return fs.chain("", language, set(QFontDatabase.families()).__contains__)


def fill_gaps(language: str) -> list[str]:
    """Give Qt our small fonts for scripts the system cannot write. Windows and macOS have them all, small Linux systems do not."""
    wanted = ff.needs(language) if sys.platform in ("win32", "darwin") else fs.FOR_SCRIPT
    added, have = [], set(QFontDatabase.families())
    for script in wanted:
        names = fs.FOR_SCRIPT.get(script, ())
        if names and not have.intersection(names):
            for name in names:
                if register(name, fs.files_of(name)):
                    added.append(name)
                    break
    return added


def shuffled(state: Optional[dict[str, Any]]) -> None:
    """The next :func:`apply` takes these fonts instead of the chosen ones; ``None`` = the chosen ones again."""
    _drawn.clear()
    _drawn.update(state or {})


def drawn() -> dict[str, str]:
    """Which part of the window is written in a font of the shuffle right now."""
    return dict(_drawn.get("now", {}))


def tidy(settings) -> None:
    """Qt forgets fonts that nothing asks for any more. Otherwise a shuffle would hold hundreds of them after a few days."""
    used = {getattr(settings, r) for r in fs.ROLES} | set(_drawn.get("now", {}).values())
    for family in _drawn_before - used:
        _drawn_before.discard(family)
        forget(family)


# scripts whose letters change shape or place: without rules for that in the font the words fall apart. First letter, last, their names there
_BUILT = ((0x900, 0x97F, b"dev2", b"deva"), (0x980, 0x9FF, b"bng2", b"beng"), (0xA00, 0xA7F, b"gur2", b"guru"), (0xA80, 0xAFF, b"gjr2", b"gujr"),
          (0xB80, 0xBFF, b"tml2", b"taml"), (0xC00, 0xC7F, b"tel2", b"telu"), (0xC80, 0xCFF, b"knd2", b"knda"), (0xD00, 0xD7F, b"mlm2", b"mlym"),
          (0xD80, 0xDFF, b"sinh"), (0x1000, 0x109F, b"mym2", b"mymr"), (0x1780, 0x17FF, b"khmr"))


def _rules(raw: QRawFont) -> set[bytes]:
    """The scripts for which the font has rules to join letters (the list at the head of its GSUB table)."""
    table = bytes(raw.fontTable("GSUB").data())
    at = int.from_bytes(table[4:6], "big")
    count = int.from_bytes(table[at:at + 2], "big") if at else 0
    return {table[at + 2 + 6 * i:at + 6 + 6 * i] for i in range(min(count, 500))}


def has_letters(font: "fs.Font", letters: str) -> bool:
    """Can it really write all of these? Asks the font itself, so nothing is guessed from its name or its label."""
    if font.files:
        raw = QRawFont(str(font.files[0]), 16)
    else:
        own = QFont(font.family)
        own.setStyleStrategy(QFont.StyleStrategy.NoFontMerging)
        raw = QRawFont.fromFont(own)
    if not raw.isValid() or not all(raw.supportsCharacter(ord(c)) for c in letters):
        return False
    built = [names for low, high, *names in _BUILT if any(low <= ord(c) <= high for c in letters)]
    return not built or all(_rules(raw) & set(names) for names in built)


def apply(settings, language: str, log: Callable[[str], None] = lambda _t: None) -> bool:
    """Everything from the settings. True = something is different from before."""
    app = QApplication.instance()
    if app is None:
        return False
    before = ([*qconfig.get(qconfig.fontFamilies)], {k: [*v] for k, v in _families.items()})
    fill_gaps(language)
    found = {}
    for role in fs.ROLES:
        family = getattr(settings, role)
        drawn = _drawn.get("now", {}).get(role, "")
        found[role] = find(drawn, _drawn.get("files", ()))
        if found[role]:
            _drawn_before.add(drawn)
            continue
        found[role] = find(family, settings.qt_font_files)
        if family and not found[role]:
            log(f"[fonts] {family} is not there right now, using the usual font")
    text = found[fs.TEXT]
    rest = behind(language)
    script = fs.FOR_SCRIPT.get(ff.needs(language)[0], ())       # else Linux may take one with serifs for Bengali and the figures in it
    base = [text, *rest] if text else list(USUAL) + [n for n in rest if n not in USUAL and (n in script or n in _known.values())]
    qconfig.set(qconfig.fontFamilies, base, save=False)
    for role in (fs.TITLE, fs.LIST):
        _families[role] = [found[role], *rest] if found[role] else []
    _families[fs.FIXED] = [found[fs.FIXED], *CODE, *rest] if found[fs.FIXED] else list(CODE)
    if not hasattr(app, "_sia_families"):
        app._sia_families = app.font().families()       # type: ignore[attr-defined]
    font = QFont(app.font())
    font.setFamilies([text, *rest] if text else app._sia_families)        # type: ignore[attr-defined]
    if font != app.font():
        app.setFont(font)
    _patch_heads()
    changed = before != ([*qconfig.get(qconfig.fontFamilies)], {k: [*v] for k, v in _families.items()})
    if changed:
        _repaint(app, before[0], before[1])
    return changed


def _patch_heads() -> None:
    """Headings ask for their own font, also those of windows that are opened later."""
    for cls in HEADS:
        if cls in _old_getters:
            continue
        old = _old_getters[cls] = cls.getFont

        def with_family(self, _old=old) -> QFont:
            font = _old(self)
            if _families[fs.TITLE]:
                font.setFamilies(_families[fs.TITLE])
            return font

        cls.getFont = with_family


def _repaint(app: QApplication, text_before: list[str], others_before: dict[str, list[str]]) -> None:
    """Widgets that are there already: those with a font of their own keep size and weight and get the new family."""
    text_now = qconfig.get(qconfig.fontFamilies)
    for w in app.allWidgets():
        try:
            if w in _safe:
                continue
            if w in _mono:
                mono(w)
                continue
            if w in _digits:
                digits(w)
                continue
            font = w.font()
            if isinstance(w, HEADS):
                wanted = _families[fs.TITLE] or text_now
                if font.families() not in (text_before, others_before[fs.TITLE]):
                    continue
            elif font.families() == text_before:
                wanted = text_now
            else:
                continue
            if font.families() != wanted:
                font.setFamilies(wanted)
                w.setFont(font)
        except RuntimeError:            # deleted on the Qt side
            continue


def safe(widget: QWidget) -> QWidget:
    """Always the usual font: for the way back when somebody has chosen, or drawn, one that cannot be read."""
    font = QFont()
    font.setFamilies(USUAL)
    font.setPixelSize(14)
    widget.setFont(font)
    _safe.add(widget)
    return widget


def mono(widget: QWidget) -> QWidget:
    """A box with fixed-width text. It follows when another font is chosen."""
    names = ",".join(n if n == "monospace" else f"'{n}'" for n in _families[fs.FIXED] if not set(n) & set("'\"\\{};"))
    qss = f"PlainTextEdit{{font-family:{names}}}"
    setCustomStyleSheet(widget, qss, qss)
    _mono.add(widget)
    return widget


def digits(widget: QWidget) -> QWidget:
    """Figures that must stand still while they count: the fixed font of the system, or the chosen one."""
    font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
    if _families[fs.FIXED] != CODE:
        font.setFamilies(_families[fs.FIXED])
    widget.setFont(font)
    _digits.add(widget)
    return widget


def mono_font(pixels: int) -> QFont:
    font = QFont()
    font.setFamilies(_families[fs.FIXED])
    font.setStyleHint(QFont.StyleHint.Monospace)
    font.setPixelSize(pixels)
    return font


def list_font(pixels: int) -> QFont:
    font = getFont(pixels)
    if _families[fs.LIST]:
        font.setFamilies(_families[fs.LIST])
    return font


_SYSTEMS = {
    "Latin": ("basic", "latin", "latin_ext"), "Vietnamese": ("vietnamese",), "Greek": ("greek",), "Cyrillic": ("cyrillic", "cyrillic_ext"),
    "Arabic": ("arabic",), "Hebrew": ("hebrew",), "Devanagari": ("devanagari",), "Bengali": ("bengali",), "Gurmukhi": ("gurmukhi",),
    "Gujarati": ("gujarati",), "Tamil": ("tamil",), "Telugu": ("telugu",), "Kannada": ("kannada",), "Malayalam": ("malayalam",),
    "Sinhala": ("sinhala",), "Thai": ("thai",), "Lao": ("lao",), "Khmer": ("khmer",), "Myanmar": ("myanmar",), "Georgian": ("georgian",),
    "Armenian": ("armenian",), "Japanese": ("japanese",), "Korean": ("korean",), "SimplifiedChinese": ("chinese_s",),
    "TraditionalChinese": ("chinese_t",)}


def installed() -> dict[str, tuple[str, ...]]:
    """The fonts of the system with their scripts, without those this program told Qt about."""
    ours, out = set(_known.values()), {}
    for family in QFontDatabase.families():
        if family in ours or family.startswith((".", "@")) or QFontDatabase.isPrivateFamily(family):
            continue
        systems = [s.name for s in QFontDatabase.writingSystems(family)]
        out[family] = tuple(x for name in systems for x in _SYSTEMS.get(name, ()))
    return out


class Previews:
    """How the fonts look, for the lines of the list. Those of the catalogue lie there as pictures, the others are read when they come
    into view and forgotten when there are too many. Qt's own list of fonts never hears of them."""
    KEEP = 300

    def __init__(self) -> None:
        self._have: OrderedDict[tuple, Any] = OrderedDict()
        self.sample = ""                # v3.6.6: this text instead of the names, where the font is here and can write it

    def _of(self, key: tuple, make: Callable[[], Any]) -> Any:
        if key in self._have:
            self._have.move_to_end(key)
        else:
            self._have[key] = make()
            if len(self._have) > self.KEEP:
                self._have.popitem(last=False)
        return self._have[key]

    def _page(self, number: int) -> QImage:
        image = QImage(str(fs.shipped() / fs.PREVIEWS / f"{number:02}.png"))
        return image.convertToFormat(QImage.Format.Format_Grayscale8) if not image.isNull() else image

    def picture(self, number: int, colour: QColor) -> Optional[QPixmap]:
        """The name of this family of the catalogue, written in itself, in the colour of the text."""
        def make() -> Optional[QPixmap]:
            page = self._of(("page", number // fs.PREVIEW_ROWS), lambda: self._page(number // fs.PREVIEW_ROWS))
            width, height = fs.PREVIEW_SIZE
            row = page.copy(0, number % fs.PREVIEW_ROWS * height, width, height)
            if row.isNull():
                return None
            out = QImage(width, height, QImage.Format.Format_ARGB32_Premultiplied)
            out.fill(colour)
            row.reinterpretAsFormat(QImage.Format.Format_Alpha8)
            painter = QPainter(out)
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
            painter.drawImage(0, 0, row)
            painter.end()
            return QPixmap.fromImage(out)

        return self._of((number, colour.rgb()), make) if number >= 0 else None

    def _raw(self, file: Path, pixels: int) -> Optional[QRawFont]:
        raw = QRawFont(str(file), pixels)
        return raw if raw.isValid() else None

    def _line(self, font: fs.Font, pixels: int, width: int) -> Optional[QTextLayout]:
        """The test text in this font. A text layout joins Arabic letters and builds Indic ones, single glyphs would not."""
        if not has_letters(font, "".join(c for c in dict.fromkeys(self.sample) if not c.isspace())):
            return None
        layout = QTextLayout(self.sample)
        if font.files:
            raw = self._raw(font.files[0], pixels)
            if raw is None:
                return None
            layout.setRawFont(raw)
        else:
            own = QFont(font.family)
            own.setPixelSize(pixels)
            layout.setFont(own)
        option = QTextOption()
        option.setWrapMode(QTextOption.WrapMode.NoWrap)
        layout.setTextOption(option)
        layout.beginLayout()
        line = layout.createLine()
        if line.isValid():
            line.setLineWidth(width)
        layout.endLayout()
        return layout

    def paint(self, painter: QPainter, rect: QRect, font: fs.Font, colour: QColor) -> None:
        if self.sample and font.here:
            pixels = max(10, round(rect.height() * 0.62))
            layout = self._of((font.key, self.sample, pixels, rect.width()), lambda: self._line(font, pixels, rect.width()))
            if layout is not None:
                box = layout.boundingRect()
                painter.save()
                painter.setClipRect(rect)
                painter.setPen(colour)
                layout.draw(painter, QPointF(rect.left(), rect.center().y() + 1 - box.height() / 2))
                painter.restore()
                return
        picture = self.picture(font.number, colour)
        if picture is not None:
            height = min(rect.height(), fs.PREVIEW_SIZE[1])
            width = fs.PREVIEW_SIZE[0] * height // fs.PREVIEW_SIZE[1]
            painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
            painter.drawPixmap(QRect(rect.left(), rect.center().y() - height // 2 + 1, width, height), picture)
            return
        pixels = max(10, round(rect.height() * 0.68))
        text = font.family if not font.scripts or "basic" in font.scripts else ff.sample(font.scripts, "", font.family)
        painter.setPen(colour)
        if not font.files:
            own = QFont(font.family)
            own.setPixelSize(pixels)
            painter.setFont(own)
            painter.drawText(rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, text)
            return
        raw = self._of((str(font.files[0]), pixels), lambda: self._raw(font.files[0], pixels))
        if raw is None:
            return
        numbers = raw.glyphIndexesForString(text)
        steps = raw.advancesForGlyphIndexes(numbers)
        x, points = 0.0, []
        for step in steps:
            points.append(QPointF(x, 0))
            x += step.x()
        run = QGlyphRun()
        run.setRawFont(raw)
        run.setGlyphIndexes(numbers)
        run.setPositions(points)
        painter.drawGlyphRun(QPointF(rect.left(), rect.center().y() + 1 + (raw.ascent() - raw.descent()) / 2), run)
