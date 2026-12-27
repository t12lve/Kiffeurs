"""Vraies photos de chaque article pour l'app : companion/ui/photos/<rubrique>_<id>.jpg, 480 x 480.
photos.py rubrique [suite | id ...]   rubrique : toe ank ring hand look. Avant : studio.py 11, debout.py, puis figer.py."""
import json, os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre, etat
from serie import photo
from PIL import Image
S = r"D:\Kiffeur\companion\ui\photos"; os.makedirs(S, exist_ok=True)
CLE = {"toe": "vernis", "ank": "bijoux", "ring": "bagues", "hand": "mains", "look": "looks"}
NU = {"toe": "own", "ank": "none", "ring": "none", "hand": "own", "shoe": "none"}
# camera (avant, cote, haut, fov, os) et carre pris dans l'image (centre x, centre y, cote / hauteur)
VUE = {"toe": (".24,.02,.20,27", .39, .58, .72), "ring": (".24,.02,.20,22", .33, .56, .8), "ank": (".46,.10,.17,17,SKEL_L_Foot", .5, .40, .95), "droite": (".46,.0,.17,17,SKEL_R_Foot", .5, .40, .95),
       "hand": (".20,26,1500", .635, .70, .60), "look": (".62,.35,.30,25,SKEL_L_Foot,20000", .3, .5, 1)} # look : a 12 h (studio.py 12), a l'ombre. propre.py lave les pieds
slot = sys.argv[1]; C = json.load(open(r"D:\Kiffeur\donnees\catalogue.json", encoding="utf-8")); L = C[CLE[slot]]
ids = [i for i in sys.argv[2:] if i != "suite"] or (["own"] if slot != "look" else []) + [i["id"] for i in L]
if "suite" in sys.argv: ids = [i for i in ids if not os.path.exists(rf"{S}\{slot}_{i}.jpg")] # seulement celles qui manquent
vue = None
for i in ids:
    it = next((x for x in L if x["id"] == i), {})
    want = NU | ({slot: i} if slot != "look" else {k: v for k, v in it.items() if k in NU})
    if slot == "look" or any(p[0] == "R" for p in it.get("poses", [])): v = "look" # les deux pieds
    elif slot == "ank" and it.get("piece"): v = "droite" # les chaines du jeu sont a droite, les notres a gauche
    else: v = slot
    if v != vue:
        subprocess.run([sys.executable, "ongles.py" if v == "hand" else "camera.py", VUE[v][0]]); time.sleep(2)
        vue = v
    o = ";".join(f"{k}={x}" for k, x in want.items())
    for essai in range(3):
        ordre(o); t = time.time()
        while time.time() - t < 8 and any(etat()["worn"].get(k) != x for k, x in want.items() if x not in ("none", "own")): time.sleep(.2)
        if etat()["want"] == want: break
    time.sleep(.9); s = etat(); im = photo("o"); w, h = im.size
    _, cx, cy, c = VUE[v]; c *= h; x = min(max(cx * w - c / 2, 0), w - c); y = min(max(cy * h - c / 2, 0), h - c)
    im.crop([int(q) for q in (x, y, x + c, y + c)]).resize((480, 480), Image.LANCZOS).save(rf"{S}\{slot}_{i}.jpg", quality=86)
    print(slot, i, "ok" if s["worn"].get(slot, i) == i or slot == "look" else s["worn"], s["why"], flush=True)
