#!/bin/bash
# Diagnosis only, not for merging: how often and where does Tk crash on a Mac?
py="$1"; export PYTHONFAULTHANDLER=1 PYTHONPATH="$PWD/src:$PWD/tests"
"$py" -c "import tkinter as t; r=t.Tk(); print('patchlevel', r.tk.call('info','patchlevel'), r.tk.call('tk','windowingsystem')); r.destroy()"
many() { # name, times, command...
  local name="$1" n="$2" bad=0; shift 2
  for i in $(seq "$n"); do
    "$@" > "/tmp/o.txt" 2>&1; rc=$?
    if [ $rc -ne 0 ]; then bad=$((bad+1)); [ $bad -le 2 ] && { echo "--- $name try $i rc=$rc"; tail -45 /tmp/o.txt; }; fi
  done
  echo "RESULT $name: $bad of $n failed"
}
T=test_button_rows.WindowTest.test_every_button_stays_whole
many alone 25 "$py" -m unittest $T
many "a-b together" 8 "$py" -m unittest discover -s tests -p 'test_[ab]*.py'
sed 's/^\( *\)child\.lift()/\1pass/' src/steam_idle/button_rows.py > /tmp/no_lift.py
cp src/steam_idle/button_rows.py /tmp/orig.py
cp /tmp/no_lift.py src/steam_idle/button_rows.py; many "without lift" 25 "$py" -m unittest $T
cp /tmp/orig.py src/steam_idle/button_rows.py
sed 's/frame\.after_idle(layout)/frame.after(1, layout)/' /tmp/orig.py > src/steam_idle/button_rows.py; many "after(1) for after_idle" 25 "$py" -m unittest $T
cp /tmp/orig.py src/steam_idle/button_rows.py
cat > /tmp/plain.py <<'P'
import tkinter as tk
from tkinter import ttk
r = tk.Tk(); f = ttk.Frame(r); f.pack(fill="x")
for i in range(5): ttk.Button(f, text=f"B {i}").pack(side="left")
for w in (1100, 300, 1100):
    r.geometry(f"{w}x300")
    for _ in range(5): r.update()
r.destroy()
P
many "plain Tk window, none of our code" 25 "$py" /tmp/plain.py
for t in test_beat_times.ClassicWindowTest test_stop_all; do many "classic window $t" 4 env DISPLAY=:0 "$py" -m unittest $t; done
echo "== crash reports"; sleep 15
for f in $(ls -t ~/Library/Logs/DiagnosticReports/*.ips 2>/dev/null | head -3); do echo "## $f"; "$py" - "$f" <<'P'
import json, sys
raw = open(sys.argv[1]).read().split("\n", 1)[1]; d = json.loads(raw); im = d["usedImages"]
print(d.get("exception"), d.get("termination"), d.get("asi"))
t = d["threads"][d["faultingThread"]]; print("faulting thread", d["faultingThread"], "of", len(d["threads"]))
for fr in t["frames"][:40]: print("  ", im[fr["imageIndex"]].get("name"), fr.get("symbol"), fr.get("symbolLocation"))
P
done
