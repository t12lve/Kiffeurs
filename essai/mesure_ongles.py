"""Mesure la place des vrais ongles d'un pied (gauche ; COTE=R : droit ; vernis fuchsia, ongles 3D retires) dans le repere des os. mesure_ongles.py NOM=CODE ...
Trois vues par chaussure ; resultat : captures/mesures.json { nom: { orteil: { avant, arriere, centre } } } en metres."""
import json, os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
import cv2, numpy as np
from serie import photo
L = r"D:\Kiffeur\runtime\native\vise.log"; C = os.environ.get("COTE", "L"); S = r"D:\Kiffeur\essai\captures\mesures%s.json" % ("" if C == "L" else "_R")
VUES = {k: v if C == "L" else "{0},{2}{1},{3},36,SKEL_R_Toe20".format(*(q := v.split(","))[:1], q[1].lstrip("."), "-.", *q[2:]) for k, v in {"haut": ".05,.0,.36,22", "face": ".30,.03,.22,26", "biais": ".17,.20,.22,26"}.items()}
P = json.load(open(r"D:\Kiffeur\donnees\shoe_profiles.json", encoding="utf-8"))
NU = {int(m["toe"]): m for m in json.load(open(r"D:\Kiffeur\modeles\ongles\ongles.json", encoding="utf-8"))["bare_spots"].values() if m["side"] == C}
def axes():
    g = {}; ordre = []
    for x in open(L, encoding="utf-8", errors="replace").readlines()[-400:]:
        if "KIF REPERE " in x and x.endswith("\n"): w = x.split("KIF REPERE ")[1].split(); k = int(w[0]); g[k] = w[2:] if w[1] == "1" else g.get(k, []) + w[2:]; ordre = [q for q in ordre if q != k] + [k]
    l = g[[k for k in ordre if len(g[k]) == 11][-1]] # le compteur repart a 1 a chaque mesure_axes.py
    a = [np.array([float(q) for q in w.split(",")]) for w in l[:10]]
    return {10: a[:4], 20: a[4:8]}, a[8], a[9], float(l[10])
def monde(R, os_, p): o, x, y, z = R[os_]; return o + (np.array([x - o, y - o, z - o]).T / 10) @ np.array(p)
def local(R, os_, w): o, x, y, z = R[os_]; return np.linalg.solve(np.array([x - o, y - o, z - o]).T / 10, w - o)
class Cam:
    def __init__(s, pos, rot, fov, taille):
        s.p = pos; rx, ry, rz = rot; cx, sx, cz, sz = np.cos(rx), np.sin(rx), np.cos(rz), np.sin(rz)
        s.f = np.array([-sz * cx, cz * cx, sx]); s.r = np.array([cz, sz, 0]); s.u = np.cross(s.r, s.f); s.w, s.h = taille; s.k = s.h / 2 / np.tan(np.radians(fov) / 2)
    def px(s, w): d = w - s.p; z = d @ s.f; return np.array([s.w / 2 + s.k * (d @ s.r) / z, s.h / 2 - s.k * (d @ s.u) / z])
    def rayon(s, q): d = s.f + s.r * (q[0] - s.w / 2) / s.k - s.u * (q[1] - s.h / 2) / s.k; return d / np.linalg.norm(d)
def croise(ray):
    A = np.zeros((3, 3)); b = np.zeros(3)
    for p, d in ray: M = np.eye(3) - np.outer(d, d); A += M; b += M @ p
    w = np.linalg.solve(A, b); return w, max(np.linalg.norm((np.eye(3) - np.outer(d, d)) @ (w - p)) for p, d in ray)
def taches(im):
    a = np.asarray(im).astype(float) + 1; m = (a[..., 0] > a[..., 1] * 1.6) & (a[..., 2] > a[..., 1] * 1.25) & (a.max(-1) > 25)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); out = []
    for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]: # contour rempli : le reflet blanc fait partie de l'ongle
        z = np.zeros_like(m); cv2.drawContours(z, [c], -1, 1, -1)
        if z.sum() > 60: out.append(np.argwhere(z)[:, ::-1])
    return out
