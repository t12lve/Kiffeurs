"""Fige le temps du jeu d'essai quand Lucia a la main droite sur la hanche. figer.py (sans argument : attend et fige) ; figer.py non : rend le temps."""
import os, sys, time
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_figer.luau"; L = r"D:\Kiffeur\runtime\native\vise.log"
if len(sys.argv) > 1: os.path.exists(F) and os.remove(F); sys.exit()
R = "KIF fige " + time.strftime("%H%M%S")
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, bien, fait = vise.native.call, 0, false
local function z(p, b) local _, _, v = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", p, N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", p, vise.joaat(b))); return v end
vise.on_unload(function() pcall(N, "MISC::SET_TIME_SCALE", "f32->", 1.0) end)
vise.on_tick(function(dt)
    if fait or not vise.native.available() then return end
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    bien = if z(p, "SKEL_R_Hand") - z(p, "SKEL_Pelvis") > 0.11 then bien + dt else 0
    if bien > 3 then fait = true; N("MISC::SET_TIME_SCALE", "f32->", 0.0); vise.log("%s") end
end)
''' % R)
t = time.time()
while time.time() - t < 200:
    if R in open(L, encoding="utf-8", errors="replace").read(): print("fige, %.0f s" % (time.time() - t)); sys.exit(0)
    time.sleep(1)
sys.exit("pose jamais vue")
