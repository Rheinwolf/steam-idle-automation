"""Linux packages of the Flutter edition and the Linux combo Setup (v3.6.9).

* ``flutter-tar``: the Flutter Linux bundle (``flutter build linux`` plus the
  ``steam_worker`` helper) as ``…-Flutter-Dart-linux-<arch>.tar.gz`` with its own
  ``install.sh`` / ``uninstall.sh`` – the same layout as the Python tarball.
* ``setup``: ONE self-extracting ``…-Linux-Setup.run`` (v4.0.3, before: one file per
  processor) that carries both programs for x86_64 and ARM64 and unpacks only what
  this computer needs. On a desktop it opens the animated Setup window
  (``installer_ui/``, the same one as on Windows). If that cannot start – no screen,
  no GTK 3, no graphics – it asks with zenity checkboxes or a text menu as before.
  ``--yes --all`` / ``--python`` / ``--flutter`` install without questions (used by CI).
  All work is done by ``setup.sh``; the window calls it with ``--status`` and
  ``--engine <program>``.

Both only touch the current user's home folder (no root needed).
"""
from __future__ import annotations

import argparse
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
UI_BIN = "sia_setup"
ARCHES = ("x86_64", "arm64")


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
cp -a ${{SIA_COPY_VERBOSE:+-v}} "$SRC/." "$APP_DIR/"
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
DESK="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
rm -f "${{DESK:-$HOME/Desktop}}/{FLUTTER_SLUG}.desktop" "$HOME/Desktop/{FLUTTER_SLUG}.desktop"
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
# Next to it: VERSION, ARCH, ui/ (Setup window), python/ and flutter/ for this computer.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="$(cat "$HERE/VERSION")"
ARCH="$(cat "$HERE/ARCH")"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
YES=0; WANT_PY=0; WANT_FL=0; CLASSIC=0; AUTOPILOT=0; STATUS=0; CLOSE=0; ENGINE=""; DESKTOP=keep
while [ $# -gt 0 ]; do
  case "$1" in
    --yes|-y) YES=1 ;;
    --all) WANT_PY=1; WANT_FL=1 ;;
    --python) WANT_PY=1 ;;
    --flutter) WANT_FL=1 ;;
    --desktop) DESKTOP=yes ;;
    --no-desktop) DESKTOP=no ;;
    --classic) CLASSIC=1 ;;
    --close) CLOSE=1 ;;
    --autopilot) AUTOPILOT=1 ;;
    --status) STATUS=1 ;;
    --engine) ENGINE="${2:-}"; [ $# -gt 1 ] && shift ;;
    -h|--help)
      echo "Steam Idle Automation $VERSION Setup (this computer: Linux $ARCH)"
      echo "  (no option)                    opens the Setup window, or asks here without a desktop"
      echo "  --python / --flutter / --all   which program(s) to install"
      echo "  --yes                          no questions"
      echo "  --close                        close running programs (default: their games keep running)"
      echo "  --desktop / --no-desktop       create / remove the desktop shortcut (default: as it is now)"
      echo "  --classic                      simple menu instead of the Setup window"
      exit 0 ;;
    *) echo "Unknown option: $1 (see --help)"; exit 2 ;;
  esac
  shift
done

SCREEN=0
if [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then SCREEN=1; fi
GUI=0
if [ "$YES" = 0 ] && [ "$SCREEN" = 1 ] && command -v zenity >/dev/null 2>&1; then GUI=1; fi

slug_of() { if [ "$1" = python ]; then echo "steam-idle-automation"; else echo "steam-idle-automation-flutter"; fi; }
app_dir() { echo "$DATA/$(slug_of "$1")"; }
exe_of() { if [ "$1" = python ]; then echo "SteamIdleAutomation"; else echo "steam_idle_preview"; fi; }
label() { if [ "$1" = python ]; then echo "Python-Tkinter"; else echo "Flutter-Dart"; fi; }

installed_version() {  # empty = not installed, ? = installed, version unknown
  local d; d="$(app_dir "$1")"
  [ -x "$d/$(exe_of "$1")" ] || return 0
  if [ -s "$d/.sia-version" ]; then head -n 1 "$d/.sia-version"; else echo "?"; fi
}

describe() {
  local old; old="$(installed_version "$1")"
  case "$old" in
    "") echo "new install ($VERSION)" ;;
    "$VERSION") echo "installed $VERSION – reinstall" ;;
    "?") echo "update (older version) → $VERSION" ;;
    *) echo "update $old → $VERSION" ;;
  esac
}

