"""Partie sans Kiffeurs : entre en jeu, lit ce que Lucia porte et la photographie. sans.py"""
import os, subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai"); os.chdir(r"D:\Kiffeur\essai")
from keys import key
L = r"D:\Kiffeur\runtime\native\vise.log"; F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_sans.luau"; t = time.time()
lu = lambda: open(L, encoding="utf-8", errors="replace").read() if os.path.exists(L) and os.path.getmtime(L) > t - 5 else ""
while time.time() - t < 240 and "input_icons" not in lu(): time.sleep(2)
time.sleep(12)
if subprocess.run([sys.executable, "calme.py"]).returncode: sys.exit("le joueur est occupe")
subprocess.run([sys.executable, "devant.py"]); key("enter", 45)
src = open(r"D:\Kiffeur\mod\kiffeurs\scripts\lib\dress.luau", encoding="utf-8").read().replace("--!nocheck", "", 1); src = src[: src.rindex("return Dress")]
try:
    open(F, "w", encoding="utf-8", newline="\n").write("--!nocheck\nlocal Dress = (function()\n" + src + '''return Dress end)()
local n = 0
vise.on_tick(function() if n > 5 then return end; vise.wait(4000)
    local w = Dress.read(); vise.log("KIF SANS " .. tostring(Dress.refusal()) .. " " .. (w and (w.toe .. " / " .. w.ank .. " / " .. w.shoe .. " / " .. w.hand) or "rien")); n += 1 end)''')
    time.sleep(22)
finally: os.path.exists(F) and os.remove(F)
print("\n".join(l for l in lu().splitlines() if "KIF SANS" in l or "kiffeurs" in l.lower()).encode("ascii", "replace").decode())
from serie import photo
photo("sans")
