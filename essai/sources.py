"""Cherche une tenue du jeu qui apporte des pieces absentes de la memoire. sources.py id,id,... modele [modele ...]. N'habille personne."""
import json, os, re, sys, time
R = r"D:\Kiffeur\runtime\native"; F = R + r"\scripts\kiffeurs_sources.luau"; L = R + r"\vise.log"
lire = lambda: open(L, encoding="utf-8", errors="replace").read()
C = json.load(open(r"D:\Kiffeur\donnees\catalogue.json", encoding="utf-8")); P = {i["id"]: i["piece"] for k in ("mains", "vernis") for i in C[k] if "piece" in i}
ids = sys.argv[1].split(","); src = open(r"D:\Kiffeur\essai\fouille.luau", encoding="utf-8").read(); tenues = src[src.index("local function outfits("):src.index("local seen")]
base = re.findall(r"matched target image:.*?base=(0x[0-9A-Fa-f]+)", lire())[-1]; run = "KIS%06d" % (time.time() % 1e6)
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local BASE, N, fait, Q = %s, vise.native.call, false, {}
local function rd(a, n) return vise.memory.read(a, n) end
local function p64(b, o) return buffer.readu32(b, o) + buffer.readu32(b, o + 4) * 4294967296 end
%s
local ICI = { %s }
local function la(p) local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32"); local ok, v = pcall(N, "MISC::_INSERT_OUTFIT_COLLECTION_ITEM", "i32,u64->b", c, "0x44E21C90" .. p); pcall(N, "MISC::_RELEASE_OUTFIT_COLLECTION", "i32->", c); return ok and v end
vise.on_tick(function() for _ = 1, math.min(10, #Q) do vise.log("%s " .. table.remove(Q, 1)) end end)
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    for _, m in { %s } do
        local all = outfits(m)
        for _, o in all do
            local avant = {}; for id, p in ICI do avant[id] = la(p) end
            local ok, r = pcall(N, "VISE::_REQUEST_MODEL_OUTFIT", "u64,u32->h", vise.mm3_64(m), o)
            if ok and vise.native.handle_valid(r) then
                local t = 0; while t < 3000 and not N("MISC::_HAS_OUTFIT_REQUEST_LOADED", "h->b", r) do vise.wait(40); t += 40 end
                vise.wait(40)
                for id, p in ICI do if not avant[id] and la(p) then table.insert(Q, "OU " .. id .. " " .. m .. " " .. string.format("%%08X", o)) end end
                N("MISC::_RELEASE_OUTFIT_REQUEST", "h->", r); vise.wait(80)
            end
        end
        table.insert(Q, "MODELE " .. m .. " " .. #all)
    end
    table.insert(Q, "FIN")
end)
''' % (base, tenues, ",".join('["%s"]="%s"' % (i, P[i]) for i in ids), run, ",".join('"%s"' % m for m in sys.argv[2:])))
t = time.time(); vu = 0
try:
    while time.time() - t < 900:
        time.sleep(1); l = [x.split(run + " ")[1].strip() for x in lire().splitlines() if run in x]
        for x in l[vu:]: print("%.0f" % (time.time() - t), x, flush=True)
        vu = len(l)
        if l and l[-1] == "FIN": break
finally: os.remove(F)
