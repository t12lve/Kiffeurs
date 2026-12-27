"""Parcourt les rubriques du tiroir au clavier et en fait une planche. tiroirs.py"""
import sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from keys import key
from serie import photo
from PIL import Image
ims = []
def p(): time.sleep(.5); ims.append(photo("o", (.66, 0, 1, 1)))
key("f11"); key("down", .3); key("right", .3); p()
for _ in range(6): key("e", .5); key("down", .3); key("right", .3); p()
key("back", 1)
w, h = ims[0].size; w2 = int(w * 900 / h); P = Image.new("RGB", (w2 * 4, 1800))
for k, i in enumerate(ims): P.paste(i.resize((w2, 900)), (k % 4 * w2, k // 4 * 900))
P.save(r"D:\Kiffeur\essai\captures\tiroirs.jpg")
