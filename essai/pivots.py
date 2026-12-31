"""Place reelle des ongles 3D portes : pivot de chaque modele dans le repere de son os. pivots.py STYLE"""
import json, os, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from mesure_ongles import axes, local, L
import numpy as np
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_pivots.luau"; M = "KIF PIVOT %d" % (time.time() % 1e6)
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    for i = 1, 5 do
        local x, y, z = N("PED::GET_PED_BONE_COORDS", "h,u32,v3->v3", p, vise.joaat(if i == 1 then "SKEL_L_Toe10" else "SKEL_L_Toe20"), .04, 0, .01)
        local o = N("OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "v3,f32,u64,u64,b->h", x, y, z, 0.6, vise.mm3_64("kiffeurs_ongle_%s_l" .. i), 0, false)
        for _, a in { { 0, 0, 0 }, { 10, 0, 0 } } do local x, y, z = N("ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", o, a[1], a[2], a[3]); vise.log(string.format("%s %%d %%.5f,%%.5f,%%.5f", i, x, y, z)) end
    end
end)
''' % (sys.argv[1], M))
time.sleep(2); os.remove(F); R = axes()[0]; l = [x.split(M)[1].split() for x in open(L, encoding="utf-8", errors="replace") if M in x]; out = {}
for i in range(1, 6):
    a, b = [np.array([float(q) for q in w[1].split(",")]) for w in l if w[0] == str(i)]; o = 10 if i == 1 else 20
    u = local(R, o, a); v = local(R, o, b) - u; print(i, "pivot mm", [round(q * 1000, 2) for q in u], "rz %.1f" % np.degrees(np.arctan2(v[1], v[0])))
