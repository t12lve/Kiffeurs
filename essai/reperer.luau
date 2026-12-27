--!nocheck
-- Kiffeurs, outil de developpement : pour chaque piece empruntee, trouve une tenue exacte qui la porte. Ne pose rien.
-- BASE, RUN et JOBS ({ piece, sorte, modele, { tenues } }) sont remplis par reperer.py.
local BASE, RUN = @BASE@, "@RUN@"
local JOBS = {@JOBS@}
local N = vise.native.call
local Q = {}
local function log(s) table.insert(Q, s) end
@FEET@
local function wait_until(limit, test) local t = 0; while t < limit do if test() then return true end; vise.wait(40); t += 40 end; return false end
vise.on_tick(function() for _ = 1, math.min(12, #Q) do vise.log("KIF " .. RUN .. " " .. table.remove(Q, 1)) end end)
local started = false
vise.on_tick(function()
    if started or not vise.native.available() then return end
    started = true
    for key, w in feet() do log("BASE " .. KIND[w[1]] .. " bt=" .. string.sub(key, 1, 1) .. " piece=" .. string.sub(key, 2)) end
    for _, j in JOBS do
        local key, found = "0" .. j[1], nil
        if feet()[key] then found = "deja"
        else
            for _, o in j[4] do
                local ok, r = pcall(N, "VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(j[3]), tonumber(o, 16))
                if ok and vise.native.handle_valid(r) then
                    wait_until(4000, function() return N("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", r) end)
                    vise.wait(60)
                    local here = feet()[key] ~= nil
                    N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", r)
                    if here then
                        -- it must leave with its outfit, or the piece came from elsewhere
                        found = o .. (if wait_until(2500, function() return feet()[key] == nil end) then " part" else " reste")
                        break
                    end
                end
            end
        end
        log("OU " .. j[2] .. " piece=" .. j[1] .. " modele=" .. j[3] .. " tenue=" .. (found or "aucune"))
    end
    log("FIN")
end)
