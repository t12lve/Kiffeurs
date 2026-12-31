--!nocheck
-- What the player wants on Lucia, what was hers, and when to dress her. Saved in vise.storage.
-- Used as require("@/closet")(Dress, Catalog): a test file cannot follow "@/", so it hands the two parts over.
return function(Dress, Catalog)

local Closet = {}

local CHECK_EVERY, RETRY_AFTER, MAX_FAILS = 2500, 1500, 3 -- ms, ms, tries

local saved = vise.storage.get("closet")
if type(saved) ~= "table" then saved = {} end
local function part(name) return if type(saved[name]) == "table" then saved[name] else {} end
Closet.want = part("want") -- slot -> catalogue id, "none", or "own"
Closet.own = part("own") -- slot -> her own pieces, as Dress.read gives them
local put = part("put") -- slot -> the pieces we last put there
local ever = part("ever") -- slot -> { every piece we put since her own was last back }
Closet.auto = saved.auto ~= false
Closet.worn = {} -- slot -> catalogue id, "none" or "own": what she wears now
Closet.state = "idle" -- "idle", "working", "waiting"
Closet.why = nil -- why it waits or stopped: a words key
Closet.rev = 0 -- grows with every change, for the panel and the app

for _, slot in Dress.SLOTS do
    local id = Closet.want[slot]
    if id ~= "none" and not Catalog.find(slot, id) then Closet.want[slot] = "own" end
    if type(ever[slot]) ~= "table" then ever[slot] = {} end
end
-- toe rings and 3D nails are not outfit pieces: rings.luau / nails.luau attach them, and "own" means none
if not Catalog.find("ring", Closet.want.ring) then Closet.want.ring = "own" end
if not Catalog.find("nail", Closet.want.nail) then Closet.want.nail = "own" end
Closet.worn.ring = "own"
Closet.worn.nail = "own"
Closet.bare = false -- barefoot now: the rings only fit then
Closet.shoe_kind = "bare" -- "bare" | "open" | "peep" | "closed"
Closet.shoe_profile = Dress.shoe_profile("")
Closet.nails_paused = false -- true when 3D nails are chosen but closed shoes are worn
Closet.ankle = false -- nothing of her outfit is on her ankles now: there is room for a chain of ours
local chain = nil -- the chain that rings.luau holds on her ankle

local dirty, fails = false, 0
-- a borrowed piece she may still wear from before this load: ask for its outfit again, so that it stays loaded
if Closet.auto then
    for _, slot in Dress.SLOTS do local it = Catalog.find(slot, Closet.want[slot]); if it and it.source then dirty = true end end
end

local function keep()
    Closet.rev += 1
    vise.storage.set("closet", { want = Closet.want, own = Closet.own, put = put, ever = ever, auto = Closet.auto })
end

local function ours(slot, pieces) return pieces == put[slot] or (pieces ~= "" and ever[slot][pieces] == true) end

-- a piece that we did not put there is hers: that is what "as before" gives back
local function learn(worn)
    local changed = false
    Closet.bare, Closet.ankle = worn.shoe == "", worn.ank == ""
    local kind = Dress.shoe_kind(worn.shoe)
    local prof = Dress.shoe_profile(worn.shoe)
    local paused = Closet.want.nail ~= "own" and kind == "closed"
    if Closet.shoe_kind ~= kind or Closet.shoe_profile ~= prof or Closet.nails_paused ~= paused then
        Closet.shoe_kind, Closet.shoe_profile, Closet.nails_paused = kind, prof, paused
        changed = true
    end
    for _, slot in Dress.SLOTS do
        if not ours(slot, worn[slot]) and Closet.own[slot] ~= worn[slot] then Closet.own[slot] = worn[slot]; changed = true end
        local id = if ours(slot, worn[slot]) then (if worn[slot] == "" then "none" else Catalog.of_piece(slot, worn[slot])) else "own"
        -- the chosen piece can be the very one she already had
        if id == "own" and Catalog.of_piece(slot, worn[slot]) == Closet.want[slot] then id = Closet.want[slot] end
        if slot == "ank" and chain and Closet.ankle then id = chain end
        if Closet.worn[slot] ~= id then Closet.worn[slot] = id; changed = true end
    end
    if changed then keep() end
end

-- the pieces to put in each slot, and the outfits to borrow them from
local function plan(worn)
    local target, sources, blocked = {}, {}, false
    local nails_active = Closet.want.nail ~= "own" and Closet.nails_ok()
    for _, slot in Dress.SLOTS do
        local id = Closet.want[slot]
        if slot == "toe" and nails_active then
            target[slot] = "" -- 3D nails encapsulate the toe; strip native polish while keeping Closet.own.toe
        elseif slot == "ank" and Dress.monitored(worn) then
            blocked = id ~= "own"
        elseif id == "none" then
            target[slot] = ""
        elseif id == "own" then
            if ours(slot, worn[slot]) then target[slot] = Closet.own[slot] end
        elseif Catalog.find(slot, id).model then
            target[slot] = "" -- rings.luau puts it on the bare ankle
        else
            local item = Catalog.find(slot, id)
            target[slot] = Dress.piece(item.piece)
            if item.source then sources[slot] = item.source end
        end
    end
    return target, sources, blocked
