"""The Linux Setup (v1.2.6): ONE self-extracting ``…-Linux-Setup.run`` (v1.6.0, before: one
file per processor) that carries the program for x86_64 and ARM64 and unpacks only what this
computer needs. On a desktop it opens the animated Setup window (``installer_ui/``, the same
one as on Windows). If that cannot start – no screen, no GTK 3, no graphics – it asks with
zenity or in the terminal as before. ``--yes`` installs without questions (used by CI).
All work is done by ``setup.sh``; the window calls it with ``--status`` and ``--engine python``.

It only touches the current user's home folder (no root needed). Until v2.2.8 it also
carried the Flutter program for the PC; an installed one is left alone.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import stat
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "packaging"))

import languages  # noqa: E402 - the language files, packaging/languages.py

UI_BIN = "sia_setup"
ARCHES = ("x86_64", "arm64")


def _write_exec(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


SETUP_SH = r"""#!/usr/bin/env bash
# Steam Idle Automation – Linux Setup (unpacked by the .run file).
# Next to it: VERSION, ARCH, LANGUAGES, DIALECTS, TEXTS, ui/ (Setup window) and python/ (the program) for this computer.
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="$(cat "$HERE/VERSION")"
ARCH="$(cat "$HERE/ARCH")"
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
YES=0; ASKED=0; CLASSIC=0; AUTOPILOT=0; STATUS=0; CLOSE=0; ENGINE=""; DESKTOP=keep; LANGUAGES=""; SPEAK=""
while [ $# -gt 0 ]; do
  case "$1" in
    --yes|-y) YES=1 ;;
    --all|--python) ASKED=1 ;;  # up to v2.2.8 there were two programs to choose from
    --flutter) echo "The Flutter program for the PC ended with v2.2.8, this Setup no longer carries it."; exit 2 ;;
    --desktop) DESKTOP=yes ;;
    --no-desktop) DESKTOP=no ;;
    --classic) CLASSIC=1 ;;
    --close) CLOSE=1 ;;
    --autopilot) AUTOPILOT=1 ;;
    --status) STATUS=1 ;;
    --engine) ENGINE="${2:-}"; [ $# -gt 1 ] && shift ;;
    --lang) SPEAK="${2:-}"; [ $# -gt 1 ] && shift ;;
    --languages) LANGUAGES="${2:-}"; [ $# -gt 1 ] && shift ;;
    -h|--help)
      echo "Steam Idle Automation $VERSION Setup (this computer: Linux $ARCH)"
      echo "  (no option)               opens the Setup window, or asks here without a desktop"
      echo "  --yes                     no questions"
      echo "  --close                   close the running program (default: its games keep running)"
      echo "  --desktop / --no-desktop  create / remove the desktop shortcut (default: as it is now)"
      echo "  --languages de,fr         which languages, or \"all\" (default: that of the system; English is always there)"
      echo "                            to choose from: $(cut -d'|' -f1 "$HERE/LANGUAGES" | tr '\n' ' ')"
      echo "  --lang de                 language of this Setup (default: that of the system)"
      echo "  --classic                 simple menu instead of the Setup window"
      exit 0 ;;
    *) echo "Unknown option: $1 (see --help)"; exit 2 ;;
  esac
  shift
done

SCREEN=0
if [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then SCREEN=1; fi
GUI=0
if [ "$YES" = 0 ] && [ "$SCREEN" = 1 ] && command -v zenity >/dev/null 2>&1; then GUI=1; fi

SLUG="steam-idle-automation"
APP_DIR="$DATA/$SLUG"
EXE="$APP_DIR/SteamIdleAutomation"
NAME="Steam Idle Automation"

installed_version() {  # empty = not installed, ? = installed, version unknown
  [ -x "$EXE" ] || return 0
  if [ -s "$APP_DIR/.sia-version" ]; then head -n 1 "$APP_DIR/.sia-version"; else echo "?"; fi
}

# ---- languages (v3.6.0): one file for each, LANGUAGES has code|own name|English name|locales ----
lang_codes() { cut -d'|' -f1 "$HERE/LANGUAGES"; }

system_language() {  # de_AT.UTF-8: is there a de_at, is there a de?
  local loc="${LC_ALL:-${LC_MESSAGES:-${LANG:-}}}" row code names
  loc="$(echo "${loc%%[.@]*}" | tr 'A-Z-' 'a-z_')"
  while [ -n "$loc" ]; do
    while IFS='|' read -r code _ _ names; do
      case ",$names," in *",$loc,"*) echo "$code"; return 0 ;; esac
    done < "$HERE/LANGUAGES"
    case "$loc" in *_*) loc="${loc%_*}" ;; *) return 0 ;; esac
  done
}

