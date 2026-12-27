--!nocheck
-- Dressing, restoring and refusing, with a small wardrobe in place of the game.
local T = require("vise_test")
local Dress = require("kiffeurs/dress")
local Catalog = require("kiffeurs/catalog")
local Closet = require("kiffeurs/closet")(Dress, Catalog)

local V = "0x44E21C90"
local NATURAL, RED, GOLD = V .. "70DAE552", V .. "FE41A91E", V .. "3FB391E1"
local BODY, SHOES, MONITOR = V .. "00000001", V .. "31B30392", V .. "71FA0D78"
local TAGS = { [vise.joaat("toenails")] = "toe", [vise.joaat("anklets")] = "ank", [vise.joaat("fingernails")] = "hand", [vise.joaat("shoes")] = "shoe" }
local kind = { [SHOES] = "shoe", [MONITOR] = "ank" }
for slot, list in Catalog.items do for _, it in list do if it.piece then kind[V .. it.piece] = slot end end end
local borrowed = {} -- piece -> "model hash:outfit" that must be held
for _, list in Catalog.items do for _, it in list do if it.source then borrowed[V .. it.piece] = it.source end end end

local G = { worn = {}, held = 0, applied = 0, lucia = true, fade = false, refuse = false, misses = 0 }
local cols, looks, n = {}, {}, 0
local function handle(i) return T.handle(i) end
Dress.call = function(name, _, ...)
    local a, b = ...
    if name == "PLAYER::PLAYER_PED_ID" then return handle(1)
    elseif name == "ENTITY::GET_ENTITY_MODEL" then return if G.lucia then "0x6B13B6B43F959856" else "0x00000000DEADBEEF"
    elseif name == "CAMERA::IS_SCREEN_FADED_OUT" then return G.fade
    elseif name == "MISC::_REQUEST_OUTFIT_COLLECTION" then n += 1; cols[n] = {}; return n
    elseif name == "MISC::_COPY_PED_OUTFIT_TO_COLLECTION" then cols[b] = table.clone(G.worn); return true
    elseif name == "VISE::_GET_OUTFIT_COLLECTION_ITEM" then return cols[a][b + 1] or "0x0000000000000000"
    elseif name == "MISC::_REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG" then
        local left = {}; for _, p in cols[a] do if kind[p] ~= TAGS[b] then table.insert(left, p) end end; cols[a] = left; return true
    elseif name == "MISC::_INSERT_OUTFIT_COLLECTION_ITEM" then
        if borrowed[b] and (G.held == 0 or G.misses > 0) then return false end
        table.insert(cols[a], b); return true
    elseif name == "VISE::_REQUEST_MODEL_OUTFIT" then G.held += 1; return handle(500 + G.held)
    elseif name == "MISC::_RELEASE_OUTFIT_REQUEST" then G.held -= 1; G.misses -= 1; return
    elseif name == "MISC::_GET_APPEARANCE_OF_OUTFIT_COLLECTION" then looks[a] = cols[a]; G.look = a; return handle(100)
    elseif name == "MISC::_HAS_OUTFIT_REQUEST_LOADED" then if G.while_loading then G.while_loading(); G.while_loading = nil end; return true
    elseif name == "MISC::_RELEASE_OUTFIT_COLLECTION" then cols[a] = nil; return
    elseif name == "INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED" then
        if G.refuse then return false end
        G.applied += 1; G.worn = table.clone(looks[G.look]); return true
    end
    return false
end
local function has(p) return table.find(G.worn, p) ~= nil end
local function sorted() local t = table.clone(G.worn); table.sort(t); return table.concat(t, ",") end
local function settle() for _ = 1, 4 do Closet.step() end end
local function fresh(...)
    G.worn, G.applied, G.lucia, G.fade, G.refuse = { ... }, 0, true, false, false
    Closet.restore(); settle(); G.worn, G.applied = { ... }, 0; settle()
end

