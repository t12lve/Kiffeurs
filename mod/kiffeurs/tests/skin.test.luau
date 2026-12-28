--!nocheck
-- Live foot skin cleanliness, dirt, wetness, satin glow, and HD .dgtex pack state tests.
local T = require("vise_test")
local Skin = require("kiffeurs/skin")

local calls = {}
local function record(name, sig, ...)
    table.insert(calls, { name = name, sig = sig, args = { ... } })
    if name == "PERSCHAR::_GET_PERSCHAR_INDEX_FROM_PED_INDEX" then return T.handle(42) end
    if name == "PERSCHAR::_GET_PERSCHAR_INFO_HASH" then return 0xD058819F end
    return true
end

local function count_calls(name)
    local n = 0
    for _, c in calls do if c.name == name then n += 1 end end
    return n
end

local function last_call(name)
    for i = #calls, 1, -1 do if calls[i].name == name then return calls[i] end end
    return nil
end

local function setup()
    calls = {}
    Skin.call = record
    Skin.choose("own")
    Skin._reset_runtime()
    calls = {}
end

T.test("clean washes Lucia once and never spams repeated ticks", function()
    setup()
    local ped = T.handle(1)
    T.truthy(Skin.choose("clean"))
    T.equal(Skin.step(ped, false, true), true)
    T.equal(Skin.applied, "clean")
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
    T.equal(last_call("PERSCHAR::_RESET_PERSCHAR_DIRT").args[1], 0xD058819F)
    T.equal(count_calls("PED::CLEAR_PED_ENV_DIRT"), 1)
    T.equal(count_calls("PED::CLEAR_PED_WETNESS"), 1)
    T.equal(count_calls("PED::_CLEAR_PED_SWEAT"), 1)
    T.equal(last_call("PED::SET_PED_SWEAT").args[2], -1.0)
    T.equal(last_call("PED::_SET_OUTFIT_DIRT_LEVEL").args[2], 0.0)
    T.equal(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY").args[2], 1.0)
    -- Subsequent ticks do NOTHING (prevents outfit refusal bug documented in JOURNAL.md)
    for _ = 1, 10 do T.equal(Skin.step(ped, false, true), false) end
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
end)

T.test("dirty levels populate lowerzone dirt decals with linear intensity and outfit dirt", function()
    setup()
    local ped = T.handle(1)
    T.equal(Skin.DIRT_ZONE_LOWER, 0x186C51D3)
    for _, pair in { { "dust", 0.35 }, { "dirty", 0.75 }, { "filthy", 1.0 } } do
        calls = {}
        T.truthy(Skin.choose(pair[1]))
        T.equal(Skin.step(ped, false, true), true)
        T.equal(Skin.applied, pair[1])
        local cz = last_call("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL")
        local ci = last_call("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY")
        local co = last_call("PED::_SET_OUTFIT_DIRT_LEVEL")
        T.truthy(cz ~= nil and ci ~= nil and co ~= nil)
        T.equal(cz.sig, "u32,u32,f32->")
        T.equal(cz.args[1], 0xD058819F)
        T.equal(cz.args[2], 0x186C51D3)
        T.truthy(math.abs(cz.args[3] - pair[2]) < 1e-5)
        T.equal(ci.args[1], 0xD058819F)
        T.truthy(math.abs(ci.args[2] - 1.0) < 1e-5)
        T.truthy(math.abs(co.args[2] - pair[2]) < 1e-5)
    end
end)

T.test("wash followed by dirty transitions repopulate lowerzone and adjust cleanly", function()
    setup()
    local ped = T.handle(1)
    -- Clean removes decals first
    T.truthy(Skin.choose("clean"))
    T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 0)

    -- Going clean -> dust must spawn lowerzone decals via _SET_PERSCHAR_DIRT_ZONE_LEVEL
    calls = {}
    T.truthy(Skin.choose("dust"))
    T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 1)
    T.equal(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL").args[2], 0x186C51D3)
    T.truthy(math.abs(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL").args[3] - 0.35) < 1e-5)

    -- Stepping up dust -> filthy and back down filthy -> dust overwrites lowerzone level
    calls = {}
    T.truthy(Skin.choose("filthy")); T.equal(Skin.step(ped, false, true), true)
    T.truthy(math.abs(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL").args[3] - 1.0) < 1e-5)
    calls = {}
    T.truthy(Skin.choose("dust")); T.equal(Skin.step(ped, false, true), true)
    T.truthy(math.abs(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL").args[3] - 0.35) < 1e-5)

    -- Washing again resets decals and restores intensity=1.0
    calls = {}
    T.truthy(Skin.choose("clean")); T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 0)
    T.equal(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY").args[2], 1.0)
end)

T.test("glow and damp apply ankle-height wetness only with zero full-body sweat", function()
    setup()
    local ped = T.handle(1)
    T.truthy(Skin.choose("glow"))
    T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
    -- glow must clear full-body sweat, omit _SET_PED_VISUAL_WETNESS_RANGE, and apply subtle ankle-height sheen
    T.equal(last_call("PED::SET_PED_SWEAT").args[2], -1.0)
    T.equal(count_calls("PED::_SET_PED_VISUAL_WETNESS_RANGE"), 0)
    T.truthy(math.abs(last_call("PED::SET_PED_WETNESS_HEIGHT").args[2] - (-0.78)) < 1e-5)
    local glow_amount = last_call("PED::_SET_PED_WETNESS_AMOUNT").args[2]
    T.truthy(math.abs(glow_amount - 0.45) < 1e-5)

    calls = {}
    T.truthy(Skin.choose("damp"))
    T.equal(Skin.step(ped, false, true), true)
    T.equal(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY").args[2], 1.0)
    -- damp must clear prior wetness and sweat before setting height and amount (no _SET_PED_VISUAL_WETNESS_RANGE)
    local clear_idx, height_idx, amount_idx = 0, 0, 0
    for i, c in calls do
        if c.name == "PED::CLEAR_PED_WETNESS" then clear_idx = i end
        if c.name == "PED::SET_PED_WETNESS_HEIGHT" then height_idx = i end
        if c.name == "PED::_SET_PED_WETNESS_AMOUNT" then amount_idx = i end
    end
    T.truthy(clear_idx > 0 and clear_idx < height_idx and height_idx < amount_idx)
    T.equal(count_calls("PED::_SET_PED_VISUAL_WETNESS_RANGE"), 0)
    T.truthy(math.abs(last_call("PED::SET_PED_WETNESS_HEIGHT").args[2] - (-0.78)) < 1e-5)
    local damp_amount = last_call("PED::_SET_PED_WETNESS_AMOUNT").args[2]
    T.truthy(math.abs(damp_amount - 0.90) < 1e-5)
    T.truthy(damp_amount > glow_amount)
    T.equal(last_call("PED::SET_PED_SWEAT").args[2], -1.0)
end)

T.test("waits while dressing is busy and re-applies when ped handle changes", function()
    setup()
    local ped1, ped2 = T.handle(1), T.handle(2)
    T.truthy(Skin.choose("dirty"))
    -- Busy dressing: must defer!
    T.equal(Skin.step(ped1, true, true), false)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 0)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 0)
    -- Idle: applies once
    T.equal(Skin.step(ped1, false, true), true)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 1)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 1)
    -- New ped handle (respawn / back from Jason) with auto=true: re-applies once
    T.equal(Skin.step(ped2, false, true), true)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 2)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 2)
    -- Same ped2 again: no spam
    T.equal(Skin.step(ped2, false, true), false)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 2)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 2)
