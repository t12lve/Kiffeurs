# brings the window of the game that I started to the front
import ctypes as C, ctypes.wintypes as W, os, subprocess, sys, time
J=os.environ.get('JEU','tequila')+'.exe'
u=C.windll.user32; k=C.windll.kernel32
pid=[int(l.split('","')[1]) for l in subprocess.run(['tasklist','/FI','IMAGENAME eq '+J,'/FO','CSV','/NH'],capture_output=True,text=True).stdout.splitlines() if l.startswith('"'+J)]
w=[]
@C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)
def cb(h,l):
    p=W.DWORD(); u.GetWindowThreadProcessId(h,C.byref(p)); r=W.RECT(); u.GetWindowRect(h,C.byref(r))
    if p.value in pid and u.IsWindowVisible(h) and r.right-r.left>600: w.append((h,r.right-r.left,r.bottom-r.top))
    return True
u.EnumWindows(cb,0); print(pid,w)
if not w: sys.exit(1)
h=w[0][0]; t=u.GetWindowThreadProcessId(u.GetForegroundWindow(),None); me=k.GetCurrentThreadId()
u.AttachThreadInput(me,t,True); u.ShowWindow(h,9 if u.IsIconic(h) else 5); u.BringWindowToTop(h); u.SetForegroundWindow(h); u.AttachThreadInput(me,t,False); time.sleep(.5); print('devant',u.GetForegroundWindow()==h)
