"""Quelles pieces du catalogue le jeu a-t-il en memoire ? presence.py [secondes entre deux mesures] [mesures]. N'habille personne."""
import json, os, sys, time
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_presence.luau"; L = r"D:\Kiffeur\runtime\native\vise.log"
C = json.load(open(r"D:\Kiffeur\donnees\catalogue.json", encoding="utf-8")); P = {i["piece"]: i["id"] for k in ("vernis", "bijoux", "mains") for i in C[k] if "piece" in i}
pas, fois = float(sys.argv[1]) if len(sys.argv) > 1 else 1, int(sys.argv[2]) if len(sys.argv) > 2 else 1; R = "KIP%06d" % (time.time() % 1e6)
open(F, "w", encoding="utf-8", newline="\n").write('''--!nocheck
local N, fait = vise.native.call, false
vise.on_tick(function()
    if fait or not vise.native.available() then return end; fait = true
    for n = 1, %d do
        local out = {}
        for _, p in { %s } do
            local c = N("MISC::_REQUEST_OUTFIT_COLLECTION", "->i32")
            local ok, v = pcall(N, "MISC::_INSERT_OUTFIT_COLLECTION_ITEM", "i32,u64->b", c, "0x44E21C90" .. p)
            pcall(N, "MISC::_RELEASE_OUTFIT_COLLECTION", "i32->", c)
            table.insert(out, if ok and v then "1" else "0")
        end
        vise.log("%s " .. n .. " " .. table.concat(out)); vise.wait(%d)
    end
end)
''' % (fois, ",".join('"%s"' % p for p in P), R, int(pas * 1000)))
t = time.time(); vus = []
try:
    while time.time() - t < pas * fois + 20 and len(vus) < fois:
        time.sleep(.5); l = [x.split(R + " ")[1].split() for x in open(L, encoding="utf-8", errors="replace") if R in x]
        for n, b in l[len(vus):]: vus.append(b); print(time.strftime("%H:%M:%S"), b.count("1"), "/", len(b), "manquent :", " ".join(i for i, v in zip(P.values(), b) if v == "0"), flush=True)
finally: os.remove(F)
