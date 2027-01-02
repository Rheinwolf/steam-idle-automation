"""The living knot: 32 wires, and on them a glowing point for everything that runs.

Orange points are games that collect hours, blue ones are games whose achievements are being unlocked, and one green
point is on its way while free packages are added. A new achievement or package sends a ring of its colour once
around the whole knot. While anything runs the wires themselves creep along the knot, and the knot sways like a coin
that will not fall over.

Both were rendered beforehand (``assets/knot/turn.zip``): ``FRAMES`` positions, each of them as cold steel, as
steel with embers inside and as red-hot wire, and for every ``KEY``-th position the places of the wires. A point only
uncovers the hot picture around itself, so the light really sits on the wires, and it fades behind another strand.

Cheap on purpose, because up to 32 games run next to it: Qt's software painter only, few pictures a second, and no
timer at all while nothing runs, nothing can be seen, a list scrolls or another window is in front. The positions
are unpacked one by one while the knot sways for the first time, and given back when it is hidden.
"""
from __future__ import annotations

import io
import math
import sys
import time
import zipfile
from array import array
from pathlib import Path
from typing import Callable, Iterator, Optional

from PySide6.QtCore import QPointF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap, QRadialGradient, qRgb
from PySide6.QtWidgets import QSizePolicy, QWidget

WIRES = 32
MODES = ("alive", "still", "off")
PLAY, ACHIEVEMENT, PACKAGE = range(3)       # what a light stands for
COLOURS = ((255, 122, 34), (52, 150, 255), (52, 226, 110))
FPS = 20
FRAMES, KEY, STEPS = 96, 4, 90      # positions of the knot, every how many of them has places, places on one wire
FLOW = 24               # while the knot sways once, every wire creeps to the place of the one that many wires ahead
SWAY_S = 12.0           # the knot, once around
LAP_S = 20.0            # one point, once around the knot
RING_S, RING_GAP_S, RINGS = 2.6, 0.7, 4     # a ring, the next one behind it, and how many may wait
FADE_S = 1.2            # a game starts or ends: its point comes and goes that slowly
TAIL = ((0.0, 1.0), (0.011, 0.62), (0.022, 0.34), (0.034, 0.16))      # (part of a lap behind the head, brightness)
CORE = 0.030            # size of the point itself
SPOT = 0.085            # size of the light of one point, as a part of the picture
CLICKS, CLICKS_S = 4, 2.5
ANGRY_S = 1.8
REST_MS = 400           # how often a resting knot looks whether it may go on
_FORMAT = QImage.Format.Format_ARGB32_Premultiplied
_Mode = QPainter.CompositionMode


def folder() -> Path:
    base = getattr(sys, "_MEIPASS", None)
    return (Path(base) if base else Path(__file__).resolve().parents[3]) / "assets" / "knot"


def start(wire: int) -> float:
    """Where the point of a wire begins, in laps along the one long thread. Any number of points is spread evenly."""
    return (wire * 13) % WIRES + (wire * 0.6180339887) % 1.0


def ramp(colour: tuple[int, int, int]) -> list[int]:
    """256 steps from black over the colour to nearly white: what a wire of that colour looks like at each brightness."""
    out = []
    for i in range(256):
        v = i / 255
        white = max(0.0, v - 0.62) * 1.25
        out.append(qRgb(*(min(255, round(c * min(1.0, v * 1.15) + (255 - c) * white)) for c in colour)))
    return out