# ---- what this Setup says (v3.6.3): TEXTS has code|key|text, English steps in for a missing one ----
declare -A TEXT=()
load_texts() {
  local code key text want="$1"
  while IFS='|' read -r code key text; do
    if [ "$code" = "$want" ] || { [ "$code" = en ] && [ -z "${TEXT[$key]+x}" ]; }; then TEXT[$key]="$text"; fi
  done < "$HERE/TEXTS"
}

t() {  # t key name=value …: the text, {name} filled in
  local text="${TEXT[$1]:-$1}" pair; shift
  for pair in "$@"; do text="${text//"{${pair%%=*}}"/"${pair#*=}"}"; done
  printf '%b' "$text"
}

UI_LANG=""
for code in $(lang_codes); do
  if [ "$(echo "$code" | tr 'A-Z' 'a-z')" = "$(echo "$SPEAK" | tr 'A-Z_' 'a-z-')" ]; then UI_LANG="$code"; fi
done
[ -n "$UI_LANG" ] || UI_LANG="$(system_language)"
[ -n "$UI_LANG" ] || UI_LANG=en
load_texts "$UI_LANG"

is_yes() {  # Enter, y, yes, or the word of the language (its first letter is enough)
  local word="${TEXT[yes]:-yes}" first; first="${word:0:1}"
  case "$1" in ""|y|Y|yes|Yes|YES|"$word"|"${word,,}"|"$first"|"${first,,}") return 0 ;; esac
  return 1
}

describe() {
  local old; old="$(installed_version)"
  case "$old" in
    "") t new version="$VERSION" ;;
    "$VERSION") t same version="$VERSION" ;;
    "?") t old version="$VERSION" ;;
    *) t update old="$old" version="$VERSION" ;;
  esac
}

program_language() {  # the one chosen in the program
  sed -n 's/.*"language": *"\([A-Za-z-]*\)".*/\1/p' "$HOME/Documents/$NAME/config.json" 2>/dev/null | head -n 1
}

first_languages() {  # what an installation starts with, without a word from the user
  local code found=""
  for code in $(lang_codes); do
    [ -f "$APP_DIR/languages/$code.json" ] && found="$found $code"
  done
  if [ -n "$found" ]; then echo $found
  # before v3.6.0 every language was inside the program: nobody loses one without being asked
  elif [ -x "$EXE" ] && [ "$1" = silent ]; then echo $(lang_codes)
  else echo en "$(system_language)" "$(program_language)"; fi
}

known_languages() {  # "DE, fr xx" → "en,de,fr"
  local wish code out=en
  wish=" $(echo "$*" | tr 'A-Z,' 'a-z ') "
  for code in $(lang_codes); do
    [ "$code" = en ] && continue
    case "$wish" in *" all "*|*" $(echo "$code" | tr 'A-Z' 'a-z') "*) out="$out,$code" ;; esac
  done
  echo "$out"
}

removed_dialects() {  # v3.6.9, before copying: nobody is asked about dialects, but one that was removed in the program stays away
  local code
  [ -f "$APP_DIR/languages/en.json" ] || return 0  # no such folder yet: nothing was removed
  while read -r code; do
    [ ! -f "$APP_DIR/languages/$code.json" ] && grep -qs "\"code\": \"$code\"" "$APP_DIR/_internal/languages/offers.json" && echo "$code"
  done < "$HERE/DIALECTS"
  return 0
}

keep_languages() {  # after copying: the files that are not wanted go again; "$1" = removed_dialects
  local code
  for code in $1; do rm -f "$APP_DIR/languages/$code.json"; done
  for code in $(lang_codes); do
    case ",$LANGUAGES," in *",$code,"*) ;; *) rm -f "$APP_DIR/languages/$code.json" ;; esac
  done
  return 0
}

