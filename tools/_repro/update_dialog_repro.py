"""Temporary: does the update dialog hang on Windows? Prints a stack dump if it does."""
import faulthandler, json, os, sys, tempfile, time, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
variant = sys.argv[1]
faulthandler.dump_traceback_later(40, exit=True)
import tkinter as tk
from tkinter import messagebox as mb
for n in ("showerror", "showwarning", "showinfo", "askyesno", "askokcancel"):
    setattr(mb, n, (lambda name: lambda *a, **k: print("MB", name, a[:2], flush=True))(n))
from steam_idle import config as cfg
from steam_idle.config import Settings, save_settings
cfg.set_data_dir(Path(tempfile.mkdtemp()))
save_settings(Settings(debug_log_level="all", steam_path="__nonexistent__", check_updates=False), cfg.CONFIG_FILE)
from steam_idle.app import App, apply_theme
from steam_idle import updater, self_update
req = urllib.request.Request(updater.LATEST_URL, headers={"User-Agent": "repro", "Accept": "application/vnd.github+json"})
info = updater.parse_release(json.load(urllib.request.urlopen(req, timeout=30)))
print("release", info.version, sorted(info.assets)[:3], flush=True)
prog = Path(tempfile.mkdtemp()) / "prog"
prog.mkdir()
exe = prog / "SteamIdleAutomation.exe"
exe.write_bytes(b"x")
if variant in ("folder", "installed"):
    self_update.detect_copy = lambda *a, **k: self_update.CopyInfo(self_update.KIND_FOLDER, exe, prog)
if variant == "installed":
    (prog / "installed.flag").write_text("x")
    self_update.folder_writable = lambda f: False
    updater.is_installed_copy = lambda *a, **k: True
root = tk.Tk(); apply_theme(root); app = App(root)
def go():
    print("calling", variant, flush=True)
    t0 = time.monotonic()
    app._on_update_result(info, "", True)
    print(f"returned after {time.monotonic() - t0:.2f}s", flush=True)
    root.after(2000, lambda: (print("alive", flush=True), os._exit(0)))
root.after(2000, go)
root.mainloop()