# Processes of an installed program. The bridge an AI app keeps open (--mcp) does
# not count and is left alone, like in the Windows Setup.
pids_of() {
  local path pid args
  path="$(app_dir "$1")/$(exe_of "$1")"
  for pid in $(pgrep -f "$(exe_of "$1")" 2>/dev/null); do
    args="$(tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null)" || continue
    case "$args" in *"$path"*) ;; *) continue ;; esac
    case " $args" in *" --mcp "*) continue ;; esac
    echo "$pid"
  done
}
running() { [ -n "$(pids_of "$1")" ]; }

close_running() {
  local pids; pids="$(pids_of "$1")"
  [ -n "$pids" ] || return 0
  kill $pids 2>/dev/null
  for _ in 1 2 3 4 5 6; do running "$1" || return 0; sleep 1; done
  pids="$(pids_of "$1")"
  if [ -n "$pids" ]; then kill -9 $pids 2>/dev/null; sleep 1; fi
}

# ---- v4.1.6: update while the program runs ----
# The window shows the file Live-<pid> next to its folder. We leave a request, it lets go of its
# games, closes and waits; when the request is gone it starts again. The other side is
# src/steam_idle/setup_live.py and flutter_preview/lib/core/setup_live.dart (same names!).
LIVE_REQUEST=""
live_dir() { echo "$(app_dir "$1").sia-live"; }

live_window() {  # the one window that can be updated while it runs, else nothing
  local pid args found=""
  [ "$CLOSE" = 0 ] || return 0
  for pid in $(pids_of "$1"); do
    args=" $(tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null)"
    case "$args" in
      *" --worker "*) continue ;;             # a running game
      *" --cli "*|*" --apply-update "*|*" --update-"*) return 0 ;;
    esac
    [ -z "$found" ] || return 0                # two windows: too crowded
    found="$pid"
  done
  if [ -n "$found" ] && [ -e "$(live_dir "$1")/Live-$found" ]; then echo "$found"; fi
}

live_end() {  # the files are in place (or never will be): the program comes back
  if [ -n "$LIVE_REQUEST" ]; then rm -f "${LIVE_REQUEST:?}"; fi
  LIVE_REQUEST=""
}

live_begin() {  # true: the window waits, its games run on, nothing has to be closed
  local pid dir token i
  pid="$(live_window "$1")"
  [ -n "$pid" ] || return 1
  dir="$(live_dir "$1")"
  token="$(date +%Y%m%d%H%M%S)$$"
  LIVE_REQUEST="$dir/request.json"
  if printf '{"pid":%s,"token":"%s","v":1,"version":"%s"}\n' "$$" "$token" "$VERSION" > "$LIVE_REQUEST.tmp" 2>/dev/null &&
     mv -f "$LIVE_REQUEST.tmp" "$LIVE_REQUEST" 2>/dev/null; then
    for ((i = 0; i < 75; i++)); do              # up to 15 s: heard?
      [ -e "$dir/Heard-$pid-$token" ] && break
      sleep 0.2
    done
    for ((i = 0; i < 450; i++)); do             # up to 90 s: ready? (shown before "heard" goes away)
      if [ -e "$dir/Ready-$pid-$token" ]; then
        echo "The games of $(label "$1") keep running, its window comes back by itself."
        return 0
      fi
      [ -e "$dir/Heard-$pid-$token" ] && kill -0 "$pid" 2>/dev/null || break
      sleep 0.2
    done
  fi
  rm -f "$dir/request.json.tmp"
  live_end
  echo "$(label "$1") did not answer, it is closed as before."
  return 1
}
trap live_end EXIT
trap 'exit 130' HUP INT TERM

desktop_file() {
  local d; d="$(xdg-user-dir DESKTOP 2>/dev/null)"
  # xdg-user-dir answers with the home folder itself when there is no desktop folder
  if [ -z "$d" ] || [ "${d%/}" = "${HOME%/}" ]; then d="$HOME/Desktop"; fi
  echo "$d/$(slug_of "$1").desktop"
}

set_desktop() {  # <program> yes|no|keep
  local file src; file="$(desktop_file "$1")"; src="$DATA/applications/$(slug_of "$1").desktop"
  if [ "$2" = no ]; then rm -f "${file:?}"; return 0; fi
  if [ "$2" = keep ] && [ ! -e "$file" ]; then return 0; fi
  if [ ! -f "$src" ]; then return 0; fi
  mkdir -p "$(dirname "$file")" && cp "$src" "$file" && chmod u+x "$file" || return 0
  # GNOME only starts a desktop file that is marked as trusted
  if command -v gio >/dev/null 2>&1; then gio set "$file" metadata::trusted true >/dev/null 2>&1; fi
  return 0
}