ask_languages() {
  local code name english rows=() answer
  if [ "$GUI" = 1 ]; then
    while IFS='|' read -r code name english _; do
      [ "$code" = en ] && continue
      case ",$LANGUAGES," in *",$code,"*) rows+=(TRUE) ;; *) rows+=(FALSE) ;; esac
      rows+=("$code" "$name" "$english")
    done < "$HERE/LANGUAGES"
    # closed or cancelled: the suggestion stays
    answer="$(zenity --list --checklist --separator=, --width 460 --height 560 --title "$NAME Setup" \
      --text "$(t which)" \
      --column "" --column "" --column "$(t language)" --column "" "${rows[@]}" 2>/dev/null)" || return 0
  else
    t list; echo
    while IFS='|' read -r code name english _; do printf '  %-6s %s (%s)\n' "$code" "$name" "$english"; done < "$HERE/LANGUAGES"
    read -r -p "$(t codes) [$LANGUAGES] " answer || answer=""
    [ -n "$answer" ] || return 0
  fi
  LANGUAGES="$(known_languages "$answer")"
}

# Processes of an installed program. The bridge an AI app keeps open (--mcp) does
# not count and is left alone, like in the Windows Setup.
pids_of() {
  local pid args
  for pid in $(pgrep -f "$(basename "$EXE")" 2>/dev/null); do
    args="$(tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null)" || continue
    case "$args" in *"$EXE"*) ;; *) continue ;; esac
    case " $args" in *" --mcp "*) continue ;; esac
    echo "$pid"
  done
}
running() { [ -n "$(pids_of)" ]; }

close_running() {
  local pids; pids="$(pids_of)"
  [ -n "$pids" ] || return 0
  kill $pids 2>/dev/null
  for _ in 1 2 3 4 5 6; do running || return 0; sleep 1; done
  pids="$(pids_of)"
  if [ -n "$pids" ]; then kill -9 $pids 2>/dev/null; sleep 1; fi
}

# ---- v1.7.3: update while the program runs ----
# The window shows the file Live-<pid> next to its folder. We leave a request, it lets go of its
# games, closes and waits; when the request is gone it starts again. The other side is
# src/steam_idle/setup_live.py (same names!).
LIVE_REQUEST=""
LIVE_DIR="$APP_DIR.sia-live"

live_window() {  # the one window that can be updated while it runs, else nothing
  local pid args found=""
  [ "$CLOSE" = 0 ] || return 0
  for pid in $(pids_of); do
    args=" $(tr '\0' ' ' < "/proc/$pid/cmdline" 2>/dev/null)"
    case "$args" in
      *" --worker "*) continue ;;             # a running game
      *" --cli "*|*" --apply-update "*|*" --update-"*) return 0 ;;
    esac
    [ -z "$found" ] || return 0                # two windows: too crowded
    found="$pid"
  done
  if [ -n "$found" ] && [ -e "$LIVE_DIR/Live-$found" ]; then echo "$found"; fi
}

live_end() {  # the files are in place (or never will be): the program comes back
  if [ -n "$LIVE_REQUEST" ]; then rm -f "${LIVE_REQUEST:?}"; fi
  LIVE_REQUEST=""
}

live_begin() {  # true: the window waits, its games run on, nothing has to be closed
  local pid dir token i
  pid="$(live_window)"
  [ -n "$pid" ] || return 1
  dir="$LIVE_DIR"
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
        t live name="$NAME"; echo
        return 0
      fi
      [ -e "$dir/Heard-$pid-$token" ] && kill -0 "$pid" 2>/dev/null || break
      sleep 0.2
    done
  fi
  rm -f "$dir/request.json.tmp"
  live_end
  t no_answer name="$NAME"; echo
  return 1
}
trap live_end EXIT
trap 'exit 130' HUP INT TERM

desktop_file() {
  local d; d="$(xdg-user-dir DESKTOP 2>/dev/null)"
  # xdg-user-dir answers with the home folder itself when there is no desktop folder
  if [ -z "$d" ] || [ "${d%/}" = "${HOME%/}" ]; then d="$HOME/Desktop"; fi
  echo "$d/$SLUG.desktop"
}

