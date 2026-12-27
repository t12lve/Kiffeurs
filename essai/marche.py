"""La fait flaner sous la vue de profil, douze photos, puis l'arrete. marche.py"""
import os, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from serie import photo
from PIL import Image
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_marche.luau"; ims = []
CODE = '''--!nocheck
local fait = false
vise.on_tick(function() if fait then return end; fait = true
    local ped = vise.native.call("PLAYER::PLAYER_PED_ID", "->h")
    local ok, e = pcall(vise.native.call, %s); vise.log("KIF MARCHE " .. tostring(ok) .. " " .. tostring(e)) end)'''
try:
    open(F, "w", newline="\n").write(CODE % '"TASK::TASK_WANDER_STANDARD", "h,f32,i32->", ped, 40000.0, 0'); time.sleep(4.5)
    for k in range(12): ims.append(photo("o").resize((800, 450))); time.sleep(.1)
    open(F, "w", newline="\n").write(CODE % '"TASK::CLEAR_PED_TASKS", "h,b,b->", ped, true, false'); time.sleep(3)
finally: os.path.exists(F) and os.remove(F)
P = Image.new("RGB", (2400, 1800))
for k, i in enumerate(ims): P.paste(i, (k % 3 * 800, k // 3 * 450))
P.save(r"D:\Kiffeur\essai\captures\marche.jpg")
