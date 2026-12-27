# Keys for the window of the game that I started; refuses if another window is in front.
import ctypes as C, ctypes.wintypes as W, subprocess, time
u=C.windll.user32
VK={'r':(0x52,0x13,0),'space':(0x20,0x39,0),'a':(0x41,0x1E,0),'tab':(0x09,0x0F,0),'f':(0x46,0x21,0),'esc':(0x1B,1,0),'ctrl':(0x11,0x1D,0),'y':(0x59,0x15,0),'z':(0x5A,0x11,0),'d':(0x44,0x20,0),'down':(0x28,0x50,1),'up':(0x26,0x48,1),'left':(0x25,0x4B,1),'right':(0x27,0x4D,1),'enter':(0x0D,0x1C,0),'back':(0x08,0x0E,0),'q':(0x51,0x10,0),'e':(0x45,0x12,0),'f11':(0x7A,0x57,0),'k':(0x4B,0x25,0),'end':(0x23,0x4F,1)}
class KI(C.Structure): _fields_=[('vk',W.WORD),('scan',W.WORD),('flags',W.DWORD),('time',W.DWORD),('extra',C.c_size_t)]
class IN(C.Structure): _fields_=[('type',W.DWORD),('ki',KI),('pad',C.c_ubyte*8)]
def front():
    p=W.DWORD(); u.GetWindowThreadProcessId(u.GetForegroundWindow(),C.byref(p))
    r=subprocess.run(['powershell','-NoProfile','-c',f'(Get-Process -Id {p.value}).Path'],capture_output=True,text=True); return r.stdout.strip()
def key(n,wait=1.2,hold=.09):
    f=front(); assert f.lower().startswith('d:\\kiffeur\\'),'devant: '+f
    vk,sc,ext=VK[n]
    for up in (0,2):
        i=IN(1,KI(vk,sc,(1 if ext else 0)|up,0,0)); u.SendInput(1,C.byref(i),C.sizeof(IN)); time.sleep(hold)
    time.sleep(wait)