set_desktop() {  # yes|no|keep
  local file src; file="$(desktop_file)"; src="$DATA/applications/$SLUG.desktop"
  if [ "$1" = no ]; then rm -f "${file:?}"; return 0; fi
  if [ "$1" = keep ] && [ ! -e "$file" ]; then return 0; fi
  if [ ! -f "$src" ]; then return 0; fi
  mkdir -p "$(dirname "$file")" && cp "$src" "$file" && chmod u+x "$file" || return 0
  # GNOME only starts a desktop file that is marked as trusted
  if command -v gio >/dev/null 2>&1; then gio set "$file" metadata::trusted true >/dev/null 2>&1; fi
  return 0
}

# ---- used by the Setup window (installer_ui/lib/backend_linux.dart) ----
if [ "$STATUS" = 1 ]; then
  r=0; running && r=1
  s=0; [ -e "$(desktop_file)" ] && s=1
  l=0; [ -n "$(live_window)" ] && l=1
  bytes=$(( $(du -sk "$HERE/python" | cut -f1) * 1024 ))
  langs="$(known_languages "${LANGUAGES:-$(first_languages ask)}")"
  echo "python|$(installed_version)|$APP_DIR|$r|$s|$bytes|$(find "$HERE/python" ! -type d | wc -l)|$l|$langs"
  exit 0
fi
if [ -n "$ENGINE" ]; then
  if [ "$ENGINE" != python ]; then echo "Unknown program: $ENGINE"; exit 2; fi
  LANGUAGES="$(known_languages "${LANGUAGES:-$(first_languages silent)}")"
  if live_begin; then echo "@phase handover"
  elif running; then echo "@phase close"; close_running; fi
  echo "@phase copy"
  gone="$(removed_dialects)"
  SIA_COPY_VERBOSE=1 bash "$HERE/python/install.sh" || exit 1
  keep_languages "$gone"
  echo "@phase register"
  echo "$VERSION" > "$APP_DIR/.sia-version" || exit 1
  set_desktop "$DESKTOP"
  exit 0
fi

