"""Alte Release-Texte auf den neuen Aufbau umstellen (Ja von Tobias, 29.12.2026).

  python3 umstellen.py REPO-ORDNER                 Trockenlauf, ändert nichts, schreibt neu/vX.Y.Z.md
  python3 umstellen.py REPO-ORDNER --schreiben     sichert die Texte und stellt um
  ... --nur v0.0.1,v3.2.6                          nur diese Versionen
REPO-ORDNER braucht die neue packaging/release_notes.py. Schon Umgestelltes, Vorschauen (pre-release) und
Entwürfe bleiben unberührt; mehrfach starten schadet nicht. Zurück: Texte stehen in sicherung-*.json.
"""
import json, re, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path(sys.argv[1]) / "packaging"))
import release_notes as rn
REPO = "repos/rheinwolf/steam-idle-automation/releases"
FIRST_PHONE = (0, 6, 5)       # davor gab es keine Handy-App


def gh(*args, data=None):
    p = subprocess.run(["gh", "api", *args], input=data, capture_output=True, text=True, encoding="utf-8")
    if p.returncode:
        raise SystemExit(p.stderr)
    return json.loads(p.stdout)


def named(text, program):
    """Überschriften mit dem Namen des Programms (bis v2.2.8 gab es zwei für den PC)."""
    if not rn.split_tests(rn.own_changes(text))[0]:
        return text
    if not re.search(r"^### ", text, re.M):
        return f"### {program}\n{text}"
    return re.sub(r"^### (.*)$", rf"### \1 ({program})", text, flags=re.M)


def convert(tag, body):
    """Neuer Text, oder None, wenn nichts zu tun ist."""
    body = body.replace("\r\n", "\n").strip()
    footer = ""
    m = re.search(r"\n---\n((?:Formerly v[^\n]*|Author: [^\n]*)\s*)$", body)
    if m:
        body, footer = body[:m.start()].strip(), "\n---\n" + m.group(1).strip() + "\n"
    parts = re.split(r"^## (.*)\n", body + "\n", flags=re.M)
    intro, secs = parts[0].strip(), list(zip(parts[1::2], (p.strip() for p in parts[2::2])))
    if secs and secs[0][0].startswith("🖥️ Desktop app (Windows"):
        return None                                        # schon neu
    ver = tuple(map(int, tag[1:].split(".")))
    text = {"shared": "", "python": "", "flutter": "", "phone": ""}
    down, table = [], []
    if intro and not intro.startswith("Two parts: ") and not intro.startswith("One program for the PC "):
        down.append(intro)                                 # zwei PC-Programme: gehört zur Wahl der Datei
    for head, part in secs:
        name = head.partition("<!--")[0].strip()
        if name.startswith("⬇️"):
            table = [part]
            continue
        if not re.search(r"^### ", part, re.M):
            part = re.sub(r"^#### ", "### ", part, flags=re.M)
        part = rn.own_changes(part)
        first = re.search(r"^(### |- )", part, re.M)
        info = part[:first.start()].strip() if first else part
        if re.search(r"^\*\*(Downloads|Single files)", info, re.M):
            part = part[len(info):].strip() if first else ""
            down.append(f"**{name}**\n\n{info}")
        key = {"✨": "shared", "🐍": "python", "🖥": "python", "🎯": "flutter", "📱": "phone"}[name[0]]
        text[key] = part
    python, flutter = text["python"], text["flutter"]
    if ver <= (2, 2, 8):
        (a, ta), (b, tb) = rn.split_tests(python), rn.split_tests(flutter)
        if a and a == b:                                   # beide Programme gleich: nur einmal
            python, flutter = "\n\n".join([a, "\n".join(f"- **Tests:** {t}" for t in ta + tb)]), ""
        else:
            python, flutter = named(python, "Python program"), named(flutter, "Flutter program")
    desktop = "\n\n".join(t for t in (python, flutter) if t)
    table = down + table
    if ver < FIRST_PHONE:
        new = rn.page("", "\n\n".join(t for t in (text["shared"], desktop) if t), text["phone"], table)
        new = new.replace(f"{rn.PHONE}\n\n{rn.NOTHING_NEW}", f"{rn.PHONE}\n\nThere was no phone app yet.")
    else:
        new = rn.page(text["shared"], desktop, text["phone"], table)
    return new + footer


def lost(old, new):
    """Zeilen und Links, die verschwunden sind, ohne dass es so gewollt ist."""
    ok = re.compile(r"(Two parts: |One program for the PC |No individual changes|---$|## )")
    plain = lambda l: re.sub(r"^(#+ |- \*\*Tests:\*\* *)", "", l).strip().rstrip(".")
    gone = [l for l in old.replace("\r", "").splitlines() if l.strip() and not ok.match(l) and plain(l) not in new]
    links = lambda t: set(re.findall(r'releases/download/[^\s)"\]]+', t))
    later = lambda t: re.findall(r"\(later\)</kbd><!-- \S+ -->", t)
    return gone + sorted(links(old) ^ links(new)) + ([] if later(old) == later(new) else ["(later)"])


if __name__ == "__main__":
    write = "--schreiben" in sys.argv
    only = sys.argv[sys.argv.index("--nur") + 1].split(",") if "--nur" in sys.argv else None
    rel = []
    for page in range(1, 9):
        got = gh(f"{REPO}?per_page=100&page={page}")
        rel += got
        if len(got) < 100:
            break
    print(len(rel), "Releases gelesen")
    todo, bad = [], 0
    (HERE / "neu").mkdir(exist_ok=True)
    for r in rel:
        if r["prerelease"] or r["draft"] or not re.fullmatch(r"v\d+\.\d+\.\d+", r["tag_name"]):
            print("übersprungen:", r["tag_name"]); continue
        if only and r["tag_name"] not in only:
            continue
        new = convert(r["tag_name"], r["body"] or "")
        if new is None:
            continue
        gone = lost(r["body"], new)
        if gone or convert(r["tag_name"], new) is not None:
            bad += 1; print("FEHLT", r["tag_name"], gone[:4])
        todo.append((r, new))
    print(len(todo), "umzustellen,", bad, "mit Problem")
    (HERE / "neu" / "alle.json").write_text(json.dumps({r["tag_name"]: n for r, n in todo}, ensure_ascii=False, indent=1), "utf-8")
    if write:
        if bad:
            raise SystemExit("Erst die Probleme klären.")
        (HERE / f"sicherung-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(
            json.dumps([{k: r[k] for k in ("id", "tag_name", "body")} for r in rel], ensure_ascii=False, indent=1), "utf-8")
        for i, (r, new) in enumerate(todo, 1):
            now = gh(f"{REPO}/{r['id']}")                  # falls macs.py inzwischen Links eingetragen hat
            if now["body"] != r["body"]:
                new = convert(r["tag_name"], now["body"] or "")
                if new is None or lost(now["body"], new):
                    print("ausgelassen:", r["tag_name"]); continue
            gh("-X", "PATCH", f"{REPO}/{r['id']}", "--input", "-", data=json.dumps({"body": new}))
            print(i, r["tag_name"], flush=True)
            time.sleep(1)
