#!/bin/bash
# Tests the server image: packaging/server/smoke.sh IMAGE
# Nobody can sign in to Steam here, so this checks everything up to that point: screen, browser
# access, Steam's own installation question, server mode, command line, clean end.
set -euo pipefail
image="$1"
name="sia-smoke-$$"
trap 'docker logs "$name" 2>&1 | tail -20; docker rm -f "$name" >/dev/null 2>&1' EXIT

echo "== without the needed option it explains itself"
if out="$(docker run --rm "$image" none 2>&1)"; then
  echo "(this host allows user namespaces anyway)"
else
  grep -q "seccomp=unconfined" <<<"$out" || { echo "$out"; exit 1; }
fi

echo "== the way compose.yml starts it"
extra=()
docker run --rm --security-opt seccomp=unconfined --entrypoint unshare "$image" --user true 2>/dev/null \
  || extra=(--security-opt apparmor=unconfined)
echo "extra options on this host: ${extra[*]:-none}"
docker run -d --name "$name" -p 127.0.0.1:16080:6080 --shm-size 1g --cap-drop ALL \
  --security-opt no-new-privileges --security-opt seccomp=unconfined "${extra[@]}" "$image" none >/dev/null
for _ in $(seq 60); do
  docker exec "$name" steam-idle status --json 2>/dev/null | grep -q '"steam": "\(no_library\|not_running\|logged_out\)"' && break
  sleep 1
done
docker exec "$name" steam-idle status | tee /dev/stderr | grep -q "server mode"
curl -fsS -o /dev/null http://127.0.0.1:16080/vnc.html
docker exec "$name" sh -c 'pgrep -f "steam|zenity" >/dev/null'
[ "$(docker exec "$name" id -u)" = 1000 ]

echo "== clean end"
docker stop -t 45 "$name" >/dev/null
[ "$(docker inspect "$name" --format '{{.State.ExitCode}}')" = 0 ]
docker logs "$name" 2>&1 | grep -q "Stopped\."
echo "server image OK"
