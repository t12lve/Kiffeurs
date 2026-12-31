"""Ecrit dans vise.log, tant que le fichier existe, le repere monde des os des orteils et la camera. Sert a mesure_ongles.py. Pied gauche ; variable COTE=R : pied droit. mesure_axes.py non : arrete."""
import os, sys
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_mesure.luau"
if len(sys.argv) > 1: os.path.exists(F) and os.remove(F); sys.exit()
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, t, n = vise.native.call, 0, 0
local function v(...) local x, y, z = N(...); return string.format("%.5f,%.5f,%.5f", x, y, z) end
vise.on_tick(function(dt)
    t += dt; if t < 0.2 or not vise.native.available() then return end; t = 0; n += 1
    local p, o = N("PLAYER::PLAYER_PED_ID", "->h"), {}
    for _, b in { "SKEL_@_Toe10", "SKEL_@_Toe20" } do
        for _, a in { { 0, 0, 0 }, { 10, 0, 0 }, { 0, 10, 0 }, { 0, 0, 10 } } do table.insert(o, v("PED::GET_PED_BONE_COORDS", "h,u32,v3->v3", p, vise.joaat(b), a[1], a[2], a[3])) end
    end
    table.insert(o, v("CAMERA::GET_FINAL_RENDERED_CAM_COORD", "->v3")); table.insert(o, v("CAMERA::GET_FINAL_RENDERED_CAM_ROT", "i32->v3", 2)); table.insert(o, string.format("%.4f", N("CAMERA::GET_FINAL_RENDERED_CAM_FOV", "->f32")))
    for i = 1, 11, 4 do vise.log("KIF REPERE " .. n .. " " .. i .. " " .. table.concat(o, " ", i, math.min(i + 3, 11))) end -- le journal coupe les lignes longues
end)
'''.replace("@", os.environ.get("COTE", "L")))
