"""Draws the artwork of the "Design Alpha" Windows Setup (packaging/design.isi).

Run once after changing the look; the PNG files in packaging/installer_art/
are committed, so the release build needs no Pillow:

    python packaging/make_installer_art.py

Pictures (each in several sizes, Inno Setup picks the best one for the
screen's DPI):
    back*.png   wizard background: night-blue Steam gradient, soft aurora,
                fine dot grid
    side*.png   tall picture of the Welcome and Finished pages: app icon in
                a glowing orbit, name in Inter
    small*.png  app icon with a soft glow for the top right corner
    spin00-23.png  frames of the "comet" that circles on the Installing page
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "packaging" / "installer_art"
ICON = ROOT / "assets" / "icon.png"

NIGHT = (11, 17, 27)
NAVY = (23, 32, 46)
STEAM = (27, 40, 56)
CYAN = (102, 192, 244)
BLUE = (26, 159, 255)
VIOLET = (120, 92, 255)

FONT_DIRS = [Path("/usr/share/fonts/opentype/inter"), Path("C:/Windows/Fonts")]


def font(names: list[str], size: int) -> ImageFont.FreeTypeFont:
    for folder in FONT_DIRS:
        for name in names:
            path = folder / name
            if path.is_file():
                return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size)


def lerp(a: tuple[int, ...], b: tuple[int, ...], t: float) -> tuple[int, ...]:
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def vertical_gradient(w: int, h: int, top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        draw.line([(0, y), (w, y)], fill=lerp(top, bottom, y / max(1, h - 1)))
    return img


def glow(size: tuple[int, int], center: tuple[float, float], radius: float,
         color: tuple[int, int, int], strength: int) -> Image.Image:
    """A soft coloured light blob on transparent background."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = center
    d.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color + (strength,))
    return layer.filter(ImageFilter.GaussianBlur(radius * 0.55))


def dot_grid(size: tuple[int, int], step: int, alpha: int) -> Image.Image:
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r = max(1, step // 22)
    for y in range(step // 2, size[1], step):
        for x in range(step // 2, size[0], step):
            d.ellipse([x - r, y - r, x + r, y + r], fill=(160, 200, 255, alpha))
    # fade the grid out towards the left, where the text sits
    mask = Image.linear_gradient("L").rotate(90, expand=True).resize(size)
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    return layer


def background(w: int, h: int) -> Image.Image:
    img = vertical_gradient(w, h, NAVY, NIGHT).convert("RGBA")
    s = w / 600
    img.alpha_composite(glow((w, h), (w * 0.92, h * 0.02), 190 * s, BLUE, 110))
    img.alpha_composite(glow((w, h), (w * 1.02, h * 0.55), 150 * s, VIOLET, 70))
    img.alpha_composite(glow((w, h), (w * 0.10, h * 1.05), 170 * s, CYAN, 45))
    img.alpha_composite(dot_grid((w, h), round(22 * s), 34))
    # one thin diagonal light streak
    streak = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(streak).line([(w * 0.55, -10), (w * 1.05, h * 0.75)], fill=CYAN + (60,), width=max(1, round(2 * s)))
    img.alpha_composite(streak.filter(ImageFilter.GaussianBlur(2 * s)))
    return img.convert("RGB")


def icon(size: int) -> Image.Image:
    return Image.open(ICON).convert("RGBA").resize((size, size), Image.LANCZOS)


def orbit(img: Image.Image, center: tuple[float, float], radius: float, width: int,
          start: float, sweep: float, color: tuple[int, int, int]) -> None:
    """Arc whose brightness rises along the sweep: a comet tail."""
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 90
    x, y = center
    box = [x - radius, y - radius, x + radius, y + radius]
    for i in range(steps):
        t = i / steps
        a0 = start + sweep * t
        a1 = start + sweep * (t + 1 / steps) + 0.6
        d.arc(box, a0, a1, fill=color + (round(255 * t ** 1.1),), width=width)
    blurred = layer.filter(ImageFilter.GaussianBlur(width * 1.4))
    img.alpha_composite(blurred)
    img.alpha_composite(layer)
    # bright head
    head = math.radians(start + sweep)
    hx, hy = x + radius * math.cos(head), y + radius * math.sin(head)
    img.alpha_composite(glow(img.size, (hx, hy), width * 2.6, (255, 255, 255), 230))


def side(w: int, h: int) -> Image.Image:
    s = w / 164
    img = vertical_gradient(w, h, (16, 26, 40), NIGHT).convert("RGBA")
    img.alpha_composite(glow((w, h), (w * 0.5, h * 0.34), 70 * s, BLUE, 120))
    img.alpha_composite(glow((w, h), (w * 0.15, h * 0.95), 70 * s, VIOLET, 60))
    img.alpha_composite(dot_grid((w, h), round(14 * s), 26).transpose(Image.FLIP_LEFT_RIGHT))
    cx, cy = w / 2, h * 0.34
    ring = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([cx - 58 * s, cy - 58 * s, cx + 58 * s, cy + 58 * s],
                                 outline=CYAN + (55,), width=max(1, round(1 * s)))
    img.alpha_composite(ring)
    orbit(img, (cx, cy), 58 * s, max(2, round(2.2 * s)), 200, 230, CYAN)
    ic = icon(round(74 * s))
    img.alpha_composite(glow((w, h), (cx, cy), 40 * s, CYAN, 90))
    img.alpha_composite(ic, (round(cx - ic.width / 2), round(cy - ic.height / 2)))
    d = ImageDraw.Draw(img)
    f1 = font(["Inter-ExtraBold.otf", "Inter-Bold.otf", "segoeuib.ttf"], round(17 * s))
    f2 = font(["Inter-Light.otf", "Inter-Regular.otf", "segoeuil.ttf"], round(11.5 * s))
    for text, f, y, col in (("STEAM IDLE", f1, h * 0.60, (235, 244, 255)),
                            ("A U T O M A T I O N", f2, h * 0.60 + 24 * s, CYAN)):
        tw = d.textlength(text, font=f)
        d.text(((w - tw) / 2, y), text, font=f, fill=col)
    # thin accent line
    d.line([(w * 0.3, h * 0.60 + 45 * s), (w * 0.7, h * 0.60 + 45 * s)], fill=CYAN + (140,), width=max(1, round(s)))
    return img.convert("RGB")


def small(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    img.alpha_composite(glow((size, size), (size / 2, size / 2), size * 0.42, CYAN, 120))
    ic = icon(round(size * 0.78))
    img.alpha_composite(ic, ((size - ic.width) // 2, (size - ic.height) // 2))
    return img


def spinner_frame(i: int, frames: int, size: int = 96) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    c = size / 2
    track = ImageDraw.Draw(img)
    r = size * 0.36
    track.ellipse([c - r, c - r, c + r, c + r], outline=(102, 192, 244, 45), width=max(2, size // 32))
    orbit(img, (c, c), r, max(3, size // 24), -90 + 360 * i / frames, 250, CYAN)
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for scale, suffix in ((1, ""), (1.5, "@150"), (2, "@2x")):
        background(round(600 * scale), round(450 * scale)).save(OUT / f"back{suffix}.png", optimize=True)
        side(round(164 * scale), round(314 * scale)).save(OUT / f"side{suffix}.png", optimize=True)
        small(round(58 * scale)).save(OUT / f"small{suffix}.png", optimize=True)
    frames = 24
    for i in range(frames):
        spinner_frame(i, frames).save(OUT / f"spin{i:02d}.png", optimize=True)
    print(f"Artwork written to {OUT}")


if __name__ == "__main__":
    main()
