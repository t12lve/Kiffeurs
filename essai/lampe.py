"""Compare des forces de lampe devant ses pieds. lampe.py [force force ...]"""
import os, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from serie import photo
from PIL import Image, ImageDraw
F = r"D:\Kiffeur\runtime\native\scripts\kiffeurs_lampe.luau"; ims = []
try:
    for f in [float(a) for a in sys.argv[1:]] or [0, 10, 40, 150, 600, 2500]:
        open(F, "w", newline="\n").write('''--!nocheck
local N = vise.native.call
vise.on_tick(function()
    local ped = N("PLAYER::PLAYER_PED_ID", "->h")
    local b = N("ENTITY::GET_ENTITY_BONE_INDEX_BY_NAME", "h,u32->i32", ped, vise.joaat("SKEL_L_Toe0"))
    local x, y, z = N("ENTITY::GET_WORLD_POSITION_OF_ENTITY_BONE", "h,i32->v3", ped, b)
    local fx, fy = N("ENTITY::GET_ENTITY_FORWARD_VECTOR", "h->v3", ped)
    N("GRAPHICS::DRAW_LIGHT_WITH_RANGE", "v3,i32,i32,i32,f32,f32->", x + fx * 0.7, y + fy * 0.7, z + 0.7, 255, 214, 186, 2.5, %f)
end)''' % f)
        time.sleep(3); i = photo("o").resize((800, 450)); ImageDraw.Draw(i).text((6, 4), str(f), fill="white", font_size=24); ims.append(i)
finally: os.path.exists(F) and os.remove(F)
P = Image.new("RGB", (1600, 450 * ((len(ims) + 1) // 2)))
for k, i in enumerate(ims): P.paste(i, (k % 2 * 800, k // 2 * 450))
P.save(r"D:\Kiffeur\essai\captures\lampe.jpg")