# ---- used by the Setup window (installer_ui/lib/backend_linux.dart) ----
if [ "$STATUS" = 1 ]; then
  for k in python flutter; do
    r=0; running "$k" && r=1
    s=0; [ -e "$(desktop_file "$k")" ] && s=1
    l=0; [ -n "$(live_window "$k")" ] && l=1
    bytes=$(( $(du -sk "$HERE/$k" | cut -f1) * 1024 ))
    echo "$k|$(installed_version "$k")|$(app_dir "$k")|$r|$s|$bytes|$(find "$HERE/$k" ! -type d | wc -l)|$l"
  done
  exit 0
fi
if [ -n "$ENGINE" ]; then
  case "$ENGINE" in python|flutter) ;; *) echo "Unknown program: $ENGINE"; exit 2 ;; esac
  if live_begin "$ENGINE"; then echo "@phase handover"
  elif running "$ENGINE"; then echo "@phase close"; close_running "$ENGINE"; fi
  echo "@phase copy"
  SIA_COPY_VERBOSE=1 bash "$HERE/$ENGINE/install.sh" || exit 1
  echo "@phase register"
  echo "$VERSION" > "$(app_dir "$ENGINE")/.sia-version" || exit 1
  set_desktop "$ENGINE" "$DESKTOP"
  exit 0
fi

