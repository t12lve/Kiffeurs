--!nocheck
-- Foot skin cleanliness, dirt, wetness, sheen (live natives) and HD .dgtex texture pack state for Lucia.
-- Applies once per change (never spammed on every tick, so it never interferes with outfit swaps).
local Skin = {}

Skin.call = vise.native.call -- tests may swap this or use T.fake
local LUCIA_PERSCHAR = 0xD058819F -- verified fallback from metapeds.#mt / essai/propre.py
local DIRT_ZONE_LOWER = 0x186C51D3 -- joaat("lowerzone"): feet & legs (game_scarlett_master.exe 0x0276D46E -> .rdata:0x6161C90)
Skin.DIRT_ZONE_LOWER = DIRT_ZONE_LOWER

Skin.MODES = { "own", "clean", "glow", "damp", "dust", "dirty", "filthy" }
Skin.PACKS = { "stock", "clean", "deep", "sand", "dirty" }

local saved = vise.storage.get("skin")
if type(saved) ~= "table" then saved = {} end
Skin.want = if table.find(Skin.MODES, saved.want) then saved.want else "own"
Skin.pack = if table.find(Skin.PACKS, saved.pack) then saved.pack else "clean"
Skin.applied = "own" -- last live mode actually applied to the current ped
Skin.rev = 0

local pending = false
local last_ped = nil
local restore_wash = false -- when returning to "own" after forcing dirt/wet/glow, wash once

local function keep()
    Skin.rev += 1
    vise.storage.set("skin", { want = Skin.want, pack = Skin.pack })
end

local function quiet(name, sig, ...)
    local ok, v = pcall(Skin.call, name, sig, ...)
    return ok, v
end

local function perschar_hash(ped)
    local ok1, idx = quiet("PERSCHAR::_GET_PERSCHAR_INDEX_FROM_PED_INDEX", "h->h", ped)
    if ok1 and idx and vise.native.handle_valid(idx) then
        local ok2, h = quiet("PERSCHAR::_GET_PERSCHAR_INFO_HASH", "h->i32", idx)
        if ok2 and type(h) == "number" and h ~= 0 then
            return h % 4294967296
        end
    end
    return LUCIA_PERSCHAR
end

local function wash(ped, qui)
    quiet("PED::CLEAR_PED_BLOOD_DAMAGE", "h->", ped)
    quiet("PED::CLEAR_PED_ENV_DIRT", "h->", ped)
    quiet("PED::CLEAR_PED_WETNESS", "h->", ped)
    quiet("PED::_CLEAR_PED_SWEAT", "h->", ped)
    quiet("PED::SET_PED_SWEAT", "h,f32->", ped, -1.0) -- clears script sweat override flag [comp+0x368]
    quiet("PED::_SET_OUTFIT_DIRT_LEVEL", "h,f32->", ped, 0.0)
    quiet("PERSCHAR::_RESET_PERSCHAR_DIRT", "u32->", qui)
    quiet("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY", "u32,f32->", qui, 1.0) -- restore stock shader multiplier ([CCustomShaderEffectPed+0xA4]=1.0f)
end

local function apply_mode(ped, mode)
    local qui = perschar_hash(ped)
    if mode == "own" then
        if restore_wash then
            wash(ped, qui)
            restore_wash = false
        end
        return true
    elseif mode == "clean" then
        wash(ped, qui)
        return true
    elseif mode == "glow" then
        wash(ped, qui)
        -- Ped-local Z: soles=-1.006, ankles=-0.85, knees=-0.50, pelvis=0.0.
        -- Subtle satin sheen on feet & ankles (no full-body SET_PED_SWEAT, no _SET_PED_VISUAL_WETNESS_RANGE which greys skin).
        quiet("PED::SET_PED_WETNESS_HEIGHT", "h,f32->", ped, -0.78)
        quiet("PED::_SET_PED_WETNESS_AMOUNT", "h,f32->", ped, 0.45)
        return true
    elseif mode == "damp" then
        wash(ped, qui)
        -- Glossy wet feet & ankles ([-2.0, -0.78]); _SET_PED_VISUAL_WETNESS_RANGE omitted because (-2, 2) greys out skin.
        quiet("PED::SET_PED_WETNESS_HEIGHT", "h,f32->", ped, -0.78)
        quiet("PED::_SET_PED_WETNESS_AMOUNT", "h,f32->", ped, 0.90)
        return true
    elseif mode == "dust" or mode == "dirty" or mode == "filthy" then
        local level = if mode == "dust" then 0.35 elseif mode == "dirty" then 0.75 else 1.0
        quiet("PED::CLEAR_PED_WETNESS", "h->", ped)
        quiet("PED::_CLEAR_PED_SWEAT", "h->", ped)
        quiet("PED::SET_PED_SWEAT", "h,f32->", ped, -1.0)
        -- Populate/update lowerzone (feet & legs) dirt decals even after a wash, keeping shader intensity at 1.0
        -- so opacity is linear (level * 1.0) instead of zero (0 * level) or squared (level * level).
        quiet("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL", "u32,u32,f32->", qui, DIRT_ZONE_LOWER, level)
        quiet("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY", "u32,f32->", qui, 1.0)
        quiet("PED::_SET_OUTFIT_DIRT_LEVEL", "h,f32->", ped, level)
        return true
    end
    return false
end

function Skin.choose(mode)
    if not table.find(Skin.MODES, mode) then return false end
    if mode == "own" and (Skin.want ~= "own" or Skin.applied ~= "own") then
        restore_wash = true
    elseif mode ~= "own" then
        restore_wash = false
    end
    Skin.want = mode
    pending = true
    keep()
    return true
end

function Skin.choose_pack(preset)
    if not table.find(Skin.PACKS, preset) then return false end
    if Skin.pack == preset then return true end
    Skin.pack = preset
    keep()
    return true
end

function Skin.reset()
    if Skin.want ~= "own" or Skin.applied ~= "own" then
        restore_wash = true
        pending = true
    end
    Skin.want = "own"
    keep()
end

-- Queue a single re-application after an outfit swap (which can clear wetness/dirt).
function Skin.reapply()
    if Skin.want ~= "own" then
        pending = true
    end
end

-- Call from tick worker when Lucia is present and NOT busy dressing.
-- Applies at most once per state change (or once after a new ped handle appears if auto=true).
function Skin.step(ped, busy, auto)
    if not ped or busy then return false end
    if ped ~= last_ped then
        last_ped = ped
        if auto and Skin.want ~= "own" then
            pending = true
        end
    end
    if not pending then return false end
    if apply_mode(ped, Skin.want) then
        pending = false
        if Skin.applied ~= Skin.want then
            Skin.applied = Skin.want
            Skin.rev += 1
        end
        return true
    end
    return false
end

-- For tests: reset runtime tracking without clearing storage
function Skin._reset_runtime()
    pending = false
    last_ped = nil
    restore_wash = false
    Skin.applied = "own"
end

return Skin
