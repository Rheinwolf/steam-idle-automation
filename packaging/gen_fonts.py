"""Builds ``fonts/`` (v3.6.1): the fonts that come with the program and the list of those it can load on request.

    pip install pillow fonttools
    python packaging/gen_fonts.py --metadata metadata.json --cache some/folder

Everything comes from Google Fonts (fonts.google.com), whose fonts are all under a free licence. ``metadata.json`` is the
answer of https://fonts.google.com/metadata/fonts. Every font file is fetched once and measured: what the catalogue says about
size, checksum, letters and licence comes from the files themselves, not from a list of somebody else. The files are taken
as they are; a changed one could not keep its name under the SIL Open Font License.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import io
import json
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from steam_idle.font_files import NotAFont, read_font  # noqa: E402
from steam_idle.font_files import PROBES  # noqa: E402
from steam_idle.font_store import (FILES_AT, GAP_FONTS, MOST_BYTES, PREVIEWS, PREVIEW_ROWS, PREVIEW_SIZE, SHIPPED_FONTS,  # noqa: E402
                                   folder_name, licence_text)  # noqa: E402

LIST_URL = "https://fonts.google.com/download/list?family="
KINDS = {"Sans Serif": "sans", "Serif": "serif", "Display": "display", "Handwriting": "hand", "Monospace": "mono"}
LICENCES = {"OFL.TXT": "OFL", "LICENSE.TXT": "Apache", "UFL.TXT": "UFL"}
STANDARD = {"OFL": "OFL-1.1.txt", "Apache": "Apache-2.0.txt", "UFL": "UFL-1.0.txt"}

# Nobody can read a program in these: bar codes, blocks instead of letters, drawings, pictures.
UNREADABLE = re.compile(r"Barcode|^Flow |^Redacted|Yarndings|Emoji$|^Linefont|^Wavefont|^Allkin|Palette Mosaic| Guides$| Arrows$| Dots$")


def get(url: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "SteamIdleAutomation"}), timeout=120) as r:
                return r.read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))
    raise AssertionError


def pick(files: list[dict]) -> list[dict]:
    """The normal cut of a family and, if there is one, its bold cut. Fixed files, a variable one only without them."""
    def base(f: dict) -> str:
        return f["filename"].rsplit("/", 1)[-1].rsplit(".", 1)[0]

    fonts = [f for f in files if f["filename"].lower().endswith((".ttf", ".otf"))]
    upright = [f for f in fonts if not re.search(r"-\w*Italic", base(f))] or fonts
    fixed = [f for f in upright if "VariableFont" not in f["filename"]]
    if not fixed:
        return upright[:1]
    order = ("Regular", "Medium", "Book", "Light", "SemiBold", "Bold", "Black")

    def rank(f: dict) -> tuple:
        name, _dash, cut = base(f).partition("-")
        size = re.search(r"_(\d+)pt", name)
        wide = bool(re.search(r"Condensed|Expanded|Narrow|Wide", (name.split("_", 1) + [""])[1] + cut))
        return wide, order.index(cut) if cut in order else 0 if not cut else 9, int(size[1]) if size else 0, len(name), name

    first = min(fixed, key=rank)
    bold = first["filename"].replace("-Regular.", "-Bold.")
    return [first, *(f for f in fixed if f["filename"] == bold and f is not first)]


def load(meta: dict, cache: Path) -> dict | None:
    """One family with everything we say about it, from the cache if it was fetched before."""
    family = meta["family"]
    known = cache / f"{re.sub(r'[^0-9A-Za-z]+', '_', family)}.list"
    if not known.exists():
        known.write_bytes(get(LIST_URL + urllib.parse.quote_plus(family)))
    text = known.read_text(encoding="utf-8")
    manifest = json.loads(text[text.index("{"):])["manifest"]
    licences = {f["filename"].upper(): f["contents"] for f in manifest["files"] if "contents" in f}
    kind = next((LICENCES[n] for n in licences if n in LICENCES), "")
    if not kind:
        return None
    files, info = [], None
    for f in pick(manifest["fileRefs"]):
        if not f["url"].startswith(FILES_AT):
            raise ValueError(f"{family}: {f['url']}")
        kept = cache / "files" / hashlib.sha1(f["url"].encode()).hexdigest()
        if not kept.exists():
            kept.write_bytes(get(f["url"]))
        data = kept.read_bytes()
        got = read_font(kept)
        info = info or got
        files.append([f["filename"].rsplit("/", 1)[-1], f["url"][len(FILES_AT):], len(data), hashlib.sha256(data).hexdigest()])
    if info is None:
        return None
    full = next(licences[n] for n in licences if n in LICENCES).replace("\r", "").lstrip("\ufeff")
    holder = full.partition("This Font Software is licensed")[0].strip() if kind == "OFL" else ""
    holder = re.sub(r"\s+", " ", holder or info.copyright).strip()
    return {"family": family, "kind": KINDS[meta["category"]], "scripts": list(info.scripts), "licence": kind, "copyright": holder,
            "files": files, "_full": full, "_weight": info.weight, "_popular": meta.get("popularity", 9999)}


def without_hints(file: Path) -> bytes:
    from fontTools.ttLib import TTFont

    font = TTFont(file)
    for table in ("fpgm", "prep", "cvt ", "hdmx", "VDMX", "LTSH"):
        if table in font:
            del font[table]
    for name in font["glyf"].keys() if "glyf" in font else ():
        font["glyf"][name].removeHinting()
    out = io.BytesIO()
    font.save(out)
    return out.getvalue()


def draw(out: Path, families: list[dict], cache: Path) -> None:
    """The name of each family written in itself, 60 on one picture, so that nobody has to load a font to see it."""
    from PIL import Image, ImageDraw, ImageFont

    width, height = PREVIEW_SIZE
    out.mkdir()
    for page in range(0, len(families), PREVIEW_ROWS):
        image = Image.new("L", (width, height * PREVIEW_ROWS), 0)
        pen = ImageDraw.Draw(image)
        for i, f in enumerate(families[page:page + PREVIEW_ROWS]):
            file = cache / "files" / hashlib.sha1((FILES_AT + f["files"][0][1]).encode()).hexdigest()
            text = f["family"] if "basic" in f["scripts"] else "".join(PROBES[f["scripts"][0]][:10])
            size, source = 28, str(file)
            while size > 10:
                font = ImageFont.truetype(source if isinstance(source, str) else io.BytesIO(source), size)
                try:
                    left, top, right, bottom = pen.textbbox((0, 0), text, font=font)
                except OSError:                 # hints that FreeType does not run: only for the picture, without them
                    if not isinstance(source, str):
                        raise
                    source = without_hints(file)
                    continue
                if right - left <= width - 4 and bottom - top <= height - 2:
                    break
                size -= 1
            row = Image.new("L", (width, height), 0)
            ImageDraw.Draw(row).text((2 - left, round((height - bottom - top) / 2)), text, font=font, fill=255)
            image.paste(row, (0, i * height))
        shades = Image.frombytes("P", image.size, image.point(lambda v: v >> 4).tobytes())
        shades.putpalette([v * 17 for v in range(16) for _ in range(3)])
        shades.save(out / f"{page // PREVIEW_ROWS:02}.png", optimize=True, bits=4)


def write(out: Path, families: list[dict], cache: Path) -> None:
    bundled, fallbacks = list(SHIPPED_FONTS), list(GAP_FONTS)
    by_name = {f["family"]: f for f in families}
    lost = [n for n in bundled + fallbacks if n not in by_name]
    if lost:
        raise SystemExit(f"not found: {lost}")
    for old in out.iterdir() if out.exists() else ():
        if old.is_dir():
            shutil.rmtree(old)
    standard = out / "licences"
    standard.mkdir(parents=True)
    for kind, name in STANDARD.items():
        full = next(f["_full"] for f in families if f["licence"] == kind)
        if kind == "OFL":
            full = full[full.index("This Font Software is licensed"):]
        (standard / name).write_text(full.strip("\n") + "\n", encoding="utf-8", newline="\n")
    for name in bundled + fallbacks:
        f, folder = by_name[name], out / folder_name(name)
        folder.mkdir()
        for file, path, _size, _sum in f["files"]:
            shutil.copyfile(cache / "files" / hashlib.sha1((FILES_AT + path).encode()).hexdigest(), folder / file)
        (folder / "LICENCE.txt").write_text(licence_text(f["licence"], f["copyright"], standard), encoding="utf-8", newline="\n")
    rows = []
    families = sorted(families, key=lambda f: f["family"].casefold())
    draw(out / PREVIEWS, families, cache)
    for f in families:
        row = {k: v for k, v in f.items() if not k.startswith("_")}
        if f["family"] in bundled:
            row["here"] = 1
        elif f["family"] in fallbacks:
            row["here"] = 2
        rows.append(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
    (out / "catalogue.json").write_text('{"from":"fonts.google.com","files":"' + FILES_AT + '","families":[\n' + ",\n".join(rows) + "\n]}\n",
                                        encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metadata", type=Path, required=True)
    ap.add_argument("--cache", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=ROOT / "fonts")
    args = ap.parse_args()
    args.cache = args.cache.resolve()
    (args.cache / "files").mkdir(parents=True, exist_ok=True)
    text = args.metadata.read_text(encoding="utf-8")
    listed = [m for m in json.loads(text[text.index("{"):])["familyMetadataList"] if not UNREADABLE.search(m["family"])]
    families, left_out = [], []

    def one(meta: dict) -> tuple[str, dict | None]:
        try:
            return meta["family"], load(meta, args.cache)
        except NotAFont as exc:
            print(f"broken: {meta['family']}: {exc}")
            return meta["family"], None

    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for name, got in pool.map(one, listed):
            variable = got and "VariableFont" in got["files"][0][0]
            if not got or not got["scripts"] or any(f[2] > MOST_BYTES for f in got["files"]) or (variable and got["_weight"] != 400):
                left_out.append(name)
            else:
                families.append(got)
    write(args.out, families, args.cache)
    size = sum(p.stat().st_size for p in args.out.rglob("*") if p.is_file())
    print(f"{len(families)} families in the catalogue, {len(left_out)} left out: {', '.join(left_out)}")
    print(f"{args.out}: {size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