def mesure(nom, code):
    if code != "deja": print(subprocess.run([sys.executable, "chaussures.py", code + "=" + nom], capture_output=True, text=True, env=os.environ | {"SERIE": "tmp"}).stdout.strip())
    t = next((s["template"] for c, s in P["shoes"].items() if c == code), None)
    # premiere estimation par pose du pied, d'apres une premiere passe : sinon l'orteil 4 est pris pour son voisin
    pose = "nu" if not t else "leve" if t in ("flat_fb_6mm", "flat_peep4_5mm") else "serre" if t.startswith("flat") else "talon"
    D = {"nu": (0, 0, [0] * 5), "leve": (2.5, 10, [0] * 5), "serre": (2.4, 10, [-2.5, .6, 3, 5.3, 7.6]), "talon": (-41, -81.5, [-2.5, 2.4, 3.6, 4.8, 5.9])}[pose]
    BIAIS = (1, -1.7, 1.2) # du pivot du modele au centre du vernis vu
    att = {i: {k: NU[i][k] + (d + e) / 1000 for k, d, e in zip("xyz", (D[0], D[1], D[2][i - 1] * (1 if C == "L" else -1)), BIAIS)} for i in range(1, 6)}
    pts = {i: {"avant": [], "arriere": [], "centre": []} for i in range(1, 6)}; der = None
    for v, c in VUES.items():
        subprocess.run([sys.executable, "camera.py", c]); time.sleep(1.5); im = photo("m_%s_%s" % (nom, v)); R, p, r, f = axes(); cam = Cam(p, r, f, im.size); T = taches(im); der = R
        for i in range(1, 6):
            o = 10 if i == 1 else 20; e = np.array([att[i][k] for k in "xyz"]); q = cam.px(monde(R, o, e)); d = cam.px(monde(R, o, e + [.004, 0, 0])) - q; d /= np.linalg.norm(d)
            if not T: continue
            if len(T) == 5: # cinq ongles vus : ranges du gros au petit orteil, sans estimation
                a = cam.px(monde(R, 20, [att[2][k] for k in "xyz"])) - cam.px(monde(R, 20, [att[5][k] for k in "xyz"])); b = sorted(T, key=lambda b: -(b.mean(0) @ a))[i - 1]
            else: b = min(T, key=lambda b: np.linalg.norm(b.mean(0) - q))
            if len(T) != 5 and np.linalg.norm(b.mean(0) - q) > 4 * cam.k / 1000 / np.linalg.norm(monde(R, o, e) - p) : continue # a plus de 4 mm
            s = b @ d; lo, hi = np.percentile(s, [1, 99]); n = {"avant": b[s > hi - .12 * (hi - lo)].mean(0), "arriere": b[s < lo + .12 * (hi - lo)].mean(0), "centre": b.mean(0)}
            for k, w in n.items(): pts[i][k].append((R, o, cam.p, cam.rayon(w), v))
    out = {}
    for i, k3 in pts.items():
        if len(k3["centre"]) < 2: print(nom, i, "vu", len(k3["centre"]), "fois"); continue
        out[i] = {}
        for k, l in k3.items(): # rayons ramenes dans le repere de l'os : elle respire entre deux photos
            ray = []
            for R, o, p, d, _ in l: a = local(R, o, p); b = local(R, o, p + d) - a; ray.append((a, b / np.linalg.norm(b)))
            w, err = croise(ray); out[i][k] = [round(float(q), 5) for q in w]
            if k == "centre": out[i]["erreur_mm"] = round(err * 1000, 2); out[i]["vues"] = len(l)
    return out
if __name__ == "__main__":
    M = json.load(open(S)) if os.path.exists(S) else {}
    for a in sys.argv[1:]:
        nom, code = a.split("="); M[nom] = mesure(nom, code)
        for i, m in M[nom].items(): print(nom, i, "centre mm", [round(q * 1000, 1) for q in m["centre"]], "err", m["erreur_mm"], "vues", m["vues"], flush=True)
        json.dump(M, open(S, "w"), indent=1)
