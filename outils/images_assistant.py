"""Photographie chaque page de l'installeur (fr et en) sur un bureau Windows cache, avec un faux lanceur, puis retire tout.
images_assistant.py [dossier]. La page du dossier va aussi dans guide/photos/assistant.<langue>.png."""
import ctypes, os, shutil, subprocess, sys, threading, time
from pathlib import Path
import win32con, win32gui, win32process, win32service, win32ui
from PIL import Image
R = Path(__file__).resolve().parent.parent; S = sorted((R / "dist").glob("Kiffeurs-Setup-v*.exe"))[-1]
SORTIE = Path(sys.argv[1]) if len(sys.argv) > 1 else R / "essai/captures"; SORTIE.mkdir(parents=True, exist_ok=True)
F = Path(r"D:\Tequila"); CHEZ = Path(os.environ["LOCALAPPDATA"]) / "Programs/Kiffeurs"; REGL = Path(os.environ["APPDATA"]) / "Kiffeurs/settings.json"
if F.exists() or CHEZ.exists(): sys.exit(f"{F} ou {CHEZ} existe deja : rien n'a ete change")
regle_avant = REGL.exists(); ctypes.windll.user32.SetProcessDPIAware()
bureau = win32service.CreateDesktop("kiffeurs_images", 0, win32con.GENERIC_ALL, None)
def enfants(h):
    l = []; win32gui.EnumChildWindows(h, lambda c, _: l.append(c) or True, None); return [c for c in l if win32gui.IsWindowVisible(c)]
def assistant():
    fin = time.time() + 30
    while time.time() < fin:
        try: fenetres = bureau.EnumDesktopWindows()
        except win32service.error: fenetres = ()  # bureau encore vide
        for h in fenetres:
            if win32gui.GetClassName(h) == "TWizardForm" and win32gui.IsWindowVisible(h): return int(h)
        time.sleep(.1)
    raise RuntimeError("l'assistant ne s'est pas ouvert")
def photo(h, nom):
    time.sleep(.4); l, t, r, b = win32gui.GetWindowRect(h); w, k = r - l, b - t
    d = win32gui.GetWindowDC(h); m = win32ui.CreateDCFromHandle(d); c = m.CreateCompatibleDC(); bm = win32ui.CreateBitmap(); bm.CreateCompatibleBitmap(m, w, k); c.SelectObject(bm)
    ctypes.windll.user32.PrintWindow(h, c.GetSafeHdc(), 2); im = Image.frombuffer("RGB", (w, k), bm.GetBitmapBits(True), "raw", "BGRX", 0, 1)
    win32gui.DeleteObject(bm.GetHandle()); c.DeleteDC(); win32gui.ReleaseDC(h, d); im.save(SORTIE / f"{nom}.png"); return im
def bouton(h, *mots):
    for c in enfants(h):
        if "Button" in win32gui.GetClassName(c) and any(win32gui.GetWindowText(c).replace("&", "").startswith(m) for m in mots): return c
def clique(c): win32gui.PostMessage(c, win32con.BM_CLICK, 0, 0); time.sleep(.5)
SUITE = ("Next", "Suivant"); POSER = ("Install", "Installer"); FINIR = ("Finish", "Terminer")
tous, fait = [], []
def tout():
    bureau.SetThreadDesktop()  # un fil neuf : le principal a deja une fenetre
    try:
        for m in ("plugins", "native/plugins"): (F / m).mkdir(parents=True); (F / m / "vise-luau.asi").touch(); (F / m).parent.joinpath("vise-bundle.json").write_text('{"version":"1.0.1","features":["packages"]}')
        (F / "tequila.exe").touch()
        for langue in ("fr", "en"):
            s = win32process.STARTUPINFO(); s.lpDesktop = "kiffeurs_images"
            p = win32process.CreateProcess(None, f'"{S}" /CURRENTUSER /LANG={langue} /DIR={F}', None, None, False, 0, None, None, s)
            tous.append(p[2]); h = assistant(); n = 0
            while True:
                n += 1; textes = " | ".join(t for t in (win32gui.GetWindowText(c).replace("\r\n", " / ") for c in enfants(h)) if t); print(langue, n, textes[:420], flush=True)
                im = photo(h, f"assistant_{langue}_{n}")
                if any(win32gui.GetWindowText(c) == str(F) for c in enfants(h)) and bouton(h, *SUITE): g, _, d, _ = im.crop((0, 300, im.width, 301)).getbbox(); _, _, _, bas = im.crop((300, 0, 301, im.height)).getbbox(); im.crop((g, 0, d, bas)).save(R / f"guide/photos/assistant.{langue}.png")  # sans le cadre noir
                if bouton(h, *FINIR): break
                oui = next((c for c in enfants(h) if win32gui.GetWindowText(c).replace("&", "").startswith(("I accept", "Je comprends et j"))), None)
                if oui: clique(oui)
                b = bouton(h, *SUITE) or bouton(h, *POSER); assert b and n < 12, "pas de bouton"
                poser = not bouton(h, *SUITE); clique(b); fin = time.time() + 40
                while poser and not bouton(h, *FINIR) and time.time() < fin: time.sleep(.2)
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p[2])], capture_output=True)  # sans « Terminer » : rien ne s'ouvre
            time.sleep(.5); subprocess.run([str(CHEZ / "unins000.exe"), "/VERYSILENT", "/SUPPRESSMSGBOXES"], timeout=60); time.sleep(2)
    finally:
        for i in tous: subprocess.run(["taskkill", "/F", "/T", "/PID", str(i)], capture_output=True)
        shutil.rmtree(F, ignore_errors=True)
        if not regle_avant and REGL.exists(): REGL.unlink()
    fait.append(1); print("reste :", [str(x) for x in (F, CHEZ) if x.exists()])
f = threading.Thread(target=tout); f.start(); f.join(); sys.exit(not fait)
