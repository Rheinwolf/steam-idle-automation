"""A dead window in a reference circle; a background thread makes objects while the window's thread builds the next."""
import sys, os, threading, gc, faulthandler
faulthandler.enable()
pass
sys.path.insert(0,"src")
from PySide6.QtWidgets import QApplication
from qfluentwidgets import PushButton, LineEdit
from PySide6.QtWidgets import QWidget, QVBoxLayout
app=QApplication([])
mode=sys.argv[1]
if mode=="sweep":
    from steam_idle.qt_ui.sweep import Sweeper
    s=Sweeper(); s.start()
where={}
def note(p,i):
    if p=="start":
        k="window" if threading.current_thread() is threading.main_thread() else "background"
        where[k]=where.get(k,0)+1
gc.callbacks.append(note)
class Win(QWidget):
    def __init__(self):
        super().__init__(); lay=QVBoxLayout(self); self.b=[]
        for n in range(25):
            b=PushButton(str(n),self); b.clicked.connect(lambda: self.close()); lay.addWidget(b); self.b.append(b)
            e=LineEdit(self); lay.addWidget(e)
stop=False
class K: pass
def work():
    import time
    while not stop:
        l=[]
        time.sleep(0.004)
        for _ in range(1500):
            k=K(); k.me=k; l.append(k)
threading.Thread(target=work,daemon=True).start()
import time
end=time.time()+45; n=0
while time.time()<end:
    w=Win(); w.show(); app.processEvents(); w.close(); n+=1
    if mode=="sweep": app.processEvents()
stop=True
print(mode,"windows",n,"collections",where,flush=True); os._exit(0)
