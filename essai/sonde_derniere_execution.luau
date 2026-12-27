--!nocheck
-- Kiffeurs, etape 0 : sonde sur Lucia (GTA VI 1.0.2.1, VISE 0.9.10). Fichier d'essai, retire du jeu a la fin.
-- BASE, RUN, ACTION et ARG sont remplis par sonde.py. "lire" n'ecrit rien dans le jeu.
-- Le travail rend la main par vise.wait : VISE coupe un tick au-dela de 120000 pas et garde 16 lignes de journal par tick.
local BASE, RUN, ACTION, ARG = 0x00007FFAA1290000, "115856", "lire", ""
local N, NONE, LUCIA = vise.native.call, "0x0000000000000000", "3F959856"
local Q = {}
local function log(s) table.insert(Q, s) end
local function pause() vise.wait(0) end
local function step() vise.wait(50); return 0.05 end -- no clock in VISE: waits are counted in steps of 50 ms
local function rd(a, n) return vise.memory.read(a, n) end
local function p64(b, o) return buffer.readu32(b, o) + buffer.readu32(b, o + 4) * 4294967296 end
local function hex(v) return string.format("%08X", v) end
local function me() return N("PLAYER::PLAYER_PED_ID", "->h") end
local function item(p) return string.upper(string.sub(p, 11, 18)) end
local function var(p) return string.upper(string.sub(p, 3, 10)) end

-- item -> { cat = category, vn = number of variants, vp = their address, bt = body type }, for all loaded pieces
local function catalog()
    local out, n_all = {}, 0
    local arr = p64(rd(BASE + 0xAB566C0, 8), 0)
    for bt = 0, 1 do
        local c = rd(arr + bt * 0x30, 0x30)
        if c and buffer.readu8(c, 0x28) == 1 then
            local count, dense, gn, groups = buffer.readu32(c, 0x0C), p64(c, 0x10), buffer.readu32(c, 0x18), p64(c, 0x20)
            local at, turn = {}, 0
            for g = 0, gn - 1, 19 do
                local n = math.min(19, gn - g); local b = rd(groups + g * 0xD0, n * 0xD0)
                if b then for k = 0, n - 1 do for s = 0, 15 do
                    if buffer.readu8(b, k * 0xD0 + s) < 0x80 then
                        local o = k * 0xD0 + 0x10 + s * 12; at[buffer.readu32(b, o + 4)] = buffer.readu32(b, o)
                    end
                end end end
                turn += 1; if turn % 8 == 0 then pause() end
            end
            for d = 0, count - 1, 46 do
                local n = math.min(46, count - d); local b = rd(dense + d * 0x58, n * 0x58)
                if b then for k = 0, n - 1 do
                    local h = at[d + k]; local o = k * 0x58
                    if h then out[hex(h)] = { cat = hex(buffer.readu32(b, o + 0x18)), vn = buffer.readi32(b, o + 0x0C), vp = p64(b, o + 0x10), bt = bt } end
                end end
                turn += 1; if turn % 12 == 0 then pause() end
            end
            n_all += count
        end
    end
    return out, n_all
end
local function variants(e)
    local t = {}
    for v = 0, math.min(e.vn, 80) - 1 do local r = rd(e.vp + v * 0xB8, 4); if r then table.insert(t, hex(buffer.readu32(r, 0))) end end
    return table.concat(t, ",")
end

local function release(c) pcall(N, "MISC::_RELEASE_OUTFIT_COLLECTION", "i32->", c) end
local function worn() -- every piece she wears, each as "0x<variant><item>"
    local c, out = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32"), {}
    N("MISC::_COPY_PED_OUTFIT_TO_COLLECTION", "h,i32->b", me(), c)
    for i = 0, 255 do
        local it = N("VISE::_GET_OUTFIT_COLLECTION_ITEM", "i32,i32->u64", c, i)
        if it == NONE then break end
        table.insert(out, it)
    end
    release(c); return out
end
local function show_worn(cat) for _, p in worn() do
    local e = cat[item(p)]; log("PORTE piece=" .. item(p) .. " variante=" .. var(p) .. (if e then " type=" .. e.cat .. " nb=" .. e.vn else " type=?"))
