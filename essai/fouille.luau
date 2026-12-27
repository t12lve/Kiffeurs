--!nocheck
-- Kiffeurs, outil de developpement : cherche les vernis d'orteil et les bijoux de cheville dans les tenues des modeles. Ne pose rien.
-- BASE, RUN et MODELS sont remplis par fouille.py.
local BASE, RUN = @BASE@, "@RUN@"
local MODELS = {@MODELS@}
local N = vise.native.call
local Q = {}
local function log(s) table.insert(Q, s) end
local function rd(a, n) return vise.memory.read(a, n) end
local function p64(b, o) return buffer.readu32(b, o) + buffer.readu32(b, o + 4) * 4294967296 end
local function hex(v) return string.format("%08X", v) end
local TOE, ANK, FIN = 0xC9469A2B, 0xC612EE21, 0xB7F3ECA1
local KIND = { [TOE] = "vernis", [ANK] = "cheville", [FIN] = "main" }
-- pieces of the two slots now loaded: "<body type><hash>" -> { slot, variants }
local function feet()
    local out = {}
    local arr = p64(rd(BASE + 0xAB566C0, 8), 0)
    for bt = 0, 1 do
        local c = rd(arr + bt * 0x30, 0x30)
        if c and buffer.readu8(c, 0x28) == 1 then
            local count, dense, gn, groups = buffer.readu32(c, 0x0C), p64(c, 0x10), buffer.readu32(c, 0x18), p64(c, 0x20)
            local want, any, turn = {}, false, 0
            for d = 0, count - 1, 46 do
                local n = math.min(46, count - d); local b = rd(dense + d * 0x58, n * 0x58)
                if b then for k = 0, n - 1 do
                    local s = buffer.readu32(b, k * 0x58 + 0x18)
                    if KIND[s] then want[d + k] = { s, buffer.readi32(b, k * 0x58 + 0x0C), p64(b, k * 0x58 + 0x10) }; any = true end
                end end
                turn += 1; if turn % 60 == 0 then vise.wait(0) end
            end
            if any then for g = 0, gn - 1, 19 do
                local n = math.min(19, gn - g); local b = rd(groups + g * 0xD0, n * 0xD0)
                if b then for k = 0, n - 1 do for s = 0, 15 do
                    if buffer.readu8(b, k * 0xD0 + s) < 0x80 then
                        local o = k * 0xD0 + 0x10 + s * 12; local w = want[buffer.readu32(b, o + 4)]
                        if w then out[bt .. hex(buffer.readu32(b, o))] = w end
                    end
                end end end
                turn += 1; if turn % 12 == 0 then vise.wait(0) end
            end end
        end
    end
    return out
end
local function variants(w)
    local t = {}
    for v = 0, math.min(w[2], 60) - 1 do local r = rd(w[3] + v * 0xB8, 4); if r then table.insert(t, hex(buffer.readu32(r, 0))) end end
    return table.concat(t, ",")
end
local function outfits(name)
    local t = rd(p64(rd(BASE + 0x78A9640, 8), 0), 16); local cap, ents, key = buffer.readu32(t, 0), p64(t, 8), vise.joaat(name)
    local i = bit32.band(key, cap - 1)
    for _ = 1, 300 do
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
local seen = {}
local function news(model, list)
    for key, w in feet() do if not seen[key] then
        seen[key] = true
        log("PIECE " .. KIND[w[1]] .. " bt=" .. string.sub(key, 1, 1) .. " piece=" .. string.sub(key, 2) .. " modele=" .. model .. " tenues=" .. list .. " variantes=" .. variants(w))
    end end
end
local function scan(model)
    local all = outfits(model)
    if #all == 0 then return 0 end
    for from = 1, math.min(#all, 96), 24 do
        local held, names = {}, {}
        for i = from, math.min(from + 23, #all) do
            local r = N("VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(model), all[i])
            if not string.find(r, "^0x0+$") and r ~= string.rep("\0", 16) then table.insert(held, r); table.insert(names, hex(all[i])) end
        end
        local t = 0
        for _, r in held do while t < 5 and not N("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", r) do vise.wait(30); t += 0.03 end end
        vise.wait(0)
        news(model, table.concat(names, ","))
        for _, r in held do N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", r) end
        vise.wait(0)
    end
    return #all
end
vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF " .. RUN .. " " .. table.remove(Q, 1)) end end)
local started = false
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    news("(deja charge)", "-")
    local none = 0
    for i, m in MODELS do
        local ok, e = pcall(scan, m)
        if not ok then log("ERREUR " .. m .. " " .. tostring(e)) elseif e == 0 then none += 1 end
        if i % 20 == 0 then log("AVANCE " .. i .. "/" .. #MODELS .. " sans tenue=" .. none) end
    end
    log("FIN")
end)
