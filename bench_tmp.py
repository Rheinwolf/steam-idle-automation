"""Temporary measurement, removed before the merge."""
import os, sys, threading, time
os.environ["STEAM_IDLE_NO_STREAM"] = "1"
sys.path.insert(0, "src")

def busy(stop, count, i):
    d = {str(k): k for k in range(200)}
    while not stop.is_set():
        for k in range(200):
            d[str(k)] = d.get(str(k), 0) + len(str(k * 7))
        count[i] += 1

def io(stop, count, i):
    n = 0
    while not stop.is_set():
        with open(__file__, "rb") as f: f.read(100)
        sum(range(300)); count[i] += 1

def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(len(v) * p))] * 1000

def gil():
    for kind in (busy, io):
        for n in (1, 3):
            for iv in (0.0001, 0.0005, 0.001, 0.002, 0.005):
                sys.setswitchinterval(iv)
                stop, count = threading.Event(), [0] * n
                late = []; c0 = time.process_time(); t0 = time.perf_counter()
                ths = [threading.Thread(target=kind, args=(stop, count, i), daemon=True) for i in range(n)]
                for t in ths: t.start()
                while time.perf_counter() - t0 < 3:
                    time.sleep(0.014); a = time.perf_counter()
                    x = 0
                    for k in range(20000): x += k        # about 1 ms of work of the window
                    late.append(time.perf_counter() - a)
                stop.set(); [t.join() for t in ths]
                wall = time.perf_counter() - t0
                print(f"{kind.__name__} x{n} interval {iv*1000:.1f} ms: work done {sum(count)/wall:9.0f}/s  window step p50 {q(late,.5):6.1f} p95 {q(late,.95):6.1f} max {q(late,1):6.1f} ms  steps {len(late)}  cpu {100*(time.process_time()-c0)/wall:.0f}%", flush=True)

def window(iv, threads, glow, pages=True):
    from PySide6.QtCore import QObject, QEvent
    from PySide6.QtWidgets import QApplication
    app = QApplication([])
    from steam_idle.config import Settings
    from steam_idle.i18n import Translator
    from steam_idle.qt_ui import window as qw
    s = Settings(); s.language = "de"; s.qt_demo_rows = 3654; s.qt_design = "midnight"
    s.qt_glow = glow; s.qt_glow_fps = 70; s.qt_glow_style = "comet"; s.qt_glow_colors = "rainbow"; s.qt_glow_seconds = 20
    w = qw.MainWindow(s, Translator("de")); w._save = lambda: None
    en = w.live.engine; en._shutdown = lambda: None
    en._load_library = lambda *a, **k: setattr(en, "games", []) or en._emit("library", [])
    w.resize(2560, 1400); w.show()
    def pump(sec):
        gaps = []; end = time.perf_counter() + sec; last = time.perf_counter()
        while last < end:
            app.processEvents(); time.sleep(0.001); now = time.perf_counter(); gaps.append(now - last); last = now
        return gaps
    pump(4)
    sys.setswitchinterval(iv)
    stop, count = threading.Event(), [0] * max(1, threads)
    for i in range(threads): threading.Thread(target=busy, args=(stop, count, i), daemon=True).start()
    class See(QObject):
        at = 0.0; n = 0
        def eventFilter(self, o, e):
            if e.type() == QEvent.Type.Paint:
                self.n += 1
                if not self.at: self.at = time.perf_counter()
            return False
    print(f"== window {w.size().toTuple()} interval {iv*1000} ms, busy threads {threads}, glow {glow}", flush=True)
    c = time.process_time(); g = pump(3); print(f"  idle: gap p95 {q(g,.95):.0f} max {q(g,1):.0f} ms, cpu {100*(time.process_time()-c)/3:.0f}%")
    def go(name, act, target):
        see = See(); target.installEventFilter(see); t = time.perf_counter(); act(); block = time.perf_counter() - t
        g = pump(.6); target.removeEventFilter(see)
        print(f"  {name:18} click blocks {block*1000:5.0f}  visible after {(see.at-t)*1000 if see.at else -1:5.0f}  frames {see.n:3}  gap p90 {q(g,.9):4.0f} max {q(g,1):4.0f} ms", flush=True)
    for turn in (1, 2):
        for p in (w.free, w.store, w.inventory, w.saves, w.media, w.stats, w.log, w.settings_page, w.overview):
            go(f"{p.objectName()} {turn}", lambda: w.switchTo(p), p)
    panel = w.navigationInterface.panel
    go("menu shut", panel.menuButton.click, panel); go("menu open", panel.menuButton.click, panel)
    w.switchTo(w.settings_page); pump(.5)
    for turn in (1, 2):
        for k in ("run", "achievements", "library", "cache", "updates"):
            go(f"set {k} {turn}", lambda: w.settings_page.open(k), w.settings_page.stack)
    os._exit(0)

if sys.argv[1] == "gil": gil()
else: window(float(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
