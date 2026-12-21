"""Temporary proof: old folder_writable (tempfile.mkstemp) vs new one on a write-denied folder."""
import os, subprocess, sys, tempfile, time, threading
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from steam_idle import self_update
locked = Path(tempfile.mkdtemp()) / "locked"; locked.mkdir()
user = os.environ["USERNAME"]
print(subprocess.run(["icacls", str(locked), "/deny", f"{user}:(W,AD)"], capture_output=True, text=True).stdout)
t0 = time.monotonic(); print("new:", self_update.folder_writable(locked), f"{time.monotonic()-t0:.3f}s", flush=True)
def old():
    try:
        tempfile.mkstemp(prefix=".sia-write-test-", dir=str(locked)); print("old: True")
    except OSError as e:
        print("old: raised", e)
th = threading.Thread(target=old, daemon=True); t0 = time.monotonic(); th.start(); th.join(30)
print("old still running after 30s (HANG)" if th.is_alive() else f"old finished in {time.monotonic()-t0:.2f}s", flush=True)
os._exit(0)
