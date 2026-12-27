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
    T.press("F11"); T.wait(200); T.press("DOWN"); T.wait(100); T.press("RIGHT"); T.wait(100); T.press("RETURN"); T.wait(1500)
    T.assert_not_called("INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED")
    local file = T.storage_read("kiffeurs")
    T.equal(file.state.why, "jason"); T.equal(file.state.lucia, false)
    T.press("BACK"); T.wait(600)
end)