end end

-- outfits of a model: the list MISC::_REQUEST_OUTFIT_FROM_MODEL reads
local function outfits(name)
    local t = rd(p64(rd(BASE + 0x78A9640, 8), 0), 16); local cap, ents, key = buffer.readu32(t, 0), p64(t, 8), vise.joaat(name)
    local i = bit32.band(key, cap - 1)
    for _ = 1, 200 do
        local e = rd(ents + i * 24, 24); local k = e and buffer.readu32(e, 0) or 0
        if k == 0 then return {} end
        if k == key then
            local at, out = p64(e, 16), {}
            for j = 0, math.min(buffer.readu32(e, 12), 200) - 1 do local r = rd(at + j * 0x20, 4); if r then table.insert(out, buffer.readu32(r, 0)) end end
            return out
        end
        i = bit32.band(i + 1, cap - 1)
    end
    return {}
end

local function isLucia() return string.upper(string.sub(N("ENTITY::GET_ENTITY_MODEL", "h->u64", me()), 11)) == LUCIA end
local function wait_for(what, req, limit)
    local t = 0
    while not N("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", req) do
        t += step(); if t > limit then log("ECHEC " .. what .. " pas charge en " .. limit .. " s"); return false end
    end
    log(string.format("%s charge en %.2f s", what, t)); return true
