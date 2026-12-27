"""Camera d'essai collee au pied gauche. camera.py avant,cote,haut,fov[,os[,lumiere]] en metres depuis les orteils (sans argument : rend la camera)."""
import os, sys
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_camera.luau"
if len(sys.argv) < 2: os.path.exists(F) and os.remove(F); sys.exit()
a = sys.argv[1].split(","); base = a[4] if len(a) > 4 else "SKEL_L_Toe20"
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, cam = vise.native.call, nil
local function bone(p, n) return vector.create(N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", p, N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", p, vise.joaat(n)))) end
vise.on_unload(function() if cam then N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", false, false, 0, true, false, 0); N("CAMERA::DESTROY_CAM", "i32,b->", cam, false) end end)
vise.on_tick(function()
    if not vise.native.available() then return end
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    local at, heel, tip = bone(p, "%s"), bone(p, "SKEL_L_Foot"), bone(p, "SKEL_L_Toe0")
    local f = vector.normalize(vector.create(tip.x - heel.x, tip.y - heel.y, 0)); local s = vector.create(-f.y, f.x, 0)
    local c = at + f * %s + s * %s + vector.create(0, 0, %s)
    if not cam then
        cam = N("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", vise.joaat("DEFAULT_SCRIPTED_CAMERA"), c.x, c.y, c.z, 0, 0, 0, %s, true, 2)
        N("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true); N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, false, 0, true, false, 0)
    end
    N("CAMERA::SET_CAM_COORD", "i32,v3,b->", cam, c.x, c.y, c.z, false); N("CAMERA::POINT_CAM_AT_COORD", "i32,v3->", cam, at.x, at.y, at.z)
    N("GRAPHICS::DRAW_LIGHT_WITH_RANGE", "v3,i32,i32,i32,f32,f32->", c.x + s.x * .2, c.y + s.y * .2, c.z + .15, 255, 235, 220, 2.0, %s)
end)
''' % (base, *a[:3], a[3], a[5] if len(a) > 5 else 500.0))
