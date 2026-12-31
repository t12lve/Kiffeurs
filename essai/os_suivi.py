"""Quel os suit vraiment les orteils ? Dernier etat mesure (mesure_ongles.py) exprime dans le repere de plusieurs os. os_suivi.py NOM ; COTE=R : droit."""
import os, sys, time, json, numpy as np
from mesure_ongles import axes, monde, local, S, C, L
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_suivi.luau"; M = "KIF SUIVI %d" % (time.time() % 1e6); OS = ["Calf", "Foot", "Toe0", "Toe10", "Toe20"]
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    for _, b in { "%s" } do
        local o = {}
        for _, a in { { 0, 0, 0 }, { 10, 0, 0 }, { 0, 10, 0 }, { 0, 0, 10 } } do local x, y, z = N("PED::GET_PED_BONE_COORDS", "h,u32,v3->v3", p, vise.joaat("SKEL_%s_" .. b), a[1], a[2], a[3]); table.insert(o, string.format("%%.5f,%%.5f,%%.5f", x, y, z)) end
        vise.log("%s " .. b .. " " .. table.concat(o, " "))
    end
end)
''' % ('", "'.join(OS), C, M))
time.sleep(1.5); os.remove(F)
R = {w[0]: [np.array([float(q) for q in v.split(",")]) for v in w[1:]] for x in open(L, encoding="utf-8", errors="replace") if M in x for w in [x.split(M)[1].split()]}
m = json.load(open(S))[sys.argv[1]]; s = 1 if C == "L" else -1
P = r"D:\Kiffeur\essai\captures\pied.json"; T = json.load(open(P)) if os.path.exists(P) else {}
rep = lambda b: np.array([v - R[b][0] for v in R[b][1:]]).T / np.linalg.norm(R[b][1] - R[b][0])
T[sys.argv[1] + C] = {"centres": {i: [round(float(q), 5) for q in local(R, "Foot", monde(R, "Toe10" if i == "1" else "Toe20", m[i]["centre"]))] for i in m if m[i]["erreur_mm"] < 1.5}, "tour": {b: (rep("Foot").T @ rep(b)).round(5).tolist() for b in ("Toe10", "Toe20")}}
json.dump(T, open(P, "w"), indent=1); print(C, sys.argv[1], {i: [round(v[0] * 1000, 1), round(v[1] * 1000, 1), round(v[2] * 1000 * s, 1)] for i, v in T[sys.argv[1] + C]["centres"].items()})
