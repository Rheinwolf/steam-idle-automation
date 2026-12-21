"""Draws the iPhone app icon (1024 px) in every look iOS asks for: light, dark, tinted, and the
layers for Icon Composer (iOS 26 Liquid Glass icons). Same motif as assets/icon.png: a progress ring + play."""
import math, json, os
from PIL import Image, ImageDraw, ImageFilter

S = 1024
SS = 4  # supersampling
# Always writes straight into the app's resources (no path from outside).
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SIARemote", "Resources")
SET = os.path.join(RES, "Assets.xcassets", "AppIcon.appiconset")
ICON = os.path.join(RES, "AppIcon.icon", "Assets")
N = S * SS

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))

BLUE, GREEN, LIME = (102, 192, 244), (120, 200, 160), (160, 210, 30)
TRACK = (40, 58, 82)

def ring_layer(gray=False, track=True):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = cy = N / 2
    ro, w = N * 0.355, N * 0.085
    box = [cx - ro, cy - ro, cx + ro, cy + ro]
    if track:
        d.arc(box, start=-90 - 75, end=-90, fill=(255, 255, 255, 70) if gray else TRACK + (255,), width=int(w))
    steps = 360
    for i in range(steps):
        t = i / steps
        a0 = -90 + t * 285
        a1 = a0 + 285 / steps + 0.6
        c = lerp(BLUE, GREEN, t * 1.6) if t < 0.62 else lerp(GREEN, LIME, (t - 0.62) / 0.38)
        if gray:
            g = int(150 + 105 * (1 - t))
            c = (g, g, g)
        d.arc(box, start=a0, end=a1, fill=c + (255,), width=int(w))
    return im

def play_layer(gray=False):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = cy = N / 2
    r = N * 0.19
    pts = [(cx - r * 0.62, cy - r), (cx - r * 0.62, cy + r), (cx + r * 1.02, cy)]
    d.polygon(pts, fill=(255, 255, 255, 255) if gray else (232, 240, 248, 255))
    return im

def background(dark=False):
    im = Image.new("RGBA", (S, S))
    top, bot = ((14, 20, 27), (6, 9, 13)) if dark else ((30, 52, 78), (12, 18, 26))
    px = im.load()
    for y in range(S):
        c = lerp(top, bot, y / (S - 1))
        for x in range(S):
            px[x, y] = c + (255,)
    # soft glow behind the ring
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([S * .2, S * .2, S * .8, S * .8], fill=(102, 192, 244, 70 if not dark else 40))
    return Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(120)))

def down(im): return im.resize((S, S), Image.LANCZOS)

ring, play = down(ring_layer()), down(play_layer())
ring_g, play_g = down(ring_layer(gray=True)), down(play_layer(gray=True))
fg = Image.alpha_composite(ring, play)
fg_g = Image.alpha_composite(ring_g, play_g)

os.makedirs(SET, exist_ok=True)
# light / any: full icon, no transparency (App Store rule)
Image.alpha_composite(background(), fg).convert("RGB").save(os.path.join(SET, "AppIcon-1024.png"))
# dark: the system puts it on its own dark background -> transparent background
fg.save(os.path.join(SET, "AppIcon-1024-dark.png"))
# tinted: grayscale on transparent, the system colours it
fg_g.save(os.path.join(SET, "AppIcon-1024-tinted.png"))
# Icon Composer layers (iOS 26 Liquid Glass): background is a fill in icon.json
os.makedirs(ICON, exist_ok=True)
ring.save(os.path.join(ICON, "ring.png"))
play.save(os.path.join(ICON, "play.png"))
print("ok")
