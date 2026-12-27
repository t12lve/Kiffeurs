"""Planche contact. planche.py SORTIE prefixe colonnes x0 y0 x1 y1 (coupe en fractions)"""
import glob, os, sys
from PIL import Image, ImageDraw
o, pre, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); c = [float(v) for v in sys.argv[4:8]] or [0, 0, 1, 1]
F = sorted(glob.glob(r"D:\Kiffeur\essai\captures\%s_*.jpg" % pre)); L = 1600 // n; ims = []
for f in F:
    i = Image.open(f); i = i.crop([int(v * k) for v, k in zip(c, i.size * 2)]); i = i.resize((L, i.height * L // i.width)); ImageDraw.Draw(i).text((6, 4), os.path.basename(f)[len(pre) + 1:-4], fill="white", stroke_width=2, stroke_fill="black", font_size=16); ims.append(i)
h = ims[0].height; P = Image.new("RGB", (L * n, h * -(-len(ims) // n)))
for k, i in enumerate(ims): P.paste(i, (k % n * L, k // n * h))
P.save(r"D:\Kiffeur\essai\captures\%s.jpg" % o, quality=90); print(P.size)
