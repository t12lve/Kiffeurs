"""Emmene Lucia ailleurs dans mon jeu d'essai. aller.py x,y,z[,cap] ; aller.py vue x,y,z,rx,ry,rz,fov : camera libre (sans argument : la rend)."""
import os, sys, time
D = r"D:\Kiffeur\runtime\native\scripts"; F = D + r"\kiffeurs_aller.luau"; V = D + r"\kiffeurs_vue.luau"; L = r"D:\Kiffeur\runtime\native\vise.log"
if len(sys.argv) < 2: os.path.exists(V) and os.remove(V); sys.exit()
if sys.argv[1] == "vue":
    a = [float(q) for q in sys.argv[2].split(",")]
    open(V, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, cam = vise.native.call, nil
vise.on_unload(function() if cam then N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", false, false, 0, true, false, 0); N("CAMERA::DESTROY_CAM", "i32,b->", cam, false); pcall(N, "STREAMING::CLEAR_FOCUS", "->") end end)
vise.on_tick(function() if cam or not vise.native.available() then return end
    pcall(N, "STREAMING::SET_FOCUS_POS_AND_VEL", "v3,v3->", %f, %f, %f, 0, 0, 0)
    cam = N("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", vise.joaat("DEFAULT_SCRIPTED_CAMERA"), %f, %f, %f, %f, %f, %f, %f, true, 2)
    N("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true); N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, false, 0, true, false, 0)
end)
''' % (*a[:3], *a)); sys.exit()
x, y, z, cap = ([float(q) for q in sys.argv[1].split(",")] + [0])[:4]; M = "KIF ALLER %d" % (time.time() % 1e6)
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, t, pas = vise.native.call, 0, 0
vise.on_tick(function(dt)
    if not vise.native.available() then return end; t += dt
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    if pas == 0 then pas = 1
        N("ENTITY::FREEZE_ENTITY_POSITION", "h,b->", p, true)
        pcall(N, "STREAMING::SET_FOCUS_POS_AND_VEL", "v3,v3->", %f, %f, %f, 0, 0, 0)
        N("ENTITY::SET_ENTITY_COORDS_NO_OFFSET", "h,v3,b,b,b,f32->", p, %f, %f, %f, false, false, true, 0); pcall(N, "ENTITY::SET_ENTITY_HEADING", "h,f32->", p, %f)
    elseif pas == 1 then
        pcall(N, "STREAMING::REQUEST_COLLISION_AT_COORD", "v3->", %f, %f, %f)
        if t > 9 then pas = 2; t = 0; pcall(N, "STREAMING::CLEAR_FOCUS", "->"); N("ENTITY::FREEZE_ENTITY_POSITION", "h,b->", p, false) end
    elseif pas == 2 and t > 3 then pas = 3
        local a, b, c = N("ENTITY::GET_ENTITY_COORDS", "h,b,b->v3", p, true, true); vise.log(string.format("%s %%.2f,%%.2f,%%.2f eau=%%s", a, b, c, tostring(select(2, pcall(N, "ENTITY::IS_ENTITY_IN_WATER", "h->b", p)))))
    end
end)
''' % (x, y, z, x, y, z, cap, x, y, z, M))
for _ in range(60):
    time.sleep(.5); l = [q for q in open(L, encoding="utf-8", errors="replace") if M in q]
    if l: print(l[-1].split(M)[1].strip()); break
os.remove(F)
