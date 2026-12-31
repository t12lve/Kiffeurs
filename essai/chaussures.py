"""Met des chaussures du jeu a Lucia par leur code, puis photographie le pied gauche avec les ongles 3D. chaussures.py CODE[=nom] ...
Images : captures/<serie>_<nom>_<vue>.jpg. SERIE et VUES viennent de l'environnement ; VUES="face=.30,.03,.22,26;haut=.04,0,.36,22". CODE nu : pieds nus."""
import json, os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import etat
from serie import photo
R = r"D:\Kiffeur\runtime\native"; F = R + r"\scripts\kiffeurs_chaussures.luau"; L = R + r"\vise.log"
src = open(r"D:\Kiffeur\mod\kiffeurs\scripts\lib\dress.luau", encoding="utf-8").read().replace("--!nocheck", "", 1)
a = src.index("local ok_sp"); b = src.index("\n", src.index("if not ok_sp")) # la table des chaussures ne sert pas ici
src = (src[:a] + "local ShoeProfiles = { BARE = {}, get = function() end }" + src[b:]); src = src[: src.rindex("return Dress")]
SERIE = os.environ.get("SERIE", "ch"); VUES = [v.split("=") for v in os.environ.get("VUES", "face=.30,.03,.22,26").split(";")]
try:
    for arg in sys.argv[1:]:
        code, nom = (arg + "=" + arg).split("=")[:2]; m = "KIF CH %s %d" % (code, time.time() * 10 % 1e7)
        open(F, "w", encoding="utf-8", newline="\n").write("--!nocheck\nlocal Dress = (function()\n" + src + '''
return Dress end)()
local fait = false
vise.on_tick(function() if fait then return end; fait = true; vise.wait(200)
    local ok, why = Dress.put({ shoe = %s }, {}); vise.log("%s " .. tostring(ok) .. " " .. tostring(why)) end)''' % ('""' if code == "nu" else 'Dress.piece("%s")' % code, m))
        t = time.time(); r = None
        while time.time() - t < 12 and not r: time.sleep(.2); r = next((l.split(m)[1].strip() for l in open(L, encoding="utf-8", errors="replace") if m in l), None)
        t = time.time(); time.sleep(3.2) # Kiffeurs regarde la tenue toutes les 2,5 s
        while time.time() - t < 8 and etat()["state"] == "working": time.sleep(.2)
        time.sleep(1.2); s = etat()
        for v, c in VUES: subprocess.run([sys.executable, "camera.py", c]); time.sleep(1.3); photo("%s_%s_%s" % (SERIE, nom, v))
        print(nom, code, "pose :", r, "| type", s["shoe_kind"], "| ongles", s["worn"]["nail"], "| pause", s["nails_paused"], s["why"], flush=True)
finally: os.path.exists(F) and os.remove(F)
