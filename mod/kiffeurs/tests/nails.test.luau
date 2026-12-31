--!nocheck
-- 3D long toenails: bare/open/peep/closed classification, partial peep-toe masks, profile switching, and parallel preloading.
local T = require("vise_test")
local Dress = require("kiffeurs/dress")
local Catalog = require("kiffeurs/catalog")
local Closet = require("kiffeurs/closet")(Dress, Catalog)
local Nails = require("kiffeurs/nails")
local ShoeProfiles = require("kiffeurs/shoe_profiles")

local V = "0x44E21C90"
local BODY = V .. "00000001"
local NATURAL = V .. "70DAE552"
local MULES = V .. "31B30392" -- verified peep-toe mule (heel_mule_peep3, toes 1..3)
local FLIPFLOPS = V .. "56AD8962" -- verified flip-flop (flat_fb_16mm, toes 1..5)
local SANDALS = V .. "0A01F673" -- verified open sandal (flat_fb_16mm, toes 1..5)
local PEEP = V .. "01627BEE" -- verified peep-toe slider (flat_peep4_5mm, toes 1..4)
local CLOSED_SHOE = V .. "DEADBEEF" -- unknown / closed-toe shoe
local TAGS = { [vise.joaat("toenails")] = "toe", [vise.joaat("anklets")] = "ank", [vise.joaat("fingernails")] = "hand", [vise.joaat("shoes")] = "shoe" }
local kind = { [MULES] = "shoe", [FLIPFLOPS] = "shoe", [SANDALS] = "shoe", [PEEP] = "shoe", [CLOSED_SHOE] = "shoe" }
for slot, list in Catalog.items do for _, it in list do if it.piece then kind[V .. it.piece] = slot end end end

local G = { worn = {}, lucia = true }
local cols, looks, n = {}, {}, 0
local function handle(i) return T.handle(i) end
Dress.call = function(name, _, ...)
    local a, b = ...
    if name == "PLAYER::PLAYER_PED_ID" then return handle(1)
    elseif name == "ENTITY::GET_ENTITY_MODEL" then return "0x6B13B6B43F959856"
    elseif name == "CAMERA::IS_SCREEN_FADED_OUT" then return false
    elseif name == "MISC::_REQUEST_OUTFIT_COLLECTION" then n += 1; cols[n] = {}; return n
    elseif name == "MISC::_COPY_PED_OUTFIT_TO_COLLECTION" then cols[b] = table.clone(G.worn); return true
    elseif name == "VISE::_GET_OUTFIT_COLLECTION_ITEM" then return cols[a][b + 1] or "0x0000000000000000"
    elseif name == "MISC::_REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG" then
        local left = {}; for _, p in cols[a] do if kind[p] ~= TAGS[b] then table.insert(left, p) end end; cols[a] = left; return true
    elseif name == "MISC::_INSERT_OUTFIT_COLLECTION_ITEM" then table.insert(cols[a], b); return true
    elseif name == "MISC::_GET_APPEARANCE_OF_OUTFIT_COLLECTION" then looks[a] = cols[a]; G.look = a; return handle(100)
    elseif name == "MISC::_HAS_OUTFIT_REQUEST_LOADED" then return true
    elseif name == "MISC::_RELEASE_OUTFIT_COLLECTION" then cols[a] = nil; return
    elseif name == "INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED" then G.worn = table.clone(looks[G.look]); return true
    end
    return false
end
local function has(p) return table.find(G.worn, p) ~= nil end
local function settle() for _ = 1, 4 do Closet.step() end end
local function fresh(...)
    G.worn = { ... }
    Closet.restore(); settle(); G.worn = { ... }; settle()
end

