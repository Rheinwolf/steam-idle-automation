"""Fetches which Android phone hides behind which model number, for the name of the phone on the PC (v5.2.5).

Source: Google's public list of all devices with Google Play. Writes mobile/android-native/app/src/main/assets/phones.txt, one name per line
with its model numbers behind it. Where several phones share a number, Android's code name decides ("A101/a101").
Run it now and then for new phones; the app calls an unknown one by the name its maker gives it, or by its number.
"""
from __future__ import annotations

import collections
import csv
import io
import re
import sys
import urllib.request
from pathlib import Path

URL = "https://storage.googleapis.com/play_public/supported_devices.csv"
OUT = Path(__file__).resolve().parent.parent / "mobile/android-native/app/src/main/assets/phones.txt"
# The list also has thousands of televisions, boxes and laptops: only the makers of phones and tablets count.
BRANDS = """Acer|AGM Mobile|Alcatel|TCT (Alcatel)|AllView|Archos|Asus|BlackBerry|Blackshark|Blackview|Blu|BQ|BQru|CAT|Coolpad|Crosscall|Cubot|Doogee|Doro|Energizer|
Essential Products|Fairphone|FCNT|Fujitsu|General Mobile|Gigaset|Gionee|Google|
HMD|HMD Global|Hisense|Honor|Hotwav|HTC|Huawei|iQOO|Infinix|Itel|Kyocera|LGE|Lava|Lenovo|Medion|Meizu|Micromax|Motorola|Nokia|Nothing|Nubia|Nuu|OnePlus|Oppo|OSCAL|Oukitel|Panasonic|
Poco|Razer|Realme|RedMagic|Redmi|Samsung|Sharp|Sony|Sony Ericsson|TCL|Tecno|Teclast|Ulefone|Umidigi|Vivo|Vodafone|Wiko|Xiaomi|ZTE""".replace("\n", "").lower().split("|")
# These say it all without the maker: "Pixel 8", "Galaxy S24 Ultra".
KNOWN = re.compile(r"(?i)^(pixel|nexus|galaxy|xperia|moto|redmi|poco|aquos|arrows|zenfone|rog|razr|iqoo|cmf|mi |mi-|lg|hmd)")
MAKER = {"lge": "LG", "tct (alcatel)": "Alcatel", "hmd global": "", "bqru": "BQ", "essential products": "", "agm mobile": "", "fcnt": ""}


def clean(text: str) -> str:
    text = re.sub(r"\\x[0-9a-fA-F]{2}|\\[tnr]", " ", text).replace("\\'", "'")
    text = re.sub(r"_(EEA|ROW|EU|RU|US|GL|GLOBAL)$", "", text.replace("\\", "").strip()).replace("_", " ")
    return " ".join(text.split())


def full(brand: str, name: str) -> str:
    maker = MAKER.get(brand.lower(), brand)
    if not maker or KNOWN.match(name) or name.lower().startswith(maker.lower()):
        return name
    return f"{maker} {name}"


def table(rows: list[list[str]]) -> dict[str, set[str]]:
    seen: dict[str, dict[str, str]] = collections.defaultdict(dict)  # number -> code name -> name
    for brand, name, device, model in rows:
        name, model = clean(name), " ".join(model.split())
        if brand.lower() in BRANDS and name and model:
            name, old = full(brand, name), seen[model].get(device.strip())
            seen[model][device.strip()] = min(filter(None, (name, old)), key=lambda n: (len(n), n))  # one phone, two names: the shorter one
    out: dict[str, set[str]] = collections.defaultdict(set)
    for model, devices in seen.items():
        for device, name in devices.items():
            if name != model:
                out[name].add(model if len(set(devices.values())) == 1 else f"{model}/{device}")
    return out


def main() -> None:
    raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else urllib.request.urlopen(URL, timeout=60).read()
    rows = [r for r in csv.reader(io.StringIO(raw.decode("utf-16"))) if len(r) == 4][1:]
    out = table(rows)
    if len(out) < 5000:
        raise SystemExit(f"only {len(out)} names: did the list change?")
    OUT.write_text("".join("\t".join([name, *sorted(out[name])]) + "\n" for name in sorted(out)), encoding="utf-8", newline="\n")
    print(len(out), "names,", sum(map(len, out.values())), "numbers,", OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
