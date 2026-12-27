"""Designs (colour schemes) and glow colours of the Qt interface. No Qt import, so it is testable everywhere."""
from __future__ import annotations

import colorsys
from dataclasses import dataclass


@dataclass(frozen=True)
class Design:
    key: str
    name: str                 # proper name, the same in every language ("" = translated text)
    mode: str                 # dark · light · "" (follows the light/dark option)
    bg: tuple[str, str]       # window background, top-left and bottom-right ("" = Fluent default)
    accent: str
    glow: tuple[str, ...]


DESIGNS: tuple[Design, ...] = (
    Design("fluent", "Fluent", "", ("", ""), "#66c0f4", ("#66c0f4", "#8a7bff", "#ff7ad9")),
    Design("deepblue", "Deep Blue", "dark", ("#1b2838", "#0e141b"), "#66c0f4", ("#66c0f4", "#1a9fff", "#a4d007")),
    Design("midnight", "Midnight", "dark", ("#000000", "#000000"), "#9aa4ff", ("#5b6cff", "#c04bff", "#00d4ff")),
    Design("neon", "Neon", "dark", ("#190a2e", "#07131f"), "#ff3df2", ("#ff3df2", "#7a3dff", "#00f0ff")),
    Design("aurora", "Aurora", "dark", ("#06231f", "#101a38"), "#3ddc97", ("#3ddc97", "#2bb7ff", "#a26bff")),
    Design("ember", "Ember", "dark", ("#2a1010", "#140c14"), "#ff8a3d", ("#ff3d3d", "#ff8a3d", "#ffd23d")),
    Design("forest", "Forest", "dark", ("#16241a", "#0e1712"), "#8bc34a", ("#8bc34a", "#2e9e5b", "#e3d26f")),
    Design("ice", "Ice", "light", ("#eaf4fc", "#dbe7f5"), "#0a7bd1", ("#0a7bd1", "#35c5f0", "#7b8cff")),
    Design("sand", "Sand", "light", ("#fbf3e6", "#f1e3d0"), "#b8642b", ("#e08a3c", "#d1495b", "#edae49")),
    Design("blossom", "Blossom", "light", ("#fdeef4", "#efe6fb"), "#c2407f", ("#ff6fae", "#b07bff", "#ffb36b")),
    Design("custom", "", "", ("", ""), "#66c0f4", ("#66c0f4", "#8a7bff", "#ff7ad9")),
)
BY_KEY = {d.key: d for d in DESIGNS}

LIST_ZOOM = (70, 250, 115)      # smallest, largest, recommended (percent)
UI_ZOOM = (80, 90, 100, 110, 125, 150, 175, 200)
GLOW_TARGETS = ("off", "window", "cards", "table", "all")
GLOW_STYLES = ("loop", "comet", "pulse", "static")
GLOW_COLORS = ("design", "accent", "rainbow", "custom")

RGB = tuple[int, int, int]


def valid_color(value, default: str) -> str:
    text = str(value or "")
    if len(text) == 7 and text[0] == "#":
        try:
            int(text[1:], 16)
            return text
        except ValueError:
            pass
    return default


def get(settings) -> Design:
    return BY_KEY.get(settings.qt_design, DESIGNS[0])


def mode(settings) -> str:
    """auto · light · dark – a design with a fixed mode wins over the light/dark option."""
    return get(settings).mode or settings.qt_theme


def background(settings) -> tuple[str, str]:
    """Two window colours, or ("", "") for the normal Fluent/Mica background."""
    d = get(settings)
    if d.key == "custom":
        return valid_color(settings.qt_bg1, "#1d2233"), valid_color(settings.qt_bg2, "#12151f")
    return d.bg


def rgb(color: str) -> RGB:
    return int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)


def glow_palette(settings, kind: str | None = None) -> list[RGB]:
    """Colours of the running light; ``kind`` = another choice than the one in the settings."""
    kind = kind or settings.qt_glow_colors
    if kind == "rainbow":
        out = []
        for i in range(8):
            r, g, b = colorsys.hsv_to_rgb(i / 8, 0.85, 1.0)
            out.append((round(r * 255), round(g * 255), round(b * 255)))
        return out
    if kind == "accent":
        r, g, b = rgb(valid_color(settings.qt_accent, "#66c0f4"))
        return [(r, g, b), (r // 4, g // 4, b // 4)]
    if kind == "custom":
        return [rgb(valid_color(c, d)) for c, d in ((settings.qt_glow_c1, "#66c0f4"),
                                                    (settings.qt_glow_c2, "#8a7bff"),
                                                    (settings.qt_glow_c3, "#ff7ad9"))]
    return [rgb(c) for c in get(settings).glow]


def palette_at(colors: list[RGB], u: float) -> RGB:
    """Colour at position u (0..1) of the closed colour loop."""
    n = len(colors)
    x = (u % 1.0) * n
    i = int(x) % n
    f = x - int(x)
    a, b = colors[i], colors[(i + 1) % n]
    return tuple(round(p + (q - p) * f) for p, q in zip(a, b))  # type: ignore[return-value]


def glow_color(style: str, colors: list[RGB], pos: float, phase: float, tail: float) -> tuple[int, int, int, float]:
    """Colour and alpha at ``pos`` (0..1 along the frame, clockwise) for the time ``phase`` (0..1 per lap)."""
    if style == "comet":
        behind = (phase - pos) % 1.0
        if behind >= tail:
            return (*colors[0], 0.0)
        k = behind / tail
        # not a closed loop here: first colour at the head, last one at the end of the tail
        return (*palette_at(colors, k * (len(colors) - 1) / len(colors)), (1.0 - k) ** 1.5)
    if style == "pulse":
        import math
        return (*palette_at(colors, phase), 0.25 + 0.75 * (0.5 - 0.5 * math.cos(phase * 2 * math.pi * len(colors))))
    return (*palette_at(colors, pos - phase), 1.0)   # loop and static