class Art:
    """The rendered positions, straight from the file. Nothing is kept here but the packed file and the places."""
    _one: Optional["Art"] = None

    @classmethod
    def get(cls) -> "Art":
        if cls._one is None:
            cls._one = cls()
        return cls._one

    def __init__(self) -> None:
        self.zip = zipfile.ZipFile(io.BytesIO((folder() / "turn.zip").read_bytes()))
        self.xy = array("H")
        self.xy.frombytes(self.zip.read("places.xy"))
        if sys.byteorder == "big":
            self.xy.byteswap()
        self.seen = self.zip.read("places.seen")

    def picture(self, kind: str, frame: int, px: int) -> QImage:
        image = QImage.fromData(self.zip.read(f"{kind}{frame:02d}.webp"))
        return image.convertToFormat(_FORMAT).scaled(px, px, Qt.AspectRatioMode.IgnoreAspectRatio,
                                                     Qt.TransformationMode.SmoothTransformation)

    def place(self, frame: float, lap: float) -> tuple[float, float, float]:
        """(x, y, how well it is seen) of a point that has gone ``lap`` laps along the thread, all from 0 to 1."""
        wire, part = divmod(lap, 1.0)
        at = (int(wire) % WIRES) * STEPS + part * STEPS
        k, key = int(at), frame / KEY
        f, k2 = at - k, (k + 1) % (WIRES * STEPS)
        a = int(key)
        g, keys = key - a, FRAMES // KEY
        x = y = seen = 0.0
        for pos, share in ((a, 1 - g), (a + 1, g)):
            ahead = pos // keys * FLOW * STEPS          # the next round: same picture, other wires
            for step, part in ((k, share * (1 - f)), (k2, share * f)):
                i = (pos % keys * WIRES * STEPS) + (step + ahead) % (WIRES * STEPS)
                x += self.xy[2 * i] * part
                y += self.xy[2 * i + 1] * part
                seen += self.seen[i] * part
        return x / 65535, y / 65535, seen / 255