end
local function dress(list) -- the full look: body, head and clothes, never a part of it
    local c, bad = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32"), {}
    for _, p in list do if not N("MISC::_INSERT_OUTFIT_COLLECTION_ITEM", "i32,u64->b", c, p) then table.insert(bad, p) end end
    log("COLLECTION " .. #list .. " pieces, refusees " .. #bad .. " " .. table.concat(bad, ","))
    if #bad == 0 then
        N("VISE::_LOAD_OUTFIT_COLLECTION", "i32->b", c); pause()
        local look = N("MISC::_GET_APPEARANCE_OF_OUTFIT_COLLECTION", "i32->h", c)
        if wait_for("LOOK", look, 8) then
            log("APPLIQUE " .. tostring(N("INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED", "h,h,b->b", me(), look, false)))
            local t = 0; while t < 1 do t += step() end
        end
    end
    release(c); return #bad == 0
end

local NAMES = { "ankletschain_fr1_000_small_ws00_full", "ankletsdiamond_fr1_000_large_ws00_full", "ankletsprison_fr1_000_large_ws00_full", "toenailsnatural_fr1_000_short_ws00_full" }
local steps = {}
function steps.lire()
    log("MODELE " .. N("ENTITY::GET_ENTITY_MODEL", "h->u64", me()) .. (if isLucia() then " = Lucia" else " = PAS Lucia"))
    local cat, total = catalog(); log("CATALOGUE " .. total .. " pieces chargees")
    show_worn(cat)
    local by = {}
    for h, e in cat do local k = e.bt .. " " .. e.cat; by[k] = by[k] or {}; table.insert(by[k], h) end
    pause()
    for k, l in by do log("TYPE " .. k .. " n=" .. #l .. " " .. table.concat(l, ",", 1, math.min(#l, 20))) end
    for h, e in cat do if e.cat == "C9469A2B" then log("PIED piece=" .. h .. " bt=" .. e.bt .. " nb=" .. e.vn .. " variantes=" .. variants(e)) end end
    for _, n in NAMES do local h = hex(vise.joaat(n)); local e = cat[h]; log("NOM " .. n .. " " .. h .. (if e then " charge type=" .. e.cat .. " bt=" .. e.bt .. " nb=" .. e.vn .. " " .. variants(e) else " absent")) end
    for _, n in { "player_story000_00", "ie_emmob_f_00", "cs_vanessa", "ag_beu_f_00", "cs_monalisa" } do
        local s = {}; for i, o in outfits(n) do s[i] = hex(o) end
        log("TENUES " .. n .. " n=" .. #s .. " " .. table.concat(s, ",", 1, math.min(#s, 14)))
    end
end
-- ARG: "<types retires, separes par ,>:<0xVARIANTEPIECE a poser ou ->:<modele>:<rang de sa tenue>"
function steps.poser()
    if not isLucia() then return log("REFUS : le personnage joue n'est pas Lucia") end
    local out_types, new, model, rank = table.unpack(string.split(ARG, ":"))
    local w = worn()
    if not vise.storage.get("origine") then vise.storage.set("origine", table.concat(w, ",")); log("ORIGINE gardee, " .. #w .. " pieces") end
    local req
    if model then
        req = N("VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(model), outfits(model)[tonumber(rank)])
        if not wait_for("TENUE " .. model, req, 8) then return end
    end
    local cat, list = catalog(), {}
    for _, n in NAMES do local h = hex(vise.joaat(n)); local e = cat[h]; if e then log("NOM " .. n .. " " .. h .. " type=" .. e.cat .. " nb=" .. e.vn .. " " .. variants(e)) end end
    for _, p in w do local e = cat[item(p)]; if not (e and string.find(out_types, e.cat, 1, true)) then table.insert(list, p) else log("RETIRE " .. p .. " type=" .. e.cat) end end
    if new ~= "-" then for _, p in string.split(new, ",") do table.insert(list, p) end end
    if dress(list) then show_worn(cat) end
    if req then N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", req) end
end
-- keeps the first 6 outfits of each model loaded, so that their pieces can be worn
local held = {}
local function hold(models)
    for _, m in string.split(models, ",") do for i, o in outfits(m) do if i <= 6 then
        local r = N("VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(m), o)
        if not string.find(r, "^0x0+$") then table.insert(held, r); wait_for("TENUE " .. m .. " " .. hex(o), r, 4) else log("TENUE refusee " .. m .. " " .. hex(o)) end
    end end end
end
local function let_go() for _, r in held do N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", r) end; held = {} end
-- ARG: "<modele>,<modele>..." ; liste les pieces de cheville de ces modeles ; ne pose rien
function steps.chevilles()
    hold(ARG)
    for h, e in catalog() do if e.cat == "C612EE21" then log("CHEVILLE piece=" .. h .. " bt=" .. e.bt .. " nb=" .. e.vn .. " " .. variants(e)) end end
    let_go()
end
-- ARG: "<type>:<0xVARIANTEPIECE ou ->[:modele]" ; meme chose que poser, sans relire le catalogue
function steps.vite()
    if not isLucia() then return log("REFUS : pas Lucia") end
    if not vise.storage.get("origine") then return log("REFUS : look d'origine pas garde") end
    local tag, new, models = table.unpack(string.split(ARG, ":")); if models then hold(models) end
    local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32"); N("MISC::_COPY_PED_OUTFIT_TO_COLLECTION", "h,i32->b", me(), c)
    N("MISC::_REMOVE_OUTFIT_COLLECTION_ITEMS_WITH_TAG", "i32,u32->b", c, vise.joaat(tag))
    local list = {}
    for i = 0, 255 do local it = N("VISE::_GET_OUTFIT_COLLECTION_ITEM", "i32,i32->u64", c, i); if it == NONE then break end; table.insert(list, it) end
    release(c); log("SANS " .. tag .. " : " .. #list .. " pieces")
    if new ~= "-" then table.insert(list, new) end
    dress(list); log("PORTE " .. #worn() .. " pieces"); let_go()
end
function steps.origine()
    local o = vise.storage.get("origine"); if not o or not isLucia() then return log("REFUS : pas de look garde, ou pas Lucia") end
    dress(string.split(o, ","))
    local a, b = string.split(o, ","), worn(); table.sort(a); table.sort(b)
    log("RETOUR " .. (if table.concat(a, ",") == table.concat(b, ",") then "identique a l'origine" else "DIFFERENT de l'origine") .. " " .. #a .. "/" .. #b)
end

vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF " .. RUN .. " " .. table.remove(Q, 1)) end end)
local started = false
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    local ok, e = pcall(steps[ACTION]); if not ok then log("ERREUR " .. tostring(e)) end
    log("FIN")
end)