T.test("puts a polish, then gives back exactly what she wore", function()
    fresh(BODY, SHOES, NATURAL)
    local before = sorted()
    T.truthy(Closet.choose("toe", "adoration")); settle()
    T.truthy(has(RED)); T.truthy(not has(NATURAL)); T.truthy(has(SHOES)); T.equal(#G.worn, 3)
    Closet.restore(); settle()
    T.equal(sorted(), before)
end)

T.test("two changes in a row still give back her first polish", function()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose("toe", "adoration"); settle(); Closet.choose("toe", "or"); settle()
    T.truthy(has(GOLD))
    Closet.restore(); settle(); T.truthy(has(NATURAL)); T.truthy(not has(GOLD))
end)

T.test("choosing the very polish she already has names it, and leaves it hers", function()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose("toe", "nu"); settle()
    T.equal(Closet.worn.toe, "nu"); T.truthy(has(NATURAL))
    Closet.restore(); settle(); T.equal(Closet.worn.toe, "own"); T.truthy(has(NATURAL))
end)

T.test("adds a polish when she has none, and takes it off again", function()
    fresh(BODY, SHOES)
    Closet.choose("toe", "or"); settle(); T.truthy(has(GOLD))
    Closet.restore(); settle(); T.equal(#G.worn, 2)
end)

T.test("bare feet, then her own shoes", function()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose("shoe", "none"); settle(); T.truthy(not has(SHOES)); T.truthy(has(NATURAL))
    Closet.choose("shoe", "own"); settle(); T.truthy(has(SHOES))
end)

T.test("never takes the court's monitor off, and says so", function()
    fresh(BODY, SHOES, NATURAL, MONITOR)
    Closet.choose("ank", "none"); settle()
    T.truthy(has(MONITOR)); T.equal(Closet.why, "monitor")
    Closet.choose("toe", "or"); settle(); T.truthy(has(MONITOR)); T.truthy(has(GOLD))
end)

T.test("waits for Lucia, and for the end of a fade", function()
    fresh(BODY, SHOES, NATURAL)
    G.lucia = false; Closet.choose("toe", "or"); settle()
    T.equal(G.applied, 0); T.equal(Closet.why, "jason")
    G.lucia, G.fade = true, true; settle(); T.equal(G.applied, 0); T.equal(Closet.why, "busy")
    G.fade = false; settle(); T.truthy(has(GOLD)); T.equal(Closet.why, nil)
end)

T.test("puts the choice back after new clothes, once, and only if asked to", function()
    fresh(BODY, SHOES, NATURAL)
    Closet.set_auto(true); Closet.choose("toe", "or"); settle()
    G.worn = { BODY, V .. "00000009", NATURAL }; G.applied = 0; settle()
    T.truthy(has(GOLD)); T.truthy(has(V .. "00000009")); T.equal(G.applied, 1)
    Closet.set_auto(false); G.worn = { BODY, NATURAL }; settle(); T.truthy(not has(GOLD))
    Closet.set_auto(true)
end)

T.test("clothes changed while loading: nothing old comes back", function()
    fresh(BODY, SHOES, NATURAL)
    G.while_loading = function() G.worn = { BODY, V .. "00000007", NATURAL } end
    Closet.choose("toe", "or"); settle()
    T.truthy(has(V .. "00000007")); T.truthy(not has(SHOES)); T.truthy(has(GOLD))
end)

T.test("gives up after three refusals and leaves her as she was", function()
    fresh(BODY, SHOES, NATURAL)
    G.refuse = true; Closet.choose("toe", "or"); settle(); settle()
    T.equal(Closet.state, "idle"); T.equal(Closet.why, "refused"); T.truthy(has(NATURAL))
    G.refuse = false; Closet.choose("toe", "or"); settle(); T.truthy(has(GOLD))
end)

local function loan_of()
    for slot, list in Catalog.items do for _, it in list do if it.source then return { slot, it } end end end
    error("the catalogue has no borrowed piece")
end
T.test("a borrowed piece keeps its outfit loaded, and lets it go after", function()
    local loan = loan_of()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose(loan[1], loan[2].id); settle()
    T.truthy(has(V .. loan[2].piece)); T.equal(G.held, 1)
    Closet.choose("shoe", "none"); settle(); T.equal(G.held, 1); T.truthy(has(V .. loan[2].piece))
    Closet.restore(); settle(); T.equal(G.held, 0); T.truthy(not has(V .. loan[2].piece))
end)

T.test("asks for the outfit again until it comes with the piece, then gives up", function()
    local loan = loan_of()
    fresh(BODY, SHOES, NATURAL)
    G.misses = 5; Closet.choose(loan[1], loan[2].id); settle()
    T.truthy(has(V .. loan[2].piece)); T.equal(G.held, 1)
    Closet.restore(); settle(); G.misses = 1000
    Closet.choose(loan[1], loan[2].id); settle(); G.misses = 0
    T.equal(Closet.why, "missing"); T.truthy(has(NATURAL)); T.equal(G.held, 0)
end)

T.test("after a reload the outfit of a borrowed piece is held again", function()
    local loan = loan_of()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose(loan[1], loan[2].id); settle()
    Dress.let_go(); T.equal(G.held, 0)
    local again = require("kiffeurs/closet")(Dress, Catalog)
    for _ = 1, 4 do again.step() end
    T.equal(G.held, 1); T.truthy(has(V .. loan[2].piece))
    Closet.restore(); settle()
end)

T.test("a look sets the rings too, and as before takes them off", function()
    fresh(BODY, SHOES, NATURAL)
    local look = Catalog.looks[1]
    Closet.choose_all(look); settle()
    T.equal(Closet.want.ring, look.ring); T.truthy(Closet.bare); T.truthy(not has(SHOES))
    Closet.choose("shoe", "own"); settle(); T.truthy(not Closet.bare); T.truthy(has(SHOES))
    Closet.choose("toe", Catalog.items.toe[1].id); settle(); T.truthy(not Closet.bare)
    T.truthy(Closet.choose("ring", "duo")); settle(); T.truthy(Closet.bare)
    Closet.choose("ring", "none"); T.equal(Closet.want.ring, "own"); Closet.choose("ring", "duo")
    Closet.ringed("duo"); T.equal(Closet.worn.ring, "duo"); Closet.ringed("none"); T.equal(Closet.worn.ring, "own")
    Closet.restore(); settle(); T.equal(Closet.want.ring, "own"); T.truthy(has(NATURAL))
end)

T.test("a chain of ours takes the place of her anklet, never of the monitor", function()
    fresh(BODY, SHOES, NATURAL)
    Closet.choose("ank", "manchette"); settle()
    T.truthy(Closet.ankle); T.equal(Closet.worn.ank, "own")
    Closet.chained("manchette"); T.equal(Closet.worn.ank, "manchette"); settle(); T.equal(Closet.worn.ank, "manchette")
    Closet.restore(); Closet.chained("none"); settle(); T.equal(Closet.worn.ank, "own")
    fresh(BODY, SHOES, NATURAL, MONITOR)
    Closet.choose("ank", "manchette"); settle()
    T.truthy(has(MONITOR)); T.equal(Closet.ankle, false); T.equal(Closet.why, "monitor")
    Closet.restore(); settle()
end)

T.test("refuses unknown choices", function()
    T.equal(Closet.choose("toe", "inconnu"), false); T.equal(Closet.choose("toe", "none"), false)
end)