# ---- the animated Setup window ----
UI="$HERE/ui/sia_setup"
ui_problems() {  # a missing library (GTK 3) or a too old system shows up as "not found"
  # The plugin libraries only know the folder of the computer that built them. In the window the
  # program has loaded Flutter before them, for ldd the folder has to be named.
  LD_LIBRARY_PATH="$HERE/ui/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" ldd "$UI" "$HERE"/ui/lib/*.so 2>&1 | grep "not found"
}

run_ui() {  # 0 = finished, 10 = cancelled, anything else: the window did not work
  local pid ready="$HERE/ui.ready" a=x64
  [ "$ARCH" = arm64 ] && a=arm64
  set -- --payload "$HERE" --version "$VERSION" --arch "$a" --ready "$ready"
  [ "$AUTOPILOT" = 1 ] && set -- "$@" --autopilot
  "$UI" "$@" > "$HERE/ui.log" 2>&1 &
  pid=$!
  for _ in $(seq 1 100); do  # up to 20 s for the first picture
    [ -e "$ready" ] && break
    kill -0 "$pid" 2>/dev/null || break
    sleep 0.2
  done
  if [ ! -e "$ready" ] && kill -0 "$pid" 2>/dev/null; then
    kill -9 "$pid" 2>/dev/null
    wait "$pid" 2>/dev/null
    return 99
  fi
  wait "$pid"
}

if [ "$AUTOPILOT" = 1 ]; then  # CI: the window installs by itself, no way around it
  if [ "$SCREEN" = 0 ] || [ ! -x "$UI" ] || [ -n "$(ui_problems)" ]; then
    echo "The Setup window cannot start here."; ui_problems; exit 1
  fi
  run_ui; rc=$?
  cat "$HERE/ui.log"
  exit "$rc"
fi
if [ "$YES$CLASSIC$WANT_PY$WANT_FL" = 0000 ] && [ "$SCREEN" = 1 ] && [ -x "$UI" ] && [ -z "$(ui_problems)" ]; then
  echo "Steam Idle Automation $VERSION – opening the Setup window …"
  run_ui; rc=$?
  case "$rc" in
    0) exit 0 ;;
    10) echo "Cancelled."; exit 1 ;;
  esac
  echo "The Setup window could not be shown, here is the simple menu instead."
fi

# ---- simple menu (zenity or text) and --yes ----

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

FAILED=0
install_one() {
  local kind="$1"
  if live_begin "$kind"; then :
  elif running "$kind"; then
    if ask_close "$kind"; then
      close_running "$kind"
    else
      echo "Skipped $(label "$kind") (still running)."; return 0
    fi
  fi
  echo "→ $(label "$kind"): $(describe "$kind")"
  if ! bash "$HERE/$kind/install.sh" || ! echo "$VERSION" > "$(app_dir "$kind")/.sia-version"; then
    DONE="$DONE\n  ✗ $(label "$kind"): failed"; FAILED=1; live_end; return 0
  fi
  set_desktop "$kind" "$DESKTOP"
  live_end
  DONE="$DONE\n  ✓ $(label "$kind") $VERSION"
}

DONE=""
[ "$WANT_PY" = 1 ] && install_one python
[ "$WANT_FL" = 1 ] && install_one flutter
if [ "$FAILED" = 1 ]; then say "Not everything worked:$DONE"; exit 1; fi
say "Steam Idle Automation $VERSION is ready:$DONE\n\nStart it from your application menu.\nSettings stay in ~/Documents/Steam Idle Automation."
"""

RUN_HEADER = """#!/bin/sh
# Steam Idle Automation {version} – Setup for Linux (both programs, {arches}).
# Start:  sh {name}   (or chmod +x it and double-click / ./{name})
# Opens a Setup window; without a desktop it asks in the terminal.
# Options: --python | --flutter | --all, --yes (no questions), --help. Nothing needs root.
set -e
M="$(uname -m)"
case "$M" in amd64) M=x86_64 ;; aarch64) M=arm64 ;; esac
case " {arches} " in
  *" $M "*) ;;
  *) echo "This Setup is for Linux {arches}, but this computer is $M."; exit 2 ;;
esac
TMP="$(mktemp -d "${{TMPDIR:-/tmp}}/sia-setup.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT INT TERM
LINE=$(awk '/^__SIA_PAYLOAD_BELOW__$/ {{ print NR + 1; exit 0 }}' "$0")
# only the part for this computer's processor
tail -n +"$LINE" "$0" | tar -xOf - "$M.tar.gz" | tar -xzf - -C "$TMP"
rc=0
bash "$TMP/setup/setup.sh" "$@" || rc=$?
exit "$rc"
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


def _arch_payload(version: str, arch: str, python_tar: Path, flutter_tar: Path, ui: Path | None, tmp: Path) -> Path:
    """``<arch>.tar.gz``: setup.sh, both programs and the Setup window for one processor."""
    work = tmp / arch
    stage = work / "setup"
    stage.mkdir(parents=True)
    for kind, tar in (("python", python_tar), ("flutter", flutter_tar)):
        unpacked = _unpack_single_dir(tar, work / f"u_{kind}")
        if not (unpacked / "install.sh").is_file():
            raise SystemExit(f"{tar.name} has no install.sh")
        shutil.move(str(unpacked), stage / kind)
    if ui is not None:
        # the folder from "flutter build linux", or that folder as .tar.gz from another machine
        src = ui if ui.is_dir() else _unpack_single_dir(ui, work / "u_ui")
        for need in (UI_BIN, "lib", "data"):
            if not (src / need).exists():
                raise SystemExit(f"Setup window is missing {need}: {ui}")
        shutil.copytree(src, stage / "ui", symlinks=True)
    (stage / "VERSION").write_text(version + "\n", encoding="utf-8")
    (stage / "ARCH").write_text(arch + "\n", encoding="utf-8")
    _write_exec(stage / "setup.sh", SETUP_SH)
    out = tmp / f"{arch}.tar.gz"
    with tarfile.open(out, mode="w:gz", compresslevel=9) as tf:
        tf.add(stage, arcname="setup")
    return out


def build_setup(version: str, parts: dict[str, tuple[Path, Path, Path | None]], out_dir: Path) -> Path:
    """``…-Linux-Setup.run``; ``parts``: processor → (Python tarball, Flutter tarball, Setup window)."""
    name = f"SteamIdleAutomation-v{version}-Linux-Setup.run"
    arches = [a for a in ARCHES if a in parts]
    if not arches or len(arches) != len(parts):
        raise SystemExit(f"unknown processor in {sorted(parts)}")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / name
    with tempfile.TemporaryDirectory() as tmp:
        payloads = [_arch_payload(version, a, *parts[a], Path(tmp)) for a in arches]
        with out.open("wb") as fh:
            fh.write(RUN_HEADER.format(version=version, arches=" ".join(arches), name=name).encode("utf-8"))
            # the parts are compressed already, so the outer archive is a plain tar
            with tarfile.open(fileobj=fh, mode="w|") as tf:
                for payload in payloads:
                    tf.add(payload, arcname=payload.name)
    out.chmod(out.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return out


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("flutter-tar")
    f.add_argument("--version", required=True)
    f.add_argument("--arch", required=True, choices=ARCHES)
    f.add_argument("--bundle", required=True, type=Path)
    f.add_argument("--out", default=ROOT / "dist", type=Path)
    s = sub.add_parser("setup")
    s.add_argument("--version", required=True)
    s.add_argument("--part", required=True, nargs=4, action="append",
                   metavar=("ARCH", "PYTHON_TAR", "FLUTTER_TAR", "UI"),
                   help="once per processor; UI = the built Setup window, folder or .tar.gz")
    s.add_argument("--out", default=ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    if a.cmd == "flutter-tar":
        print(build_flutter_tar(a.version, a.arch, a.bundle, a.out))
    else:
        parts = {arch: (Path(py), Path(fl), Path(ui)) for arch, py, fl, ui in a.part}
        print(build_setup(a.version, parts, a.out))


if __name__ == "__main__":
    os.umask(0o022)
    main()
