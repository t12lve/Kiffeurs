--!nocheck
-- Kiffeurs, outil de developpement : liste les os pres du sol sur le personnage joue. N'ecrit rien dans le jeu.
local N = vise.native.call
local Q = {}
local function log(s) table.insert(Q, s) end
vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF OS " .. table.remove(Q, 1)) end end)
local done = false
vise.on_tick(function()
    if done or not vise.native.available() then return end
    done = true
    local me = N("PLAYER::PLAYER_PED_ID", "->h")
    local n = N("VISE::_PED_BONE_COUNT", "h->i32", me)
    local px, py, pz = N("ENTITY::GET_ENTITY_COORDS", "h,b->v3", me, true)
    local fx, fy = N("ENTITY::GET_ENTITY_FORWARD_VECTOR", "h->v3", me)
    log(string.format("nombre=%d modele=%s pos=%.2f %.2f %.2f avant=%.2f %.2f", n, N("ENTITY::GET_ENTITY_MODEL", "h->u64", me), px, py, pz, fx, fy))
    local low = math.huge; local all = {}
    for i = 0, n - 1 do
        local x, y, z = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", me, i)
        if math.abs(x - px) < 3 and math.abs(y - py) < 3 then all[i] = { x - px, y - py, z }; low = math.min(low, z) end
        if i % 60 == 59 then vise.wait(0) end
    end
    for i = 0, n - 1 do local b = all[i]; if b and b[3] < low + 0.22 then
        log(string.format("%d avant=%.3f droite=%.3f haut=%.3f", i, b[1] * fx + b[2] * fy, b[1] * fy - b[2] * fx, b[3] - low))
    end end
    for _, name in { "skel_l_foot", "skel_r_foot", "SKEL_L_Foot", "SKEL_L_Toe0", "SKEL_L_Toe01", "SKEL_L_Toe11", "SKEL_L_BigToe", "skel_l_toe0", "skel_l_toe00", "skel_l_toe01", "skel_l_toe10", "skel_l_toe1", "skel_l_ball", "l_foot", "foot_l", "ball_l" } do
        log("NOM " .. name .. " " .. N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", me, vise.joaat(name)))
    end
    log("FIN")
end)
