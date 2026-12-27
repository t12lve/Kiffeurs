--!nocheck
-- Toe rings (beta): the game's own ring prop, resized and pinned to her toes. step() may wait: call it from the worker.
local Rings = {}

local N = vise.native.call
local MODEL = "prop_am_ped_ring_01a"
local LOAD_LIMIT, FIND_LIMIT, STEP = 3000, 4000, 50 -- ms
-- a toe of the left foot, in the axes of its bone: x to the tip, y up, z to the big toe. The right foot is its mirror.
local TOES = {
    { bone = "Toe10", scale = 1.45, x = 0.020, y = -0.002, z = 0.002, turn = 90 },
    { bone = "Toe20", scale = 0.95, x = 0.026, y = 0.005, z = 0.0465, turn = 80 },
    { bone = "Toe20", scale = 0.90, x = 0.021, y = 0.004, z = 0.0305, turn = 90 },
}
local worn, on_ped, shown = {}, nil, "none" -- objects, the ped that carries them, the catalogue id

local function call(...)
    local ok, v = pcall(N, ...)
    return if ok then v else nil
end

-- "L2" -> bone name, scale, x, y, z, turn in degrees
function Rings.spot(pose)
    local side, toe = string.sub(pose, 1, 1), TOES[tonumber(string.sub(pose, 2, 2))]
    if not toe or (side ~= "L" and side ~= "R") then return nil end
    local left = side == "L"
    return "SKEL_" .. side .. "_" .. toe.bone, toe.scale, toe.x, toe.y, if left then toe.z else -toe.z, if left then toe.turn else 180 - toe.turn
end

function Rings.drop()
    for _, o in worn do
        call("ENTITY::DETACH_ENTITY", "h,b,b->", o, false, false)
        call("OBJECT::DELETE_OBJECT", "buf->", buffer.fromstring(o))
    end
    worn, on_ped, shown = {}, nil, "none"
end

local function wait_for(limit, test)
    for _ = 1, limit / STEP do
        local v = test()
        if v then return v end
        vise.wait(STEP)
    end
    return nil
end

local function still_on(ped)
    for _, o in worn do
        if call("ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "h,h->b", o, ped) ~= true then return false end
    end
    return true
end

local function put(ped, pose, i)
    local bone, scale, x, y, z, turn = Rings.spot(pose)
    local index = if bone then call("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(bone)) else nil
    if not index or index < 0 then return false end
    local model = vise.mm3_64(MODEL)
    -- made inside her body, where nobody sees it before it is pinned; 12 cm apart, so that each one is found
    local ok, px, py, pz = pcall(N, "ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", ped, 0, 0, i * 0.12 - 0.3)
    if not ok or call("VISE::_CREATE_OBJECT", "u64,v3,b->i32", model, px, py, pz, false) == nil then return false end
    local o = wait_for(FIND_LIMIT, function()
        local h = call("OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "v3,f32,u64,u64,b->h", px, py, pz, 0.05, model, 0, false)
        return if h and vise.native.handle_valid(h) then h else nil
    end)
    if not o then return false end
    table.insert(worn, o)
    call("ENTITY::SET_ENTITY_COLLISION", "h,b,b,b->", o, false, false, false)
    call("OBJECT::_SET_OBJECT_SCALE", "h,f32->", o, scale)
    call("ENTITY::ATTACH_ENTITY_TO_ENTITY", "h,h,i32,v3,v3,b,b,b,b,i32->", o, ped, index, x, y, z, 0, math.rad(turn), 0, false, false, false, true, 2)
    return true
end

-- puts the rings of a catalogue item on her, or takes them off (item = nil). Returns the id she wears now, or "none"
function Rings.step(ped, item)
    local id = if item and ped then item.id else "none"
    if id == shown and (id == "none" or (ped == on_ped and still_on(ped))) then return shown end
    Rings.drop()
    if id == "none" then return shown end
    local model = vise.mm3_64(MODEL)
    call("STREAMING::REQUEST_MODEL", "u64,b->", model, false)
    if not wait_for(LOAD_LIMIT, function() return call("STREAMING::HAS_MODEL_LOADED", "u64->b", model) == true end) then return shown end
    for i, pose in item.poses do
        if not put(ped, pose, i) then Rings.drop(); return shown end
    end
    on_ped, shown = ped, id
    return shown
end

return Rings
