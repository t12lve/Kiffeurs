--!nocheck
-- Kiffeurs, outil de developpement : attache un objet du jeu a un orteil. Valeurs remplies par bague.py.
local N, RUN = vise.native.call, "@RUN@"
local ITEMS = {@ITEMS@} -- { model, bone, scale, x, y, z, rx, ry, rz }
local function log(s) vise.log("KIF " .. RUN .. " " .. s) end
local made, started = {}, false
local function drop() for _, o in made do pcall(N, "ENTITY::DETACH_ENTITY", "h,b,b->", o, false, false); pcall(N, "OBJECT::DELETE_OBJECT", "buf->", buffer.fromstring(o)) end; made = {} end
vise.on_unload(drop)
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    local ped = N("PLAYER::PLAYER_PED_ID", "->h")
    for _, name in { "SKEL_L_Foot", "SKEL_L_Toe0", "SKEL_L_Toe1", "SKEL_L_Toe10", "SKEL_L_Toe11", "SKEL_L_Toe12", "SKEL_L_Toe20", "SKEL_L_Toe21", "SKEL_L_Toe22", "SKEL_L_Toe30", "SKEL_L_Toe40", "SKEL_L_Toe50" } do
        local b = N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(name))
        if b >= 0 then
            local x, y, z = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", ped, b)
            log(string.format("OS %s %d %.4f %.4f %.4f", name, b, x, y, z))
        end
    end
    for i, j in ITEMS do
        local model = vise.mm3_64(j[1])
        local x, y, z = N("ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", ped, 0, 0.4, 1.4 + i * 0.12)
        pcall(N, "STREAMING::REQUEST_MODEL", "u64,b->", model, false)
        local t = 0
        while t < 3000 and N("STREAMING::HAS_MODEL_LOADED", "u64->b", model) ~= true do vise.wait(50); t += 50 end
        local ok, r = pcall(N, "VISE::_CREATE_OBJECT", "u64,v3,b->i32", model, x, y, z, false)
        local o
        t = 0
        while t < 4000 do
            local ok2, h = pcall(N, "OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "v3,f32,u64,u64,b->h", x, y, z, 0.1, model, 0, false)
            if ok2 and vise.native.handle_valid(h) then o = h; break end
            vise.wait(50); t += 50
        end
        log("OBJET " .. j[1] .. " " .. tostring(ok) .. " " .. tostring(r) .. " trouve=" .. tostring(o) .. " " .. t)
        if o then
            table.insert(made, o)
            pcall(N, "ENTITY::SET_ENTITY_COLLISION", "h,b,b,b->", o, false, false, false)
            local s1, e1 = pcall(N, "OBJECT::_SET_OBJECT_SCALE", "h,f32->", o, j[3])
            local bone = N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(j[2]))
            local s2, e2 = pcall(N, "ENTITY::ATTACH_ENTITY_TO_ENTITY", "h,h,i32,v3,v3,b,b,b,b,i32->", o, ped, bone, j[4], j[5], j[6], math.rad(j[7]), math.rad(j[8]), math.rad(j[9]), false, false, false, true, 2)
            vise.wait(200)
            local ax, ay, az = N("ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", o, 0, 0, 0)
            log(string.format("POSE %s echelle=%s %s attache=%s %s a %.4f %.4f %.4f", j[2], tostring(s1), tostring(e1), tostring(s2), tostring(e2), ax, ay, az))
            for _, d in { { 0.1, 0, 0 }, { 0, 0.1, 0 }, { 0, 0, 0.1 } } do
                local bx, by, bz = N("ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", o, d[1], d[2], d[3])
                log(string.format("AXE %.3f %.3f %.3f", (bx - ax) * 10, (by - ay) * 10, (bz - az) * 10))
            end
        end
    end
    log("FIN")
end)
