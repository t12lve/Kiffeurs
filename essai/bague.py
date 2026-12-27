"""Attache des objets aux orteils de Lucia. bague.py "modele,os,echelle,x,y,z,rx,ry,rz" ... (sans argument : enleve tout)"""
import os, sys, time; sys.stdout.reconfigure(encoding="utf-8")
E, R = "D:/Kiffeur/essai/", "D:/Kiffeur/runtime/native/"; F = R + "scripts/kiffeurs_bague.luau"
if len(sys.argv) < 2: os.path.exists(F) and os.remove(F); sys.exit()
run = "B" + time.strftime("%H%M%S"); items = []
for a in sys.argv[1:]: p = a.split(","); items.append('{ "%s", "%s", %s }' % (p[0], p[1], ", ".join(p[2:])))
s = open(E + "bague.luau", encoding="utf-8").read().replace("@RUN@", run).replace("@ITEMS@", ", ".join(items))
open(F, "w", encoding="utf-8", newline="\n").write(s); t = time.time(); L = []
while time.time() - t < 40:
    L = [x for x in open(R + "vise.log", encoding="utf-8", errors="replace").read().splitlines() if run in x or ("kiffeurs_bague" in x and "ERROR" in x)]
    if any(x.endswith("FIN") for x in L): break
    time.sleep(.5)
print("\n".join(x[-200:] for x in L))
