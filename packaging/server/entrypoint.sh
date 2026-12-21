#!/bin/bash
# Starts a virtual screen, the browser access to it, Steam, and then the server mode.
# Everything after the image name goes to "steam-idle serve", e.g. "playtime --slots 10".
#
#   VNC_PASSWORD   password of the browser window (6 to 8 characters; made up if you leave it out)
#   VNC=off        no browser window (only useful once you are signed in)
#   STEAM_ARGS     extra options for Steam (default: -silent)
#   SCREEN         size of the virtual screen (default: 1280x800x24)
set -u

say() { echo "$(date +%H:%M:%S)  [container] $*"; }

if [ ! -w "$HOME" ]; then
  say "The folder $HOME cannot be written. It must belong to user 1000: chown -R 1000:1000 <your folder>"
  exit 1
fi
if ! unshare --user true 2>/dev/null; then
  say "Steam needs user namespaces, and this container may not create them."
  say "Start it with: --security-opt seccomp=unconfined   (some hosts, such as Ubuntu 24.04, also need: --security-opt apparmor=unconfined)"
  exit 1
fi

rm -f /tmp/.X1-lock /tmp/.X11-unix/X1
Xvfb :1 -screen 0 "${SCREEN:-1280x800x24}" -nolisten tcp >/dev/null 2>&1 &
for _ in $(seq 50); do [ -S /tmp/.X11-unix/X1 ] && break; sleep 0.1; done
eval "$(dbus-launch --sh-syntax)"
openbox >/dev/null 2>&1 &

if [ "${VNC:-on}" != "off" ]; then
  mkdir -p "$HOME/.config/steam-idle-server" && chmod 700 "$HOME/.config/steam-idle-server"
  keep="$HOME/.config/steam-idle-server/vnc-password"
  if [ -z "${VNC_PASSWORD:-}" ]; then
    [ -s "$keep" ] || (umask 077; tr -dc 'a-km-z2-9' </dev/urandom | head -c 8 >"$keep")
    VNC_PASSWORD="$(cat "$keep")"
    say "Password of the browser window: $VNC_PASSWORD"
  fi
  if [ "${#VNC_PASSWORD}" -lt 6 ]; then
    say "VNC_PASSWORD needs at least 6 characters (only the first 8 count)."
    exit 1
  fi
  (umask 077; printf '%s\n' "$VNC_PASSWORD" >/tmp/.vnc-password)
  unset VNC_PASSWORD
  x11vnc -display :1 -passwdfile rm:/tmp/.vnc-password -forever -shared -localhost -rfbport 5900 -quiet \
    >/dev/null 2>&1 &
  websockify --web /usr/share/novnc 6080 127.0.0.1:5900 >/dev/null 2>&1 &
  say "Sign in to Steam in the browser: http://localhost:6080/vnc.html"
fi

steam_loop() {
  while :; do
    # shellcheck disable=SC2086  # several options are meant to be split
    /usr/games/steam ${STEAM_ARGS--silent} >"$HOME/.config/steam-idle-server/steam.log" 2>&1
    sleep 10
  done
}
mkdir -p "$HOME/.config/steam-idle-server"
steam_loop &
loop=$!

steam-idle serve --wait-steam 0 "$@" &
server=$!
trap 'kill -TERM "$server" 2>/dev/null' TERM INT
wait "$server"; code=$?
while kill -0 "$server" 2>/dev/null; do wait "$server"; code=$?; done  # a signal interrupts "wait"

kill "$loop" 2>/dev/null
timeout 15 /usr/games/steam -shutdown >/dev/null 2>&1
for _ in $(seq 20); do pgrep -x steam >/dev/null || break; sleep 0.5; done
exit "$code"
