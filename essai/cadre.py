"""Essai de cadrages : cadre.py sortie "camera" ... ; une camera "vue:x" demande la vue x du mod."""
import subprocess, sys, time
sys.path.insert(0, r"D:\Kiffeur\essai")
from ordre import ordre
from serie import photo
from PIL import Image
v = sys.argv[2:]; P = Image.new("RGB", (960 * 2, 540 * ((len(v) + 1) // 2)))
for i, c in enumerate(v):
    if c.startswith("vue:"): subprocess.run([sys.executable, "camera.py"]); time.sleep(1); ordre("view=" + c[4:]); time.sleep(3)
    else: subprocess.run([sys.executable, "camera.py", c]); time.sleep(2)
    P.paste(photo("o").resize((960, 540)), (i % 2 * 960, i // 2 * 540))
P.save(r"D:\Kiffeur\essai\captures\%s.jpg" % sys.argv[1], quality=88)
