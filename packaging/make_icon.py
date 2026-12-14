"""Generate the multi-size Windows icon ``assets/icon.ico`` using only Python stdlib."""

from __future__ import annotations

import math
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "icon.ico"
OUT_PNG = ROOT / "assets" / "icon.png"
OUT_ICNS = ROOT / "assets" / "icon.icns"

# Steam-inspired palette matching app.py
BG_TOP = (0x1B, 0x28, 0x38)
BG_BOT = (0x12, 0x18, 0x22)
ACCENT = (0x66, 0xC0, 0xF4)
GREEN = (0xA4, 0xD0, 0x07)
WHITE = (0xE8, 0xF1, 0xF8)


def _png_chunk(tag: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(tag + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)


def _encode_png(width: int, height: int, rgba: bytes) -> bytes:
    stride = width * 4
    raw = bytearray()
    for y in range(height):
        raw.append(0)
        raw += rgba[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + _png_chunk(b"IHDR", ihdr)
            + _png_chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + _png_chunk(b"IEND", b""))


def _blend(dst: tuple[int, int, int, int], src: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    sa = src[3] / 255.0
    da = dst[3] / 255.0
    out_a = sa + da * (1.0 - sa)
    if out_a <= 0:
        return (0, 0, 0, 0)
    r = int(round((src[0] * sa + dst[0] * da * (1.0 - sa)) / out_a))
    g = int(round((src[1] * sa + dst[1] * da * (1.0 - sa)) / out_a))
    b = int(round((src[2] * sa + dst[2] * da * (1.0 - sa)) / out_a))
    return (r, g, b, int(round(out_a * 255)))


def _smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def _render_icon(size: int) -> bytes:
    buf = bytearray(size * size * 4)
    half = size / 2.0
    aa = 1.4 / size  # anti-aliasing band in normalized coords

    for py in range(size):
        ny = (py + 0.5) / size * 2.0 - 1.0  # -1..1
        t_bg = py / max(1, size - 1)
        bg = (
            int(BG_TOP[0] * (1 - t_bg) + BG_BOT[0] * t_bg),
            int(BG_TOP[1] * (1 - t_bg) + BG_BOT[1] * t_bg),
            int(BG_TOP[2] * (1 - t_bg) + BG_BOT[2] * t_bg),
        )
        for px in range(size):
            nx = (px + 0.5) / size * 2.0 - 1.0
            # Rounded square SDF (radius 0.36, half-extent 0.90)
            qx = abs(nx) - 0.54
            qy = abs(ny) - 0.54
            d_box = math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - 0.36
            a_box = 1.0 - _smoothstep(-aa, aa, d_box)
            if a_box <= 0.0:
                continue
            col = (*bg, int(round(a_box * 255)))

            # Subtle accent border ring on the rounded square
            border_alpha = (1.0 - _smoothstep(0.0, aa * 2.5, abs(d_box + 0.045) - 0.018)) * 0.55 * a_box
            if border_alpha > 0:
                col = _blend(col, (*ACCENT, int(round(border_alpha * 255))))

            # Progress arc ring (270 degrees, green-to-cyan gradient)
            r = math.hypot(nx, ny)
            ring_d = abs(r - 0.58) - 0.095
            ring_a = 1.0 - _smoothstep(-aa, aa, ring_d)
            if ring_a > 0:
                angle = (math.degrees(math.atan2(ny, nx)) + 90.0) % 360.0  # 0 at top, clockwise
                if angle <= 285.0:
                    frac = angle / 285.0
                    rc = int(ACCENT[0] * (1 - frac) + GREEN[0] * frac)
                    gc = int(ACCENT[1] * (1 - frac) + GREEN[1] * frac)
                    bc = int(ACCENT[2] * (1 - frac) + GREEN[2] * frac)
                    col = _blend(col, (rc, gc, bc, int(round(ring_a * 255))))
                else:
                    col = _blend(col, (0x2A, 0x3E, 0x56, int(round(ring_a * 220))))

            # Center play triangle pointing right (slightly shifted right for optical balance)
            tx = nx - 0.04
            ty = ny
            # Half-plane inequalities for triangle with vertices (-0.24, -0.28), (-0.24, 0.28), (0.30, 0.0)
            d1 = -0.24 - tx
            # top edge from (-0.24, -0.28) to (0.30, 0.0): normal (0.28, -0.54) normalized
            inv1 = 1.0 / math.hypot(0.28, 0.54)
            d2 = ((tx - 0.30) * 0.28 - ty * 0.54) * inv1
            d3 = ((tx - 0.30) * 0.28 + ty * 0.54) * inv1
            d_tri = max(d1, d2, d3)
            tri_a = 1.0 - _smoothstep(-aa, aa, d_tri)
            if tri_a > 0:
                col = _blend(col, (*WHITE, int(round(tri_a * 255))))

            idx = (py * size + px) * 4
            buf[idx:idx + 4] = bytes(col)
    return _encode_png(size, size, bytes(buf))


def build_ico(path: Path = OUT) -> Path:
    sizes = (16, 24, 32, 48, 64, 128, 256)
    images = [_render_icon(s) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(sizes))
    offset = 6 + 16 * len(sizes)
    entries = bytearray()
    for size, png in zip(sizes, images):
        w = 0 if size == 256 else size
        entries += struct.pack("<BBBBHHII", w, w, 0, 0, 1, 32, len(png), offset)
        offset += len(png)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(header + bytes(entries) + b"".join(images))
    return path


def build_png(path: Path = OUT_PNG, size: int = 256) -> Path:
    """Write a standalone PNG icon (used on Linux/macOS window & desktop entries)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(_render_icon(size))
    return path


def build_icns(path: Path = OUT_ICNS) -> Path:
    """Write a modern PNG-backed Apple ICNS icon for macOS ``.app`` bundles (stdlib only)."""
    # Modern macOS (10.7 through macOS 15+) natively decodes PNG payloads inside these ICNS chunk types.
    chunks = bytearray()
    for tag, size in (
        (b"icp4", 16),
        (b"icp5", 32),
        (b"icp6", 64),
        (b"ic07", 128),
        (b"ic08", 256),
        (b"ic09", 512),
    ):
        png = _render_icon(size)
        chunks += tag + struct.pack(">I", 8 + len(png)) + png
    header = b"icns" + struct.pack(">I", 8 + len(chunks))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(header + bytes(chunks))
    return path


def build_all() -> tuple[Path, Path, Path]:
    return build_ico(), build_png(), build_icns()


if __name__ == "__main__":
    for out in build_all():
        print(f"Wrote {out} ({out.stat().st_size} bytes)")
