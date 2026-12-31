--!nocheck
-- What Lucia wears on her feet and hands. Every change starts from what she wears now and replaces only our slots.
-- No memory address, no save file: only the game's own outfit functions. Call from vise.on_tick only.
local Dress = {}
local ok_sp, ShoeProfiles = pcall(require, "@/shoe_profiles")
if not ok_sp then ShoeProfiles = require("kiffeurs/shoe_profiles") end

Dress.call = vise.native.call -- the tests put a small wardrobe here
local function N(...) return Dress.call(...) end
local NONE = "0x0000000000000000"
local BASE = "0x44E21C90" -- base variant, taken by every polish and anklet
local LUCIA = "3F959856"
local MONITOR = { ["71FA0D78"] = true, ["843B3916"] = true } -- the court's ankle monitor: never replaced
-- Verified open-toe / peep-toe shoes come from ShoeProfiles; tests can also register temporary overrides here.
Dress.OPEN_TOE_SHOES = {}
local LOAD_LIMIT, STEP = 8000, 50 -- ms
local DRAWS = 24 -- how many times to ask for an outfit before giving up

-- slot -> the game's tag
Dress.SLOTS = { "toe", "ank", "hand", "shoe" }
local TAG = { toe = "toenails", ank = "anklets", hand = "fingernails", shoe = "shoes" }

local held = {} -- "model:piece" -> request handle: a borrowed piece stays loaded while its outfit is held

function Dress.piece(hash) return BASE .. hash end
local function hash_of(piece) return string.upper(string.sub(piece, 11, 18)) end
local function yes(name, sig, ...)
    local ok, v = pcall(N, name, sig, ...)
    return ok and v == true
end

function Dress.me()
    local ok, ped = pcall(N, "PLAYER::PLAYER_PED_ID", "->h")
    return if ok and vise.native.handle_valid(ped) then ped else nil
end

-- nil when it is safe to dress her, else the reason ("absent", "jason", "busy", "car")
function Dress.refusal()
    if not vise.native.available() then return "absent" end
    local ped = Dress.me()
    if not ped then return "absent" end
    local ok, model = pcall(N, "ENTITY::GET_ENTITY_MODEL", "h->u64", ped)
    if not ok or string.upper(string.sub(tostring(model), 11)) ~= LUCIA then return "jason" end
    if yes("CAMERA::IS_SCREEN_FADED_OUT", "->b") or yes("STREAMING::IS_PLAYER_SWITCH_IN_PROGRESS", "->b")
        or yes("ANIMSCENE::_IS_CUTSCENE_PLAYING", "->b") or yes("ENTITY::IS_ENTITY_DEAD", "h->b", ped)
        or yes("PED::IS_PED_RAGDOLL", "h->b", ped) or yes("PED::IS_PED_FALLING", "h->b", ped) then return "busy" end
    if yes("PED::IS_PED_IN_ANY_VEHICLE", "h,b,b,b->b", ped, false, false, false) then return "car" end
    return nil
end

local function items(c)
    local out = {}
    for i = 0, 255 do
        local it = N("VISE::_GET_OUTFIT_COLLECTION_ITEM", "i32,i32->u64", c, i)
        if it == NONE or type(it) ~= "string" then break end
        table.insert(out, "0x" .. string.upper(string.sub(it, 3)))
    end
    return out
end
local function release(c) pcall(N, "MISC::_RELEASE_OUTFIT_COLLECTION", "i32->", c) end

-- { toe = "piece,piece", ank = "", ..., rest = { pieces of the other slots } }, or nil when she cannot be read
function Dress.read()
    local ped = Dress.me()
    if not ped then return nil end
    local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32")
    if not N("MISC::_COPY_PED_OUTFIT_TO_COLLECTION", "h,i32->b", ped, c) then release(c); return nil end
    local out, before = {}, items(c)
    if #before == 0 then release(c); return nil end
    for _, slot in Dress.SLOTS do
        N("MISC::_REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG", "i32,u32->b", c, vise.joaat(TAG[slot]))
        local after, stays, gone = items(c), {}, {}
        for _, p in after do stays[p] = true end
        for _, p in before do if not stays[p] then table.insert(gone, p) end end
        table.sort(gone)
        out[slot], before = table.concat(gone, ","), after
    end
    release(c)
    out.rest = before
    return out
end

function Dress.monitored(worn)
    for p in string.gmatch(worn.ank, "[^,]+") do if MONITOR[hash_of(p)] then return true end end
    return false
end

