"""Camera d'essai face aux ongles de la main droite, quelle que soit la pose. ongles.py distance,fov,lumiere (sans argument : rend la camera)."""
import os, sys
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_camera.luau"
if len(sys.argv) < 2: os.path.exists(F) and os.remove(F); sys.exit()
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, cam = vise.native.call, nil
local function bone(p, n) return vector.create(N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", p, N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", p, vise.joaat(n)))) end
vise.on_unload(function() if cam then N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", false, false, 0, true, false, 0); N("CAMERA::DESTROY_CAM", "i32,b->", cam, false) end end)
vise.on_tick(function()
    if not vise.native.available() then return end
    local p = N("PLAYER::PLAYER_PED_ID", "->h")
    local a, b, c = bone(p, "SKEL_R_Finger12"), bone(p, "SKEL_R_Finger22"), bone(p, "SKEL_R_Finger32")
    local d = vector.normalize(b - bone(p, "SKEL_R_Finger21"))
    local n = vector.normalize(vector.cross(c - a, d)) -- the side of the nails
    local at = (a + b + c) / 3 + d * .006; local e = at + n * %s + d * .03
    if not cam then
        cam = N("CAMERA::CREATE_CAMERA_WITH_PARAMS", "u32,v3,v3,f32,b,i32->i32", vise.joaat("DEFAULT_SCRIPTED_CAMERA"), e.x, e.y, e.z, 0, 0, 0, %s, true, 2)
        N("CAMERA::SET_CAM_ACTIVE", "i32,b->", cam, true); N("CAMERA::RENDER_SCRIPT_CAMS", "b,b,i32,b,b,i32->", true, false, 0, true, false, 0)
    end
    N("CAMERA::SET_CAM_COORD", "i32,v3,b->", cam, e.x, e.y, e.z, false); N("CAMERA::POINT_CAM_AT_COORD", "i32,v3->", cam, at.x, at.y, at.z)
    N("GRAPHICS::DRAW_LIGHT_WITH_RANGE", "v3,i32,i32,i32,f32,f32->", e.x, e.y, e.z + .12, 255, 235, 220, 2.0, %s)
end)
''' % tuple(sys.argv[1].split(",")))
