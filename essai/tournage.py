"""Tourne les images du film des nouveautes, une a une. tournage.py [partie ...] : approche nus reflets chaussures. Images : captures/film/<partie>_NN.jpg ; celles qui existent sont gardees."""
import json, math, os, shutil, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai"); import tournette as T
from ordre import ordre, etat
O = r"D:\Kiffeur\essai\captures\film"; os.makedirs(O, exist_ok=True)
STYLES = "bordeaux_carre french_carre noir_carre corail_fleur french_royal rubis_arrondi blanc_arrondi french_ciel fleur_perle french_arrondi rose_arrondi nu_carre".split()
CHAUSSURES = [("6CCD09F2", "neg5"), ("0184EA77", "fb10"), ("01627BEE", "peep4"), ("2BEAB321", "pos6"), ("0780BB38", "mule3"), ("0B451C21", "fb6"), ("0B8DF001", "neg8"), ("3CEF814A", "fb11"), ("0CC8998D", "fb15"), ("0A01F673", "fb7")]
AVANT = list(range(0, 97, 12)); TOUR = AVANT + [126, 156, 186, 216, 246, 264] + list(range(276, 360, 12))
G = dict(fov=38, hr=.45, vise=.02); notes = {}
def passe(i): return 40 - abs(i % 16 - 8) * 10
def style(s, essais=3):
    for _ in range(essais):
        ordre("nail=%s;toe=none" % s); t = time.time()
        while time.time() - t < 5:
            e = etat()
            if e and e["worn"]["nail"] == s and e["state"] == "idle" and not e["nails_paused"]: time.sleep(.5); return True
            time.sleep(.15)
    return False
def image(partie, i, s, c, cap, **k):
    n = "%s_%02d" % (partie, i)
    if os.path.exists(O + "\\" + n + ".jpg"): return
    ok = style(s); T.pose(c, cap, **k); time.sleep(1.4); T.photo("film/" + n); notes[n] = dict(style=s, ok=ok, **{q: round(v, 3) for q, v in k.items()}); noter(); print(n, s, ok, flush=True)
def noter():
    f = O + r"\notes.json"; v = json.load(open(f)) if os.path.exists(f) else {}; v.update(notes); json.dump(v, open(f, "w"), indent=1)
def tour(a, r=.62): return dict(G, angle=a, rayon=r, haut=.3 + .35 * (1 - math.cos(math.radians(a))) / 2, force=20000 * (r / .6) ** 2, reflet=20000)
def approche():
    c, cap = T.centre()
    for i in range(8):
        u = i / 7; e = 1 - (1 - u) ** 2; r = 4.2 * (1 - e) + .62 * e
        image("approche", i, STYLES[0], c, cap, angle=-28 * (1 - e), rayon=r, haut=1.1 * (1 - e) + .3 * e, vise=.95 * (1 - e) + .02 * e, fov=46 * (1 - e) + 38 * e, force=min(50000, 20000 * (r / .6) ** 2), reflet=20000 if i > 5 else 0, hr=.45)
def nus():
    cap = T.centre()[1]
    for i, a in enumerate(TOUR):
        image("nus", i, STYLES[i % 12], T.centre()[0], cap, passe=passe(i), **tour(a))
def reflets():
    for i in range(24):
        c, cap = T.centre("L"); u = i / 23
        image("reflets", i, STYLES[i // 2], c, cap, angle=-22 + 50 * u, rayon=.27, haut=.15, fov=30, force=4500, reflet=20000, hr=.4, passe=-45 + 90 * ((i % 8) / 7))
def chaussures():
    ordre("shoe=own")
    cap = T.centre()[1]; n = len(CHAUSSURES); vues = [0, 12, 24, 36, 48, 60, 72, 84, 96, 112, 150, 210, 248, 262, 274, 286, 298, 310, 320, 330, 338, 346, 352, 358]; par = {}
    for i in range(len(vues)): par.setdefault(i * n // len(vues), []).append(i)
    for k, (code, nom) in enumerate(CHAUSSURES):
        if all(os.path.exists(O + r"\chaussures_%02d.jpg" % i) for i in par[k]): continue
        print(subprocess.run([sys.executable, "chaussures.py", code + "=" + nom], capture_output=True, text=True, env=os.environ | {"VUES": "x=.3,.03,.22,26", "SERIE": "film_x"}).stdout.strip(), flush=True)
        subprocess.run([sys.executable, "camera.py"]); c = T.centre()[0]
        for i in par[k]: image("chaussures", i, STYLES[(i * 5 + 1) % 12], c, cap, passe=passe(i), **tour(vues[i]))
def courts():
    """Gros plans : les orteils sans ongle long portent un ongle court de la meme couleur."""
    for k, (code, nom) in enumerate((("0780BB38", "mule3"), ("01627BEE", "peep4"))):
        if all(os.path.exists(O + r"\courts_%02d.jpg" % i) for i in range(k * 6, k * 6 + 6)): continue
        print(subprocess.run([sys.executable, "chaussures.py", code + "=" + nom], capture_output=True, text=True, env=os.environ | {"VUES": "x=.3,.03,.22,26", "SERIE": "film_x"}).stdout.strip(), flush=True)
        subprocess.run([sys.executable, "camera.py"]); c, cap = T.centre("L")
        for i in range(k * 6, k * 6 + 6): image("courts", i, STYLES[(i * 5) % 12], c, cap, angle=-20 + 8 * (i % 6), rayon=.3, haut=.17, fov=30, force=5500, reflet=20000, hr=.4, passe=-40 + 16 * (i % 6))
def nu(): print(subprocess.run([sys.executable, "chaussures.py", "nu"], capture_output=True, text=True, env=os.environ | {"VUES": "x=.3,.03,.22,26", "SERIE": "film_x"}).stdout.strip(), flush=True); subprocess.run([sys.executable, "camera.py"])
def eclat():
    """Tres gros plan : la lampe passe lentement, le reflet glisse sur le meme vernis."""
    c, cap = T.centre("L"); c = [c[0] + math.cos(cap) * .012 + math.sin(cap) * .03, c[1] + math.sin(cap) * .012 - math.cos(cap) * .03, c[2]]
    for i in range(24): image("eclat", i, ("noir_carre", "bordeaux_carre")[i // 12], c, cap, angle=10, rayon=.3, haut=.14, fov=15, force=2500, reflet=20000, hr=.45, passe=(-50 + 75 * (i % 12) / 11) * (1 if i < 12 else -1) - (25 if i >= 12 else 0))
def decor():
    """Le lieu : neons et palmiers, sans flash, puis avec."""
    c, cap = T.centre()
    for i, (a, r, h, v, fov, f) in enumerate(((-12, 5.5, .5, 1.5, 50, 0), (-12, 5.5, .5, 1.5, 50, 12000), (8, 3.2, .25, 1.1, 58, 0), (8, 3.2, .25, 1.1, 58, 4500))):
        image("decor", i, STYLES[0], c, cap, angle=a, rayon=r, haut=h, vise=v, fov=fov, force=f, reflet=0)
if __name__ == "__main__":
    t = time.time()
    for p in sys.argv[1:] or ["approche", "nus", "reflets", "chaussures"]: globals()[p](); print("==", p, round(time.time() - t), "s", flush=True)
