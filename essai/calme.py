# waits until nobody has touched the mouse or the keyboard for 15 s (50 s at most), so the game does not cover what the user writes
import ctypes,time,sys
class L(ctypes.Structure): _fields_=[('cb',ctypes.c_uint),('t',ctypes.c_uint)]
def idle(): l=L(8,0); ctypes.windll.user32.GetLastInputInfo(ctypes.byref(l)); return (ctypes.windll.kernel32.GetTickCount()-l.t)/1000
t=time.time()
while time.time()-t<40:
    if idle()>7: print('calme',round(idle())); sys.exit(0)
    time.sleep(1)
print('occupe',round(idle(),1)); sys.exit(1)
