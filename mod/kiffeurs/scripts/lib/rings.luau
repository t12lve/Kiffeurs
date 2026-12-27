--!nocheck
-- Toe rings and ankle chains: the game's own ring prop, or a model of ours, pinned to her foot. step() may wait: call it from the worker.
local Rings = {}

local N = vise.native.call
local MODEL = "prop_am_ped_ring_01a"
local LOAD_LIMIT, FIND_LIMIT, STEP = 3000, 4000, 50 -- ms
-- a toe of the left foot, in the axes of its bone: x to the tip, y up, z to the big toe. The right foot is its mirror.
local TOES = {
    { bone = "Toe10", scale = 1.42, x = 0.020, y = -0.003, z = 0.002, turn = 90 },
    { bone = "Toe20", scale = 1.0, x = 0.026, y = 0.0045, z = 0.0447, turn = 82 },
    { bone = "Toe20", scale = 0.98, x = 0.021, y = 0.0033, z = 0.0290, turn = 90 },
}
-- the same for the models of modeles/kiffeurs, which are made to her size. The ankle is measured down the calf.
local OURS = {
    { bone = "Toe10", scale = 1, x = 0.020, y = -0.0004, z = 0.002, turn = 90 },
    { bone = "Toe20", scale = 1.06, x = 0.025, y = 0.0055, z = 0.0432, turn = 86 },
    { bone = "Toe20", scale = 1.17, x = 0.021, y = 0.0042, z = 0.0291, turn = 90 },
    [0] = { bone = "Calf", scale = 1, x = 0.365, y = 0.0135, z = -0.0075, turn = -90 },
}
local ANKLE = { "L0" }
-- slot -> objects, the ped that carries them, the catalogue id
-- objects asked for that the game had not made in time: it may make them later, where nobody wears them
local late, LATE = {}, 2400 -- looks, about 5 min
local sets = { ring = { worn = {}, shown = "none" }, ank = { worn = {}, shown = "none" } }

local function call(...)
    local ok, v = pcall(N, ...)
    return if ok then v else nil
end

-- "L2" -> bone name, scale, x, y, z, turn in degrees
function Rings.spot(pose, ours)
    local side, toe = string.sub(pose, 1, 1), (if ours then OURS else TOES)[tonumber(string.sub(pose, 2, 2))]
    if not toe or (side ~= "L" and side ~= "R") then return nil end
    local left = side == "L"
    return "SKEL_" .. side .. "_" .. toe.bone, toe.scale, toe.x, toe.y, if left then toe.z else -toe.z, if left then toe.turn else 180 - toe.turn
end

local function drop(set)
    for _, o in set.worn do
        call("ENTITY::DETACH_ENTITY", "h,b,b->", o, false, false)
        call("OBJECT::DELETE_OBJECT", "buf->", buffer.fromstring(o))
    end
    set.worn, set.ped, set.shown = {}, nil, "none"
end
function Rings.drop() drop(sets.ring); drop(sets.ank) end

local function near(model, x, y, z)
    local h = call("OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "v3,f32,u64,u64,b->h", x, y, z, 0.05, model, 0, false)
    return if h and vise.native.handle_valid(h) then h else nil
end

local function sweep(ped)
    for i = #late, 1, -1 do
        local l = late[i]
        local o = near(l.model, l.x, l.y, l.z)
        if o and not (ped and call("ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "h,h->b", o, ped)) then
            call("OBJECT::DELETE_OBJECT", "buf->", buffer.fromstring(o))
            table.remove(late, i)
        else
            l.looks -= 1
            if l.looks <= 0 then table.remove(late, i) end
        end
    end
end

local function wait_for(limit, test)
    for _ = 1, limit / STEP do
        local v = test()
        if v then return v end
        vise.wait(STEP)
    end
    return nil
end

local function still_on(ped, worn)
    for _, o in worn do
        if call("ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "h,h->b", o, ped) ~= true then return false end
    end
    return true
end

local function put(ped, set, pose, i, name)
    local bone, scale, x, y, z, turn = Rings.spot(pose, name ~= nil)
    local index = if bone then call("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(bone)) else nil
    if not index or index < 0 then return false end
    local model = vise.mm3_64(name or MODEL)
    -- made inside her body, where nobody sees it before it is pinned; 12 cm apart, so that each one is found
    local ok, px, py, pz = pcall(N, "ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", ped, 0, 0, i * 0.12 - 0.3)
    if not ok or call("VISE::_CREATE_OBJECT", "u64,v3,b->i32", model, px, py, pz, false) == nil then return false end
    local o = wait_for(FIND_LIMIT, function() return near(model, px, py, pz) end)
    if not o then
        table.insert(late, { model = model, x = px, y = py, z = pz, looks = LATE })
        return false
    end
    table.insert(set.worn, o)
    call("ENTITY::SET_ENTITY_COLLISION", "h,b,b,b->", o, false, false, false)
    call("OBJECT::_SET_OBJECT_SCALE", "h,f32->", o, scale)
    call("ENTITY::ATTACH_ENTITY_TO_ENTITY", "h,h,i32,v3,v3,b,b,b,b,i32->", o, ped, index, x, y, z, 0, math.rad(turn), 0, false, false, false, true, 2)
    return true
end

-- puts the "ring" or the "ank" of a catalogue item on her, or takes it off (item = nil). Returns the id she wears now, or "none"
function Rings.step(slot, ped, item)
    local set = sets[slot]
    sweep(ped)
    local id = if item and ped then item.id else "none"
    if id == set.shown and (id == "none" or (ped == set.ped and still_on(ped, set.worn))) then return id end
    drop(set)
    if id == "none" then return id end
    local model = vise.mm3_64(item.model or MODEL)
    call("STREAMING::REQUEST_MODEL", "u64,b->", model, false)
    if not wait_for(LOAD_LIMIT, function() return call("STREAMING::HAS_MODEL_LOADED", "u64->b", model) == true end) then return "none" end
    for i, pose in item.poses or ANKLE do
        if not put(ped, set, pose, i, item.model) then drop(set); return "none" end
    end
    set.ped, set.shown = ped, id
    return id
end

return Rings