end)

T.test("reset washes forced dirt once and returns to natural", function()
    setup()
    local ped = T.handle(1)
    Skin.choose("filthy"); Skin.step(ped, false, true)
    calls = {}
    Skin.reset()
    T.equal(Skin.want, "own")
    T.equal(Skin.step(ped, false, true), true)
    T.equal(Skin.applied, "own")
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
    T.equal(last_call("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY").args[2], 1.0)
    T.equal(Skin.step(ped, false, true), false)
end)

T.test("rejects unknown skin modes and texture pack names", function()
    setup()
    T.equal(Skin.choose("muddy_bad"), false)
    T.equal(Skin.choose(""), false)
    T.equal(Skin.choose_pack("../etc"), false)
    T.equal(Skin.choose_pack("ultra_fake"), false)
    T.equal(Skin.choose_pack("deep"), true)
    T.equal(Skin.pack, "deep")
    T.equal(Skin.choose_pack("clean"), true)
    T.equal(Skin.pack, "clean")
end)

T.test("falls back to Lucia perschar hash when perschar lookup fails", function()
    setup()
    Skin.call = function(name, sig, ...)
        table.insert(calls, { name = name, sig = sig, args = { ... } })
        if name == "PERSCHAR::_GET_PERSCHAR_INDEX_FROM_PED_INDEX" then error("unavailable") end
        return true
    end
    local ped = T.handle(1)
    Skin.choose("clean")
    T.equal(Skin.step(ped, false, true), true)
    T.equal(last_call("PERSCHAR::_RESET_PERSCHAR_DIRT").args[1], 0xD058819F)
end)

T.test("respects auto=false on cold start and reapplies once after outfit swap", function()
    setup()
    local ped = T.handle(1)
    Skin.choose("dirty")
    Skin._reset_runtime() -- simulates fresh game start with saved want="dirty"
    calls = {}
    -- With auto=false, cold start must NOT force saved skin state automatically
    T.equal(Skin.step(ped, false, false), false)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 0)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 0)
    -- With auto=true on a fresh handle, it applies once
    Skin._reset_runtime()
    T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 1)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 1)
    -- After an outfit swap finishes, Skin.reapply() queues exactly one re-application
    Skin.reapply()
    T.equal(Skin.step(ped, false, true), true)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 2)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 2)
    T.equal(Skin.step(ped, false, true), false)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_ZONE_LEVEL"), 2)
    T.equal(count_calls("PERSCHAR::_SET_PERSCHAR_DIRT_INTENSITY"), 2)
end)

T.test("reset releases sweat override flag with negative sweat", function()
    setup()
    local ped = T.handle(1)
    Skin.choose("glow"); Skin.step(ped, false, true)
    calls = {}
    Skin.choose("own"); Skin.step(ped, false, true)
    T.equal(last_call("PED::SET_PED_SWEAT").args[2], -1.0)
    T.equal(count_calls("PERSCHAR::_RESET_PERSCHAR_DIRT"), 1)
end)
