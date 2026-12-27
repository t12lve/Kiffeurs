"""Photographie une serie de pieces. serie.py toe|ank|hand [debut] [nombre] [suite d'ordre]. Images : captures/<slot>_<id>.jpg"""
import json, sys, time, ctypes
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre
from PIL import Image
import win32gui, win32process, win32ui, psutil
ctypes.windll.user32.SetProcessDPIAware()
def fenetre():
    w = []
    def cb(h, _):
        try: p = psutil.Process(win32process.GetWindowThreadProcessId(h)[1]).exe()
        except Exception: return True
        r = win32gui.GetWindowRect(h)
        if p.lower().startswith("d:\\kiffeur\\runtime\\native") and win32gui.IsWindowVisible(h) and r[2] - r[0] > 600: w.append(h)
        return True
    win32gui.EnumWindows(cb, None); return w[0]
H = fenetre()
def photo(nom, coupe=None):
    """PrintWindow avec PW_RENDERFULLCONTENT : sans ce drapeau, l'image rendue est ancienne."""
    l, t, r, b = win32gui.GetWindowRect(H); w, h = r - l, b - t
    d = win32gui.GetWindowDC(H); m = win32ui.CreateDCFromHandle(d); c = m.CreateCompatibleDC(); bm = win32ui.CreateBitmap(); bm.CreateCompatibleBitmap(m, w, h); c.SelectObject(bm)
    if not win32gui.IsWindow(H): sys.exit("le jeu est ferme")
    ctypes.windll.user32.PrintWindow(H, c.GetSafeHdc(), 2)
    im = Image.frombuffer("RGB", (w, h), bm.GetBitmapBits(True), "raw", "BGRX", 0, 1)
    win32gui.DeleteObject(bm.GetHandle()); c.DeleteDC(); win32gui.ReleaseDC(H, d)
    if coupe: im = im.crop([int(v * k) for v, k in zip(coupe, (w, h, w, h))])
    im.thumbnail((1920, 1080)); im.save(r"D:\Kiffeur\essai\captures\%s.jpg" % nom, quality=92); return im
if __name__ == "__main__":
    slot = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; n = int(sys.argv[3]) if len(sys.argv) > 3 else 999; plus = sys.argv[4] if len(sys.argv) > 4 else ""
    c = json.load(open(r"D:\Kiffeur\essai\catalogue_essai.json", encoding="utf-8"))[{"toe": "vernis", "ank": "bijoux", "hand": "mains"}[slot]]
    for i in c[a:a + n]:
        s = ordre("%s=%s%s" % (slot, i["id"], plus)); time.sleep(.5); photo(slot + "_" + i["id"], (.2, .3, .75, 1) if slot == "hand" else (.22, .1, .82, .75)); print(i["id"], s["state"], s["why"] or "ok", s["worn"][slot] == i["id"], flush=True)