end

local function touch() dirty, fails, Closet.state, Closet.why = true, 0, "working", nil; keep() end

function Closet.choose(slot, id)
    if id ~= "own" and id ~= "none" and not Catalog.find(slot, id) then return false end
    if id == "none" and (slot == "ring" or slot == "nail") then id = "own" end
    if id == "none" and slot ~= "ank" and slot ~= "shoe" then return false end
    Closet.want[slot] = id
    if slot == "ring" and id ~= "own" then Closet.want.shoe = "none"
    elseif slot == "nail" and id ~= "own" and Closet.shoe_kind == "closed" then Closet.want.shoe = "none" end
    Closet.nails_paused = Closet.want.nail ~= "own" and Closet.shoe_kind == "closed"
    touch()
    return true
end

-- a look sets toes, 3D nails, ankle, rings and hands together
function Closet.choose_all(want)
    for _, slot in { "toe", "nail", "ank", "ring", "hand" } do
        local id = want[slot] or "own"
        if id == "none" and (slot == "ring" or slot == "nail") then id = "own" end
        if id == "own" or (id == "none" and slot == "ank") or Catalog.find(slot, id) then Closet.want[slot] = id end
    end
    if Closet.want.ring ~= "own" then Closet.want.shoe = "none"
    elseif Closet.want.nail ~= "own" and Closet.shoe_kind == "closed" then Closet.want.shoe = "none" end
    Closet.nails_paused = Closet.want.nail ~= "own" and Closet.shoe_kind == "closed"
    touch()
end

function Closet.restore()
    for _, slot in Dress.SLOTS do Closet.want[slot] = "own" end
    Closet.want.ring = "own"
    Closet.want.nail = "own"
    Closet.nails_paused = false
    touch()
end

function Closet.nails_ok()
    return Closet.shoe_kind == "bare" or Closet.shoe_kind == "open" or Closet.shoe_kind == "peep"
end

-- what nails.luau says she wears on her toes
function Closet.nailed(id)
    if not id or id == "none" then id = "own" end
    if Closet.worn.nail ~= id then Closet.worn.nail = id; Closet.rev += 1 end
end

-- what rings.luau says she wears on her toes
function Closet.ringed(id)
    if id == "none" then id = "own" end
    if Closet.worn.ring ~= id then Closet.worn.ring = id; Closet.rev += 1 end
end

-- what rings.luau says she wears on her ankle
function Closet.chained(id)
    if id == "none" then id = nil end
    if chain == id then return end
    if id or Closet.worn.ank == chain then Closet.worn.ank = id or "none" end
    chain = id
    Closet.rev += 1
end

function Closet.set_auto(on) Closet.auto = on; keep() end

local function set_state(state, why)
    if Closet.state ~= state or Closet.why ~= why then
        Closet.state, Closet.why = state, why
        Closet.rev += 1
    end
end

local function dress_now()
    local worn = Dress.read()
    if not worn then set_state("waiting", "busy"); return end
    learn(worn)
    local target, sources, blocked = plan(worn)
    set_state("working", nil)
    -- noted before the change: if the game stops half-way, her own pieces are still known
    for slot, pieces in target do
        if pieces ~= Closet.own[slot] then put[slot] = pieces; if pieces ~= "" then ever[slot][pieces] = true end end
    end
    keep()
    local ok, why = Dress.put(target, sources)
    if ok then
        dirty, fails = false, 0
        local nails_active = Closet.want.nail ~= "own" and Closet.nails_ok()
        for _, slot in Dress.SLOTS do
            if Closet.want[slot] == "own" and not (slot == "toe" and nails_active) then
                put[slot] = nil; ever[slot] = {}
            end
        end
        local now = Dress.read()
        if now then learn(now) end
        keep()
        set_state("idle", if blocked then "monitor" else nil)
    elseif why == "busy" or why == "car" or why == "jason" or why == "absent" then
        set_state("waiting", why)
    else
        fails += 1
        if fails >= MAX_FAILS then dirty = false; set_state("idle", why) else set_state("waiting", why) end
        vise.log("kiffeurs: not dressed (" .. tostring(why) .. "), try " .. fails)
    end
end

-- one pass of the worker: returns how long to wait before the next one, in ms
function Closet.step()
    local why = Dress.refusal()
    if dirty then
        if why then set_state("waiting", why); return 500 end
        dress_now()
        return if dirty then RETRY_AFTER else 100
    end
    if why then return 1000 end
    local worn = Dress.read()
    if worn then
        learn(worn)
        if Closet.auto and fails < MAX_FAILS then
            local target = plan(worn)
            for slot, pieces in target do
                if pieces ~= worn[slot] and (Closet.want[slot] ~= "own" or (slot == "toe" and (pieces == "" or ours("toe", worn[slot])))) then
                    dirty = true
                end
            end
        end
    end
    return if dirty then 100 else CHECK_EVERY
end

return Closet
end