T.test("catalogue has all 12 3D nail styles with models and bilingual text", function()
    T.equal(#Catalog.items.nail, 12)
    for _, it in Catalog.items.nail do
        T.truthy(it.model and string.sub(it.model, 1, 15) == "kiffeurs_ongle_")
        T.truthy(it.rgb and #it.fr > 0 and #it.en > 0 and #it.say_fr > 0 and #it.say_en > 0)
    end
end)

T.test("Dress.shoe_kind and shoe_profile classify bare, open, peep, and closed", function()
    T.equal(Dress.shoe_kind(""), "bare")
    T.equal(Dress.shoe_kind(nil), "bare")
    T.equal(Dress.shoe_profile("").id, "bare")
    T.equal(#Dress.shoe_profile("").spots, 10)

    T.equal(Dress.shoe_kind(FLIPFLOPS), "open")
    T.equal(Dress.shoe_kind(SANDALS), "open")
    T.equal(Dress.shoe_profile(FLIPFLOPS).id, "flat_fb_16mm")
    T.equal(#Dress.shoe_profile(FLIPFLOPS).spots, 10)

    T.equal(Dress.shoe_kind(MULES), "peep")
    local mule_prof = Dress.shoe_profile(MULES)
    T.equal(mule_prof.id, "heel_mule_peep3")
    T.equal(#mule_prof.toes, 3)
    T.equal(#mule_prof.spots, 10)

    T.equal(Dress.shoe_kind(PEEP), "peep")
    local peep_prof = Dress.shoe_profile(PEEP)
    T.equal(peep_prof.id, "flat_peep4_5mm")
    T.equal(#peep_prof.toes, 4)
    T.equal(#peep_prof.spots, 10)

    T.equal(Dress.shoe_kind(CLOSED_SHOE), "closed")
    T.equal(Dress.shoe_kind(V .. "43D2142F"), "closed") -- excluded from shoe_profiles.luau per #156
    T.equal(Dress.shoe_profile(CLOSED_SHOE), nil)
    T.equal(Dress.shoe_kind(MULES .. "," .. CLOSED_SHOE), "closed")
    T.equal(Dress.shoe_profile(MULES .. "," .. CLOSED_SHOE), nil)
end)

T.test("a toe without a long nail wears the short nail of the same style", function()
    for _, prof in ShoeProfiles.TEMPLATES do
        T.equal(#prof.spots, 10)
        for _, s in prof.spots do
            local long = table.find(prof.toes, s.toe) ~= nil
            T.equal(s.suffix, "_" .. string.lower(s.side) .. s.toe .. (if long then "" else "c"))
        end
    end
end)

T.test("in heels the nails hang from the foot bone, mirrored on both feet", function()
    for id, prof in ShoeProfiles.TEMPLATES do
        if string.sub(id, 1, 4) == "heel" then
            for i = 1, 5 do
                local l, r = prof.spots[i], prof.spots[i + 5]
                T.equal(l.bone, "SKEL_L_Foot")
                T.equal(r.bone, "SKEL_R_Foot")
                T.equal(l.x, r.x)
                T.equal(l.y, r.y)
                T.equal(l.z, -r.z)
                T.equal(l.ry, -r.ry)
            end
        end
    end
end)

T.test("verified open-toe and peep-toe shoes stay on when picking 3D nails", function()
    for _, shoe in { MULES, FLIPFLOPS, SANDALS, PEEP } do
        fresh(BODY, shoe, NATURAL)
        local expected_kind = if shoe == PEEP or shoe == MULES then "peep" else "open"
        T.equal(Closet.shoe_kind, expected_kind)
        T.truthy(Closet.choose("nail", "french_carre")); settle()
        T.truthy(has(shoe))
        T.truthy(not has(NATURAL)) -- native toe polish stripped while 3D nails active
        T.equal(Closet.shoe_kind, expected_kind)
        T.equal(Closet.nails_paused, false)
        T.truthy(Closet.nails_ok())
        Closet.restore(); settle()
        T.equal(Closet.want.nail, "own")
        T.truthy(has(NATURAL)) -- native toe polish restored on remove
    end
end)

T.test("closed shoes are stripped on pick, and putting them back pauses/resumes across bare, open, peep", function()
    fresh(BODY, CLOSED_SHOE, NATURAL)
    T.equal(Closet.shoe_kind, "closed")
    T.truthy(Closet.choose("nail", "bordeaux_carre")); settle()
    T.truthy(not has(CLOSED_SHOE))
    T.equal(Closet.shoe_kind, "bare")
    T.equal(Closet.nails_paused, false)
    T.truthy(Closet.nails_ok())

    -- Player puts closed shoes back on: 3D nails auto-pause cleanly
    Closet.choose("shoe", "own"); settle()
    T.truthy(has(CLOSED_SHOE))
    T.equal(Closet.shoe_kind, "closed")
    T.equal(Closet.nails_paused, true)
    T.equal(Closet.nails_ok(), false)

    -- Swap to open-toe flip-flops -> auto-resumes
    G.worn = { BODY, FLIPFLOPS, NATURAL }; settle()
    T.equal(Closet.shoe_kind, "open")
    T.equal(Closet.nails_paused, false)
    T.truthy(Closet.nails_ok())

    -- Swap to peep-toe mule -> auto-resumes with peep3 profile
    G.worn = { BODY, MULES, NATURAL }; settle()
    T.equal(Closet.shoe_kind, "peep")
    T.equal(Closet.nails_paused, false)
    T.truthy(Closet.nails_ok())

    -- Swap to peep-toe -> auto-resumes with peep profile
    G.worn = { BODY, PEEP, NATURAL }; settle()
    T.equal(Closet.shoe_kind, "peep")
    T.equal(Closet.nails_paused, false)
    T.truthy(Closet.nails_ok())

    -- Swap to barefoot -> stays active
    G.worn = { BODY, NATURAL }; settle()
    T.equal(Closet.shoe_kind, "bare")
    T.equal(Closet.nails_paused, false)
    T.truthy(Closet.nails_ok())

    Closet.restore(); settle()
    T.equal(Closet.want.nail, "own")
    T.equal(Closet.nails_paused, false)
end)

T.test("Nails.step attaches per-toe spots, masks peep-toe, switches profiles cleanly, and sweeps late objects", function()
    local item = Catalog.find("nail", "french_carre")
    for _, f in {
        { "ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "i32", 7 },
        { "OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "h", 55 },
        { "STREAMING::HAS_MODEL_LOADED", "b", true },
        { "ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "b", true },
    } do T.fake(f[1], f[2], f[3]) end
    local ped = T.handle(1)

    -- Barefoot: 10 per-toe models
    T.equal(Nails.step(ped, item, ShoeProfiles.BARE), "french_carre")
    T.equal(#T.calls("STREAMING::REQUEST_MODEL"), 10)
    T.equal(#T.calls("VISE::_CREATE_OBJECT"), 10)
    T.equal(#T.calls("ENTITY::ATTACH_ENTITY_TO_ENTITY"), 10)

    -- Idempotent on next tick with same profile
    T.equal(Nails.step(ped, item, ShoeProfiles.BARE), "french_carre")
    T.equal(#T.calls("VISE::_CREATE_OBJECT"), 10)

    -- Profile switch bare -> peep (10 models: toe 5 gets the short one)
    local peep_prof = Dress.shoe_profile(PEEP)
    T.equal(Nails.step(ped, item, peep_prof), "french_carre")
    T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 10)
    T.equal(#T.calls("STREAMING::REQUEST_MODEL"), 20)
    T.equal(#T.calls("VISE::_CREATE_OBJECT"), 20)
    T.equal(#T.calls("ENTITY::ATTACH_ENTITY_TO_ENTITY"), 20)

    -- Profile switch peep -> open (10 models)
    local open_prof = Dress.shoe_profile(FLIPFLOPS)
    T.equal(Nails.step(ped, item, open_prof), "french_carre")
    T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 20)
    T.equal(#T.calls("VISE::_CREATE_OBJECT"), 30)

    -- Detaches all 10 when paused (closed shoes -> nil)
    T.equal(Nails.step(ped, nil, nil), "own")
    T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 30)
    T.reset()

    -- Late object sweep
    for _, f in {
        { "ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "i32", 7 },
        { "OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "h", 0 },
        { "STREAMING::HAS_MODEL_LOADED", "b", true },
        { "ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "b", false },
    } do T.fake(f[1], f[2], f[3]) end
    T.equal(Nails.step(ped, item, ShoeProfiles.BARE), "own")
    T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 0)
    T.fake("OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "h", 55)
    T.equal(Nails.step(ped, nil, ShoeProfiles.BARE), "own")
    T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 1)
    T.reset()
end)
