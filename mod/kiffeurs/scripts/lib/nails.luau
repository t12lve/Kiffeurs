--!nocheck
-- 3D long toenail plates: per-toe pivot-centered models (_l1.._l5, _r1.._r5) pinned to Lucia's toe bones.
-- step() may wait: call it from the worker.
local Nails = {}
local ok_sp, ShoeProfiles = pcall(require, "@/shoe_profiles")
if not ok_sp then ShoeProfiles = require("kiffeurs/shoe_profiles") end

local N = vise.native.call
local LOAD_LIMIT, FIND_LIMIT, STEP = 3000, 4000, 50 -- ms

Nails.SPOTS = ShoeProfiles.BARE.spots

local late, LATE = {}, 2400 -- objects spawned too late to catch in time, swept later
local state = { worn = {}, ped = nil, shown = "own", profile_id = nil }

local function call(...)
    local ok, v = pcall(N, ...)
    return if ok then v else nil
end

function Nails.drop()
    for _, o in state.worn do
        call("ENTITY::DETACH_ENTITY", "h,b,b->", o, false, false)
        call("OBJECT::DELETE_OBJECT", "buf->", buffer.fromstring(o))
    end
    state.worn, state.ped, state.shown, state.profile_id = {}, nil, "own", nil
end

local function near(model, x, y, z)
    local h = call("OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "v3,f32,u64,u64,b->h", x, y, z, 0.5, model, 0, false)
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

local function preload(spots, base_model)
    local models = {}
    for _, spot in spots do
        local m = vise.mm3_64(base_model .. spot.suffix)
        table.insert(models, m)
        call("STREAMING::REQUEST_MODEL", "u64,b->", m, false)
    end
    return wait_for(LOAD_LIMIT, function()
        for _, m in models do
            if call("STREAMING::HAS_MODEL_LOADED", "u64->b", m) ~= true then return false end
        end
        return true
    end) == true
end

local function put(ped, spot, i, model_name)
    local index = call("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat(spot.bone))
    if not index or index < 0 then return false end
    local model = vise.mm3_64(model_name)
    if call("STREAMING::HAS_MODEL_LOADED", "u64->b", model) ~= true then
        call("STREAMING::REQUEST_MODEL", "u64,b->", model, false)
        if not wait_for(LOAD_LIMIT, function() return call("STREAMING::HAS_MODEL_LOADED", "u64->b", model) == true end) then return false end
    end
    local ok, px, py, pz = pcall(N, "ENTITY::GET_OFFSET_FROM_ENTITY_IN_WORLD_COORDS", "h,v3->v3", ped, 0, 0, i * 0.12 - 0.3)
    if not ok or call("VISE::_CREATE_OBJECT", "u64,v3,b->i32", model, px, py, pz, false) == nil then return false end
    local o = wait_for(FIND_LIMIT, function() return near(model, px, py, pz) end)
    if not o then
        table.insert(late, { model = model, x = px, y = py, z = pz, looks = LATE })
        return false
    end
    table.insert(state.worn, o)
    call("ENTITY::SET_ENTITY_COLLISION", "h,b,b,b->", o, false, false, false)
    if spot.scale ~= 1 then call("OBJECT::_SET_OBJECT_SCALE", "h,f32->", o, spot.scale) end
    call("ENTITY::ATTACH_ENTITY_TO_ENTITY", "h,h,i32,v3,v3,b,b,b,b,i32->", o, ped, index,
        spot.x, spot.y, spot.z, math.rad(spot.rx), math.rad(spot.ry), math.rad(spot.rz),
        false, false, false, true, 2)
    return true
end

-- Attaches per-toe 3D nail models for `item` + `profile` onto `ped`, or detaches them when `item == nil` or `ped == nil`.
-- Preloads all models in parallel before swapping so barefoot <-> open-toe <-> peep-toe switches without flicker.
-- Returns the active nail style id, or "own" when detached.
function Nails.step(ped, item, profile)
    sweep(ped)
    profile = profile or ShoeProfiles.BARE
    local profile_id = profile.id or "bare"
    local id = if item and item.model and ped and profile.kind ~= "closed" then item.id else "own"
    if id == state.shown and (id == "own" or (ped == state.ped and profile_id == state.profile_id and still_on(ped, state.worn))) then return id end
    if id == "own" then
        Nails.drop()
        return "own"
    end
    local spots = profile.spots or ShoeProfiles.BARE.spots
    if #spots == 0 or not preload(spots, item.model) then
        Nails.drop()
        return "own"
    end
    Nails.drop()
    for i, spot in spots do
        if not put(ped, spot, i, item.model .. spot.suffix) then Nails.drop(); return "own" end
    end
    state.ped, state.shown, state.profile_id = ped, id, profile_id
    return id
end

return Nails
