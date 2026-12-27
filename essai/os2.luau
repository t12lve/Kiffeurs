--!nocheck
local N = vise.native.call
local Q = {}
local function log(s) table.insert(Q, s) end
vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF O2 " .. table.remove(Q, 1)) end end)
local done = false
vise.on_tick(function()
    if done or not vise.native.available() then return end
    done = true
    local me = N("PLAYER::PLAYER_PED_ID", "->h")
    local x0, y0, z0 = N("ENTITY::GET_ENTITY_COORDS", "h,b->v3", me, true)
    local fx, fy = N("ENTITY::GET_ENTITY_FORWARD_VECTOR", "h->v3", me)
    local name = {}
    for _, side in { "L", "R" } do for _, stem in { "Toe", "Foot", "Calf", "Ball", "Heel", "Ankle", "Metatarsal" } do for _, pre in { "SKEL_", "MH_", "RB_", "IK_", "PH_", "SM_", "FB_" } do for i = -1, 60 do
        local n = pre .. side .. "_" .. stem .. (if i < 0 then "" else tostring(i))
        local b = N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", me, vise.joaat(n)); if b >= 0 then name[b] = n end
    end end vise.wait(0) end end
    local ids = {}; for b in name do ids[b] = true end; for b = 1, 62 do ids[b] = true end
    for b in ids do
        local x, y, z = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", me, b)
        log(string.format("%d %s avant=%.3f droite=%.3f haut=%.3f", b, name[b] or "?", (x - x0) * fx + (y - y0) * fy, (x - x0) * fy - (y - y0) * fx, z - z0))
    end
    log("FIN")
end)
