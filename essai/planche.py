"""Planche : planche.py SORTIE x0 y0 x1 y1 nom1 nom2 ... (recadre chaque capture et l'agrandit)"""
import sys
from PIL import Image, ImageDraw
o, *b = sys.argv[1:6]; b = tuple(map(int, b)); n = sys.argv[6:]; W = 420; H = int(W * (b[3]-b[1]) / (b[2]-b[0])); C = 4
s = Image.new("RGB", (W * C, (H + 22) * -(-len(n) // C)), "white"); d = ImageDraw.Draw(s)
for i, k in enumerate(n):
    x, y = i % C * W, i // C * (H + 22); s.paste(Image.open(r"D:\Kiffeur\essai\captures\%s.jpg" % k).crop(b).resize((W, H), Image.LANCZOS), (x, y + 22)); d.text((x + 6, y + 5), k, "black")
s.save(r"D:\Kiffeur\essai\captures\%s.jpg" % o, quality=92)
