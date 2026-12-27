"""Simule un changement de tenue : une copie de dress.luau remet vernis et chaussures d'origine et enleve le bracelet. Puis attend que Kiffeurs repare. tenue.py"""
import json, os, time
D = r"D:\Kiffeur\runtime\native\scripts"; F = D + r"\kiffeurs_tenue.luau"; S = D + r"\.data\kiffeurs.json"
etat = lambda: json.load(open(S, encoding="utf-8"))["state"]
src = open(r"D:\Kiffeur\mod\kiffeurs\scripts\lib\dress.luau", encoding="utf-8").read()
src = src.replace("--!nocheck", "", 1)[: src.rindex("return Dress") - 10]
print("avant", etat()["worn"])
try:
    open(F, "w", encoding="utf-8", newline="\n").write("--!nocheck\nlocal Dress = (function()\n" + src + '''
return Dress end)()
local fait = false
vise.on_tick(function() if fait then return end; fait = true; vise.wait(500)
    local ok, why = Dress.put({ toe = Dress.piece("70DAE552"), ank = "", shoe = Dress.piece("31B30392") }, {})
    vise.log("KIF TENUE " .. tostring(ok) .. " " .. tostring(why)); local w = Dress.read(); vise.log("KIF TENUE porte " .. w.toe .. " / " .. w.ank .. " / " .. w.shoe) end)''')
    t = time.time(); vu = None
    while time.time() - t < 40:
        try: e = etat()
        except ValueError: continue
        k = (json.dumps(e["worn"]), e["state"], e["why"])
        if k != vu: print("%4.1f s" % (time.time() - t), *k); vu = k
        time.sleep(.2)
finally: os.path.exists(F) and os.remove(F)
print("".join(l for l in open(r"D:\Kiffeur\runtime\native\vise.log", encoding="utf-8", errors="replace") if "KIF TENUE" in l or "tenue" in l))
