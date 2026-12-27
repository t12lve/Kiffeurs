"""Trouve l'axe qui plie les orteils : pose fixe de 0,6 radian sur chaque axe, une photo par essai. orteils.py"""
import os, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from serie import photo
from PIL import Image, ImageDraw, ImageEnhance
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_orteils.luau"; ims = []
for axe, a in (("x", 0), ("x", .6), ("y", .6), ("z", .6), ("z", -.6), ("w", .6)):
    q = {k: 0 for k in "xyz"}
    if axe in q: q[axe] = __import__("math").sin(a / 2)
    w = __import__("math").cos(a / 2)
    add = "false" if axe == "w" else "true"
    open(F, "w", newline="\n").write('''--!nocheck
local n = 0
vise.on_tick(function()
    local ped = vise.native.call("PLAYER::PLAYER_PED_ID", "->h")
    local r = { rot = { x = %f, y = %f, z = %f, w = %f } }
    local ok, done, why = pcall(vise.anim.pose.set_many, ped, { SKEL_L_Toe10 = r, SKEL_L_Toe20 = r }, { additive = %s, weight = 1, ttl_ms = 400 })
    n += 1; if n == 30 then vise.log("KIF ORTEIL " .. tostring(ok) .. " " .. tostring(done) .. " " .. tostring(why)) end
end)''' % (q["x"], q["y"], q["z"], w, add))
    time.sleep(3); i = photo("o", (.5, .5, .85, .95)); i = i.resize((520, int(520 * i.height / i.width))); i = ImageEnhance.Brightness(i).enhance(1.5); ImageDraw.Draw(i).text((6, 4), f"{axe} {a} add={add}", fill="white", font_size=20); ims.append(i)
os.remove(F); h = ims[0].height; P = Image.new("RGB", (1560, h * 2))
for k, i in enumerate(ims): P.paste(i, (k % 3 * 520, k // 3 * h))
P.save(r"D:\Kiffeur\essai\captures\orteils.jpg")
