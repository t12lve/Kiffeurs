"""Chaque bague par ordre au mod, de dessus et de face. anneaux.py sortie id id ..."""
import subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre
from serie import photo
from PIL import Image, ImageDraw
ids = sys.argv[2:]; W, H = 640, 430; P = Image.new("RGB", (W * 4, H * ((len(ids) + 1) // 2)))
for r, i in enumerate(ids):
    s = ordre("ring=" + i); time.sleep(1.2); print(i, s["worn"]["ring"], s["why"], flush=True)
    for k, c in enumerate((".22,.035,.24,20", ".25,.035,.08,20")):
        subprocess.run([sys.executable, "camera.py", c]); time.sleep(1.2); v = photo("o", (.02, .2, .62, .92)).resize((W, H)); ImageDraw.Draw(v).text((8, 8), i, "white"); P.paste(v, ((r % 2 * 2 + k) * W, r // 2 * H))
P.save(r"D:\Kiffeur\essai\captures\%s.jpg" % sys.argv[1], quality=88)
