--!nocheck
-- Kiffeurs, outil de developpement : quels noms d'objets existent, et leur taille. Ne cree rien.
local RUN = "@RUN@"
local NAMES = {@NAMES@}
local N, Q = vise.native.call, {}
vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF " .. RUN .. " " .. table.remove(Q, 1)) end end)
local started = false
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    local good = {}
    for i, n in NAMES do
        local ok, v = pcall(N, "STREAMING::IS_MODEL_VALID", "u64->b", vise.mm3_64(n))
        if ok and v == true then table.insert(good, n) end
        if i % 200 == 0 then vise.wait(0) end
    end
    for _, n in good do
        local h = vise.mm3_64(n)
        pcall(N, "STREAMING::REQUEST_MODEL", "u64,b->", h, false)
        local t = 0
        while t < 1500 do local ok, l = pcall(N, "STREAMING::HAS_MODEL_LOADED", "u64->b", h); if ok and l == true then break end; vise.wait(50); t += 50 end
        local a, b = buffer.create(32), buffer.create(32)
        local ok, e = pcall(N, "MISC::GET_MODEL_DIMENSIONS", "u64,buf,buf->", h, a, b)
        local s = {}
        for _, x in { a, b } do for o = 0, 28, 4 do table.insert(s, string.format("%.3f", buffer.readf32(x, o))) end end
        table.insert(Q, "OBJET " .. n .. " " .. (if ok then table.concat(s, " ") else tostring(e)))
        pcall(N, "STREAMING::SET_MODEL_AS_NO_LONGER_NEEDED", "u64->", h)
    end
    table.insert(Q, "FIN " .. #good .. "/" .. #NAMES)
end)