class Knot(QWidget):
    """``set_work`` says what runs, ``ring`` celebrates. Four quick clicks: see ``annoyed``."""
    annoyed = Signal()

    def __init__(self, parent: QWidget, side: int = 112, may_move: Callable[[], bool] = lambda: True) -> None:
        super().__init__(parent)
        self._may_move = may_move
        self.mode = MODES[0]
        self.play = self.achievements = 0
        self.packages = False
        self.level = [[0.0] * (WIRES + 1) for _ in COLOURS]
        self.laps = self.sway = self.pace = 0.0
        self.rings: list[list[float]] = []      # [what, how far it is]; below 0 it still waits
        self._then = time.monotonic()
        self._clicks: list[float] = []
        self._angry_until = 0.0
        self._px = 0
        self._bodies: dict[int, tuple[tuple[int, int], QPixmap]] = {}
        self._hot: dict[int, QImage] = {}
        self._tables = [ramp(c) for c in COLOURS]
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.set_side(side)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._tick)

    def set_side(self, side: int) -> None:
        self.setFixedSize(QSize(side, side))

    def set_mode(self, mode: str) -> None:
        self.mode = mode if mode in MODES else MODES[0]
        self.setVisible(self.mode != "off")
        self._wake()

    @property
    def count(self) -> int:
        """How many wires are taken by games."""
        return self.play + self.achievements

    def set_work(self, play: int, achievements: int = 0, packages: Optional[bool] = None) -> None:
        """Games that collect hours, games that unlock, and whether free packages are being added (None: as before)."""
        play = max(0, min(WIRES, play))
        now = (play, max(0, min(WIRES - play, achievements)), self.packages if packages is None else packages)
        if now != (self.play, self.achievements, self.packages):
            self.play, self.achievements, self.packages = now
            self._wake()

    def ring(self, what: int, times: int = 1) -> None:
        """Something new is there: a ring of light runs once around."""
        if self.mode != "alive" or not self.isVisible():
            return
        for _ in range(min(times, RINGS - len(self.rings))):
            last = min((at for _w, at in self.rings), default=RING_GAP_S / RING_S)
            self.rings.append([what, min(0.0, last - RING_GAP_S / RING_S)])
        self._wake()

    def _goal(self, what: int, wire: int) -> float:
        if what == PACKAGE:
            return float(self.packages and wire == WIRES)
        return float(wire < self.play if what == PLAY else self.play <= wire < self.count)

    # -- time -------------------------------------------------------------------
    def _wake(self) -> None:
        self._then = time.monotonic()
        if self.mode == "still":
            self.level = [[self._goal(what, i) for i in range(WIRES + 1)] for what in range(len(COLOURS))]
            self.rings.clear()
        if self.isVisible():
            self.timer.start(1000 // FPS)
            self.update()

    def _tick(self) -> None:
        now = time.monotonic()
        step, self._then = min(now - self._then, 0.2), now
        angry = now < self._angry_until
        if not angry and not self._may_move():
            if self.timer.interval() != REST_MS:
                self.timer.setInterval(REST_MS)
            return
        if self.timer.interval() == REST_MS:
            self.timer.setInterval(1000 // FPS)
        fading = False
        for what, levels in enumerate(self.level):
            for i, old in enumerate(levels):
                goal = self._goal(what, i)
                if old != goal:
                    fading = True
                    levels[i] = min(goal, old + step / FADE_S) if goal > old else max(goal, old - step / FADE_S)
        busy = self.mode == "alive" and (self.count > 0 or self.packages or bool(self.rings))
        if self.mode == "alive":
            self.pace = min(1.0, self.pace + step / FADE_S) if busy else max(0.0, self.pace - step / FADE_S)
            self.laps += step / LAP_S
            self.sway += self.pace * step / SWAY_S
            if self.sway >= 1.0:        # the picture starts again; the points stay on their wires
                self.sway -= 1.0
                self.laps += FLOW
            for ring in self.rings:
                ring[1] += step / RING_S
            self.rings = [ring for ring in self.rings if ring[1] < 1.0]
        else:
            self.pace = 0.0
        if not (angry or fading or busy or self.pace):
            self.timer.stop()           # cold or standing still: costs nothing
        self.update()

    def showEvent(self, e) -> None:  # noqa: N802
        super().showEvent(e)
        self._wake()

    def hideEvent(self, e) -> None:  # noqa: N802
        super().hideEvent(e)
        self.timer.stop()
        self.rings.clear()
        self._forget()

    def _forget(self) -> None:
        self._bodies.clear()
        self._hot.clear()

    # -- 400 --------------------------------------------------------------------
    def mousePressEvent(self, e) -> None:  # noqa: N802
        if e.button() != Qt.MouseButton.LeftButton:
            return super().mousePressEvent(e)
        now = time.monotonic()
        self._clicks = [c for c in self._clicks if now - c < CLICKS_S] + [now]
        if len(self._clicks) >= CLICKS:
            self._clicks.clear()
            self._angry_until = now + ANGRY_S
            self._wake()
            self.annoyed.emit()

    mouseDoubleClickEvent = mousePressEvent     # every second quick click arrives as this one

    # -- picture ----------------------------------------------------------------
    def _make(self, px: int) -> None:
        if self._px == px:
            return
        self._px = px
        self._forget()

        def blob(size: int, stops) -> QPixmap:
            pix = QPixmap(size, size)
            pix.fill(Qt.GlobalColor.transparent)
            shade = QRadialGradient(size / 2, size / 2, size / 2)
            for at, colour in stops:
                shade.setColorAt(at, colour)
            p = QPainter(pix)
            p.fillRect(pix.rect(), shade)
            p.end()
            return pix
        self.spot = blob(max(6, math.ceil(px * SPOT * 2)),
                         [(at, QColor(0, 0, 0, alpha)) for at, alpha in ((0, 255), (0.22, 235), (0.45, 95), (0.75, 22), (1, 0))])
        self.cores = []         # the point itself: nearly white in the middle
        for c in COLOURS:
            pale = [round(v + (255 - v) * 0.66) for v in c]
            self.cores.append(blob(max(4, math.ceil(px * CORE * 2)),
                                   ((0, QColor(*pale, 255)), (0.3, QColor(*c, 190)), (0.6, QColor(*c, 60)), (1, QColor(*c, 0)))))
        self.light = QPixmap(px, px)

    def _lights(self, what: int) -> Iterator[tuple[float, float, float, bool]]:
        """(x, y, brightness, is it the head) of everything that glows in one colour now, in pixels."""
        place, frame, px = Art.get().place, self.sway * FRAMES, self._px
        for i, level in enumerate(self.level[what]):
            if level > 0.0:
                at = start(i) + self.laps
                for back, bright in TAIL:
                    x, y, seen = place(frame, at - back)
                    if seen * bright * level > 0.03:
                        yield x * px, y * px, seen * bright * level, back == 0.0
        for kind, far in self.rings:
            if kind == what and far > 0.0:
                bright = min(1.0, far * 8, (1.0 - far) * 8)
                for wire in range(WIRES):
                    x, y, seen = place(frame, wire + far)
                    if seen * bright > 0.03:
                        yield x * px, y * px, seen * bright, wire % 4 == 0

    def paintEvent(self, _e) -> None:  # noqa: N802
        ratio = self.devicePixelRatioF()
        self._make(max(1, round(self.width() * ratio)))
        frame = int(self.sway * FRAMES) % FRAMES
        heats = [sum(self.level[what]) / WIRES for what in (PLAY, ACHIEVEMENT)]
        anger = self._angry_until - time.monotonic()
        if anger > 0:           # a loose contact
            heats[PLAY] = max(heats[PLAY], 0.5) * (1.0 if int(anger * 11) % 3 else 0.1)
        p = QPainter(self)
        body = self._body_at(frame, *heats)
        body.setDevicePixelRatio(ratio)         # pixel on pixel: nothing has to be scaled
        p.drawPixmap(0, 0, body)
        p.setCompositionMode(_Mode.CompositionMode_Plus)
        for what in range(len(COLOURS)):
            lights = list(self._lights(what))
            if lights:
                self._shine(what, frame, lights)
                self.light.setDevicePixelRatio(ratio)
                p.drawPixmap(0, 0, self.light)
        p.end()

    def _body_at(self, frame: int, orange: float, blue: float) -> QPixmap:
        """Steel and embers. They only change when a game comes or goes, so every position is kept."""
        heat = round(orange * WIRES), round(blue * WIRES)
        old = self._bodies.get(frame)
        if old is None or old[0] != heat:
            art, total = Art.get(), min(1.0, (sum(heat) / WIRES)) ** 0.6
            pix = QPixmap.fromImage(art.picture("c", frame, self._px))
            if total > 0:
                warm = art.picture("w", frame, self._px)
                p = QPainter(pix)
                p.setOpacity(total)
                p.drawImage(0, 0, warm)
                if heat[1]:             # embers of the achievements: the same picture with red and blue exchanged
                    p.setOpacity(total * heat[1] / sum(heat))
                    p.drawImage(0, 0, warm.rgbSwapped())
                p.end()
            old = self._bodies[frame] = (heat, pix)
        return old[1]

    def _hot_at(self, frame: int) -> QImage:
        """Only the brightness of the hot wires, one byte for each pixel; the colour comes from a table."""
        if frame not in self._hot:
            grey = Art.get().picture("h", frame, self._px).convertToFormat(QImage.Format.Format_Grayscale8)
            image = QImage(grey.constBits(), grey.width(), grey.height(), grey.bytesPerLine(), QImage.Format.Format_Indexed8)
            image.setColorTable(self._tables[PLAY])
            self._hot[frame] = image.copy()
        return self._hot[frame]

    def _shine(self, what: int, frame: int, lights: list[tuple[float, float, float, bool]]) -> None:
        """The light of all points of one colour, one picture."""
        hot = self._hot_at(frame)
        if what != PLAY:
            hot = QImage(hot)
            hot.setColorTable(self._tables[what])
        self.light.setDevicePixelRatio(1)
        self.light.fill(Qt.GlobalColor.transparent)
        q = QPainter(self.light)
        half = self.spot.width() / 2
        for x, y, seen, _head in lights:
            q.setOpacity(seen)
            q.drawPixmap(QPointF(x - half, y - half), self.spot)
        q.setOpacity(1.0)
        q.setCompositionMode(_Mode.CompositionMode_SourceIn)
        q.drawImage(0, 0, hot)
        q.setCompositionMode(_Mode.CompositionMode_Plus)
        core = self.cores[what]
        half = core.width() / 2
        for x, y, seen, head in lights:
            if head:
                q.setOpacity(seen * seen)
                q.drawPixmap(QPointF(x - half, y - half), core)
        q.end()
