"""The app icon in every size and for every place, cut out of the rendered knot. Needs Pillow; the results are committed,
so a build needs neither.

    python packaging/make_icon.py

Pictures in ``packaging/icon_art``: ``close.webp`` (the knot fills the square), ``wide.webp`` (with more of the sea of wire
around it, for round icons that cut off the corners) and ``alone.webp`` (only the knot, transparent). Nothing is redrawn:
small sizes are cut closer, a little brighter and sharper, so that the knot stays readable at 16 pixels.
Afterwards run ``packaging/make_installer_art.py`` and ``packaging/gen_mcp_files.py``; both use the new icon.
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "packaging" / "icon_art"
ICO_SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)
INSTALLER = ROOT / "packaging" / "installer_ui"
ANDROID = ROOT / "mobile" / "android-native" / "app" / "src" / "main" / "res"
IOS = ROOT / "mobile" / "ios-native" / "SIARemote" / "Resources"
DENSITIES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}


def art(name: str) -> Image.Image:
    return Image.open(ART / f"{name}.webp")


def icon(px: int, rounded: float = 0.225) -> Image.Image:
    """The square icon with round corners (``rounded``: their radius as a part of the side, 0 = none)."""
    full = art("close").convert("RGB")
    side = full.width
    closer = 0.0 if px >= 64 else 0.035 if px >= 40 else 0.055
    cut = round(side * closer)
    out = full.crop((cut, cut, side - cut, side - cut)).resize((px, px), Image.Resampling.LANCZOS)
    if px <= 96:
        out = ImageEnhance.Contrast(ImageEnhance.Brightness(out).enhance(1.25)).enhance(1.12)
        out = out.filter(ImageFilter.UnsharpMask(0.6, 70, 0))
    return clipped(out, rounded) if rounded else out


def clipped(image: Image.Image, rounded: float) -> Image.Image:
    px = image.width
    mask = Image.new("L", (px * 8, px * 8), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, px * 8 - 1, px * 8 - 1), rounded * px * 8, fill=255)
    image = image.convert("RGBA")
    image.putalpha(mask.resize((px, px), Image.Resampling.LANCZOS))
    return image


def wide(px: int) -> Image.Image:
    return art("wide").convert("RGB").resize((px, px), Image.Resampling.LANCZOS)


def alone(px: int, part: float) -> Image.Image:
    """Only the knot on transparent ground, ``part`` of the side wide."""
    knot = art("alone").convert("RGBA")
    knot = knot.crop(knot.getchannel("A").point(lambda a: 255 * (a > 24)).getbbox())
    scale = px * part / max(knot.size)
    knot = knot.resize((round(knot.width * scale), round(knot.height * scale)), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    out.paste(knot, ((px - knot.width) // 2, (px - knot.height) // 2))
    return out


def save(image: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)


def ico(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    images = [icon(px) for px in ICO_SIZES]
    images[-1].save(path, sizes=[(px, px) for px in ICO_SIZES], append_images=images[:-1])
    return path


def icns(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    icon(1024).save(path, append_images=[icon(px) for px in (32, 64, 128, 256, 512)])
    return path


def line_art() -> str:
    """The knot as three strokes, each of which ends where it dives under another one: for one-coloured icons."""
    turn, steps = 2 * math.pi, 720
    line = [(math.sin(w) + 2 * math.sin(2 * w), math.cos(w) - 2 * math.cos(2 * w), -math.sin(3 * w))
            for w in (turn * i / steps for i in range(steps))]
    under = []
    for i in range(steps):
        for j in range(i + 60, min(steps, i + steps - 60)):
            if math.dist(line[i][:2], line[j][:2]) < 0.045:
                under.append(i if line[i][2] < line[j][2] else j)
    middle: list[list[int]] = []
    for i in sorted(set(under)):
        if middle and i - middle[-1][-1] < 30:
            middle[-1].append(i)
        else:
            middle.append([i])
    if len(middle) == 4:            # the one that lies across the start of the line
        middle[0] += [i - steps for i in middle.pop()]
    cuts = sorted(round(sum(m) / len(m)) % steps for m in middle)
    assert len(cuts) == 3, cuts
    paths = []
    for at, end in zip(cuts, (*cuts[1:], cuts[0] + steps)):
        points = [line[i % steps] for i in (*range(at + 17, end - 17, 6), end - 17)]
        paths.append("M" + " L".join(f"{12 + x * 3.05:.2f},{12.9 - y * 3.05:.2f}" for x, y, _z in points))
    return " ".join(paths)


def desktop() -> None:
    save(icon(256), ROOT / "assets" / "icon.png")
    ico(ROOT / "assets" / "icon.ico")
    icns(ROOT / "assets" / "icon.icns")
    save(icon(256), ROOT / "integrations" / "claude-plugin" / "icon.png")
    for px in (16, 32, 48, 128):
        save(icon(px), ROOT / "integrations" / "browser-extension" / "icons" / f"icon-{px}.png")
    for name in ("assets/icon.png", "linux/runner/icon.png"):
        save(icon(256), INSTALLER / name)
    ico(INSTALLER / "windows" / "runner" / "resources" / "app_icon.ico")
    save(icon(16), INSTALLER / "web" / "favicon.png")
    for px in (192, 512):
        save(icon(px, 0), INSTALLER / "web" / "icons" / f"Icon-{px}.png")
        save(wide(px), INSTALLER / "web" / "icons" / f"Icon-maskable-{px}.png")


def android() -> None:
    for name, factor in DENSITIES.items():
        save(icon(round(48 * factor)), ANDROID / f"mipmap-{name}" / "ic_launcher.png")
        picture = ANDROID / f"drawable-{name}" / "ic_launcher_picture.webp"
        wide(round(108 * factor)).save(picture, quality=90, method=6)
    (ANDROID / "drawable" / "ic_knot.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<!-- The knot in one colour, made by packaging/make_icon.py -->\n'
        '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
        '    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">\n'
        f'    <path android:strokeColor="#FFFFFFFF" android:strokeWidth="2.3"\n        android:pathData="{line_art()}"/>\n</vector>\n',
        encoding="utf-8", newline="\n")


def iphone() -> None:
    icons = IOS / "Assets.xcassets" / "AppIcon.appiconset"
    save(icon(1024, 0), icons / "AppIcon-1024.png")     # any look: full picture, no transparency (App Store rule)
    knot = alone(1024, 0.80)
    save(knot, icons / "AppIcon-1024-dark.png")         # the system puts its own dark ground behind it
    grey = ImageEnhance.Brightness(knot.convert("LA").convert("RGBA")).enhance(1.5)
    grey.putalpha(knot.getchannel("A"))
    save(grey, icons / "AppIcon-1024-tinted.png")       # the system colours it
    save(knot, IOS / "AppIcon.icon" / "Assets" / "knot.png")


if __name__ == "__main__":
    desktop()
    android()
    iphone()
    print("ok")
