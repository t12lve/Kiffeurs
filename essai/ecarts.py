"""Ecarts mesures entre chaque chaussure et le pied nu. ecarts.py"""
import json, numpy as np
import sys; M = json.load(open(r"D:\Kiffeur\essai\captures\mesures%s.json" % ("_R" if "R" in sys.argv else ""))); B = M["nu"]
for n, m in M.items():
    if n == "nu": continue
    o = []
    for i in "12345":
        if i not in m: o.append(i + ": -"); continue
        d = (np.array(m[i]["centre"]) - B[i]["centre"]) * 1000; a = lambda q: np.subtract(q["avant"], q["arriere"]); u, v = a(m[i]), a(B[i])
        o.append(f"{i}:{d[0]:+.1f},{d[1]:+.1f},{d[2]:+.1f}/{np.degrees(np.arctan2(u[1], u[0]) - np.arctan2(v[1], v[0])):+.0f},{np.degrees(np.arctan2(u[2], u[0]) - np.arctan2(v[2], v[0])):+.0f}/{m[i]['erreur_mm']:.1f}x{m[i]['vues']}")
    print(f"{n:6s}", "  ".join(o))