-- Returns the active foot/shoe nail profile for worn.shoe, or nil when closed/unknown.
function Dress.shoe_profile(pieces)
    if not pieces or pieces == "" then return ShoeProfiles.BARE end
    local found = nil
    for p in string.gmatch(pieces, "[^,]+") do
        local h = hash_of(p)
        local prof = ShoeProfiles.get(h)
        if not prof then
            local ov = Dress.OPEN_TOE_SHOES[h]
            if type(ov) == "table" then
                prof = ov
            elseif ov == true then
                prof = { id = "open_" .. h, kind = "open", toes = ShoeProfiles.BARE.toes, spots = ShoeProfiles.BARE.spots }
            end
        end
        if not prof then return nil end
        if not found or prof.kind == "peep" then found = prof end
    end
    return found or ShoeProfiles.BARE
end

-- Returns "bare", "open", "peep", or "closed" for worn.shoe. Unknown/unverified shoes default to "closed".
function Dress.shoe_kind(pieces)
    local prof = Dress.shoe_profile(pieces)
    return if prof then prof.kind else "closed"
end

local function wait_for(req)
    for _ = 1, LOAD_LIMIT / STEP do
        if yes("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", req) then return true end
        vise.wait(STEP)
    end
    return false
end

local function loaded(piece)
    local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32")
    local ok = yes("MISC::_INSERT_OUTFIT_COLLECTION_ITEM", "i32,u64->b", c, piece)
    release(c)
    return ok
end

-- keeps an outfit that carries a borrowed piece loaded; source = { model, outfit hash, more outfit hashes... }
-- the game dresses passers-by at random, so one outfit may come with or without the piece: ask again until it is there
local function hold(source, piece)
    local key = source[1] .. ":" .. piece
    if held[key] and loaded(piece) then return key end
    for try = 1, DRAWS do
        local outfit = source[2 + (try - 1) % (#source - 1)]
        local ok, req = pcall(N, "VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(source[1]), tonumber(outfit, 16))
        if ok and vise.native.handle_valid(req) then
            if wait_for(req) and loaded(piece) then
                if held[key] then pcall(N, "MISC::_RELEASE_OUTFIT_REQUEST", "h->", held[key]) end
                held[key] = req
                return key
            end
            pcall(N, "MISC::_RELEASE_OUTFIT_REQUEST", "h->", req)
        end
        vise.wait(STEP)
    end
    return nil
end

-- releases every held outfit but the ones in keep
function Dress.let_go(keep)
    for key, req in held do
        if not (keep and keep[key]) then
            pcall(N, "MISC::_RELEASE_OUTFIT_REQUEST", "h->", req)
            held[key] = nil
        end
    end
end

-- Puts target[slot] ("piece,piece", "" for nothing, nil to leave the slot) on her. Returns true, or false and a reason.
-- sources: slot -> { model, outfit, ... } for borrowed pieces.
function Dress.put(target, sources)
    local worn = Dress.read()
    if not worn then return false, "unreadable" end
    local keep = {}
    for slot, source in sources do
        local key = hold(source, target[slot])
        if not key then return false, "missing" end
        keep[key] = true
    end
    local list, same = table.clone(worn.rest), true
    for _, slot in Dress.SLOTS do
        local want = target[slot] or worn[slot]
        if want ~= worn[slot] then same = false end
        for p in string.gmatch(want, "[^,]+") do table.insert(list, p) end
    end
    if same then Dress.let_go(keep); return true end
    local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32")
    for _, p in list do
        if not N("MISC::_INSERT_OUTFIT_COLLECTION_ITEM", "i32,u64->b", c, p) then release(c); return false, "missing" end
    end
    N("VISE::_LOAD_OUTFIT_COLLECTION", "i32->b", c)
    vise.wait(0)
    local look = N("MISC::_GET_APPEARANCE_OF_OUTFIT_COLLECTION", "i32->h", c)
    local loaded = wait_for(look)
    -- she may have changed while it loaded: look again before touching her
    local why = if not loaded then "slow" else Dress.refusal()
    if not why then
        local again = Dress.read()
        if not again or table.concat(again.rest) ~= table.concat(worn.rest) then why = "busy" end
    end
    if why then release(c); return false, why end
    local ok = N("INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED", "h,h,b->b", Dress.me(), look, false)
    vise.wait(600)
    release(c)
    if not ok then return false, "refused" end
    local now = Dress.read()
    if not now then return false, "unreadable" end
    for slot, want in target do if now[slot] ~= want then return false, "refused" end end
    Dress.let_go(keep)
    return true
end

return Dress
