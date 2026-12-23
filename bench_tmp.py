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

def modules():
    from PySide6.QtWidgets import QApplication
    app = QApplication([])
    from steam_idle.qt_ui import window as qw, gpu_guard
    print("modules", len(gpu_guard.loaded_modules()))
    for n in (0, 1, 3):
        for iv in (0.0001, 0.001, 0.005):
            sys.setswitchinterval(iv)
            stop, count = threading.Event(), [0] * max(n, 1)
            ths = [threading.Thread(target=busy, args=(stop, count, i), daemon=True) for i in range(n)]
            for t in ths: t.start()
            took = []; t0 = time.perf_counter()
            while len(took) < 5 and time.perf_counter() - t0 < 6:
                a = time.perf_counter(); gpu_guard.gpu_render_modules(); took.append(time.perf_counter() - a)
            stop.set(); [t.join() for t in ths]
            print(f"gpu check with {n} busy threads, interval {iv*1000:.1f} ms: p50 {q(took,.5):.1f} max {q(took,1):.1f} ms", flush=True)

def modes(iv, threads, check):
    from PySide6.QtWidgets import QApplication
    app = QApplication([])
    from steam_idle.config import Settings
    from steam_idle.i18n import Translator
    from steam_idle.library import Game
    from steam_idle.qt_ui import window as qw, overview_page
    if check == "nocheck": overview_page.gpu_guard.gpu_render_modules = lambda *_a: []
    s = Settings(); s.language = "de"; s.qt_demo_rows = 0; s.qt_glow = "off"; s.qt_design = "midnight"
    w = qw.MainWindow(s, Translator("de")); w._save = lambda: None
    en = w.live.engine; en._shutdown = lambda: None
    games = [Game(appid=i*10, name=f"Spiel {i%977} Nummer {i}", playtime_minutes=(i*37) % 900, has_stats=True, kind="game",
                  achievements_unlocked=i % 30, achievements_total=30 + i % 40) for i in range(1, 3655)]
    en._load_library = lambda *a, **k: (setattr(en, "games", games), en._emit("library", games))
    w.resize(2560, 1400); w.show()
    def pump(sec):
        end = time.perf_counter() + sec; worst = 0
        while time.perf_counter() < end:
            a = time.perf_counter(); app.processEvents(); worst = max(worst, time.perf_counter() - a); time.sleep(.001)
        return worst * 1000
    pump(4); sys.setswitchinterval(iv)
    stop, count = threading.Event(), [0] * max(1, threads)
    for i in range(threads): threading.Thread(target=busy, args=(stop, count, i), daemon=True).start()
    print(f"== modes rows {w.overview.model.rowCount()} interval {iv*1000} ms, busy {threads}, {check}", flush=True)
    for i in range(6):
        m = ("achievements", "playtime")[i % 2]
        a = time.perf_counter(); w.show_mode(m); b = (time.perf_counter() - a) * 1000; c = pump(.8)
        print(f"  switch {m:13} blocks {b:6.0f} ms, then worst {c:6.0f} ms", flush=True)
    os._exit(0)

def gate(kind, iv, n):
    """kind old|new; n busy threads that build the list of 3,654 games again and again."""
    new = kind.startswith("new"); gated = kind != "newbusy"
    from PySide6.QtWidgets import QApplication
    app = QApplication([])
    from steam_idle import give_way, progress
    from steam_idle.config import Settings
    from steam_idle.i18n import Translator
    from steam_idle.library import Game
    from steam_idle.qt_ui import window as qw
    s = Settings(); s.language = "de"; s.qt_demo_rows = 0; s.qt_glow = "window"; s.qt_glow_fps = 30; s.qt_design = "midnight"
    w = qw.MainWindow(s, Translator("de")); w._save = lambda: None
    en = w.live.engine; en._shutdown = lambda: None
    games = [Game(appid=i*10, name=f"Spiel {i%977} Nummer {i}", playtime_minutes=(i*37) % 900, has_stats=True, kind="game",
                  achievements_unlocked=i % 30, achievements_total=30 + i % 40) for i in range(1, 3655)]
    en._load_library = lambda *a, **k: (setattr(en, "games", games), en._emit("library", games))
    w.resize(2560, 1400); w.show()
    def on():
        if new: give_way.window_works()
    def off():
        if new: give_way.window_rests()
    def pump(sec):
        end = time.perf_counter() + sec; worst = 0
        while time.perf_counter() < end:
            a = time.perf_counter(); on(); app.processEvents(); off(); worst = max(worst, time.perf_counter() - a); time.sleep(.002)
        return worst * 1000
    pump(4)
    if new: give_way.RESTING_S = iv
    else: sys.setswitchinterval(iv)
    import faulthandler; faulthandler.dump_traceback_later(75, exit=True)
    stop, count = threading.Event(), [0] * max(1, n)
    def views(stop, count, i):
        st = Settings()
        while not stop.is_set(): progress.build_view(games, st, set(), None); count[i] += 1
    en.snapshot("achievements"); t = time.perf_counter(); en.snapshot("achievements"); print(f"snapshot alone {(time.perf_counter()-t)*1000:.0f} ms", flush=True)
    for i in range(n): threading.Thread(target=views if gated else busy, args=(stop, count, i), daemon=True).start()
    c0 = sum(count); t0 = time.perf_counter(); worst = pump(3)
    print(f"== {kind} interval {iv*1000} ms, {n} threads: background {(sum(count)-c0)/(time.perf_counter()-t0):.1f}/s, window worst {worst:.0f} ms", flush=True)
    def go(name, act):
        a = time.perf_counter(); on(); act(); b = (time.perf_counter() - a) * 1000; off(); c = pump(.5)
        print(f"  {name:22} blocks {b:6.0f} ms, then worst {c:6.0f} ms  gave up {give_way.gave_up}", flush=True)
    for m in ("achievements", "playtime") * 2: go("mode " + m, lambda: w.show_mode(m))
    for p in (w.free, w.stats, w.settings_page): go(p.objectName(), lambda: w.switchTo(p))
    for k in ("run", "library"): go("set " + k, lambda: w.settings_page.open(k))
    os._exit(0)

if sys.argv[1] == "gate": gate(sys.argv[2], float(sys.argv[3]), int(sys.argv[4]))
elif sys.argv[1] == "gil": gil()
elif sys.argv[1] == "modules": modules()
elif sys.argv[1] == "modes": modes(float(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
else: window(float(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