# ---- the animated Setup window ----
UI="$HERE/ui/sia_setup"
ui_problems() {  # a missing library (GTK 3) or a too old system shows up as "not found"
  # The plugin libraries only know the folder of the computer that built them. In the window the
  # program has loaded Flutter before them, for ldd the folder has to be named.
  LD_LIBRARY_PATH="$HERE/ui/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" ldd "$UI" "$HERE"/ui/lib/*.so 2>&1 | grep "not found"
}

run_ui() {  # 0 = finished, 3 = the installation failed, 10 = cancelled, anything else: the window did not work
  local pid ready="$HERE/ui.ready" a=x64
  [ "$ARCH" = arm64 ] && a=arm64
  set -- --payload "$HERE" --version "$VERSION" --arch "$a" --ready "$ready" --lang "$UI_LANG"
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
    t no_window; echo; ui_problems; exit 1
  fi
  run_ui; rc=$?
  cat "$HERE/ui.log"
  exit "$rc"
fi
if [ "$YES$CLASSIC$ASKED" = 000 ] && [ "$SCREEN" = 1 ] && [ -x "$UI" ] && [ -z "$(ui_problems)" ]; then
  echo "Steam Idle Automation $VERSION – $(t opening)"
  run_ui; rc=$?
  case "$rc" in
    0) exit 0 ;;
    3) t failed; echo; exit 1 ;;  # the window has said why
    10) t cancelled; echo; exit 1 ;;
  esac
  t goes_on; echo
fi

# ---- simple questions (zenity or text) and --yes ----

say() {
  if [ "$GUI" = 1 ]; then zenity --info --no-wrap --title "Steam Idle Automation Setup" --text "$1" || true; else echo "$1"; fi
}

echo "Steam Idle Automation $VERSION – Linux $ARCH"
echo "  $(describe)"

ask=silent; [ "$YES$ASKED" = 00 ] && ask=ask
given="$LANGUAGES"
LANGUAGES="$(known_languages "${LANGUAGES:-$(first_languages $ask)}")"
if [ "$ask" = ask ]; then
  if [ "$GUI" = 1 ]; then
    zenity --question --title "Steam Idle Automation $VERSION Setup" \
      --text "Linux $ARCH: $(describe)\n\n$(t now)" || { t cancelled; echo; exit 1; }
  else
    read -r -p "$(t now) [Y/n] " c || c=n
    is_yes "$c" || { t cancelled; echo; exit 1; }
  fi
  [ -n "$given" ] || ask_languages
fi
echo "$(t win_languages_memo) $LANGUAGES"

ask_close() {
  [ "$YES" = 1 ] && return 0
  if [ "$GUI" = 1 ]; then
    zenity --question --title "Steam Idle Automation Setup" --text "$(t close name="$NAME")"
    return $?
  fi
  read -r -p "$(t close name="$NAME") [Y/n] " r || return 1
  is_yes "$r"
}

if live_begin; then :
elif running; then
  if ! ask_close; then say "$(t unchanged name="$NAME")"; exit 1; fi
  close_running
fi
gone="$(removed_dialects)"
if ! bash "$HERE/python/install.sh" || ! echo "$VERSION" > "$APP_DIR/.sia-version"; then
  live_end
  say "$(t failed)"; exit 1
fi
keep_languages "$gone"
set_desktop "$DESKTOP"
live_end
say "$(t ready version="$VERSION")"
"""

RUN_HEADER = """#!/bin/sh
# Steam Idle Automation {version} – Setup for Linux ({arches}).
# Start:  sh {name}   (or chmod +x it and double-click / ./{name})
# Opens a Setup window; without a desktop it asks in the terminal.
# Options: --yes (no questions), --help. Nothing needs root.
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


def language_list() -> str:
    """v3.6.0: ``code|own name|English name|locales`` for each file in ``languages``, for setup.sh. Dialects are not in it (v3.6.9)."""
    rows = [row for row in languages.catalog() if row["code"] in languages.setup_codes()]
    return "".join("|".join((row["code"], row["name"], row["english"], ",".join(sorted(
        {name.lower().replace("-", "_") for name in languages.setup_locales(row["code"]) if re.fullmatch(r"[A-Za-z_-]+", name)})))) + "\n" for row in rows)


def _arch_payload(version: str, arch: str, python_tar: Path, ui: Path | None, tmp: Path) -> Path:
    """``<arch>.tar.gz``: setup.sh, the program and the Setup window for one processor."""
    work = tmp / arch
    stage = work / "setup"
    stage.mkdir(parents=True)
    unpacked = _unpack_single_dir(python_tar, work / "u_python")
    if not (unpacked / "install.sh").is_file():
        raise SystemExit(f"{python_tar.name} has no install.sh")
    shutil.move(str(unpacked), stage / "python")
    if ui is not None:
        # the folder from "flutter build linux", or that folder as .tar.gz from another machine
        src = ui if ui.is_dir() else _unpack_single_dir(ui, work / "u_ui")
        for need in (UI_BIN, "lib", "data"):
            if not (src / need).exists():
                raise SystemExit(f"Setup window is missing {need}: {ui}")
        shutil.copytree(src, stage / "ui", symlinks=True)
    (stage / "VERSION").write_text(version + "\n", encoding="utf-8")
    (stage / "ARCH").write_text(arch + "\n", encoding="utf-8")
    (stage / "LANGUAGES").write_text(language_list(), encoding="utf-8", newline="\n")
    (stage / "TEXTS").write_text(languages.terminal_texts(), encoding="utf-8", newline="\n")
    (stage / "DIALECTS").write_text("".join(f"{code}\n" for code in languages.dialects()), encoding="utf-8", newline="\n")
    _write_exec(stage / "setup.sh", SETUP_SH)
    out = tmp / f"{arch}.tar.gz"
    with tarfile.open(out, mode="w:gz", compresslevel=9) as tf:
        tf.add(stage, arcname="setup")
    return out


def build_setup(version: str, parts: dict[str, tuple[Path, Path | None]], out_dir: Path) -> Path:
    """``…-Linux-Setup.run``; ``parts``: processor → (program tarball, Setup window)."""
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
    s = sub.add_parser("setup")
    s.add_argument("--version", required=True)
    s.add_argument("--part", required=True, nargs=3, action="append",
                   metavar=("ARCH", "PYTHON_TAR", "UI"),
                   help="once per processor; UI = the built Setup window, folder or .tar.gz")
    s.add_argument("--out", default=languages.ROOT / "dist", type=Path)
    a = p.parse_args(argv)
    parts = {arch: (Path(py), Path(ui)) for arch, py, ui in a.part}
    print(build_setup(a.version, parts, a.out))


if __name__ == "__main__":
    os.umask(0o022)
    main()
