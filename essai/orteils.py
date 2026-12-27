"""Quelle pose bouge les orteils ? Une photo par pose, sous la vue de pres. orteils.py"""
import os, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from serie import photo
from PIL import Image, ImageDraw
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_orteils.luau"; ims = []
Z = "rot = { x = 0, y = 0, z = %.4f, w = %.4f }"
z = lambda a: Z % (__import__("math").sin(a / 2), __import__("math").cos(a / 2))
CAS = [(f"avant du pied {a:+}", "{ SKEL_L_Toe0 = { %s } }" % z(a), "true") for a in (0, .2, .4, .6, -.2, -.4)]
try:
    for nom, t, add in CAS:
        open(F, "w", newline="\n").write('''--!nocheck
local n = 0
vise.on_tick(function()
    local ped = vise.native.call("PLAYER::PLAYER_PED_ID", "->h")
    local ok, done, why = pcall(vise.anim.pose.set_many, ped, %s, { additive = %s, weight = 1, ttl_ms = 400 })
    n += 1; if n == 30 then vise.log("KIF ORTEIL %s " .. tostring(ok) .. " " .. tostring(done) .. " " .. tostring(why)) end
end)''' % (t, add, nom))
        time.sleep(3); i = photo("o", (.66, .58, .81, .76)); i = i.resize((520, int(520 * i.height / i.width))); ImageDraw.Draw(i).text((6, 4), nom, fill="white", font_size=20); ims.append(i)
finally: os.path.exists(F) and os.remove(F)
h = ims[0].height; P = Image.new("RGB", (1560, h * 2))
for k, i in enumerate(ims): P.paste(i, (k % 3 * 520, k // 3 * h))
P.save(r"D:\Kiffeur\essai\captures\orteils.jpg")
