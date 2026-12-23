#!/bin/bash
# Diagnosis only, not for merging. Round 2: does a window opened and closed at import time crash the next one?
py="$1"; export PYTHONFAULTHANDLER=1 PYTHONPATH="$PWD/src:$PWD/tests"
many() {
  local name="$1" n="$2" bad=0; shift 2
  for i in $(seq "$n"); do
    "$@" > /tmp/o.txt 2>&1; rc=$?
    if [ $rc -ne 0 ]; then bad=$((bad+1)); [ $bad -le 1 ] && { echo "--- $name try $i rc=$rc"; tail -30 /tmp/o.txt; }; fi
  done
  echo "RESULT $name: $bad of $n failed"
}
body='
from tkinter import ttk
r = tk.Tk(); f = ttk.Frame(r); f.pack(fill="x")
for i in range(5): ttk.Button(f, text=f"B {i}").pack(side="left")
for w in (1100, 300, 1100):
    r.geometry(f"{w}x300")
    for _ in range(5): r.update()
r.destroy()'
printf 'import tkinter as tk\nq = tk.Tk(); q.destroy()\n%s\n' "$body" > /tmp/two.py
printf 'import tkinter as tk\nq = tk.Tk(); q.update(); q.destroy()\n%s\n' "$body" > /tmp/two_seen.py
printf 'import tkinter as tk\n%s\n' "$body" > /tmp/one.py
K=(-m unittest discover -s tests -k test_every_button_stays_whole)
many "one window" 15 "$py" /tmp/one.py
many "unseen window first, then a second" 15 "$py" /tmp/two.py
many "seen window first, then a second" 15 "$py" /tmp/two_seen.py
many "all test files loaded, only this test, before" 10 "$py" "${K[@]}"
git apply packaging/diag/tkfix.diff
many "all test files loaded, only this test, with the fix" 10 "$py" "${K[@]}"
echo "== all tests with the fix"; "$py" -m unittest discover -s tests -v > /tmp/all.txt 2>&1; echo "rc=$?"; grep -E "^(FAIL|ERROR|Ran|OK|FAILED)|Fatal" /tmp/all.txt; tail -60 /tmp/all.txt
sleep 15; echo "== crash reports"
for f in $(ls -t ~/Library/Logs/DiagnosticReports/*.ips 2>/dev/null | head -2); do echo "## $f"; "$py" - "$f" <<'P'
import json, sys
d = json.loads(open(sys.argv[1]).read().split("\n", 1)[1]); im = d["usedImages"]
print(d.get("exception"), d.get("asi"))
for fr in d["threads"][d["faultingThread"]]["frames"][:35]: print("  ", im[fr["imageIndex"]].get("name"), fr.get("symbol"), fr.get("symbolLocation"))
P
done
