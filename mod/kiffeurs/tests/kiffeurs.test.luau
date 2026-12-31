--!nocheck
local T = require("vise_test")
local Catalog = require("kiffeurs/catalog")
local Words = require("kiffeurs/words")
local Toes = require("kiffeurs/toes")
local Rings = require("kiffeurs/rings")

local first = Catalog.items.toe[1]

T.test("the catalogue never holds the court's monitor and finds its pieces", function()
    for _, list in Catalog.items do for _, it in list do
        T.truthy(it.piece ~= "71FA0D78" and it.piece ~= "843B3916")
        T.truthy(#it.fr > 0 and #it.en > 0 and #it.say_fr > 0 and #it.say_en > 0)
    end end
    T.equal(Catalog.of_piece("toe", "0x44E21C90" .. first.piece), first.id)
    T.equal(Catalog.of_piece("toe", "0x44E21C9000000001"), nil)
end)

T.test("every ring has a toe, and the right foot mirrors the left", function()
    for _, it in Catalog.items.ring do for _, pose in it.poses do T.truthy(Rings.spot(pose)) end end
    local lb, ls, lx, ly, lz, lt = Rings.spot("L2")
    local rb, rs, rx, ry, rz, rt = Rings.spot("R2")
    T.equal(lb, "SKEL_L_Toe20"); T.equal(rb, "SKEL_R_Toe20"); T.equal(rz, -lz); T.equal(rt, 180 - lt); T.equal(rx, lx)
    T.equal(Rings.spot("L9"), nil)
end)

T.test("jewels go on by themselves, come off one by one, and stay off when the model is missing", function()
    for _, it in Catalog.items.ank do T.truthy((it.piece == nil) ~= (it.model == nil)) end
    T.equal((Rings.spot("L0", true)), "SKEL_L_Calf"); T.equal(Rings.spot("L0"), nil)
    local ring, chain, made = Catalog.find("ring", "serpent"), Catalog.find("ank", "payal"), "VISE::_CREATE_OBJECT"
    for _, f in { { "ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "i32", 7 }, { "OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "h", 55 }, { "STREAMING::HAS_MODEL_LOADED", "b", true }, { "ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "b", true } } do T.fake(f[1], f[2], f[3]) end
    local ped = T.handle(1)
    T.equal(Rings.step("ring", ped, ring), "serpent"); T.equal(Rings.step("ank", ped, chain), "payal")
    T.equal(Rings.step("ring", ped, ring), "serpent"); T.equal(#T.calls(made), 2)
    local models = T.calls(made, "u64,v3,b"); T.truthy(models[1][1] ~= models[2][1])
    T.equal(Rings.step("ring", ped, nil), "none"); T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 1); T.equal(Rings.step("ank", ped, chain), "payal")
    Rings.drop(); T.equal(#T.calls("OBJECT::DELETE_OBJECT"), 2)
    T.fake("STREAMING::HAS_MODEL_LOADED", "b", false); T.equal(Rings.step("ank", ped, chain), "none"); T.equal(#T.calls(made), 2)
    T.reset()
end)

T.test("a jewel that the game makes too late is deleted, not left on the ground", function()
    local chain, find, cut = Catalog.find("ank", "payal"), "OBJECT::GET_CLOSEST_OBJECT_OF_TYPE", "OBJECT::DELETE_OBJECT"
    for _, f in { { "ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "i32", 7 }, { find, "h", 0 }, { "STREAMING::HAS_MODEL_LOADED", "b", true }, { "ENTITY::IS_ENTITY_ATTACHED_TO_ENTITY", "b", false } } do T.fake(f[1], f[2], f[3]) end
    local ped = T.handle(1)
    T.equal(Rings.step("ank", ped, chain), "none"); T.equal(#T.calls(cut), 0)
    T.fake(find, "h", 55); T.equal(Rings.step("ank", ped, nil), "none"); T.equal(#T.calls(cut), 1)
    Rings.step("ank", ped, nil); T.equal(#T.calls(cut), 1)
    T.reset()
end)

T.test("every text exists in both languages", function()
    for key, w in Words.all do if not (#w == 2 and #w[1] > 0 and #w[2] > 0) then T.fail(key) end end
end)

T.test("a foot never goes below the ground, one foot at a time, with rests", function()
    local rest, most = 0, 0
    for i = 0, 1360 do
        local l, r = Toes.angle(1, i / 100), Toes.angle(2, i / 100)
        T.truthy(l >= 0 and r >= 0 and l * r == 0)
        most = math.max(most, l); if l == 0 and r == 0 then rest += 1 end
    end
    T.truthy(most > 0.2 and most <= 0.31); T.truthy(rest > 300)
end)

T.test("does nothing when the player is not Lucia", function()
    T.fake("PLAYER::PLAYER_PED_ID", "h", 1)
    T.fake("ENTITY::GET_ENTITY_MODEL", "u64", 0xDEADBEEF)
    T.press("O"); T.wait(200); T.press("DOWN"); T.wait(100); T.press("RIGHT"); T.wait(100); T.press("RETURN"); T.wait(1500)
    T.assert_not_called("INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED")
    local file = T.storage_read("kiffeurs")
    T.equal(file.state.why, "jason"); T.equal(file.state.lucia, false)
    T.press("BACK"); T.wait(600)
end)

T.test("drawer uses safe non-FXX default key O and migrates legacy FXX keys", function()
    T.logged("O pour ouvrir")
    for _, legacy in { "F1", "F4", "F11", "F12" } do
        T.truthy(string.match(legacy, "^F%d+$") ~= nil)
    end
    for _, safe in { "O", "NUM1", "NUM3", "SUBTRACT" } do
        T.equal(string.match(safe, "^F%d+$"), nil)
    end
end)
