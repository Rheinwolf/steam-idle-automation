"""Linux packages of the Flutter edition and the Linux combo Setup (v3.6.9).

* ``flutter-tar``: the Flutter Linux bundle (``flutter build linux`` plus the
  ``steam_worker`` helper) as ``…-Flutter-Dart-linux-<arch>.tar.gz`` with its own
  ``install.sh`` / ``uninstall.sh`` – the same layout as the Python tarball.
* ``setup``: ONE self-extracting ``…-Linux-<arch>-Setup.run`` that carries both
  programs. It shows for each one whether it is installed new or updated (and
  from which version), asks which one(s) to install – zenity checkboxes on a
  desktop, a text menu in a terminal – closes a running copy first and then runs
  that program's own ``install.sh``. ``--yes --all`` / ``--python`` / ``--flutter``
  install without questions (used by CI).

Both only touch the current user's home folder (no root needed).
"""
from __future__ import annotations

import argparse
import io
import os
import shutil
import stat
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICON_PNG = ROOT / "assets" / "icon.png"
FLUTTER_BIN = "steam_idle_preview"
FLUTTER_SLUG = "steam-idle-automation-flutter"
PYTHON_SLUG = "steam-idle-automation"


def _write_exec(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def flutter_desktop_entry() -> str:
    return ("[Desktop Entry]\n"
            "Type=Application\n"
            "Name=Steam Idle Automation (Flutter-Dart)\n"
            "Comment=Idle Steam games for playtime, achievements and free packages\n"
            f"Exec={FLUTTER_SLUG}\n"
            f"Icon={FLUTTER_SLUG}\n"
            "Terminal=false\n"
            "Categories=Game;Utility;\n"
            "StartupWMClass=io.github.rheinwolf.steamidle.flutter\n")


FLUTTER_INSTALL = f"""#!/usr/bin/env bash
set -euo pipefail
SRC="$(cd "$(dirname "${{BASH_SOURCE[0]}}")" && pwd)"
DATA="${{XDG_DATA_HOME:-$HOME/.local/share}}"
APP_DIR="$DATA/{FLUTTER_SLUG}"
BIN_DIR="$HOME/.local/bin"
APPS_DIR="$DATA/applications"
ICON_DIR="$DATA/icons/hicolor/256x256/apps"

rm -rf "$APP_DIR"
mkdir -p "$APP_DIR" "$BIN_DIR" "$APPS_DIR" "$ICON_DIR"
cp -a "$SRC/." "$APP_DIR/"
chmod +x "$APP_DIR/{FLUTTER_BIN}" "$APP_DIR/steam_worker"
cat > "$BIN_DIR/{FLUTTER_SLUG}" <<'EOF'
#!/usr/bin/env bash
exec "${{XDG_DATA_HOME:-$HOME/.local/share}}/{FLUTTER_SLUG}/{FLUTTER_BIN}" "$@"
EOF
chmod +x "$BIN_DIR/{FLUTTER_SLUG}"
cp "$SRC/icon.png" "$ICON_DIR/{FLUTTER_SLUG}.png"
sed "s|^Exec=.*|Exec=$BIN_DIR/{FLUTTER_SLUG}|" "$SRC/{FLUTTER_SLUG}.desktop" > "$APPS_DIR/{FLUTTER_SLUG}.desktop"
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$APPS_DIR" || true
echo "Installed Steam Idle Automation (Flutter-Dart) to $APP_DIR"
echo "Run via your application menu or: $BIN_DIR/{FLUTTER_SLUG}"
"""

FLUTTER_UNINSTALL = f"""#!/usr/bin/env bash
set -euo pipefail
DATA="${{XDG_DATA_HOME:-$HOME/.local/share}}"
rm -rf "$DATA/{FLUTTER_SLUG}"
rm -f "$HOME/.local/bin/{FLUTTER_SLUG}" "$DATA/applications/{FLUTTER_SLUG}.desktop"
rm -f "$DATA/icons/hicolor/256x256/apps/{FLUTTER_SLUG}.png"
echo "Uninstalled Steam Idle Automation (Flutter-Dart) (settings in ~/Documents/Steam Idle Automation were kept)."
"""


def build_flutter_tar(version: str, arch: str, bundle: Path, out_dir: Path) -> Path:
    """``…-Flutter-Dart-linux-<arch>.tar.gz`` from a Flutter Linux release bundle."""
    for need in (FLUTTER_BIN, "steam_worker", "lib", "data"):
        if not (bundle / need).exists():
            raise SystemExit(f"Flutter bundle is missing {need}: {bundle}")
    name = f"SteamIdleAutomation-v{version}-Flutter-Dart-linux-{arch}"
    with tempfile.TemporaryDirectory() as tmp:
        pkg = Path(tmp) / name
        shutil.copytree(bundle, pkg, symlinks=True)
        shutil.copy2(ICON_PNG, pkg / "icon.png")
        (pkg / f"{FLUTTER_SLUG}.desktop").write_text(flutter_desktop_entry(), encoding="utf-8", newline="\n")
        _write_exec(pkg / "install.sh", FLUTTER_INSTALL)
        _write_exec(pkg / "uninstall.sh", FLUTTER_UNINSTALL)
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / f"{name}.tar.gz"
        with tarfile.open(out, "w:gz") as tf:
            tf.add(pkg, arcname=name)
    return out


SETUP_SH = r"""#!/usr/bin/env bash
# Steam Idle Automation – Linux Setup for both programs (unpacked by the .run file).
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="$(cat "$HERE/VERSION")"
ARCH="$(cat "$HERE/ARCH")"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
YES=0; WANT_PY=0; WANT_FL=0
for a in "$@"; do
  case "$a" in
    --yes|-y) YES=1 ;;
    --all) WANT_PY=1; WANT_FL=1 ;;
    --python) WANT_PY=1 ;;
    --flutter) WANT_FL=1 ;;
    -h|--help)
      echo "Steam Idle Automation $VERSION Setup ($ARCH)"
      echo "  --python / --flutter / --all   which program(s) to install"
      echo "  --yes                          no questions (closes running copies)"
      exit 0 ;;
  esac
done

machine="$(uname -m)"
case "$machine" in aarch64|arm64) machine=arm64 ;; esac
if [ "$machine" != "$ARCH" ]; then
  echo "This Setup is for Linux $ARCH, but this computer is $machine."
  echo "Please download the $machine Setup instead."
  exit 2
fi

GUI=0
if [ "$YES" = 0 ] && [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] && command -v zenity >/dev/null 2>&1; then GUI=1; fi

app_dir() { if [ "$1" = python ]; then echo "$DATA/steam-idle-automation"; else echo "$DATA/steam-idle-automation-flutter"; fi; }
exe_of() { if [ "$1" = python ]; then echo "SteamIdleAutomation"; else echo "steam_idle_preview"; fi; }
label() { if [ "$1" = python ]; then echo "Python-Tkinter"; else echo "Flutter-Dart"; fi; }

status_of() {  # new | update <old> | same | older-unknown
  local d; d="$(app_dir "$1")"
  if [ ! -x "$d/$(exe_of "$1")" ]; then echo "new"; return; fi
  if [ -f "$d/.sia-version" ]; then
    local old; old="$(cat "$d/.sia-version")"
    if [ "$old" = "$VERSION" ]; then echo "same"; else echo "update $old"; fi
  else
    echo "update ?"
  fi
}

describe() {
  local s; s="$(status_of "$1")"
  case "$s" in
    new) echo "new install ($VERSION)" ;;
    same) echo "installed $VERSION – reinstall" ;;
    "update ?") echo "update (older version) → $VERSION" ;;
    update*) echo "update ${s#update } → $VERSION" ;;
  esac
}

running() { pgrep -f "$(app_dir "$1")/$(exe_of "$1")" >/dev/null 2>&1; }

say() {
  local msg; msg="$(printf '%b' "$1")"
  if [ "$GUI" = 1 ]; then zenity --info --no-wrap --title "Steam Idle Automation Setup" --text "$msg" || true; else echo "$msg"; fi
}

echo "Steam Idle Automation $VERSION – Linux $ARCH"
echo "  Python-Tkinter: $(describe python)"
echo "  Flutter-Dart:   $(describe flutter)"

if [ "$WANT_PY" = 0 ] && [ "$WANT_FL" = 0 ]; then
  if [ "$YES" = 1 ]; then WANT_PY=1; WANT_FL=1
  elif [ "$GUI" = 1 ]; then
    pick="$(zenity --list --checklist --title "Steam Idle Automation $VERSION Setup" \
      --text "Linux $ARCH – which program(s) do you want?" --width 620 --height 260 \
      --column "" --column "Program" --column "What happens" \
      TRUE "Python-Tkinter" "$(describe python)" TRUE "Flutter-Dart" "$(describe flutter)" \
      --separator "|")" || exit 1
    case "|$pick|" in *"|Python-Tkinter|"*) WANT_PY=1 ;; esac
    case "|$pick|" in *"|Flutter-Dart|"*) WANT_FL=1 ;; esac
  else
    echo
    echo "  1) Python-Tkinter   2) Flutter-Dart   3) both (default)   q) cancel"
    read -r -p "Your choice: " c || c=q
    case "${c:-3}" in 1) WANT_PY=1 ;; 2) WANT_FL=1 ;; 3) WANT_PY=1; WANT_FL=1 ;; *) echo "Cancelled."; exit 1 ;; esac
  fi
fi
if [ "$WANT_PY" = 0 ] && [ "$WANT_FL" = 0 ]; then echo "Nothing selected."; exit 1; fi

ask_close() {
  [ "$YES" = 1 ] && return 0
  if [ "$GUI" = 1 ]; then
    zenity --question --title "Steam Idle Automation Setup" --text "$(label "$1") is running. Close it now?"
    return $?
  fi
  read -r -p "$(label "$1") is running. Close it now? [Y/n] " r || return 1
  case "${r:-y}" in n|N) return 1 ;; esac
  return 0
}

install_one() {
  local kind="$1" d; d="$(app_dir "$kind")"
  if running "$kind"; then
    if ask_close "$kind"; then
      pkill -f "$d/$(exe_of "$kind")" || true
      for _ in 1 2 3 4 5 6; do running "$kind" || break; sleep 1; done
      if running "$kind"; then pkill -9 -f "$d/$(exe_of "$kind")" || true; fi
    else
      echo "Skipped $(label "$kind") (still running)."; return 0
    fi
  fi
  echo "→ $(label "$kind"): $(describe "$kind")"
  bash "$HERE/$kind/install.sh"
  echo "$VERSION" > "$d/.sia-version"
  DONE="$DONE\n  ✓ $(label "$kind") $VERSION"
}

DONE=""
[ "$WANT_PY" = 1 ] && install_one python
[ "$WANT_FL" = 1 ] && install_one flutter
say "Steam Idle Automation $VERSION is ready:$DONE\n\nStart it from your application menu.\nSettings stay in ~/Documents/Steam Idle Automation."
"""

RUN_HEADER = """#!/bin/sh
# Steam Idle Automation {version} – Setup for Linux {arch} (both programs).
# Start:  sh {name}   (or chmod +x it and double-click / ./{name})
# Options: --python | --flutter | --all, --yes (no questions). Nothing needs root.
set -e
TMP="$(mktemp -d "${{TMPDIR:-/tmp}}/sia-setup.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT INT TERM
LINE=$(awk '/^__SIA_PAYLOAD_BELOW__$/ {{ print NR + 1; exit 0 }}' "$0")
tail -n +"$LINE" "$0" | tar -xz -C "$TMP"
bash "$TMP/setup/setup.sh" "$@"
exit $?
__SIA_PAYLOAD_BELOW__
"""


def _unpack_single_dir(tar_gz: Path, dest: Path) -> Path:
    """Unpacks a package tarball (one top folder) to ``dest`` and returns that folder."""
    with tarfile.open(tar_gz) as tf:
        tops = {m.name.split("/", 1)[0] for m in tf.getmembers()}
        if len(tops) != 1:
            raise SystemExit(f"{tar_gz.name}: expected one top folder, found {sorted(tops)}")
        tf.extractall(dest, filter="tar")
    return dest / tops.pop()


def build_setup(version: str, arch: str, python_tar: Path, flutter_tar: Path, out_dir: Path) -> Path:
    """``…-Linux-<arch>-Setup.run`` with both programs inside."""
    name = f"SteamIdleAutomation-v{version}-Linux-{arch}-Setup.run"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "setup"
        stage.mkdir()
        for kind, tar in (("python", python_tar), ("flutter", flutter_tar)):
            unpacked = _unpack_single_dir(tar, Path(tmp) / f"u_{kind}")
            if not (unpacked / "install.sh").is_file():
                raise SystemExit(f"{tar.name} has no install.sh")
            shutil.move(str(unpacked), stage / kind)
        (stage / "VERSION").write_text(version + "\n", encoding="utf-8")
        (stage / "ARCH").write_text(arch + "\n", encoding="utf-8")
        _write_exec(stage / "setup.sh", SETUP_SH)
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w:gz", compresslevel=9) as tf:
            tf.add(stage, arcname="setup")
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / name
        with out.open("wb") as fh:
            fh.write(RUN_HEADER.format(version=version, arch=arch, name=name).encode("utf-8"))
            fh.write(buf.getvalue())
        out.chmod(out.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return out


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("flutter-tar")
    f.add_argument("--version", required=True)
    f.add_argument("--arch", required=True, choices=["x86_64", "arm64"])
    f.add_argument("--bundle", required=True, type=Path)
    f.add_argument("--out", default=ROOT / "dist", type=Path)
    s = sub.add_parser("setup")
    s.add_argument("--version", required=True)
    s.add_argument("--arch", required=True, choices=["x86_64", "arm64"])
    s.add_argument("--python-tar", required=True, type=Path)
    s.add_argument("--flutter-tar", required=True, type=Path)
    s.add_argument("--out", default=ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    if a.cmd == "flutter-tar":
        print(build_flutter_tar(a.version, a.arch, a.bundle, a.out))
    else:
        print(build_setup(a.version, a.arch, a.python_tar, a.flutter_tar, a.out))


if __name__ == "__main__":
    os.umask(0o022)
    main()
