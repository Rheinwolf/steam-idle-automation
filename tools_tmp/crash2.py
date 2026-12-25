"""The real main window, built, closed and dropped again and again, while a background thread is at work.
plain: Python cleans up by itself, in any thread. sweep: only the window's thread does (the rule)."""
import sys, os, threading, gc, faulthandler, time
faulthandler.enable()
sys.path[:0]=["src","tests"]
mode,secs=sys.argv[1],float(sys.argv[2])
import test_qt_background as tb
T=tb.WindowTest; T.setUpClass()
where={}
def note(p,i):
    if p=="start":
        k="window" if threading.current_thread() is threading.main_thread() else "background"
        where[k]=where.get(k,0)+1
gc.callbacks.append(note)
if mode=="sweep":
    from steam_idle.qt_ui.sweep import Sweeper
    s=Sweeper(); s.start()
class K: pass
stop=False
def work():
    while not stop:
        l=[]
        for _ in range(1500):
            k=K(); k.me=k; l.append(k)
        time.sleep(.004)
threading.Thread(target=work,daemon=True).start()
end=time.time()+secs; n=0
while time.time()<end:
    t=T("test_icon_is_there_as_long_as_the_program_runs"); t.setUp()
    for w in t.windows: w._leaving=True; w.close(); w.deleteLater()
    t.spin(); t.windows,t.win=[],None; t.doCleanups(); del t,w
    n+=1
stop=True
print(mode,"windows",n,"collections",where,flush=True); os._exit(0)
